"""ชั้น 13 : 00:00 EP.01 v2 — ซ่อมตามแผน studio/CrazyCut_AI_Video_Studio/24_REPAIR/ (บท/เสียง/เรื่องเดิมทุกคำ ไม่เปลี่ยนแนวเรื่อง)
    python3 lift/make_lift.py midnight01v2 episodes/midnight01v2.py
    node lift3d/render3d.js midnight01v2
v2 ใน lift3d/movie.html (เปิดด้วย v2=True ในช็อตแรก): rig R15 + คลังท่า motion.js (mo = ท่า หรือ [[วินาที, ท่า], ...]),
hold = "phone"/"paper" (ของอยู่ในมือ), cam fit:A+B:มุม:เงย:ระยะ / clock2 / back / paper / floor / pov,
move dolly/crane/tilt/snap/arc/handheld, light blackout (กะพริบแล้วแดงค้าง) / shadow (มืดแต่เห็นเงา), insert=[a,b] จอไลฟ์เต็มจอ
v1 (episodes/midnight01.py + ไฟล์วิดีโอเดิม) เก็บไว้ไม่แก้
"""
import importlib.util, os
_sp = importlib.util.spec_from_file_location("m1", os.path.join(os.path.dirname(__file__), "midnight01.py"))
_m1 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m1)
setup = _m1.setup            # เสียง/SFX/เพลง ชุดเดียวกับ v1
SPEED = 1.0
SHOTS = []


def sh(lines, v=None, sfx=(), hold=0.0, mn=4.0):
    SHOTS.append(dict(name=f"s{len(SHOTS)}", min=mn, lead=0.35, hold=hold,
                      lines=[(a, b, c, None, None) for a, b, c in lines], sfx=list(sfx), v=v or {}))


ALL = "fit:WORK+PLOY+BOSS+MINT"
NOTE = ["กฎของชั้น 13", "ข้อที่ 1", "ถ้าไฟกะพริบ", "ห้ามขยับ ห้ามส่งเสียง", "จนกว่าไฟจะติด"]
OFFICE = dict(WORK={"x": -2.7, "z": 6.8, "ry": .12, "pose": "stand", "expr": "normal", "hide": False, "hold": None},
              PLOY={"x": -.9, "z": 7.7, "ry": 0, "pose": "stand", "expr": "normal", "hide": False, "hold": None},
              BOSS={"x": 1.1, "z": 6.4, "ry": -.1, "pose": "stand", "expr": "smug", "hide": False, "hold": None},
              MINT={"x": 2.9, "z": 7.5, "ry": -.15, "pose": "stand", "expr": "happy", "hide": False, "hold": "phone"},
              SHADE={"x": 0, "z": -60, "ry": 0, "pose": "stand", "expr": "normal", "hide": True})

# SC01 Hook + ไตเติล
sh([("NARR", "ถ้าคืนนี้ นาฬิกาหยุดเดินที่เที่ยงคืน ตลอดไป คุณจะรอดไหม", "ถ้าคืนนี้ นาฬิกาหยุดเดินที่เที่ยงคืน\nตลอดไป... คุณจะรอดไหม?")],
   dict(v2=True, noteText=NOTE, cam="clock2", move="dolly", light="office", clock="23:58", fade="in", ch=OFFICE),
   sfx=[(0.0, "tick"), (1.0, "tick"), (2.0, "tick"), (3.0, "tick"), (4.0, "tick")])
sh([("NARR", "ชั้นสิบสาม เที่ยงคืนตรง", "")],
   dict(cam="wide", move="crane", title=["ชั้น 13 : 00:00", "EP.01 เที่ยงคืนตรง"], titleY=330, glitch=.6,
        ch=dict(BOSS={"mo": "gesture"}, WORK={"mo": "nervous"}, MINT={"mo": "smiling"})), sfx=[(0.0, "hit"), (0.1, "glitch")], hold=1.0)
# SC02 โอทีคืนวันศุกร์
sh([("NARR", "คืนวันศุกร์ ตึกออฟฟิศชั้นสิบสาม เหลือคนทำโอทีอยู่แค่สี่คน", "คืนวันศุกร์ ชั้น 13\nเหลือคนทำโอทีอยู่แค่ 4 คน")],
   dict(cam=ALL + ":-10:8", move="pan", ch=dict(WORK={"mo": "nervous"}, PLOY={"mo": "idle"}, BOSS={"mo": "gesture"}, MINT={"mo": "smiling"})))
