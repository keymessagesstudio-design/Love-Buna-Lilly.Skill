"""Load the response defaults and canonical menu tags from the skill itself."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def table(path, name, columns):
    text = path.read_text(encoding="utf-8")
    begin, end = (f"<!-- {name}:{marker} -->" for marker in ("BEGIN", "END"))
    if text.count(begin) != 1 or text.count(end) != 1 or text.index(end) < text.index(begin):
        raise ValueError(f"{path.name}: missing or ambiguous {name} table")
    lines = text.split(begin, 1)[1].split(end, 1)[0].strip().splitlines()
    for line in lines[2:]:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != columns or not all(cells):
            raise ValueError(f"Invalid row in {name}: {line}")
        yield cells


def load_policy(root=ROOT):
    profiles = {}
    for key, brief, menu, _ in table(root / "SKILL.md", "RESPONSE-PROFILES", 4):
        if key in profiles or brief not in {"on", "off"} or menu not in {"off", "compact", "full"}:
            raise ValueError(f"Invalid or duplicate profile: {key}")
        profiles[key] = (brief == "on", menu)
    expected = {"only", "hold", "ex", "audit", "out", "quick", "standard", "deep", "expand"}
    if profiles.keys() != expected:
        raise ValueError(f"Unexpected profile names: {set(profiles) ^ expected}")
    tags = []
    for number, tag, _ in table(root / "references" / "next-moves.md", "MOVE-TAGS", 3):
        if number != str(len(tags) + 1) or tag in tags or re.search(r"[\[\]]", tag):
            raise ValueError(f"Invalid menu row: {number} {tag}")
        tags.append(tag)
    if len(tags) != 12 or tags[0] != "80:20":
        raise ValueError("Expected 12 principles starting with 80:20")
    return profiles, tags
