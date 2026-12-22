"""CrazyCut AI Video Studio — ศูนย์ควบคุม (อ่านอย่างเดียวจากระบบเดิม ไม่แก้ไฟล์เดิม)
    python3 studio/system/studio.py scan              # Asset Library + Production Board + Universe -> studio/system/data/*.json + REPORT.md
    python3 studio/system/studio.py qc <file.mp4>     # Quality Control อัตโนมัติ (ความละเอียด/ความยาว/เสียง/ความดัง/ฉากดำ)
    python3 studio/system/studio.py finalize <name> [--fix T0 T1 file.mp4]
                                                      # Auto Editing: ต่อพาร์ต + แทนช็อตที่แก้ + ใส่เสียง + ปก 0.4 วิ + บีบไฟล์ -> output/covers/<name>_cover.mp4
งบ 0 บาท: ใช้ ffmpeg/ffprobe/python เท่านั้น ไม่เรียกบริการเสียเงิน ไม่โพสต์อะไรเอง
"""
import glob, json, os, re, subprocess, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(HERE, "data"); os.makedirs(DATA, exist_ok=True)
P = lambda *a: os.path.join(ROOT, *a)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def probe(f):
    r = sh(f'ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of json "{f}"')
    try: return json.loads(r.stdout)
    except Exception: return {}

# ---------------- Asset Library ----------------
def characters():
    out = {}
    s = open(P("lift3d", "avatar.js")).read()
    for k, i, n in re.findall(r"^\s{2}([A-Z]+): \{id: '([^']+)', name: '([^']+)'", s, re.M):
        out[i] = dict(key=k, name=n, style="block3d", source="lift3d/avatar.js",
                      sheet=f"output/model_sheets_block/{k}.jpg" if os.path.exists(P("output", "model_sheets_block", k + ".jpg")) else None)
    return out

def voices():
    s = open(P("neural_voice.py")).read()
    return {k: dict(engine=v, pitch=p, rate=r, fx=bool(fx)) for k, v, p, r, fx in
            re.findall(r'"([A-Z_]+)": \("(th-TH-\w+)", "([^"]*)", "([^"]*)", "([^"]*)"\)', s)}

def assets():
    lib = dict(updated=datetime.datetime.now().isoformat(timespec="minutes"),
               characters=characters(), voices_base=voices(),
               scripts=sorted(os.path.basename(f)[:-3] for f in glob.glob(P("episodes", "*.py")) if "common" not in f),
               engines={"lift3d/movie.html": "3D บล็อก cinematic (ชั้น 13)", "lift/video.html": "บล็อก 2.5D (ใครจะรอด)",
                        "revideo/src/scenes": "2D การ์ตูน (คู่ต้น-พลอย, ผีออฟฟิศ, ปัญหาเชาว์)", "make_office_v3.py": "ระบบเสียง+ไทม์ไลน์กลาง"},
               environments={"LOC-01": "ออฟฟิศชั้น 13 (lift3d/movie.html)", "LOC-02": "ทางเดินชั้น 13 (lift3d/movie.html)",
                             "lift": "ลิฟต์ (lift/video.html)", "blackout": "ออฟฟิศไฟดับ", "flood": "ออฟฟิศน้ำท่วม", "forest": "ป่า", "obby": "ด่านกระโดด"},
               sfx_music="สังเคราะห์ด้วยโค้ดใน make_office_v3.py / episodes/*setup (ไม่มีลิขสิทธิ์)",
               model_sheets=sorted(os.path.relpath(f, ROOT) for f in glob.glob(P("output", "model_sheets*", "*.jpg"))),
               covers=sorted(os.path.basename(f) for f in glob.glob(P("output", "covers", "cover_*.png"))),
               videos=sorted(os.path.relpath(f, ROOT) for f in glob.glob(P("output", "*.mp4")) + glob.glob(P("lift", "out", "*_9x16.mp4")) + glob.glob(P("output", "covers", "*.mp4"))))
    return lib

