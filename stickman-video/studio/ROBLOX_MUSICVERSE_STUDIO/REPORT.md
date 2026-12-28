# รายงานระบบ (24 ธ.ค. 2026)
| ระบบที่ขอ | ของจริง | สถานะ |
|---|---|---|
| AI Music Director / Songwriter | Claude + studio/mv | ใช้ได้ |
| Suno | suno.com ถูกบล็อก ไม่มีปลั๊กอินทางการ | ใช้ไม่ได้ ใช้ ACE-Step 1.5 ฟรีแทน |
| Character Generator | lift3d/avatar.js 4 คน + ผู้ไร้หน้า | ใช้ได้ |
| World Builder | ออฟฟิศ ทางเดิน ห้องน้ำ | ใช้ได้ ฉากอื่น (เวที เมือง) ยังไม่มี |
| Storyboard | episodes/*.py + musicverse.py docs | ใช้ได้ |
| Dance | lift3d/dance.js 5 ท่า | ใช้ได้ ยังมีน้อย |
| Lip Sync | ตามความดังเสียงร้องจริง | ใช้ได้ ยังไม่แยกรูปปากตามสระ (ต้องแก้ avatar.js) |
| Beat Sync | analyze_song.py | ทดสอบเต็มกับ mv01 ผ่าน: BPM 120, ถอดคำพร้อมเวลา 266 คำ คำที่ถอดยังมีผิดบ้าง ต้องเทียบกับเนื้อจริง |
| Camera / Editing / QC | movie_hd.html, make_mv.py, studio.py | ใช้ได้ |
| Roblox Studio, Blender, Premiere, After Effects | เช็กแล้วไม่ได้เชื่อมต่อ (ต้องใช้คอม) | ใช้ไม่ได้ |
| ComfyUI, n8n | ไม่ติดตั้ง ไม่มี GPU | ใช้ไม่ได้ ใช้ scheduled task แทน n8n |
| CapCut | ไม่มี API | ใช้ FFmpeg แทน |
