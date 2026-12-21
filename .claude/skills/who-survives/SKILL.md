---
name: who-survives
description: ทำคลิปยาวซีรีส์ "ถ้า... ใครจะรอด?" (2-3 นาที แนวตั้ง 9:16) ตัวละคร 4 คน (ต้น/พลอย/พี่บอส/น้องมิ้น) ติดอยู่ในสถานการณ์ 3 ด่าน ให้คนดูทายว่าใครรอด + ความรู้เอาตัวรอดจริง ใช้เมื่อผู้ใช้ขอภาคใหม่ของซีรีส์ใครจะรอด หรือแนว "ถ้า...จะเกิดอะไรขึ้น"
---

# ซีรีส์ "ถ้า... ใครจะรอด?"

## โครงคลิป (ภาค 1 = ติดลิฟต์ 24 ชม. → episodes/lift1.py)
1. 0-3 วิ: คำถามใหญ่บนจอ + จอสั่น/แฟลช
2. เฉลยปริศนาของคลิปก่อน (แถบเหลือง prev) ถ้ามี
3. แนะนำ 4 คน (ซูมทีละคน): ต้น สายตื่นตูม / พลอย สายใจเย็น / พี่บอส มั่นใจเกินร้อย / น้องมิ้น เด็กฝึกงานติดโซเชียล
4. "ทายไว้ก่อน ใครรอดคนสุดท้าย พิมพ์ชื่อในคอมเมนต์"
5. 3 ด่าน: เหตุการณ์ → แต่ละคนเลือกต่างกัน → นับถอยหลัง 3 วิ (count=True, hold=3.2) → เฉลย stamp "ตกรอบ" → การ์ดความรู้ ❌/✅ → มุกตลกต่อ
6. จบ: ผู้รอด (stamp win) → สรุป 3 ข้อ → "ทายถูกพิมพ์ รอด" + ให้เลือกหัวข้อภาคหน้า
- ความยาวเป้า 2:00-2:30 (ภาค 1 = 2:11) ถ้าสั้นไปให้เพิ่มมุกระหว่างด่าน
- ความรู้ต้องถูกต้อง ใส่ไว้ใน docstring ของไฟล์ตอน ไม่แต่งตัวเลขเอง

## ไฟล์
- ภาพ: `stickman-video/lift/engine.js` (ช่องลิฟต์ตัดขวาง โทนหนัง ไฟปกติ/ไฟสำรองแดง) → ภาคใหม่ที่ฉากต่างไป ให้เพิ่มฟังก์ชันฉากใหม่แทน shaft/cabin
- สถานะต่อเฟรม: `lift/video.html` (stateAt) ค่าคงอยู่ข้ามช็อต: banner light mode alarmBtn torch ch ; ค่าเฉพาะช็อต: title prev card count stamp win clock shake flash cam drop doorOpen
- ตอน: `episodes/<name>.py` ใช้ `sh(spk, say, subtitle, v=dict(...), sfx=[(t,"name")], hold=)`
- ผู้พูด: NARR WORK PLOY BOSS MINT (ตั้งเสียงใน setup) ; ท่า: stand panic pry jump phone sit sitout faint point breath cheer think ; หน้า: normal happy grin calm shock scared angry determined smug sad dizzy breath
- SFX ที่ใช้ได้: boom thud rumble creak sting whoosh pop ding clock drumroll trombone applause sparkle swish (ไม่มี alarm/boing/click)

## คำสั่ง
```
cd stickman-video
python3 lift/make_lift.py <name> episodes/<name>.py        # เสียง+มิกซ์+ไทม์ไลน์ (ค่า v ถูกอบลง JSON ตอนนี้ แก้ v แล้วต้องรันใหม่)
node lift/render.js <name> 26,34                             # ทดสอบช่วงเวลา (ไม่มีเสียง)
node lift/render.js <name>                                   # เต็มคลิป ~10 นาที -> lift/out/<name>_9x16.mp4
ffmpeg -i lift/out/<name>_9x16.mp4 -vf "fps=1/4,scale=216:384,tile=11x3" -frames:v 1 sheet.jpg   # ตรวจทั้งคลิป
```
ปก: `lift/cover_bg.html` → `output/covers/bg_<name>.png` แล้ว `node output/covers/cover.js items.json` (pos top) แล้วอบปก 0.4 วิแรก
- ห้ามใช้ ctx.filter ใน engine (ช้ามาก)

## ฉากที่มีแล้ว (v.set)
- (ไม่ใส่) = ลิฟต์ · `room` = ห้องคอนโดไฟดับ (city candle fire smoke stove fridge buckets day) → blackout1 · `forest` = ป่า (light 1 กลางวัน/0 กลางคืน, stream campfire mush sos heli day) → forest1 · `office` = ออฟฟิศน้ำท่วม (water 0-1 ระดับน้ำ, rain, spark ไฟช็อตที่ปลั๊ก, breaker สับคัทเอาท์ที่ผนังซ้าย, ลิฟต์ขวา, ป้ายบันไดหนีไฟ) → flood1
- ตัวละครออกจากฉาก: ch={WHO:{hide:True}}

## กล้องภาพยนตร์ (อัตโนมัติใน video.html → cinema())
- ตัดชอตทุกประโยค: ใกล้ / ข้ามไหล่ (ไหล่ผู้ฟังเป็นฉากหน้า) / กลาง / มุมต่ำ (ตอนมั่นใจ smug/determined/cheer) / มุมเอียง (ตอนตกใจ scared/shock/panic) + ดันกล้องช้าๆ ในชอต
- นับถอยหลัง = กว้างดันเข้า · เฉลย stamp = ซูมกระแทกใกล้ · การ์ดความรู้ = กว้างถอยออก · เปิดด่าน = establishing ถอยออก · ผู้บรรยาย = กว้าง/ทูช็อต หรือซูมตัวที่ใส่ cam

## หัวข้อภาคต่อไป
(ทำแล้ว: ลิฟต์=พลอย ไฟดับ=ต้น หลงป่า=มิ้น น้ำท่วม=พี่บอส) ติดเกาะ / แผ่นดินไหว — ให้คนดูเลือกจากคอมเมนต์
