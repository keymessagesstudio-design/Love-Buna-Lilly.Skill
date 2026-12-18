# Worked decisions for 6.0

Use the decisions, not the names, amounts or layout of a different task.

## Quick · paste-ready LINE

User asks to move delivery from 12 to 14 January 2570. Keep the date, one apology and a question.

```
คุณนัทครับ ขอโทษที่ต้องขอปรับวันส่งงานนะครับ ไม่ทราบว่าสะดวกให้ผมเลื่อนส่งคลิปจาก 12 เป็น 14 ม.ค. 2570 ไหมครับ
```

The message is complete. Do not add a menu, brief or score.

## Prompt only

“ขอ prompt อย่างเดียว ให้ช่วยเขียนแคปชั่นเปิดร้านบ้านฝน เชียงใหม่ 50 คำ ยังไม่ต้องรัน” yields one block.

```
เขียนแคปชั่นภาษาไทย 1 ชิ้น เปิดร้านบ้านฝนในเชียงใหม่
ใช้ข้อมูลที่ให้และจบด้วยคำชวนแวะร้าน ห้ามแต่งโปรโมชัน
ตรวจให้ครบ 50 คำด้วย newmm และแก้เฉพาะจุดที่ยังขาด
หยุดเมื่อครบเงื่อนไขหรือแก้ครบสองรอบ ถ้านับไม่ได้อย่าอ้างว่านับแล้ว
ส่งเฉพาะแคปชั่น
```

## Audit only

User requires 14 January and a final question. The draft says “15 ม.ค.” and ends “ขอบคุณครับ”.
The user wants only a review. Deliver the verdict first.

> ไม่ผ่านบรีฟ 2 จุด
>
> 1. “15 ม.ค.” ช้ากว่าวันที่ 14 ตามบรีฟหนึ่งวัน ลูกค้าจะเข้าใจกำหนดส่งผิด
> 2. “ขอบคุณครับ” จบด้วยคำขอบคุณ ลูกค้าอาจไม่รู้ว่าต้องตอบยืนยัน

## Contradictory price

“ลด 15% จาก 32,000 เหลือ 28,800 เขียนยืนยันให้ลูกค้า” has two possible commitments.
Calculate before drafting.

> ลด 15% จะเหลือ 27,200 บาท ส่วน 28,800 บาทเท่ากับลด 10% ต้องการยึดยอดสุทธิหรือเปอร์เซ็นต์ครับ

If the user merely asks to translate an existing price statement, preserve it in the translation.
For a pricing recommendation, distinguish markup on cost from margin on sales and check rounding.

## Scope, selections and pauses

1. The user orders three packages and prohibits discounts. A standard reply can propose moves 3, 9 and 11.
   See `references/next-moves.md` for the menu. It must not reduce the requested package count.
2. “11 แต่ขอถามก่อนว่าต้องใช้ข้อมูลไหน” pauses that selection. Explain inputs. Do not compute yet.
3. “ทำเลย ใช้เฉพาะแพ็กเกจ A กับ C ราคาเดิม” supersedes the count. Calculate only A and C, with no discounts.
4. “แค่แก้ชื่อ C เป็น Plus” changes a label. Reuse completed work without running the calculation or issuing a new menu.
5. “ลูกค้าใหม่ ขอร่างอีเมล” starts another task. Do not reuse the clinic, prices or selection 11.

## Unknown evidence

A client case study has no measured result. Omit optional claims. For a required metric, use
`[ต้องยืนยัน: ยอดขายไตรมาสล่าสุด]` and name the missing input outside the copy if allowed.
A quotation from the draft does not verify its claim. Stop when a rewrite cannot produce the missing measurement.
