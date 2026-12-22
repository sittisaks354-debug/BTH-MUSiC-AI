"""ซีรีส์ "ชั้น 13 : 00:00" EP.01 "เที่ยงคืนตรง" (ลึกลับ สยองขวัญ เอาชีวิตรอด) ตัวบล็อก 3D แนวตั้ง 9:16
    python3 lift/make_lift.py midnight01 episodes/midnight01.py   -> lift/out/midnight01.json + _mix.wav
    node lift3d/render3d.js midnight01                             -> lift/out/midnight01_9x16.mp4
ภาพ: lift3d/movie.html (three.js) ตัวละครจาก lift3d/avatar.js (Character Lock ในโค้ด)
เอกสารครบทุกองค์ประกอบ: studio/CrazyCut_AI_Video_Studio/
v ของแต่ละช็อต:
  cam   = "wide" | "group" | "close:WHO" | "mcu:WHO" | "low:WHO" | "ots:WHO:OVER" | "two:A:B" | "corridor" | "behind" | "door" | "clock" | "top" | "over:WHO" (ข้างหลัง WHO)
  move  = push | pull | orbit | pan | static | shake      roll = เอียงกล้อง (เรเดียน)
  light = office | flicker | red | dark | black           clock = ข้อความบนนาฬิกา
  ch    = {WHO: {pose, expr, x, z, ry, hide, to:[x,z], phone}}  (ค่าคงอยู่ต่อช็อตถัดไป)
  ui    = title / phone / note / end / glitch / fade
"""
import os, numpy as np

SPEED = 1.0
SHOTS = []


def sh(lines, v=None, sfx=(), hold=0.0, mn=5.0):
    """หนึ่งช็อต 5-10 วินาที: lines = [(ผู้พูด, คำพากย์, ซับ), ...]"""
    SHOTS.append(dict(name=f"s{len(SHOTS)}", min=mn, lead=0.35, hold=hold,
                      lines=[(a, b, c, None, None) for a, b, c in lines], sfx=list(sfx), v=v or {}))


