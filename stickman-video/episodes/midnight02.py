"""ชั้น 13 : 00:00 EP.02 ห้ามขานรับ (กฎข้อที่ 2) — ต่อจาก EP.01 v4 ด้วยระบบเดียวกัน (motion3 + voice_director)
ใหม่จาก EP01: เสียงเลียนแบบ (ผู้ไร้หน้าพูดด้วยเสียงเพื่อน: อารมณ์ "eerie@PLOY"), มุกตลกกลางเรื่อง, ประตูถูกเคาะ (สั่น + เสียง knock),
ตอนจบหักมุมแบบมีคน "ขานรับ" จริง, คำถามท้ายคลิปให้คนดูตอบ

    python3 lift/make_lift.py midnight02 episodes/midnight02.py
    python3 episodes/midnight02.py          # บทอ่านง่าย 25_REBUILD_V3/script_ep02.md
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
NOTE = ["กฎของชั้น 13", "ข้อที่ 2", "ถ้ามีเสียงเรียกชื่อคุณ", "จากในความมืด", "ห้ามขานรับ ห้ามหันไปมอง"]
OFFICE = dict(WORK={"x": -2.7, "z": 6.8, "ry": .12, "pose": "stand", "expr": "scared", "hide": False, "hold": None},
              PLOY={"x": -.9, "z": 7.7, "ry": 0, "pose": "stand", "expr": "scared", "hide": False, "hold": None},
              BOSS={"x": 1.1, "z": 6.4, "ry": -.1, "pose": "stand", "expr": "scared", "hide": False, "hold": None},
              MINT={"x": 2.9, "z": 7.5, "ry": -.15, "pose": "stand", "expr": "scared", "hide": False, "hold": "phone"},
              SHADE={"x": 0, "z": -60, "ry": 0, "pose": "stand", "expr": "normal", "hide": True})
TP = dict(PLOY={"x": -.8, "z": 7.0, "ry": -.55}, WORK={"x": -2.9, "z": 7.0, "ry": .55})      # ต้น-พลอย หันเข้าหากัน 3/4
BM = dict(BOSS={"x": 1.3, "z": 7.0, "ry": .55}, MINT={"x": 3.1, "z": 7.0, "ry": -.55})       # บอส-มิ้น หันเข้าหากัน 3/4

# ───────── SC01 HOOK + ทวนตอนที่แล้ว ─────────
sh([ln("NARR", "VIEWER", "ฮุก: ดึงคนดูให้หยุดเลื่อน", "suspicious",
       "ถ้ามีคนเรียกชื่อคุณ / จากในความมืด // ด้วยเสียงของ*เพื่อน*คุณ // คุณจะตอบไหม?",
       sub="ถ้ามีคนเรียกชื่อคุณ\nจากในความมืด ด้วยเสียงเพื่อนคุณ\nคุณจะตอบไหม?")],
   dict(v2=True, v3=True, noteText=NOTE, cam="corridor", move="dolly", light="red", clock="00:00", fade="in", ch=OFFICE),
   sfx=[(0.0, "rumble"), (2.2, "heart")], mn=5.0, scene="SC01 Hook")
sh([ln("NARR", "VIEWER", "บอกชื่อตอน", "eerie", "ชั้นสิบสาม // กฎข้อที่สอง", sub="")],
   dict(cam="wide", move="crane", light="red", title=["ชั้น 13 : 00:00", "EP.02 ห้ามขานรับ"], titleY=330, glitch=.6,
        ch=dict(WORK={"mo": "nervous"}, BOSS={"mo": "scared"}, MINT={"mo": "nervous"}, PLOY={"mo": "idle"})), sfx=[(0.0, "hit"), (0.1, "glitch")], hold=.8, scene="SC01 Hook")
sh([ln("NARR", "VIEWER", "ทวนตอนที่แล้ว", "eerie", "ตอนที่แล้ว / ผู้ไร้หน้าพูดกับน้องมิ้นว่า... // เจอแล้ว")],
   dict(cam="fit:SHADE:0:2:.45", move="push", light="red", glitch=.5, ch=dict(SHADE={"hide": False, "x": 3.6, "z": 5.6, "ry": .2, "expr": "smile"}, MINT={"mo": "shocked", "expr": "shock", "hold": None})),
   sfx=[(0.2, "ghost")], hold=.4, scene="SC01 Hook")

# ───────── SC02 ไฟกลับมา ─────────
sh([ln("MINT", "ALL", "เล่าว่าเกิดอะไรขึ้น (ตัวสั่น)", "fear", "มันยืน... / ห่างหนูแค่คืบเดียว // แล้วก็*หายไป*",
       body="ห่อตัว กอดมือถือ", head="ก้มต่ำ", eyes="มองพื้น", hands="กอดมือถือแน่น", react="พลอยเดินเข้ามาลูบหลัง")],
   dict(cam="fit:MINT+PLOY:-10:6:.7", move="push", light="office", fill=20,
        ch=dict(SHADE={"hide": True, "z": -60}, MINT={"ry": -.5, "mo": "scared", "expr": "scared", "hold": "phone"}, PLOY={"x": 4.4, "z": 7.3, "ry": -.7, "mo": "sad", "expr": "sad"})),
   sfx=[(0.0, "whoosh")], scene="SC02 ไฟกลับมา")
sh([ln("BOSS", "ALL", "พยายามคุมสถานการณ์", "angry", "พอแล้ว! // พี่จะโทรหายาม / *เดี๋ยวนี้*",
       body="ยืดตัวตรง", head="ก้มมองมือถือตัวเอง", eyes="จ้องจอ", hands="กดโทรศัพท์รัวๆ", react="ต้นชะเง้อมาดู"),
    ln("BOSS", "ALL", "ตกใจ ไม่มีสัญญาณ", "shock", "ไม่มี*สัญญาณ*...",
       body="ตัวแข็ง", head="เงยหน้าช้าๆ", eyes="เบิกกว้าง", hands="มือถือตกลงข้างตัว", react="ทุกคนเงียบ")],
   dict(cam="fit:BOSS:-8:4:.6", move="static", ch=dict(BOSS={"mo": [[0, "angry"], [2.6, "shocked"]], "expr": "angry"}, PLOY={"x": -.9, "z": 7.7, "ry": 0, "mo": "idle"}, MINT={"x": 2.9, "z": 7.5, "ry": -.15})), sfx=[(2.8, "sting")], scene="SC02 ไฟกลับมา")
sh([ln("MINT", "ALL", "เผยสิ่งแปลก (ปูกฎข้อ 2)", "suspicious", "แต่ไลฟ์หนู / ยัง*ไม่ตัด* // คนดูเป็นศูนย์ / แต่แชทยังขึ้น...",
       body="ยื่นมือถือให้ทุกคนดู", head="เอียงหัว", eyes="จ้องจอ", hands="หันจอออก", react="บอสกับต้นชะโงกมาดู")],
   dict(cam="fit:MINT:-12:6:.6", move="push", insert=[1.6, 3.8], phone=dict(view=0, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "ข้อ 2"], ["ผู้เฝ้าดู", "ข้อ 2"], ["ผู้เฝ้าดู", "อย่าตอบ"]]),
        ch=dict(MINT={"x": 2.9, "z": 7.5, "ry": -.15, "mo": "confused", "expr": "doubt", "hold": "phone"}, PLOY={"x": -.9, "z": 7.7, "ry": 0, "mo": "idle", "expr": "scared"}, BOSS={"mo": "nervous", "expr": "scared"})),
   sfx=[(0.6, "ding"), (1.4, "ding"), (2.2, "ding")], scene="SC02 ไฟกลับมา")

# ───────── SC03 กระดาษแผ่นที่สอง ─────────
sh([ln("NARR", "VIEWER", "เผยกระดาษแผ่นที่สอง", "eerie", "แล้ว... // ก็มีเสียงเคาะประตู / สามครั้ง")],
   dict(cam="fit:BOSS:-55:8:1.05", move="push", fill=20, doorShake=[1.6, 2.02, 2.44], phone=None,
        ch=dict(BOSS={"x": 6.4, "z": 6.0, "ry": 1.2, "mo": "scared", "expr": "scared"}, WORK={"x": 3.6, "z": 8.6, "ry": 1.0, "mo": "nervous", "expr": "scared"})),
   sfx=[(1.6, "knock")], hold=.6, scene="SC03 กฎข้อ 2")
sh([], dict(cam="floor", move="dolly", paperSlide=True, fill=18, ch=dict(BOSS={"x": 6.2, "z": 3.9, "ry": .9}, PLOY={"x": 7.9, "z": 4.6, "ry": .2}, WORK={"x": 5.2, "z": 6.6})),
   sfx=[(0.8, "paper")], mn=3.2, scene="SC03 กฎข้อ 2")
sh([ln("WORK", "PLOY", "กลัว ไม่อยากให้หยิบ", "fear", "อย่าหยิบนะพลอย...",
       body="ถอยหลัง", head="ส่ายหัว", eyes="มองกระดาษ", hands="ยกมือห้าม", react="พลอยไม่สนใจ ก้มเก็บ")],
   dict(cam="fit:PLOY+WORK:-20:12:1.2", move="static", paperSlide="rest", pickAt=1.15, fill=25,
        ch=dict(PLOY={"x": 8.1, "z": 5.7, "ry": .15, "mo": "pickup", "expr": "determined"}, BOSS={"mo": "nervous"})), sfx=[(0.9, "paper")], mn=2.6, scene="SC03 กฎข้อ 2")
sh([ln("PLOY", "ALL", "อ่านกฎข้อ 2 (เสียงสั่น)", "fear", "กฎของชั้นสิบสาม / ข้อที่สอง // ถ้ามีเสียงเรียกชื่อคุณ / จากในความมืด // ห้ามขานรับ / ห้ามหันไปมอง",
       body="ยืนนิ่ง", head="ก้มอ่าน", eyes="ไล่อ่านทีละบรรทัด", hands="ถือกระดาษสองมือ", react="ทุกคนเงียบ", sub="")],
   dict(cam="paper:PLOY", move="static", fill=40, note=NOTE, ch=dict(PLOY={"mo": None, "pose": "stand", "hold": "paper", "expr": "scared", "ry": -.6})), sfx=[(0.2, "sting")], scene="SC03 กฎข้อ 2")
sh([ln("WORK", "PLOY", "ทำเป็นกล้า (ประชด)", "smug", "ง่ายจะตาย / แค่อย่าตอบ // ใครจะไปตอบผี",
       body="ยืดอก", head="เชิดหน้า", eyes="มองพลอย", hands="กอดอก", react="พลอยส่ายหัว"),
    ln("PLOY", "WORK", "เตือนจุดน่ากลัวจริง", "whisper", "ไม่ง่ายหรอกต้น // ถ้าเสียงนั้น / เป็นเสียงของ*เพื่อน*เรา",
       body="ยื่นหน้าเข้าหาต้น", head="นิ่ง", eyes="จ้องต้น", hands="กำกระดาษ", react="ต้นหยุดยิ้ม กลืนน้ำลาย")],
   dict(cam="fit:PLOY+WORK:0:6:.55", move="arc", note=None,
        ch=dict(PLOY=dict(TP["PLOY"], hold=None, mo="suspicious", expr="determined"), WORK=dict(TP["WORK"], mo=[[0, "idle"], [3.0, "nervous"]], expr="smug"),
                BOSS={"x": 1.1, "z": 6.4, "ry": -.1}, MINT={"x": 2.9, "z": 7.5, "ry": -.15})), scene="SC03 กฎข้อ 2")

# ───────── SC04 เสียงเรียก ─────────
sh([ln("NARR", "VIEWER", "ความมืดกลับมา", "eerie", "แล้วไฟ... // ก็ดับอีกครั้ง")],
   dict(cam="corridor", move="dolly", light="shadow", ch=dict(SHADE={"hide": False, "x": 0, "z": -30, "ry": 0}, WORK={"expr": "scared"})), sfx=[(0.0, "buzz"), (0.5, "boom"), (1.2, "heart")], hold=.8, mn=3.6, scene="SC04 เสียงเรียก")
sh([ln("SHADE", "WORK", "หลอกล่อ (เสียงพลอย)", "eerie@PLOY", "ต้น... // มาช่วยฉันหน่อย",
       body="ยืนในความมืด", head="เอียง", eyes="(ไม่มีหน้า)", hands="ห้อย", react="ต้นสะดุ้ง หัวเริ่มหัน", sub="(เสียงพลอย) ต้น... มาช่วยฉันหน่อย")],
   dict(cam="behind", move="push", light="shadow", ch=dict(SHADE={"z": -18})), sfx=[(0.0, "ghost")], hold=.4, scene="SC04 เสียงเรียก")
sh([ln("WORK", "SHADE", "เกือบตอบ", "fear", "พลอย...?",
       body="ไหล่เริ่มหมุน", head="หันช้าๆ", eyes="เหลือบไปทางเสียง", hands="สั่น", react="พลอยตัวจริงคว้าแขนต้น"),
    ln("PLOY", "WORK", "ห้ามต้น (ตัวจริงอยู่ข้างๆ)", "whisper", "ฉันอยู่*นี่* // อย่าหัน",
       body="จับแขนต้นแน่น", head="ส่ายหัวเร็ว", eyes="จ้องต้น", hands="จับแขน", react="ต้นแข็งทื่อ หลับตาปี๋")],
   dict(cam="fit:PLOY+WORK:0:6:.55", move="handheld", light="shadow", fill=120,
        ch=dict(WORK=dict(TP["WORK"], mo=[[0, "nervous"], [1.2, "scared"]], expr="scared"), PLOY=dict(TP["PLOY"], mo=[[0, "idle"], [1.0, "point"]], expr="determined"))),
   sfx=[(0.0, "heart")], scene="SC04 เสียงเรียก")
sh([ln("SHADE", "BOSS", "หลอกล่อ (เสียงน้องมิ้น)", "eerie@MINT", "พี่บอสคะ... / หนูอยู่ข้างนอกแล้ว // ประตู*เปิด*แล้วค่ะ",
       body="ยืนหน้าประตู", head="เอียง", eyes="(ไม่มีหน้า)", hands="ห้อย", react="บอสหันไปทางประตู", sub="(เสียงน้องมิ้น)\nพี่บอสคะ... หนูอยู่ข้างนอกแล้ว\nประตูเปิดแล้วค่ะ")],
   dict(cam="fit:BOSS:-55:8:1.05", move="push", light="shadow", fill=60, doorShake=[.2, .6],
        ch=dict(BOSS={"x": 7.0, "z": 6.6, "ry": 1.1, "mo": "nervous", "expr": "scared"}, SHADE={"hide": True})), sfx=[(0.1, "knock"), (0.4, "ghost")], scene="SC04 เสียงเรียก")
sh([ln("BOSS", "MINT", "งง เพราะมิ้นอยู่ข้างตัว", "whisper", "มิ้น... // ก็ยืนอยู่*ข้างพี่*นี่",
       body="ค่อยๆ หันมาหามิ้น", head="หันช้า", eyes="เบิกกว้าง", hands="ชี้มิ้นสั่นๆ", react="มิ้นพยักหน้ารัวๆ ปิดปากตัวเอง")],
   dict(cam="fit:BOSS+MINT:-20:6:.7", move="push", light="shadow", fill=70,
        ch=dict(BOSS={"x": 6.6, "z": 6.6, "ry": .55, "mo": [[0, "scared"], [1.2, "point"]], "expr": "shock"}, MINT={"x": 8.4, "z": 6.9, "ry": -.55, "mo": "nervous", "expr": "scared", "hold": "phone"})),
   sfx=[(0.0, "heart")], scene="SC04 เสียงเรียก")

# ───────── SC05 มุกตลก: เสียงหัวหน้าใหญ่ ─────────
sh([ln("SHADE", "ALL", "หลอกล่อด้วยของที่ทุกคนอยากได้ (เสียงบอส)", "eerie@BOSS", "ใครทำงานเสร็จแล้ว // กลับบ้านได้เลย / ได้*โบนัส*ด้วย",
       body="-", head="-", eyes="-", hands="-", react="ต้นตาเป็นประกาย", sub="(เสียงพี่บอส)\nใครทำงานเสร็จแล้ว กลับบ้านได้เลย\nได้โบนัสด้วย")],
   dict(cam="corridor", move="push", light="shadow", ch=dict(SHADE={"hide": False, "x": 0, "z": -14})), sfx=[(0.0, "ghost")], hold=.3, scene="SC05 มุกโบนัส")
sh([ln("WORK", "SHADE", "เกือบตอบเพราะโบนัส (มุก)", "happy", "ครับ...",
       body="ยกมือขึ้นครึ่งทาง", head="เงยหน้ายิ้ม", eyes="เป็นประกาย", hands="ยกมือขานรับ", react="พลอยตบปากต้นทันที"),
    ln("PLOY", "WORK", "ปิดปากต้นทัน", "angry", "*เงียบ!*",
       body="ปิดปากต้น", head="หันขวับ", eyes="ดุ", hands="ปิดปากต้น", react="ต้นพยักหน้ารัวๆ"),
    ln("BOSS", "WORK", "ประชดเบาๆ (คลายเครียด)", "whisper", "พี่ไม่เคยพูดคำว่า*โบนัส* / ด้วยเสียงนั้นหรอก",
       body="ส่ายหัว", head="ส่ายหัว", eyes="มองบน", hands="กุมขมับ", react="ต้นทำหน้าเจื่อน")],
   dict(cam=ALL + ":0:7", move="handheld", light="flicker", fill=120,
        ch=dict(SHADE={"hide": True, "z": -60}, WORK=dict(TP["WORK"], mo=[[0, "happy"], [1.0, "shocked"]], expr="happy"), PLOY=dict(TP["PLOY"], mo=[[0, "idle"], [.9, "angry"]], expr="angry"),
                BOSS={"x": 1.1, "z": 6.6, "ry": -.4, "mo": "sad", "expr": "doubt"}, MINT={"x": 2.9, "z": 7.4, "ry": -.4, "mo": "nervous", "hold": "phone"})),
   sfx=[(1.1, "whoosh")], scene="SC05 มุกโบนัส")

# ───────── SC06 ไฟติด... แล้วนับคน ─────────
sh([ln("NARR", "VIEWER", "พักความตึง", "calm", "ไฟติดแล้ว // ทุกคนรอด... // อีกครั้ง")],
   dict(cam=ALL + ":6:6", move="pull", light="office", fill=0,
        ch=dict(WORK={"mo": "sad", "expr": "sad"}, PLOY={"mo": "idle", "expr": "normal"}, BOSS={"mo": "idle", "expr": "normal"}, MINT={"mo": "idle", "expr": "normal"})), sfx=[(0.0, "whoosh")], scene="SC06 นับคน")
sh([ln("BOSS", "ALL", "เช็กว่าครบไหม (หัวหน้าทำหน้าที่)", "calm", "เอ้า นับคน // หนึ่ง / สอง / สาม / สี่...",
       body="ชี้นับทีละคน", head="หันตามนิ้ว", eyes="ไล่มอง", hands="ชี้นับ", react="ทุกคนยกมือตาม"),
    ln("BOSS", "ALL", "นับเกิน", "shock", "ห้า...?",
       body="หยุดนิ่ง", head="ค้าง", eyes="เบิกกว้าง", hands="นิ้วค้างกลางอากาศ", react="ทุกคนหันขวับมาที่บอส")],
   dict(cam="fit:BOSS:-8:4:.6", move="push", ch=dict(BOSS={"mo": [[0, "point"], [3.2, "shocked"]], "expr": "normal"})), sfx=[(3.6, "hit")], hold=.5, scene="SC06 นับคน")
sh([ln("MINT", "BOSS", "เห็นในไลฟ์ (หักมุม)", "fear", "พี่บอส... // ในไลฟ์ / ข้างหลังพี่ // มีคนยืน*ยิ้ม*อยู่",
       body="ตัวแข็ง", head="ไม่กล้าเงย", eyes="จ้องจอ", hands="มือถือสั่น", react="บอสตัวแข็ง ไม่กล้าหัน")],
   dict(cam="fit:MINT:-12:6:.6", move="push", insert=[1.2, 3.2], phone=dict(view=1, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "ห้าคน"], ["ผู้เฝ้าดู", "ห้าคน"], ["ผู้เฝ้าดู", "เรียกเขาสิ"]]),
        ch=dict(MINT={"mo": "nervous", "expr": "scared", "hold": "phone"})), sfx=[(0.3, "ding"), (1.0, "heart")], hold=.4, scene="SC06 นับคน")
sh([ln("SHADE", "BOSS", "เรียกชื่อ (เสียงน้องมิ้น) — กับดักสุดท้าย", "eerie@MINT", "พี่บอส...",
       body="ยืนชิดหลังบอส", head="ก้มมาข้างหูบอส", eyes="(ไม่มีหน้า ยิ้ม)", hands="ห้อย", react="-", sub="(เสียงน้องมิ้น) พี่บอส...")],
   dict(cam="fit:BOSS+SHADE:-25:5:.75", move="push", light="red", fill=50, keep=["SHADE"], phone=None,
        ch=dict(BOSS={"mo": "scared", "expr": "scared"}, SHADE={"hide": False, "x": 2.5, "z": 5.5, "ry": -.35, "expr": "smile"})), sfx=[(0.0, "ghost")], hold=.3, scene="SC07 ขานรับ")
sh([ln("BOSS", "SHADE", "ขานรับโดยไม่รู้ตัว (ความผิดพลาด)", "calm", "ครับ?",
       body="ตัวผ่อน", head="หันไปทางเสียงเล็กน้อย", eyes="ปกติ ไม่ทันคิด", hands="ปล่อยข้างตัว", react="ทุกคนอ้าปากค้าง")],
   dict(cam="fit:BOSS+SHADE:-25:5:.75", move="static", light="red", fill=50, keep=["SHADE"], ch=dict(BOSS={"mo": "look", "expr": "normal"})), hold=.6, mn=2.2, scene="SC07 ขานรับ")
sh([ln("SHADE", "BOSS", "จับได้", "eerie", "ขานรับ... // *แล้ว*",
       body="ยื่นหน้าเข้าหาบอส", head="เอียงหัว", eyes="(ไม่มีหน้า ยิ้มกว้าง)", hands="ห้อย", react="บอสตาเบิกกว้าง")],
   dict(cam="fit:SHADE:0:2:.45", move="push", light="red", glitch=.9, ch=dict(SHADE={"x": 2.5, "z": 5.5, "ry": -.35, "expr": "smile"})),
   sfx=[(0.0, "hit"), (0.1, "glitch")], hold=1.0, scene="SC07 ขานรับ")
sh([ln("NARR", "VIEWER", "ปูตอนต่อไป", "eerie", "คืนนี้ / มีคนหนึ่ง*ขานรับ*ไปแล้ว // แล้วกฎข้อที่สาม / จะเอาใครไปอีก?",
       sub="คืนนี้ มีคนหนึ่งขานรับไปแล้ว...\nแล้วกฎข้อที่ 3 จะเอาใครไปอีก?")],
   dict(cam="corridor", move="pull", light="red", glitch=0, ch=dict(SHADE={"hide": True, "z": -60}, BOSS={"hide": True})), sfx=[(0.0, "rumble")], scene="SC08 ปิดท้าย")
sh([ln("NARR", "VIEWER", "ชวนคอมเมนต์ + ติดตาม", "calm", "ถ้ามีเสียงเพื่อน / เรียกชื่อคุณในความมืด // คุณจะตอบ / หรือเงียบ? // คอมเมนต์เลย / แล้วกดติดตาม / รอกฎข้อที่สาม",
       sub="ถ้าเสียงเพื่อนเรียกชื่อคุณในความมืด...\nตอบ หรือ เงียบ? คอมเมนต์เลย 👇\nกดติดตาม รอกฎข้อที่ 3")],
   dict(cam="wide", move="pull", light="red", end=["EP.03", "กฎข้อที่ 3", "เร็วๆ นี้"]), hold=1.4, scene="SC08 ปิดท้าย")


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
    out = os.path.join(os.path.dirname(HERE), "studio", "CrazyCut_AI_Video_Studio", "25_REBUILD_V3", "script_ep02.md")
    write_md(out); print(out, len(SHOTS), "ช็อต", sum(len(S["L3"]) for S in SHOTS), "บรรทัด")
