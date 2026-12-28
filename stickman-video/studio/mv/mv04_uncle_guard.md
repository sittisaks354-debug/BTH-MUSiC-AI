# MV04 "ลุงยามคืนปีใหม่" เวอร์ชันเพลงร้อง
ผู้ใช้สั่ง 26 ธ.ค.: แก้ MV04 ใส่เพลงที่มีคนร้อง (อนุญาตใช้โควตา Hugging Face ฟรีกับเพลงนี้) · เวอร์ชันบรรเลงเดิมเก็บไว้ที่ episodes/mv04.py

## Tags A
Thai pop rock ballad, 120 bpm, emotional heartwarming New Year song, starts soft with piano and strings, builds to big uplifting anthem chorus with drums and electric guitars, warm clear male Thai lead vocal, sweet female Thai vocal in verse 2, group choir in final chorus, catchy sing-along hook, polished modern production

## Tags B
Thai acoustic pop, 120 bpm, warm touching storytelling song, acoustic guitar and piano, soft claps, strings, grows into joyful sing-along New Year chorus with full band, clear gentle male Thai lead vocal, sweet female Thai vocal in verse 2, group choir final chorus, very catchy hook

## Lyrics
[Intro - Hook]
ลุงยาม ลุงยาม
ใครรู้บ้าง ลุงชื่ออะไร

[Verse 1]
ยืนตรงนี้มาสิบห้าปี
ฝนตกก็กางร่มให้
ใครทำงานดึกแค่ไหน
ยังมีกาแฟอุ่นๆ

[Pre-Chorus]
คืนสิ้นปี ทุกคนกลับบ้าน
โบกมือลา ไม่มีใครหัน

[Chorus]
สวัสดีปีใหม่ สวัสดีปีใหม่
ลุงบอกใคร ก็ไม่ได้ยิน
สวัสดีปีใหม่ สวัสดีปีใหม่
บะหมี่หนึ่งถ้วย คนเดียวจนชิน

[Verse 2 - Female Vocal]
พ่อคะ ปีนี้กลับบ้านไหม
หนูยังรออยู่ทุกปี

[Male Vocal]
พ่อติดเวรนะ ลูกคนดี
ไว้ปีหน้า ปีหน้านะ

[Pre-Chorus]
ไฟดับทั้งตึก ใครอยู่ข้างบน
หัวใจลุงเต้น ขึ้นไปดู

[Chorus - Group Choir]
สวัสดีปีใหม่ ลุงสมชาย
ทุกคนจำชื่อลุงได้
สวัสดีปีใหม่ ลุงสมชาย
ปีนี้ไม่ต้องเหงาแล้ว

[Bridge - Soft]
ลูกสาวยืนอยู่ตรงนั้น
หนูมาหาพ่อเองนะ
กอดกันไว้ให้นานๆ
ห้า สี่ สาม สอง หนึ่ง

[Final Chorus - Group Choir]
สวัสดีปีใหม่ ลุงสมชาย
สวัสดีปีใหม่ ทุกคน
สวัสดีปีใหม่ ลุงสมชาย
ขอบคุณที่อยู่ตรงนี้

[Outro]
ขอบคุณนะ ลุงสมชาย

## บันทึกการผลิต (26 ธ.ค. 2026)
- เพลง ACE-Step 2 แบบ (A seed 41, B seed 77) ความยาว 145 วิ · เลือก B: ถอดคำได้ครบกว่า ประโยคครบทุกท่อน จังหวะ 120
- `python3 studio/mv/make_mv04s.py` -> PAGE=story_mv4 เรนเดอร์ 4 ส่วน -> `studio.py finalize mv04s` · 48 ช็อต 140 วิ
- เลือกเพลงจากการวัดและถอดคำ ไม่ได้ฟังด้วยหู
- เรนเดอร์ครบ 4200 เฟรม · QC ผ่าน (140 วิ, -13.69 LUFS, 64.5 MB) · output/covers/mv04s_cover.mp4 · ส่งผู้ใช้ดูแล้ว รออนุมัติโพสต์ 31 ธ.ค. 17:00 FB+TT
