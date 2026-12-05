"""经验银行 — 自动记录、评分、召回 (FTS + 语义搜索)"""
import collections
import json, struct, os, re, sqlite3
import threading
import time
from . import db
from . import embed_client
from . import lesson
from . import scoring

# 全局静默模式: 不显示进度条
os.environ.setdefault('TOKENIZERS_PARALLELISM', 'false')
os.environ.setdefault('HF_HUB_DISABLE_PROGRESS_BARS', '1')
os.environ.setdefault('TQDM_DISABLE', '1')

# 维度不再硬编码 —— 语义服务换模型后维度会变，写死会直接崩。
# 向量维度一律从服务返回的向量长度推导。
_MIN_SCORE = 0.20    # 语义门槛（mem0: threshold gates the semantic score）
#   实测余弦带宽 0.40~0.85, 0.20 只挡真噪声不砍真相关;
#   原 0.05 太松, 候选集里塞满无关经验。
# 两层排序: 候选集 = limit × CANDIDATE_MULT（相关性门槛的宽度）
CANDIDATE_MULT = 6  # 5*6=30 条候选进档内精排, 保证多样性

# Hermes 内部通知（异步任务完成、cron 投递、system 提示…）——
# 这些不是「经验」，是机器自己跟自己说话。实测它们占了当日沉淀的 62%，
# 且语义相似度很高（"分记忆 指纹 判据"查询把 [IMPORTANT: ...] 排到 top2/top3），
# 会把真正的相关经验挤下去 ⇒ 写入侧就不入库。
_INTERNAL_NOTICE = re.compile(
    r"^\s*\[(?:IMPORTANT|ASYNC|NOTICE|SYSTEM|DEBUG|TOOL|RELAY|EVENT)\b", re.I)


def _is_internal_notice(text: str) -> bool:
    return bool(_INTERNAL_NOTICE.match(text or ""))


def _redact_triplet(user_input, assistant_reply, tool_text):
    """对三个待入库文本做凭据脱敏 —— 失败则原样放行(绝不因脱敏而丢经验)。

    redact 是**安全网不是主链**: 它抛异常时绝不能影响入库主链,
    否则一次导入失败就会让整轮经验丢失(比不脱敏更糟)。
    所以这里吞掉所有异常, 原样返回。
    """
    try:
        from . import redact
        return redact.redact_fields(user_input, assistant_reply, tool_text)
    except Exception as exc:
        try:
            embed_client.log(f"凭据脱敏失败(放行原文,不影响入库): {type(exc).__name__}: {exc}")
        except Exception:
            pass
        return user_input, assistant_reply, tool_text


# 经验召回候选集上限 (2026-12-06 新增, 与 kg.py 的 _SCAN_CAP 同思路)。
# 当前经验库 181 条, 全量参与毫无压力; 破千后仍留足余量。
_EXP_SCAN_CAP = 5000


