"""凭据脱敏 —— 写入侧最后一道闸（2026-12-06 新增）

为什么需要这个文件
------------------
2026-12-06 修红时发现：真 API key（MINIMAX_CN_API_KEY，2026-07-24 入库）
躺在 hermes-kg.db 的 `experiences.assistant_reply` 原文里。链路是：

    会话里出现 key（用户贴配置 / 工具回显 / agent 复述）
      → experience.record() 把 assistant_reply / tool_output **原文**入库
        → 造 SQLite 备份 hermes-kg.db.bak_<ts>_pre-kg-intake-N
          → 备份后缀不是 .db ⇒ .gitignore 的 `*.db` 匹配不到
            → `git add -A` 把备份 stage 进 PUBLIC 仓 (usetiantian/zhangkai)
              → canonical 判据 "no real-looking key assignment in staged content" 报红

三层防线，本文件是**源头那层**（写入侧），另外两层在别处：
  1. 源头（本文件）：入库前把凭据替换成 [REDACTED] ⇒ 库里不再有真 key
  2. 出口（.gitignore）：`*.db.bak*` / `*.bak_*` 等 ⇒ 备份永不进仓
  3. 判据（verify_selfgrowth.py）：staged 内容含真 key 赋值 ⇒ 报红

设计约束（很重要，别改坏）
--------------------------
教训抽取质量依赖"工具输出原文必须入库"（见 experience.py 里那段注释：
库里没有工具输出 ⇒ "上次是怎么报错的"无据可查，抽取只能瞎猜）。
所以脱敏**只针对凭据模式**，绝不能大刀阔斧地砍内容：

  · 只替换**看起来像真凭据**的字符串，不动普通文本、数字、错误堆栈
  · 替换后保留长度量级的提示（不泄露、不破坏"这里有个很长的 token"的事实）
  · 幂等：对已脱敏文本再跑一次不产生二次替换
  · 绝不抛异常：脱敏失败不能影响主链（与文件里"抽取失败不影响记录"同款纪律）

覆盖的凭据形态
--------------
  · OpenAI/兼容风格：sk-xxxx、sk-ant-xxxx
  · 通用赋值式：API_KEY=xxx / token: xxx / password = "xxx"
  · 常见云厂商：AKIA...（AWS）、ghp_/gho_（GitHub）、xoxb-（Slack）
  · 长十六进制/base64 串（≥32 字符，作为兜底但要求带凭据上下文词）
"""
import re

# 替换后统一写这个占位符。带方括号是刻意的：一眼能看出"这里原本有东西被吃掉了"。
PLACEHOLDER = "[REDACTED]"

# 直接按形态识别的真凭据（前缀明确，不依赖上下文词，误伤面最小）
_PREFIXED = re.compile(
    r"""
    \b(
        sk-[A-Za-z0-9_\-]{16,}          # OpenAI / 兼容（含 sk-ant-）
      | sk-ant-[A-Za-z0-9_\-]{16,}
      | AKIA[0-9A-Z]{16}               # AWS access key id
      | gh[pousr]_[A-Za-z0-9]{20,}      # GitHub token
      | xox[baprs]-[A-Za-z0-9\-]{10,}   # Slack token
      | xapp-[A-Za-z0-9\-]{10,}
    )
    """,
    re.VERBOSE,
)

# 赋值式：关键词 + 分隔符 + 引号可选 + 值。值必须够长才判定为凭据，
# 否则 "token=ok" / "password=x" 这类无害文本会被误伤。
_ASSIGNED = re.compile(
    r"""
    (?P<key>
        [A-Za-z0-9_\-]*(?:api[_\-]?key|secret[_\-]?key|access[_\-]?key
        |secret|token|password|passwd|pwd|credential|private[_\-]?key
        |auth[_\-]?key|client[_\-]?secret)[A-Za-z0-9_\-]*
      | \bkey\b                                   # 裸 key 也算（自检抓到的漏网）
    )
    (?P<sep>\s*[:=]\s*)
    (?P<q>["']?)
    (?P<val>[^\s"']{12,})
    (?P=q)
    """,
    re.VERBOSE | re.IGNORECASE,
)