# ---------------- Production Board ----------------
STAGES = ["script", "audio", "render", "docs", "cover", "final", "qc", "approved", "scheduled"]
PLAN_ALIAS = {"df3": "duo_full3", "df4": "duo_full4", "df5": "duo_full5"}
def board(plan):
    sched = {PLAN_ALIAS.get(i["id"].rsplit("_", 1)[0], i["id"].rsplit("_", 1)[0]) for i in plan.get("items", [])}
    ap = os.path.join(DATA, "approvals.json"); approved = set(json.load(open(ap))) if os.path.exists(ap) else set()
    rows = []
    for f in sorted(glob.glob(P("episodes", "*.py"))):
        n = os.path.basename(f)[:-3]
        if "common" in n: continue
        names = [n, n.split("_")[0], n.split("_")[-1]]          # ghost01_ot -> ghost01 / ep03_payday -> payday
        has = lambda pats: any(os.path.exists(x) for c in names for x in [q.format(c) for q in pats])
        studio_doc = n.startswith("midnight")
        st = dict(script=True,
                  audio=has([P("lift", "out", "{}.json"), P("build_revideo_{}"), P("build_lift_{}")]),
                  render=has([P("lift", "out", "{}_9x16.mp4"), P("output", "{}_revideo_9x16.mp4"), P("output", "{}_9x16.mp4")]),
                  docs=(os.path.exists(P("studio", "CrazyCut_AI_Video_Studio", "07_SCRIPTS", "EP" + n[-2:] + "_script.md")) if studio_doc else None),
                  cover=has([P("output", "covers", "cover_{}.png")]),
                  final=has([P("output", "covers", "{}_cover.mp4")]),
                  qc=os.path.exists(os.path.join(DATA, "qc", n + ".json")) and json.load(open(os.path.join(DATA, "qc", n + ".json"))).get("pass", False),
                  approved=n in approved or n in sched, scheduled=n in sched)
        rows.append(dict(name=n, **st, next=next((s for s in STAGES if st[s] is False), "done")))
    return rows

# ---------------- Multi-Series Universe ----------------
UNIVERSE = {
    "shared_world": "บริษัทเดียวกัน ตึกเดียวกัน ทีมเดียวกัน (ต้น พลอย พี่บอส น้องมิ้น) — แต่ละซีรีส์คือ 'แนว' ที่ต่างกัน ข้ามมาเจอกันได้",
    "series": {
        "ชั้น 13 : 00:00": dict(genre="สยองขวัญ เอาชีวิตรอด", style="block3d cinematic", episodes="midnight01..24", engine="lift3d/movie.html", status="EP01 รออนุมัติ"),
        "ถ้า... ใครจะรอด?": dict(genre="เอาชีวิตรอด ตลก", style="block 2.5D", episodes="lift1 blackout1 flood1 forest1 obby1", engine="lift/video.html", status="ลงแล้ว/อยู่ในคิว"),
        "ปัญหาเชาว์ ต้น-พลอย": dict(genre="ปัญหาเชาว์ โต้ตอบ", style="2D revideo", episodes="riddles..riddles5 duo*", engine="revideo", status="ลงแล้ว"),
        "ผีออฟฟิศ": dict(genre="ตลกปนผี", style="2D revideo", episodes="ghost01..04 ep02..ep05", engine="revideo", status="ลงแล้ว"),
    },
    "crossover_ideas": ["EP12 ชั้น 13: บันไดหนีไฟพาไปฉาก 'ลิฟต์ค้าง' ของ ใครจะรอด?", "ตอนพิเศษปัญหาเชาว์: 'กฎข้อไหนหลอกคุณ' ใช้กฎจากชั้น 13",
                        "ผีออฟฟิศรู้จักผู้ไร้หน้า (ปูเรื่อง EP18)"],
    "rules": ["ตัวละครหลักใช้ Character Lock เดียวกันทุกซีรีส์ (BX-01..04)", "เหตุการณ์ในซีรีส์หนึ่งไม่ขัดกับอีกซีรีส์ (ตรวจใน universe.json ก่อนเขียนบท)"],
}

