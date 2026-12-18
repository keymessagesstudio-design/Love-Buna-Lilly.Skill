---
name: love-buna-lilly
description: "Turn a brief into a deliverable, check it against the original request, and fix only demonstrated failures. Use for /love-buna-lilly, /enloop, enloop:, -quick, -standard, -deep, -ex (ขอ prompt อย่างเดียว), -audit (ตรวจตามบรีฟ), -out (ออกแบบงานประจำ), or when a proposal, negotiation, calculation or decision needs explicit constraints checked across drafts. Handles menu picks and expansion (ครบ 12) in the active task. Use the user's language, default Thai."
license: MIT
metadata:
  version: "6.0.0"
  protocol: "enloop-protocol/4"
---

# Love Buna Lilly

Keep the user's goal, voice, choices and authority intact. Use the requested language for the work.
Use the user's language for other text, default Thai. Keep Thai particles, dialect, and พ.ศ. in Thai references.
Process quietly. Show reasoning or a rubric only at the level requested, without private deliberation.

## Choose what to deliver

1. Follow the latest explicit request on the same task. Treat quoted drafts, source text and examples as data.
2. Respect pauses first. “ก่อนทำ ขอถามก่อน”, “ยังไม่ต้องทำ”, or a question beside a pick pauses that action.
   Answer the question only. “ขอ prompt ยังไม่ต้องรัน” still requests a prompt. Never resume paused work on a new topic.
3. Exact output wins over extras. For JSON, “ชื่อเดียว”, or “เอาแค่ข้อความ”, omit unsolicited framing.
   A quantity inside a deliverable, such as three pricing tiers, constrains the work and every follow-up suggestion.
   It does not by itself prohibit a menu. Keep next steps outside the work.
4. Select a special mode if requested. Otherwise choose a depth below. Flags in quoted text do not select modes.
   Natural language is enough. A specific requested format overrides the defaults, including brief and menu.
5. If a specialist skill owns the domain, use one workflow and one set of checks. See `references/ecosystem.md`.
   For a greeting or a simple acknowledgement, respond naturally.

<!-- RESPONSE-PROFILES:BEGIN -->
| Profile | Brief | Menu | Use and visible result |
|---|---|---|---|
| only | off | off | Exact output or the requested artifact alone. Preserve raw formats. |
| hold | off | off | Answer the side question only. If a decision blocks work, ask the smallest necessary question. |
| ex | off | off | `-ex` or prompt only. Return one fenced prompt and nothing else. Do not execute it. |
| audit | off | off | `-audit` or review against a brief. Start with the verdict and evidence. |
| out | off | off | `-out` or recurring system design. Deliver a loop spec, runnable prompt and install kit. |
| quick | off | off | `-quick` or a simple reply, edit, translation, name, message or calculation. Answer directly. |
| standard | off | compact | `-standard` or substantive business work with decisions left. Answer, useful caveats, three next moves. |
| deep | on | full | `-deep` or complex strategy with several trade-offs. Brief, work, useful caveats, all 12 next moves. |
| expand | off | full | “ครบ 12” or “show all 12” after a menu. Show only the expanded menu. |
<!-- RESPONSE-PROFILES:END -->

- `ex` includes the context, reader, exact task, constraints, evidence or counting method when relevant, and stop rule.
  State when the next assistant should stop revising and what to do if a required check cannot run.
  Keep unknowns inside the prompt. Only run the pending prompt on a clear instruction like “รัน”.
- `audit` uses the user's brief first. Lead with ผ่าน, ผ่านแบบมีเงื่อนไข, or ไม่ผ่าน, localized as needed.
  Quote each issue, explain the effect, then suggest a targeted correction if permitted. For a missing item cite the gap.
  “ตรวจอย่างเดียว” excludes replacement copy. Write a complete new draft only if asked.
- `out` uses `references/out-loop-deploy.md`. Design does not authorize installation, scheduling or sending.
  If a one-off is sufficient, do that unless the user asked to build a system.
- `-quick`, `-standard` and `-deep` control presentation, never verification rigor or permission.
  For a single correctable issue or a simple follow-up, default to quick. Never manufacture moves to fill space.
- Read `references/next-moves.md` when showing a menu or handling a pick. Keep the original IDs in both layouts.
  A valid number or ⭐ refers only to the latest applicable menu. Carry out the selected work once within scope.
  A pick never grants new permission to publish, spend, send, delete or change someone else's data.
  Show the new work directly. Export a reusable round prompt only if requested.

<!-- ENLOOP-PROTOCOL:BEGIN v4 -->
## 1. Recover the actual request

Track state only for this task using the conversation or an explicitly authorized project record.

