# STATUS — REBUILD V3 (EP01)

| ขั้น | สถานะ | ไฟล์ |
|---|---|---|
| วิเคราะห์ต้นฉบับ v2 | ✅ | output/audit/midnight01v2_sheet*.jpg |
| Master blueprint | ✅ | MASTER_PRODUCTION_BLUEPRINT.md |
| คำสั่งพร้อมคัดลอก | ✅ | COMMAND_V3.md |
| ต้นแบบเสียงแสดงอารมณ์ | ✅ รอผู้ใช้ฟัง | studio/system/voice_director.py, output/v3_tests/voice_ab_demo.mp3 |
| บทใหม่ + กำกับทุกบรรทัด | ⬜ | episodes/midnight01v3.py |
| motion3 (ท่าธรรมชาติ) | ⬜ | lift3d/motion3.js |
| ลิปซิงก์ viseme | ⬜ รออนุญาตแก้ avatar.js | — |
| ภาพนิ่ง → เรนเดอร์ → QC | ⬜ | — |

หมายเหตุ: edge-tts เสียงหญิง (Premwadee) ถูกปฏิเสธแบบสุ่ม ~40% ช่วงนี้ — voice_director ใช้ retry + cache แล้วรันซ้ำได้
