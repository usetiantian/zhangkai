#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""蓝莓版 skill 散文体检器（blueberry_skill_lint.py）

借鉴机制来源：itsthecsguy/ratchet（MIT License, https://github.com/itsthecsguy/ratchet）
借鉴的是**机制**，不是代码（守则第 8 条：拆 → 换 → 融）。

ratchet 的核心主张（README 原话）："Typecheck your skills" ——
散落在 markdown 里的散文规则（"never do X"）如果没有对应的可执行检查，
就等于没写。它把这类句子标成 W102 "unchecked claim"，并用 W103/W105
检查引用是否失效。

本脚本把它移植到我们的栈：
  Rust 正则 → Python stdlib re
  ratchet CLI   → 单文件 Python（无第三方依赖，Windows 也能跑）
  ratchet 判据语义 → 同一套语义（句首祈使 / 条件从句不算指令）

我们的栈里真正要治的病：
  蓝莓的 MEMORY.md 与 160 个 SKILL.md 里堆满了"必须/禁止/一律"式铁律，
  但绝大多数**没有任何机器检查**——它们只在下一次会话被读一遍。
  这正是 MEMORY 里「判据绿 ≠ live 生效」的近亲：
  散文写了 ≠ 会执行。本脚本把"只有散文、没有机器检查"的铁律点名出来。

用法：
    python blueberry_skill_lint.py --root <skills_dir> [--json out.json] [--md out.md]
    python blueberry_skill_lint.py --root <skills_dir> --only R102,R110

退出码：0 = 无 error 级发现；1 = 有 error 级发现；2 = 运行错误。
只读：本脚本**只读** skills/，绝不写、不删、不改。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field, asdict
from typing import Iterable

# --------------------------------------------------------------------------
# 常量表（对应 ratchet 的语义表）
# --------------------------------------------------------------------------

# 祈使引导词：绝对词出现在这些词之后，仍然是在对读者下指令
# （对应 ratchet prose.rs 的 IMPERATIVE_LEADS）
IMPERATIVE_LEADS = {
    "and", "or", "but", "then", "so", "must", "should", "shall", "please",
    "also", "instead", "otherwise", "therefore", "thus", "yet", "just",
    "simply", "absolutely", "to", "we", "agents", "agent", "claude", "codex",
    "你", "我们", "它", "这", "那",
}

# 条件词：这些词开头的从句是"条件/原因"，不是"指令"
# （对应 ratchet prose.rs 的 CONDITION_OPENERS / CONDITION_WORDS）
CONDITION_WORDS = {
    "if", "when", "whenever", "unless", "while", "because", "since", "until",
    "如果", "若", "假如", "要是", "当", "一旦", "因为", "由于", "直到",
}

# 中文绝对词 → 语气强度
CN_ABSOLUTES = {
    "必须": "must", "禁止": "never", "严禁": "never", "绝不": "never",
    "不可": "never", "不许": "never",
    "一定要": "must", "务必": "must", "务必先": "must", "必须先": "must",
    "一律": "always", "总是": "always", "永远": "always",
    "务必不要": "never", "只能": "only", "只能改": "only",
}
# 弱绝对词：高频出现在**描述**里（"不能用全屏平均（信号太弱）"），不是下指令。
# 第一版把它们当铁律 ⇒ 1022 条噪音 ⇒ 没信号。单独列出来，只在"强祈使位置"才报。
CN_WEAK_ABSOLUTES = {"不要": "never", "不能": "never", "应该": "should", "应当": "should"}

# 英文绝对词
EN_ABSOLUTES = {
    "never": "never", "always": "always", "must": "must", "shall": "must",
    "required": "must", "do not": "never", "don't": "never",
    "cannot": "never",
}
# 英文弱绝对词：only/should 多用于描述与建议，不是硬指令。
EN_WEAK_ABSOLUTES = {"only": "only", "should": "should"}

# 「有机器检查」的锚点：出现任意一个 ⇒ 这条铁律有配套的机器检查
ANCHOR_PATTERNS = [
    re.compile(r"(?:^|[\s/\\])[A-Za-z0-9_\-./]+\.(?:py|sh|ps1|bat|mjs|cjs|js)\b"),   # 脚本文件
    re.compile(r"\b_?prove_[A-Za-z0-9_]+"),                     # 判据命名约定
    re.compile(r"\bverify_[A-Za-z0-9_]+"),
    re.compile(r"\bcheck_[A-Za-z0-9_]+"),
    re.compile(r"\bpython\s+[A-Za-z0-9_./\\-]+"),
    re.compile(r"\bbash\s+[A-Za-z0-9_./\\-]+"),
    re.compile(r"判据|验证方法|验证脚本|可跑|自检|回归"),            # 显式验证词
]