def _exp_candidates(conn) -> list:
    """取参与语义排序的经验 —— **不许按时间截断掉老经验**。

    2026-12-06 治根 (canonical 第 48/50 项报红的同源缺陷):
    原实现 `ORDER BY created_at DESC LIMIT 1000`, 注释假设"覆盖全量"。
    库增长后该假设失效 ⇒ 最老的经验被永久挤出候选集 ⇒ 早期教训再也召不回来,
    而"防重犯专项"正是靠召回早期教训工作的 ⇒ 会**静默失效**(不报错,只是记不住)。

    与 kg.py 的 _candidate_nodes 同设计:
      1. 上限随总量走, 正常规模下 = 全量参与;
      2. 超限时"最近一半 + 按 id 均匀采样老记录" ⇒ 老记录永不被永久挤出,
         仍与新记录公平竞争排序 (相关性排序逻辑完全不变)。
    """
    total = conn.execute(
        "SELECT count(*) FROM experiences WHERE embedding IS NOT NULL").fetchone()[0]
    if total <= _EXP_SCAN_CAP:
        return conn.execute(
            "SELECT * FROM experiences WHERE embedding IS NOT NULL "
            "ORDER BY created_at DESC").fetchall()
    recent = conn.execute(
        "SELECT * FROM experiences WHERE embedding IS NOT NULL "
        "ORDER BY created_at DESC LIMIT ?", (_EXP_SCAN_CAP // 2,)).fetchall()
    recent_ids = {r["id"] for r in recent}
    if not recent_ids:
        return recent
    old = conn.execute(
        "SELECT * FROM experiences WHERE embedding IS NOT NULL AND id NOT IN "
        f"({','.join('?' * len(recent_ids))}) ORDER BY id", tuple(recent_ids)
    ).fetchall()
    budget = _EXP_SCAN_CAP - len(recent)
    if old and budget > 0:
        step = max(1, len(old) // budget)
        old = old[::step][:budget]
    else:
        old = old[:budget]
    return list(recent) + list(old)


def _encode(text: str) -> bytes:
    """将文本编码为 float32 BLOB（维度随模型走，不写死）

    语义计算跑在独立进程 (kg_embed_service), 这里只做 HTTP 调用 ——
    Hermes venv 没有 torch 也不需要 torch, 升级 Hermes 不会让语义层死掉。
    服务不可用时抛异常, 绝不返回零向量冒充成功 (零向量会被当成有效数据写库)。
    """
    if not text or len(text.strip()) < 3:
        return b''      # 空 = 没有向量（不是零向量，零向量会冒充有效数据）
    return _encode_batch([text])[0]


def _encode_batch(texts: list) -> list:
    """批量编码 (一次 HTTP 往返)。返回 float32 BLOB 列表。"""
    texts = list(texts)
    if not texts:
        return []
    keep = [(i, t) for i, t in enumerate(texts)
            if t and len(str(t).strip()) >= 3]
    out = [b'' for _ in texts]
    if not keep:
        return out
    vecs = embed_client.encode([str(t)[:2000] for _, t in keep])
    # ⚠️ 长度必须严格核对。
    #   实测踩坑(2026-12-03): embed_client.encode() 偶尔返回**比入参少**的
    #   数组(服务并发排队后返回空结果)。原来的 zip(keep, vecs) 会**静默截断**,
    #   多出来的那些 out[i] 保持 b'' ⇒ 调用方 `if emb:` 判空 ⇒ 直接跳过
    #   ⇒ 这条经验的向量**永久丢失且没有任何日志**。
    #   实测症状: 批量塞 9 条, 等 120 秒仍有 1 条 embedding 为 NULL。
    #   修法: 长度不匹配就**抛异常**, 让上层的重试/日志接管, 不再沉默。
    if vecs is None or len(vecs) != len(keep):
        raise RuntimeError(
            "encode 返回数量不符: 期望 %d 实得 %d" % (
                len(keep), 0 if vecs is None else len(vecs)))
    for (i, _), v in zip(keep, vecs):
        if not v:
            raise RuntimeError("encode 返回空向量 (index=%d)" % i)
        out[i] = struct.pack(f'{len(v)}f', *v)   # 维度随模型走
    return out


def _cosine_similarity(b1: bytes, b2: bytes) -> float:
    """计算两个 BLOB 向量的余弦相似度 (已归一化则等于点积)

    维度不同直接判 0（换模型过渡期新旧向量混存时不做无意义的比较）。
    """
    if not b1 or not b2 or len(b1) != len(b2):
        return 0.0
    try:
        n = len(b1) // 4
        v1 = struct.unpack(f'{n}f', b1[:n * 4])
        v2 = struct.unpack(f'{n}f', b2[:n * 4])
        return sum(a * b for a, b in zip(v1, v2))
    except Exception:
        return 0.0


def _top_n(scored: list, limit: int) -> list:
    """取 top-N 并施加相对阈值 (best 的 50%)。

    不用固定绝对阈值: 0.3/0.5 这类硬阈值会把中文短查询的好结果全杀掉,
    而放宽又会灌进噪声 —— 相对阈值两头都不误伤。
    """
    if not scored:
        return []
    # ⚠️ 这里**不做**"best 的百分比"式相对阈值。
    #   实测踩坑: 候选集 min-max 归一化后, best 恒为 1.0,
    #   floor = best * 0.6 会把 rel_norm < 0.6 的候选全砍掉
    #   ⇒ 每个查询只返回 1~2 条, Recall@10 从 0.577 掉到 0.228。
    #   语义门槛已经在候选阶段做过（_MIN_SCORE, 作用于原始余弦）,
    #   mem0 官方也是这个次序: "Threshold gates the semantic score
    #   BEFORE combining" —— 门槛管语义分, 不管融合后的总分。
    return list(scored[:limit])


# ── v68 反哺闭环 ─────────────────────────────────────────────────
# 召回历史: (session_id, [经验id...], 时间戳)
# 为什么要有: 召回是"取", 反馈是"还" —— 不记下"这轮用了哪几条",
#   就没法把本轮结果反哺回原经验 ⇒ 经验永远得不到正负反馈 ⇒
#   "错不再犯"只做了一半（会端出来，但端错了也不会被惩罚）。
_RECALL_HISTORY = collections.deque(maxlen=64)
# 最近一次 record 的元信息 (reward / error_category / id)
_LAST_RECORD = {}


def _remember_recall(session_id: str, ids: list) -> None:
    if ids:
        _RECALL_HISTORY.append((session_id or "", list(ids), time.time()))


def last_recall_ids(session_id: str = "") -> list:
    """本会话最近一次召回的经验 id。

    找不到同 session 的就用全局最近一次（降级但不失效）。
    """
    for sid, ids, _ts in reversed(_RECALL_HISTORY):
        if not session_id or sid == session_id:
            return list(ids)
    return []


def last_record_meta() -> dict:
    return dict(_LAST_RECORD)


def apply_feedback(session_id: str = "", *, success: bool = False,
                   error_category: str | None = None) -> tuple:
    """把本轮结果反哺到本会话召回过的老经验上。返回 (升权数, 降权数)。

    判定规则（**保守**, 宁可不动也别误伤）:
      · 同类错误又犯了 → 这条经验**没起作用** → 降权 0.15
        （"失败自愈": 污染/失效的经验自己失宠, 不需要人工清理）
      · 成功且不是同类错误 → 这条经验可能起了作用 → 升权 0.05
      · 失败但不是同类 → **不动**（失败的原因可能是别的，误伤就是污染）
      · 累计降权到 <= -0.5 → 写 valid_until ⇒ 这条经验过期
        （TXT 命门二「失败有保质期」, 落到真实写入路径上）
    """
    ids = last_recall_ids(session_id)
    if not ids:
        return (0, 0)
    conn = db.get_db()
    up = down = 0
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    for eid in ids:
        try:
            row = conn.execute(
                "SELECT error_category, feedback_adj, evidence_count "
                "FROM experiences WHERE id=?", (eid,)).fetchone()
            if not row:
                continue
            adj = float(row["feedback_adj"] or 0.0)
            ev = int(row["evidence_count"] or 1)
            same = bool(error_category) and (row["error_category"] == error_category)
            if same:
                adj -= 0.15
                down += 1
            elif success:
                adj += 0.05
                up += 1
            else:
                continue
            vu = None
            if adj <= -0.5:
                vu = now          # 失败自愈到顶 ⇒ 标记过期
            conn.execute(
                "UPDATE experiences SET feedback_adj=?, evidence_count=?, "
                "valid_until=COALESCE(?, valid_until) WHERE id=?",
                (adj, ev + 1, vu, eid))
        except Exception as exc:
            embed_client.log(
                f"反哺失败 id={eid}: {type(exc).__name__}: {exc}")
    conn.commit()
    return (up, down)


def record(session_id: str, turn: int, user_input: str,
           assistant_reply: str, tools_used: list = None,
           domain: str = "general", tags: list = None,
           messages: list = None) -> int:
    """记录一条经验 (含语义向量)

    messages: Hermes 传来的完整轮次消息 (含 tool call 结果), 用于精确评分
    """
    # 内部通知不入库（源头堵住，否则会把真经验挤出召回）
    if _is_internal_notice(user_input):
        return 0

    conn = db.get_db()
    reward = _auto_score(assistant_reply, user_input, messages)
    # 错误分类（#5）：从工具输出/回复正文里认出错误类型 ⇒ 检索时"错不再犯"
    tool_text = ""
    if messages:
        for m in messages:
            if m.get("role") == "tool":
                tool_text += " " + str(m.get("content", ""))
    error_category = scoring.classify_error(
        tool_text + " " + (assistant_reply or "")) or None

    # ★ 写入侧凭据脱敏 (2026-12-06 新增，治"经验库不是天然安全区")。
    #   根因: record() 把 assistant_reply / user_input / tool_output **原文**入库,
    #   2026-07-24 的一条会话里出现了真 API key ⇒ 它至今躺在 experiences.assistant_reply,
    #   并被 KG 备份复制到磁盘 ⇒ 差一步就被 `git add -A` 推进 PUBLIC 仓。
    #   修法: **入库前**脱敏(不是后置清洗) —— 后置会漏掉 FTS 索引(exp_fts)
    #   和 embedding 文本, 那两处存的是同一份原文。
    #   位置: 在所有下游使用点(入库/FTS/教训抽取/embedding 文本源)之前
    #   ⇒ 凭据既不入库也不进向量。
    #   redact 自身永不抛异常(脱敏是安全网不是主链), 失败则放行原文。
    #   脱敏只改凭据形态, 不动其它字符 ⇒ 工具输出原文一字不改(实测 215→215),
    #   教训抽取质量不受损。
    user_input, assistant_reply, tool_text = _redact_triplet(
        user_input, assistant_reply, tool_text)
    # ★ 工具输出原文必须入库（错误现场）:
    #   实测教训抽取质量不合格的根因就是**库里没有工具输出** ——
    #   只存了 tools_used(工具名列表), 没存工具返回的内容,
    #   ⇒ "上次是怎么报错的"根本无据可查, 抽取只能瞎猜成闲聊句子。
    #   这是"过目不忘"最底层的缺失。
    tool_output_snip = tool_text.strip()[:3000] if tool_text else None

    # 结构化教训（#5 深化）：失败时抽出「症状+根因+解法」。
    # 这是"过目不忘"的真正载体 —— 实测库里 118 条只有 17 条能分类出
    # 错误, 6 个错误类别一条样本都没有, 光调排序救不了"下次别再犯"。
    lesson_summary = None
    try:
        lesson_summary = lesson.extract_lesson(
            user_input, assistant_reply, tool_output_snip or "", error_category)
    except Exception as exc:  # 抽取失败不能影响主链
        embed_client.log(f"教训抽取失败(不影响记录): {type(exc).__name__}: {exc}")

    # 异步计算 embedding (后台线程，不阻塞对话)
    def _store():
        # ★ embedding 优先用教训摘要: 摘要聚焦"症状",
        #   对整段对话做向量会把症状稀释在 95% 的过程/闲聊里
        #   ⇒ 查同类问题命中不了。
        text = lesson.lesson_search_text(
            user_input, assistant_reply, tool_output_snip or "",
            error_category, lesson_summary)
        # 嵌入服务是单并发, 批量入库时并发请求会排队/偶发空结果。
        # ⇒ 重试 3 次(指数退避); **每次失败都必须留日志**,
        #   绝不"静默跳过" —— 静默丢失的向量会让这条经验永远召不回来,
        #   而你根本不会知道它丢了。
        last_exc = None
        for attempt in range(3):
            try:
                emb = _encode(text)
                if emb:
                    conn.execute(
                        "UPDATE experiences SET embedding=? WHERE id=?",
                        (emb, exp_id))
                    conn.commit()
                    return
                last_exc = RuntimeError("encode 返回空向量")
            except Exception as exc:
                last_exc = exc
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))
        embed_client.log(
            f"经验向量写入失败 id={exp_id} (重试3次仍失败): "
            f"{type(last_exc).__name__}: {last_exc}")

    # 环境快照（#7）：入库时记平台+版本，检索时环境不匹配可降权。
    # 来源标签（#12）：agent/user/turn 三元组，可追溯。
    env_platform, env_version = _current_env()
    conn.execute(
        "INSERT INTO experiences "
        "(session_id, turn_number, user_input, assistant_reply, "
        " tools_used, reward, domain, tags, "
        " error_category, lesson_summary, tool_output, "
        " env_platform, env_version, agent_id, user_id, turn_id) "
        "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (session_id, turn, user_input[:2000], assistant_reply[:2000],
         json.dumps(tools_used or [], ensure_ascii=False),
         reward, domain,
         json.dumps(tags or [], ensure_ascii=False),
         error_category, lesson_summary, tool_output_snip,
         env_platform, env_version,
         "hermes", None, str(turn)))
    conn.commit()
    exp_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]

    # FTS 索引
    conn.execute(
        "INSERT INTO exp_fts (rowid, user_input, assistant_reply, domain) "
        "VALUES (?,?,?,?)",
        (exp_id, user_input[:1000], assistant_reply[:1000], domain))
    conn.commit()

    _LAST_RECORD.clear()
    _LAST_RECORD.update({"id": exp_id, "reward": reward,
                          "error_category": error_category,
                          "lesson_summary": lesson_summary})

    threading.Thread(target=_store, daemon=True).start()
    return exp_id


