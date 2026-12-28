"""AI_VIDEO_PRODUCTION_FACTORY — โครงสร้างโรงงาน 26 หมวดตามที่ผู้ใช้กำหนด
เป็น "ดัชนีกลาง" ชี้ไปยังไฟล์จริง: ไม่คัดลอก ไม่ย้าย ไม่ลบของเดิม (ไฟล์ใหญ่ mp4 อยู่ที่เดิม)
    python3 studio/system/factory.py      -> AI_VIDEO_PRODUCTION_FACTORY/**/README.md + factory_index.json
"""
import datetime, glob, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); REPO = os.path.dirname(ROOT)
F = os.path.join(ROOT, "AI_VIDEO_PRODUCTION_FACTORY")
SD = "studio/CrazyCut_AI_Video_Studio"
# ไฟล์ของ session อื่น / ภาพที่ห้ามใช้ — ไม่ลงดัชนี
EXCLUDE = {"make_ai_scenes.py", "ep06_party.py", "phee_um.py", "phee_um.tsx", "home_night.jpg", "party_stage.jpg", "chibi_styles.jpg", "style_choices_more.jpg"}
TRACKED = set(subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split())

MAP = {
 "00_MASTER_CONTROL": ("ศูนย์ควบคุม: สถานะทุกตอน แผนผังระบบ ขั้นตอนผลิต A→S", ["studio/system/SYSTEM.md", "studio/system/REPORT.md", "studio/system/pipeline_*.md", f"{SD}/STATUS.md", "vec/STATUS.md", "output/pipeline_*.png"]),
 "02_STORY_DATABASE": ("คลังเรื่อง/บท: บทเป็นโค้ด (เวลา เสียง กล้อง) + บทภาพยนตร์", ["episodes/*.py", f"{SD}/01_STORY/*", f"{SD}/07_SCRIPTS/*"]),
 "03_SERIES_BIBLE": ("Series Bible และจักรวาลซีรีส์", [f"{SD}/02_SERIES_BIBLE/*", f"{SD}/series.py", "studio/system/data/universe.json"]),
 "04_CHARACTER_LIBRARY": ("ตัวละคร + Character Lock + model sheet", [f"{SD}/03_CHARACTERS/*", f"{SD}/04_CHARACTER_LOCK/*", "lift3d/avatar.js", "output/model_sheets_block/*.jpg", "output/model_sheets_vec/*.jpg", "output/model_sheets/*", "vec/chars_vec.js"]),
 "05_CHARACTER_RIGS": ("Rig R6 / R15", ["lift3d/motion.js", f"{SD}/23_MOTION/rig_R6_vs_R15.md", "output/motion/rig_*.jpg"]),
 "06_ANIMATION_LIBRARY": ("คลังท่าทาง 48 ท่า + Pose/Animation Reference", [f"{SD}/23_MOTION/*", "output/motion/pose_*.jpg", "output/motion/strip_*.jpg", "lift3d/motion_sheet.html"]),
 "07_ENVIRONMENT_LIBRARY": ("ฉาก 3D/2D และภาพพื้นหลัง", [f"{SD}/05_ENVIRONMENTS/*", "lift3d/movie.html", "lift/video.html", "office_bg/**/*.jpg", "office_bg/**/*.png"]),
 "08_PROPS_LIBRARY": ("อุปกรณ์ประกอบฉาก", [f"{SD}/06_PROPS/*"]),
 "09_STORYBOARD": ("Storyboard ทุกตอน", [f"{SD}/08_STORYBOARDS/*", f"{SD}/23_MOTION/motion_storyboard.md"]),
 "10_CAMERA_SHOTS": ("แผนมุมกล้อง/การเคลื่อนกล้อง", [f"{SD}/09_CAMERA/*"]),
 "11_FRAME_REFERENCES": ("Start/Key/End frame + ภาพนิ่งตรวจช็อต", [f"{SD}/10_FRAMES/*", "lift/out/*.jpg"]),
 "12_IMAGE_ASSETS": ("ภาพ: ปก พื้นหลังปก Image Prompt", ["output/covers/*.png", "output/covers/*.jpg", f"{SD}/11_IMAGE_PROMPTS/*", "output/*.jpg"]),
 "13_VIDEO_ASSETS": ("วิดีโอดิบที่เรนเดอร์ (ก่อนใส่ปก/บีบ) + Video Prompt", ["lift/out/*_9x16.mp4", "output/*_9x16.mp4", f"{SD}/12_VIDEO_PROMPTS/*"]),
 "14_VOICE_LIBRARY": ("เสียงพากย์: โปรไฟล์ บทพากย์ ลิปซิงก์ ไฟล์มิกซ์", ["neural_voice.py", f"{SD}/13_VOICE/*", f"{SD}/14_LIP_SYNC/*", "lift/out/*_mix.wav"]),
 "15_SOUND_EFFECTS": ("SFX (สังเคราะห์ด้วยโค้ด ไม่มีลิขสิทธิ์)", [f"{SD}/15_SOUND_EFFECTS/*", "make_office_v3.py"]),
 "16_MUSIC_LIBRARY": ("เพลงประกอบ (สังเคราะห์ด้วยโค้ด)", [f"{SD}/16_MUSIC/*"]),
 "17_VFX_LIBRARY": ("VFX / แสง", [f"{SD}/17_VFX/*"]),
 "18_SUBTITLES": ("ซับไทย/อังกฤษ SRT VTT", [f"{SD}/18_SUBTITLES/*"]),
 "19_EDITING_PROJECTS": ("ไทม์ไลน์ตัดต่อ (JSON เวลาเสียงจริง) + ฉาก 2D", [f"{SD}/19_EDITING/*", "lift/out/*.json", "revideo/src/scenes/*.tsx"]),
 "20_FINAL_EXPORTS": ("ไฟล์พร้อมโพสต์ (ใส่ปก + บีบแล้ว)", ["output/covers/*_cover*.mp4", "output/*upload*.mp4", f"{SD}/21_EXPORT/*"]),
 "21_SOCIAL_MEDIA": ("แคปชั่น แฮชแท็ก แผนโพสต์ Buffer", [f"{SD}/20_SOCIAL_MEDIA/*", "output/shorts/*post_plan*.json"]),
 "22_ANALYTICS": ("สถิติจริงจาก Buffer + รายงาน", ["studio/system/data/metrics/*", "studio/system/data/production_board.json"]),
 "23_QUALITY_CONTROL": ("ผลตรวจคุณภาพ + บันทึกการแก้", [f"{SD}/22_QUALITY_CHECK/*", "studio/system/data/qc/*", "studio/system/data/fixes/*"]),
 "24_AUTOMATION": ("สคริปต์/คำสั่งอัตโนมัติ + skills", ["studio/system/*.py", "studio/make_docs.py", "studio/make_motion_docs.py", "lift/make_lift.py", "lift3d/render3d.js", "lift3d/motion_shot.js", "lift3d/sheetshot2.js", "output/covers/cover.js", "mcp_server.py", "../.claude/skills/*/SKILL.md"]),
}
PROJECTS = {  # 01_PROJECTS/<หมวด>: ตอน -> จัดกลุ่มจากชื่อไฟล์บท
 "ROBLOX": ("ซีรีส์ตัวบล็อก 3D/2.5D (ชั้น 13 : 00:00, ถ้า...ใครจะรอด?)", lambda n: n.startswith(("midnight", "lift", "blackout", "flood", "forest", "obby"))),
 "ANIMATION": ("การ์ตูน 2D (ปัญหาเชาว์ ต้น-พลอย, ผีออฟฟิศ, ออฟฟิศ)", lambda n: n.startswith(("duo", "riddles", "ghost", "ep0", "office", "no_sleep"))),
 "AI_MOVIES": ("งานทดลองภาพ AI (มังงะ/ภาพ AI) — ทดลองแล้ว คุณภาพไม่ผ่าน จึงเปลี่ยนมาเรนเดอร์ 3D เอง", None),
 "SHORT_CONTENT": ("คลิปสั้นเก่า — เก็บไว้เป็นคลัง (ผู้ใช้สั่ง 19 ธ.ค.: ไม่ลงคลิปสั้นแล้ว)", None),
}
AI_GLOBS = ["make_manga*.py", "make_ai_panels.py", "make_office_ai.py", "upscale_panels.py", "output/manga_*.mp4", "output/pro_manga_9x16.mp4", "output/model_sheets_film/*"]
SHORT_GLOBS = ["output/shorts/*.mp4", "make_short.py", "output/kan_monday_shorts_9x16.mp4"]

