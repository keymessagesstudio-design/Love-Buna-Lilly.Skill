#!/usr/bin/env python3
"""release_check.py - pre-release checks for the Love Buna Lilly (formerly ENLOOP) skill folder.

Usage:  python scripts/release_check.py [path/to/enloop]   (default: the folder this script sits in)
Exit 1 if any check fails. Warnings do not block a release, but read them.
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # the checks that need it are reported as skipped
    yaml = None

OPTIONAL = {"references/ecosystem-local.md"}  # private overlay, absent from public builds


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    fails, warns, notes = [], [], []

    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        print("FAIL no YAML frontmatter")
        return 1
    meta = {}
    if yaml is None:
        warns.append("PyYAML missing: frontmatter checks skipped")
    else:
        meta = yaml.safe_load(match.group(1)) or {}

    if meta:
        if meta.get("name") != "love-buna-lilly":
            fails.append(f"name is {meta.get('name')!r}, expected 'love-buna-lilly'")
        desc = str(meta.get("description", "")).strip()
        notes.append(f"description: {len(desc)} / 1024 characters")
        if len(desc) > 1024:
            fails.append("description over 1024 characters")
        elif len(desc) > 900:
            warns.append("description over 900 characters - little headroom for new triggers")
        if "<" in desc or ">" in desc:
            fails.append("description contains angle brackets")
        if "ALWAYS use on EVERY" in desc:
            warns.append("the universal trigger phrase is back in the description")
        version = str((meta.get("metadata") or {}).get("version", ""))
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            fails.append(f"metadata.version missing or not semver: {version!r}")
        else:
            notes.append(f"version: {version}")
            major_minor = ".".join(version.split(".")[:2])
            stale = sorted({v for v in re.findall(r"trace · enloop (\d+\.\d+)", text) if v != major_minor})
            if stale:
                fails.append(f"trace lines say {', '.join(stale)} but metadata says {major_minor}")

    lines = text.count("\n")
    words = len(text.split())
    notes.append(f"SKILL.md: {lines} lines, {words} words (wc-style)")
    if lines > 500:
        fails.append("SKILL.md over 500 lines - move detail into references/")
    elif lines > 250:
        warns.append("SKILL.md over 250 lines")
    if words > 3000:
        warns.append("SKILL.md over 3,000 words")

    refs = sorted(set(re.findall(r"`((?:references|scripts)/[\w.\-/]+)`", text)))
    missing = [r for r in refs if r not in OPTIONAL and not (root / r).exists()]
    notes.append(f"referenced files: {len(refs)} ({len(refs) - len(missing)} present)")
    if missing:
        fails.append("missing referenced files: " + ", ".join(missing))

    begins = len(re.findall(r"<!-- ENLOOP-PROTOCOL:BEGIN v\d+ -->", text))
    ends = text.count("<!-- ENLOOP-PROTOCOL:END -->")
    if begins != 1 or ends != 1:
        fails.append(f"protocol markers: {begins} BEGIN, {ends} END (need exactly one of each)")
    elif text.index("ENLOOP-PROTOCOL:BEGIN") > text.index("ENLOOP-PROTOCOL:END"):
        fails.append("protocol END marker precedes BEGIN")
    else:
        notes.append("protocol markers: 1 BEGIN, 1 END, in order")

    # 4.2: references must not teach the banned visible format or route to retired skills
    banned = re.compile(r"^(⟳|✓|▼)|trace · enloop|move \[\d\]", re.M)
    for ref in sorted((root / "references").glob("*.md")):
        if banned.search(ref.read_text(encoding="utf-8")):
            fails.append(f"references/{ref.name} still shows the banned visible format or old move numbers")
    retired = re.compile(r"\benstory\b", re.I)
    for f in [root / "SKILL.md", *sorted((root / "references").glob("*.md")),
              *sorted((root / "scripts").glob("*.py"))]:
        if f.name != "release_check.py" and retired.search(f.read_text(encoding="utf-8")):
            fails.append(f"{f.relative_to(root)} still routes to a retired skill (ENStory)")

    # ทางต่อ 12 ข้อ: all twelve principles present in the table, in order, 80:20 first
    principles = ["80:20", "First principles", "Inversion", "Second-order thinking",
                  "Jobs to be done", "Reversibility", "Opportunity cost", "Leverage",
                  "Incentives", "กาลัญญุตา (Timing)", "Margin of safety", "Regret minimization"]
    rows = re.findall(r"^\| (\d+) \| ([^|]+?) \|", text, re.M)
    names = [name for num, name in rows if num.isdigit() and 1 <= int(num) <= 12][:12]
    if names != principles:
        fails.append(f"ทางต่อ 12 ข้อ table is {names}, expected {principles}")
    else:
        notes.append("ทางต่อ 12 ข้อ: 12 principles in order, 80:20 first")
    tpl = re.findall(r"^(\d+)\. (?:⭐ )?\[", text, re.M)
    if [int(n) for n in tpl] != list(range(1, 13)):
        fails.append(f"menu template lines numbered {tpl}, expected 1-12")
    if re.search(r"ทางต่อ 7 ข้อ|\b7 (?:numbered )?(?:next )?moves", text):
        fails.append("SKILL.md still mentions the old 7-move menu")

    # 5.1: Known failures and gate item 9 must survive future edits
    if "## Known failures" not in text or not re.search(r"^9\. None of the Known failures", text, re.M):
        fails.append("Known failures section or Pre-send gate item 9 missing")
    else:
        notes.append("Known failures + gate item 9 present")
    if not (root / "evals" / "cases.json").exists():
        warns.append("evals/cases.json missing")

    for note in notes:
        print("  ·", note)
    for warn in warns:
        print("WARN", warn)
    for fail in fails:
        print("FAIL", fail)
    print("RESULT:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
