#!/usr/bin/env python3
"""count.py - reproducible numbers for ENLOOP criteria.

Thai is written without spaces between words, so a word count only means something when the
tokenizer is named. This script counts Thai words with PyThaiNLP's newmm engine (what criteria cite
as "(newmm)"), English words by whitespace, and characters and lines for everything, so the same
criterion is graded the same way twice.

Usage
  python count.py "ตัดคลิปแรกให้จบใน 20 นาที"
  python count.py --file draft.txt
  python count.py --each-line --file hooks.txt                 # one result per non-empty line
  python count.py --each-line --max-words 8 --file hooks.txt   # adds pass/fail; exit 1 if any fail
  echo "text" | python count.py                                # stdin works too

For Thai counts install PyThaiNLP in the project environment. An unavailable requested count exits 2.
Character and line counts still work without it.
"""
import argparse
import json
import re
import sys
import unicodedata

THAI = re.compile(r"[\u0E00-\u0E7F]")


def _is_punct(token):
    return all(unicodedata.category(ch)[0] in "PSZ" for ch in token)


def tokenize(text):
    """Return (tokens or None, method)."""
    if THAI.search(text):
        try:
            from pythainlp.tokenize import word_tokenize
        except ImportError:
            return None, "unavailable: install pythainlp for Thai word counts"
        tokens = word_tokenize(text, engine="newmm")
        return [t for t in tokens if t.strip() and not _is_punct(t)], "newmm"
    return [t for t in text.split() if not _is_punct(t)], "whitespace"


def measure(text, max_words=None, max_chars=None):
    tokens, method = tokenize(text)
    result = {
        "text": text if len(text) <= 80 else text[:77] + "...",
        "words": len(tokens) if tokens is not None else None,
        "words_method": method,
        "chars": len(text),
        "chars_no_space": len(re.sub(r"\s", "", text)),
        "lines": len([line for line in text.splitlines() if line.strip()]),
    }
    if tokens is not None and len(tokens) <= 15:
        result["tokens"] = tokens
    checks = []
    if max_words is not None:
        if tokens is None:
            result.update({"pass": None, "status": "unverified"})
            return result
        checks.append(result["words"] <= max_words)
    if max_chars is not None:
        checks.append(result["chars_no_space"] <= max_chars)
    if checks:
        result["pass"] = all(checks)
        result["status"] = "pass" if result["pass"] else "fail"
    return result


def main():
    parser = argparse.ArgumentParser(description="Reproducible counts for ENLOOP criteria.")
    parser.add_argument("text", nargs="?", help="text to count (or use --file, or stdin)")
    parser.add_argument("--file", help="read the text from a UTF-8 file")
    parser.add_argument("--each-line", action="store_true", help="count each non-empty line")
    parser.add_argument("--max-words", type=int, help="pass if words <= N")
    parser.add_argument("--max-chars", type=int, help="pass if characters excluding whitespace <= N")
    args = parser.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as handle:
            text = handle.read()
    elif args.text is not None:
        text = args.text
    else:
        text = sys.stdin.read()

    if args.each_line:
        out = [measure(line.strip(), args.max_words, args.max_chars)
               for line in text.splitlines() if line.strip()]
        items = out
    else:
        out = measure(text.strip(), args.max_words, args.max_chars)
        items = [out]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if args.max_words is not None and any(i["words"] is None for i in items):
        return 2
    if not items and (args.max_words is not None or args.max_chars is not None):
        print("No non-empty lines to check", file=sys.stderr)
        return 2
    return 1 if any(i.get("pass") is False for i in items) else 0


if __name__ == "__main__":
    sys.exit(main())
