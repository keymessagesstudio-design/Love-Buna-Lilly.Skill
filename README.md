![Two cocker spaniels, one golden and one white, beside the name Love Buna Lilly](assets/cover.jpg)

# Love Buna Lilly (formerly ENLOOP)

**A Claude Skill that turns a request into a checkable spec, answers it, grades the answer against that spec with quoted evidence, fixes only what failed (max 2 passes), and ends every reply with 12 next moves you steer by number.**

Named after Buna and Lilly. `/enloop` still works.

[อ่านภาษาไทย →](README.th.md)

---

## What you see

The full spec and the grading run silently. A reply shows only:

1. **A 3-line brief** — เป้าหมาย / ผู้อ่าน / เกณฑ์ผ่าน (goal, reader, one pass criterion), with `(เดา)` after anything guessed. The answer follows in the same reply; correct a line and only the parts it controls are redone.
2. **The answer** — final version, nothing meta inside it. Chat-app text (LINE, Facebook caption) comes fenced for one-tap copy; documents come rendered.
3. **ก่อนใช้ / Before you use** — up to 3 bullets: what to fill in or confirm, the load-bearing assumption, one insight.
4. **A one-line footer** — what could not be verified, named, then only the checks that actually ran.
5. **ทางต่อ 12 ข้อ** — 12 next moves, one per thinking principle in a fixed order: 80:20, First principles, Inversion, Second-order thinking, Jobs to be done, Reversibility, Opportunity cost, Leverage, Incentives, กาลัญญุตา (Timing), Margin of safety, Regret minimization. Each move states what you get, what it changes and what it costs. Reply with numbers; each pick becomes a prompt that runs at once. Unpicked moves are not done.

## How it works

**1 Spec → 2 Answer → 3 Grade & fix → 4 Stop & ship.**

- Every spec has one outcome criterion about a named reader, plus genre and request criteria.
- Facts the user did not give are marked `[ต้องยืนยัน: …]` / `[to confirm: …]` and never invented. Every citation is searched before it ships.
- Each failure gets a named cause (misread request, wrong approach, wrong fact, wrong format) and is fixed at that level.
- Numbers are recalculated with a tool, and counts use a real tokenizer (`scripts/count.py`, newmm for Thai).
- The loop stops when every must-pass criterion passes, after two fix passes, when the same criterion fails twice for the same cause, or when an assumption breaks.
- A **Known failures** list in `SKILL.md` records mistakes seen in real use, each with its fix. The pre-send gate checks against it.

## Modes

| Mode | Signal | Output |
|---|---|---|
| IN-LOOP (default) | — | brief → answer → ก่อนใช้ → footer → 12 moves |
| AUDIT | `-audit`, "ตรวจงานนี้" | verdict → quote → why → patch |
| OUT-LOOP | recurring / scheduled work, `-out` | loop spec → runnable prompt → install kit |
| -EX | `-ex`, "ขอ prompt อย่างเดียว" | the prompt only |

## Evals

`evals/cases.json` holds 11 cases from real small-business work: a LINE negotiation, a caption, a proposal, a literature review, a formal email, pricing maths, a translation, a "question before acting" message, naming, -ex, and menu results. Two layers check them:

- **`scripts/grade_output.py`** checks format automatically: the 12-line menu in order with one ⭐, word limits, fencing, footer, holds, and menus that cut the scope the user set.
- **A blind A/B judge** (a separate agent) quotes a span for every criterion.

Results for 5.2.1 against 4.3.0 are in `evals/results-2026-12-09.md`: better in 8 cases, tied in 2, worse in none. Each case ran once or twice, so treat this as directional. The evals have not been rerun for 5.7.1.

## Install

**Claude.ai / Claude Desktop** — zip the folder (SKILL.md at the top level) and upload it under Settings → Capabilities → Skills. If you had ENLOOP installed, remove it so the two do not compete for `/enloop`.

**Claude Code**

```bash
git clone https://github.com/keymessagesstudio-design/Love-Buna-Lilly.Skill.git ~/.claude/skills/love-buna-lilly
```

Before releasing a change, run `python3 scripts/release_check.py .`.

## Language

Answers in the user's language and defaults to Thai.

## Known trade-offs

- **Every reply is longer.** The 12-move menu ends every reply, even short ones.
- **It is not a fact-checker.** Same-model grading catches specification failures well and subtle factual errors less well. That is why external facts must be searched and named in the footer.
- **Two fix passes is a cap, not a promise.** When the missing piece is information only you have, the skill stops and names it.

## Research basis

The reasoning behind each rule is in `references/research-basis.md`.

## License

MIT — see [LICENSE](LICENSE). Not affiliated with or endorsed by Anthropic. "Claude" is a trademark of Anthropic, PBC.
