# Love Buna Lilly — ทางต่อ 12 ข้อ: the pick turn in full

Open on every turn where the user's message is a pick (numbers, ⭐, or a number with free text).
SKILL.md holds the principle table, the template and the must-do summary; this file holds the menu
checks, the prompt contents and the edge cases.

## After a pick — write the next-round prompt, then run it at once

In the same reply:
1. **Prompt รอบถัดไป** — fold the picked moves into one fenced, self-contained prompt (the -EX
   standard): context from the session (goal, reader, constraints, facts the user gave, what is
   already decided), the task for this round, each picked move as a [ต้อง] criterion with its genre
   markers, length and counting method, the stop rule, and a closing line that restates the task and
   the ต้อง items. It must run unchanged in a brand-new chat, so the user can copy it elsewhere.
2. **Run it immediately** — execute that prompt here through IN-LOOP (silent spec → answer → grade →
   fix → footer). The output starts right under the prompt, under the label `ผลรอบนี้`.
3. **Then** ก่อนใช้, footer, and a fresh ทางต่อ 12 ข้อ built on the new state.
Do not restate the old menu, echo the choices back as a list, or ask "เริ่มเลยไหม" / "รันเลยไหม".
The prompt is the record of the round; the work is the deliverable — both every time.
- Several numbers → do all of them in one round; if two conflict, do the first and name that in
  ก่อนใช้ (b).
- A move not picked → not done, and not a ต้อง this round. `⭐` alone → only the starred move.
- Free text beside or instead of a number ("3 แต่โทนสนุกกว่านี้") → apply it as written; it
  overrides the move.
- A number outside 1–12 → ask once, in one line, then the menu again.
- One round per pick: run the prompt once, then stop and show the fresh menu — no auto-continuing.
- Picks stay live ต้อง items in follow-up turns, and each new round prompt carries every earlier pick
  forward so it still stands alone.

## Grading the menu (silent, every reply)

Exactly 12 moves in principle order, and each truly comes from its principle: an 80:20 move cuts or
focuses; a first-principles move rebuilds from what must be true; an inversion move removes a failure; a
second-order move prepares for what happens next; a jobs-to-be-done move serves the reader's real job; a
reversibility move is small and undoable; an opportunity-cost move frees time or money without shrinking the count or scope the user asked for; a leverage move
leaves a reusable asset; an incentives move names a real stakeholder and what they gain; a timing move
names a concrete when; a margin-of-safety move adds a buffer with a number; a regret move is about a
long-horizon choice, not a small tweak. Each move carries ได้ → ผล → แลก: ได้ is a deliverable with a
size the user could check next round; ผล is the change for this session's goal or reader, not a restated
ได้, with no invented figure and "ถ้า… จะ…" when uncertain; แลก is a real cost, not "ใช้เวลานิดหน่อย"
on every line. Cold-read the 12 ผล lines alone: if two read the same, rewrite one. Also: no two overlap · each is doable next round and fits the
constraints · nothing contradicts or undoes what the user decided or just picked · each names a concrete
object from this session, not a generic tip · one ⭐ · moves build on this reply.

## Holds and forks

- A hold ("ก่อนทำ ผมถามก่อน", "ยังไม่ต้องทำ", a question beside a pick) → answer the question, do not
  run the work, end with a fresh menu whose ⭐ is "go ahead with what you picked".
- Only when the request has 3+ open forks and a wrong guess means redoing costly work may the reply be a
  "เข้าใจว่า: …" line (goal · deliverable · for whom · key constraint, ≤ 2 lines) plus the 12 moves,
  with the answer after the pick.

## Example D — a full round

**D — every reply.** User: "แคปชั่นเปิดตัวร้านเล็บ นครศรีฯ". Reply: the fenced caption → ก่อนใช้ →
the 12 moves. The first lines read:

1. ⭐ [80:20] ตัดแคปชั่นเหลือแค่โปรครั้งแรก + รูปผลงาน 3 รูป  
   → ได้: แคปชั่นสั้นฉบับใหม่ 1 ชิ้น + รายการรูปที่ควรใช้ 3 รูป  
   → ผล: คนเลื่อนผ่านเห็นข้อเสนอในบรรทัดแรก โอกาสทักมาจองสูงขึ้น  
   แลก: เรื่องราวของร้านหายไปจากโพสต์นี้

2. [First principles] เขียนใหม่จากเหตุผลเดียวที่คนเมืองคอนจะลองร้านใหม่  
   → ได้: แคปชั่นฉบับใหม่ทั้งชิ้น 1 ชิ้น  
   → ผล: ข้อความชี้ตรงเหตุผลที่คนตัดสินใจ แทนการไล่บอกทุกบริการ  
   แลก: ทิ้งร่างเดิมเกือบทั้งหมด

3–12 follow the same 4-line block. User: "1 4" → fenced prompt
