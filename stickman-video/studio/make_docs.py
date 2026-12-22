"""สร้างเอกสารสตูดิโอครบทุกองค์ประกอบของ EP จากข้อมูลจริง (บท + ไทม์ไลน์เสียง + ช็อต)
    python3 studio/make_docs.py midnight01 EP01
อ่าน: episodes/<name>.py (ช็อต/กล้อง/SFX), lift/out/<name>.json (เวลาเสียงจริง + ลิปซิงก์), studio/<PROJECT>/series.py (ข้อมูลซีรีส์)
เขียน: studio/<PROJECT>/01_STORY ... 22_QUALITY_CHECK
"""
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NAME, EP = sys.argv[1], sys.argv[2]
PROJ = os.path.join(HERE, "CrazyCut_AI_Video_Studio")
def load(path, mod):
    sp = importlib.util.spec_from_file_location(mod, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
S = load(os.path.join(PROJ, "series.py"), "series")
E = load(os.path.join(ROOT, "episodes", NAME + ".py"), "ep")
TL = json.load(open(os.path.join(ROOT, "lift", "out", NAME + ".json")))
EPD = S.EPISODES[EP]
def w(folder, fname, text):
    d = os.path.join(PROJ, folder); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, fname), "w").write(text.strip() + "\n")
def ts(t, sep=","):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)):03d}"
def mmss(t): return f"{int(t // 60)}:{t % 60:04.1f}"

# ---------- รวมข้อมูลช็อต ----------
shots, state, prev_light, li = [], {}, "office", 0
for i, (sp, tj) in enumerate(zip(E.SHOTS, TL["shots"])):
    v = sp["v"]; before = json.loads(json.dumps(state))
    for c, d in (v.get("ch") or {}).items(): state[c] = {**state.get(c, {}), **d}
    light = v.get("light", prev_light); prev_light = light
    lines = []
    for L in tj["lines"]:
        lines.append(dict(L, en=S.EN[EP][li], idx=li)); li += 1
    scene = next(k for k, (a, b, _) in EPD["scenes"].items() if a <= i <= b)
    shots.append(dict(i=i, id=f"{EP}-SH{i + 1:02d}", start=tj["start"], D=tj["D"], v=v, sfx=sp["sfx"], lines=lines,
                      before=before, after=json.loads(json.dumps(state)), light=light, scene=scene))
TOTAL = TL["total"]

CAM = {  # ชนิดช็อต, มุม, เหตุผล
    "wide": ("Extreme Wide / Establishing", "High Angle", "ให้เห็นทั้งชั้น 13 ว่าตัวละครตัวเล็กและโดดเดี่ยว"),
    "group": ("Group Shot (Medium Wide)", "Eye Level", "เห็นทุกคนพร้อมกัน ใช้ตั้งเรื่องและปฏิกิริยารวม"),
    "close": ("Close Up", "Eye Level", "เน้นสีหน้าและอารมณ์ของผู้พูด"),
    "mcu": ("Medium Close Up", "Eye Level", "เห็นหน้า + มือ/มือถือ ใช้ตอนตัวละครทำอะไรกับของ"),
    "low": ("Medium Shot", "Low Angle", "ทำให้ตัวละครดูยิ่งใหญ่หรือคุมไม่อยู่"),
    "two": ("Two Shot", "Eye Level", "บทสนทนาระหว่างสองคน เห็นการตอบโต้"),
    "ots": ("Over The Shoulder", "Shoulder Level", "มองผ่านไหล่ ให้คนดูรู้สึกอยู่ในเหตุการณ์"),
    "clock": ("Insert Shot", "Front Angle", "นาฬิกาคือตัวเดินเรื่องและนับถอยหลัง"),
    "door": ("Medium Wide", "45 Degree Angle", "เห็นทั้งพี่บอสและประตู EXIT ในเฟรมเดียว"),
    "corridor": ("Wide Shot (one-point perspective)", "Eye Level", "ทางเดินลึก ให้คนดูจ้องหาสิ่งที่อยู่สุดทาง"),
    "behind": ("Medium Wide, deep focus", "Front Angle", "ตัวละครอยู่หน้า ภัยอยู่ข้างหลังโดยที่พวกเขาไม่เห็น"),
    "over": ("Over The Shoulder (villain POV)", "High Angle", "มองจากมุมผู้ไร้หน้า ให้รู้ว่ามันเห็นทุกคน"),
    "top": ("Top Down", "Bird Eye View", "แสดงตำแหน่งทุกคน"),
}
MOVE = {"push": ("Push In", "ช้า", "เพิ่มแรงกดดัน"), "pull": ("Pull Out", "ช้า", "เผยพื้นที่/ปิดฉาก"), "orbit": ("Orbit", "ช้า", "ไดนามิกระหว่างบทสนทนา"),
        "pan": ("Truck / Pan", "กลาง", "ตามการเคลื่อนที่"), "shake": ("Handheld", "เร็ว", "ตื่นตระหนก"), "static": ("Static", "-", "นิ่งสนิท เพิ่มความเงียบ")}
