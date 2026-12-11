# ชุดคำสั่งสร้างภาพระดับมืออาชีพ — "คนผ่านทาง ตอนที่ 1"

## ขั้นตอน (ฟรี)
1. เปิดเครื่องมือ AI วาดภาพที่ใช้ฟรี: **Google Gemini / ImageFX**, **Microsoft Designer (Bing Image Creator)**, **Leonardo.ai**, **Ideogram**
2. ตั้งสัดส่วน **9:16 แนวตั้ง** แล้วคัดลอก prompt ทีละภาพ (ภาพละ 2–4 ครั้ง แล้วเลือกที่สวยที่สุด)
3. เซฟชื่อไฟล์ตามตาราง (เช่น `01_ruins.png`) ไว้ในโฟลเดอร์ `pro_panels/`
4. รัน `python3 make_from_drawings.py pro_panels/project.json` → ได้ `output/pro_manga_9x16.mp4`
   (ระบบใส่ลูกโป่งคำพูดภาษาไทย เสียงพากย์ 1.5x เพลง เอฟเฟกต์ กล้องเคลื่อนไหว ให้อัตโนมัติ)

## สไตล์ — ต่อท้ายทุก prompt
`professional black and white manga page art, seinen action manga style, highly detailed ink linework, dense cross-hatching, gray ink wash shading, screentone, dramatic lighting, cinematic composition, vertical 9:16, no text, no letters, no speech bubbles, no watermark`

## ตัวละคร — ใช้ข้อความเดิมทุกภาพ เพื่อให้หน้าตาเหมือนกัน
- **RAM** = `a lean young man in his twenties with messy shoulder-length black hair, calm tired half-lidded eyes, a small bandage on his left cheek, a torn dark hooded jacket, a long tattered white scarf, bandaged fists`
- **BEAST** = `a gigantic rock-skinned monster with one huge slit-pupil eye, curved horns, cracked stone skin and a jagged mouth full of fangs`
- **NEW** = `a frightened 8-year-old Thai boy in a dusty oversized t-shirt`

## ภาพทั้ง 10 ช่อง (ผู้กำกับวางช็อตแล้ว)
| ไฟล์ | ช็อต | Prompt (ต่อท้ายด้วยสไตล์ด้านบน) |
|---|---|---|
| `01_ruins.png` | Wide, มุมสูง | a destroyed modern Thai city after a monster attack, collapsed buildings, huge smoke clouds in the sky, rubble and debris in the foreground, empty space at the top |
| `02_beast.png` | Close-up มุมต่ำ | extreme close-up of BEAST roaring toward the camera, its huge eye glaring, debris flying, radial speed lines |
| `03_kid.png` | Medium, มุมสูงกดลง | NEW crouching among rubble covering his head, crying, the enormous clawed hand of BEAST reaching down toward him from above, deep shadow over him |
| `04_arrival.png` | Wide, ย้อนแสง | backlit silhouette of RAM walking calmly through thick dust and smoke, scarf blowing in the wind, light rays behind him, small figure in a large frame |
| `05_face.png` | Close-up | close-up of RAM's face looking up with a calm but cold expression, wind blowing his hair and scarf, strong shadow on half of the face |
| `06_lunge.png` | Dynamic, เอียงกล้อง | BEAST's giant clawed hand slamming down toward the camera, diagonal speed lines, flying rocks, extreme motion |
| `07_punch.png` | Impact, กำปั้นพุ่งเข้ากล้อง | RAM's bandaged fist punching straight toward the camera, extreme foreshortening, shockwave burst behind, radial focus lines, debris exploding |
| `08_after.png` | Full body, มุมต่ำ | RAM standing tall and silent in the settling dust, defeated BEAST collapsed in the rubble far behind him, scarf drifting, epic aftermath mood |
| `09_smile.png` | Medium close-up, แสงเย็น | RAM glancing back over his shoulder with a faint gentle smile, sunset light, NEW small in the background watching him |
| `10_cta.png` | Wide, ปิดเรื่อง | tiny silhouette of RAM walking away along a ruined road toward the horizon, huge sky, mostly empty space, mysterious mood |

> เคล็ดลับมืออาชีพ: ถ้าหน้าตัวละครไม่ตรงกันในแต่ละภาพ ให้อัปโหลดภาพที่ชอบที่สุดเป็น "ภาพอ้างอิง" (reference) ในเครื่องมือที่รองรับ เช่น Gemini, Leonardo (Character Reference)
