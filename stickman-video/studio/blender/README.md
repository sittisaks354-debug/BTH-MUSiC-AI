# ปกด้วย Blender (ฟรี, CPU)
1. `python3 -m http.server 8766 --bind 127.0.0.1` ใน stickman-video · คัดลอก `cover_mv03_scene.json` ไป `lift/out/covm.json`
2. `NODE_PATH=$(npm root -g) node studio/blender/export_scene.js <วินาที> <ชื่อออก> covm` -> .glb + กล้อง (.json)
3. `uv venv -p /usr/bin/python3.13 bl && uv pip install --no-cache --python bl/bin/python bpy==5.3.1` (ใช้พื้นที่ ~1 GB ลบทิ้งหลังใช้)
4. `bl/bin/python render_cover.py 1080 32` (~1.6 นาที/ภาพ; แก้ตัวแปร S ในไฟล์ให้ตรงโฟลเดอร์ที่มี bt.glb) -> `bloom.py in out` -> `cover_text_mv03.js`
วัดเวลา: 1080p 48 samples 172 วิ/ภาพ, 720p 24 samples 27 วิ/ภาพ -> ใช้ทำปก ไม่เหมาะทำทั้งคลิปบน CPU