def scan():
    plan = json.load(open(P("output", "shorts", "post_plan_v3.json")))
    lib = assets(); b = board(plan)
    json.dump(lib, open(os.path.join(DATA, "asset_library.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(b, open(os.path.join(DATA, "production_board.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(UNIVERSE, open(os.path.join(DATA, "universe.json"), "w"), ensure_ascii=False, indent=1)
    sch = sorted(plan.get("items", []), key=lambda x: x.get("dueAt", ""))
    md = [f"# Studio Report ({lib['updated']})", "", f"- ตัวละคร 3D: {len(lib['characters'])} · เสียงพื้นฐาน: {len(lib['voices_base'])} · บท: {len(lib['scripts'])} · ปก: {len(lib['covers'])} · วิดีโอ: {len(lib['videos'])}",
          "- ✅ ทำแล้ว · ยังไม่ทำ · – ไม่ใช้กับงานรุ่นเก่า · scheduled = อยู่ในแผน post_plan_v3 (งานที่โพสต์ก่อนแผนนี้ไม่นับ)", f"- โพสต์ในแผน (post_plan_v3): {len(sch)} รายการ · ล่าสุด {sch[-1]['dueAt'] if sch else '-'}", "", "## Production Board",
          "| ตอน | " + " | ".join(STAGES) + " | ขั้นต่อไป |", "|---" * (len(STAGES) + 2) + "|"]
    for r in b: md.append(f"| {r['name']} | " + " | ".join({True: "✅", False: "·", None: "–"}[r[s]] for s in STAGES) + f" | {r['next']} |")
    open(os.path.join(HERE, "REPORT.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md[:4])); print(f"board rows {len(b)} -> studio/system/REPORT.md")

# ---------------- Quality Control ----------------
def qc(f, name=None):
    j = probe(f); res = dict(file=os.path.relpath(f, ROOT), checks={})
    v = next((s for s in j.get("streams", []) if s["codec_type"] == "video"), {}); a = any(s["codec_type"] == "audio" for s in j.get("streams", []))
    d = float(j.get("format", {}).get("duration", 0))
    c = res["checks"]
    c["resolution_1080x1920"] = (v.get("width"), v.get("height")) == (1080, 1920)
    c["fps_30"] = v.get("r_frame_rate") in ("30/1", "30000/1001")
    c["duration_2_5min"] = 120 <= d <= 300; res["duration"] = round(d, 1)
    c["has_audio"] = a
    if a:
        lo = sh(f'ffmpeg -hide_banner -i "{f}" -af loudnorm=print_format=json -f null - 2>&1 | tail -12').stdout
        m = re.search(r'"input_i" : "([-\d.]+)"', lo); lufs = float(m.group(1)) if m else -99
        res["lufs"] = lufs; c["loudness_-20_to_-10_LUFS"] = -20 <= lufs <= -10
    bd = sh(f'ffmpeg -hide_banner -i "{f}" -vf blackdetect=d=1.5:pix_th=0.06 -an -f null - 2>&1 | grep black_start').stdout.strip().splitlines()
    res["black_segments_over_1.5s"] = len(bd); c["no_long_black"] = len(bd) <= 1   # อนุญาต 1 ช่วง (ฉากดับไฟตามบท)
    fz = sh(f'ffmpeg -hide_banner -i "{f}" -vf freezedetect=n=0.001:d=4 -an -f null - 2>&1 | grep freeze_start').stdout.strip().splitlines()
    res["frozen_over_4s"] = len(fz); c["no_frozen_video"] = len(fz) == 0
    c["file_under_250MB"] = os.path.getsize(f) < 250e6; res["size_MB"] = round(os.path.getsize(f) / 1e6, 1)
    res["pass"] = all(c.values())
    if name:
        os.makedirs(os.path.join(DATA, "qc"), exist_ok=True); json.dump(res, open(os.path.join(DATA, "qc", name + ".json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1)); return res

# ---------------- Auto Editing ----------------
def finalize(name, fix=None):
    out = P("lift", "out"); tmp = os.path.join(out, f"{name}_tmp"); os.makedirs(tmp, exist_ok=True)
    parts = sorted(glob.glob(os.path.join(out, f"{name}_p[0-9]_9x16.mp4")))
    full = os.path.join(out, f"{name}_9x16.mp4")
    if parts:
        open(os.path.join(tmp, "l.txt"), "w").write("".join(f"file '{p}'\n" for p in parts))
        sh(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/l.txt -c copy {tmp}/v.mp4'); src = f"{tmp}/v.mp4"
    else:
        src = full
    if fix:
        t0, t1, ff = float(fix[0]), float(fix[1]), fix[2]
        sh(f'ffmpeg -y -loglevel error -i {src} -t {t0} -an -c:v libx264 -crf 18 -preset fast -r 30 {tmp}/a.mp4')
        sh(f'ffmpeg -y -loglevel error -i {ff} -an -c:v libx264 -crf 18 -preset fast -r 30 {tmp}/b.mp4')
        sh(f'ffmpeg -y -loglevel error -ss {t1} -i {src} -an -c:v libx264 -crf 18 -preset fast -r 30 {tmp}/c.mp4')
        open(os.path.join(tmp, "f.txt"), "w").write(f"file '{tmp}/a.mp4'\nfile '{tmp}/b.mp4'\nfile '{tmp}/c.mp4'\n")
        sh(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/f.txt -c copy {tmp}/v2.mp4'); src = f"{tmp}/v2.mp4"
    wav = os.path.join(out, f"{name}_mix.wav")
    r = sh(f'ffmpeg -y -loglevel error -i {src} -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {full}')
    if r.returncode: print(r.stderr); sys.exit(1)
    cover = P("output", "covers", f"cover_{name}.png"); final = P("output", "covers", f"{name}_cover.mp4")
    vf = f'-i {cover} -filter_complex "[1:v]scale=1080:1920[c];[0:v][c]overlay=0:0:enable=\'lt(t,0.4)\'"' if os.path.exists(cover) else ""
    r = sh(f'ffmpeg -y -loglevel error -i {full} {vf} -c:v libx264 -preset medium -crf 23 -maxrate 4.5M -bufsize 8M -c:a aac -b:a 160k -movflags +faststart {final}')
    if r.returncode: print(r.stderr); sys.exit(1)
    print("final:", os.path.relpath(final, ROOT)); return qc(final, name)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    if cmd == "scan": scan()
    elif cmd == "qc": qc(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == "finalize":
        fx = sys.argv[sys.argv.index("--fix") + 1:sys.argv.index("--fix") + 4] if "--fix" in sys.argv else None
        finalize(sys.argv[2], fx)
