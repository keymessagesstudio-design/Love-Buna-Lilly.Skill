# OUT-LOOP install kits

## Output format (what the user sees)

````
🔁 Loop Spec — [ชื่อลูป]

| องค์ประกอบ | ค่า |
|---|---|
| Trigger | [ตาราง / เหตุการณ์ / คำสั่งคน] |
| Goal | [[ต้อง] criteria ที่ตรวจได้] |
| Actions | [เครื่องมือ/สิทธิ์ที่แตะได้] |
| Verify | [ใครหรืออะไรตรวจ — ไม่ใช่ตัวที่ทำ] |
| State | [ไฟล์ไหน เก็บอะไร เช่น .enloop/state.md] |
| Stop | [เพดาน / เงื่อนไขล้มเหลว / ส่งต่อคนเมื่อไหร่] |

```
[พรอมป์ที่รันในลูป — self-contained]
```

ชุดติดตั้ง — [runtime]: [คำสั่งหรือไฟล์ที่กรอกค่าแล้ว]
- จุดที่จะพังก่อน: […]
- คนต้องอยู่ตรงไหน: […]
````

Then ทางต่อ 12 ข้อ, as in every mode.

Open on every OUT-LOOP turn. Choose the runtime by the shape of the finish line, then fill the
matching kit. Every kit keeps the protocol: a verifier that is not the maker, a stop rule with a cap,
state on disk, and a named human checkpoint. The Claude Code facts below were checked against its
documentation on 2026-09-23 — re-check them whenever a kit misbehaves.

## Choosing a runtime

| the loop needs | use |
|---|---|
| a finish line the transcript can prove (tests pass, every folder has X, a list is empty) | Claude Code `/goal` — Kit A |
| a cadence while a session is open (watch a build, poll a queue) | Claude Code `/loop` — Kit B |
| a cadence with nobody at the keyboard (every weekday 08:00) | a system scheduler running `claude -p` — Kit C |
| a gate Claude may not stop before | a Stop hook with a cap — Kit D |
| no Claude Code at all | an automation tool or script calling the API — same six components, self-hosted |

## Kit A — `/goal`

What shapes the condition:
- It needs Claude Code v2.1.139 or later.
- After each turn a small fast model (Haiku by default) reads the condition and the conversation and
  returns yes or no with a reason; "no" starts another turn with that reason as guidance.
- The evaluator calls no tools. It judges only what Claude has already shown in the transcript, so
  the condition must require the proof to be printed.

Compile the loop's ต้อง criteria into one condition:

    /goal [ต้อง 1] and [ต้อง 2] and [ต้อง 3]; print the command output or file lines that prove each

Example:

    /goal every folder in clients/ contains brief.md with a "deadline:" line, and a table of all folders with ✓/✗ and the deadline is printed

## Kit B — `/loop`

Re-runs on a timer inside an open session: use it for watching, not for unattended daily work. Check
the exact argument syntax with `/help` in your version. The prompt inside the loop is the fenced
prompt from the spec — self-contained, with its own stop line.

## Kit C — scheduler + headless run

    # cron (macOS/Linux): weekdays 08:00, hard 20-minute budget, output logged
    0 8 * * 1-5 cd ~/project && timeout 20m claude -p "/goal ..." >> .enloop/run.log 2>&1

On Windows, Task Scheduler runs the same command. `timeout` is the budget brake: the run ends even if
the condition never holds. A headless run has no one to approve permission prompts, so configure the
project's tool permissions first and run the command once by hand before scheduling it.

## Kit D — Stop hook gate with a pass cap

Copy `scripts/stop_gate.py` from this skill into the project's `.enloop/`, write `.enloop/check.py`
(exit code 0 when the goal holds), then register the gate in `.claude/settings.json`:

    {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.enloop/stop_gate.py"}]}]}}

Inside a plugin, the same entry goes in `hooks/hooks.json` with `${CLAUDE_PLUGIN_ROOT}` paths.

When Claude tries to stop, the gate runs the check. On failure it blocks the stop and hands Claude the
check's output as the reason — at most `MAX_FORCED` times (default 2, ENLOOP's pass cap) — then lets
Claude stop so a human sees what is open. It reads `stop_hook_active`, so it cannot loop forever.
Test it in the CLI before relying on it anywhere else.

## State on disk

`.enloop/state.md`, overwritten on each run:

    # state — [loop name]
    updated: YYYY-MM-DD HH:MM
    done: …
    open: …
    next: …

`.enloop/trace.log` — append one protocol trace line per run. Once a month, read it for criteria that
keep failing: that is the input for improving the loop, and this skill.

## Human checkpoints

Name the decisions the loop must not make — cancel, reschedule, pay, publish, message a client — and
what happens on `stop=cap` or `stop=no-progress`: a hand-off with the open items, never a silent retry.
