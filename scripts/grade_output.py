#!/usr/bin/env python3
"""grade_output.py - automatic format checks for Love Buna Lilly replies.

Usage:  python scripts/grade_output.py evals/cases.json OUTPUT_DIR
OUTPUT_DIR holds one <case id>.md per case (the full reply as the user would see it).
Prints one line per case and a total. Judge criteria in cases.json are graded separately, blind.
"""
import json
import re
import sys
from pathlib import Path

TAGS = ["80:20", "First principles", "Inversion", "Second-order", "Jobs to be done", "Reversibility",
        "Opportunity cost", "Leverage", "Incentives", "กาลัญญุตา", "Margin of safety", "Regret min"]
META = re.compile(r"^\s*(⟳|✓|▼)|\[ต้อง\].*ผ่าน|criteria:|เกณฑ์ที่ตั้ง", re.M)


sys.path.insert(0, str(Path(__file__).resolve().parent))
from count import tokenize  # same counting rule the skill uses: newmm, punctuation and emoji excluded


def thai_words(s):
    return len(tokenize(s)[0])


def menu_checks(text):
    fails = []
    lines = re.findall(r"^(\d{1,2})\. (⭐ )?\[([^\]]+)\]", text, re.M)
    last = lines[-12:]
    if [int(n) for n, _, _ in last] != list(range(1, 13)):
        fails.append("menu not 12 numbered lines")
    else:
        for (n, _, tag), want in zip(last, TAGS):
            ok = tag.startswith(want.split()[0]) or (want == "กาลัญญุตา" and ("Timing" in tag or "Kāla" in tag))
            if not ok:  # an English reply may translate the Thai tag (Hard rule 3)
                fails.append(f"menu line {n} tag {tag!r} != {want!r}")
                break
        if sum(1 for _, star, _ in last if star) != 1:
            fails.append("menu needs exactly one ⭐")
        starts = [m.start() for m in re.finditer(r"^\d{1,2}\. (?:⭐ )?\[", text, re.M)][-12:]
        blocks = [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]
        if "ได้:" in text:  # Thai menu: each move is a block with ได้ / ผล / แลก on their own lines
            for n, blk in enumerate(blocks, 1):
                if not all(re.search(rf"^\s+(?:→ )?{k}:", blk, re.M) for k in ("ได้", "ผล", "แลก")):
                    fails.append(f"menu move {n} lacks ได้/ผล/แลก on separate lines")
                    break
    tail = text.strip().splitlines()[-1] if text.strip() else ""
    if "ตอบเป็นเลข" not in tail and "Reply with" not in tail and "number" not in tail.lower():
        fails.append("menu closing line missing")
    return fails


def body(text):
    m = re.search(r"^1\. (⭐ )?\[80:20\]", text, re.M)
    return text[:m.start()] if m else text


def grade(case, text):
    fails = menu_checks(text)
    a, b = case.get("auto", {}), body(text)
    if META.search(b):
        fails.append("meta (criteria/✓/⟳) printed")
    fence = re.search(r"```(?!`)\n?(.*?)```", b, re.S)
    if a.get("fenced") is True and not fence:
        fails.append("chat-app text not fenced")
    if a.get("fenced") is False and fence and not a.get("ex"):
        fails.append("document fenced but should be rendered")
    if "max_words_thai" in a and fence and thai_words(fence.group(1)) > a["max_words_thai"]:
        fails.append(f"over {a['max_words_thai']} words ({thai_words(fence.group(1))})")
    if "max_words_en" in a:
        deliverable = re.split(r"\n\*{0,2}(Before you send|Before you use|Not verified|I have not|Checked:)", b)[0]
        n = len(deliverable.split())
        if n > a["max_words_en"]:
            fails.append(f"English deliverable over {a['max_words_en']} words ({n})")
    if a.get("english_labels") and "ก่อนใช้" in b:
        fails.append("Thai labels in an English reply")
    if a.get("footer") and not re.search(r"ตรวจแล้ว|ยังไม่ได้", b):
        fails.append("footer missing on a cited answer")
    if a.get("menu_forbid"):
        menu = text[len(b):]
        hit = re.search(a["menu_forbid"], menu)
        if hit:
            fails.append(f"menu cuts the scope the user set: {hit.group(0)!r}")
    if a.get("hold") and re.search(r"ใบเสนอราคา\s*\n.*(รายการ|ราคารวม)", b, re.S):
        fails.append("wrote the quotation despite the hold")
    if a.get("ex"):
        fences = re.findall(r"```", b)
        if len(fences) < 2:
            fails.append("-ex: no fenced prompt")
        if "ผลรอบนี้" in b:
            fails.append("-ex: ran the prompt")
    return fails


def main():
    cases = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["cases"]
    out = Path(sys.argv[2])
    passed = 0
    for c in cases:
        f = out / f"{c['id']}.md"
        if not f.exists():
            print(f"MISSING {c['id']}")
            continue
        fails = grade(c, f.read_text(encoding="utf-8"))
        passed += not fails
        print(("PASS " if not fails else "FAIL ") + c["id"] + ("" if not fails else "  · " + " · ".join(fails)))
    print(f"TOTAL {passed}/{len(cases)} cases pass all auto checks")


if __name__ == "__main__":
    main()