def files(globs):
    out = []
    for g in globs:
        for f in sorted(glob.glob(os.path.join(ROOT, g), recursive=True)):
            if os.path.isfile(f) and os.path.basename(f) not in EXCLUDE and "/node_modules/" not in f and "__pycache__" not in f: out.append(f)
    return list(dict.fromkeys(out))
def size(n): return f"{n / 1e6:.1f} MB" if n > 1e6 else f"{n / 1e3:.0f} KB"
def row(f, d):
    rel = os.path.relpath(f, ROOT); link = os.path.relpath(f, d)
    git = "✅" if rel in TRACKED or os.path.relpath(f, REPO) in TRACKED else "💾 เครื่องเท่านั้น"
    return f"| [{rel}]({link.replace(' ', '%20')}) | {size(os.path.getsize(f))} | {git} |", dict(path=rel, bytes=os.path.getsize(f), in_git=git == "✅")
def write(folder, title, desc, fl, extra=""):
    d = os.path.join(F, folder); os.makedirs(d, exist_ok=True)
    rows = [row(f, d) for f in fl]
    md = [f"# {folder}", f"**{title}**", "", desc, "", f"ไฟล์ {len(rows)} รายการ · ขนาดรวม {size(sum(r[1]['bytes'] for r in rows))} · ไฟล์จริงอยู่ที่ตำแหน่งเดิม (ดัชนีนี้ไม่คัดลอกไฟล์)", ""]
    if extra: md += [extra, ""]
    if rows: md += ["| ไฟล์ | ขนาด | อยู่ใน git |", "|---|---|---|"] + [r[0] for r in rows]
    open(os.path.join(d, "README.md"), "w").write("\n".join(md) + "\n")
    return [r[1] for r in rows]

