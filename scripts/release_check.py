#!/usr/bin/env python3
"""Validate a source checkout, run local regression tests and optionally check saved model replies.

python scripts/release_check.py . [--outputs DIR] [--zip FILE]
Install the two development dependencies in requirements-dev.txt first.
"""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required for validation. Install requirements-dev.txt")

from policy import ROOT, load_policy

# An allowlist keeps local overlays, user data, model outputs and development files out of the skill.
RUNTIME = (
    "SKILL.md", "LICENSE", "scripts/count.py", "scripts/stop_gate.py",
    "references/ecosystem.md", "references/examples.md", "references/genres.md",
    "references/next-moves.md", "references/out-loop-deploy.md", "references/research-basis.md",
    "assets/cover.jpg", "assets/icon.jpg",
)


def validate(root):
    from grade_output import load_cases
    for name in (*RUNTIME, "scripts/policy.py", "scripts/grade_output.py", "scripts/sync_protocol.py",
                 "evals/cases.json", "evals/test_release.py"):
        file = root / name
        if not file.is_file() or file.resolve() != file or not file.stat().st_size:
            raise ValueError(f"Missing, empty or linked file: {name}")
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    header = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not header:
        raise ValueError("Missing YAML frontmatter")
    meta = yaml.safe_load(header[1])
    if not isinstance(meta, dict) or meta.get("name") != "love-buna-lilly":
        raise ValueError("Invalid skill name")
    if set(meta) - {"name", "description", "metadata", "license", "allowed-tools", "compatibility"}:
        raise ValueError("Unsupported skill frontmatter")
    description = meta.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024 or re.search("[<>]", description):
        raise ValueError("Invalid skill description")
    version = meta["metadata"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Invalid version")
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    if not changelog.startswith("# Changelog") or f"## [{version}]" not in changelog:
        raise ValueError("Version has no changelog entry")
    if len(text.splitlines()) > 500:
        raise ValueError("Move long conditional instructions to references/")
    markers = re.findall(r"<!-- ENLOOP-PROTOCOL:BEGIN v(\d+) -->", text)
    end = "<!-- ENLOOP-PROTOCOL:END -->"
    if (len(markers) != 1 or text.count(end) != 1 or text.index(":BEGIN v") > text.index(end)
            or meta["metadata"]["protocol"] != "enloop-protocol/" + markers[0]):
        raise ValueError("Protocol markers and metadata disagree")
    for name in RUNTIME:
        if not name.endswith(".md"):
            continue
        content = (root / name).read_text(encoding="utf-8")
        for ref in re.findall(r"`((?:references|scripts)/[\w./-]+)", content):
            if ref not in RUNTIME:
                raise ValueError(f"Runtime reference missing from package: {ref}")
    profiles, _ = load_policy(root)
    cases = load_cases(root / "evals" / "cases.json")
    missing = set(profiles) - {c["profile"] for c in cases}
    if missing:
        raise ValueError(f"No behavior cases for profiles: {missing}")
    return meta["name"], version, len(cases)


def package(root, dest, name):
    """Write only after validation, with a single enclosing skill directory."""
    if dest.suffix.lower() != ".zip":
        raise ValueError("Supply a .zip destination")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = dest.with_suffix(f".{os.getpid()}.tmp")
    try:
        with zipfile.ZipFile(temp, "x") as archive:
            for rel in RUNTIME:
                info = zipfile.ZipInfo(f"{name}/{rel}", date_time=(2026, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (0o100755 if rel.endswith(".py") else 0o100644) << 16
                archive.writestr(info, (root / rel).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(temp) as archive:
            if archive.testzip() or len(archive.namelist()) != len(RUNTIME):
                raise ValueError("Archive integrity error")
        temp.replace(dest)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=ROOT)
    parser.add_argument("--outputs", type=Path, help="Require all saved behavior cases to pass format checks")
    parser.add_argument("--zip", type=Path, dest="zip_path", help="Build an installable archive")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        name, version, count = validate(root)
        print(f"Validated {name} {version} and {count} case definitions.", flush=True)
        command = [sys.executable, "-B", "-X", "utf8"]
        result = subprocess.run([*command, "-m", "unittest", "discover", "-s", "evals", "-p", "test_*.py"],
                                cwd=root, check=False)
        if result.returncode:
            return 1
        if args.outputs is not None:
            result = subprocess.run([*command, "scripts/grade_output.py", "evals/cases.json", str(args.outputs.resolve())],
                                    cwd=root, check=False)
            if result.returncode:
                return result.returncode
        else:
            print("Saved model replies not checked. Supply --outputs to include them.")
        if args.zip_path:
            package(root, args.zip_path.resolve(), name)
            print(f"Built {args.zip_path}")
        print("Structural and regression checks passed. Content quality needs separate review.")
        return 0
    except (OSError, KeyError, TypeError, AttributeError, ValueError, yaml.YAMLError, re.error, zipfile.BadZipFile) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