sh([("BOSS", "งานต้องเสร็จคืนนี้ ใครกลับก่อนเที่ยงคืน ไม่ได้โบนัส", "งานต้องเสร็จคืนนี้!\nใครกลับก่อนเที่ยงคืน ไม่ได้โบนัส 💼")],
   dict(cam="low:BOSS", move="tilt", ch=dict(BOSS={"mo": [[0, "idle"], [.5, "point"]], "expr": "smug"})))
sh([("WORK", "พี่บอส จะเที่ยงคืนแล้วนะ ชั้นนี้เขาลือกันว่า", "พี่บอส... จะเที่ยงคืนแล้วนะ\nชั้นนี้เขาลือกันว่า...")],
   dict(cam="close:WORK", move="static", ch=dict(WORK={"mo": [[0, "nervous"], [2.6, "look"]], "expr": "scared"})))
sh([("PLOY", "ลือว่าอะไร ลิฟต์ขึ้นมาเองเหรอ", "ลือว่าอะไร? ลิฟต์ขึ้นมาเองเหรอ 🙄"),
    ("WORK", "ไม่ใช่ ถ้านาฬิกาตีเที่ยงคืน ตอนเรายังอยู่ เราจะออกไปไม่ได้อีกเลย", "ไม่ใช่... ถ้านาฬิกาตีเที่ยงคืนตอนเรายังอยู่\nเราจะออกไปไม่ได้อีกเลย")],
   dict(cam="fit:PLOY+WORK:0:6:.55", move="arc",
        ch=dict(PLOY={"mo": "suspicious", "ry": -.45, "expr": "doubt"}, WORK={"mo": [[0, "idle"], [2.0, "gesture"]], "ry": .45, "expr": "scared"})))
sh([("MINT", "งั้นหนูไลฟ์เลย โอทีคืนวันศุกร์ มีคนดูแล้วหนึ่งคน ชื่อ ผู้เฝ้าดู", "งั้นหนูไลฟ์เลย! 📱 มีคนดูแล้ว 1 คน\nชื่อ... \"ผู้เฝ้าดู\"")],
   dict(cam="mcu:MINT", move="handheld", insert=[2.2, 3.9], phone=dict(view=1, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "สวัสดี"]]),
        ch=dict(MINT={"mo": "smiling", "expr": "happy", "hold": "phone"}, PLOY={"ry": 0}, WORK={"ry": .12})), sfx=[(0.6, "ding")])
# SC03 เที่ยงคืนตรง
sh([("NARR", "สาม สอง หนึ่ง", "3... 2... 1...")],
   dict(cam="clock2", move="dolly", clock="23:59", phone=None), sfx=[(0.3, "tick"), (1.3, "tick"), (2.3, "tick"), (3.3, "heart")], hold=.8)
sh([("WORK", "ไฟดับ", "ไฟดับ!! 😱")],
   dict(cam=ALL + ":0:6", move="shake", light="blackout", clock="00:00", glitch=1, shake=1,
        ch=dict(WORK={"mo": [[0, "shocked"], [1.5, "look"]], "expr": "shock"}, PLOY={"mo": "shocked", "expr": "shock"},
                BOSS={"mo": [[0, "shocked"], [1.4, "scared"]], "expr": "scared"}, MINT={"mo": [[0, "shocked"], [1.5, "nervous"]], "expr": "scared"})),
   sfx=[(0.0, "glitch"), (0.05, "boom"), (0.4, "buzz"), (1.2, "buzz")], mn=3.6)
sh([("PLOY", "ไม่ใช่แค่ไฟดับ ดูนาฬิกาสิ มันค้างอยู่ที่เที่ยงคืน", "ไม่ใช่แค่ไฟดับ... ดูนาฬิกาสิ\nมันค้างอยู่ที่ 00:00")],
   dict(cam="clock2", move="push", light="red", clock="00:00",
        ch=dict(WORK={"expr": "scared"}, PLOY={"expr": "scared"}, BOSS={"expr": "scared"}, MINT={"expr": "scared"})), sfx=[(0.0, "rumble")])
# SC04 ประตูล็อก + กฎข้อ 1
sh([("BOSS", "ไม่เป็นไร เดี๋ยวพี่ลงไปเรียกยามเอง", "ไม่เป็นไร เดี๋ยวพี่ลงไปเรียกยามเอง 😤")],
   dict(cam="back:BOSS", move="static", fill=15, ch=dict(BOSS={"pose": "stand", "expr": "determined", "ry": 1.57, "to": [8.3, 6.8]})), sfx=[(0.4, "steps")], mn=4.6)
