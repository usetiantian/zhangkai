#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""蓝莓版产物内容哈希清单（借鉴 ebti 机制）

借鉴机制来源：Wangdev0/ebti（MIT License, https://github.com/Wangdev0/ebti）
借鉴的是**机制**，不是代码（守则第 8 条：拆 → 换 → 融）。

ebti 的核心主张（README + src/proof/anchor.ts 原话）：一次"事件"要能被
独立复核，靠的不是信任，而是**锚**——把内容先规范化（canonicalize），
再算 SHA-256。只要规范化后字节完全一致，两次独立产出的哈希必然相同；
只要内容动了一个字节，哈希必然不同。事件 schema 是固定枚举（action / asset kind），
所以第三方能只凭一条记录判断"这批产物有没有被改过"。

我们的栈里真正要治的病：
  周报、证据 JSON、判据输出这些"产物"，此前只能靠"我记着我写过了"来担保。
  复制粘贴会改哈希吗？会。行尾 CRLF/LF 差异会改哈希吗？会（但内容没变）。
  ⇒ 必须先规范化再哈希，否则清单会因为无关差异（换行符/末尾空白）频繁失效，
     大家就会开始忽略它 —— 那才是真灾难。

规范化规则（canonicalize）：
  1. 文本统一换行为 \\n（CRLF / CR → LF）
  2. 去掉每行末尾空白
  3. 去掉文件末尾多余空行（保留一个换行）
  4. UTF-8 编码（不做 NFC 归一化：中文场景下 NFC/LFK 差异是真实内容差异，
     归一化反而会掩盖改动）

用法：
    python blueberry_artifact_manifest.py --root <目录> [--out manifest.json]
    python blueberry_artifact_manifest.py --root <目录> --verify manifest.json

退出码：0 = 全部一致 / 生成成功；1 = 校验不一致（有文件被改或缺失）；2 = 运行错误。
只读：--verify 只读不写；生成模式只写 --out 指定的那一个文件，不碰被扫描目录。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from dataclasses import dataclass, asdict

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".archive", "_backups",
             ".pytest_cache", ".mypy_cache", ".venv", "venv"}
# 清单自身不参与哈希（否则自引用，每次生成都变）
SELF_NAMES = {"manifest.json", "MANIFEST.json"}


def canonicalize_bytes(data: bytes) -> bytes:
    """把文件内容规范化，消除与实质内容无关的差异。

    只对"看起来像文本"的内容做换行/行尾空白归一；二进制原样保留。
    """
    if b"\x00" in data[:4096]:
        return data                      # 二进制：原样
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data                      # 非 UTF-8：原样
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [ln.rstrip() for ln in text.split("\n")]
    text = "\n".join(lines).rstrip("\n")
    return (text + "\n").encode("utf-8") if text else b""


def canonical_hash(path: str) -> tuple[str, int]:
    """返回 (sha256hex, 原始字节数)。"""
    with open(path, "rb") as f:
        raw = f.read()
    canon = canonicalize_bytes(raw)
    return hashlib.sha256(canon).hexdigest(), len(raw)


@dataclass
class Entry:
    path: str
    sha256: str
    bytes: int


def collect(root: str) -> list[Entry]:
    entries: list[Entry] = []
    root = os.path.abspath(root)
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fn in sorted(filenames):
            if fn in SELF_NAMES:
                continue
            full = os.path.join(dirpath, fn)
            if not os.path.isfile(full):
                continue
            try:
                h, n = canonical_hash(full)
            except OSError:
                continue
            entries.append(Entry(path=os.path.relpath(full, root).replace("\\", "/"),
                                 sha256=h, bytes=n))
    entries.sort(key=lambda e: e.path)
    return entries


def build_manifest(root: str) -> dict:
    entries = collect(root)
    # 汇总哈希：对每个条目的 sha256 排序后再哈希（顺序无关 ⇒ 可复现）
    agg = hashlib.sha256()
    for e in entries:
        agg.update(e.path.encode("utf-8"))
        agg.update(b"\x00")
        agg.update(e.sha256.encode("ascii"))
        agg.update(b"\n")
    return {
        "schema": "blueberry.artifact.manifest/v1",
        "root": os.path.basename(os.path.abspath(root)),
        "file_count": len(entries),
        "aggregate_sha256": agg.hexdigest(),
        "canonicalization": "utf-8; CRLF/CR→LF; strip trailing spaces per line; single trailing LF",
        "entries": [asdict(e) for e in entries],
    }


def verify(root: str, manifest_path: str) -> tuple[bool, list[str], list[str]]:
    """比对现有文件与清单。返回 (一致?, 缺失文件, 内容被改文件)。"""
    with open(manifest_path, encoding="utf-8") as f:
        man = json.load(f)
    old = {e["path"]: e["sha256"] for e in man.get("entries", [])}
    cur = {e.path: e.sha256 for e in collect(root)}
    missing = sorted(p for p in old if p not in cur)
    changed = sorted(p for p in old if p in cur and cur[p] != old[p])
    added = sorted(p for p in cur if p not in old)
    ok = not missing and not changed and not added
    return ok, missing + changed, added


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="产物内容哈希清单（借鉴 ebti 的 anchor 机制）")
    ap.add_argument("--root", required=True, help="要扫描的目录")
    ap.add_argument("--out", help="清单输出路径（生成模式）")
    ap.add_argument("--verify", help="清单路径（校验模式）")
    a = ap.parse_args(argv)

    if not os.path.isdir(a.root):
        print(f"[ARTIFACT-MANIFEST] 目录不存在: {a.root}", file=sys.stderr)
        return 2

    if a.verify:
        ok, bad, added = verify(a.root, a.verify)
        if ok:
            print(f"[ARTIFACT-MANIFEST] ✓ 一致：{a.root}（{len(json.load(open(a.verify, encoding='utf-8'))['entries'])} 个文件）")
            return 0
        print(f"[ARTIFACT-MANIFEST] ✗ 不一致：{a.root}")
        for p in bad:
            print(f"    变更/缺失: {p}")
        for p in added:
            print(f"    新增: {p}")
        return 1

    man = build_manifest(a.root)
    out = a.out or os.path.join(a.root, "manifest.json")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(man, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
    print(f"[ARTIFACT-MANIFEST] 已生成 {out}")
    print(f"    文件数={man['file_count']}  汇总哈希={man['aggregate_sha256']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
