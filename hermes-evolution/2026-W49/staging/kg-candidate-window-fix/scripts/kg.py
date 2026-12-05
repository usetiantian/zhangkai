"""知识图谱 — 节点、关系、上下文注入"""
import json, threading, re, collections
from . import db
from . import embed_client

# ── 噪音治理 (2026-12-03) ──────────────────────────────────────────────
# 背景词(泛词): 在哪儿都出现, 没有区分度。做成独立节点只会挤占召回位
# (实测: 搜 "Hermes 版本升级", error/bug 占掉 top10 的位置)。
# 它们在经验正文里照常保留 —— "用 Python 跑" 这句话仍被记录和向量化,
# 这里只是不给它们独立的可检索实体身份。
_GENERIC_TERMS = frozenset({
    "python", "api", "sqlite", "error", "bug", "agent", "code",
    "function", "server", "database", "json", "http", "url", "test",
    "debug", "tool", "model", "data", "file", "script", "config",
})
# 降权系数必须 >= 0.5。出口用的是相对阈值 (best*0.5): 降权 best 时阈值
# 同步下降, 所以专门搜泛词时它仍留在榜内(信息不丢), 搜别的东西时它低于
# 阈值被踢出并由候补补位(不挤位置)。用 0.3 会让 "搜 python" 反而搜不到
# python —— 实测踩过这个坑。
# 2026-12-04 治根: 阈值跟着降权后的 best 走 ⇒ 噪音要么全被踢要么全留着,
# 两极。而且降权是**绝对减半**, 不管这个泛词是不是用户正在搜的那个 ——
# 搜 "python 怎么写" 时 python 节点 raw 分 0.8284 本来排第 1(它就是最佳匹配),
# 乘 0.5 后掉出 top12 ⇒ "专搜泛词反而搜不到泛词"。
# ⇒ 修法: _noise_factors 接收 query, **查询直接命中的泛词不降权**
#   (用户点名要的东西不许被踢), 其余噪音照常降权。
_NOISE_FACTOR = 0.5
# 语义检索候选集上限 (2026-12-06 新增)。
# 库规模实测: 2026-12-06 共 2291 个节点，全量算余弦只要 0.114 秒 ⇒
# 固定 LIMIT 1000 的性能前提不成立。取 5000 = 当前规模的 2 倍余量，
# 超过后走"最近一半 + 老节点均匀采样"的保底路径（老节点永不被永久挤出）。
_SCAN_CAP = 5000
# 同一主题(首 token 相同)最多保留几个。治 "Hermes Desktop 桌面端 /
# 桌面快捷方式 / 开始菜单快捷方式 / Hermes.exe 二进制" 四个变体挤位。
_DIVERSITY_MAX = 2

# 只保留具名实体(有区分度的项目/产品/平台)。
# 被移出的 python/api/sqlite/error/bug/agent 不是"没用", 见 _GENERIC_TERMS。
_NAMED_KEYWORDS = {
    "aws": "concept", "飞书": "tool", "feishu": "tool", "hermes": "project",
    "乾坤": "project", "qiankun": "project", "deepseek": "tool",
    "qwen": "tool", "github": "tool",
}

_PREFIX_SPLIT = re.compile(r"[\s.,;:、，。；：/\\|()（）\[\]{}\-—_]+")


def is_generic_term(name: str) -> bool:
    """是否背景词(泛词)"""
    return (name or "").strip().lower() in _GENERIC_TERMS


def _prefix_key(name: str) -> str:
    """主题键: 首 token 归一化 (Hermes.exe 二进制 -> hermes)"""
    parts = [p for p in _PREFIX_SPLIT.split((name or "").lower()) if p]
    return parts[0] if parts else ""