sh([("BOSS", "ประตูล็อก ล็อกจากข้างนอก", "ประตูล็อก...\nล็อกจากข้างนอก!")],
   dict(cam="fit:BOSS:-55:4:.8", move="push", fill=20, ch=dict(BOSS={"x": 8.3, "z": 6.8, "ry": 1.57, "to": None, "mo": [[0, "angry"], [2.0, "turn"], [3.2, "scared"]], "expr": "shock"})),
   sfx=[(0.1, "door"), (0.7, "door"), (1.3, "door")])
sh([("NARR", "แล้วก็มีกระดาษแผ่นหนึ่ง ถูกสอดเข้ามาใต้ประตู", "แล้วก็มีกระดาษแผ่นหนึ่ง\nถูกสอดเข้ามาใต้ประตู...")],
   dict(cam="floor", move="dolly", paperSlide=True, fill=18, ch=dict(BOSS={"x": 6.2, "z": 3.9, "ry": .9, "mo": "scared", "expr": "scared"}, PLOY={"x": 7.9, "z": 4.6, "ry": .2, "hide": False})),
   sfx=[(0.8, "paper")])
sh([], dict(cam="fit:PLOY+BOSS:-20:12:1.3", move="static", fill=25, paperSlide="rest", pickAt=1.15,
            ch=dict(PLOY={"x": 8.1, "z": 5.7, "ry": .15, "mo": "pickup", "expr": "scared"}, BOSS={"mo": "nervous"})), sfx=[(0.9, "paper")], mn=2.6)
sh([("PLOY", "กฎของชั้นสิบสาม ข้อที่หนึ่ง ถ้าไฟกะพริบ ห้ามขยับ ห้ามส่งเสียง จนกว่าไฟจะติด", "")],
   dict(cam="paper:PLOY", move="static", fill=40, note=NOTE, ch=dict(PLOY={"mo": None, "pose": "stand", "hold": "paper", "expr": "scared", "ry": -.6})), sfx=[(0.2, "sting")])
sh([("WORK", "ใครเขียน ข้างนอกมีคนอยู่เหรอ", "ใครเขียน?! ข้างนอกมีคนอยู่เหรอ")],
   dict(cam="close:WORK", move="handheld", note=None, ch=dict(WORK={"x": -1.0, "z": 7.6, "ry": .9, "mo": "scared", "expr": "scared"}, PLOY={"hold": None})), sfx=[(1.4, "steps")])
# SC05 ไลฟ์ผู้เฝ้าดู
sh([("MINT", "คนดูเพิ่มเป็นยี่สิบ แต่ทุกคน ชื่อ ผู้เฝ้าดู", "คนดูเพิ่มเป็น 20...\nแต่ทุกคน ชื่อ \"ผู้เฝ้าดู\"")],
   dict(cam="mcu:MINT", move="push", insert=[1.4, 3.6], phone=dict(view=20, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "เห็นแล้ว"], ["ผู้เฝ้าดู", "เห็นแล้ว"], ["ผู้เฝ้าดู", "ข้างหลังพวกเธอ"]]),
        ch=dict(MINT={"mo": "nervous", "expr": "scared", "hold": "phone"}, PLOY={"x": -1.3, "z": 7.4, "ry": 0}, BOSS={"x": 1.5, "z": 6.4, "ry": 0}, WORK={"x": -2.9, "z": 6.8, "ry": .12})),
   sfx=[(0.2, "ding"), (0.9, "ding"), (1.6, "ding")], mn=4.6)
# SC06 ผู้ไร้หน้า
sh([("NARR", "แล้วไฟก็เริ่มกะพริบ", "แล้วไฟก็เริ่มกะพริบ...")],
   dict(cam="corridor", move="dolly", light="flicker", phone=None, ch=dict(SHADE={"hide": False, "x": 0, "z": -38, "ry": 0})), sfx=[(0.0, "buzz"), (0.6, "buzz"), (1.4, "heart")], hold=1.2, mn=4.8)
sh([("PLOY", "อย่าขยับ", "(กระซิบ) อย่าขยับ...")],
   dict(cam="close:PLOY", move="static", light="flicker", ch=dict(PLOY={"mo": "idle", "expr": "determined"})), sfx=[(0.0, "heart")], hold=1.0, mn=3.4)
sh([("WORK", "อย่าขยับ อย่าขยับ", "(อย่าขยับ... อย่าขยับ...)")],
   dict(cam="close:WORK", move="shake", light="flicker", ch=dict(WORK={"mo": "scared", "expr": "scared"})), sfx=[(0.0, "heart")], hold=.8, mn=3.4)
sh([("NARR", "ทุกครั้งที่ไฟกะพริบ มันเข้ามาใกล้ขึ้น", "ทุกครั้งที่ไฟกะพริบ...\nมันเข้ามาใกล้ขึ้น")],
   dict(cam="behind", move="push", light="flicker", ch=dict(SHADE={"z": -16, "to": [0, -9]})), sfx=[(0.0, "heart"), (1.0, "steps")], hold=.8)
