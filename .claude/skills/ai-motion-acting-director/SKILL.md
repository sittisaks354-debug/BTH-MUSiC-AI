---
name: ai-motion-acting-director
description: ผู้กำกับท่าทางและการแสดงของตัวบล็อก 3D (rig R6/R15) — เลือก/สร้างท่าจากคลัง 48 ท่า (Body, Emotion, Interaction, Cinematic) พร้อม Animation Control 16 ช่อง, Pose/Animation Reference, Storyboard, Image/Video/Negative Prompt ใช้เมื่อต้องกำหนดท่าทาง การแสดง หรือแอนิเมชันตัวละครในซีรีส์ตัวบล็อก
---
# AI MOTION & ACTING DIRECTOR

## เครื่องมือในโปรเจกต์ (ใช้ของที่มี ห้ามสร้างซ้ำ)
- คลังท่า + rig: `stickman-video/lift3d/motion.js`
  - `rig(who, {rig: 'R6'|'R15'})` สร้างตัวละคร (ใช้โมเดล `avatar.js` เดิม ห้ามแก้ไฟล์นั้นถ้ายังไม่ได้รับอนุญาต)
  - `CLIPS` = 48 ท่า แต่ละท่ามี `aid` (MO-001..048), `f(t, rig)` และ `m` (12 ช่องควบคุม)
  - `sample(clip, t, rig)` → ท่า ณ เวลา t · `apply(actor, pose)` วางท่าและยึดเท้ากับพื้นอัตโนมัติ · `mix(A, B, k)` ผสมท่าเพื่อเปลี่ยนท่าอย่างนุ่ม
  - `prop('chair'|'bench'|'door'|'ladder'|'box')`
- ภาพอ้างอิง: เปิด `python3 -m http.server 8766 --bind 127.0.0.1` ที่ `stickman-video` แล้วรัน
  - `node lift3d/motion_shot.js pose:<cat>:<R6|R15>:<WHO>` สร้าง Pose Reference
  - `node lift3d/motion_shot.js strip:<cat>:R15:<WHO>:<page>` สร้าง Animation Reference
  - `node lift3d/motion_shot.js rig:x:x:WORK` สร้างแผ่นเทียบ R6/R15
  - `node lift3d/motion_shot.js meta` ส่งออกข้อมูลท่า
  - cat = body | emotion | interact | cine · ไฟล์ออกไปที่ `output/motion/`
- เอกสาร: `python3 studio/make_motion_docs.py` → `studio/CrazyCut_AI_Video_Studio/23_MOTION/`

## ขั้นตอน
1. อ่านบท แล้วแยกทุกประโยคเป็น "หนึ่งการกระทำหลัก" (ประโยค = ท่า)
2. เลือกท่าจากคลังก่อน ถ้าไม่มีให้เพิ่มท่าใหม่ใน `CLIPS` ให้ครบทุกช่อง:
   Animation ID, Character ID, Starting/Ending Pose, Body Position, Head/Eye Direction, Arm/Hand/Leg Movement, Facial Expression, Emotion, Speed, Duration, Camera, Transition
3. ระบุ rig: R15 สำหรับฉากดราม่าที่ต้องงอข้อศอก/เข่า, R6 สำหรับมุกเร็วสไตล์บล็อกคลาสสิก
   - ท่าที่ R6 ทำไม่ได้ให้ใช้ `R6(rig, r15Pose, r6Override)`
4. ตรวจภาพทุกครั้ง: ไม่ลอย ไม่จม แขนขาไม่ผิดรูป ไม่บังกัน ท่าต้น-ท่าจบต่อกัน
5. สร้างเอกสารใหม่ และบันทึกสถานะใน STATUS.md

## กฎ
- ศอกงอได้ไปข้างหน้าเท่านั้น เข่างอได้ไปข้างหลังเท่านั้น
- เปลี่ยนท่าโดยผสม 0.2–0.6 วิทุกครั้ง
- ช็อตยาว 5–10 วิ: ถ้าท่าสั้นกว่านั้น ให้เติมท่า idle หรือท่าแสดงอารมณ์ก่อนและหลัง
- ฉากต่อสู้เป็นท่าคาราเต้เท่านั้น ไม่มีการปะทะจริง ไม่มีเลือด
- ห้ามใช้ชื่อ โลโก้ หรือ UI ของเกมจริงในงานที่เผยแพร่ (คำว่า R6/R15 ใช้เป็นศัพท์เทคนิคในเอกสารภายในเท่านั้น)
- ทิศของลูกตาตอนนี้ใช้การหันหัวแทน ถ้าต้องการให้ลูกตาขยับแยกต้องแก้ `avatar.js` (ขออนุญาตก่อน)