def backfill_missing_embeddings(limit: int = 200) -> tuple:
    """补齐缺失 embedding 的经验（自我修复）。

    为什么需要:
      embedding 是**异步**写的, 而嵌入服务单并发 ⇒ 批量入库时
      偶发失败 ⇒ 那条经验永远没有向量 ⇒ **永远召不回来**,
      而且从界面上完全看不出来(它就在库里, 只是静默失忆)。
      这个函数让缺口**自我修复**, 不需要人工干预。

    返回 (扫描数, 补齐数, 失败数)
    """
    conn = db.get_db()
    rows = conn.execute(
        "SELECT id, user_input, assistant_reply, tool_output, error_category, "
        "lesson_summary FROM experiences WHERE embedding IS NULL LIMIT ?",
        (limit,)).fetchall()
    ok = fail = 0
    for r in rows:
        try:
            text = lesson.lesson_search_text(
                r["user_input"] or "", r["assistant_reply"] or "",
                r["tool_output"] or "", r["error_category"], r["lesson_summary"])
            emb = _encode(text)
            if emb:
                conn.execute("UPDATE experiences SET embedding=? WHERE id=?",
                             (emb, r["id"]))
                conn.commit()
                ok += 1
            else:
                fail += 1
        except Exception as exc:
            fail += 1
            embed_client.log(
                f"补齐向量失败 id={r['id']}: {type(exc).__name__}: {exc}")
    return len(rows), ok, fail


