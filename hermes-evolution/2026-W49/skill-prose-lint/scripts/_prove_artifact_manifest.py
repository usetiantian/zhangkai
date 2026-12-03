#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""blueberry_artifact_manifest.py 的判据

每个判据都必须是**可证伪**的：断言错误原因，不是"没报错就算过"。
每条都带负向控制（关掉关键行为 ⇒ 必须报红）。

跑法：
    python _prove_artifact_manifest.py
"""

from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import blueberry_artifact_manifest as M  # noqa: E402

CASES: list = []


def case(fn):
    CASES.append(fn)
    return fn


def write(path: str, text: str, newline: str = "\n") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text.replace("\n", newline))


@case
def test_positive_same_content_same_hash():
    """正控：两份内容完全相同的文件 ⇒ 哈希必须相同（锚的意义）。"""
    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "a.txt")
        b = os.path.join(tmp, "b.txt")
        write(a, "行一\n行二\n")
        write(b, "行一\n行二\n")
        ha, _ = M.canonical_hash(a)
        hb, _ = M.canonical_hash(b)
        assert ha == hb, f"同内容应同哈希: {ha} != {hb}"


@case
def test_positive_changed_byte_changes_hash():
    """正控：内容动一个字节 ⇒ 哈希必须变（否则锚形同虚设）。"""
    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "a.txt")
        write(a, "行一\n行二\n")
        before, _ = M.canonical_hash(a)
        write(a, "行一\n行二改\n")
        after, _ = M.canonical_hash(a)
        assert before != after, "改一个字节哈希却没变 ⇒ 锚失效"


@case
def test_negative_control_crlf_is_normalized():
    """负控：CRLF 与 LF 的差异**不得**改哈希（否则清单会因换行符频繁失效）。"""
    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "a.txt")
        b = os.path.join(tmp, "b.txt")
        write(a, "行一\n行二\n", newline="\n")
        write(b, "行一\n行二\n", newline="\r\n")
        ha, _ = M.canonical_hash(a)
        hb, _ = M.canonical_hash(b)
        assert ha == hb, f"换行符差异不该改哈希: {ha} != {hb}"


@case
def test_negative_control_trailing_space_normalized():
    """负控：行尾空白差异不得改哈希。"""
    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "a.txt")
        b = os.path.join(tmp, "b.txt")
        write(a, "行一\n行二\n")
        write(b, "行一  \n行二\n")
        ha, _ = M.canonical_hash(a)
        hb, _ = M.canonical_hash(b)
        assert ha == hb, "行尾空白不该改哈希"


@case
def test_positive_binary_unchanged():
    """正控：二进制文件不做规范化（原样哈希），且不因含 NUL 崩掉。"""
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "x.bin")
        with open(p, "wb") as f:
            f.write(b"\x00\x01\x02\x03")
        h, n = M.canonical_hash(p)
        assert n == 4, f"字节数应原样保留，实际 {n}"
        assert len(h) == 64, "应为 sha256 hex"


@case
def test_positive_manifest_verify_detects_change():
    """正控：清单生成后改了文件 ⇒ verify 必须报红且退出码=1。"""
    with tempfile.TemporaryDirectory() as tmp:
        d = os.path.join(tmp, "artifacts")
        write(os.path.join(d, "a.md"), "内容一\n")
        write(os.path.join(d, "b.md"), "内容二\n")
        man_path = os.path.join(tmp, "manifest.json")
        assert M.main(["--root", d, "--out", man_path]) == 0, "生成清单应成功"
        write(os.path.join(d, "a.md"), "内容一被改了\n")
        rc = M.main(["--root", d, "--verify", man_path])
        assert rc == 1, f"改了内容应报红，实际 rc={rc}"
        ok, bad, _ = M.verify(d, man_path)
        assert not ok and any("a.md" in p for p in bad), f"应点名被改的文件，实际 {bad}"


@case
def test_negative_control_verify_detects_missing_and_added():
    """负控：删文件 / 加文件 ⇒ verify 必须报红（清单不是只查改动）。"""
    with tempfile.TemporaryDirectory() as tmp:
        d = os.path.join(tmp, "artifacts")
        write(os.path.join(d, "a.md"), "内容一\n")
        write(os.path.join(d, "b.md"), "内容二\n")
        man_path = os.path.join(tmp, "manifest.json")
        M.main(["--root", d, "--out", man_path])
        os.remove(os.path.join(d, "b.md"))
        assert M.main(["--root", d, "--verify", man_path]) == 1, "缺文件必须报红"
        write(os.path.join(d, "c.md"), "新增\n")
        assert M.main(["--root", d, "--verify", man_path]) == 1, "多文件必须报红"


@case
def test_negative_control_manifest_self_excluded():
    """负控：清单文件本身不得参与哈希（否则自引用，每次生成都"变"）。"""
    with tempfile.TemporaryDirectory() as tmp:
        d = os.path.join(tmp, "artifacts")
        write(os.path.join(d, "a.md"), "内容一\n")
        man_path = os.path.join(d, "manifest.json")
        M.main(["--root", d, "--out", man_path])
        m1 = json.load(open(man_path, encoding="utf-8"))
        assert "manifest.json" not in [e["path"] for e in m1["entries"]], \
            "清单把自己算进去了 ⇒ 自引用"
        # 再生成一次（此时目录里已存在 manifest.json）⇒ 汇总哈希必须不变
        m2 = json.load(open(man_path, encoding="utf-8"))
        M.main(["--root", d, "--out", man_path])
        m3 = json.load(open(man_path, encoding="utf-8"))
        assert m2["aggregate_sha256"] == m3["aggregate_sha256"], \
            "重复生成汇总哈希必须稳定（幂等）"


@case
def test_negative_control_aggregate_is_order_independent():
    """负控：汇总哈希与文件遍历顺序无关（顺序固定 ⇒ 可复现）。"""
    with tempfile.TemporaryDirectory() as tmp:
        d = os.path.join(tmp, "artifacts")
        write(os.path.join(d, "z.md"), "z\n")
        write(os.path.join(d, "a.md"), "a\n")
        m1 = M.build_manifest(d)
        m2 = M.build_manifest(d)
        assert m1["aggregate_sha256"] == m2["aggregate_sha256"], "两次构建汇总哈希必须一致"
        paths = [e["path"] for e in m1["entries"]]
        assert paths == sorted(paths), f"条目应按路径排序，实际 {paths}"


def main() -> int:
    passed = failed = 0
    for fn in CASES:
        try:
            fn()
            print(f"  PASS {fn.__name__}")
            passed += 1
        except AssertionError as exc:
            print(f"  FAIL {fn.__name__}: {exc}")
            failed += 1
        except Exception as exc:  # noqa: BLE001
            print(f"  ERROR {fn.__name__}: {type(exc).__name__}: {exc}")
            failed += 1
    print(f"[PROVE_ARTIFACT_MANIFEST] {passed} / {passed + failed} passed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