# 反向：明显是"举例/引用/标题"的地方不算铁律
EXAMPLE_MARKERS = ("例如", "比如", "举例", "e.g", "i.e.", "反例", "反面案例")

# 相对路径引用（用于 R103）
PATH_REF = re.compile(
    r"(?<![\w/\\])((?:references|scripts|assets|templates|examples|tools)/[A-Za-z0-9_\-./]+\.(?:md|py|sh|ps1|json|ya?ml|mjs|js|txt))"
)
# 裸文件名引用，如 references/foo.md 之外的 `foo.md`
BARE_REF = re.compile(
    r"(?<![\w/\\.])([A-Za-z0-9_\-]+\.(?:md|py|sh|ps1|json|ya?ml))"
)
# markdown 链接
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


# --------------------------------------------------------------------------
# 数据结构
# --------------------------------------------------------------------------

@dataclass
class Finding:
    rule: str
    severity: str          # error | warn | info
    skill: str             # skill 目录相对路径
    line: int
    message: str
    quote: str = ""

@dataclass
class Stats:
    skills: int = 0
    files: int = 0
    errors: int = 0
    warns: int = 0
    infos: int = 0
    by_rule: dict = field(default_factory=dict)


# --------------------------------------------------------------------------
# 工具函数
# --------------------------------------------------------------------------

def mask_code(line: str) -> str:
    """把行内 code span 的内容用空格替换（同字节长度），使代码不被当成散文读。

    移植自 ratchet prose.rs::mask_code。
    """
    if "`" not in line:
        return line
    out = list(line)
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "`":
            start = i
            while i < n and line[i] == "`":
                i += 1
            length = i - start
            # 找到下一个长度相同的反引号串
            j = i
            while j < n:
                if line[j] == "`":
                    k = j
                    while k < n and line[k] == "`":
                        k += 1
                    if k - j == length:
                        break
                    j = k
                else:
                    j += 1
            if j < n:
                for idx in range(start + length, j):
                    out[idx] = " "
                i = j + length
                continue
        i += 1
    return "".join(out)


def split_sentences(text: str) -> Iterable[tuple[int, str]]:
    """粗切句：返回 (行号, 句文本)。中英标点都切。"""
    line_no = 1
    buf = ""
    start_line = 1
    for ch in text:
        if ch == "\n":
            if buf.strip():
                yield (start_line, buf.strip())
            buf = ""
            start_line = line_no + 1
            line_no += 1
            continue
        buf += ch
        if ch in "。！？!?；;\n":
            if buf.strip():
                yield (start_line, buf.strip())
            buf = ""
            start_line = line_no
    if buf.strip():
        yield (start_line, buf.strip())


def clause_before(text: str, at: int) -> str:
    """取 at 之前同一从句内的文字（中文按标点切，英文按逗号分号等）。"""
    before = text[:at]
    seps = "，,；;：:（(）)、!！?？。\n—–"
    start = 0
    for i in range(len(before) - 1, -1, -1):
        if before[i] in seps:
            start = i + 1
            break
    return before[start:]


def has_anchor(context: str) -> bool:
    return any(p.search(context) for p in ANCHOR_PATTERNS)


def skill_has_machine_check(skill_dir: str) -> bool:
    """这个 skill 目录里有没有配套的机器检查（脚本 / 判据）。

    关键修正（2026-W49 实测）：锚点不能只看"同一行附近"。
    真实情况是：铁律写在 SKILL.md 里，判据脚本放在 skill 自己的 scripts/ 下
    （如 anti-double-take-evidence/scripts/read_write_gate.py）。
    只看同行上下文 ⇒ 误报"没有机器检查"，而其实有 ⇒ 噪声淹没真信号。

    判定：skill 目录下存在 scripts/ 且里面有可执行脚本，或存在 prove/verify/check 命名的文件。
    """
    try:
        entries = os.listdir(skill_dir)
    except OSError:
        return False
    if "scripts" in entries:
        sdir = os.path.join(skill_dir, "scripts")
        try:
            files = os.listdir(sdir)
        except OSError:
            files = []
        for fn in files:
            if fn.endswith((".py", ".sh", ".ps1", ".mjs", ".js")):
                return True
    for fn in entries:
        low = fn.lower()
        if any(k in low for k in ("prove", "verify", "check", "lint", "gate", "audit")):
            return True
    return False