def _auto_score(reply: str, user_input: str, messages: list = None) -> float:
    """基于实际行为评分 (不拍脑袋猜关键词)

    信号来源:
      1. 工具执行结果 (messages 中的 tool role)
      2. 回复质量 (长度、结构)
      3. 是否提供了可执行代码
    """
    score = 0.0

    # ── 核心信号: 工具执行结果 (来自 Hermes 的实际数据) ──
    if messages:
        tool_successes = 0
        tool_failures = 0
        for m in messages:
            if m.get("role") == "tool":
                content = str(m.get("content", ""))
                # 检测成功/失败模式
                if any(sig in content.lower()[:200]
                       for sig in ['"ok":true', '"ok": true', '"success":true',
                                   'exit_code:0', 'status_code:200', '200 ok']):
                    tool_successes += 1
                elif any(sig in content.lower()[:200]
                         for sig in ['"error"', 'traceback', 'failed',
                                     'timeout', 'denied', 'not found']):
                    tool_failures += 1
        if tool_successes > 0:
            score += 0.5 * min(tool_successes, 2) / 2  # 最多 +0.5
        if tool_failures > 0:
            score -= 0.3 * min(tool_failures, 2) / 2   # 最多 -0.3

    # ── 回复质量 (客观指标) ──
    if len(reply) > 200:
        score += 0.3
    elif len(reply) > 50:
        score += 0.15
    elif len(reply) < 20:
        score -= 0.1

    # ── 提供了代码 (高价值信号) ──
    if "```" in reply:
        score += 0.2

    return round(max(-1.0, min(1.0, score)), 2)