def camv(v):
    k = (v.get("cam") or "group").split(":"); base = CAM.get(k[0], CAM["group"]); mv = MOVE.get(v.get("move", "push"))
    subj = ", ".join(S.CHAR[x]["name"] for x in k[1:] if x in S.CHAR)
    return base, mv, subj
LIGHT = {"office": "ไฟออฟฟิศอุ่น 3500K จากเพดาน + key ด้านซ้ายบน + rim ฟ้าจากทางเดิน", "flicker": "ไฟเพดานกะพริบแบบสุ่มคงที่ (deterministic) 9 ครั้ง/วินาที + แสงจันทร์ฟ้าจากหน้าต่าง",
         "red": "ไฟฉุกเฉินสีแดงกะพริบช้า หมอกหนาขึ้น จอคอมมืด", "dark": "มืดเกือบสนิท แสงจันทร์ฟ้า + แดงจาง", "black": "ดับสนิท เห็นแค่เงาจากแสงจันทร์"}
def who_desc(st):
    out = []
    for c, d in st.items():
        if d.get("hide"): continue
        out.append(f"{S.CHAR[c]['name']} ({d.get('x', 0):.1f},{d.get('z', 0):.1f}) ท่า {d.get('pose', 'stand')} หน้า {d.get('expr', 'normal')}")
    return "; ".join(out) or "-"

# ---------- 01 STORY / 02 SERIES BIBLE ----------
w("01_STORY", "story.md", S.STORY)
eps = "\n".join(f"| {k} | {e['title']} | กฎข้อ {e['rule_no']}: {e['rule']} | {e['summary']} | {e['cliff']} |" for k, e in S.EPISODES.items())
w("02_SERIES_BIBLE", "series_bible.md", S.BIBLE + "\n\n## Episode List (24 ตอน)\n| EP | ชื่อตอน | กฎ | เรื่องย่อ | Cliffhanger |\n|---|---|---|---|---|\n" + eps + "\n\n" + S.CONTINUITY_PLAN)
# ---------- 03 CHARACTERS / 04 LOCK ----------
ch_md = ["# ตัวละครทั้งหมด (Character Blueprint)\nmodel sheet ภาพจริง: `output/model_sheets_block/*.jpg` · โมเดล: `lift3d/avatar.js`\n"]
lock_md = ["# Character Lock (ใช้ ID เดิมทุกตอน)\n"]
for c, d in S.CHAR.items():
    ch_md.append(f"## {d['id']} {d['name']} ({d['en']})\n" + "\n".join(f"- **{k}**: {v}" for k, v in d.items() if k not in ("id", "name", "en", "lock")))
    lock_md.append(f"## {d['id']} {d['name']}\n" + "\n".join(f"- 🔒 {x}" for x in d["lock"]) + f"\n- Outfit Version: {d.get('outfit_ver', 'v1 (EP01)')}\n- Prompt lock: `{S.LOCK_PROMPT[c]}`\n")