# 中文散文里，"X 必须…" 这种从句中间出现的绝对词，多半是描述而不是下指令。
# 只认这几种高精确度祈使形态，避免把整篇文档染成噪音（第一版 1906 条 ⇒ 没信号）：
#   (a) 绝对词开句（从句在它之前是空的）
#   (b) 绝对词前是祈使引导词（要/得/应/需/请/切记/记住/务必/才）
#   (c) 绝对词前是时间/方位状语结尾（…之前/之后/时/中/里/上）——"改文件之前必须备份"
CN_IMPERATIVE_LEADS = ("要", "得", "应", "需", "请", "切记", "记住", "务必", "才")
CN_STATE_SUFFIX = ("前", "后", "时", "中", "里", "上", "内", "外", "起", "完")
# 只有这些绝对词配 (c) 成立（"之前禁止"是祈使；"之前不能"也是）
CN_HARD_WORDS = ("必须", "禁止", "严禁", "不能", "不要", "不可", "绝不", "务必")


# 解释性句子的标记：这一句在**解释原因/推导结论**，不是在下指令。
# "不能用全屏平均（被 HUD 稀释）⇒ 区域平均差 90+ 才判得住" 是分析，不是铁律。
EXPLANATORY_MARKERS = (
    "⇒", "→", "=>", "所以", "因此", "因为", "由于", "原因是", "原因：",
    "这样", "于是", "可见", "说明", "意思是", "换句话说", "也就是说",
    "即：", "即:", "——", "也就是说",
)


def _is_explanatory(line: str) -> bool:
    """这一行是不是在解释/推导（而不是在下指令）。"""
    return any(m in line for m in EXPLANATORY_MARKERS)


def is_strong_imperative(before: str, word: str = "") -> bool:
    """强祈使位置：绝对词处于从句开头，或前面是引导词。

    弱绝对词（不要/不能/应该）只有落在这种位置才算"下指令"，
    否则像"不能用全屏平均（信号太弱）"这种描述句会被误判成铁律。
    """
    b = before.strip()
    if not b:
        return True
    stripped = re.sub(r"^[\s>\-\*\|+]*\d+[\.\)、]?\s*", "", b)
    stripped = stripped.lstrip("> \t*|-•·")
    if not stripped.strip("`").strip():
        return True
    if any(stripped.endswith(lead) for lead in CN_IMPERATIVE_LEADS):
        return True
    return False


def is_imperative_clause(before: str, word: str = "") -> bool:
    """绝对词出现的位置是否构成祈使（下指令，而不是描述事实）。"""
    b = before.strip()
    # (a) 开句
    if not b:
        return True
    # 去掉 markdown 列表符号 / 序号
    stripped = re.sub(r"^[\s>\-\*\+|]*\d+[\.\)、]?\s*", "", b)
    stripped = stripped.lstrip("> \t*|-•·")
    # 只剩代码 span 的定界符（`）⇒ 代码 span 开了这个从句 ⇒ 绝对词在从句开头
    if stripped.strip("`").strip() == "":
        return True
    if not stripped:
        return True
    # (b) 祈使引导词
    if any(stripped.endswith(lead) for lead in CN_IMPERATIVE_LEADS):
        return True
    # (c) 时间/方位状语 + 强绝对词
    if word in CN_HARD_WORDS and stripped.endswith(CN_STATE_SUFFIX):
        return True
    return False


# --------------------------------------------------------------------------
# R102：unchecked claim（散文铁律没有机器检查）
# --------------------------------------------------------------------------

