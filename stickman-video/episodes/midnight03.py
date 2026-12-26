"""ชั้น 13 : 00:00 EP.03 ตัวปลอม (กฎข้อที่ 3) — ปริศนาเอาชีวิตรอด 3 ด่าน
ตัวปลอม = เงาในกระจก ทุกอย่างกลับซ้ายขวา คนดูจับผิดเองได้จริง:
  ด่าน 1 พี่บอส: ผ้าเช็ดหน้าผิดข้าง · ด่าน 2 พลอย: ป้ายชื่อผิดข้าง · ด่าน 3 ต้น: สายฟ้ากลับด้าน
หักมุม: มิ้นถูกสลับตัวตั้งแต่ไฟดับครั้งแรก (ถือมือถือผิดมือ ทุกช็อตหลังจากนั้น)

    python3 lift/make_lift.py midnight03 episodes/midnight03.py
    PAGE=movie_hd node lift3d/render3d.js midnight03
"""
import importlib.util, os, re, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
def _load(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(HERE, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
B, V4 = _load("m2v2", "midnight02v2.py"), _load("m2v4", "midnight02v4.py")
B.SHOTS.clear(); SHOTS = B.SHOTS; SPEED = 1.0
ln, P, SHD = B.ln, B.P, B.SHD
CL = ("WORK2", "PLOY2", "BOSS2", "MINT2")
LOOK = {"office": (1.5, .2), "night": (2.6, .4), "alarm": (2.2, .32), "flicker": (1.8, .3)}

def shot(lines, ch, cams, light="office", **kw):
    full = {w: dict(B.OUT) for w in CL}; full.update(ch); B.shot(lines, full, cams, light=light, **kw)
    v = SHOTS[-1]["v"]; r, g = LOOK[light]; v["look"] = dict(rim=r, glow=g, con=.26); v.setdefault("fill", 0); v["fill"] = v["fill"] or 14
    for a, L in zip(v["act"], lines): a["hl"] = re.findall(r"\*(.+?)\*", L["say"])
def hl(*w):
    for a in SHOTS[-1]["v"]["act"]: a["hl"] = list(w)
def quiz(lv, lab, sec=5, t0=1.5, **k): return dict(quiz=dict(t0=t0, sec=sec, lab=lab, q="ตัวไหน*ปลอม*?".replace("*", ""), lv=lv), **k)
TICK = lambda t0, n: [(t0 + i, "tick") for i in range(n)]
NOTE = ["กฎของชั้น 13", "ข้อที่ 3", "ตัวปลอม = เงาในกระจก", "ทุกอย่างกลับข้าง", "ใครชี้ผิด", "ต้องอยู่แทนมัน"]
MINT, FAKE = "MINT", "MINT2"
def M(who, *a, **k): return {who: P(*a, hold="phone", **k)}
def FOUR(e, m=FAKE, x=0, z=0):
    return dict(WORK=P(-2.9 + x, 7.4 + z, .2, e, ng=True), PLOY=P(-1.0 + x, 6.4 + z, .08, e, ng=True), BOSS=P(1.0 + x, 6.4 + z, -.08, e, ng=True), **M(m, 2.9 + x, 7.4 + z, -.2, e, ng=True))
F4 = f"fit:WORK+PLOY+BOSS+{FAKE}"
B2 = dict(BOSS=P(-1.35, 7.2, .12, "angry", ng=True), BOSS2=P(1.35, 7.2, -.12, "angry", ng=True))

# ---- ฮุก ----
shot([ln("BOSS", "WORK", "ยืนยันตัว", "angry", "พี่นี่แหละ *ตัวจริง*!"), ln("BOSS2", "WORK", "เถียง", "angry@BOSS", "มันโกหก! / *พี่*ต่างหาก!")],
     B2, "fit:BOSS+BOSS2:0:3:.85", sfx=[(0.0, "sting"), (1.6, "hit")], scene="SC01 Hook", v2=True, v3=True, bigroom=True, clock="00:00", noteText=NOTE, cap=[[0, 9, "ใครปลอม?"]], move="push")
shot([ln("NARR", "VIEWER", "ชวนเล่น", "suspicious", "จับ*ตัวปลอม*ให้ได้ / ก่อนไฟดับ // มีสามด่าน")], FOUR("scared", MINT), f"fit:WORK+PLOY+BOSS+{MINT}:0:5:1.2",
     light="alarm", sfx=[(0.0, "hit"), (0.1, "glitch")], scene="SC01 Hook", title=["ชั้น 13 : 00:00", "EP.03 ตัวปลอม"], titleY=330, glitch=.6, move="pull", fill=60)
# ---- พี่บอสกลับมา 2 คน ----
shot([ln("WORK", "ALL", "ดีใจ", "happy", "พี่บอส! // กลับมาแล้ว!")], dict(WORK=P(-1.2, 7.4, .25, "happy", ng=True), PLOY=P(1.3, 7.2, -.25, "normal", ng=True)), "fit:WORK+PLOY:0:5:.75", sfx=[(0.0, "steps")], scene="SC02 กลับมาสองคน")
shot([ln("PLOY", "WORK", "สังเกต", "whisper", "เดี๋ยวนะ... // ทำไมมี*สองคน*")], dict(BOSS=dict(P(-1.25, -14, 0, "normal", ng=True), to=[-1.25, -8.2]), BOSS2=dict(P(1.25, -14, 0, "normal", ng=True), to=[1.25, -8.2])),
     "fit:BOSS+BOSS2:0:3:1.2", sfx=[(0.0, "steps"), (1.6, "sting")], scene="SC02 กลับมาสองคน", move="static", fill=40)
shot([], dict(), "floor2", paperSlide=True, sfx=[(0.3, "paper")], mn=2.0, scene="SC02 กลับมาสองคน", fill=25, move="static")
shot([ln("PLOY", "ALL", "อ่านกฎ", "fear", "กฎข้อที่สาม // ตัวปลอม / คือเงาในกระจก // ทุกอย่างกลับข้าง // ใครชี้ผิด / ต้องอยู่แทนมัน", sub="")],
     dict(PLOY=P(0, 7.0, 0, "scared", None, "paper"), WORK=P(-2.3, 6.0, .3, ng=True), **M(MINT, 2.3, 6.0, -.4)), [[0, "paper:PLOY", "static"], [6.2, f"fit:WORK+PLOY+{MINT}:0:5:.8", "push"]],
     fill=30, note=NOTE, cap=[[6.4, 11, "ชี้ผิด =\nอยู่แทนมัน"]], sfx=[(0.1, "sting"), (6.3, "boom")], scene="SC03 กฎข้อ 3")
shot([ln("MINT", "PLOY", "กลัว", "fear", "อยู่แทน... / *ตลอดไป*เหรอคะ")], M(MINT, 0, 7.4, .05, "scared"), f"fit:{MINT}:0:3:.95", sfx=[(0.6, "heart")], scene="SC03 กฎข้อ 3")
# ---- ด่าน 1 ----
shot([ln("WORK", "BOSS", "ทดสอบ", "smug", "โบนัสปีนี้ / ให้กี่เดือนครับ"), ln("BOSS2", "WORK", "เอาใจ", "happy@BOSS", "ให้*หกเดือน*เลย!"), ln("BOSS", "WORK", "ตามจริง", "angry", "โบนัสอะไร // *ไม่มี!*")],
     dict(WORK=P(-3.6, 8.2, .4, "smug", ng=True), BOSS=P(-1.35, 7.2, .1, "angry", ng=True), BOSS2=dict(P(1.35, 7.2, -.1, "happy", ng=True))),
     [[0, "fit:WORK:18:3:.6"], [2.35, "fit:BOSS2:-6:3:.6"], [3.6, "fit:BOSS:6:3:.6", "snap"]], sfx=[(2.35, "ding"), (3.55, "hit")], scene="SC04 ด่าน 1")
shot([ln("NARR", "VIEWER", "ด่าน 1", "suspicious", "ด่านแรก // ใครปลอม?", sub="")], B2, "fit:BOSS+BOSS2:0:2:.95", mn=7.0, move="static", scene="SC04 ด่าน 1", sfx=TICK(1.7, 5) + [(6.7, "hit")], **quiz("ด่าน 1 : ง่าย", dict(BOSS="A", BOSS2="B"), t0=1.7))
shot([ln("PLOY", "ALL", "เฉลย", "calm", "ดูผ้าเช็ดหน้าที่อก // ของจริงอยู่*ข้างซ้าย*ของพี่เขา")], dict(BOSS=dict(P(-1.35, 7.2, .0, "normal", ng=True)), BOSS2=P(1.35, 7.2, 0, "shock", ng=True)), "fit:BOSS+BOSS2:0:2:.95", move="static",
     ring=[[.3, 9, "BOSS", .53, 3.35, 74], [.3, 9, "BOSS2", .53, 3.35, 74]], mark=[[2.0, "BOSS", 1], [2.0, "BOSS2", 0]], sfx=[(2.0, "ding")], scene="SC04 ด่าน 1")
shot([ln("SHADE", "ALL", "โดนจับได้", "eerie", "รู้ได้ไง...")], dict(SHADE=SHD(1.35, 7.0), BOSS=P(-1.6, 6.0, .5, "shock")), "fit:SHADE:0:2:.5", light="alarm", glitch=.9, fill=40, sfx=[(0.0, "hit"), (0.1, "glitch")], scene="SC04 ด่าน 1")
shot([ln("BOSS", "WORK", "ซึ้ง", "calm", "ต้นรู้ได้ไง / ว่าพี่ตัวจริง"), ln("WORK", "BOSS", "มุก", "smug", "ตัวจริง // *ไม่เคยให้โบนัส*ครับ")],
     dict(BOSS=P(1.3, 7.2, -.35, "happy", ng=True), WORK=P(-1.3, 7.2, .35, "smug", ng=True)), [[0, "fit:WORK+BOSS:0:4:.8"], [2.45, "fit:WORK:14:3:.55", "snap"]], sfx=[(3.9, "ding")], scene="SC04 ด่าน 1")
# ---- ไฟดับครั้งแรก = มิ้นถูกสลับตัวตรงนี้ ----
shot([ln("NARR", "VIEWER", "มืด", "eerie", "แล้วไฟ... // ก็ดับ")], FOUR("shock"), F4 + ":0:5:1.1", light="flicker", fill=35, sfx=[(0.0, "buzz"), (1.3, "boom")], move="handheld", scene="SC05 ด่าน 2")
P2 = dict(PLOY2=P(-1.2, -9, .1, "scared", ng=True), PLOY=P(1.2, -9, -.1, "scared", ng=True))
shot([ln("PLOY2", "WORK", "หลอก", "fear@PLOY", "ต้น! // ฉันอยู่นี่"), ln("PLOY", "WORK", "เถียง", "angry", "อย่าเชื่อ! / *ฉันต่างหาก!*")], P2, [[0, "fit:PLOY2+PLOY:0:3:1.2"], [2.75, "fit:PLOY2+PLOY:0:3:.8", "push"]], fill=45, sfx=[(0.0, "sting")], scene="SC05 ด่าน 2")
shot([ln("MINT2", "BOSS", "ยุให้ผิด", "suspicious@MINT", "หนูว่า... // คนขวา*ปลอม*ค่ะ")], dict(M(FAKE, .9, 7.4, -.1, "smug"), BOSS=P(-1.6, 6.8, .3, "doubt", ng=True)), f"fit:BOSS+{FAKE}:0:4:.65", scene="SC05 ด่าน 2")
shot([ln("NARR", "VIEWER", "ด่าน 2", "suspicious", "ด่านสอง // ดูให้ดี", sub="")], P2, "fit:PLOY2+PLOY:0:2:.95", mn=7.0, move="static", fill=45, scene="SC05 ด่าน 2", sfx=TICK(1.7, 5) + [(6.7, "hit")], **quiz("ด่าน 2 : กลาง", dict(PLOY2="A", PLOY="B"), t0=1.7))
shot([ln("WORK", "ALL", "เฉลย", "shock", "ป้ายชื่อ! // ของพลอยอยู่*อกซ้าย*")], dict(PLOY2=P(-1.2, -9, 0, "shock", ng=True), PLOY=P(1.2, -9, 0, "happy", ng=True)), "fit:PLOY2+PLOY:0:2:.95", move="static", fill=45,
     ring=[[.3, 9, "PLOY", .45, 3.3, 78], [.3, 9, "PLOY2", .45, 3.3, 78]], mark=[[1.8, "PLOY", 1], [1.8, "PLOY2", 0]], sfx=[(1.8, "ding")], scene="SC05 ด่าน 2")
shot([ln("SHADE", "ALL", "ขู่", "eerie", "เหลือ... // *ด่านเดียว*")], dict(SHADE=SHD(-1.2, -9)), "fit:SHADE:0:1:.5", light="alarm", glitch=.9, fill=45, sfx=[(0.0, "hit"), (0.1, "glitch")], scene="SC05 ด่าน 2")
shot([ln("BOSS", "MINT2", "สงสัยแวบเดียว", "suspicious", "มิ้น... / เมื่อกี้หนูบอก*คนขวา*นี่"), ln("MINT2", "BOSS", "กลบเกลื่อน", "happy@MINT", "หนู... / มองผิดค่ะ")],
     dict(BOSS=P(-1.6, 7.0, .4, "doubt", ng=True), **M(FAKE, 1.2, 7.3, -.2, "happy")), [[0, f"fit:BOSS+{FAKE}:0:4:.7"], [3.0, f"fit:{FAKE}:0:3:.8", "push"]], sfx=[(3.0, "heart")], hold=.3, scene="SC05 ด่าน 2")
# ---- ด่าน 3 ริมหน้าต่าง ----
W2 = dict(WORK=P(-5.2, 6.0, .72, "angry", ng=True), WORK2=P(-3.4, 4.4, .72, "angry", ng=True))
shot([ln("WORK", "WORK2", "ตกใจ", "shock", "เฮ้ย! // เลียนแบบฉันทำไม!"), ln("WORK2", "WORK", "สวน", "angry@WORK", "นาย*ต่างหาก* / เลียนแบบฉัน!")], W2, [[0, "fit:WORK+WORK2:41:3:1.1", "snap"], [2.25, "fit:WORK2+WORK:41:3:.75"]], fill=30, sfx=[(0.0, "whoosh"), (0.1, "sting")], scene="SC06 ด่าน 3")
shot([ln("NARR", "VIEWER", "ด่าน 3", "suspicious", "ด่านสุดท้าย // ยากที่สุด", sub="")], W2, "fit:WORK+WORK2:41:2:.95", mn=8.2, move="static", fill=30, scene="SC06 ด่าน 3", sfx=TICK(2.8, 5) + [(7.8, "hit")], **quiz("ด่าน 3 : ยาก", dict(WORK="A", WORK2="B"), sec=5, t0=2.8))
shot([ln("PLOY", "ALL", "เฉลย", "determined" if False else "calm", "สายฟ้าบนเสื้อ // ตัวขวา*กลับด้าน*!")], dict(WORK=P(-5.2, 6.0, .72, "happy", ng=True), WORK2=P(-3.4, 4.4, .72, "shock", ng=True)), "fit:WORK+WORK2:41:2:.95", move="static", fill=30,
     ring=[[.2, 9, "WORK", 0, 3.2, 84], [.2, 9, "WORK2", 0, 3.2, 84]], mark=[[1.5, "WORK", 1], [1.5, "WORK2", 0]], sfx=[(1.5, "ding")], scene="SC06 ด่าน 3")
# ---- หักมุม ----
shot([ln("BOSS", "ALL", "โล่ง", "relief", "ครบสี่คน // *ตัวจริง*ทั้งหมด")], FOUR("happy"), F4 + ":0:5:1.1", sfx=[(0.0, "whoosh")], move="pull", scene="SC07 หักมุม")
CALL = dict(view=0, call="น้องมิ้น", chat=[])
shot([ln("NARR", "VIEWER", "มือถือดัง", "eerie", "แต่แล้ว... // มือถือพี่บอสก็ดัง")], dict(BOSS=P(0, 7.0, 0, "doubt", None, "phone")), "fit:BOSS:0:3:.7", phone=CALL, insert=[1.5, 5.5], sfx=[(1.4, "ring"), (2.7, "ring")], mn=4.2, scene="SC07 หักมุม")
shot([ln("MINT", "BOSS", "โทรมา", "fear", "พี่บอส... // *หนูติดอยู่ในลิฟต์* / มาช่วยหนูด้วย", sub="(เสียงจากมือถือ) พี่บอส...\nหนูติดอยู่ในลิฟต์\nมาช่วยหนูด้วย")], dict(BOSS=P(-1.3, 7.0, .2, "shock", None, "phone"), WORK=P(1.5, 6.8, -.3, "shock", ng=True)), "fit:BOSS+WORK:0:4:.7", phone=CALL, sfx=[(0.2, "heart"), (2.0, "heart")], scene="SC07 หักมุม")
shot([ln("PLOY", "ALL", "ถาม", "whisper", "แล้ว... // คนที่ยืนอยู่ตรงนี้ / *คือใคร*")], FOUR("shock") | M(FAKE, 2.9, 7.4, -.1, "smug"), [[0, "fit:PLOY:0:3:.55"], [2.0, F4 + ":0:4:1.1", "push"]], light="alarm", fill=55, sfx=[(1.9, "boom")], hold=.2, scene="SC07 หักมุม")
shot([ln("MINT2", "VIEWER", "เผยตัว", "eerie@MINT", "ก็*มิ้น*... // ไงคะ")], M(FAKE, 0, 7.4, 0, "smug", ng=True), f"fit:{FAKE}:0:2:.75", light="alarm", fill=50, glitch=.5, hold=.7, sfx=[(0.0, "ghost"), (1.9, "hit")], scene="SC07 หักมุม", move="push")
shot([ln("NARR", "VIEWER", "ชวนย้อนดู", "calm", "มิ้นถูก*สลับตัว* / ตั้งแต่ตอนไหน? // ย้อนไปดูมือที่ถือมือถือ / แล้วคอมเมนต์บอกที", sub="มิ้นถูกสลับตัวตั้งแต่ตอนไหน?\nย้อนไปดูมือที่ถือมือถือ\nแล้วคอมเมนต์บอกที 👇")],
     dict(MINT=P(1.35, 7.2, 0, "normal", None, "phone", ng=True), MINT2=P(-1.35, 7.2, 0, "smug", None, "phone", ng=True)), "fit:MINT+MINT2:0:2:.95", fill=30, move="static", cap=[[.2, 20, "ปลอม  |  จริง"]], sfx=[(0.0, "whoosh")], scene="SC08 ปิดท้าย")
hl("สลับตัว", "มือที่ถือมือถือ")
shot([ln("NARR", "VIEWER", "ติดตาม", "calm", "กดติดตามไว้ // รอกฎข้อที่สี่")], FOUR("scared"), F4 + ":0:6:1.1", light="alarm", fill=60, end=["EP.04", "กฎข้อที่ 4", "เร็วๆ นี้"], hold=1.0, scene="SC08 ปิดท้าย", move="pull")


def setup(O):
    B.setup(O); sys.path.insert(0, HERE); import clean_voice; clean_voice.install(O)
    SR = O.SR; prev = O.M.SFX; rng = np.random.default_rng(31)
    bp = lambda x, lo, hi: V4.bandpass(x, lo, hi, SR); conv = V4.fftconvolve
    rms = lambda x: float(np.sqrt(np.mean(np.square(x))) + 1e-9)
    def sfx(name):
        if name == "tick":
            t = np.arange(int(.12 * SR)) / SR; return .5 * np.sin(2 * np.pi * 1150 * t) * np.exp(-t * 55) + .25 * np.sin(2 * np.pi * 420 * t) * np.exp(-t * 40)
        if name == "ring":
            t = np.arange(int(1.0 * SR)) / SR; return .3 * (np.sin(2 * np.pi * 880 * t) + np.sin(2 * np.pi * 1108 * t)) * (np.sin(2 * np.pi * 12 * t) > 0) * np.minimum(1, (1.0 - t) * 8)
        return prev(name)
    O.M.SFX = sfx

    def mix(tl, total):
        n = int((total + .5) * SR); t = np.arange(n) / SR
        vo, send, fx = (np.zeros((n, 2)) for _ in range(3)); g_ = {k: np.zeros(n) for k in ("office", "night", "alarm")}
        def put(dst, x, s, pan=0., g=1.):
            s0 = max(0, int(s * SR)); x = x[:n - s0]; a = (pan + 1) * np.pi / 4
            dst[s0:s0 + len(x), 0] += x * g * np.cos(a) * 1.414; dst[s0:s0 + len(x), 1] += x * g * np.sin(a) * 1.414
        for S in tl:
            lt = S["v"]["light"]; g_[lt if lt in g_ else "night"][int(S["start"] * SR):int((S["start"] + S["D"]) * SR)] = 1
            for L, A in zip(S["L"], S["L3"]):
                c = np.asarray(L["clip"], float)
                if S["v"].get("phone") and L["spk"] == "MINT": c = bp(c, 420, 3000)          # เสียงจากโทรศัพท์
                if S["v"].get("line") == L["spk"]: c = np.tanh(bp(c, 380, 3200) / rms(c) * .5)            # เสียงปลายสายโทรศัพท์สำนักงาน (EP05)
                if S["v"].get("muffle") == L["spk"]: c = bp(c, 150, 1700)                           # เสียงอู้จากหลังกระจก (EP04)
                c = c * (.158 if A["emo"].split("@")[0] != "whisper" else .142) / rms(c[np.abs(c) > .02 * np.abs(c).max() / .5])
                pan = {"BOSS2": .3, "BOSS": -.3, "PLOY2": -.3, "PLOY": .2, "WORK2": .3, "WORK": -.25}.get(L["spk"], 0) if S["v"].get("ch") else 0
                put(vo, c, S["start"] + L["a"], pan * .5); put(send, c, S["start"] + L["a"], -pan, .14 if L["spk"] == "SHADE" else .025)
            for ft, name in S["sfx"]:
                x = O.M.SFX(name); x = x * min(1., .35 / (np.abs(x).max() + 1e-9)); put(fx, x, S["start"] + ft, 0, {"hit": .7, "heart": .9, "ghost": .22, "whoosh": .35, "glitch": .35, "ding": .5, "buzz": .5, "tick": .6, "ring": .5}.get(name, .75))
        sm = np.hanning(int(.3 * SR)); sm /= sm.sum()
        def cluster(fs, trem): return np.stack([sum(np.sin(2 * np.pi * f * (1 + .0004 * s * (k + 1)) * t + 1.3 * k + s) * (.7 + .3 * np.sin(2 * np.pi * trem * (1 + .13 * k) * t + k)) for k, f in enumerate(fs)) for s in (-1, 1)], 1)
        wind = np.stack([bp(rng.standard_normal(n), 300, 900) * (.6 + .4 * np.sin(2 * np.pi * .11 * t + p)) for p in (0, 1.6)], 1)
        piano = np.asarray(O.music(total + .5), float)[:n]; piano = np.pad(piano, (0, n - len(piano)))[:, None]; pulse = (np.clip(np.sin(2 * np.pi * 1.1 * t), 0, 1) ** 3)[:, None]
        beds = dict(office=cluster([164.8, 246.9], .07) * .25 + wind * .2 + piano * 2.2, night=cluster([164.8, 246.9, 329.6], .09) * .5 + wind * .6 + piano * 1.4, alarm=cluster([164.8, 246.9, 392.0], .2) * .4 + cluster([164.8, 329.6], .1) * pulse * .9 + wind * .3)
        bed = sum(x * conv(g_[k], sm, "same")[:, None] * ({"office": .022, "night": .032, "alarm": .036}[k] / rms(x)) for k, x in beds.items())
        env = conv((np.abs(vo).max(1) > .01).astype(float), sm, "same").clip(0, 1)[:, None]; bed *= 1 - .45 * env
        m = int(1.8 * SR); ir = np.stack([rng.standard_normal(m) for _ in (0, 1)], 1) * np.exp(-np.arange(m) / SR / .42)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
        wet = np.stack([bp(conv(send[:, c], ir[:, c])[:n], 200, 5000) for c in (0, 1)], 1)
        y = (vo + wet * .8 + fx * .65 * (1 - .4 * env) + bed) * np.minimum(1, (n - np.arange(n)) / (.8 * SR))[:, None] * GAIN
        pk = np.abs(y).max(1); w = int(.012 * SR); g = np.minimum(1, .86 / np.maximum(pk, 1e-6)); g = np.lib.stride_tricks.sliding_window_view(np.pad(g, (w, w), mode="edge"), 2 * w + 1).min(1)
        g = np.convolve(np.pad(g, (w // 2, w - w // 2 - 1), mode="edge"), np.ones(w) / w, "valid"); y = y * g[:, None]
        db = lambda x: 20 * np.log10(rms(x)); q = env[:, 0] > .9; oth = bed + wet * .8 + fx * .65 * (1 - .4 * env)
        print("เสียงพูดดังกว่าเสียงอื่น %.1f dB | ดังกว่าเพลง %.1f dB" % (db(vo[q]) - db(oth[q]), db(vo[q]) - db(bed[q])))
        p = os.path.join(O.BUILD, "mix.wav")
        with wave.open(p, "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((y * 32767).astype(np.int16).tobytes())
        print("ลดยอดเฉลี่ย %.2f dB | ลดเกิน 3 dB %.2f%% ของเวลา" % (-20 * np.log10(g.mean()), 100 * (g < .708).mean())); return p
    O.mix_audio = mix
GAIN = 1.32