def setup(O):
    import importlib.util
    sp = importlib.util.spec_from_file_location("g1", os.path.join(os.path.dirname(__file__), "ghost01_ot.py"))
    g1 = importlib.util.module_from_spec(sp); sp.loader.exec_module(g1); g1.setup(O)   # ชุด SFX หลอน (ghost/buzz/clock/door)
    O.GAP, O.TAIL = 0.35, 0.4
    PRES = "equalizer=f=180:t=q:w=1:g=2,equalizer=f=4500:t=q:w=1.5:g=3,acompressor=threshold=-18dB:ratio=3:attack=3:release=60"
    C = O.neural_voice.CAST
    C["NARR"] = ("th-TH-NiwatNeural", "-14Hz", "-8%", PRES + ",aecho=0.8:0.6:60:0.15")
    C["WORK"] = ("th-TH-NiwatNeural", "+10Hz", "+6%", PRES)
    C["BOSS"] = ("th-TH-NiwatNeural", "-18Hz", "-2%", PRES)
    C["PLOY"] = ("th-TH-PremwadeeNeural", "+0Hz", "+0%", PRES)
    C["MINT"] = ("th-TH-PremwadeeNeural", "+28Hz", "+10%", PRES)
    C["SHADE"] = ("th-TH-NiwatNeural", "-45Hz", "-22%", "aecho=0.8:0.85:90|180:0.45|0.3,lowpass=f=2600")
    M = O.M; SR = O.SR; base = M.SFX; rng = np.random.default_rng(13)

    def env(n, a, d):
        t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))

    def sfx(name):
        if name == "pop":                       # ปิดเสียงป๊อปตอนขึ้นซับ (ไม่เข้ากับแนวหลอน)
            return np.zeros(10)
        if name == "heart":                     # หัวใจเต้น ตุบ-ตุบ x4
            out = np.zeros(int(3.4 * SR))
            for i in range(4):
                for k, d in ((0, 1.0), (0.22, .7)):
                    s0 = int((i * .82 + k) * SR); n = int(.18 * SR); t = np.arange(n) / SR
                    out[s0:s0 + n] += .55 * d * np.sin(2 * np.pi * (48 + 30 * np.exp(-t * 40)) * t) * env(n, .004, .06)
            return out
        if name == "steps":                     # เสียงเท้าไกลๆ 5 ก้าว
            out = np.zeros(int(3.2 * SR))
            for i in range(5):
                s0 = int(i * .62 * SR); n = int(.16 * SR); t = np.arange(n) / SR
                x = np.convolve(rng.standard_normal(n), np.ones(18) / 18, "same") + .6 * np.sin(2 * np.pi * 70 * t)
                out[s0:s0 + n] += .35 * x * env(n, .002, .045)
            return out
        if name == "glitch":                    # ไฟฟ้าช็อต/ภาพกระตุก
            n = int(.9 * SR); t = np.arange(n) / SR
            x = np.sign(np.sin(2 * np.pi * 60 * t)) * (rng.random(n) > .5) * .4 + .5 * rng.standard_normal(n) * (np.sin(2 * np.pi * 7 * t) > 0)
            return .22 * x * np.exp(-t * 2.2)
        if name == "paper":                     # กระดาษสอดใต้ประตู
            n = int(1.0 * SR); t = np.arange(n) / SR
            x = np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same") * (0.5 + 0.5 * np.sin(2 * np.pi * 3 * t))
            return .25 * x * np.sin(np.pi * t / t[-1])
        if name == "hit":                       # สติงหนักตอนเฉลย
            n = int(2.2 * SR); t = np.arange(n) / SR
            x = sum(np.sin(2 * np.pi * f * t) for f in (55, 58.3, 110, 233)) + .8 * rng.standard_normal(n) * np.exp(-t * 9)
            return .3 * x * np.exp(-t * 1.6)
        if name == "tick":                      # ติ๊ก 1 ครั้ง
            n = int(.06 * SR); t = np.arange(n) / SR
            return .35 * np.sin(2 * np.pi * 1900 * t) * env(n, .0005, .01)
        return base(name)
    M.SFX = sfx

    def music(dur):
        """เพลงหลอน: เสียงต่ำหึ่ง + ไมเนอร์เปียโนห่างๆ + สายลมความถี่สูงค่อยๆ ดังขึ้น"""
        n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
        out += .12 * np.sin(2 * np.pi * 41.2 * t) * (.7 + .3 * np.sin(2 * np.pi * .07 * t))
        out += .06 * np.sin(2 * np.pi * 61.7 * t + .6 * np.sin(2 * np.pi * .19 * t))
        w = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same"); out += .5 * w * (.3 + .7 * t / max(dur, 1)) * .25
        notes = [220, 0, 261.6, 0, 246.9, 0, 207.7, 0, 0, 0, 174.6, 0, 164.8, 0, 0, 0]
        k = 0; step = 1.4
        while k * step < dur:
            f = notes[k % len(notes)]
            if f:
                s0 = int(k * step * SR); m = int(2.6 * SR); tt = np.arange(m) / SR
                nt = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * 2.01 * f * tt) + .2 * np.sin(2 * np.pi * 3 * f * tt)) * np.exp(-tt / .9)
                out[s0:s0 + m] += .07 * nt[: n - s0]
            k += 1
        return out
    O.music = music


# ================= EP.01 "เที่ยงคืนตรง" =================
OFFICE = dict(WORK={"x": -3.6, "z": 6.5, "ry": 0, "pose": "stand", "expr": "normal", "hide": False},
              PLOY={"x": -1.2, "z": 7.4, "ry": 0, "pose": "stand", "expr": "normal", "hide": False},
              BOSS={"x": 1.5, "z": 6.4, "ry": 0, "pose": "stand", "expr": "smug", "hide": False},
              MINT={"x": 3.9, "z": 7.6, "ry": 0, "pose": "phone", "expr": "happy", "hide": False},
              SHADE={"x": 0, "z": -60, "ry": 0, "pose": "stand", "expr": "normal", "hide": True})

# 1) Hook: นาฬิกา 23:59
sh([("NARR", "ถ้าคืนนี้ นาฬิกาหยุดเดินที่เที่ยงคืน ตลอดไป คุณจะรอดไหม", "ถ้าคืนนี้ นาฬิกาหยุดเดินที่เที่ยงคืน\nตลอดไป... คุณจะรอดไหม?")],
   dict(cam="clock", move="push", light="office", clock="23:58", fade="in", ch=OFFICE), sfx=[(0.0, "tick"), (1.0, "tick"), (2.0, "tick"), (3.0, "tick"), (4.0, "tick")])
