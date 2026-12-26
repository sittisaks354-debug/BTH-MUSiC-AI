# คำสั่งสร้างภาพ (prompt) — "ฮีโร่ประจำซอย ตอนที่ 1"

ใช้กับเครื่องมือ AI วาดภาพที่มีแบบฟรี เช่น Microsoft Designer / Bing Image Creator, Leonardo.ai, Ideogram, Google Gemini
หรือวาดมือเองแล้วถ่ายรูป/สแกนก็ได้ (ดีที่สุด)
- ตั้งสัดส่วนภาพเป็น **9:16 (แนวตั้ง)**
- เซฟเป็นชื่อตามหัวข้อ เช่น `01_hook.png` ไว้ในโฟลเดอร์นี้ แล้วรัน `python3 make_manga_images.py`
- **ห้ามใส่ตัวอักษรในภาพ** (ระบบจะใส่ลูกโป่งคำพูดภาษาไทยให้เอง)

**สไตล์ (ใส่ต่อท้ายทุก prompt):**
`black and white manga illustration, detailed ink linework, heavy cross-hatching, gray ink wash, screentone, dramatic shonen manga style, vertical 9:16, no text, no speech bubbles`

**ตัวละคร (ใช้คำเดิมทุกภาพ เพื่อให้หน้าเหมือนกัน):**
- KAI = `a 16-year-old Thai boy with spiky messy black hair, sharp determined eyes, black high-school gakuran uniform, long white scarf`
- MINT = `a 16-year-old Thai girl with a straight black bob haircut and blunt bangs, bored half-lidded eyes, white sailor school uniform with dark collar`
- CAT = `a small fluffy white cat`

| ไฟล์ | Prompt |
|---|---|
| `01_hook` | extreme close-up of KAI's intense eyes, narrow horizontal frame, strands of hair over forehead, dark background with floating dust |
| `02_title` | full-body heroic shot of KAI standing tall, scarf blowing in the wind, low camera angle, clouds and floating debris behind him, empty space at the bottom |
| `03_alley` | narrow Thai residential alley (soi) with concrete walls, utility poles and tangled power lines, a tree with a CAT sitting on a high branch, KAI in the foreground pointing up at the cat |
| `04_mint` | MINT looking unimpressed with arms crossed in the alley, KAI shouting passionately behind her |
| `05_power` | KAI powering up with clenched fist raised, aura of smoke and energy around him, rocks lifting off the ground, radial speed lines |
| `06_leap` | KAI leaping high into the air toward a tree, dynamic diagonal pose, scarf trailing, strong speed lines |
| `07_land` | CAT landing gracefully on the ground with eyes closed and a calm expression, small dust clouds, only KAI's dangling legs visible in the tree above |
| `08_stuck` | KAI hanging upside down from a tree branch by his legs, panicked face with sweat drops, comedic manga expression |
| `09_punch` | MINT and CAT side by side looking up with identical deadpan expressions, gloomy vertical lines above their heads |
| `10_cta` | small silhouette of KAI still hanging upside down from the tree at night, mostly black page with large empty space, cliffhanger mood |
