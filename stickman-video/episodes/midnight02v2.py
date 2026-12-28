"""ชั้น 13 : 00:00 EP.02 v2 ห้ามขานรับ (กฎข้อที่ 2) — ต่อจาก EP.01 v4 ด้วยระบบเดียวกัน (motion3 + voice_director)
ใหม่จาก EP01: เสียงเลียนแบบ (ผู้ไร้หน้าพูดด้วยเสียงเพื่อน: อารมณ์ "eerie@PLOY"), มุกตลกกลางเรื่อง, ประตูถูกเคาะ (สั่น + เสียง knock),
ตอนจบหักมุมแบบมีคน "ขานรับ" จริง, คำถามท้ายคลิปให้คนดูตอบ

    python3 lift/make_lift.py midnight02v2 episodes/midnight02v2.py
    python3 episodes/midnight02.py          # บทอ่านง่าย 25_REBUILD_V3/script_ep02v2.md
"""
import importlib.util, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location("m1", os.path.join(HERE, "midnight01.py"))
_m1 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m1)
SPEED = 1.0
SHOTS = []
NAMES = dict(NARR="ผู้บรรยาย", WORK="ต้น", BOSS="พี่บอส", PLOY="พลอย", MINT="น้องมิ้น", SHADE="ผู้ไร้หน้า", ALL="ทุกคน", VIEWER="คนดู", SELF="ตัวเอง")


def setup(O):
    _m1.setup(O)
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "studio", "system"))
    import voice_director as VD
    SR = O.SR

    def voice(spk, say):                            # "[อารมณ์]" หรือ "[อารมณ์@เสียงของใคร]" (ผู้ไร้หน้าเลียนเสียงเพื่อน)
        m = re.match(r"\[(\w+)(?:@(\w+))?\](.*)", say, re.S)
        emo, who, txt = (m.group(1), m.group(2), m.group(3)) if m else ("calm", None, say)
        a = VD.act(who or spk, txt, emo)
        n = int(len(a) * SR / VD.SR)
        return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
    O.neural_voice.voice = voice

    prev = O.M.SFX
    rng = np.random.default_rng(7)

    def sfx(name):
        if name == "knock":                         # เคาะประตู 3 ครั้ง (ทุ้ม หนัก)
            out = np.zeros(int(1.6 * SR))
            for i in range(3):
                s0 = int(i * .42 * SR); n = int(.2 * SR); t = np.arange(n) / SR
                x = np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 30)) * t) + .4 * np.convolve(rng.standard_normal(n), np.ones(12) / 12, "same")
                out[s0:s0 + n] += .5 * x * np.exp(-t * 28)
            return out
        return prev(name)
    O.M.SFX = sfx


def ln(spk, to, intent, emo, say, body="", head="", eyes="", hands="", react="", sub=None):
    """1 บรรทัด = 11 ช่องกำกับการแสดง (ผู้พูด/ผู้ฟัง/จุดประสงค์/อารมณ์/คำพูด+หยุด+เน้น/ตัว/หัว/ตา/มือ/ปฏิกิริยาคนฟัง)"""
    if sub is None:
        plain = say.replace("*", "")
        parts = re.split(r"\s*//?\s*", plain)
        sub = " ".join(parts).strip()
        if len(sub) > 24 and len(parts) > 1:        # ซับยาว -> 2 บรรทัด ตัดตรงจุดหยุดที่ใกล้กลางที่สุด (ไม่ล้นขอบจอ)
            acc, best = 0, (1e9, 1)
            for i in range(1, len(parts)):
                acc += len(parts[i - 1]) + 1
                best = min(best, (abs(acc - len(sub) / 2), i))
            sub = " ".join(parts[:best[1]]).strip() + "\n" + " ".join(parts[best[1]:]).strip()
        vis = lambda t: len(re.sub(r"[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]", "", t))
        out = []
        for line in sub.split("\n"):                # บรรทัดที่ยังยาวเกิน 26 ตัว -> ตัดที่ช่องว่างใกล้กลาง
            sp = [m.start() for m in re.finditer(" ", line)]
            if vis(line) > 26 and sp:
                k = min(sp, key=lambda i: abs(i - len(line) / 2)); out += [line[:k], line[k + 1:]]
            else:
                out.append(line)
        sub = "\n".join(out)
    return dict(spk=spk, to=to, intent=intent, emo=emo, say=say, sub=sub, body=body, head=head, eyes=eyes, hands=hands, react=react)