# 2) ไตเติล
sh([("NARR", "ชั้นสิบสาม เที่ยงคืนตรง", "")],
   dict(cam="wide", move="pull", title=["ชั้น 13 : 00:00", "EP.01 เที่ยงคืนตรง"], glitch=.6), sfx=[(0.0, "hit"), (0.1, "glitch")], hold=1.2)
# 3) ตั้งเรื่อง
sh([("NARR", "คืนวันศุกร์ ตึกออฟฟิศชั้นสิบสาม เหลือคนทำโอทีอยู่แค่สี่คน", "คืนวันศุกร์ ชั้น 13\nเหลือคนทำโอทีอยู่แค่ 4 คน")],
   dict(cam="group", move="push"))
sh([("BOSS", "งานต้องเสร็จคืนนี้ ใครกลับก่อนเที่ยงคืน ไม่ได้โบนัส", "งานต้องเสร็จคืนนี้!\nใครกลับก่อนเที่ยงคืน ไม่ได้โบนัส 💼")],
   dict(cam="low:BOSS", move="push", ch=dict(BOSS={"pose": "point", "expr": "smug"})))
sh([("WORK", "พี่บอส จะเที่ยงคืนแล้วนะ ชั้นนี้เขาลือกันว่า", "พี่บอส... จะเที่ยงคืนแล้วนะ\nชั้นนี้เขาลือกันว่า...")],
   dict(cam="close:WORK", move="push", ch=dict(WORK={"pose": "think", "expr": "scared"}, BOSS={"pose": "cross", "expr": "smug"})))
sh([("PLOY", "ลือว่าอะไร ลิฟต์ขึ้นมาเองเหรอ", "ลือว่าอะไร? ลิฟต์ขึ้นมาเองเหรอ 🙄"),
    ("WORK", "ไม่ใช่ ถ้านาฬิกาตีเที่ยงคืน ตอนเรายังอยู่ เราจะออกไปไม่ได้อีกเลย", "ไม่ใช่... ถ้านาฬิกาตีเที่ยงคืนตอนเรายังอยู่\nเราจะออกไปไม่ได้อีกเลย")],
   dict(cam="two:PLOY:WORK", move="orbit", ch=dict(PLOY={"pose": "cross", "expr": "doubt", "ry": -.5}, WORK={"pose": "stand", "expr": "scared", "ry": .5})))
sh([("MINT", "งั้นหนูไลฟ์เลย โอทีคืนวันศุกร์ มีคนดูแล้วหนึ่งคน ชื่อ ผู้เฝ้าดู", "งั้นหนูไลฟ์เลย! 📱 มีคนดูแล้ว 1 คน\nชื่อ... \"ผู้เฝ้าดู\"")],
   dict(cam="mcu:MINT", move="push", phone=dict(view=1, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "สวัสดี"]]),
        ch=dict(MINT={"pose": "phone", "expr": "happy", "phone": 1}, PLOY={"ry": 0}, WORK={"ry": 0})), sfx=[(0.6, "ding")])
# 4) นับถอยหลัง
sh([("NARR", "สาม สอง หนึ่ง", "3... 2... 1...")],
   dict(cam="clock", move="push", clock="23:59", phone=None), sfx=[(0.3, "tick"), (1.3, "tick"), (2.3, "tick"), (3.3, "heart")], hold=1.0)
sh([("WORK", "ไฟดับ", "ไฟดับ!! 😱")],
   dict(cam="group", move="shake", light="flicker", clock="00:00", glitch=1, shake=1,
        ch=dict(WORK={"pose": "panic", "expr": "shock"}, PLOY={"pose": "stand", "expr": "shock"}, BOSS={"pose": "panic", "expr": "scared"}, MINT={"pose": "stand", "expr": "scared", "phone": 0})),
   sfx=[(0.0, "glitch"), (0.05, "boom"), (0.4, "buzz"), (1.2, "buzz")])
sh([("PLOY", "ไม่ใช่แค่ไฟดับ ดูนาฬิกาสิ มันค้างอยู่ที่เที่ยงคืน", "ไม่ใช่แค่ไฟดับ... ดูนาฬิกาสิ\nมันค้างอยู่ที่ 00:00")],
   dict(cam="clock", move="push", light="red", clock="00:00", ch=dict(WORK={"pose": "stand", "expr": "scared"}, BOSS={"pose": "stand", "expr": "scared"})), sfx=[(0.0, "rumble")])