def check_r102(path: str, rel_skill: str, lines: list[str], findings: list[Finding],
               skill_dir: str | None = None) -> None:
    # skill 级机器检查存在 ⇒ 本 skill 的散文铁律默认有配套检查，不再逐行追问
    skill_level_anchor = bool(skill_dir) and skill_has_machine_check(skill_dir)
    in_code_block = False
    for idx, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        if not stripped:
            continue
        masked = mask_code(raw)
        low = masked.lower()
        # 取上下文：本行 + 后两行（验证方法常写在下一行）
        ctx = "\n".join(lines[idx - 1: idx + 2])

        for cn_word, kind in list(CN_ABSOLUTES.items()) + list(CN_WEAK_ABSOLUTES.items()):
            weak = cn_word in CN_WEAK_ABSOLUTES
            for m in re.finditer(re.escape(cn_word), masked):
                pos = m.start()
                quote = masked.strip()
                if any(x in quote for x in EXAMPLE_MARKERS):
                    continue
                if _is_explanatory(quote):
                    continue
                before = clause_before(masked, pos)
                if not is_imperative_clause(before, cn_word):
                    continue
                if weak and not is_strong_imperative(before, cn_word):
                    # 弱绝对词只在"强祈使位置"（开句 / 引导词 / 状态状语+强词）才算指令
                    continue
                if any(w in before.strip().lower() for w in CONDITION_WORDS):
                    continue
                if not has_anchor(ctx) and not skill_level_anchor:
                    findings.append(Finding(
                        rule="R102", severity="warn", skill=rel_skill, line=idx,
                        message=(f"散文铁律「{cn_word}」没有配套的机器检查"
                                 f"（同一处附近找不到脚本/判据/验证方法锚点）"),
                        quote=quote[:160],
                    ))

        for en_word, kind in list(EN_ABSOLUTES.items()) + list(EN_WEAK_ABSOLUTES.items()):
            weak = en_word in EN_WEAK_ABSOLUTES
            for m in re.finditer(r"\b" + re.escape(en_word) + r"\b", low):
                pos = m.start()
                quote = masked.strip()
                if any(x in quote.lower() for x in EXAMPLE_MARKERS):
                    continue
                if _is_explanatory(quote):
                    continue
                before = clause_before(masked, pos).strip().lower()
                words = re.findall(r"[a-z']+", before)
                lead = words[-1] if words else ""
                is_condition = any(w in CONDITION_WORDS for w in words[-3:])
                # 句首 ⇒ 祈使；前面是祈使引导词 ⇒ 祈使；否则视为描述
                imperative = (not before.strip()) or (lead in IMPERATIVE_LEADS)
                if weak and not imperative:
                    continue
                if imperative and not is_condition and not has_anchor(ctx) and not skill_level_anchor:
                    findings.append(Finding(
                        rule="R102", severity="warn", skill=rel_skill, line=idx,
                        message=f"散文铁律「{en_word}」没有配套的机器检查",
                        quote=quote[:160],
                    ))


# --------------------------------------------------------------------------
# R103 / R105：引用失效
# --------------------------------------------------------------------------

def check_refs(path: str, rel_skill: str, lines: list[str], skill_dir: str,
               findings: list[Finding], file_index: set[str] | None = None) -> None:
    for idx, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if stripped.startswith("```"):
            continue
        for m in PATH_REF.finditer(raw):
            rel = m.group(1)
            if not os.path.exists(os.path.join(skill_dir, rel.replace("/", os.sep))):
                # 跨 skill / 跨目录引用是合法的：别的 skill 目录、或生产 scripts/ 下可能真有
                if file_index and _exists_elsewhere(file_index, rel):
                    continue
                # 路径基准判定（本轮实测得出的关键区分）：
                #   该 skill **自己拥有** scripts/ references/ templates/ tools/ 目录
                #     ⇒ 引用本该在里面 ⇒ 缺失 = 真硬伤（error）
                #   该 skill **没有**这个目录
                #     ⇒ 引用指向别的项目 / 上游仓库 / 占位示例 ⇒ 不能算坏引用（warn）
                head = rel.split("/")[0]
                self_owned = os.path.isdir(os.path.join(skill_dir, head.replace("/", os.sep)))
                # 叙述性引用：讲历史、讲反面案例、给占位文件名 ⇒ 不是坏引用
                narrative = _is_narrative_ref(stripped)
                # 显式声明路径基准在别处（"项目根下"/"项目内"/"skill 自带的 X 会去 … 找"）
                #   ⇒ 该引用不属于本 skill ⇒ 不能判 error
                foreign_base = _is_foreign_base_ref(stripped)
                hard = self_owned and not narrative and not foreign_base
                findings.append(Finding(
                    rule="R103",
                    severity="error" if hard else "warn",
                    skill=rel_skill, line=idx,
                    message=(f"引用了不存在的文件：{rel}"
                             + ("" if hard else "（本 skill 无该目录" if not self_owned
                                else "　叙述性/占位引用）") + "，未计入 error"),
                    quote=stripped[:160],
                ))
        for m in MD_LINK.finditer(raw):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            # 只把"看起来像路径"的链接当链接：Go 示例里的 [x](err) / [slice []T, target T]
            # 是泛型签名，不是文件引用（第一版 28 条里绝大多数是这类假阳性）
            if any(ch in target for ch in " \t()[]{}\",="):
                continue
            if not re.search(r"[./]", target) and not re.search(r"\.[A-Za-z0-9]{1,5}$", target):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            cand = target if target.startswith("/") else os.path.join(skill_dir, target.replace("/", os.sep))
            if not os.path.exists(cand):
                findings.append(Finding(
                    rule="R105", severity="error", skill=rel_skill, line=idx,
                    message=f"markdown 链接失效：{target}", quote=stripped[:160],
                ))


