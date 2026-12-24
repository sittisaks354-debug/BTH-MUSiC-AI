# ขั้นตอนทำ MV 1 เพลง (ทุกคำสั่งรันจาก stickman-video/)
1. เนื้อเพลง + แนวเพลง → `studio/mv/<งาน>.md`
2. สร้างเพลง (ACE-Step 1.5 โควตาฟรี ต้องขออนุญาต) → `python3 studio/mv/make_song.py ออก seed 150` ทำ 2-3 แบบ ให้ผู้ใช้เลือก
3. วิเคราะห์เพลง → `python3 studio/ROBLOX_MUSICVERSE_STUDIO/analyze_song.py เพลง.mp3 <งาน>` ได้ BPM คำร้องพร้อมเวลา และข้อมูลขยับปาก
4. บทช็อต 1 บรรทัดเพลง = 1 ช็อต → `episodes/<งาน>.py`
5. ไทม์ไลน์ + มิกซ์ → `python3 studio/mv/make_mv.py` (ตอนนี้รองรับ mv01)
6. ภาพนิ่งตรวจทุกท่อน แล้วเรนเดอร์ 4 ส่วนพร้อมกัน (ราว 3.4 วิ/เฟรม/ส่วน)
7. `python3 studio/system/studio.py finalize <งาน>` รวมไฟล์ ใส่ปก ตรวจ QC
8. `musicverse.py docs|status|wide <งาน>`
9. ส่งให้ผู้ใช้ดู → อนุมัติ → ค่อยตั้งเวลาโพสต์
