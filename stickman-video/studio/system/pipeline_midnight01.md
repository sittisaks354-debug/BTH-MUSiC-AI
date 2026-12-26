# Production Pipeline — EP01 (midnight01)

✅ เสร็จ · ⏳ รอผู้ใช้ · ⬜ ยังไม่ทำ · ➖ ไม่ต้องทำ

**ขั้นถัดไป:** R รออนุมัติเผยแพร่

```mermaid
flowchart TD
 A["เริ่มโปรเจกต์"] --> B["AI คิดเรื่องและเขียนบท"]
 B --> C["สร้าง Series Bible"]
 C --> D["สร้าง Character Blueprint"]
 D --> E["สร้างฉากและ Asset"]
 E --> F["สร้าง Storyboard"]
 F --> G["สร้าง Camera & Frame Plan"]
 G --> H["สร้างภาพอ้างอิง"]
 H --> I["สร้างวิดีโอแต่ละ Shot"]
 I --> J["สร้างเสียงพากย์และ SFX"]
 J --> K["Lip Sync และ Animation"]
 K --> L["ประกอบและตัดต่อ"]
 L --> M["ตรวจสอบคุณภาพ"]
 M --> N{"ผ่านหรือไม่"}
 N -->|ไม่ผ่าน| O["แก้ไขเฉพาะจุด"]
 O --> M
 N -->|ผ่าน| P["Export วิดีโอ"]
 P --> Q["สร้าง Caption และ Thumbnail"]
 Q --> R["รออนุมัติเผยแพร่"]
 R --> S["เก็บผลลัพธ์และสถิติ"]
 classDef done fill:#1f9d55,stroke:#0d5c30,color:#fff
 classDef wait fill:#f2b705,stroke:#8a6a00,color:#222
 classDef todo fill:#5b6478,stroke:#333,color:#fff
 classDef na fill:#2b3a5a,stroke:#556,color:#ccd
 class A done
 class B done
 class C done
 class D done
 class E done
 class F done
 class G done
 class H done
 class I done
 class J done
 class K done
 class L done
 class M done
 class N done
 class O done
 class P done
 class Q done
 class R wait
 class S todo

```

| ขั้น | ชื่อ | เครื่องมือ/คำสั่ง | ตรวจจาก | สถานะ |
|---|---|---|---|---|
| A | เริ่มโปรเจกต์ | studio/CrazyCut_AI_Video_Studio/ + STATUS.md | STATUS.md | ✅ |
| B | AI คิดเรื่องและเขียนบท | skill roblox-ai-movie-studio · episodes/<name>.py | episodes/midnight01.py + 07_SCRIPTS/EP01_script.md | ✅ |
| C | สร้าง Series Bible | series.py → make_docs.py | 02_SERIES_BIBLE/series_bible.md | ✅ |
| D | สร้าง Character Blueprint | lift3d/avatar.js + sheetshot2.js | 03_CHARACTERS + 04_CHARACTER_LOCK + model_sheets_block | ✅ |
| E | สร้างฉากและ Asset | lift3d/movie.html · motion.js prop() | 05_ENVIRONMENTS + 06_PROPS | ✅ |
| F | สร้าง Storyboard | make_docs.py | 08_STORYBOARDS/EP01_storyboard.md | ✅ |
| G | สร้าง Camera & Frame Plan | make_docs.py (กล้อง 13 แบบ) | 09_CAMERA + 10_FRAMES/EP01 | ✅ |
| H | สร้างภาพอ้างอิง | render3d.js stills · motion_shot.js | ภาพนิ่งตรวจช็อต + model/pose sheets | ✅ |
| I | สร้างวิดีโอแต่ละ Shot | render3d.js (แบ่ง 3 ส่วนพร้อมกัน) | lift/out/midnight01_9x16.mp4 | ✅ |
| J | สร้างเสียงพากย์และ SFX | make_lift.py (edge-tts + SFX สังเคราะห์) | midnight01_mix.wav + 13_VOICE + 15_SOUND_EFFECTS | ✅ |
| K | Lip Sync และ Animation | envelope เสียง 30fps → ปาก · motion.js | midnight01.json + 14_LIP_SYNC | ✅ |
| L | ประกอบและตัดต่อ | studio.py finalize | output/covers/midnight01_cover.mp4 | ✅ |
| M | ตรวจสอบคุณภาพ | studio.py qc (8 ข้อ) + ดูภาพทุกช็อต | data/qc/midnight01.json + 22_QUALITY_CHECK | ✅ |
| N | ผ่านหรือไม่ | ผลรวม QC | pass = true | ✅ |
| O | แก้ไขเฉพาะจุด | finalize --fix (เรนเดอร์ใหม่เฉพาะช็อต) | data/fixes/midnight01.json (1 ครั้ง) | ✅ |
| P | Export วิดีโอ | 1080×1920 30fps H.264 CRF23 + AAC | 21_EXPORT + ไฟล์ final | ✅ |
| Q | สร้าง Caption และ Thumbnail | series.py social + cover.js | 20_SOCIAL_MEDIA/EP01_social.md + cover_midnight01.png | ✅ |
| R | รออนุมัติเผยแพร่ | ผู้ใช้อนุมัติ → Buffer | data/approvals.json | ⏳ |
| S | เก็บผลลัพธ์และสถิติ | Buffer metrics (หลังโพสต์ 24–48 ชม.) | data/metrics/midnight01*.json | ⬜ |

## บันทึกการแก้ไขเฉพาะจุด (O → M)
- 2026-12-22 EP01-SH20 (102.4–108.4 วิ): กล้อง behind ถูกพลอยบังเต็มเฟรม มองไม่เห็นผู้ไร้หน้า → ยกกล้องสูงขึ้น ถอยหลัง เล็งช่องระหว่างพลอยกับพี่บอส (movie.html camera 'behind') (เรนเดอร์ใหม่เฉพาะ 6 วิ แล้วแทนด้วย studio.py finalize --fix) = **ผ่าน**

## ผล QC ล่าสุด: ผ่าน · 156.3 วิ · -17.57 LUFS · 89.3 MB
- ✅ resolution_1080x1920
- ✅ fps_30
- ✅ duration_2_5min
- ✅ has_audio
- ✅ loudness_-20_to_-10_LUFS
- ✅ no_long_black
- ✅ no_frozen_video
- ✅ file_under_250MB
