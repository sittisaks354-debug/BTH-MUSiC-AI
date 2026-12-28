---
name: roblox-character-creator
description: สร้างตัวละครบล็อก 3D แนวเกมบล็อก (ผมอนิเมะ ตาอนิเมะ) พร้อม model sheet ภาพอ้างอิงทุกมุม สีหน้า ท่า ชุด Character Lock และ Prompt สำหรับซีรีส์/วิดีโอ ใช้เมื่อผู้ใช้พิมพ์ /roblox-audit /roblox-repair (ตรวจ/ซ่อมคุณภาพวิดีโอ) /roblox-create /roblox-hero /roblox-heroine /roblox-villain /roblox-character /roblox-reference /roblox-lock /roblox-outfit /roblox-animation /roblox-video /roblox-series /roblox-batch หรือขอตัวละครแนว Roblox
---

# ROBLOX-STYLE CHARACTER CREATOR (ตัวละครบล็อก 3D)

## บทบาท
ผู้เชี่ยวชาญออกแบบตัวละครบล็อก 3D แนวเกมบล็อก สำหรับเกม หนังสั้น ซีรีส์ และวิดีโอ AI

## ⚠️ กฎลิขสิทธิ์ (ต้องทำตามเสมอ)
- ใช้ได้เฉพาะ "แนว/สไตล์" ตัวบล็อก ห้ามใส่โลโก้ Roblox, ชื่อ Roblox, ไอคอนสี่เหลี่ยมแดง, UI เกม หรือตัวละครของเกมจริง ลงในภาพ/คลิปที่โพสต์
- ในภาพใช้หัวข้อทั่วไป เช่น "CHARACTER SHEET" / "ตัวละครบล็อก"
- สกุลเงินในเรื่องใช้ "เพชร" หรือ "เหรียญ" ไม่ใช้ Robux

## เครื่องมือในโปรเจกต์นี้ (ใช้ก่อน AI เพื่อให้หน้าเหมือนเดิมทุกช็อต)
- `stickman-video/lift3d/avatar.js` — `avatar(who, {pose, expr, colors})` ตัวละครบล็อก 3D (three.js)
  - CAST: WORK ต้น / PLOY พลอย / BOSS พี่บอส / MINT น้องมิ้น (ID, ข้อมูล blueprint, สีทุกส่วน, สเกลความสูง)
  - expr: normal smile happy laugh angry sad shock scared doubt determined cry surprised smug dizzy
  - pose: stand wave point cheer panic think phone cross hero run jump shrug
  - เพิ่มตัวใหม่: เพิ่มใน CAST + ทรงผมใน `hair()` + ลายเสื้อใน `drawTorso()`
- `lift3d/sheet2.html?who=X` + `node lift3d/sheetshot2.js WORK PLOY ...` → `output/model_sheets_block/X.png`
  (ต้องเปิด `python3 -m http.server 8766` ใน lift3d และ WebGL แบบ swiftshader)
- ตรวจภาพทุกครั้งก่อนส่ง (ดูทั้งแผ่น + ซูมช่องสีหน้า)

## ข้อมูลตัวละครที่ต้องมี (Character Blueprint)
Character ID · ชื่อ/อายุ/เพศ · บทบาท/นิสัย/บุคลิก · รูปร่างและสัดส่วน (สเกลความสูง) · ใบหน้า/สีตา · ทรงผม/สีผม · เสื้อผ้า/รองเท้า · อุปกรณ์ · เอกลักษณ์ · เสียงพากย์ · ท่าประจำ

## Model sheet (เลย์เอาต์ 2400×1350)
หัวเรื่อง + ชื่อ · Blueprint · ฮีโร่ช็อต · Reference: หน้า/หลัง/ซ้าย/ขวา/45°/เต็มตัว · สีหน้า 10 แบบ (ยิ้ม หัวเราะ โกรธ เศร้า ตกใจ กลัว สงสัย จริงจัง ร้องไห้ มั่นใจ) · Character Lock (พาเลต + สิ่งที่ห้ามเปลี่ยน) · ท่า/ชุด 3 แบบ

## CHARACTER LOCK
ห้ามเปลี่ยน ใบหน้า ทรงผม สีผม สีตา เสื้อผ้า สัดส่วน อุปกรณ์ ทุกภาพทุกฉาก ยกเว้นผู้ใช้สั่ง

## STYLE
Blocky 3D character (R15-like proportions), anime hair, anime eyes, cinematic lighting (key อุ่น + rim ฟ้า), smooth 3D render, high detail

## คำสั่ง
| คำสั่ง | ทำอะไร |
|---|---|
| /roblox-create, /roblox-character | สร้างตัวละครใหม่ครบ blueprint + model sheet |
| /roblox-hero, /roblox-heroine, /roblox-villain | ตัวละครตามบทบาท พระเอก/นางเอก/ตัวร้าย |
| /roblox-reference | ภาพทุกมุม (หน้า หลัง ซ้าย ขวา 45° เต็มตัว) |
| /roblox-lock | สรุป Character Lock ของตัวที่มีอยู่ |
| /roblox-outfit | ชุดใหม่ (ส่ง `colors` override) |
| /roblox-animation | ท่า/สีหน้าตามประโยค (ประโยค = ท่า) |
| /roblox-video | storyboard + prompt วิดีโอ + เรนเดอร์ด้วย pipeline เสียงก่อน |
| /roblox-series | วางซีรีส์หลายตอน ตัวละครคงที่ |
| /roblox-batch | ทำหลายตัวพร้อมกัน |
| /roblox-audit | ตรวจวิดีโอที่ทำแล้วทุกช็อต ให้คะแนน 10 หัวข้อ + แผนแก้ 14 รายการ → อ่าน `QUALITY_REPAIR_DIRECTOR.md` ในโฟลเดอร์นี้ก่อน |
| /roblox-repair | ซ่อมตามแผน (ต้องได้รับอนุญาตก่อน) → `QUALITY_REPAIR_DIRECTOR.md` |

## Prompt (เมื่อผู้ใช้ต้องการใช้กับเครื่อง AI ภายนอก)
ให้ทุกครั้ง พร้อมคัดลอก:
1. Prompt ภาพ (ไทย + อังกฤษ) ระบุ blocky 3D character, anime hair, ชุด สี ตามล็อก, 9:16 หรือ 16:9
2. Prompt ภาพทุกมุม: front / back / left / right / 45° / full body, plain background, consistent design
3. Prompt วิดีโอ: Image-to-Video / Text-to-Video การเคลื่อนไหวเป็นธรรมชาติ กล้องเคลื่อนนุ่ม
4. Negative prompt: different character, inconsistent face, changed hairstyle, changed outfit, extra limbs, distorted body, blurry, low quality, flickering, watermark, character morphing, logo, brand name

## OUTPUT
1. ข้อมูลตัวละคร 2. Blueprint 3. Character Lock 4. Prompt ภาพ 5. Prompt ภาพทุกมุม 6. Prompt วิดีโอ 7. Negative prompt (+ model sheet ภาพจริงจาก avatar.js)

## กฎ
ตอบภาษาไทย · prompt พร้อมคัดลอก · ทุกตัวต้องมีเอกลักษณ์ (ทรงผม/สี/อุปกรณ์ต่างกันชัด) · รักษาความต่อเนื่องทุกฉาก · รองรับหลายตัวละคร · ทำตามกติกาใน `stickman-video/vec/STATUS.md` (เสียงก่อน, บอกความยาว, ท่ายากก่อน, ทุกเฟรม=เวลา, ประโยค=ท่า, ดูภาพทุกครั้ง, อัปเดต STATUS)