w("03_CHARACTERS", "characters.md", "\n\n".join(ch_md))
w("04_CHARACTER_LOCK", "character_lock.md", "\n".join(lock_md) + "\n## สถานะต่อเนื่องหลัง " + EP + "\n" + EPD["continuity_after"])
w("03_CHARACTERS", "reference_and_expressions.md", S.REFERENCE)
# ---------- 05 ENV / 06 PROPS ----------
w("05_ENVIRONMENTS", "environments.md", S.ENVIRONMENTS); w("06_PROPS", "props.md", S.PROPS)
# ---------- 07 SCRIPT ----------
sc = [f"# บทภาพยนตร์ {EP} \"{EPD['title']}\" (ความยาวจริง {mmss(TOTAL)} · {len(shots)} ช็อต)\n"]
for sid, (a, b, title) in EPD["scenes"].items():
    ss = [s for s in shots if a <= s["i"] <= b]; t0 = ss[0]["start"]; t1 = ss[-1]["start"] + ss[-1]["D"]
    chars = sorted({S.CHAR[c]["name"] for s in ss for c, d in s["after"].items() if not d.get("hide")})
    sfx = sorted({n for s in ss for _, n in s["sfx"]})
    base, mv, _ = camv(ss[0]["v"])
    sc.append(f"## Scene {sid} — {title}\n- Episode: {EP}\n- Location: {EPD['scene_loc'][sid]}\n- Time: {EPD['scene_time'][sid]}\n- Duration: {t1 - t0:.1f} วิ ({mmss(t0)}–{mmss(t1)})\n- Characters: {', '.join(chars)}\n"
              f"- Scene Objective: {EPD['scene_obj'][sid]}\n- Sound Effects: {', '.join(sfx) or '-'}\n- Background Music: {EPD['scene_music'][sid]}\n- Camera Direction: เปิดด้วย {base[0]} / {mv[0]}\n- Transition: {EPD['scene_trans'][sid]}\n- Continuity Notes: {EPD['scene_cont'][sid]}\n")
    for s in ss:
        sc.append(f"**{s['id']}** ({s['D']:.1f} วิ) — Action: {s['v'].get('action', who_desc(s['after']))}")
        for L in s["lines"]:
            ex = s["after"].get(L["spk"], {}).get("expr", "-") if L["spk"] in s["after"] else "บรรยาย"
            sc.append(f"> **{S.CHAR.get(L['spk'], {'name': 'ผู้บรรยาย'})['name']}** ({ex}): {L['txt'].replace(chr(10), ' ') or '(ไตเติล/กระดาษ)'}  \n> _Body language_: {s['after'].get(L['spk'], {}).get('pose', 'น้ำเสียงอย่างเดียว')}")
        sc.append("")
w("07_SCRIPTS", f"{EP}_script.md", "\n".join(sc))
# ---------- 08 STORYBOARD / 09 CAMERA / 10 FRAMES ----------
sb = [f"# Storyboard {EP} (เรียงตามเวลา ห้ามข้ามช็อต) — ภาพจริงแต่ละช็อต: `11_IMAGE_PROMPTS/frames/`\n| SB ID | Scene | Shot | เวลา | ยาว | ตัวละคร | Action | Shot size / Angle | แสง | อารมณ์ | บทพูด | เสียง |\n|---|---|---|---|---|---|---|---|---|---|---|---|"]
cam_md = [f"# มุมกล้องและการเคลื่อนไหวกล้อง {EP}\n| Shot | Shot Size | Angle | เหตุผล | Movement | จุดเริ่ม→จุดจบ | ความเร็ว | ระยะเวลา | จุดโฟกัส | Roll |\n|---|---|---|---|---|---|---|---|---|---|"]
fr_md = [f"# Start Frame / Keyframe / End Frame {EP}\n"]
for s in shots:
    base, mv, subj = camv(s["v"]); spk = ", ".join(S.CHAR.get(L["spk"], {"name": "ผู้บรรยาย"})["name"] for L in s["lines"])
    dlg = " / ".join(L["txt"].replace("\n", " ") for L in s["lines"] if L["txt"]) or "-"
    emo = ", ".join(sorted({d.get("expr", "normal") for c, d in s["after"].items() if not d.get("hide")}))
    sb.append(f"| SB-{s['id']} | {s['scene']} | {s['id']} | {mmss(s['start'])} | {s['D']:.1f}s | {spk} | {s['v'].get('action', '-') if 'action' in s['v'] else (s['v'].get('cam') or '-')} | {base[0]} / {base[1]} | {s['light']} | {emo} | {dlg} | {', '.join(n for _, n in s['sfx']) or '-'} |")
    cam_md.append(f"| {s['id']} | {base[0]} | {base[1]} | {base[2]} | {mv[0]} | {mv[2]} | {mv[1]} | {s['D']:.1f}s | {subj or 'ฉาก'} | {s['v'].get('roll', 0)} |")
    fr_md.append(f"## {s['id']} ({mmss(s['start'])}–{mmss(s['start'] + s['D'])})\n- **START FRAME**: {who_desc(s['before']) if s['before'] else who_desc(s['after'])} · กล้อง {s['v'].get('cam')} · แสง {s['light']}\n"
                  f"- **KEYFRAME** (~{s['D'] * .5:.1f}s): {s['v'].get('action', 'ท่า/สีหน้าเปลี่ยนเป็น: ' + who_desc(s['after']))}; ปากขยับตามเสียง {spk}\n"
                  f"- **END FRAME**: {who_desc(s['after'])} · เชื่อมช็อตถัดไปด้วย {'cut' if s['i'] < len(shots) - 1 else 'fade to black'}\n")