def sh(lines, v=None, sfx=(), hold=0.0, mn=3.0, scene=""):
    v = dict(v or {}); v["act"] = [dict({k: L[k] for k in ("spk", "to", "body", "head", "eyes", "hands", "react")}, emo=L["emo"].split("@")[0]) for L in lines]
    SHOTS.append(dict(name=f"s{len(SHOTS)}", min=mn, lead=0.3, hold=hold, scene=scene, L3=lines,
                      lines=[(L["spk"], f"[{L['emo']}]{L['say']}", L["sub"], None, None) for L in lines], sfx=list(sfx), v=v))



ALL = "fit:WORK+PLOY+BOSS+MINT"
NOTE = ["กฎของชั้น 13", "ข้อที่ 2", "ถ้ามีเสียงเรียกชื่อคุณ", "จากในความมืด", "ห้ามขานรับ", "ห้ามหันไปมอง"]
def P(x, z, ry=0, expr="scared", mo=None, hold=None, ng=False):
    return {"to": None, "exprs": None, "nogaze": ng, "x": x, "z": z, "ry": ry, "expr": expr, "mo": mo, "hold": hold, "hide": False, "pose": "stand"}
OUT = {"to": None, "hide": True, "x": 0, "z": -60}
def SHD(x, z, ry=0): return {"to": None, "hide": False, "x": x, "z": z, "ry": ry, "pose": "stand", "expr": "smile"}
def shot(lines, ch, cams, light="night", sfx=(), hold=0.0, mn=1.5, scene="", **v):
    """ทุกช็อต: ระบุตัวที่อยู่ในฉากครบ (ไม่ระบุ = ไม่อยู่) + snap = ไม่มีใครเดินตัดหน้ากล้องตอนตัดภาพ"""
    full = {w: dict(OUT) for w in ("WORK", "PLOY", "BOSS", "MINT", "SHADE")}; full.update(ch)
    v = dict(dict(snap=True, vig=.42, light=light, ch=full, phone=None, note=None), **v)
    if isinstance(cams, str): v["cam"] = cams
    else: v["cams"] = cams; v["cam"] = cams[0][1]
    sh(lines, v, sfx=sfx, hold=hold, mn=mn, scene=scene)
def FOUR(e="scared", **kw):
    d = dict(WORK=P(-2.9, 7.4, .2, e), PLOY=P(-1.0, 6.4, .08, e), BOSS=P(1.0, 6.4, -.08, e), MINT=P(2.9, 7.4, -.2, e, hold="phone"))
    for k, a in kw.items(): d[k] = dict(d[k], **a)
    return d

# SC01 ฮุก: เข้าเรื่องทันที
shot([ln("SHADE", "WORK", "หลอกล่อ (เสียงพลอย)", "eerie@PLOY", "ต้น... // มาช่วยฉันหน่อย", sub="(เสียงพลอย)\nต้น... มาช่วยฉันหน่อย")],
     dict(WORK=P(-1.0, 8.0, .1, "shock", ng=True), SHADE=SHD(1.6, -.6, -.1)), "fit:WORK:4:3:.7", sfx=[(0.0, "ghost"), (1.6, "heart")],
     scene="SC01 Hook", v2=True, v3=True, bigroom=True, clock="00:00", noteText=NOTE, move="push", fill=45, cap=[[.0, 3.4, "อย่าตอบ!"]])
shot([ln("NARR", "VIEWER", "ฮุก", "suspicious", "ถ้าเสียงเพื่อน / เรียกชื่อคุณจากในความมืด // คุณจะตอบไหม?")],
     dict(SHADE=dict(SHD(0, -24), to=[0, -15])), "corridor", sfx=[(0.0, "rumble"), (1.2, "steps")], scene="SC01 Hook", move="static", fill=30)
shot([ln("NARR", "VIEWER", "ชื่อตอน", "eerie", "ชั้นสิบสาม // กฎข้อที่สอง", sub="")], FOUR(), ALL + ":0:5:1.2", light="alarm", sfx=[(0.0, "hit"), (0.1, "glitch")],
     scene="SC01 Hook", title=["ชั้น 13 : 00:00", "EP.02 ห้ามขานรับ"], titleY=330, glitch=.6, move="pull", fill=40)