# 叙述性引用的语境标记：讲历史 / 反面案例 / 占位文件名 ⇒ 引用"不存在"是正常的
NARRATIVE_MARKERS = (
    "反面案例", "反面", "历史", "曾经", "当年", "旧版", "已删", "已废",
    "占位", "例如", "比如", "举例", "格式如", "形如", "形如", "模板", "模板如",
    "XX", "yy", "ZZ", "文件名如", "命名为", "改名为", "改名为",
)


# 路径基准在别处的显式声明 ⇒ 该引用不属于本 skill
FOREIGN_BASE_MARKERS = (
    "项目根", "项目内", "项目自带", "工程根", "仓库根",
    "skill 自带的", "会自动去", "去项目", "在项目",
    "（另一个项目", "别的项目", "外部项目", "上游仓库", "上游项目",
)


def _is_foreign_base_ref(line: str) -> bool:
    """这一行是否显式声明了路径基准不在本 skill 内。"""
    return any(m in line for m in FOREIGN_BASE_MARKERS)


def _is_narrative_ref(line: str) -> bool:
    """这一行是不是在叙述（讲历史/反面案例/给占位文件名）而不是在真引用。"""
    low = line.lower()
    if any(m in line for m in NARRATIVE_MARKERS):
        return True
    # 占位文件名：xxx / XX-YY / your-xxx
    if re.search(r"[Xx]{2,}[-_]?[Yy]{2,}|\bXXX\b|\byour[_-]", low):
        return True
    return False


def build_file_index(roots: list[str]) -> set[str]:
    """一次性索引所有文件名，供 R103 跨目录判定用。

    第一版每次引用都全树 walk ⇒ O(n²) ⇒ 160 个 skill 跑 180s 超时。
    改成一次建索引 ⇒ O(n)。这是「工具必须真能跑」的底线。
    """
    index: set[str] = set()
    for root in roots:
        if not os.path.isdir(root):
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames
                           if d not in (".git", "__pycache__", ".archive", "node_modules",
                                        "_backups", "cache", "evolution")]
            for fn in filenames:
                index.add(fn)
                index.add(fn.replace("\\", "/"))
    return index


def _exists_elsewhere(index: set[str], rel: str) -> bool:
    """跨 skill / 跨目录引用是否真实存在（用预建索引，不走磁盘）。"""
    tail = rel.replace("\\", "/").split("/")[-1]
    if not tail:
        return False
    return tail in index


# --------------------------------------------------------------------------
# R110/R111：frontmatter
# --------------------------------------------------------------------------

def parse_frontmatter(text: str) -> dict:
    m = FRONTMATTER.match(text)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.strip().startswith("#"):
            k, _, v = line.partition(":")
            out[k.strip()] = v.strip().strip("'\"")
    return out