def _noise_factors(conn, nodes, query: str = "") -> dict:
    """{node_id: 降权系数} —— 泛词 + Hermes 工具名节点(与 hermes 有 uses 边的)

    查询直接命中的泛词**不降权**(2026-12-04 治根)。
    用户明确在搜它的时候还降权 = 把答案自己踢出去:
    实测搜 "python 怎么写" 时 python 节点 raw 分 0.8284 排第 1(它就是最佳匹配),
    乘 0.5 变 0.4142 后掉出 top12 ⇒ "专搜泛词反而搜不到泛词"。
    规则: 节点名的 token 全部出现在查询里 ⇒ 用户要的就是它 ⇒ 不降权。
    query 为空时行为与 2026-12-03 版本完全一致(向后兼容)。
    """
    factors = {}
    qtok = set(re.findall(r"[a-z0-9_]+", (query or "").lower()))
    tool_ids = set()
    h = conn.execute(
        "SELECT id FROM kg_nodes WHERE lower(name)='hermes' LIMIT 1").fetchone()
    if h:
        for r in conn.execute(
                "SELECT to_id FROM kg_edges WHERE from_id=? AND relation='uses'",
                (h["id"],)).fetchall():
            tool_ids.add(r["to_id"])
    for n in nodes:
        if n["id"] in tool_ids:
            factors[n["id"]] = _NOISE_FACTOR
            continue
        if is_generic_term(n["name"]):
            ntok = set(re.findall(r"[a-z0-9_]+", (n["name"] or "").lower()))
            if ntok and ntok <= qtok:
                continue  # 查询点名了它 ⇒ 用户要的就是它 ⇒ 不降权
            factors[n["id"]] = _NOISE_FACTOR
    return factors


def _select(scored: list, limit: int) -> list:
    """挑 top-N: 相对阈值 + 同主题多样性 (不 import experience._top_n)"""
    if not scored:
        return []
    best = scored[0][0]
    floor = max(0.05, best * 0.5)
    cand = scored[:max(limit * 3, limit)]
    keep = [(s, n) for s, n in cand if s >= floor]
    out = []
    seen = collections.Counter()
    for s, n in keep:
        key = _prefix_key(n["name"])
        if seen[key] >= _DIVERSITY_MAX:
            continue
        seen[key] += 1
        out.append((s, n))
        if len(out) >= limit:
            break
    return out[:limit]


def add_node(name: str, node_type: str = "concept", **props) -> int:
    """添加节点，存在则返回已有ID"""
    conn = db.get_db()
    existing = conn.execute(
        "SELECT id FROM kg_nodes WHERE name=?", (name,)
    ).fetchone()
    if existing:
        return existing["id"]
    conn.execute(
        "INSERT INTO kg_nodes (name, type, properties) VALUES (?,?,?)",
        (name, node_type, json.dumps(props, ensure_ascii=False))
    )
    conn.commit()
    node_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    _embed_node_async(node_id, name)
    return node_id


def _embed_node_async(node_id: int, name: str) -> None:
    """后台补节点向量。

    节点向量必须落库: 旧实现每次查询都对 200 个节点各编码一次
    (200 次模型推理), 既慢又在服务不可用时全灭。
    """
    def _work():
        try:
            from .experience import _encode
            emb = _encode(name)
            conn = db.get_db()
            conn.execute("UPDATE kg_nodes SET embedding=? WHERE id=?",
                         (emb, node_id))
            conn.commit()
        except Exception as exc:
            embed_client.log(
                f"节点向量写入失败 {name!r}: {type(exc).__name__}: {exc}")
    threading.Thread(target=_work, daemon=True).start()


def relate(from_name: str, to_name: str, relation: str,
           weight: float = 1.0, evidence: str = ""):
    """建立两个节点之间的关系（自动创建不存在的节点）"""
    from_id = add_node(from_name)
    to_id = add_node(to_name)
    conn = db.get_db()
    # 更新已有边或插入新边
    existing = conn.execute(
        "SELECT id, weight FROM kg_edges WHERE from_id=? AND to_id=? AND relation=?",
        (from_id, to_id, relation)
    ).fetchone()
    if existing:
        conn.execute(
            "UPDATE kg_edges SET weight=?, evidence=? WHERE id=?",
            (max(existing["weight"], weight),
             (existing["weight"] and evidence) or evidence,
             existing["id"])
        )
    else:
        conn.execute(
            "INSERT INTO kg_edges (from_id, to_id, relation, weight, evidence) "
            "VALUES (?,?,?,?,?)",
            (from_id, to_id, relation, weight, evidence)
        )
    conn.commit()