TITLES = {"00_MASTER_CONTROL": "Master Control", "02_STORY_DATABASE": "Story Database", "03_SERIES_BIBLE": "Series Bible", "04_CHARACTER_LIBRARY": "Character Library",
 "05_CHARACTER_RIGS": "Character Rigs", "06_ANIMATION_LIBRARY": "Animation Library", "07_ENVIRONMENT_LIBRARY": "Environment Library", "08_PROPS_LIBRARY": "Props Library",
 "09_STORYBOARD": "Storyboard", "10_CAMERA_SHOTS": "Camera Shots", "11_FRAME_REFERENCES": "Frame References", "12_IMAGE_ASSETS": "Image Assets", "13_VIDEO_ASSETS": "Video Assets",
 "14_VOICE_LIBRARY": "Voice Library", "15_SOUND_EFFECTS": "Sound Effects", "16_MUSIC_LIBRARY": "Music Library", "17_VFX_LIBRARY": "VFX Library", "18_SUBTITLES": "Subtitles",
 "19_EDITING_PROJECTS": "Editing Projects", "20_FINAL_EXPORTS": "Final Exports", "21_SOCIAL_MEDIA": "Social Media", "22_ANALYTICS": "Analytics", "23_QUALITY_CONTROL": "Quality Control",
 "24_AUTOMATION": "Automation", "25_BACKUP": "Backup"}

idx = {}
board = json.load(open(os.path.join(HERE, "data", "production_board.json"))) if os.path.exists(os.path.join(HERE, "data", "production_board.json")) else []
for k, (desc, gl) in MAP.items():
    extra = ""
    if k == "22_ANALYTICS":
        m = sorted(glob.glob(os.path.join(HERE, "data", "metrics", "*.json")))
        if m:
            j = json.load(open(m[-1])); extra = f"ล่าสุด ({j['window']}): YouTube {j['youtube']['views']:,} วิว/{j['youtube']['posts']} โพสต์ · Facebook reach {j['facebook']['reach']:,}/{j['facebook']['posts']} โพสต์ · TikTok {j['tiktok']['views']:,} วิว/{j['tiktok']['posts']} โพสต์"
    if k == "00_MASTER_CONTROL":
        extra = "คำสั่งหลัก:\n- `python3 studio/system/studio.py scan` — Production Board + Asset Library\n- `python3 studio/system/pipeline.py <name> <EPxx>` — ตรวจขั้นตอน A→S\n- `python3 studio/system/studio.py qc <mp4> <name>` — ตรวจคุณภาพ\n- `python3 studio/system/studio.py finalize <name> [--fix T0 T1 file]` — ประกอบ + ปก + บีบ + QC\n- `python3 studio/system/factory.py` — สร้างดัชนีโรงงานนี้ใหม่"
    idx[k] = write(k, TITLES[k], desc, files(gl), extra)

# 01_PROJECTS
os.makedirs(os.path.join(F, "01_PROJECTS"), exist_ok=True)
for p, (desc, pick) in PROJECTS.items():
    key = f"01_PROJECTS/{p}"
    if pick:
        eps = [b for b in board if pick(b["name"])]
        tab = ["| ตอน | บท | เสียง | เรนเดอร์ | ปก | ไฟล์โพสต์ | QC | อยู่ในแผนโพสต์ | ขั้นต่อไป |", "|---|---|---|---|---|---|---|---|---|"]
        tab += [f"| {b['name']} | " + " | ".join({True: "✅", False: "·", None: "–"}[b[s]] for s in ("script", "audio", "render", "cover", "final", "qc", "scheduled")) + f" | {b['next']} |" for b in eps]
        fl = files([f"episodes/{b['name']}.py" for b in eps])
        idx[key] = write(key, p, desc, fl, "\n".join(tab))
    else:
        idx[key] = write(key, p, desc, files(AI_GLOBS if p == "AI_MOVIES" else SHORT_GLOBS))
