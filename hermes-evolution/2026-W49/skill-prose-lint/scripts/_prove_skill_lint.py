#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""判据：_prove_skill_lint.py —— 证明 blueberry_skill_lint 真在查，不是橡皮章。

铁律（来自 MEMORY / task-execution-methodology）：
  1. 判据必须能被证伪 ⇒ 必须有**负向控制**（扰动被测对象 ⇒ 同一判据必须报红）。
  2. 判据绝不改生产文件 ⇒ 所有扰动都在 tempfile 副本上做。
  3. 绿灯也要归因 ⇒ 预期失败的用例必须断言**错误原因**，不能只断言 rc != 0。

跑法：
    python _prove_skill_lint.py
退出码：0 = 全绿；1 = 有红。
"""

from __future__ import annotations

import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LINT = os.path.join(HERE, "blueberry_skill_lint.py")
sys.path.insert(0, HERE)

import blueberry_skill_lint as L  # noqa: E402

CASES = []


def case(fn):
    CASES.append(fn)
    return fn


def make_skill(root: str, name: str, body: str, desc: str = "测试用 skill") -> str:
    d = os.path.join(root, name)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "SKILL.md"), "w", encoding="utf-8") as f:
        f.write(f"---\nname: {name}\ndescription: {desc}\n---\n\n{body}\n")
    return d


def rules_of(findings):
    return {f.rule for f in findings}


# --------------------------------------------------------------------------
# 正控
# --------------------------------------------------------------------------

@case
def test_positive_detects_unchecked_claim():
    """正控：只有散文、没有机器检查的铁律 ⇒ 必须报 R102（warn 级：技术债不是坏引用）。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "改生产文件之前必须先备份。")
        findings, stats = L.lint(tmp)
        assert "R102" in rules_of(findings), f"期望 R102，实际 {rules_of(findings)}"
        r102 = [f for f in findings if f.rule == "R102"]
        assert all(f.severity == "warn" for f in r102), "R102 必须是 warn（技术债，不是坏引用）"
        assert stats.errors == 0, f"R102 单独不该产生 error，实际 errors={stats.errors}"


@case
def test_positive_broken_ref_is_error():
    """正控：坏引用必须是 error 级（否则 exit code 永远绿，等于没体检）。

    注意：error 只在**本 skill 自己拥有该目录**时成立（本 skill 有 scripts/ 目录，
    却引用了里面没有的文件）—— 这才是真硬伤。
    """
    with tempfile.TemporaryDirectory() as tmp:
        d = make_skill(tmp, "demo", "参考 references/gone.md。\n见 [x](references/nope.md)。")
        os.makedirs(os.path.join(d, "references"), exist_ok=True)   # 本 skill 自持 references/
        findings, stats = L.lint(tmp)
        assert {"R103", "R105"} <= rules_of(findings)
        assert stats.errors >= 2, f"坏引用应计入 error，实际 errors={stats.errors}"


@case
def test_hygiene_detects_leaked_token():
    """正控：skill 里写了 GitHub token ⇒ 必须报 error（R114）。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "配置 token：ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ012345")
        findings, stats = L.lint(tmp)
        r114 = [f for f in findings if f.rule == "R114"]
        assert r114, "泄漏的 token 必须被检出"
        assert r114[0].severity == "error", "凭据泄漏必须是 error"
        assert stats.errors >= 1


@case
def test_hygiene_detects_foreign_user_path():
    """正控：泄漏别人的 Windows 用户路径 ⇒ 必须报 error。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "见 C:\\Users\\someoneelse\\Desktop\\a.txt")
        findings, _ = L.lint(tmp)
        r114 = [f for f in findings if f.rule == "R114"]
        assert r114, "他人用户路径必须被检出"