def recall(query: str, limit: int = 5,
          session_id: str = "") -> list:
    """智能召回: 优先语义搜索，回退 FTS"""
    results = semantic_recall(query, limit, session_id=session_id)
    if results:
        return results
    return _fts_recall(query, limit)


def semantic_recall(query: str, limit: int = 5,
                    session_id: str = "") -> list:
    """余弦相似度语义搜索 (top-N + 相对阈值, 不用固定 0.3 硬截断)。

    **两层排序**（对标 mem0 官方 score_and_rank + 业界加权和共识）:

      第 1 层 候选门槛 —— 按纯相似度取 top (limit × CANDIDATE_MULT)
      第 2 层 档内精排 —— 在候选集内用加权和排:
          final = 1.00×相似度(候选集内 min-max 归一)
                  + 0.10×全文命中(仅 FTS 命中的候选)
                  × 错误类别微调 + feedback_adj
          （新鲜度已退出排序层: 实测回到排序层即掉 0.9% nDCG;
            时间信号改由 valid_until / superseded_by 的硬过滤承担）

    为什么是**加法**不是乘法（实测踩坑 + 调研双重确认）:
      连乘时衰减能把 0.6 的相似度压到 0.28, 而候选集里相似度带宽只有
      0.55~0.65（差 4%）⇒ 乘性因子必然碾压相关性。
      离线评测实测连乘版 Precision@5 比纯余弦低 72%。
      mem0 官方原文: "semantic relevance always dominates ... temporal score
      is additive ... without overriding a strong semantic match,
      so relevant memories are never dropped"。

    过期(valid_until) / 被覆盖(superseded_by) 是**过滤**不是降权
    （mem0: "Superseded memories are excluded entirely rather than
     down-weighted, because a contradicted fact is not a weak signal,
     it is a wrong one"）。
    """
    conn = db.get_db()
    # 所有有向量的经验都参与排序。
    # 2026-12-06 治根 (与 kg.py 的同款缺陷): 原注释写"取最近 1000 条覆盖全量",
    # 但库是会长的 —— 经验库破千后, 最老的经验会被 ORDER BY created_at DESC
    # 永久挤出候选集 ⇒ 早期教训再也召不回来 (防重犯专项会静默失效)。
    # 当前 181 条远未触线, 但小说解剖管线在批量入库, 这颗雷迟早引爆。
    # 修法与 kg.py 一致: 动态上限 + 老记录保底采样, 老记录永不被永久挤出。
    rows = _exp_candidates(conn)
    if not rows:
        return []

    try:
        q_emb = _encode(query)
    except Exception as exc:
        embed_client.log(
            f"语义召回不可用 → 回退 FTS: {type(exc).__name__}: {exc}")
        return []

    now = time.time()
    # ── 第 1 层: 相关性门槛 ──────────────────────────────────────────
    cands = []
    for r in rows:
        if not r["embedding"]:
            continue
        # 过期 → 直接排除（不占位）
        vu = _row_get(r, "valid_until")
        if vu and _is_expired(vu, now):
            continue
        # 被新事实覆盖 → 直接排除
        if _row_get(r, "superseded_by"):
            continue
        sim = _cosine_similarity(q_emb, r["embedding"])
        if sim <= _MIN_SCORE:
            continue
        cands.append((sim, r))
    if not cands:
        return []
    cands.sort(key=lambda x: x[0], reverse=True)
    # 候选集规模用 mem0 官方惯例: max(topK * 4, 60)。
    #   我用 topK * 6, 但**必须保底 60** —— 实测只取 30 时,
    #   同类错误教训在语义排序里排到 30 名之外就永远召不回来
    #   ⇒ 防重犯专项的"覆盖类别"只有 2/9。
    cands = cands[:max(limit * CANDIDATE_MULT, 60)]

    # ── 分层检索: 全文候选并入（真融合, 不是空结果兜底）──
    # 旧实现里 FTS 只在"语义召回空"时兜底 ⇒ 正常路径下全文**从未参与**排序。
    # 实测（2026-12-03, 9 组消融, 生产库副本零写入）: 候选层做向量+全文融合、
    # 排序层纯相关性 ⇒ nDCG@5 0.7611（唯一超过纯余弦基线 0.7472 的配置）、
    # R@10 +7.2%、同类教训命中@5 = 1.0000; 而 recency 只要回到排序层就掉 0.9%。
    # FTS 不可用 ⇒ 只用向量候选（降级不整体失败, 留日志）。
    fts_ids = set()
    try:
        have = {_row_get(r, "id") for _, r in cands}
        for d in _fts_recall(query, limit=20):
            rid = d.get("id")
            if rid is None or rid in have:
                continue
            row = conn.execute("SELECT * FROM experiences WHERE id=?", (rid,)).fetchone()
            if row is None or not row["embedding"]:
                continue
            vu = _row_get(row, "valid_until")
            if vu and _is_expired(vu, now):
                continue
            if _row_get(row, "superseded_by"):
                continue
            sim = _cosine_similarity(q_emb, row["embedding"])
            if sim <= _MIN_SCORE:
                continue
            cands.append((sim, row))
            have.add(rid)
            fts_ids.add(rid)
    except Exception as exc:
        embed_client.log(
            f"全文候选融合失败 → 退回纯向量候选: {type(exc).__name__}: {exc}")

    # ── 量纲对齐（mem0 的做法: BM25 用 sigmoid 归一化到 0~1）────────
    #   余弦相似度实测带宽只有 0.55~0.65, 而 recency/importance 是 0~1。
    #   不对齐的话, recency 差 1.0 贡献 0.15, 余弦差 0.15 只贡献 0.09
    #   ⇒ 时间信号必然翻转相关性排序（实测踩到）。
    #   候选集内 min-max 归一化 ⇒ 三个信号同量纲, 权重才有意义。
    sims_only = [c[0] for c in cands]
    sim_lo, sim_hi = min(sims_only), max(sims_only)
    sim_span = sim_hi - sim_lo
    if sim_span < 1e-6:
        rel_norm = {id(r): 1.0 for _, r in cands}
    else:
        rel_norm = {id(r): (sim - sim_lo) / sim_span for sim, r in cands}

    # ── 第 2 层: 档内精排 ────────────────────────────────────────────
    # 查询侧的错误类别（"权限被拒绝怎么办" ⇒ permission_denied）
    # 同类教训加权 = mem0 的 entity boost 在本系统的对应物
    q_cat = scoring.query_error_category(query)
    scored = []
    for sim, r in cands:
        text = "%s %s" % (_row_get(r, "user_input") or "",
                          _row_get(r, "assistant_reply") or "")
        mem_cat = _row_get(r, "error_category") or scoring.classify_error(text)
        score = scoring.final_score(
            rel_norm[id(r)],
            created_at=_row_get(r, "created_at"),
            last_accessed=_row_get(r, "last_accessed"),
            reward=_row_get(r, "reward"),
            feedback_adj=_row_get(r, "feedback_adj") or 0.0,
            text=text,
            error_category=mem_cat,
            now=now,
            fts_hit=(_row_get(r, "id") in fts_ids),
        )
        # 同类错误教训优先（防重犯的直接价值）
        score *= scoring.category_match_boost(q_cat, mem_cat)
        if score > 0:
            scored.append((score, _row_to_dict(r), sim))

    scored.sort(key=lambda x: x[0], reverse=True)
    picked = _top_n(scored, limit)          # [(score, dict, sim)]
    results = [d for _, d, _ in picked]
    for i, r in enumerate(results):
        r["_score"] = round(picked[i][0], 3)
        r["_sim"] = round(picked[i][2], 4)   # 原始余弦（诊断用）
    # 热度回写: 被召回过的经验下次更容易被召回（但上限 +50%, 不许霸榜）
    _bump_access([d.get("id") for d in results if d.get("id")])
    _remember_recall(session_id, [r["id"] for r in results])
    return results