open(os.path.join(F, "01_PROJECTS", "README.md"), "w").write("# 01_PROJECTS\n\n" + "\n".join(f"- [{p}]({p}/README.md) — {d}" for p, (d, _) in PROJECTS.items()) + "\n")

# 25_BACKUP: อะไรอยู่ใน git แล้ว อะไรอยู่แค่ในเครื่อง
allf = [x for v in idx.values() for x in v]; local = sorted({x["path"]: x for x in allf if not x["in_git"]}.values(), key=lambda x: -x["bytes"])
bk = ["# 25_BACKUP", "**Backup**", "", "## นโยบาย",
      "- โค้ด บท เอกสาร ภาพปก model sheet ภาพอ้างอิง → **สำรองใน GitHub แล้ว** ทุกครั้งที่ commit (สาขา claude/stickman-video-ideas-3mqxh0)",
      "- วิดีโอ mp4 / เสียง wav ไฟล์ใหญ่ → **ไม่เก็บใน git** (repo จะบวมจนใช้ไม่ได้) และเครื่องคลาวด์นี้เป็นเครื่องชั่วคราว",
      "- ✅ ไฟล์พร้อมโพสต์ที่อัปโหลดเข้า Buffer แล้ว มีสำเนาอยู่ใน Buffer/แพลตฟอร์ม",
      "- ⚠️ ไฟล์ที่เหลือ: สร้างใหม่ได้จากโค้ด (บท + เรนเดอร์) แต่ใช้เวลานาน · ทางเลือกสำรองฟรี: ดาวน์โหลดไฟล์ final เก็บในเครื่อง/Google Drive ของคุณเอง หรืออัปโหลดเป็น GitHub Release ของ repo นี้ (ไฟล์ละไม่เกิน 2 GB) — **ต้องได้รับอนุญาตก่อน**",
      "", f"## ไฟล์ที่ยังอยู่แค่ในเครื่อง ({len(local)} ไฟล์ · {size(sum(x['bytes'] for x in local))})", "| ไฟล์ | ขนาด |", "|---|---|"] + [f"| {x['path']} | {size(x['bytes'])} |" for x in local]
os.makedirs(os.path.join(F, "25_BACKUP"), exist_ok=True); open(os.path.join(F, "25_BACKUP", "README.md"), "w").write("\n".join(bk) + "\n")

# README หลัก
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
tree = ["AI_VIDEO_PRODUCTION_FACTORY/"]
for k in ["00_MASTER_CONTROL", "01_PROJECTS"] + list(MAP)[1:] + ["25_BACKUP"]:
    if k == "01_PROJECTS":
        tree.append("├── 01_PROJECTS/"); tree += [f"│   ├── {p}/  ({len(idx['01_PROJECTS/' + p])})" for p in PROJECTS]
    else:
        n = len(idx.get(k, local if k == "25_BACKUP" else []))
        tree.append(f"├── {k}/  ({n})")
md = ["# AI VIDEO PRODUCTION FACTORY", f"อัปเดต {now} · สร้างใหม่: `python3 studio/system/factory.py`", "",
      "โรงงานนี้เป็น **ดัชนีกลาง** ของงานทั้งหมด: ทุกหมวดมี README ชี้ไปยังไฟล์จริง (ไม่คัดลอก ไม่ย้าย ไม่ลบของเดิม) — ตัวเลขในวงเล็บคือจำนวนไฟล์", "",
      "```", *tree, "```", "",
      "ขั้นตอนผลิต A→S: ดู [00_MASTER_CONTROL](00_MASTER_CONTROL/README.md) · สถานะทุกตอน: [01_PROJECTS](01_PROJECTS/README.md) · ไฟล์ที่ยังไม่สำรอง: [25_BACKUP](25_BACKUP/README.md)"]
open(os.path.join(F, "README.md"), "w").write("\n".join(md) + "\n")
json.dump(idx, open(os.path.join(F, "factory_index.json"), "w"), ensure_ascii=False, indent=0)
print("\n".join(tree)); print("local-only files:", len(local), size(sum(x['bytes'] for x in local)))
