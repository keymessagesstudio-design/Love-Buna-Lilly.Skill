#!/usr/bin/env python3
"""sync_protocol.py - keep the ENLOOP Protocol identical wherever it is embedded.

The canonical text lives in love-buna-lilly/SKILL.md between two marker lines:
    <!-- ENLOOP-PROTOCOL:BEGIN v4 -->
    <!-- ENLOOP-PROTOCOL:END -->
A sibling skill adds those two lines once, where the protocol should sit. This script replaces
whatever sits between them in the target (markers included, so the version tag updates too).

Usage
  python sync_protocol.py --source love-buna-lilly/SKILL.md --target sibling/SKILL.md [--target ...]
  python sync_protocol.py --source love-buna-lilly/SKILL.md --target sibling/SKILL.md --check

Exit codes: 0 in sync or synced · 1 drift found (--check) · 2 a file is missing its marker pair
"""
import argparse
import re
import sys
from pathlib import Path

BLOCK = re.compile(r"<!-- ENLOOP-PROTOCOL:BEGIN (v\d+) -->.*?<!-- ENLOOP-PROTOCOL:END -->", re.S)


def main():
    parser = argparse.ArgumentParser(description="Sync the ENLOOP Protocol section into sibling skills.")
    parser.add_argument("--source", required=True, help="Love Buna Lilly SKILL.md holding the canonical protocol")
    parser.add_argument("--target", action="append", required=True, help="SKILL.md to update (repeatable)")
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()

    source = Path(args.source).read_text(encoding="utf-8")
    found = list(BLOCK.finditer(source))
    if len(found) != 1:
        print(f"source: expected exactly 1 protocol block, found {len(found)}")
        return 2
    canonical, version = found[0].group(0), found[0].group(1)

    status = 0
    for target in args.target:
        path = Path(target)
        text = path.read_text(encoding="utf-8")
        blocks = list(BLOCK.finditer(text))
        if len(blocks) != 1:
            print(f"{target}: expected 1 marker pair, found {len(blocks)} - add the BEGIN/END lines once")
            status = max(status, 2)
            continue
        current = blocks[0]
        if current.group(0) == canonical:
            print(f"{target}: in sync ({version})")
            continue
        if args.check:
            print(f"{target}: DRIFT (target {current.group(1)}, source {version})")
            status = max(status, 1)
            continue
        path.write_text(text[:current.start()] + canonical + text[current.end():], encoding="utf-8")
        print(f"{target}: synced to {version}")
    return status


if __name__ == "__main__":
    sys.exit(main())