sh([("BOSS", "พี่ไม่ไหวแล้ว พี่จะวิ่ง", "พี่ไม่ไหวแล้ว... พี่จะวิ่ง!"),
    ("PLOY", "พี่บอส กฎข้อหนึ่ง ห้ามขยับ", "พี่บอส! กฎข้อ 1 ห้ามขยับ!")],
   dict(cam="fit:BOSS+PLOY:15:-3:.75", move="shake", roll=.1, light="flicker",
        ch=dict(BOSS={"mo": [[0, "scared"], [1.1, "run"], [1.9, "scared"]], "expr": "scared"}, PLOY={"mo": [[0, "idle"], [1.8, "point"]], "expr": "angry"})), sfx=[(0.0, "heart")])
sh([("SHADE", "ใคร ขยับ", "ใคร... ขยับ...")],
   dict(cam="pov:SHADE", move="push", light="shadow", fill=6, ch=dict(SHADE={"z": -6, "to": None}, BOSS={"mo": "idle", "expr": "scared"}, PLOY={"mo": "idle", "expr": "scared"})),
   sfx=[(0.0, "ghost"), (0.2, "heart")], hold=1.0)
sh([("NARR", "ทุกคนกลั้นหายใจ", "ทุกคนกลั้นหายใจ...")],
   dict(cam=ALL + ":0:10", move="static", light="shadow", fill=60, ch=dict(SHADE={"hide": True})), sfx=[(0.0, "heart")], hold=.3, mn=2.5)
# SC07 รอด... หรือยัง
sh([("WORK", "ไฟติดแล้ว มัน ไปแล้ว", "ไฟติดแล้ว...\nมัน... ไปแล้ว 😮‍💨")],
   dict(cam=ALL + ":6:6", move="pull", light="office",
        ch=dict(WORK={"mo": "sad", "expr": "sad"}, BOSS={"mo": "crying", "expr": "cry"}, PLOY={"mo": "sad", "expr": "sad"}, MINT={"mo": "idle", "expr": "scared"})), sfx=[(0.0, "whoosh")])
sh([("MINT", "พี่ๆ ในไลฟ์ ข้างหลังหนู มีคนยืนอยู่", "พี่ๆ... ในไลฟ์\nข้างหลังหนู มีคนยืนอยู่")],
   dict(cam="mcu:MINT", move="push", keep=["SHADE"], insert=[1.0, 3.0], phone=dict(view=99, name="ผู้เฝ้าดู", chat=[["ผู้เฝ้าดู", "ยังไม่ไป"], ["ผู้เฝ้าดู", "ยังไม่ไป"], ["ผู้เฝ้าดู", "หันหลังสิ"]]),
        ch=dict(MINT={"mo": "nervous", "expr": "scared", "hold": "phone"}, SHADE={"hide": False, "x": 4.4, "z": 4.4, "ry": 0, "expr": "normal"})), sfx=[(0.3, "ding"), (1.2, "heart")], hold=.8)
sh([("SHADE", "เจอแล้ว", "เจอแล้ว...")],
   dict(cam="fit:SHADE:0:2:.45", move="push", light="red", phone=None, glitch=.8, ch=dict(MINT={"mo": "shocked", "expr": "shock", "hold": None, "ry": 3.14}, SHADE={"expr": "smile"})),
   sfx=[(0.0, "hit"), (0.1, "glitch")], hold=1.0)
# SC08 ปิดท้าย
sh([("NARR", "กฎข้อแรก ทำให้พวกเขารอดมาได้ แต่ชั้นนี้ยังมีกฎอีกยี่สิบสามข้อ", "กฎข้อแรกทำให้พวกเขารอด...\nแต่ชั้นนี้ยังมีกฎอีก 23 ข้อ")],
   dict(cam="corridor", move="pull", light="red", glitch=0, ch=dict(SHADE={"hide": True})), sfx=[(0.0, "rumble")])
sh([("NARR", "ถ้าเป็นคุณ ไฟกะพริบแล้ว จะวิ่ง หรือยืนนิ่ง คอมเมนต์เลย แล้วกดติดตาม รอกฎข้อที่สอง", "ถ้าเป็นคุณ ไฟกะพริบ... วิ่ง หรือ ยืนนิ่ง?\nคอมเมนต์เลย 👇 กดติดตาม รอกฎข้อที่ 2")],
   dict(cam="wide", move="pull", light="red", end=["EP.02", "กฎข้อที่ 2", "เร็วๆ นี้"]), hold=1.6)
