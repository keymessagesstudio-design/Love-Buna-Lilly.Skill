#!/usr/bin/env python3
"""stop_gate.py - ENLOOP's pass cap as a Claude Code Stop hook (OUT-LOOP Kit D).

When Claude tries to stop, run the project's verifier. If it fails, block the stop and hand Claude
the verifier's report - at most MAX_FORCED times in a row - then allow the stop so a human sees
what is still open. It reads stop_hook_active, so it can never loop forever.

Setup
  1. Copy this file to <project>/.enloop/stop_gate.py
  2. Write <project>/.enloop/check.py - exit code 0 means the goal holds; print what failed otherwise
  3. Register in <project>/.claude/settings.json:
     {"hooks": {"Stop": [{"hooks": [{"type": "command",
       "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.enloop/stop_gate.py"}]}]}}
  4. Test in the CLI before relying on it elsewhere.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

MAX_FORCED = 2  # ENLOOP's pass cap: at most two forced fix passes per stop sequence


def main():
    data = json.load(sys.stdin)
    base = Path(os.environ.get("CLAUDE_PROJECT_DIR", "."))
    counter = base / ".enloop" / f"gate-{data.get('session_id', 'default')}.count"

    # stop_hook_active is true when Claude is already continuing because a Stop hook blocked it.
    forced = 0
    if data.get("stop_hook_active") and counter.exists():
        forced = int(counter.read_text() or 0)
    if forced >= MAX_FORCED:
        counter.unlink(missing_ok=True)
        return 0  # cap reached: allow the stop; the human takes over

    check = subprocess.run([sys.executable, str(base / ".enloop" / "check.py")],
                           capture_output=True, text=True, cwd=base)
    if check.returncode == 0:
        counter.unlink(missing_ok=True)
        return 0  # goal holds: allow the stop

    counter.parent.mkdir(parents=True, exist_ok=True)
    counter.write_text(str(forced + 1))
    report = (check.stdout + check.stderr).strip()[-1500:] or "check failed without output"
    print(json.dumps({
        "decision": "block",
        "reason": (f"ENLOOP gate: check failed (forced pass {forced + 1}/{MAX_FORCED}). "
                   f"Fix only what failed:\n{report}"),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