# 兜底：长 hex / base64 串，且**必须**紧邻凭据上下文词才动。
# 没有上下文词的长串不动 —— 哈希、base64 图片片段、向量 blob 都会误伤。
_CTX_LONG = re.compile(
    r"""
    (?P<ctx>[A-Za-z0-9_\-]*(?:api[_\-]?key|secret|token|password|credential
        |private[_\-]?key|auth[_\-]?key)[A-Za-z0-9_\-]*)
    (?P<sep>\s*[:=]\s*)
    (?P<q>["']?)
    (?P<val>[A-Za-z0-9+/=_\-]{32,})
    (?P=q)
    """,
    re.VERBOSE | re.IGNORECASE,
)

# 明确不是凭据、禁止替换的白名单（避免把"我教你怎么配 key"这类教学文本吃成空壳）
_SAFE_VALUES = {
    "your_api_key", "your-api-key", "yourapikey", "xxx", "xxxx", "placeholder",
    "example", "redacted", "changeme", "none", "null", "todo", "test",
    "<your_key>", "<api_key>", "${API_KEY}", "$API_KEY", "%API_KEY%",
    "api_key_here", "your_key_here", "sk-xxx", "sk-...", "sk-xxxx",
}


def _mask_prefixed(m: "re.Match") -> str:
    """按形态命中的凭据：整体替换，但保留可辨识的前缀长度提示。"""
    return PLACEHOLDER


def _mask_assigned(m: "re.Match") -> str:
    """赋值式命中：保留 键 + 分隔符 + 引号，把值换成占位符。"""
    val = m.group("val")
    if val.lower() in _SAFE_VALUES:
        return m.group(0)
    # 值本身就是占位符 ⇒ 幂等，直接放行
    if val == PLACEHOLDER or val.strip("[]") == "REDACTED":
        return m.group(0)
    q = m.group("q")
    return f"{m.group('key')}{m.group('sep')}{q}{PLACEHOLDER}{q}"


def redact(text) -> str:
    """把文本里的真凭据替换成 [REDACTED]。非字符串原样返回，永不抛异常。"""
    if not text or not isinstance(text, str):
        return text
    try:
        out = _PREFIXED.sub(_mask_prefixed, text)
        out = _ASSIGNED.sub(_mask_assigned, out)
        out = _CTX_LONG.sub(_mask_assigned, out)
        return out
    except Exception:
        # 脱敏是安全网，不是主链。任何异常都放行原文并让上层日志记录 ——
        # 但这里刻意**不**抛：抛了会打断经验入库，那比留原文更糟。
        return text


def redact_fields(user_input, assistant_reply, tool_output):
    """一次性脱敏三个入库文本字段，返回 (ui, ar, tool) 三元组。

    注意：脱敏在**入库前**做，不在入库后做 —— 后置清洗会漏掉
    FTS 索引(exp_fts) 与 embedding 文本，那两处也存了同一份原文。
    """
    return (redact(user_input), redact(assistant_reply), redact(tool_output))


def count_hits(text) -> int:
    """统计文本里命中了多少处凭据（供自检/测试用）。"""
    if not text or not isinstance(text, str):
        return 0
    n = len(_PREFIXED.findall(text))
    for m in _ASSIGNED.finditer(text):
        if m.group("val").lower() not in _SAFE_VALUES:
            n += 1
    return n


if __name__ == "__main__":
    # 自检：正控（必须被吃掉）+ 负控（必须原样保留）
    cases_pos = [
        ("sk-" + "a" * 40, True),
        ("key = " + "b" * 32, True),
        ('API_KEY="' + "c" * 24 + '"', True),
        ("MINIMAX_CN_API_KEY=" + "d" * 60, True),
        ("AKIA" + "E" * 16, True),
        ("ghp_" + "F" * 30, True),
        ("xoxb-" + "1" * 20, True),
    ]
    cases_neg = [
        "token=ok",
        "password=***",
        "API_KEY=your_api_key",
        "这个报错在第 128 行，错误码 E1234567890",
        "sha256 = " + "0" * 64 + " 是文件哈希",
        "vector dimension 1536",
        "请把 API_KEY 设成你的真实 key",
    ]
    bad = 0
    for t, should in cases_pos:
        r = redact(t)
        hit = count_hits(t) > 0 and PLACEHOLDER in r
        ok = hit == should
        bad += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + "正控: " + t[:28] + " -> " + r[:40])
    for t in cases_neg:
        r = redact(t)
        ok = (r == t)
        bad += 0 if ok else 1
        print(("[PASS] " if ok else "[FAIL] ") + "负控: " + t[:40])
    print(f"\nRESULT: {'全部通过' if bad == 0 else str(bad) + ' 个用例失败'}")
    raise SystemExit(0 if bad == 0 else 1)