@case
def test_hygiene_allows_own_path_and_placeholder():
    """负控：自己机器的路径与 [REDACTED] 占位 ⇒ 不得报。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo",
                   "路径 C:\\Users\\<本机用户名>\\AppData\\Local\\hermes；"
                   "凭据 [REDACTED]；示例 ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx。")
        findings, stats = L.lint(tmp)
        r114 = [f for f in findings if f.rule == "R114"]
        assert not r114, f"合法路径/占位不该报，实际 {[f.message for f in r114]}"


@case
def test_cross_project_ref_is_warn_only():
    """正控：本 skill 没有该目录 ⇒ 引用指向别的项目/上游 ⇒ 只报 warn，不污染 error。

    这是本轮实测得出的关键区分（37 条 R103 里绝大多数是跨项目引用，不是坏引用）。
    """
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "跑 `python scripts/check_all.py`（在另一个项目里）。")
        findings, stats = L.lint(tmp)
        r103 = [f for f in findings if f.rule == "R103"]
        assert r103, "跨项目引用也应被记录（warn 级）"
        assert all(f.severity == "warn" for f in r103), "跨项目引用必须是 warn"
        assert stats.errors == 0, f"跨项目引用不该计入 error，实际 errors={stats.errors}"


@case
def test_declared_foreign_base_is_warn_only():
    """负控：本 skill 自有 scripts/，但该行声明路径基准在项目根 ⇒ 不能判 error。

    回归事故：2026-W49 修 `script-to-novel-adaptation` 时，为了说清
    `check_chapter_hooks.py` 在项目根，句子写了"项目根下的 …"，
    结果规则把这一行当成 skill 自己的坏引用 ⇒ 误报 error。
    """
    with tempfile.TemporaryDirectory() as tmp:
        d = make_skill(tmp, "demo",
                       "承接检查跑项目根下的 `python scripts/check_chapter_hooks.py 正文`。")
        os.makedirs(os.path.join(d, "scripts"), exist_ok=True)   # 本 skill 自持 scripts/
        findings, stats = L.lint(tmp)
        r103 = [f for f in findings if f.rule == "R103"]
        assert r103, "该行仍应被记录"
        assert all(f.severity == "warn" for f in r103), \
            "声明了路径基准在项目根 ⇒ 只能 warn，不能 error"
        assert stats.errors == 0, f"实际 errors={stats.errors}"


@case
def test_positive_accepts_claim_with_anchor():
    """正控：有机器检查锚点的铁律 ⇒ 不该报 R102。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(
            tmp, "demo",
            "改生产文件之前必须先备份，跑 `python scripts/_prove_x.py` 验证。\n"
            "验证方法：python scripts/_prove_x.py",
        )
        findings, _ = L.lint(tmp)
        assert "R102" not in rules_of(findings), \
            f"有锚点却被误报：{[f.message for f in findings if f.rule=='R102']}"


@case
def test_positive_detects_broken_link():
    """正控：失效的 markdown 链接 ⇒ 必须报 R105。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "见 [明细](references/nope.md) 。")
        findings, _ = L.lint(tmp)
        assert "R105" in rules_of(findings), f"期望 R105，实际 {rules_of(findings)}"


@case
def test_positive_detects_stale_path():
    """正控：不存在的相对路径引用 ⇒ 必须报 R103。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "参考 references/gone.md 里的做法。")
        findings, _ = L.lint(tmp)
        assert "R103" in rules_of(findings), f"期望 R103，实际 {rules_of(findings)}"


@case
def test_positive_detects_name_mismatch():
    """正控：frontmatter name 与目录名不一致 ⇒ 必须报 R110。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "dirname", "正文。", desc="d")
        # 改 frontmatter 里的 name
        p = os.path.join(tmp, "dirname", "SKILL.md")
        txt = open(p, encoding="utf-8").read().replace("name: dirname", "name: othername")
        open(p, "w", encoding="utf-8").write(txt)
        findings, _ = L.lint(tmp)
        assert "R110" in rules_of(findings), f"期望 R110，实际 {rules_of(findings)}"


@case
def test_positive_detects_duplicate_name():
    """正控：两个目录同名 skill ⇒ 必须报 R112。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "a", "正文。")
        make_skill(tmp, "b", "正文。")
        for d in ("a", "b"):
            p = os.path.join(tmp, d, "SKILL.md")
            txt = open(p, encoding="utf-8").read().replace(f"name: {d}", "name: dup")
            open(p, "w", encoding="utf-8").write(txt)
        findings, _ = L.lint(tmp)
        assert "R112" in rules_of(findings), f"期望 R112，实际 {rules_of(findings)}"


# --------------------------------------------------------------------------
# 负向控制（扰动被测对象 ⇒ 同一判据必须报红）
# --------------------------------------------------------------------------