# SC02
shot([ln("MINT", "ALL", "เล่าเหตุการณ์", "fear", "มันยืน... / ห่างหนูแค่คืบเดียว // แล้วก็*หายไป*")],
     dict(MINT=P(1.2, 7.4, -.25, "scared", "nervous", "phone"), PLOY=P(-1.2, 7.0, .45, "sad")), [[0, "fit:PLOY+MINT:0:5:.7"], [2.4, "fit:MINT:-8:3:.45"]], light="office", scene="SC02 ไฟกลับมา")
shot([ln("BOSS", "ALL", "คุมสถานการณ์", "angry", "พอแล้ว! // พี่จะโทรหายาม / *เดี๋ยวนี้*"), ln("BOSS", "ALL", "ตกใจ", "shock", "ไม่มี*สัญญาณ*...")],
     dict(BOSS=dict(P(0, 7, 0, "angry", None, "phone"), exprs=[[2.85, "shock"]]), WORK=P(-3.2, 5.2, .5)), [[0, "fit:BOSS:0:4:.95"], [2.85, "fit:BOSS:0:3:.4", "snap"]], light="office", sfx=[(2.8, "sting")], scene="SC02 ไฟกลับมา")
shot([ln("MINT", "ALL", "เผยสิ่งแปลก", "suspicious", "แต่ไลฟ์หนู / ยัง*ไม่ตัด* // คนดูเป็นศูนย์ / แต่แชทยังขึ้น...")],
     dict(MINT=P(1.0, 7.4, -.1, "doubt", None, "phone"), BOSS=P(-1.4, 6.6, .4)), "fit:BOSS+MINT:0:5:.6", light="office", insert=[1.7, 4.9],
     phone=dict(view=0, name="ผู้เฝ้าดู", img="/output/ep02/live1.jpg", chat=[["ผู้เฝ้าดู", "ข้อ 2"], ["ผู้เฝ้าดู", "ข้อ 2"], ["ผู้เฝ้าดู", "อย่าตอบ"]]), sfx=[(1.7, "ding"), (2.4, "ding"), (3.0, "ding")], scene="SC02 ไฟกลับมา")
# SC03
shot([ln("NARR", "VIEWER", "เคาะประตู", "eerie", "แล้ว... // ก็มีเสียงเคาะประตู / สามครั้ง")],
     dict(BOSS=P(2.6, 6.2, .6, "shock"), WORK=P(.4, 7.2, .6, "scared")), [[0, "fit:WORK+BOSS:12:4:.7"], [1.5, "doorv", "snap"], [2.9, "fit:WORK+BOSS:12:4:.55"]],
     light="office", doorShake=[1.6, 2.02, 2.44], sfx=[(1.6, "knock")], scene="SC03 กฎข้อ 2")
shot([], dict(), "floor2", light="office", paperSlide=True, sfx=[(0.4, "paper")], mn=2.8, scene="SC03 กฎข้อ 2", fill=25, move="static")
shot([ln("WORK", "PLOY", "ห้าม", "fear", "อย่าหยิบนะพลอย...")], dict(PLOY=P(3.6, 7.0, -.35, "determined", None, "paper"), WORK=P(1.0, 7.0, .5, "scared")),
     "fit:WORK+PLOY:0:6:.7", light="office", sfx=[(0.1, "paper")], scene="SC03 กฎข้อ 2")
shot([ln("PLOY", "ALL", "อ่านกฎ", "fear", "กฎของชั้นสิบสาม / ข้อที่สอง // ถ้ามีเสียงเรียกชื่อคุณ / จากในความมืด // ห้ามขานรับ / ห้ามหันไปมอง", sub="")],
     dict(PLOY=P(0, 7.0, 0, "scared", None, "paper"), WORK=P(-2.3, 6.0, .4), BOSS=P(2.3, 6.0, -.4)), [[0, "paper:PLOY", "static"], [6.6, "fit:WORK+PLOY+BOSS:0:5:.8", "push"]],
     light="office", fill=30, note=NOTE, cap=[[6.8, 8.2, "ห้ามขานรับ"], [8.3, 10.3, "ห้ามหันไปมอง"]], sfx=[(0.1, "sting"), (6.7, "boom")], scene="SC03 กฎข้อ 2")
