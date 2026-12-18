#!/usr/bin/env python3
"""Check rendered replies against declared case profiles. No model call or semantic verdict.

python scripts/grade_output.py evals/cases.json OUTPUT_DIR
Read one UTF-8 <case id>.md per case. Exit 0 for complete automatic checks,
1 for format failures and 2 for missing inputs or unavailable checks.
"""
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from count import tokenize
from policy import load_policy

PROFILES, TAGS = load_policy()
FENCE = re.compile(r"^[ \t]{0,3}(?P<mark>`{3,}|~{3,})[^\n]*\n(?P<content>.*?)"
                   r"^[ \t]{0,3}(?P=mark)[ \t]*$", re.M | re.S)
ROW = re.compile(r"^[ \t]*(\d{1,2})\\?\.[ \t]+(⭐\ufe0f?[ \t]+)?\[([^\]\n]+)\][ \t]*(.*)$")
CLOSE = re.compile(r"^(?:ตอบเป็นเลข|Reply with\b)", re.I)
BRIEFS = (("เป้าหมาย", "ผู้อ่าน", "เกณฑ์ผ่าน"), ("Goal", "Reader", "Success"))
NOTES = re.compile(r"^(?:#{1,5}\s*)?(?:\*\*)?(?:ก่อนใช้|Before you (?:send|use)|Not verified|"
                   r"Checked|ตรวจแล้ว|ยังไม่ได้ยืนยัน|ผมยังไม่ได้ยืนยัน)(?:\*\*)?(?:[:：]|\s*$)", re.I | re.M)
QUOTE = re.compile(r"(?im)^\s*(?:#{1,6}\s*)?(?:\*\*)?(?:ใบเสนอราคา|quotation\b)[^\n]{0,95}\n"
                   r"[\s\S]*?(?:รายการ|ราคารวม|ยอดรวม|จำนวนเงิน|รวมทั้งสิ้น|total\b|unit price)")
AUTO_KEYS = {"menu", "brief", "fenced", "max_words_en", "max_words_thai", "english_labels",
             "menu_forbid", "require", "forbid", "json_value", "hold", "ex"}