# 5) ประตูล็อก
sh([("BOSS", "ไม่เป็นไร เดี๋ยวพี่ลงไปเรียกยามเอง", "ไม่เป็นไร เดี๋ยวพี่ลงไปเรียกยามเอง 😤")],
   dict(cam="door", move="pan", ch=dict(BOSS={"pose": "run", "expr": "determined", "ry": 1.57, "to": [6.6, 6.8]})), sfx=[(0.4, "steps")])
sh([("BOSS", "ประตูล็อก ล็อกจากข้างนอก", "ประตูล็อก...\nล็อกจากข้างนอก!")],
   dict(cam="door", move="push", ch=dict(BOSS={"pose": "point", "expr": "shock", "x": 6.6, "z": 6.8, "ry": 1.57, "to": None})), sfx=[(0.1, "door"), (0.7, "door"), (1.3, "door")])
sh([("NARR", "แล้วก็มีกระดาษแผ่นหนึ่ง ถูกสอดเข้ามาใต้ประตู", "แล้วก็มีกระดาษแผ่นหนึ่ง\nถูกสอดเข้ามาใต้ประตู...")],
   dict(cam="two:PLOY:BOSS", move="push", ch=dict(BOSS={"pose": "stand", "expr": "scared", "ry": -1.2}, PLOY={"x": 5.0, "z": 7.6, "ry": 1.2})), sfx=[(0.8, "paper")])
sh([("PLOY", "กฎของชั้นสิบสาม ข้อที่หนึ่ง ถ้าไฟกะพริบ ห้ามขยับ ห้ามส่งเสียง จนกว่าไฟจะติด", "")],
   dict(cam="close:PLOY", move="push", note=["กฎของชั้น 13", "ข้อที่ 1", "ถ้าไฟกะพริบ", "ห้ามขยับ ห้ามส่งเสียง", "จนกว่าไฟจะติด"],
        ch=dict(PLOY={"pose": "phone", "expr": "scared", "phone": 0, "ry": .3})), sfx=[(0.2, "sting")])
sh([("WORK", "ใครเขียน ข้างนอกมีคนอยู่เหรอ", "ใครเขียน?! ข้างนอกมีคนอยู่เหรอ")],
   dict(cam="close:WORK", move="shake", note=None, ch=dict(PLOY={"pose": "stand"}, WORK={"pose": "panic", "expr": "scared", "ry": .4})), sfx=[(1.4, "steps")])
# 6) ไลฟ์
sh([("MINT", "คนดูเพิ่มเป็นยี่สิบ แต่ทุกคน ชื่อ ผู้เฝ้าดู", "คนดูเพิ่มเป็น 20...\nแต่ทุกคน ชื่อ \"ผู้เฝ้าดู\"")],
   dict(cam="mcu:MINT", move="push", phone=dict(view=20, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "เห็นแล้ว"], ["ผู้เฝ้าดู", "เห็นแล้ว"], ["ผู้เฝ้าดู", "ข้างหลังพวกเธอ"]]),
        ch=dict(MINT={"pose": "phone", "expr": "scared", "phone": 1}, PLOY={"x": -1.2, "z": 7.4, "ry": 0}, BOSS={"x": 1.5, "z": 6.4, "ry": 0, "pose": "stand"})), sfx=[(0.2, "ding"), (0.9, "ding"), (1.6, "ding")])
# 7) ผู้ไร้หน้า
sh([("NARR", "แล้วไฟก็เริ่มกะพริบ", "แล้วไฟก็เริ่มกะพริบ...")],
   dict(cam="corridor", move="push", light="flicker", phone=None, ch=dict(SHADE={"hide": False, "x": 0, "z": -38, "ry": 0})), sfx=[(0.0, "buzz"), (0.6, "buzz"), (1.4, "heart")], hold=1.5)
sh([("PLOY", "อย่าขยับ", "(กระซิบ) อย่าขยับ...")],
   dict(cam="close:PLOY", move="static", light="flicker", ch=dict(PLOY={"pose": "stand", "expr": "determined", "ry": 0})), sfx=[(0.0, "heart")], hold=1.5)
sh([("WORK", "อย่าขยับ อย่าขยับ", "(อย่าขยับ... อย่าขยับ...)")],
   dict(cam="close:WORK", move="shake", light="flicker", ch=dict(WORK={"pose": "stand", "expr": "scared", "ry": 0})), sfx=[(0.0, "heart")], hold=1.2)