shot([ln("WORK", "PLOY", "ทำเป็นกล้า", "smug", "ง่ายจะตาย / แค่อย่าตอบ // ใครจะไปตอบผี"), ln("PLOY", "WORK", "เตือน", "whisper", "ไม่ง่ายหรอกต้น // ถ้าเสียงนั้น / เป็นเสียงของ*เพื่อน*เรา")],
     dict(WORK=P(-1.3, 7.0, .45, "smug"), PLOY=P(1.3, 7.0, -.45, "determined")), [[0, "fit:WORK+PLOY:0:5:.65"], [3.75, "fit:PLOY:-32:3:.5"], [7.0, "fit:WORK:32:3:.5"]], light="office", scene="SC03 กฎข้อ 2")
# SC04
shot([ln("NARR", "VIEWER", "มืด", "eerie", "แล้วไฟ... // ก็ดับอีกครั้ง")], FOUR("shock"), ALL + ":0:5:1.1", light="flicker", fill=35, sfx=[(0.0, "buzz"), (1.4, "boom")], scene="SC04 เสียงเรียก", move="handheld")
shot([ln("SHADE", "WORK", "หลอกล่อ (เสียงพลอย)", "eerie@PLOY", "ต้น... // มาช่วยฉันหน่อย", sub="(เสียงพลอย)\nต้น... มาช่วยฉันหน่อย")],
     dict(WORK=P(-1.6, 7.6, .15, "shock", ng=True), PLOY=P(1.7, 7.6, -.2, "scared", ng=True), SHADE=SHD(0, -4.0)), "fit:WORK+PLOY:0:4:.8", sfx=[(0.0, "ghost")], fill=45, scene="SC04 เสียงเรียก", keep=["SHADE"])
shot([ln("WORK", "SHADE", "เกือบตอบ", "fear", "พลอย...?"), ln("PLOY", "WORK", "ห้าม", "whisper", "ฉันอยู่*นี่* // อย่าหัน")],
     dict(WORK=P(-1.6, 7.6, .3, "scared"), PLOY=P(1.6, 7.6, -.4, "determined"), SHADE=SHD(0, -4.0)), [[0, "fit:WORK:22:3:.5"], [1.25, "fit:WORK+PLOY:0:4:1.05", "push"]], sfx=[(0.0, "heart")], fill=45, keep=["SHADE"], scene="SC04 เสียงเรียก")
shot([ln("SHADE", "BOSS", "หลอกล่อ (เสียงน้องมิ้น)", "eerie@MINT", "พี่บอสคะ... / หนูอยู่ข้างนอกแล้ว // ประตู*เปิด*แล้วค่ะ", sub="(เสียงน้องมิ้น) พี่บอสคะ...\nหนูอยู่ข้างนอกแล้ว\nประตูเปิดแล้วค่ะ")],
     dict(BOSS=P(1.5, 7.0, .2, "scared", ng=True)), [[0, "fit:BOSS:6:3:.55"], [2.9, "doorv", "push"]], sfx=[(0.1, "ghost"), (3.0, "knock")], doorShake=[3.0, 3.42, 3.84], fill=50, scene="SC04 เสียงเรียก")
shot([ln("BOSS", "MINT", "มิ้นยืนอยู่ข้างๆ", "whisper", "มิ้น... // ก็ยืนอยู่*ข้างพี่*นี่")],
     dict(BOSS=P(-.2, 7.0, .4, "shock"), MINT=P(2.7, 7.0, -.4, "scared", None, "phone")), [[0, "fit:BOSS:32:3:.5"], [1.3, "fit:BOSS+MINT:0:4:1.0", "push"]], sfx=[(1.2, "sting"), (1.6, "heart")], fill=50, scene="SC04 เสียงเรียก")
# SC05
shot([ln("SHADE", "ALL", "หลอกล่อ (เสียงบอส)", "eerie@BOSS", "ใครทำงานเสร็จแล้ว // กลับบ้านได้เลย / ได้*โบนัส*ด้วย", sub="(เสียงพี่บอส) ใครทำงานเสร็จแล้ว\nกลับบ้านได้เลย ได้โบนัสด้วย")],
     dict(SHADE=SHD(0, -18), WORK=P(-.8, 7.4, 0, "happy", ng=True)), [[0, "corridor", "push"], [2.7, "fit:WORK:4:3:.5", "push"]], sfx=[(0.0, "ghost"), (3.6, "ding")], fill=30, scene="SC05 มุกโบนัส")