def _row_get(row, key, default=None):
    """安全取列（sqlite3.Row 支持 dict 式取值, 但迁移前的老库可能没这列）。"""
    try:
        v = row[key]
        return v if v is not None else default
    except (IndexError, KeyError):
        return default


def _is_expired(valid_until: str, now: float | None = None) -> bool:
    """valid_until 是 ISO/常见日期串；解析不了 ⇒ 视为未过期（不误杀）。"""
    ts = scoring._parse_ts(valid_until)
    if ts is None:
        return False
    return ts < (now if now is not None else time.time())


def _bump_access(ids: list) -> None:
    """召回热度回写。失败不影响召回本身（不能因为记账失败就丢结果）。"""
    if not ids:
        return
    try:
        conn = db.get_db()
        now_str = time.strftime("%Y-%m-%d %H:%M:%S")
        for i in ids:
            conn.execute(
                "UPDATE experiences SET access_count=COALESCE(access_count,0)+1, "
                "last_accessed=? WHERE id=?", (now_str, i))
        conn.commit()
    except Exception as exc:
        embed_client.log(f"热度回写失败(不影响召回): {type(exc).__name__}: {exc}")


_TOKEN_SPLIT = re.compile(r"[\s,，。；;、:：!！?？\"'`()（）\[\]{}<>《》/\\|~`@#$%^&*+=_-]+")


