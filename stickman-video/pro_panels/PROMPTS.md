# ชุดคำสั่งสร้างภาพระดับมืออาชีพ — "คนผ่านทาง ตอนที่ 1"

## ขั้นตอน (ฟรี)
1. เปิดเครื่องมือ AI วาดภาพที่ใช้ฟรี: **Google Gemini / ImageFX**, **Microsoft Designer (Bing Image Creator)**, **Leonardo.ai**, **Ideogram**
2. ตั้งสัดส่วน **9:16 แนวตั้ง** แล้วคัดลอก prompt ทีละภาพ (ภาพละ 2–4 ครั้ง แล้วเลือกที่สวยที่สุด)
3. เซฟชื่อไฟล์ตามตาราง (เช่น `01_ruins.png`) ไว้ในโฟลเดอร์ `pro_panels/`
4. รัน `python3 make_from_drawings.py pro_panels/project.json` → ได้ `output/pro_manga_9x16.mp4`
   (ระบบใส่ลูกโป่งคำพูดภาษาไทย เสียงพากย์ 1.5x เพลง เอฟเฟกต์ กล้องเคลื่อนไหว ให้อัตโนมัติ)

## สไตล์ — ต่อท้ายทุก prompt
`black and white manga panel, hand-drawn ink line art by a professional mangaka, bold inked outlines, dense cross-hatching and hatching lines, screentone dots, gray ink wash, seinen action manga, dramatic composition, monochrome, not a photo, not 3D, no text, no letters, no speech bubbles, no watermark`

## ตัวละคร — ใช้ข้อความเดิมทุกภาพ เพื่อให้หน้าตาเหมือนกัน
- **RAM** = `a young man with messy black hair, a tattered white scarf and a torn dark jacket`
- **BEAST** = `a giant horned cyclops monster with cracked stone skin and a mouth full of fangs`
- **NEW** = `a frightened little boy`

## ภาพทั้ง 10 ช่อง (ผู้กำกับวางช็อตแล้ว)
| ไฟล์ | ช็อต | Prompt (ต่อท้ายด้วยสไตล์ด้านบน) |
|---|---|---|
| `01_ruins.png` | Wide, มุมสูง | WIDE ESTABLISHING SHOT of a destroyed city after a monster attack, collapsed skyscrapers, huge smoke clouds filling the sky, rubble and debris in the foreground, no people |
| `02_beast.png` | Close-up มุมต่ำ | EXTREME CLOSE-UP of the face of BEAST roaring at the camera, one giant eye glaring, open jaws with fangs, flying debris, radial speed lines |
| `03_kid.png` | Medium, มุมสูงกดลง | HIGH ANGLE SHOT, NEW crouching in rubble covering his head and crying, a huge monster claw reaching down at him from the top of the frame, heavy shadow |
| `04_arrival.png` | Wide, ย้อนแสง | WIDE SHOT, a tiny black silhouette of a lone man walking toward the camera through thick dust and smoke, scarf blowing, bright light rays behind him, ruined city |
| `05_face.png` | Close-up | CLOSE-UP face of RAM looking up with a calm cold stare, wind blowing his hair and scarf, half of the face in deep shadow |
| `06_lunge.png` | Dynamic, เอียงกล้อง | ACTION SHOT, the giant stone claw of BEAST slamming down toward the camera, extreme perspective, diagonal speed lines, rocks flying |
| `07_punch.png` | Impact, กำปั้นพุ่งเข้ากล้อง | IMPACT SHOT, a bandaged fist punching straight at the camera with extreme foreshortening, huge shockwave burst and radial focus lines behind the fist, debris exploding, only the fist and forearm visible |
| `08_after.png` | Full body, มุมต่ำ | LOW ANGLE FULL BODY SHOT, RAM standing silently in settling dust, the giant defeated monster lying collapsed in the rubble behind him, epic aftermath |
| `09_smile.png` | Medium close-up, แสงเย็น | MEDIUM SHOT, RAM looking back over his shoulder with a faint gentle smile, sunset light, a little boy small in the background watching him |
| `10_cta.png` | Wide, ปิดเรื่อง | VERY WIDE SHOT, a tiny silhouette of a lone man walking away along a ruined road toward the horizon, huge empty sky, mysterious mood |

> เคล็ดลับมืออาชีพ: ถ้าหน้าตัวละครไม่ตรงกันในแต่ละภาพ ให้อัปโหลดภาพที่ชอบที่สุดเป็น "ภาพอ้างอิง" (reference) ในเครื่องมือที่รองรับ เช่น Gemini, Leonardo (Character Reference)
