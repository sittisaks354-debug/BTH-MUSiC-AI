"""Production Pipeline ตาม flowchart A→S ของผู้ใช้ — ตรวจจากไฟล์จริงว่าแต่ละขั้นของตอนเสร็จหรือยัง
    python3 studio/system/pipeline.py midnight01 EP01   -> studio/system/pipeline_<name>.md (+ mermaid สีตามสถานะ)
"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SD = os.path.join(ROOT, "studio", "CrazyCut_AI_Video_Studio"); DATA = os.path.join(HERE, "data")
NAME, EP = sys.argv[1], sys.argv[2]
ex = lambda *p: os.path.exists(os.path.join(*p))
gl = lambda *p: glob.glob(os.path.join(*p))
jl = lambda f, d: json.load(open(f)) if os.path.exists(f) else d
qc = jl(os.path.join(DATA, "qc", NAME + ".json"), None)
fixes = jl(os.path.join(DATA, "fixes", NAME + ".json"), [])
approved = NAME in jl(os.path.join(DATA, "approvals.json"), [])
metrics = gl(DATA, "metrics", NAME + "*.json")
# (node, ชื่อขั้น, เครื่องมือ/คำสั่ง, ผลลัพธ์ที่ตรวจ, สถานะ)  สถานะ: done / wait / todo / na
S = [
 ("A", "เริ่มโปรเจกต์", "studio/CrazyCut_AI_Video_Studio/ + STATUS.md", "STATUS.md", ex(SD, "STATUS.md")),
 ("B", "AI คิดเรื่องและเขียนบท", "skill roblox-ai-movie-studio · episodes/<name>.py", f"episodes/{NAME}.py + 07_SCRIPTS/{EP}_script.md", ex(ROOT, "episodes", NAME + ".py") and ex(SD, "07_SCRIPTS", EP + "_script.md")),
 ("C", "สร้าง Series Bible", "series.py → make_docs.py", "02_SERIES_BIBLE/series_bible.md", ex(SD, "02_SERIES_BIBLE", "series_bible.md")),
 ("D", "สร้าง Character Blueprint", "lift3d/avatar.js + sheetshot2.js", "03_CHARACTERS + 04_CHARACTER_LOCK + model_sheets_block", ex(SD, "04_CHARACTER_LOCK", "character_lock.md") and len(gl(ROOT, "output", "model_sheets_block", "*.jpg")) >= 4),
 ("E", "สร้างฉากและ Asset", "lift3d/movie.html · motion.js prop()", "05_ENVIRONMENTS + 06_PROPS", ex(SD, "05_ENVIRONMENTS", "environments.md") and ex(SD, "06_PROPS", "props.md")),
 ("F", "สร้าง Storyboard", "make_docs.py", f"08_STORYBOARDS/{EP}_storyboard.md", ex(SD, "08_STORYBOARDS", EP + "_storyboard.md")),
 ("G", "สร้าง Camera & Frame Plan", "make_docs.py (กล้อง 13 แบบ)", f"09_CAMERA + 10_FRAMES/{EP}", ex(SD, "09_CAMERA", EP + "_camera.md") and ex(SD, "10_FRAMES", EP + "_frames.md")),
 ("H", "สร้างภาพอ้างอิง", "render3d.js stills · motion_shot.js", "ภาพนิ่งตรวจช็อต + model/pose sheets", bool(gl(ROOT, "lift", "out", NAME + "_*.jpg")) and bool(gl(ROOT, "output", "motion", "pose_*.jpg"))),
 ("I", "สร้างวิดีโอแต่ละ Shot", "render3d.js (แบ่ง 3 ส่วนพร้อมกัน)", f"lift/out/{NAME}_9x16.mp4", ex(ROOT, "lift", "out", NAME + "_9x16.mp4")),
 ("J", "สร้างเสียงพากย์และ SFX", "make_lift.py (edge-tts + SFX สังเคราะห์)", f"{NAME}_mix.wav + 13_VOICE + 15_SOUND_EFFECTS", ex(ROOT, "lift", "out", NAME + "_mix.wav") and ex(SD, "15_SOUND_EFFECTS", EP + "_sfx.md")),
 ("K", "Lip Sync และ Animation", "envelope เสียง 30fps → ปาก · motion.js", f"{NAME}.json + 14_LIP_SYNC", ex(ROOT, "lift", "out", NAME + ".json") and ex(SD, "14_LIP_SYNC", EP + "_lipsync.md")),
 ("L", "ประกอบและตัดต่อ", "studio.py finalize", f"output/covers/{NAME}_cover.mp4", ex(ROOT, "output", "covers", NAME + "_cover.mp4")),
 ("M", "ตรวจสอบคุณภาพ", "studio.py qc (8 ข้อ) + ดูภาพทุกช็อต", f"data/qc/{NAME}.json + 22_QUALITY_CHECK", qc is not None),
 ("N", "ผ่านหรือไม่", "ผลรวม QC", "pass = true", (qc or {}).get("pass", False)),
 ("O", "แก้ไขเฉพาะจุด", "finalize --fix (เรนเดอร์ใหม่เฉพาะช็อต)", f"data/fixes/{NAME}.json ({len(fixes)} ครั้ง)", "na" if not fixes else True),
 ("P", "Export วิดีโอ", "1080×1920 30fps H.264 CRF23 + AAC", "21_EXPORT + ไฟล์ final", ex(ROOT, "output", "covers", NAME + "_cover.mp4") and (qc or {}).get("pass", False)),
 ("Q", "สร้าง Caption และ Thumbnail", "series.py social + cover.js", f"20_SOCIAL_MEDIA/{EP}_social.md + cover_{NAME}.png", ex(SD, "20_SOCIAL_MEDIA", EP + "_social.md") and ex(ROOT, "output", "covers", f"cover_{NAME}.png")),
 ("R", "รออนุมัติเผยแพร่", "ผู้ใช้อนุมัติ → Buffer", "data/approvals.json", True if approved else "wait"),
 ("S", "เก็บผลลัพธ์และสถิติ", "Buffer metrics (หลังโพสต์ 24–48 ชม.)", f"data/metrics/{NAME}*.json", True if metrics else "todo"),
]
ICON = {True: "✅", False: "⬜", "wait": "⏳", "todo": "⬜", "na": "➖"}
CLS = {True: "done", False: "todo", "wait": "wait", "todo": "todo", "na": "na"}
flow = """flowchart TD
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
"""
for n, *_, st in S: flow += f" class {n} {CLS[st]}\n"
nxt = next(((n, l) for n, l, *_, st in S if st in (False, "wait", "todo")), None)
md = [f"# Production Pipeline — {EP} ({NAME})", "", "✅ เสร็จ · ⏳ รอผู้ใช้ · ⬜ ยังไม่ทำ · ➖ ไม่ต้องทำ", "",
      f"**ขั้นถัดไป:** {nxt[0]} {nxt[1]}" if nxt else "**ครบทุกขั้น**", "", "```mermaid", flow, "```", "",
      "| ขั้น | ชื่อ | เครื่องมือ/คำสั่ง | ตรวจจาก | สถานะ |", "|---|---|---|---|---|"]
md += [f"| {n} | {l} | {tool} | {chk} | {ICON[st]} |" for n, l, tool, chk, st in S]
if fixes: md += ["", "## บันทึกการแก้ไขเฉพาะจุด (O → M)"] + [f"- {f['date']} {f['shot']}: {f['problem']} → {f['fix']} ({f['method']}) = **{f['result']}**" for f in fixes]
if qc: md += ["", f"## ผล QC ล่าสุด: {'ผ่าน' if qc['pass'] else 'ไม่ผ่าน'} · {qc['duration']} วิ · {qc.get('lufs')} LUFS · {qc['size_MB']} MB"] + [f"- {'✅' if v else '❌'} {k}" for k, v in qc["checks"].items()]
open(os.path.join(HERE, f"pipeline_{NAME}.md"), "w").write("\n".join(md) + "\n")
open(os.path.join(DATA, f"pipeline_{NAME}.mmd"), "w").write(flow)
for n, l, tool, chk, st in S: print(f"{ICON[st]} {n} {l}")
print("next:", nxt)