sh([("NARR", "ทุกครั้งที่ไฟกะพริบ มันเข้ามาใกล้ขึ้น", "ทุกครั้งที่ไฟกะพริบ...\nมันเข้ามาใกล้ขึ้น")],
   dict(cam="behind", move="push", light="flicker", ch=dict(SHADE={"z": -16, "to": [0, -9]})), sfx=[(0.0, "heart"), (1.0, "steps")], hold=1.0)
sh([("BOSS", "พี่ไม่ไหวแล้ว พี่จะวิ่ง", "พี่ไม่ไหวแล้ว... พี่จะวิ่ง!"),
    ("PLOY", "พี่บอส กฎข้อหนึ่ง ห้ามขยับ", "พี่บอส! กฎข้อ 1 ห้ามขยับ!")],
   dict(cam="low:BOSS", move="shake", roll=.12, light="flicker", ch=dict(BOSS={"pose": "panic", "expr": "scared", "ry": 0}, PLOY={"pose": "point", "expr": "angry"})), sfx=[(0.0, "heart")])
sh([("SHADE", "ใคร ขยับ", "ใคร... ขยับ...")],
   dict(cam="over:SHADE", move="push", light="dark", ch=dict(SHADE={"z": -3.4, "to": None}, BOSS={"pose": "stand", "expr": "scared"}, PLOY={"pose": "stand", "expr": "scared"})),
   sfx=[(0.0, "ghost"), (0.2, "heart")], hold=1.5)
sh([("NARR", "ทุกคนกลั้นหายใจ", "ทุกคนกลั้นหายใจ...")],
   dict(cam="wide", move="push", light="black", ch=dict(SHADE={"hide": True})), sfx=[(0.0, "heart")], hold=2.0)
# 8) รอด... หรือยัง
sh([("WORK", "ไฟติดแล้ว มัน ไปแล้ว", "ไฟติดแล้ว...\nมัน... ไปแล้ว 😮‍💨")],
   dict(cam="group", move="push", light="office", ch=dict(WORK={"expr": "sad", "pose": "shrug"}, BOSS={"expr": "cry"}, PLOY={"expr": "sad"}, MINT={"expr": "scared"})), sfx=[(0.0, "whoosh")])
sh([("MINT", "พี่ๆ ในไลฟ์ ข้างหลังหนู มีคนยืนอยู่", "พี่ๆ... ในไลฟ์\nข้างหลังหนู มีคนยืนอยู่")],
   dict(cam="mcu:MINT", move="push", phone=dict(view=99, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "ยังไม่ไป"], ["ผู้เฝ้าดู", "ยังไม่ไป"], ["ผู้เฝ้าดู", "หันหลังสิ"]]),
        ch=dict(MINT={"pose": "phone", "expr": "scared", "phone": 1}, SHADE={"hide": False, "x": 4.6, "z": 4.6, "ry": 0, "expr": "normal"})), sfx=[(0.3, "ding"), (1.2, "heart")], hold=1.0)
sh([("SHADE", "เจอแล้ว", "เจอแล้ว...")],
   dict(cam="close:SHADE", move="push", light="red", phone=None, glitch=.8, ch=dict(MINT={"pose": "panic", "expr": "shock", "phone": 0, "ry": 3.14}, SHADE={"expr": "smile"})),
   sfx=[(0.0, "hit"), (0.1, "glitch")], hold=1.2)
# 9) ปิดท้าย
sh([("NARR", "กฎข้อแรก ทำให้พวกเขารอดมาได้ แต่ชั้นนี้ยังมีกฎอีกยี่สิบสามข้อ", "กฎข้อแรกทำให้พวกเขารอด...\nแต่ชั้นนี้ยังมีกฎอีก 23 ข้อ")],
   dict(cam="corridor", move="pull", light="red", glitch=0, ch=dict(SHADE={"hide": True})), sfx=[(0.0, "rumble")])
sh([("NARR", "ถ้าเป็นคุณ ไฟกะพริบแล้ว จะวิ่ง หรือยืนนิ่ง คอมเมนต์เลย แล้วกดติดตาม รอกฎข้อที่สอง", "ถ้าเป็นคุณ ไฟกะพริบ... วิ่ง หรือ ยืนนิ่ง?\nคอมเมนต์เลย 👇 กดติดตาม รอกฎข้อที่ 2")],
   dict(cam="wide", move="pull", light="red", end=["EP.02", "กฎข้อที่ 2", "เร็วๆ นี้"]), hold=1.0)