# --------------------------------------------------------------------------
# R114：凭据 / 本机路径泄漏（借鉴 make-the-film 的 check_skill.py 机制）
# --------------------------------------------------------------------------
# 借鉴来源：JamesDimachkie/make-the-film（Apache-2.0）的 .github/scripts/check_skill.py
#   HYGIENE_PATTERNS：扫 tracked 文本里的 Windows 用户路径、macOS/Linux home 路径、
#   GitHub token、私钥块。本机落地为同机制 + 加本地 token 前缀。
# 机制借鉴，不搬代码（守则第 8 条）。
# 路径类泄漏：**只报别人的路径**。
# 自己机器的绝对路径在 skill 里是正常且必要的（agent 要用绝对路径），
# 第一版把本机路径也报出来 ⇒ 26 个 error 全是噪音 ⇒ 规则等于没用。
# 真问题只有两种：① 别人的用户名 ② 凭据。
HYGIENE_PATH_PATTERNS = [
    (re.compile(r"[A-Za-z]:\\Users\\(?!\d{3,})[^\\\s\"']+"), "他人 Windows 用户路径"),
    (re.compile(r"/Users/(?!\d{3,})[A-Za-z0-9._-]+/"), "他人 macOS 用户路径"),
    (re.compile(r"/home/(?!\d{3,})[A-Za-z0-9._-]+/"), "他人 Linux home 路径"),
]
# 凭据类：无论在谁的路径下都必须报
HYGIENE_SECRET_PATTERNS = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "OpenAI 风格 API key"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"), "私钥块"),
    (re.compile(r"(?i)(?:api[_-]?key|secret|token|password)\s*[=:]\s*"
                r"['\"][A-Za-z0-9_\-]{16,}['\"]"), "疑似硬编码凭据"),
]
HYGIENE_PATTERNS = HYGIENE_PATH_PATTERNS + HYGIENE_SECRET_PATTERNS
# 明显是示例/占位/脱敏的，不报
HYGIENE_PLACEHOLDER = (
    "[REDACTED]", "YOUR_", "your-", "xxx", "XXX", "<your", "example.com",
    "sk-proj-...", "ghp_xxx", "示例", "占位", "placeholder", "C:\\Users\\...",
)


def check_hygiene(path: str, rel_skill: str, text: str, findings: list[Finding]) -> None:
    """R114：文本里泄漏了他人的本机路径或任何凭据 ⇒ error（必须处理）。"""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if any(p in line for p in HYGIENE_PLACEHOLDER):
            continue
        for rx, label in HYGIENE_PATTERNS:
            m = rx.search(line)
            if not m:
                continue
            findings.append(Finding(
                rule="R114", severity="error", skill=rel_skill, line=lineno,
                message=f"疑似泄漏{label}：{m.group(0)[:60]}",
                quote=line.strip()[:160],
            ))


# --------------------------------------------------------------------------
# R115：已移除（第一版太脆，误报多）—— 记录在案，别重新发明
# --------------------------------------------------------------------------
# 原意：借鉴 make-the-film 的 check_line_count_sync（README 声称 N 行 vs 实际行数）。
# 实测在本机不可靠：`SKILL.md <500 行` 是**阈值**不是"自称行数"，
# 500 被当成声明行数 ⇒ 误报。中文文档里数字的用途无法从字面区分，
# 与其做一个半对的规则，不如不做。
# 若要复活：必须限定在"本文件共 N 行"这类明确措辞，并写负控。


def check_frontmatter(path: str, rel_skill: str, text: str, dir_name: str,
                      findings: list[Finding]) -> dict:
    fm = parse_frontmatter(text)
    if not fm:
        findings.append(Finding(
            rule="R111", severity="error", skill=rel_skill, line=1,
            message="SKILL.md 缺少 YAML frontmatter",
        ))
        return fm
    name = fm.get("name")
    if not name:
        findings.append(Finding(
            rule="R110", severity="error", skill=rel_skill, line=1,
            message="frontmatter 缺少 name",
        ))
    elif name != dir_name:
        findings.append(Finding(
            rule="R110", severity="error", skill=rel_skill, line=1,
            message=f"frontmatter name({name}) 与目录名({dir_name}) 不一致",
        ))
    desc = fm.get("description", "")
    if len(desc) > 200:
        findings.append(Finding(
            rule="R113", severity="warn", skill=rel_skill, line=1,
            message=f"description 长度 {len(desc)} > 200（索引里会被截断）",
        ))
    return fm


# --------------------------------------------------------------------------
# 主流程
# --------------------------------------------------------------------------

def iter_skills(root: str):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__", ".archive")]
        if "SKILL.md" in filenames:
            yield dirpath