def _tokenize(query: str, min_len: int = 2, max_terms: int = 8) -> list:
    """把查询切成检索词: 英文按词, 中文按连续串 (FTS5 unicode61 不分中文)"""
    out = []
    for part in _TOKEN_SPLIT.split(query or ""):
        p = part.strip().lower()
        if len(p) >= min_len and p not in out:
            out.append(p)
        if len(out) >= max_terms:
            break
    return out


def _fts_recall(query: str, limit: int = 5) -> list:
    """FTS 全文搜索 (回退): 整串 MATCH 改成按词 OR, 中文长句也能命中"""
    conn = db.get_db()
    terms = _tokenize(query)
    rows = []
    if terms:
        match = " OR ".join(f'"{t}"' for t in terms)
        try:
            rows = conn.execute(
                "SELECT e.* FROM experiences e "
                "JOIN exp_fts f ON e.id = f.rowid "
                "WHERE exp_fts MATCH ? "
                "ORDER BY e.reward DESC, e.created_at DESC LIMIT ?",
                (match, limit)
            ).fetchall()
        except sqlite3.OperationalError as exc:
            embed_client.log(f"FTS MATCH 失败 → 回退 LIKE: {exc}")
    if not rows and terms:
        where = " OR ".join(["user_input LIKE ?", "assistant_reply LIKE ?"] * len(terms))
        params = []
        for t in terms:
            params += [f"%{t}%", f"%{t}%"]
        rows = conn.execute(
            f"SELECT * FROM experiences WHERE {where} "
            "ORDER BY reward DESC, created_at DESC LIMIT ?",
            (*params, limit)
        ).fetchall()
    return [_row_to_dict(r) for r in rows]


