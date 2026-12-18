# Changelog

Release history of Love Buna Lilly, formerly ENLOOP.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [6.0.0] — 2026-12-18

### Changed
- Protocol v4 checks the spec against the original request before drafting. Reviewers also get the original request and live changes.
- Quick, Standard and Deep replace universal output framing. Exact output, prompt only, audit, hold and recurring-system modes have separate defaults.
- Compact menus retain three original IDs. Deep keeps all twelve in order. The star follows the task's main obstacle.
- Picks carry forward active, completed, paused and superseded state within the job. New clients start fresh.
- Human handoff follows verification even on the last allowed repair. The optional Stop hook records its result and has a verifier timeout.
- Windows instructions now use Task Scheduler's execution limit.

### Validation and migration
- Automated format checks load profile defaults and menu tags from the instructions. Missing inputs and unavailable checks no longer look successful.
- Added an allowlisted install ZIP builder.
- The 6.0 regression tests and behavioral cases are not in this repository yet, so `scripts/release_check.py` stops at the missing `evals/test_release.py`.
- `evals/cases.json` still holds the 5.x cases. They have not been run on 6.0.0; published results cover 5.2.1.
- Use -deep for the former full menu on ordinary tasks. Prompt-only output has no menu. Check sibling protocol copies before updating.

## [5.7.1] — 2026-12-18

### Added
- **3-line brief before every answer** — เป้าหมาย / ผู้อ่าน / เกณฑ์ผ่าน, with `(เดา)` after guessed values. Omitted in a pick turn, in -EX and in small talk.
- **Cause before fix** — each failure is classed as เข้าใจผิด, วิธีผิด, ข้อมูลผิด or รูปแบบผิด, and fixed at that level.
- **ได้ / ผล / แลก** on every next move, each on its own line, with a matching check in `scripts/grade_output.py` and eval case c11.
- Cover and icon in `assets/`.

### Changed
- SKILL.md is rewritten in ASD-STE100 Simplified Technical English. It is longer (351 lines).

### Notes
- Versions 5.4 to 5.7.0 were not published here. 5.7.1 also restores the 5.2.1 scope rule and `menu_forbid` check, which they lacked.
- The evals have not been rerun; published results cover 5.2.1.

## [5.3.1] — 2026-12-09

### Added
- **Fail until proven** — every criterion starts as failed and passes only on a verbatim quote or a tool result; criteria are split into atomic yes/no sub-checks.
- **Relevance rule** and Known failure 7 — each next move stays on subjects discussed in the current chat.
- Research basis for both grading rules (`references/research-basis.md`, Refresh 2026-12-09).

### Changed
- Fix passes require targeted feedback: quoted span, failed criterion, change to make.

### Notes
- Merges 5.3.0, which was never published here, with the 5.2.1 scope rule and `menu_forbid` check that 5.3.0 lacked.
- The evals have not been rerun; published results cover 5.2.1.

## [5.2.1] — 2026-12-09

Renamed to **Love Buna Lilly**. `/enloop`, the `ENLOOP-PROTOCOL` markers and `.enloop/` folders keep their names so existing installs keep working.

### Changed
- The visible block and grade from 3.x are gone. The spec and grading run silently; a reply shows the answer, ก่อนใช้, a one-line footer and ทางต่อ 12 ข้อ.
- The core is rewritten as four steps (Spec → Answer → Grade & fix → Stop & ship). SKILL.md has 200 lines; details moved to `references/`.
- Protocol bumped to v3. Sibling skills that embed it should re-run `scripts/sync_protocol.py`.

### Added
- ทางต่อ 12 ข้อ: 12 next moves in a fixed principle order with 80:20 first. Each pick runs as a next-round prompt.
- A **Known failures** list, checked by pre-send gate item 9. It covers acting despite a hold, menus that undo or cut the user's scope, advice disguised as a move, stale notes, habitual "checked" claims, and thinning answers.
- Rules on the placeholder form, abstract-only sources and announcement openers.
- `evals/` with 10 real-work cases, `scripts/grade_output.py`, and blind A/B results against 4.3.0.

## [3.0.0] — 2026-07-29

First public release.

### Added
- **Loop layer (L1–L5)** — trigger, goal, surface, verify, state. Single-pass
  execution becomes bounded iteration.
- **Maker/checker split** — the grade is a role switch with a text-only input.
  The checker reads the block as written, not the intent behind it.
- **Stopping condition as a separate field from the success condition.** Both
  mandatory, both declared before pass 1.
- **No-progress halt** — the same criterion failing twice for the same cause
  stops the loop and names the blocking input instead of trying a third time.
- **OUT-LOOP mode** — for recurring, scheduled, or autonomous tasks. Emits a
  five-component loop spec plus the prompt that runs inside it. Every spec
  names its human checkpoint.
- **[G5] Show the delta** — a refine pass states what changed and why, so a
  reader can tell a loop that improved the work from one that laundered it.
- **Rule 22** — micro-turns (greetings, one-word replies, branch picks) still
  get a block, with every field cut to a few words.

### Changed
- Verification is no longer a self-check. `✓ looks complete` with nothing named
  is now a spec violation rather than a summary.
- Iteration is capped at 2 refine passes, so at most 3 versions exist.
- Refine passes touch only failing items, within a declared editable surface.

### Notes
- Versions 1 through 2.1 were internal and never published, under the name
  `prompt-enhance`. They had a goal and a verifier but no trigger, no stop rule,
  no state, and no second pass — a loop with the iteration count hard-coded to
  one. The history is kept in `SKILL.md` for context.