shot([ln("WORK", "SHADE", "เกือบตอบเพราะโบนัส", "happy", "ครับ..."), ln("PLOY", "WORK", "ห้ามทัน", "angry", "*เงียบ!*"), ln("BOSS", "WORK", "ประชด", "whisper", "พี่ไม่เคยพูดคำว่า*โบนัส* / ด้วยเสียงนั้นหรอก")],
     dict(WORK=dict(P(-1.3, 7.2, .35, "happy"), exprs=[[.9, "shock"]]), PLOY=P(1.3, 7.2, -.5, "angry"), BOSS=P(4.2, 7.4, -.2, "doubt")), [[0, "fit:WORK+PLOY:0:4:.6"], [1.55, "fit:BOSS:-30:3:.5"]], sfx=[(.85, "whoosh")], fill=50, scene="SC05 มุกโบนัส")
# SC06
shot([ln("NARR", "VIEWER", "พัก", "calm", "ไฟติดแล้ว // ทุกคนรอด... // อีกครั้ง")], FOUR("normal"), ALL + ":0:5:1.1", light="office", sfx=[(0.0, "whoosh")], scene="SC06 นับคน", move="pull")
shot([ln("BOSS", "ALL", "นับคน", "calm", "เอ้า นับคน // หนึ่ง / สอง / สาม / สี่..."), ln("BOSS", "ALL", "นับเกิน", "shock", "ห้า...?")],
     dict(WORK=P(-3.0, 6.8, .3, "normal"), PLOY=P(-1.0, 6.0, .1, "normal"), MINT=P(3.0, 6.8, -.3, "normal", None, "phone"), BOSS=P(1.1, 6.8, -.1, "shock", ng=True), SHADE=SHD(-2.1, 2.2, .1)),
     [[0, ALL + ":0:7:1.0", "push"], [2.75, "fit:BOSS:0:3:.45", "snap"]], light="office", sfx=[(2.8, "hit")], hold=.4, keep=["SHADE"], scene="SC06 นับคน")
shot([ln("MINT", "BOSS", "เห็นในไลฟ์", "fear", "พี่บอส... // ในไลฟ์ / ข้างหลังพี่ // มีคนยืน*ยิ้ม*อยู่")], dict(MINT=P(0, 7.4, 0, "scared", None, "phone")), "fit:MINT:0:4:.5", light="office", insert=[1.6, 6.0],
     phone=dict(view=1, name="ผู้เฝ้าดู", img="/output/ep02/live2.jpg", chat=[["ผู้เฝ้าดู", "ห้าคน"], ["ผู้เฝ้าดู", "ห้าคน"], ["ผู้เฝ้าดู", "เรียกเขาสิ"]]), sfx=[(1.6, "sting"), (2.4, "heart")], hold=.2, scene="SC06 นับคน")