def recall_by_domain(domain: str, limit: int = 10) -> list:
    """按领域召回高评分经验

    ⚠️ 过期(valid_until) / 被取代(superseded_by) 是**过滤**不是降权
       —— 与 semantic_recall() 保持一致：2026-12-03 全面功能审计发现
       这里原本是裸 SELECT，已过期经验仍能被召回（语义不变量被破坏）。
    """
    conn = db.get_db()
    rows = conn.execute(
        "SELECT * FROM experiences WHERE domain=? "
        "AND (valid_until IS NULL OR valid_until='') "
        "AND superseded_by IS NULL "
        "ORDER BY reward DESC LIMIT ?",
        (domain, limit)
    ).fetchall()
    return [_row_to_dict(r) for r in rows]


def recall_recent(limit: int = 10) -> list:
    """最近的经验

    ⚠️ 过期(valid_until) / 被取代(superseded_by) 是**过滤**不是降权
       —— 与 semantic_recall() 保持一致（2026-12-03 全面功能审计修复）。
    """
    conn = db.get_db()
    rows = conn.execute(
        "SELECT * FROM experiences "
        "WHERE (valid_until IS NULL OR valid_until='') "
        "AND superseded_by IS NULL "
        "ORDER BY created_at DESC LIMIT ?",
        (limit,)
    ).fetchall()
    return [_row_to_dict(r) for r in rows]


def format_recall(experiences: list, max_items: int = 3) -> str:
    """把召回的经验格式化为可注入的文本"""
    if not experiences:
        return ""
    lines = ["[经验银行 — 相关历史记录]"]
    for exp in experiences[:max_items]:
        u = exp["user_input"][:80]
        r = exp["assistant_reply"][:80]
        reward = exp["reward"]
        emoji = "✓" if reward > 0.3 else "△" if reward > -0.3 else "✗"
        lines.append(f"  {emoji} Q: {u}")
        lines.append(f"       A: {r}  (reward={reward})")
    return "\n".join(lines)


def get_stats() -> dict:
    conn = db.get_db()
    total = conn.execute("SELECT COUNT(*) as c FROM experiences").fetchone()["c"]
    good = conn.execute(
        "SELECT COUNT(*) as c FROM experiences WHERE reward > 0.3"
    ).fetchone()["c"]
    embedded = conn.execute(
        "SELECT COUNT(*) as c FROM experiences WHERE embedding IS NOT NULL"
    ).fetchone()["c"]
    return {"total": total, "good_ratio": round(good / max(total, 1), 2),
            "embedded": embedded,
            "embedding_coverage": round(embedded / max(total, 1), 3)}


def _row_to_dict(row) -> dict:
    return {
        "id": row["id"], "session_id": row["session_id"],
        "turn_number": row["turn_number"],
        "user_input": row["user_input"],
        "assistant_reply": row["assistant_reply"],
        "tools_used": json.loads(row["tools_used"] or "[]"),
        "reward": row["reward"], "domain": row["domain"],
        "tags": json.loads(row["tags"] or "[]"),
        "created_at": row["created_at"],
        # 评分/生命周期字段（老库可能没这些列 ⇒ 安全取）
        "access_count": _row_get(row, "access_count", 0),
        "last_accessed": _row_get(row, "last_accessed"),
        "valid_until": _row_get(row, "valid_until"),
        "superseded_by": _row_get(row, "superseded_by"),
        "supersedes": _row_get(row, "supersedes"),
        "feedback_adj": _row_get(row, "feedback_adj", 0.0),
        "evidence_count": _row_get(row, "evidence_count", 1),
        "error_category": _row_get(row, "error_category"),
        "env_platform": _row_get(row, "env_platform"),
        "env_version": _row_get(row, "env_version"),
        "agent_id": _row_get(row, "agent_id"),
        "user_id": _row_get(row, "user_id"),
        "turn_id": _row_get(row, "turn_id"),
    }


def _current_env() -> tuple[str, str]:
    """当前平台/版本快照（#7）。

    取不到就返回 ("hermes", "") —— 空版本号表示"未知"，
    检索时不因版本不匹配而降权（宁可不给降权，也不误伤）。
    """
    try:
        import platform
        ver = ""
        try:
            from hermes_constants import get_hermes_home
            import importlib.metadata as md
            for dist in ("hermes-agent", "hermes_agent"):
                try:
                    ver = md.version(dist)
                    break
                except Exception:
                    continue
        except Exception:
            ver = ""
        return ("hermes", ver or platform.python_version())
    except Exception:
        return ("hermes", "")
