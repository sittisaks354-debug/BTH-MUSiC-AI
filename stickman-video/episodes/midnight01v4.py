"""ชั้น 13 : 00:00 EP.01 v4 — ปรับจาก v3 หลังตรวจทุกช็อต
แผน: studio/CrazyCut_AI_Video_Studio/25_REBUILD_V3/MASTER_PRODUCTION_BLUEPRINT.md
คงไว้: แก่นเรื่อง (ติดชั้น 13 ตอนเที่ยงคืน), ตัวละคร 4+1, กฎข้อ 1, ตอนจบหักมุม (ผู้ไร้หน้าในไลฟ์ "เจอแล้ว")
ใหม่:  บทพูดแบบคนคุยกันจริง + กำกับการแสดงทุกบรรทัด 11 ช่อง, เสียงพากย์ผ่าน studio/system/voice_director.py
       (แบ่งวลีด้วย "/" "//", เน้นคำ *คำ*, 12 อารมณ์), ข้อมูลการแสดง (ตัว/หัว/ตา/มือ/ปฏิกิริยา) อยู่ใน v["act"] ให้ motion3 ใช้

    python3 lift/make_lift.py midnight01v4 episodes/midnight01v4.py      # เสียง + timeline
    python3 episodes/midnight01v4.py                                     # เขียนบทอ่านง่าย script_v3.md
v1/v2 เก็บไว้ไม่แก้
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location("m1", os.path.join(HERE, "midnight01.py"))
_m1 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m1)
SPEED = 1.0
SHOTS = []
NAMES = dict(NARR="ผู้บรรยาย", WORK="ต้น", BOSS="พี่บอส", PLOY="พลอย", MINT="น้องมิ้น", SHADE="ผู้ไร้หน้า", ALL="ทุกคน", VIEWER="คนดู")


def setup(O):
    _m1.setup(O)                                    # SFX / ดนตรี / เสียงประจำตัวชุดเดิม
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "studio", "system"))
    import numpy as np
    import voice_director as VD
    SR = O.SR

    def voice(spk, say):                            # "[อารมณ์]ข้อความ/มีจุดหยุด" -> เสียงที่แสดงแล้ว
        m = re.match(r"\[(\w+)\](.*)", say, re.S)
        emo, txt = (m.group(1), m.group(2)) if m else ("calm", say)
        a = VD.act(spk, txt, emo)
        n = int(len(a) * SR / VD.SR)
        return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
    O.neural_voice.voice = voice                     # build() เรียก neural_voice.install() -> M.voice = voice ตัวนี้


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
    v = dict(v or {}); v["act"] = [{k: L[k] for k in ("spk", "to", "emo", "body", "head", "eyes", "hands", "react")} for L in lines]
    SHOTS.append(dict(name=f"s{len(SHOTS)}", min=mn, lead=0.3, hold=hold, scene=scene, L3=lines,
                      lines=[(L["spk"], f"[{L['emo']}]{L['say']}", L["sub"], None, None) for L in lines], sfx=list(sfx), v=v))


ALL = "fit:WORK+PLOY+BOSS+MINT"
NOTE = ["กฎของชั้น 13", "ข้อที่ 1", "ถ้าไฟกะพริบ", "ห้ามขยับ ห้ามส่งเสียง", "จนกว่าไฟจะติด"]
OFFICE = dict(WORK={"x": -2.7, "z": 6.8, "ry": .12, "pose": "stand", "expr": "normal", "hide": False, "hold": None},
              PLOY={"x": -.9, "z": 7.7, "ry": 0, "pose": "stand", "expr": "normal", "hide": False, "hold": None},
              BOSS={"x": 1.1, "z": 6.4, "ry": -.1, "pose": "stand", "expr": "smug", "hide": False, "hold": None},
              MINT={"x": 2.9, "z": 7.5, "ry": -.15, "pose": "stand", "expr": "happy", "hide": False, "hold": "phone"},
              SHADE={"x": 0, "z": -60, "ry": 0, "pose": "stand", "expr": "normal", "hide": True})

# ───────── SC01 HOOK ─────────
sh([ln("NARR", "VIEWER", "ดึงคนดูให้หยุดเลื่อน", "suspicious",
       "ถ้าคืนนี้ / นาฬิกาหยุดเดินที่เที่ยงคืน // *ตลอดไป* // คุณจะรอดไหม?",
       sub="ถ้าคืนนี้ นาฬิกาหยุดเดินที่เที่ยงคืน\nตลอดไป... คุณจะรอดไหม?")],
   dict(v2=True, v3=True, noteText=NOTE, cam="clock2", move="dolly", light="office", clock="23:58", fade="in", ch=OFFICE),
   sfx=[(0.0, "tick"), (1.0, "tick"), (2.0, "tick"), (3.0, "tick"), (4.0, "tick")], mn=4.6, scene="SC01 Hook")
sh([ln("NARR", "VIEWER", "บอกชื่อเรื่อง", "eerie", "ชั้นสิบสาม // เที่ยงคืนตรง", sub="")],
   dict(cam="wide", move="crane", title=["ชั้น 13 : 00:00", "EP.01 เที่ยงคืนตรง"], titleY=330, glitch=.6,
        ch=dict(BOSS={"mo": "gesture"}, WORK={"mo": "nervous"}, MINT={"mo": "smiling"})), sfx=[(0.0, "hit"), (0.1, "glitch")], hold=.8, scene="SC01 Hook")

# ───────── SC02 โอทีคืนวันศุกร์ ─────────
sh([ln("BOSS", "ALL", "กดดันให้ทุกคนอยู่ต่อ", "smug", "ใครกลับก่อนเที่ยงคืน / *ไม่ได้*โบนัสนะ",
       body="ยืนอกผาย ถ่ายน้ำหนักไปขาหลัง", head="เชิดหน้าเล็กน้อย", eyes="กวาดมองทุกคน", hands="ชี้นิ้วไล่ทีละคน",
       react="ต้นหลบตา พลอยกลอกตา มิ้นยิ้มแห้ง")],
   dict(cam="fit:BOSS:-6:-6:.6", move="tilt", ch=dict(BOSS={"mo": [[0, "idle"], [.4, "point"]], "expr": "smug"})), mn=3.2, scene="SC02 โอที")
sh([ln("MINT", "VIEWER", "เปิดไลฟ์ (ปูเรื่องผู้เฝ้าดู)", "happy", "เดี๋ยวหนูไลฟ์ก่อนนะคะ / โอทีคืนวันศุกร์ // ใครยังไม่นอน / ยกมือ!",
       body="เด้งตัวเล็กน้อย", head="เอียงหัวเข้ากล้องมือถือ", eyes="มองจอมือถือ", hands="ยกมือถือ อีกมือโบก",
       react="บอสส่ายหัว")],
   dict(cam="fit:MINT:-12:6:.6", move="handheld", phone=dict(view=0, name="", chat=[]),
        ch=dict(MINT={"mo": "smiling", "expr": "happy", "hold": "phone"})), sfx=[(0.3, "ding")], scene="SC02 โอที")
sh([ln("WORK", "BOSS", "ขอกลับบ้าน (กลัวข่าวลือ)", "fear", "พี่บอสครับ / จะเที่ยงคืนแล้วนะ // ชั้นนี้เขา*ลือ*กันว่า...",
       body="ถอยครึ่งก้าว ไหล่ห่อ", head="เหลือบมองนาฬิกาแล้วกลับมาที่บอส", eyes="หลบตา", hands="ถูมือ",
       react="บอสเลิกคิ้ว หันมามอง")],
   dict(cam="fit:WORK:30:4:.45", move="static", ch=dict(WORK={"mo": [[0, "nervous"], [2.4, "look"]], "expr": "scared"})), scene="SC02 โอที")
sh([ln("PLOY", "WORK", "แซวให้ต้นเลิกกลัว", "suspicious", "ลืออะไรอีกล่ะ / ลิฟต์ขึ้นมาเองเหรอ?",
       body="กอดอก พิงโต๊ะ", head="เอียงหัว", eyes="มองต้นแบบขำๆ", hands="กอดอก", react="ต้นหันมาหาพลอย"),
    ln("WORK", "PLOY", "เตือนจริงจัง", "fear", "ไม่ใช่... / ถ้านาฬิกาตีเที่ยงคืน / ตอนเรายังอยู่ชั้นนี้ // เราจะออกไป*ไม่ได้*อีกเลย",
       body="โน้มตัวเข้าหาพลอย", head="ส่ายหัวช้าๆ", eyes="จ้องพลอย", hands="กางมือ", react="พลอยหยุดยิ้ม")],
   dict(cam="fit:PLOY+WORK:0:6:.55", move="arc",
        ch=dict(PLOY={"x": -.8, "z": 7.0, "mo": "suspicious", "ry": -.55, "expr": "doubt"}, WORK={"x": -2.9, "z": 7.0, "mo": [[0, "idle"], [2.2, "gesture"]], "ry": .55, "expr": "scared"})), scene="SC02 โอที")   # ยืนแนวเดียวกัน หันเข้าหากัน 3/4 (ไม่หันหลังให้กล้อง)
sh([ln("BOSS", "ALL", "ปัดเรื่องผี", "smug", "เรื่องผีอีกแล้ว / ทำงานไป!",
       body="โบกมือไล่", head="ส่ายหัว", eyes="หลับตาแป๊บหนึ่ง", hands="โบกมือ", react="ต้นก้มหน้า")],
   dict(cam=ALL + ":-10:8", move="pan", ch=dict(BOSS={"mo": "gesture", "expr": "smug"}, WORK={"mo": "sad", "expr": "sad"}, PLOY={"mo": "idle"}, MINT={"mo": "smiling"})), mn=2.6, scene="SC02 โอที")
sh([ln("MINT", "ALL", "สังเกตความแปลก (ปูหักมุม)", "suspicious", "เอ๊ะ... / มีคนดูแล้วหนึ่งคน // ชื่อ... *ผู้เฝ้าดู*?",
       body="นิ่ง", head="เอียงหัวเข้าหาจอ", eyes="หรี่ตามองจอ", hands="ซูมจอด้วยนิ้ว", react="พลอยเหลือบมองมิ้น")],
   dict(cam="fit:MINT:-12:6:.55", move="push", insert=[1.0, 3.2], phone=dict(view=1, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "สวัสดี"]]),
        ch=dict(MINT={"mo": "confused", "expr": "doubt", "hold": "phone"}, PLOY={"ry": 0}, WORK={"ry": .12})), sfx=[(0.6, "ding")], scene="SC02 โอที")

# ───────── SC03 เที่ยงคืนตรง ─────────
sh([ln("NARR", "VIEWER", "นับถอยหลัง", "eerie", "สาม... สอง... หนึ่ง...", sub="3... 2... 1...")],
   dict(cam="clock2", move="dolly", clock="23:59", phone=None), sfx=[(0.3, "tick"), (1.3, "tick"), (2.3, "tick"), (3.3, "heart")], hold=.6, mn=3.8, scene="SC03 เที่ยงคืน")
sh([ln("WORK", "ALL", "ตกใจ", "shock", "ไฟดับ!",
       body="สะดุ้งถอยหลัง", head="หันซ้ายขวา", eyes="เบิกกว้าง", hands="ยกขึ้นป้องหน้า", react="ทุกคนสะดุ้งพร้อมกัน")],
   dict(cam=ALL + ":0:6", move="shake", light="blackout", fill=90, clock="00:00", glitch=1, shake=1,
        ch=dict(WORK={"mo": [[0, "shocked"], [1.4, "look"]], "expr": "shock"}, PLOY={"mo": "shocked", "expr": "shock"},
                BOSS={"mo": [[0, "shocked"], [1.3, "scared"]], "expr": "scared"}, MINT={"mo": [[0, "shocked"], [1.4, "nervous"]], "expr": "scared"})),
   sfx=[(0.0, "glitch"), (0.05, "boom"), (0.4, "buzz"), (1.2, "buzz")], mn=3.2, scene="SC03 เที่ยงคืน")
sh([ln("PLOY", "ALL", "ชี้ให้เห็นสิ่งผิดปกติ", "fear", "ดูนาฬิกาสิ / มัน*ค้าง*อยู่ที่เที่ยงคืน",
       body="ก้าวไปข้างหน้าครึ่งก้าว", head="เงยมองนาฬิกา", eyes="จ้องนาฬิกา", hands="ชี้นาฬิกา", react="ทุกคนหันไปมองนาฬิกา")],
   dict(cam="clock2", move="push", light="red", clock="00:00",
        ch=dict(WORK={"expr": "scared"}, PLOY={"expr": "scared"}, BOSS={"expr": "scared"}, MINT={"expr": "scared"})), sfx=[(0.0, "rumble")], mn=4.0, scene="SC03 เที่ยงคืน")

# ───────── SC04 ประตูล็อก + กฎข้อ 1 ─────────
sh([ln("BOSS", "ALL", "ทำเป็นกล้า", "angry", "ไม่ต้องตื่นเต้น // เดี๋ยวพี่ลงไปเรียกยามเอง",
       body="เดินเร็วไปที่ประตู ไหล่ตั้ง", head="มองตรงไปข้างหน้า", eyes="จ้องประตู", hands="แกว่งแขนแรง", react="ต้นมองตามบอส")],
   dict(cam="back:BOSS", move="static", fill=15, ch=dict(BOSS={"pose": "stand", "expr": "determined", "ry": 1.57, "to": [8.3, 6.8]})), sfx=[(0.3, "steps")], mn=4.2, scene="SC04 ประตู")
sh([ln("BOSS", "ALL", "ตกใจ ประตูไม่เปิด", "shock", "ประตูล็อก!? // ล็อกจาก*ข้างนอก*!",
       body="ดึงประตูสามครั้ง แล้วถอยหลัง", head="หันกลับมาหาทุกคน", eyes="เบิกกว้าง", hands="ปล่อยลูกบิด", react="มิ้นเอามือปิดปาก")],
   dict(cam="fit:BOSS:-55:8:1.05", move="push", fill=20, doorShake=[.1, .6, 1.1], ch=dict(BOSS={"x": 8.3, "z": 6.8, "ry": 1.57, "to": None, "mo": [[0, "angry"], [1.8, "turn"], [2.8, "scared"]], "expr": "shock"})),
   sfx=[(0.1, "door"), (0.6, "door"), (1.1, "door")], scene="SC04 ประตู")
sh([ln("NARR", "VIEWER", "เผยกระดาษ", "eerie", "แล้วก็มีกระดาษแผ่นหนึ่ง / ถูกสอดเข้ามาใต้ประตู")],
   dict(cam="floor", move="dolly", paperSlide=True, fill=18, ch=dict(BOSS={"x": 6.2, "z": 3.9, "ry": .9, "mo": "scared", "expr": "scared"}, PLOY={"x": 7.9, "z": 4.6, "ry": .2, "hide": False})),
   sfx=[(0.8, "paper")], scene="SC04 ประตู")
sh([], dict(cam="fit:PLOY+BOSS:-20:12:1.3", move="static", paperSlide="rest", pickAt=1.15, fill=25,
            ch=dict(PLOY={"x": 8.1, "z": 5.7, "ry": .15, "mo": "pickup", "expr": "scared"}, BOSS={"mo": "nervous"})), sfx=[(0.9, "paper")], mn=2.4, scene="SC04 ประตู")
sh([ln("PLOY", "ALL", "อ่านกฎ (เสียงสั่น)", "fear", "กฎของชั้นสิบสาม / ข้อที่หนึ่ง // ถ้าไฟกะพริบ / ห้ามขยับ / ห้ามส่งเสียง // จนกว่าไฟจะติด",
       body="ยืนนิ่ง", head="ก้มอ่าน", eyes="ไล่อ่านทีละบรรทัด", hands="ถือกระดาษสองมือ มือสั่นเล็กน้อย", react="ทุกคนเงียบ ฟัง", sub="")],
   dict(cam="paper:PLOY", move="static", fill=40, note=NOTE, ch=dict(PLOY={"mo": None, "pose": "stand", "hold": "paper", "expr": "scared", "ry": -.6})), sfx=[(0.2, "sting")], scene="SC04 ประตู")
sh([ln("WORK", "PLOY", "ตื่นตระหนก", "panic", "ใครเขียน!? / ข้างนอกมีคนอยู่เหรอ!?",
       body="ก้าวเข้าหาพลอย", head="หันไปทางประตู", eyes="เบิกกว้าง", hands="กุมหัว", react="พลอยยกนิ้วจุ๊ปาก"),
    ln("PLOY", "WORK", "ห้ามต้นเสียงดัง", "whisper", "เบาๆ!",
       body="หันขวับหาต้น", head="ส่ายหัว", eyes="ดุ", hands="ยกนิ้วแตะปาก", react="ต้นปิดปากตัวเอง")],
   dict(cam="fit:WORK+PLOY:-55:8:.8", move="handheld", note=None, fill=30,   # ยืนตั้งฉากกับกล้อง หันเข้าหากัน 3/4
        ch=dict(MINT={"x": 1.6, "z": 4.6}, WORK={"x": 7.5, "z": 7.2, "ry": -1.75, "mo": "scared", "expr": "scared"}, PLOY={"x": 6.5, "z": 5.8, "ry": -.18, "hold": None, "mo": [[0, "idle"], [1.6, "angry"]], "expr": "angry"})),
   sfx=[(1.2, "steps")], scene="SC04 ประตู")

# ───────── SC05 ไลฟ์ผู้เฝ้าดู ─────────
sh([ln("MINT", "ALL", "รายงานสิ่งน่ากลัว", "fear", "พี่ๆ... / คนดูเพิ่มเป็นยี่สิบ // แต่ทุกคน / ชื่อ*ผู้เฝ้าดู*",
       body="ห่อตัว", head="ยื่นหัวไปข้างหน้า", eyes="จ้องจอไม่กะพริบ", hands="ถือมือถือสองมือ หันจอให้คนอื่นดู", react="พลอยกับต้นชะโงกมาดูจอ")],
   dict(cam="fit:MINT:-12:6:.55", move="push", insert=[1.4, 3.8], phone=dict(view=20, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "เห็นแล้ว"], ["ผู้เฝ้าดู", "เห็นแล้ว"], ["ผู้เฝ้าดู", "ข้างหลังพวกเธอ"]]),
        ch=dict(MINT={"x": 2.9, "z": 7.5, "mo": "nervous", "expr": "scared", "hold": "phone"}, PLOY={"x": -1.3, "z": 7.4, "ry": 0}, BOSS={"x": 1.5, "z": 6.4, "ry": 0}, WORK={"x": -2.9, "z": 6.8, "ry": .12})),
   sfx=[(0.2, "ding"), (0.9, "ding"), (1.6, "ding")], scene="SC05 ไลฟ์")

# ───────── SC06 ผู้ไร้หน้า ─────────
sh([ln("NARR", "VIEWER", "เริ่มความกลัว", "eerie", "แล้ว... // ไฟก็เริ่มกะพริบ")],
   dict(cam="corridor", move="dolly", light="flicker", phone=None, ch=dict(SHADE={"hide": False, "x": 0, "z": -38, "ry": 0})), sfx=[(0.0, "buzz"), (0.6, "buzz"), (1.4, "heart")], hold=1.0, mn=4.4, scene="SC06 ไฟกะพริบ")
sh([ln("PLOY", "ALL", "คุมทุกคนให้ทำตามกฎ", "whisper", "อย่าขยับ",
       body="แข็งทื่อ", head="นิ่ง", eyes="กลอกตามองซ้าย", hands="แนบลำตัว", react="ทุกคนหยุดนิ่ง")],
   dict(cam="fit:PLOY:0:4:.5", move="static", light="flicker", ch=dict(PLOY={"mo": "idle", "expr": "determined"})), sfx=[(0.0, "heart")], hold=.8, mn=2.8, scene="SC06 ไฟกะพริบ")
sh([ln("WORK", "SELF", "ปลอบตัวเอง", "whisper", "อย่าขยับ... อย่าขยับ...",
       body="ตัวสั่น", head="นิ่ง", eyes="หลับตาปี๋", hands="กำหมัด", react="—")],
   dict(cam="fit:WORK:8:4:.42", move="shake", light="flicker", ch=dict(WORK={"mo": "scared", "expr": "scared"})), sfx=[(0.0, "heart")], hold=.6, mn=3.0, scene="SC06 ไฟกะพริบ")
sh([ln("NARR", "VIEWER", "เพิ่มความตึงเครียด", "eerie", "ทุกครั้งที่ไฟกะพริบ // มันเข้ามา*ใกล้*ขึ้น")],
   dict(cam="behind", move="push", light="flicker", ch=dict(SHADE={"z": -16, "to": [0, -9]})), sfx=[(0.0, "heart"), (1.0, "steps")], hold=.6, scene="SC06 ไฟกะพริบ")
sh([ln("BOSS", "ALL", "ทนไม่ไหว", "panic", "พี่ไม่ไหวแล้ว / พี่จะ*วิ่ง*!",
       body="ย่อตัวเตรียมวิ่ง (anticipation)", head="หันหาประตู", eyes="ลอกแลก", hands="กำหมัด", react="พลอยหันขวับ"),
    ln("PLOY", "BOSS", "หยุดบอส", "angry", "พี่บอส! / กฎข้อหนึ่ง // ห้ามขยับ!",
       body="ยื่นมือไปข้างหน้า", head="หันหาบอส", eyes="จ้องบอส", hands="ชี้", react="บอสหยุดชะงักกลางท่าวิ่ง")],
   dict(cam="fit:BOSS+PLOY:15:-3:.75", move="shake", roll=.1, light="flicker",
        ch=dict(BOSS={"mo": [[0, "scared"], [1.0, "run"], [1.9, "scared"]], "expr": "scared"}, PLOY={"mo": [[0, "idle"], [1.8, "point"]], "expr": "angry"})), sfx=[(0.0, "heart")], scene="SC06 ไฟกะพริบ")
sh([ln("SHADE", "ALL", "ล่าเหยื่อ", "eerie", "ใคร... // ขยับ",
       body="โน้มตัวช้าๆ", head="เอียงหัว", eyes="(ไม่มีหน้า)", hands="ห้อย", react="ทุกคนกลั้นหายใจ")],
   dict(cam="pov:SHADE", move="push", light="shadow", fill=6, ch=dict(SHADE={"z": -6, "to": None}, BOSS={"mo": "idle", "expr": "scared"}, PLOY={"mo": "idle", "expr": "scared"})),
   sfx=[(0.0, "ghost"), (0.2, "heart")], hold=.8, scene="SC06 ไฟกะพริบ")
sh([ln("NARR", "VIEWER", "ช่วงเงียบตึง", "whisper", "ทุกคน... กลั้นหายใจ")],
   dict(cam=ALL + ":0:10", move="static", light="red", fill=60, ch=dict(SHADE={"hide": True})), sfx=[(0.0, "heart")], hold=.3, mn=2.6, scene="SC06 ไฟกะพริบ")

# ───────── SC07 รอด... หรือยัง ─────────
sh([ln("WORK", "ALL", "โล่งใจ", "relief", "ไฟติดแล้ว... // มันไปแล้ว",
       body="ทรุดไหล่ ถอนหายใจยาว", head="เงยหน้า", eyes="มองเพดาน", hands="เอามือทาบอก", react="บอสทรุดลงร้องไห้"),
    ln("BOSS", "ALL", "คลายเครียด (ขำนิดๆ)", "sad", "พี่นึกว่า... / จะไม่ได้กลับบ้านแล้ว",
       body="ทรุดตัว", head="ก้ม", eyes="น้ำตาคลอ", hands="ปาดน้ำตา", react="พลอยตบไหล่บอส")],
   dict(cam=ALL + ":6:6", move="pull", light="office",
        ch=dict(WORK={"mo": "sad", "expr": "sad"}, BOSS={"mo": "crying", "expr": "cry"}, PLOY={"mo": "sad", "expr": "sad"}, MINT={"mo": "idle", "expr": "scared"})), sfx=[(0.0, "whoosh")], scene="SC07 หักมุม")
sh([ln("MINT", "ALL", "เตือน (หักมุม)", "fear", "พี่ๆ... / ในไลฟ์ // ข้างหลังหนู / มีคน*ยืน*อยู่",
       body="ตัวแข็ง", head="ไม่กล้าหัน", eyes="จ้องจอ", hands="มือถือสั่น", react="ทุกคนหันมาที่มิ้นช้าๆ")],
   dict(cam="fit:MINT:-8:5:1.4", move="push", keep=["SHADE"], insert=[1.2, 3.0], phone=dict(view=99, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "ยังไม่ไป"], ["ผู้เฝ้าดู", "ยังไม่ไป"], ["ผู้เฝ้าดู", "หันหลังสิ"]]),
        ch=dict(MINT={"mo": "nervous", "expr": "scared", "hold": "phone"}, SHADE={"hide": False, "x": 4.1, "z": 4.4, "ry": -.2, "expr": "normal"})), sfx=[(0.3, "ding"), (1.2, "heart")], hold=.6, scene="SC07 หักมุม")
sh([ln("SHADE", "MINT", "จับได้", "eerie", "เจอแล้ว",
       body="ยื่นหน้าเข้าหามิ้น", head="เอียงหัว", eyes="(ไม่มีหน้า ยิ้ม)", hands="ห้อย", react="มิ้นหันกลับ ตาเบิกกว้าง")],
   dict(cam="fit:SHADE:0:2:.45", move="push", light="red", phone=None, glitch=.8, ch=dict(MINT={"mo": "shocked", "expr": "shock", "hold": None, "ry": 3.14}, SHADE={"expr": "smile"})),
   sfx=[(0.0, "hit"), (0.1, "glitch")], hold=1.0, scene="SC07 หักมุม")

# ───────── SC08 ปิดท้าย ─────────
sh([ln("NARR", "VIEWER", "ปูตอนต่อไป", "eerie", "กฎข้อแรก / ทำให้พวกเขารอด // แต่ชั้นนี้ / ยังมีกฎอีก*ยี่สิบสาม*ข้อ",
       sub="กฎข้อแรกทำให้พวกเขารอด...\nแต่ชั้นนี้ยังมีกฎอีก 23 ข้อ")],
   dict(cam="corridor", move="pull", light="red", glitch=0, ch=dict(SHADE={"hide": True})), sfx=[(0.0, "rumble")], scene="SC08 ปิดท้าย")
sh([ln("NARR", "VIEWER", "ชวนคอมเมนต์ + ติดตาม", "calm", "ถ้าเป็นคุณ / ไฟกะพริบแล้ว // จะวิ่ง / หรือยืนนิ่ง? // คอมเมนต์เลย / แล้วกดติดตาม / รอกฎข้อที่สอง",
       sub="ถ้าเป็นคุณ ไฟกะพริบ... วิ่ง หรือ ยืนนิ่ง?\nคอมเมนต์เลย 👇 กดติดตาม รอกฎข้อที่ 2")],
   dict(cam="wide", move="pull", light="red", end=["EP.02", "กฎข้อที่ 2", "เร็วๆ นี้"]), hold=1.4, scene="SC08 ปิดท้าย")


def write_md(path):
    rows = ["# บทใหม่ EP01 v3 — ชั้น 13 : 00:00 (อ่านง่าย)\n",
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
    out = os.path.join(os.path.dirname(HERE), "studio", "CrazyCut_AI_Video_Studio", "25_REBUILD_V3", "script_v4.md")
    write_md(out); print(out, len(SHOTS), "ช็อต", sum(len(S["L3"]) for S in SHOTS), "บรรทัด")