# SC07
BACK = dict(BOSS=P(-.6, 7.4, .1, "scared", ng=True), SHADE=SHD(1.1, 5.0, .1))
shot([ln("SHADE", "BOSS", "กับดัก", "eerie@MINT", "พี่บอส...", sub="(เสียงน้องมิ้น) พี่บอส...")], BACK, "fit:BOSS+SHADE:14:4:1.0", light="alarm", fill=30, sfx=[(0.0, "ghost")], hold=.3, keep=["SHADE"], scene="SC07 ขานรับ")
shot([ln("BOSS", "SHADE", "เผลอขานรับ", "calm", "ครับ?")], dict(BACK, BOSS=dict(P(-.6, 7.4, .1, "normal", ng=True), exprs=[[1.15, "shock"]])), "fit:BOSS+SHADE:14:3:.9", light="alarm", fill=30, hold=.9, keep=["SHADE"], scene="SC07 ขานรับ", move="static")
shot([ln("SHADE", "BOSS", "จับได้", "eerie", "ขานรับ... // *แล้ว*")], dict(SHADE=SHD(0, 7)), "fit:SHADE:0:2:.4", light="alarm", fill=25, glitch=.9, sfx=[(0.0, "hit"), (0.1, "glitch")], hold=.4, scene="SC07 ขานรับ")
# SC08
G3 = dict(WORK=P(-2.9, 7.4, .5, "shock"), PLOY=P(-1.0, 6.6, .5, "shock"), MINT=P(2.9, 7.4, -.6, "shock", None, "phone"))
shot([ln("WORK", "BOSS", "พี่บอสหายไป", "fear", "พี่บอส... // หายไปแล้ว")], G3, "fit:WORK+PLOY+MINT:0:6:1.1", light="office", sfx=[(0.0, "whoosh")], hold=.4, scene="SC08 ปิดท้าย")
shot([ln("SHADE", "WORK", "เสียงพี่บอสมาจากทางเดิน", "eerie@BOSS", "ต้น... // กลับมาทำโอทีต่อสิ", sub="(เสียงพี่บอส)\nต้น... กลับมาทำโอทีต่อสิ")],
     dict(WORK=P(-1.0, 8.0, .1, "scared", ng=True), SHADE=SHD(1.6, -.6, -.1)), [[0, "fit:WORK:4:3:.7", "push"], [1.9, "fit:SHADE:-4:0:.5", "push"]], sfx=[(0.0, "ghost"), (2.0, "boom")], fill=35, hold=.4, scene="SC08 ปิดท้าย", keep=["SHADE"])
shot([ln("NARR", "VIEWER", "ชวนคอมเมนต์ + ติดตาม", "calm", "ถ้าเป็นคุณ / จะตอบ / หรือเงียบ? // คอมเมนต์เลย / แล้วกดติดตาม / รอกฎข้อที่สาม", sub="ถ้าเป็นคุณ จะตอบ หรือ เงียบ?\nคอมเมนต์เลย 👇\nกดติดตาม รอกฎข้อที่ 3")],
     G3, "fit:WORK+PLOY+MINT:0:6:1.1", light="alarm", fill=40, end=["EP.03", "กฎข้อที่ 3", "เร็วๆ นี้"], hold=1.2, scene="SC08 ปิดท้าย", move="pull")


def write_md(path):
    rows = ["# EP02 — ชั้น 13 : 00:00 ห้ามขานรับ (อ่านง่าย)\n",
            "เครื่องหมาย: `/` = หยุดสั้น · `//` = หยุดยาว · `*คำ*` = เน้นคำ · อารมณ์ = 1 ใน 12 แบบของ voice_director\n"]
    scene = None
    for i, S in enumerate(SHOTS):
        if S["scene"] != scene:
            scene = S["scene"]; rows.append(f"\n## {scene}\n")
        cam = S["v"].get("cam", ""); light = S["v"].get("light", "")
        rows.append(f"**ช็อต {i + 1}** · กล้อง `{cam}` · การเคลื่อน `{S['v'].get('move', '')}`" + (f" · แสง `{light}`" if light else ""))
        if not S["L3"]:
            rows.append("- (ไม่มีบทพูด) แอ็กชัน: พลอยก้มเก็บกระดาษ\n"); continue
        for L in S["L3"]:
            rows.append(f"- **{NAMES.get(L['spk'], L['spk'])}** → {NAMES.get(L['to'], L['to'])} · อารมณ์ **{L['emo']}** · จุดประสงค์: {L['intent']}")
            rows.append(f"  - พูด: \"{L['say']}\"")
            if L["body"]:
                rows.append(f"  - ตัว: {L['body']} · หัว: {L['head']} · ตา: {L['eyes']} · มือ: {L['hands']}")
                rows.append(f"  - ปฏิกิริยาคนฟัง: {L['react']}")
            else:
                rows.append("  - ตัว/หัว/ตา/มือ: — (เสียงบรรยาย ไม่อยู่ในภาพ) · ปฏิกิริยา: ภาพในช็อตเล่าแทน")
        rows.append("")
    open(path, "w").write("\n".join(rows))


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(HERE), "studio", "CrazyCut_AI_Video_Studio", "25_REBUILD_V3", "script_ep02v2.md")
    write_md(out); print(out, len(SHOTS), "ช็อต", sum(len(S["L3"]) for S in SHOTS), "บรรทัด")