w("08_STORYBOARDS", f"{EP}_storyboard.md", "\n".join(sb)); w("09_CAMERA", f"{EP}_camera.md", "\n".join(cam_md)); w("10_FRAMES", f"{EP}_frames.md", "\n".join(fr_md))
# ---------- 11/12 PROMPTS ----------
im = [f"# Prompt สร้างภาพ ทุกช็อต {EP} (พร้อมคัดลอก) — Negative ใช้ `25_NEGATIVE` ใน 12_VIDEO_PROMPTS/negative.md\n"]
vd = [f"# Prompt สร้างวิดีโอ ทุกช็อต {EP} (หนึ่งช็อต = หนึ่งการกระทำหลัก)\n"]
for s in shots:
    base, mv, subj = camv(s["v"]); vis = [c for c, d in s["after"].items() if not d.get("hide")]
    lock = "; ".join(S.LOCK_PROMPT[c] for c in vis if c in subj or not subj or c in [x for x in (s['v'].get('cam') or '').split(':')]) or "; ".join(S.LOCK_PROMPT[c] for c in vis)
    act = s["v"].get("action", who_desc(s["after"]))
    im.append(f"### {s['id']}\n```\n[Character Lock] {lock}\n[Environment Lock] {S.ENV_LOCK}\n[Action] {act}\n[Expression] {', '.join(s['after'][c].get('expr', 'normal') + ' (' + S.CHAR[c]['en'] + ')' for c in vis)}\n"
              f"[Camera] {base[0]}, {base[1]}\n[Lighting] {LIGHT[s['light']]}\n[Style] blocky 3D characters, anime hair and eyes, cinematic horror lighting, film grain, vignette, high detail smooth render\n[Aspect Ratio] 9:16 vertical 1080x1920\n```")
    vd.append(f"### {s['id']} ({s['D']:.1f}s)\n```\n[Character Lock] {lock}\n[Environment Lock] {S.ENV_LOCK}\n[Start Frame] {who_desc(s['before']) if s['before'] else who_desc(s['after'])}\n[Character Movement] {act}\n"
              f"[Facial Animation] lip sync to Thai dialogue, natural blinking every ~3.6s, breathing idle\n[Camera Movement] {mv[0]}, speed {mv[1]}, {s['D']:.1f}s\n[Environmental Movement] {LIGHT[s['light']]}\n[End Frame] {who_desc(s['after'])}\n[Duration] {s['D']:.1f}s\n[Aspect Ratio] 9:16\n[Continuity] same characters, same outfits, same office floor 13 layout\n```")
w("11_IMAGE_PROMPTS", f"{EP}_image_prompts.md", "\n".join(im)); w("12_VIDEO_PROMPTS", f"{EP}_video_prompts.md", "\n".join(vd)); w("12_VIDEO_PROMPTS", "negative.md", S.NEGATIVE)
# ---------- 13 VOICE / 14 LIP SYNC ----------
vo = [S.VOICE_PROFILES, f"\n# บทพากย์ {EP} (เวลาจริงจากไฟล์เสียง)\n| Voice ID | ตัวละคร | Start | End | บทพูด | อารมณ์ | Tone | Speed | Pause หลังประโยค |\n|---|---|---|---|---|---|---|---|---|"]
lp = [f"# Lip Sync {EP} (ปากเปิด 3 ระดับจาก envelope เสียงจริง 30 fps · คนที่ไม่ได้พูดปากปิด)\n| Line | ตัวละคร | Start | End | % ปากปิด | % เปิดเล็ก | % เปิดกว้าง | สีหน้า | หัว | สายตา |\n|---|---|---|---|---|---|---|---|---|---|"]
for s in shots:
    for L in s["lines"]:
        a = s["start"] + L["a"]; b = s["start"] + L["b"]; spk = L["spk"]; vp = S.VOICE_ID[spk]
        ex = s["after"].get(spk, {}).get("expr", "narration")
        vo.append(f"| {vp} | {S.CHAR.get(spk, {'name': 'ผู้บรรยาย'})['name']} | {ts(a)} | {ts(b)} | {L['txt'].replace(chr(10), ' ') or '(ไตเติล)'} | {ex} | {S.VOICE[spk]['tone']} | {S.VOICE[spk]['speed']} | 0.35s |")
        e = L["env"] or [0]; n = len(e); c0 = sum(1 for x in e if x <= .18) / n; c2 = sum(1 for x in e if x > .55) / n
        lp.append(f"| L{L['idx'] + 1:02d} | {S.CHAR.get(spk, {'name': 'ผู้บรรยาย'})['name']} | {ts(a)} | {ts(b)} | {c0:.0%} | {1 - c0 - c2:.0%} | {c2:.0%} | {ex} | โยกเบา ±0.05 rad | {'มองกล้อง' if spk != 'NARR' else '-'} |")
