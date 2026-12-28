"""ROBLOX MUSICVERSE STUDIO : ตัวควบคุมกลาง (ต่อยอดระบบเดิม ไม่สร้างซ้ำ)
    python3 studio/ROBLOX_MUSICVERSE_STUDIO/musicverse.py init            # โครงโฟลเดอร์ + ป้ายชี้ไปโมดูลจริง
    ... status mv01      # เช็กไฟล์จริงว่าถึงขั้นไหน (Checkpoint) บันทึกลง 00_SYSTEM/PROGRESS_TRACKER
    ... docs mv01        # Storyboard / Shot list / ซับ .srt จากไทม์ไลน์จริง
    ... wide mv01        # ส่งออก 16:9 (วางคลิปตั้งกลางจอ พื้นหลังเบลอ)
"""
import glob, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); os.chdir(ROOT)
D = lambda *p: os.path.join(HERE, *p)
TREE = {  # โฟลเดอร์ -> ของจริงอยู่ที่ไหน
 "00_SYSTEM/MASTER_CONFIG": "กฎและค่ากลาง: MASTER_CONFIG.json ในโฟลเดอร์นี้", "00_SYSTEM/WORKFLOW": "WORKFLOW.md ในโฟลเดอร์นี้", "00_SYSTEM/PROGRESS_TRACKER": "สร้างโดย `musicverse.py status <งาน>`",
 "01_MUSIC/LYRICS": "เนื้อเพลง: studio/mv/mv01_ya_rub_sai.md", "01_MUSIC/SONG_PROMPTS": "คำสั่งแนวเพลงที่ใช้จริง: ตัวแปร tags ใน studio/mv/make_song.py", "01_MUSIC/AUDIO": "เพลงที่เลือก: studio/mv/audio/", "01_MUSIC/BEAT_ANALYSIS": "ผลจาก analyze_song.py",
 "02_CHARACTERS/MAIN_CHARACTERS": "ต้น พลอย พี่บอส มิ้น: lift3d/avatar.js (CAST)", "02_CHARACTERS/SUPPORT_CHARACTERS": "ผู้ไร้หน้า (SHADE) และตัวปลอม (ตัวกลับข้าง): lift3d/avatar.js, lift3d/movie_hd.html", "02_CHARACTERS/CHARACTER_BLUEPRINTS": "studio/CrazyCut_AI_Video_Studio/03_CHARACTERS", "02_CHARACTERS/CHARACTER_LOCK": "studio/CrazyCut_AI_Video_Studio/04_CHARACTER_LOCK (ห้ามแก้ avatar.js โดยไม่ได้รับอนุญาต)",
 "03_WORLDS/ENVIRONMENTS": "ออฟฟิศ ทางเดิน ห้องน้ำกระจก: lift3d/movie_hd.html", "03_WORLDS/MAPS": "พิกัดฉาก (x,z): ออฟฟิศ z 0..10 · ทางเดิน z -10..-25 · ห้องน้ำ x+60", "03_WORLDS/PROPS": "โทรศัพท์แดง นาฬิกา 00:00 ป้ายกฎ มือถือ: lift3d/movie_hd.html",
 "04_STORY/CONCEPT": "studio/mv/mv01_ya_rub_sai.md", "04_STORY/SCRIPT": "บทช็อตที่เครื่องอ่านได้: episodes/mv01.py", "04_STORY/STORYBOARD": "สร้างโดย `musicverse.py docs <งาน>`",
 "05_ANIMATION/DANCE": "lift3d/dance.js (5 ท่า ล็อกกับจังหวะเพลง)", "05_ANIMATION/ACTION": "คลัง 48 ท่า: lift3d/motion.js + motion3.js", "05_ANIMATION/LIP_SYNC": "ปากขยับตามความดังเสียงร้องจริง: *_env.npy จาก analyze_song.py (ยังไม่แยกรูปปากตามสระ)",
 "06_PRODUCTION/SCENES": "episodes/<งาน>.py", "06_PRODUCTION/SHOTS": "สร้างโดย `musicverse.py docs <งาน>`", "06_PRODUCTION/RENDER": "PAGE=movie_hd node lift3d/render3d.js <งาน>",
 "07_EDITING/TIMELINE": "studio/mv/make_mv.py -> lift/out/<งาน>.json", "07_EDITING/SUBTITLES": "สร้างโดย `musicverse.py docs <งาน>` (.srt) ส่วนบนจอเป็นคาราโอเกะในตัวเรนเดอร์", "07_EDITING/AUDIO_SYNC": "analyze_song.py + studio/mv/make_mv.py",
 "08_EXPORT/FINAL_16_9": "`musicverse.py wide <งาน>`", "08_EXPORT/FINAL_9_16": "output/covers/<งาน>_cover.mp4", "08_EXPORT/THUMBNAILS": "output/covers/cover_<งาน>.png", "08_EXPORT/SOCIAL_MEDIA": "แคปชัน + คิว: output/shorts/post_plan_v3.json",
 "09_QC/ERROR_REPORT": "สร้างโดย `musicverse.py status <งาน>`", "09_QC/QUALITY_CHECK": "studio/system/studio.py finalize/qc -> studio/system/data/qc/", "09_QC/RELEASE_CHECKLIST": "RELEASE_CHECKLIST.md ในโฟลเดอร์นี้"}