def lint(root: str, only: set[str] | None = None) -> tuple[list[Finding], Stats]:
    findings: list[Finding] = []
    stats = Stats()
    seen_names: dict[str, str] = {}

    # 一次性索引（跨目录引用判定用），避免 O(n²)
    file_index: set[str] = set()
    if only is None or "R103" in only:
        roots = [root, os.path.dirname(os.path.abspath(root))]
        file_index = build_file_index(roots)

    for skill_dir in iter_skills(root):
        rel_skill = os.path.relpath(skill_dir, root).replace(os.sep, "/")
        skill_file = os.path.join(skill_dir, "SKILL.md")
        text = open(skill_file, encoding="utf-8", errors="replace").read()
        lines = text.splitlines()
        stats.skills += 1
        stats.files += 1
        dir_name = os.path.basename(skill_dir)

        fm = check_frontmatter(skill_file, rel_skill, text, dir_name, findings)
        name = fm.get("name")
        if name:
            if name in seen_names:
                findings.append(Finding(
                    rule="R112", severity="error", skill=rel_skill, line=1,
                    message=f"skill name 重复：{name}（另一处：{seen_names[name]}）",
                ))
            else:
                seen_names[name] = rel_skill

        if only is None or "R102" in only:
            check_r102(skill_file, rel_skill, lines, findings, skill_dir)
        if only is None or {"R103", "R105"} & only:
            check_refs(skill_file, rel_skill, lines, skill_dir, findings, file_index)
        if only is None or "R114" in only:
            check_hygiene(skill_file, rel_skill, text, findings)

    # 过滤
    if only:
        findings = [f for f in findings if f.rule in only]
    for f in findings:
        stats.errors += f.severity == "error"
        stats.warns += f.severity == "warn"
        stats.infos += f.severity == "info"
        stats.by_rule[f.rule] = stats.by_rule.get(f.rule, 0) + 1
    findings.sort(key=lambda f: (f.rule, f.skill, f.line))
    return findings, stats


def render_md(findings: list[Finding], stats: Stats, root: str) -> str:
    out = [f"# skill 散文体检报告（blueberry_skill_lint）", "",
           f"- 扫描根：`{root}`",
           f"- skill 数：{stats.skills}　发现：error {stats.errors} / warn {stats.warns} / info {stats.infos}",
           f"- 按规则：{stats.by_rule}", ""]
    if not findings:
        out.append("**无发现。**")
        return "\n".join(out)
    by_skill: dict[str, list[Finding]] = {}
    for f in findings:
        by_skill.setdefault(f.skill, []).append(f)
    for skill in sorted(by_skill):
        fs = by_skill[skill]
        out.append(f"## {skill}（{len(fs)}）")
        for f in fs:
            out.append(f"- **{f.rule}** L{f.line} — {f.message}")
            if f.quote:
                out.append(f"  > {f.quote}")
        out.append("")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="蓝莓版 skill 散文体检器（借鉴 ratchet 机制）")
    ap.add_argument("--root", required=True, help="skills 根目录")
    ap.add_argument("--json", dest="json_out", help="JSON 输出路径")
    ap.add_argument("--md", dest="md_out", help="Markdown 报告输出路径")
    ap.add_argument("--only", default="", help="只跑指定规则，逗号分隔，如 R102,R110")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.root):
        print(f"[ERROR] 根目录不存在：{args.root}", file=sys.stderr)
        return 2
    only = {r.strip() for r in args.only.split(",") if r.strip()} or None
    findings, stats = lint(args.root, only)

    if args.json_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.json_out)), exist_ok=True)
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump({"root": args.root, "stats": asdict(stats),
                       "findings": [asdict(x) for x in findings]},
                      f, ensure_ascii=False, indent=1)
    if args.md_out:
        os.makedirs(os.path.dirname(os.path.abspath(args.md_out)), exist_ok=True)
        with open(args.md_out, "w", encoding="utf-8") as f:
            f.write(render_md(findings, stats, args.root))

    print(f"[SKILL-LINT] skills={stats.skills} error={stats.errors} warn={stats.warns} rules={stats.by_rule}")
    for f in findings[:12]:
        print(f"  {f.rule} {f.skill}:{f.line} {f.message}")
    if len(findings) > 12:
        print(f"  ... 其余 {len(findings)-12} 条见报告文件")
    return 1 if stats.errors else 0


if __name__ == "__main__":
    sys.exit(main())