w("13_VOICE", f"{EP}_voice.md", "\n".join(vo)); w("14_LIP_SYNC", f"{EP}_lipsync.md", "\n".join(lp))
# ---------- 15 SFX / 16 MUSIC / 17 VFX / LIGHT ----------
fx = [f"# เสียงประกอบ {EP} (สังเคราะห์เองด้วยโค้ด ฟรี ไม่ติดลิขสิทธิ์)\n| SFX ID | Scene | Shot | เสียง | Start | Volume | Fade |\n|---|---|---|---|---|---|---|"]
k = 0
for s in shots:
    for t, n in s["sfx"]:
        k += 1; fx.append(f"| SFX-{EP}-{k:03d} | {s['scene']} | {s['id']} | {S.SFX_DESC.get(n, n)} | {ts(s['start'] + t)} | -10 dB (ลดลงเมื่อมีเสียงพูด) | in 0 / out ตามเสียง |")
w("15_SOUND_EFFECTS", f"{EP}_sfx.md", "\n".join(fx))
w("16_MUSIC", f"{EP}_music.md", S.MUSIC.replace("{TOTAL}", f"{TOTAL:.1f}"))
vf = [S.VFX, f"\n# จังหวะ VFX + แสงต่อช็อต {EP}\n| Shot | เริ่ม | แสง | VFX |\n|---|---|---|---|"]
for s in shots:
    v = s["v"]; e = ["film grain + vignette (ตลอด)"]
    if v.get("glitch"): e.append(f"glitch RGB slice {v['glitch']} (0–0.9s)")
    if v.get("shake"): e.append("screen shake (0–1.2s)")
    if v.get("move") == "shake": e.append("handheld shake")
    if s["light"] == "flicker": e.append("light flicker")
    if v.get("title"): e.append("title chromatic split")
    if v.get("fade"): e.append("fade in 1s")
    if s["i"] == len(shots) - 1: e.append("fade out 1s")
    vf.append(f"| {s['id']} | {mmss(s['start'])} | {LIGHT[s['light']]} | {', '.join(e)} |")
w("17_VFX", f"{EP}_vfx_lighting.md", "\n".join(vf))
# ---------- 18 SUBTITLES ----------
srt_th, srt_en, vtt = [], [], ["WEBVTT", ""]
n = 0
for s in shots:
    for j, L in enumerate(s["lines"]):
        a = s["start"] + L["a"] - .1; nxt = s["lines"][j + 1]["a"] if j + 1 < len(s["lines"]) else s["D"]; b = s["start"] + min(nxt - .15, s["D"])
        th = L["txt"] or E.SHOTS[s["i"]]["lines"][j][1]
        n += 1; srt_th += [str(n), f"{ts(a)} --> {ts(b)}", th, ""]; srt_en += [str(n), f"{ts(a)} --> {ts(b)}", L["en"], ""]; vtt += [f"{ts(a, '.')} --> {ts(b, '.')}", th, ""]
w("18_SUBTITLES", f"{EP}_th.srt", "\n".join(srt_th)); w("18_SUBTITLES", f"{EP}_en.srt", "\n".join(srt_en)); w("18_SUBTITLES", f"{EP}_th.vtt", "\n".join(vtt))
# ---------- 19 EDITING ----------
ed = [f"# Timeline ตัดต่อ {EP} (ความยาว {mmss(TOTAL)}, 30 fps, 1080x1920)\n| # | คลิป | In | Out | ยาว | Transition |\n|---|---|---|---|---|---|"]
for s in shots: ed.append(f"| {s['i'] + 1} | {s['id']} {s['v'].get('cam')} | {ts(s['start'])} | {ts(s['start'] + s['D'])} | {s['D']:.1f}s | {'fade in' if s['v'].get('fade') else ('fade out' if s['i'] == len(shots) - 1 else 'hard cut')} |")
ed.append(S.EDIT_NOTES)
w("19_EDITING", f"{EP}_edit_timeline.md", "\n".join(ed))
w("20_SOCIAL_MEDIA", f"{EP}_social.md", EPD["social"])
w("21_EXPORT", f"{EP}_export.md", S.EXPORT.replace("{NAME}", NAME).replace("{TOTAL}", f"{TOTAL:.1f}"))
print("docs ok", len(shots), "shots", f"{TOTAL:.1f}s")
