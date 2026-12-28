# V8.1 ระบบเกม "เลเวล -0"

ต่อยอดจากตัวละคร V8 ข้อมูลชุดเดียว (`src/shared/Data`) ใช้ทั้งในเกม Roblox ในการเรนเดอร์ท่า และในเอกสาร

| อยากทำอะไร | เปิดไฟล์ไหน |
|---|---|
| ดูผลทดสอบและข้อจำกัด | `V8_1_QA_REPORT.md` |
| ดูโครงข้อมูล | `V8_1_DATA_ARCHITECTURE.md` |
| เปิดใน Roblox Studio | `build/LevelMinusZero.rbxlx` (ยังไม่เคยเปิดใน Studio จริง) |
| ลองเล่นบนมือถือ | `web/` รวมไฟล์ด้วย `tools/pack_web.py` |
| ดูภาพ | `previews/` |

รันทดสอบ: `cd tools && npm i luau-web@1.5.1` แล้ว `LUAU_WEB=tools/node_modules/luau-web node tests/run.mjs`

เอกสารที่มีหัวว่าสร้างจากข้อมูล ให้แก้ที่ `src/shared/Data` แล้วรัน `tools/gen_docs.py` ใหม่ ไม่แก้ที่เอกสาร