def w(p, s): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(s)
def tl(n): return json.load(open(f"lift/out/{n}.json"))
def init():
    for k, v in TREE.items(): w(D(k, "README.md"), f"# {k.split('/')[1]}\n{v}\n")
    print(len(TREE), "โฟลเดอร์")
def docs(n):
    T = tl(n); R = ["| # | เวลา | ท่อน | เนื้อเพลง | ใครอยู่ในฉาก | กล้อง | แสง |", "|---|---|---|---|---|---|---|"]; S = []; f = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000)
    N = dict(WORK="ต้น", PLOY="พลอยตัวจริง", PLOY2="พลอย (ปลอม)", BOSS="พี่บอส", MINT="มิ้น", SHADE="ผู้ไร้หน้า")
    for i, s in enumerate(T["shots"], 1):
        v = s["v"]; ly = [l for l in v.get("lyr") or []]; who = [N[k] for k, c in v.get("ch", {}).items() if k in N and not c.get("hide")]
        R.append(f"| {i} | {s['start']:.1f}-{s['start'] + s['D']:.1f} | {s['name'] if 'name' in s else ''} | {' '.join(l[2] for l in ly).replace(chr(10), ' ') or '(ดนตรี)'} | {', '.join(who) or '-'} | {v['cam'] if isinstance(v['cam'], str) else 'ระยะ %.0f' % v['cam']['p'][2]} | {v.get('light') or v.get('mood', 'dusk')} |")
        for l in ly: S.append(f"{len(S) + 1}\n{f(s['start'] + l[0])} --> {f(s['start'] + l[1])}\n{l[2]}\n")
    w(D("06_PRODUCTION/SHOTS", n + ".md"), f"# {n} : {len(T['shots'])} ช็อต {T['total']:.1f} วิ\n\n" + "\n".join(R) + "\n"); w(D("04_STORY/STORYBOARD", n + ".md"), f"# Storyboard {n}\nดูตารางช็อต: ../../06_PRODUCTION/SHOTS/{n}.md\n"); w(D("07_EDITING/SUBTITLES", n + ".srt"), "\n".join(S)); print(len(T["shots"]), "ช็อต", len(S), "บรรทัดเนื้อ")
def status(n):
    parts = sorted(glob.glob(f"lift/out/{n}_p[0-9]_9x16.mp4")); qc = f"studio/system/data/qc/{n}.json"; dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
    ok = lambda p: os.path.exists(p); total = tl(n)["total"] if ok(f"lift/out/{n}.json") else 0; got = sum(dur(p) for p in parts); fin = f"output/covers/{n}_cover.mp4"
    L = [("บทช็อต", ok(f"episodes/{n}.py")), ("วิเคราะห์เพลง", bool(glob.glob(D("01_MUSIC/BEAT_ANALYSIS", n + "*.json")))), ("ไทม์ไลน์", total > 0), ("เสียงมิกซ์", ok(f"lift/out/{n}_mix.wav")), ("ภาพเรนเดอร์ครบ", total > 0 and abs(got - total) < .2), ("ปก", ok(f"output/covers/cover_{n}.png")), ("ไฟล์สุดท้าย 9:16", ok(fin)), ("QC", ok(qc)), ("ส่งออก 16:9", ok(f"output/mv/{n}_16x9.mp4"))]
    s = f"# {n}\n" + "\n".join(f"- [{'x' if a else ' '}] {k}" for k, a in L) + "\n"; w(D("00_SYSTEM/PROGRESS_TRACKER", n + ".md"), s); bad = [k for k, a in L if not a]; w(D("09_QC/ERROR_REPORT", n + ".md"), f"# {n}\n" + ("ยังไม่ครบ: " + ", ".join(bad) if bad else "ครบทุกขั้น") + "\n"); print(s)
def wide(n):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"output/covers/{n}_cover.mp4", "-filter_complex", "[0:v]split[a][b];[a]scale=480:-2,crop=480:270,gblur=12,eq=brightness=-0.12,scale=1920:1080[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0", "-c:v", "libx264", "-preset", "fast", "-crf", "21", "-c:a", "copy", "-movflags", "+faststart", f"output/mv/{n}_16x9.mp4"], check=True); print("output/mv/%s_16x9.mp4" % n)
if __name__ == "__main__": a = sys.argv[1:]; {"init": init, "docs": docs, "status": status, "wide": wide}[a[0]](*a[1:])