def search(query: str, limit: int = 10) -> list:
    """智能搜索: 优先语义，回退关键词"""
    results = semantic_search(query, limit)
    if results:
        return results
    return _keyword_search(query, limit)


def _candidate_nodes(conn, table: str = "kg_nodes") -> list:
    """取参与语义排序的候选集 —— **不许按时间截断掉老节点**。

    2026-12-06 治根（canonical 第 48/50 项报红）：
    原实现是 `ORDER BY created_at DESC LIMIT 1000`，注释还写着"覆盖全量"。
    但库是会长的：2026-12-06 一天就入库 1543 个节点，
    于是"最近 1000 个"全被新节点占满 ⇒ id=1 的 `python`（2026-07-23 建）
    彻底掉出候选集 ⇒ 搜 "python 怎么写" 返回的全是小说技法卡片，
    真正该命中的 code 节点**连打分的机会都没有**。

    实测：2291 个节点全量算余弦只要 **0.114 秒**（纯 Python 循环，512 维）
    ⇒ "LIMIT 1000 是为了性能" 这个前提根本不成立。

    修法（两层保险）：
      1. 上限随总量走：`_SCAN_CAP = max(5000, 总量 * 2)`，
         正常库规模下等于"全量参与"，库再大也留 2 倍余量。
      2. 老节点保底：若候选集因上限仍装不下全部，
         按 id 均匀采样补齐老节点 ⇒ **老节点永不被永久挤出**，
         只是和新节点一起竞争排序（排序仍由余弦分决定，语义优先不受影响）。

    为什么不用"只取最新"：优先召回新知识是意图，
    但"永远搜不到老节点"是副作用而非意图 —— 二者要分开。
    """
    total = conn.execute(
        f"SELECT count(*) FROM {table} WHERE embedding IS NOT NULL").fetchone()[0]
    if total <= _SCAN_CAP:
        return conn.execute(
            f"SELECT * FROM {table} WHERE embedding IS NOT NULL "
            f"ORDER BY created_at DESC").fetchall()
    # 装不下 ⇒ 最近的新节点 + 按 id 均匀采样老节点（保底可见性）
    recent = conn.execute(
        f"SELECT * FROM {table} WHERE embedding IS NOT NULL "
        f"ORDER BY created_at DESC LIMIT ?", (_SCAN_CAP // 2,)).fetchall()
    recent_ids = {r["id"] for r in recent}
    old = conn.execute(
        f"SELECT * FROM {table} WHERE embedding IS NOT NULL AND id NOT IN "
        f"({','.join('?' * len(recent_ids))}) ORDER BY id", tuple(recent_ids)
    ).fetchall() if recent_ids else []
    # 均匀采样老节点到剩余额度
    budget = _SCAN_CAP - len(recent)
    if old and budget > 0:
        step = max(1, len(old) // budget)
        old = old[::step][:budget]
    else:
        old = old[:budget]
    return list(recent) + list(old)


def semantic_search(query: str, limit: int = 10) -> list:
    """余弦相似度搜索 KG 节点 (节点向量落库, 查询只编码一次)"""
    conn = db.get_db()
    nodes = _candidate_nodes(conn, "kg_nodes")
    if not nodes:
        return []

    try:
        from .experience import _encode, _cosine_similarity
        q_emb = _encode(query)
    except Exception as exc:
        embed_client.log(
            f"KG 语义检索不可用 → 回退关键词: {type(exc).__name__}: {exc}")
        return []

    scored = []
    factors = _noise_factors(conn, nodes, query)
    for n in nodes:
        score = _cosine_similarity(q_emb, n["embedding"]) * factors.get(n["id"], 1.0)
        if score > 0.05:
            scored.append((score, n))
    scored.sort(key=lambda x: x[0], reverse=True)

    results = []
    for score, n in _select(scored, limit):
        edges = conn.execute(
            "SELECT e.relation, n2.name as target, e.weight "
            "FROM kg_edges e JOIN kg_nodes n2 ON e.to_id=n2.id "
            "WHERE e.from_id=? ORDER BY e.weight DESC LIMIT 5",
            (n["id"],)
        ).fetchall()
        results.append({
            "name": n["name"], "type": n["type"],
            "_score": round(score, 3),
            "props": json.loads(n["properties"] or "{}"),
            "relations": [{"rel": e["relation"], "target": e["target"],
                           "weight": e["weight"]} for e in edges]
        })
    return results


def _keyword_search(query: str, limit: int = 10) -> list:
    """关键词模糊搜索 (回退): 整串 LIKE 改成按词 OR, 自然语言长句也能命中"""
    conn = db.get_db()
    from .experience import _tokenize
    terms = _tokenize(query)
    rows = []
    if terms:
        where = " OR ".join(["name LIKE ?", "type LIKE ?"] * len(terms))
        params = []
        for t in terms:
            params += [f"%{t}%", f"%{t}%"]
        rows = conn.execute(
            f"SELECT * FROM kg_nodes WHERE {where} "
            "ORDER BY created_at DESC LIMIT ?",
            (*params, limit * 3)
        ).fetchall()
    if not rows:
        rows = conn.execute(
            "SELECT * FROM kg_nodes WHERE name LIKE ? OR type LIKE ? "
            "ORDER BY created_at DESC LIMIT ?",
            (f"%{query}%", f"%{query}%", limit * 3)
        ).fetchall()
    results = []
    factors = _noise_factors(conn, rows)
    rows = sorted(rows, key=lambda n: (1 if n["id"] in factors else 0,))
    seen = collections.Counter()
    for n in rows:
        key = _prefix_key(n["name"])
        if seen[key] >= _DIVERSITY_MAX:
            continue
        seen[key] += 1
        edges = conn.execute(
            "SELECT e.relation, n2.name as target, e.weight "
            "FROM kg_edges e JOIN kg_nodes n2 ON e.to_id=n2.id "
            "WHERE e.from_id=? ORDER BY e.weight DESC LIMIT 5",
            (n["id"],)
        ).fetchall()
        results.append({
            "name": n["name"], "type": n["type"],
            "props": json.loads(n["properties"] or "{}"),
            "relations": [{"rel": e["relation"], "target": e["target"],
                           "weight": e["weight"]} for e in edges]
        })
        if len(results) >= limit:
            break
    return results


def inject_context(query: str, limit: int = 5) -> str:
    """搜索 KG 并格式化为可注入上下文的文本"""
    results = search(query, limit)
    if not results:
        return ""

    lines = ["[知识图谱 — 检索结果]"]
    for r in results:
        score_str = f" ({r.get('_score', '?')})" if '_score' in r else ""
        lines.append(f"\n  {r['name']}{score_str} ({r['type']})")
        for rel in r["relations"]:
            lines.append(f"    └─ {rel['rel']} → {rel['target']}")
    return "\n".join(lines)


def extract_facts(text: str) -> list:
    """从文本中提取具名实体 (泛词/背景词不建节点 —— 见 _GENERIC_TERMS)"""
    facts = []
    text_lower = text.lower()
    for kw, kw_type in _NAMED_KEYWORDS.items():
        if kw in text_lower:
            facts.append((kw, kw_type))
    return facts


def stats() -> dict:
    conn = db.get_db()
    nodes = conn.execute("SELECT COUNT(*) as c FROM kg_nodes").fetchone()["c"]
    edges = conn.execute("SELECT COUNT(*) as c FROM kg_edges").fetchone()["c"]
    embedded = conn.execute(
        "SELECT COUNT(*) as c FROM kg_nodes WHERE embedding IS NOT NULL"
    ).fetchone()["c"]
    return {"nodes": nodes, "edges": edges, "embedded": embedded,
            "embedding_coverage": round(embedded / max(nodes, 1), 3)}