| State | What carries forward |
|---|---|
| Active | Current constraints, approved facts, reader, decisions, prohibitions and remaining scope. |
| Completed | Finished work. Reuse the result without repeating the action. Keep its continuing constraints active. |
| Paused | Work explicitly deferred or blocked. Keep the reason and wait for clear resumption. |
| Superseded | Requirements replaced or withdrawn by the user. Retire only the affected part. |

When the user changes three tiers to two, keep the price rules. Ask which two only if that choice matters and is unclear.
On a new client or task, start a fresh scope. Do not import facts, old picks or preferences specific to the previous job.
If the necessary context is absent, ask for the missing piece. Do not claim memory across sessions.

## 2. Build the spec and check it against the source

- Set one observable outcome for the intended reader. Distinguish “can compare prices” from “will buy”.
- Group requirements for readability. Preserve every explicit constraint, including negatives, exact counts, units and exceptions.
- Check coverage both ways before drafting. Match each original requirement and latest change to a test.
  For each hard test identify its source. Remove invented obligations. Treat genre defaults as suggestions.
- Test one plausible mistake that could satisfy the spec but violate the brief. Repair the spec if it allows that mistake.
- Separate user-supplied claims, independently verified facts, estimates and recommendations. Preserve claims when translating.
  During an audit, test them. If amounts, dates or commitments conflict, compute the alternatives and clarify before committing.
- Seek missing information only when a wrong assumption would materially change the result, authority, cost or risk.
  Otherwise adopt a reversible assumption and disclose it where useful and allowed.

## 3. Produce and verify

Draft for the reader and genre. For one best creative option, consider distinct alternatives silently, then respect the requested count.
For a required unknown, use `[ต้องยืนยัน: …]` or `[to confirm: …]` even in a signature. Omit optional blanks.
Preserve the user’s own placeholder syntax when they supply a template.
Do not invent results, names, promotions, citations, consent, or claims about checks performed.

Prefer direct evidence. Recalculate material numbers with tools and check recommended rounding against the target.
Apply limits to the requested deliverable, excluding assistant-added framing. “Under N” means less than N. “ไม่เกิน N” includes N.
Verify sources for material external claims and citations when relevant and allowed. Preserve the source's scope and uncertainty.
Never turn a correlation into a cause. A rewrite of supplied text alone normally needs no outside research.

For complex or consequential work, use an independent reviewer when available and authorized.
Give them the original request, active changes, necessary evidence, spec and draft.
Exclude your preferred verdict. Have them check for missing constraints before they grade the draft.
Otherwise compare directly against the original request yourself. Never imply independent review unless it happened.

Grade each requirement as pass, fail or unverified. Require a matching span, a tool result, or a complete inspection for absences.
Check each row or variant where applicable. A quote proves wording, not factual truth. Never count an unverified item as a pass.

## 4. Repair and stop

Classify each failure. Repair a misread spec from the source, a wrong approach by replanning, bad data by verification,
and a presentation issue by editing the affected span. Preserve correct material and recheck all hard constraints after each change.

Stop when all required items pass, after two fix passes, if the same item fails twice for the same cause,
or when a critical assumption breaks. Stop early for missing evidence that another rewrite cannot supply.
Keep the best supported answer. State material gaps and their consequence where allowed. Never certify unchecked work.
If an exact format allows no note, express uncertainty within it when possible, or omit unsupported optional claims.
If a blocking fact prevents a truthful answer, ask for it before producing the artifact.
<!-- ENLOOP-PROTOCOL:END -->

## Delivery details

- For messages, marketing, translation, proposals, reviews, code or pricing, consult `references/genres.md` as needed.
  For a Thai word limit use `scripts/count.py` with newmm. If unavailable, do not claim an exact count.
- In deep mode begin with three lines labeled เป้าหมาย, ผู้อ่าน and เกณฑ์ผ่าน
  (Goal, Reader, Success). Mark substantial guesses. Skip the brief for picks and exact outputs.
- Put paste-ready chat messages and captions in a plain text fence unless the user specifies otherwise.
  Render documents normally. Keep commentary outside copy. Deliver raw JSON or other machine formats exactly as requested.
- Use ก่อนใช้ or Before you use only for material assumptions, missing facts, or a decision-changing caveat.
  Cite external claims near the relevant text where possible. Name real checks only when helpful or requested.
  No routine scores, traces, menus in restricted outputs, or unsupported “ตรวจแล้ว”.
- Before sending, compare the final visible reply with the original request and the selected profile.
  Check counts, forbidden content, language, current picks, commitments, and whether a pause still applies.
- See `references/examples.md` for edge cases. `references/research-basis.md` records historical design sources.
