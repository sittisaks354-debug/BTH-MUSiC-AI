# 00_MASTER_CONTROL
**Master Control**

ศูนย์ควบคุม: สถานะทุกตอน แผนผังระบบ ขั้นตอนผลิต A→S

ไฟล์ 6 รายการ · ขนาดรวม 347 KB · ไฟล์จริงอยู่ที่ตำแหน่งเดิม (ดัชนีนี้ไม่คัดลอกไฟล์)

คำสั่งหลัก:
- `python3 studio/system/studio.py scan` — Production Board + Asset Library
- `python3 studio/system/pipeline.py <name> <EPxx>` — ตรวจขั้นตอน A→S
- `python3 studio/system/studio.py qc <mp4> <name>` — ตรวจคุณภาพ
- `python3 studio/system/studio.py finalize <name> [--fix T0 T1 file]` — ประกอบ + ปก + บีบ + QC
- `python3 studio/system/factory.py` — สร้างดัชนีโรงงานนี้ใหม่

| ไฟล์ | ขนาด | อยู่ใน git |
|---|---|---|
| [studio/system/SYSTEM.md](../../studio/system/SYSTEM.md) | 18 KB | ✅ |
| [studio/system/REPORT.md](../../studio/system/REPORT.md) | 3 KB | ✅ |
| [studio/system/pipeline_midnight01.md](../../studio/system/pipeline_midnight01.md) | 5 KB | ✅ |
| [studio/CrazyCut_AI_Video_Studio/STATUS.md](../../studio/CrazyCut_AI_Video_Studio/STATUS.md) | 5 KB | ✅ |
| [vec/STATUS.md](../../vec/STATUS.md) | 3 KB | ✅ |
| [output/pipeline_midnight01.png](../../output/pipeline_midnight01.png) | 313 KB | ✅ |