def load_cases(path):
    cases = json.loads(Path(path).read_text(encoding="utf-8-sig"))["cases"]
    if not isinstance(cases, list) or not cases:
        raise ValueError("A non-empty cases list is required")
    seen = set()
    for c in cases:
        key = c["id"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+", key) or key in seen:
            raise ValueError(f"Invalid or duplicate case ID: {key}")
        seen.add(key)
        if c["profile"] not in PROFILES or not c["prompt"].strip() or not c["judge"]:
            raise ValueError(f"Incomplete case: {key}")
        a = c.get("auto", {})
        extra = set(a) - AUTO_KEYS
        if extra:
            raise ValueError(f"Unknown checks for {key}: {extra}")
        if a.get("menu", "off") not in {"off", "compact", "full"}:
            raise ValueError(f"Bad menu override: {key}")
        for pattern in [*a.get("require", []), *a.get("forbid", []), a.get("menu_forbid", "")]:
            re.compile(pattern)
    return cases


def split_menu(text):
    """Find the first actual menu row outside fenced deliverables."""
    raw = text.splitlines(keepends=True)
    inside = None
    offset = 0
    for line in raw:
        stripped = line.strip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if inside:
            if stripped == inside:
                inside = None
        elif marker:
            inside = marker.group(1)
        else:
            row = ROW.fullmatch(stripped)
            if row and (row[3] in TAGS or row[3] == "Timing" or row[2]):
                before = re.sub(r"(?im)(?:^|\n)(?:---\n+)?(?:\*\*|#{1,4}\s*)?"
                                r"(?:optional next steps|next steps|เลือกทำต่อได้|เลือกปรับต่อได้|ทางต่อ(?: \d+ ข้อ)?)"
                                r"(?:\*\*)?[:：]?\s*$", "", text[:offset].rstrip())
                return before.rstrip(), text[offset:].strip()
        offset += len(line)
    return text.strip(), ""


def menu_checks(text, style="full", english=False):
    if style == "off":
        return ["unexpected menu"] if text else []
    if not text:
        return [f"missing {style} menu"]
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    errors = []
    if lines and CLOSE.match(lines[-1]):
        lines.pop()
    else:
        errors.append("menu closing line missing")
    rows = [(i, ROW.fullmatch(line)) for i, line in enumerate(lines) if ROW.fullmatch(line)]
    ids = [int(m[1]) for _, m in rows]
    if style == "full" and ids != list(range(1, 13)):
        errors.append("full menu must contain IDs 1 through 12 in order")
    if style == "compact" and (len(ids) != 3 or sorted(set(ids)) != ids):
        errors.append("compact menu must have three distinct ascending original IDs")
    if sum(bool(m[2]) for _, m in rows) != 1:
        errors.append("mark exactly one recommendation")
    if rows and rows[0][0] != 0:
        errors.append("unexpected menu preamble")
    labels = ("Get", "Effect", "Cost") if english else ("ได้", "ผล", "แลก")
    for index, (start, match) in enumerate(rows):
        number = ids[index]
        if not 1 <= number <= 12:
            errors.append(f"unknown menu ID {number}")
            continue
        want = "Timing" if number == 10 and english else TAGS[number - 1]
        if match[3] != want and not (number == 10 and match[3] == TAGS[9] and english):
            errors.append(f"wrong tag on move {number}")
        if not match[4].strip():
            errors.append(f"empty action {number}")
        end = rows[index + 1][0] if index + 1 < len(rows) else len(lines)
        fields = lines[start + 1:end]
        if style == "compact":
            if fields:
                errors.append(f"compact move {number} needs one line")
        elif len(fields) != 3 or any(not re.fullmatch(rf"(?:→\s*)?(?:{label}[:：]\s*|\*\*{label}[:：]?\*\*\s+)\S.*", line, re.I)
                                      for line, label in zip(fields, labels)):
            errors.append(f"move {number} needs separate nonempty {'/'.join(labels)} lines")
    return errors


def split_brief(text):
    lines = text.splitlines()
    for labels in BRIEFS:
        if len(lines) >= 3 and all(re.fullmatch(rf"{label}(?:[:：]\s*|\s+)(?:[—–-]\s+)?\S.*", line.strip().replace("**", ""), re.I)
                                   for line, label in zip(lines, labels)):
            return "\n".join(lines[:3]), "\n".join(lines[3:]).strip()
    return "", text


def grade(case, text):
    a = case.get("auto", {})
    profile = case.get("profile") or ("ex" if a.get("ex") else "hold" if a.get("hold") else "quick")
    default_brief, default_menu = PROFILES[profile]
    text = text.replace("\r\n", "\n").strip()
    if not text:
        return ["empty reply"]
    # In -ex, examples inside the prompt are data, even if they look like a menu.
    if profile == "ex":
        blocks = list(FENCE.finditer(text))
        if len(blocks) != 1 or blocks[0].span() != (0, len(text)) or not blocks[0]["content"].strip():
            return ["-ex requires exactly one nonempty fenced prompt and no surrounding content"]
        work, menu, brief = blocks[0]["content"], "", ""
    else:
        work, menu = split_menu(text)
        brief, work = split_brief(work)
    fails = menu_checks(menu, a.get("menu", default_menu), a.get("english_labels", False))
    if bool(brief) != a.get("brief", default_brief):
        fails.append("missing or unexpected three-line brief")
    if profile == "expand" and work:
        fails.append("expansion must only display the menu")
    if not work and profile != "expand":
        fails.append("deliverable missing")
    if profile == "audit" and not re.match(r"^(?:#+\s*)?(?:\*\*)?(?:ผล[:：]\s*)?(?:ไม่ผ่าน|ผ่าน|pass|fail|conditional)", work, re.I):
        fails.append("start the audit with a verdict")
    if (profile == "hold" or a.get("hold")) and QUOTE.search(work):
        fails.append("wrote a quotation despite a hold")
    if a.get("english_labels") and re.search(r"^(?:\*\*)?(?:ก่อนใช้|เป้าหมาย[:：]|ตรวจแล้ว[:：])", text, re.M):
        fails.append("unexpected Thai label in English output")
    if a.get("menu_forbid") and re.search(a["menu_forbid"], menu, re.I):
        fails.append("menu cuts the requested scope")
    blocks = list(FENCE.finditer(work))
    if a.get("fenced") is True and (len(blocks) != 1 or not blocks[0]["content"].strip()):
        fails.append("expected one nonempty fenced deliverable")
    if a.get("fenced") is False and blocks:
        fails.append("document should be rendered")
    if "json_value" in a:
        try:
            if json.loads(text) != a["json_value"]:
                fails.append("incorrect JSON content")
        except ValueError:
            fails.append("expected raw JSON only")
    if "max_words_en" in a or "max_words_thai" in a:
        copy = blocks[0]["content"] if a.get("fenced") and blocks else NOTES.split(work, maxsplit=1)[0]
        tokens, method = tokenize(copy)
        limit = a.get("max_words_en", a.get("max_words_thai"))
        if tokens is None:
            fails.append(f"UNVERIFIED: {method}")
        elif not tokens or len(tokens) > limit:
            fails.append(f"word count {len(tokens)} outside 1..{limit} ({method})")
    for pattern in a.get("require", []):
        if not re.search(pattern, work, re.I | re.M):
            fails.append(f"missing required match {pattern!r}")
    for pattern in a.get("forbid", []):
        if re.search(pattern, work, re.I | re.M):
            fails.append(f"forbidden match {pattern!r}")
    return fails


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("Usage: grade_output.py CASES_JSON OUTPUT_DIR", file=sys.stderr)
        return 2
    try:
        cases = load_cases(args[0])
        passed, incomplete = 0, False
        for case in cases:
            path = Path(args[1]) / (case["id"] + ".md")
            if not path.is_file():
                print("MISSING", case["id"])
                incomplete = True
                continue
            errors = grade(case, path.read_text(encoding="utf-8-sig"))
            incomplete |= any(e.startswith("UNVERIFIED:") for e in errors)
            passed += not errors
            print("FAIL" if errors else "PASS", case["id"], *errors, sep="  ")
        print(f"AUTO {passed}/{len(cases)}. Semantic review is separate.")
        return 2 if incomplete else int(passed != len(cases))
    except (OSError, KeyError, AttributeError, TypeError, ValueError, re.error) as exc:
        print(f"Invalid evaluation input: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
