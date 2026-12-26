# Export midnight01
1. เสียง+ไทม์ไลน์: `python3 lift/make_lift.py midnight01 episodes/midnight01.py`
2. เปิดเซิร์ฟเวอร์: `cd stickman-video && python3 -m http.server 8766 --bind 127.0.0.1`
3. เรนเดอร์: `node lift3d/render3d.js midnight01` (หรือแบ่ง PART/T0/T1 แล้ว concat) → `lift/out/midnight01_9x16.mp4` (156.3 วิ)
4. ภาพตรวจ: `node lift3d/render3d.js midnight01 stills 3,10,20`
5. ปก: `output/covers/cover_midnight01.png` ใส่ 0.4 วิแรก แล้วบีบ CRF 23 → `output/covers/midnight01_cover.mp4`
6. เอกสาร: `python3 studio/make_docs.py midnight01 EP01`