@case
def test_negative_control_disable_r102():
    """负控：把 R102 检查整块关掉 ⇒ 同一判据必须失败（证明判据真在查 R102）。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "改生产文件之前必须先备份。")
        findings, _ = L.lint(tmp)
        assert "R102" in rules_of(findings)

        # 扰动副本：把 R102 检查摘掉
        backup = L.lint.__globals__["check_r102"]
        try:
            L.lint.__globals__["check_r102"] = lambda *a, **k: None
            findings2, _ = L.lint(tmp)
            assert "R102" not in rules_of(findings2), \
                "扰动后仍然报 R102 ⇒ 判据没在查这个规则"
        finally:
            L.lint.__globals__["check_r102"] = backup
        # 复原后再跑一次，仍须报 R102
        findings3, _ = L.lint(tmp)
        assert "R102" in rules_of(findings3), "复原后没回到原行为"


@case
def test_negative_control_disable_refs():
    """负控：关掉引用检查 ⇒ R103/R105 必须消失 ⇒ 证明它们来自真实检查。"""
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "参考 references/gone.md，见 [x](references/nope.md)。")
        findings, _ = L.lint(tmp)
        assert {"R103", "R105"} <= rules_of(findings)
        backup = L.lint.__globals__["check_refs"]
        try:
            L.lint.__globals__["check_refs"] = lambda *a, **k: None
            findings2, _ = L.lint(tmp)
            assert not ({"R103", "R105"} & rules_of(findings2)), "扰动后仍报 ⇒ 判据没在查"
        finally:
            L.lint.__globals__["check_refs"] = backup


@case
def test_negative_control_mask_code():
    """负控：把 code span 屏蔽关掉 ⇒ 反引号里的绝对词会被当成散文 ⇒ 行为必须改变。

    这条测的是 mask_code 这个关键语义：写在代码里的 `必须` 不是散文铁律。
    夹具用行首代码 span，这样关掉屏蔽后绝对词处于祈使位置 ⇒ 必须被报出来。
    """
    with tempfile.TemporaryDirectory() as tmp:
        make_skill(tmp, "demo", "`必须`先备份再改生产。")
        findings_clean, _ = L.lint(tmp)
        backup = L.lint.__globals__["mask_code"]
        try:
            L.lint.__globals__["mask_code"] = lambda line: line
            findings_dirty, _ = L.lint(tmp)
            assert "R102" not in rules_of(findings_clean), "有 code span 时不该报 R102"
            assert "R102" in rules_of(findings_dirty), "关掉屏蔽后应当报 R102（证明屏蔽在起作用）"
        finally:
            L.lint.__globals__["mask_code"] = backup


@case
def test_negative_control_live_run_is_readonly():
    """负控：体检器不得写生产目录 ⇒ 跑完 live 后 SKILL.md 的 sha256 必须不变。"""
    import hashlib
    live = os.path.join(HERE, "..", "..", "..", "skills")
    live = os.path.abspath(live)
    if not os.path.isdir(live):
        return  # live 不在（测试从 staging 独立拷贝跑），跳过
    samples = []
    for dirpath, dirnames, filenames in os.walk(live):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__", ".archive")]
        if "SKILL.md" in filenames:
            samples.append(os.path.join(dirpath, "SKILL.md"))
        if len(samples) >= 25:
            break
    before = {p: hashlib.sha256(open(p, "rb").read()).hexdigest() for p in samples}
    L.lint(live)
    after = {p: hashlib.sha256(open(p, "rb").read()).hexdigest() for p in samples}
    assert before == after, "体检器改了生产文件 ⇒ 违反只读约定"


@case
def test_negative_control_performance():
    """负控：性能不得退化到 O(n²)。

    第一版 _exists_elsewhere 每次引用都全树 walk ⇒ 160 skill 跑 180s 超时。
    这条判据保证：改回慢实现 ⇒ 立刻红。
    """
    import time
    live = os.path.join(HERE, "..", "..", "..", "skills")
    live = os.path.abspath(live)
    if not os.path.isdir(live):
        return
    t0 = time.time()
    L.lint(live)
    dt = time.time() - t0
    assert dt < 30, f"体检耗时 {dt:.1f}s，超过 30s ⇒ 疑似退回 O(n²)"


def main() -> int:
    passed = failed = 0
    for fn in CASES:
        name = fn.__name__
        try:
            fn()
            print(f"  PASS {name}")
            passed += 1
        except AssertionError as e:
            print(f"  FAIL {name}: {e}")
            failed += 1
        except Exception as e:  # noqa: BLE001
            print(f"  ERROR {name}: {type(e).__name__}: {e}")
            failed += 1
    print(f"[PROVE_SKILL_LINT] {passed} / {passed+failed} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
