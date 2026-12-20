"""ถ้า... ใครจะรอด? ภาค 1: "ถ้าติดลิฟต์ 24 ชม. ใครจะรอด?" (คลิปยาว 2-3 นาที แนวตั้ง)
    python3 lift/make_lift.py lift1 episodes/lift1.py
ภาพ: lift/engine.js (ลิฟต์ตัดขวาง โทนหนัง) / เสียง: ระบบเดิม (make_office_v3 + neural_voice)
ต้นคลิป: เฉลยปริศนาคลิปที่แล้ว "ยิ่งตาก ยิ่งเปียก" = ผ้าเช็ดตัว
ความรู้ในคลิป (ตรวจแล้ว):
- งัดประตูปีนออกเองอันตรายที่สุด (ลิฟต์อาจขยับ / พลัดตกช่องลิฟต์) ที่ถูกคือกดปุ่มฉุกเฉินแล้วรอ
- ตู้ลิฟต์ไม่ได้ปิดสนิท มีช่องระบายอากาศ อากาศไม่หมด แต่ตื่นตระหนกแล้วหายใจเร็วจนเวียนหัวได้
- ลิฟต์แขวนด้วยสลิงหลายเส้น แต่ละเส้นรับน้ำหนักได้ทั้งตู้ + เบรกฉุกเฉินจับราง
- กระโดดตอนลิฟต์ตกไม่ช่วย เพราะต้องกระโดดขึ้นเร็วเท่าความเร็วที่ตก
"""
import importlib.util, os
_s = importlib.util.spec_from_file_location("r4", os.path.join(os.path.dirname(__file__), "riddles4.py"))
R4 = importlib.util.module_from_spec(_s); _s.loader.exec_module(R4)
SPEED = 1.0


def setup(O):
    R4.setup(O)                                    # ได้เสียง SFX (กลองรัว/ทรอมโบน/ปรบมือ) + เพลงเกมโชว์
    O.GAP, O.TAIL = 0.18, 0.15
    PRES = "equalizer=f=180:t=q:w=1:g=2,equalizer=f=4500:t=q:w=1.5:g=3,acompressor=threshold=-18dB:ratio=3:attack=3:release=60"
    C = O.neural_voice.CAST
    C["NARR"] = ("th-TH-NiwatNeural", "-6Hz", "+2%", PRES + ",aecho=0.8:0.5:30:0.08")
    C["WORK"] = ("th-TH-NiwatNeural", "+10Hz", "+8%", PRES)
    C["BOSS"] = ("th-TH-NiwatNeural", "-18Hz", "-2%", PRES)
    C["PLOY"] = ("th-TH-PremwadeeNeural", "+0Hz", "+4%", PRES)
    C["MINT"] = ("th-TH-PremwadeeNeural", "+30Hz", "+12%", PRES)
    m0 = O.music
    O.music = lambda dur: m0(dur) * 0.45


SHOTS = []
def sh(spk, say, txt, v=None, sfx=(), hold=0.0, mn=0.5):
    SHOTS.append(dict(name=f"s{len(SHOTS)}", min=mn, lead=0.1, hold=hold, lines=[(spk, say, txt, None, None)],
                      sfx=list(sfx), v=v or {}))
CNT = 3.2   # เวลานับถอยหลังให้คนดูคิด

# ---------- เปิด ----------
sh("NARR", "ถ้าติดลิฟต์ ยี่สิบสี่ชั่วโมง ใครจะรอด", "",
   dict(title=["ถ้าติดลิฟต์ 24 ชม.", "ใครจะรอด?"], light=1, mode="normal", shake=10, flash=.5,
        ch=dict(WORK={"pose": "panic", "expr": "scared"}, PLOY={"pose": "stand", "expr": "shock"},
                BOSS={"pose": "stand", "expr": "shock"}, MINT={"pose": "stand", "expr": "shock"})),
   sfx=[(0.0, "boom"), (0.05, "thud")], hold=0.3)
sh("PLOY", "เฉลยคลิปที่แล้วก่อน อะไรเอ่ย ยิ่งตากยิ่งเปียก คือผ้าเช็ดตัว", "เฉลยคลิปที่แล้ว!\nยิ่งตาก ยิ่งเปียก = ผ้าเช็ดตัว",
   dict(prev="เฉลยคลิปที่แล้ว: ผ้าเช็ดตัว 🧺", ch=dict(WORK={"pose": "stand", "expr": "normal"}, PLOY={"pose": "point", "expr": "happy"},
        BOSS={"pose": "stand", "expr": "normal"}, MINT={"pose": "stand", "expr": "normal"})), sfx=[(0.0, "ding")])
sh("NARR", "สี่คนนี้ ติดอยู่ในลิฟต์ ชั้นสิบเจ็ด", "4 คนนี้ ติดอยู่ในลิฟต์\nชั้น 17", dict(ch=dict(PLOY={"pose": "stand", "expr": "normal"})))
sh("NARR", "ต้น สายตื่นตูม", "ต้น = สายตื่นตูม 😱", dict(cam="WORK", ch=dict(WORK={"pose": "panic", "expr": "scared"})), sfx=[(0.0, "whoosh")])
sh("NARR", "พลอย สายใจเย็น", "พลอย = สายใจเย็น 😌", dict(cam="PLOY", ch=dict(WORK={"pose": "stand", "expr": "normal"}, PLOY={"pose": "stand", "expr": "calm"})), sfx=[(0.0, "whoosh")])
sh("NARR", "พี่บอส มั่นใจเกินร้อย", "พี่บอส = มั่นใจเกินร้อย 😎", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "smug"})), sfx=[(0.0, "whoosh")])
sh("NARR", "และน้องมิ้น เด็กฝึกงาน ติดโซเชียล", "น้องมิ้น = เด็กฝึกงาน\nติดโซเชียล 📱", dict(cam="MINT", ch=dict(BOSS={"pose": "stand", "expr": "normal"}, MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})), sfx=[(0.0, "whoosh")])
sh("NARR", "ทายไว้ก่อน ใครจะรอดเป็นคนสุดท้าย พิมพ์ชื่อในคอมเมนต์เลย", "ทายไว้ก่อน! ใครรอดคนสุดท้าย?\nพิมพ์ชื่อในคอมเมนต์เลย 👇",
   dict(title=["ใครรอดคนสุดท้าย?", "ทายเลย!"]))

# ---------- ด่าน 1 ----------
sh("NARR", "ด่านที่หนึ่ง ลิฟต์ค้างกะทันหัน ไฟดับ", "ด่าน 1: ลิฟต์ค้างกะทันหัน\nไฟดับ!",
   dict(banner="ด่าน 1 · ลิฟต์ค้าง ไฟดับ!", light=0, mode="red", alarmBtn=True, shake=14, flash=.6,
        ch=dict(WORK={"pose": "panic", "expr": "scared"}, PLOY={"pose": "stand", "expr": "shock"}, BOSS={"pose": "stand", "expr": "shock"},
                MINT={"pose": "stand", "expr": "shock", "phoneGlow": 0})),
   sfx=[(0.0, "boom"), (0.1, "rumble"), (0.6, "sting")])
sh("WORK", "ไม่ได้แล้ว ผมจะงัดประตู ปีนออกไปเอง", "ไม่ได้แล้ว!\nผมจะงัดประตูปีนออกเอง", dict(mode="dark", ch=dict(WORK={"pose": "pry", "expr": "scared", "x": 270})), sfx=[(0.3, "creak")])
sh("BOSS", "ไม่ต้องตกใจ เดี๋ยวพี่กระโดดแรงๆ ลิฟต์จะได้ทำงาน", "ไม่ต้องตกใจ! เดี๋ยวพี่กระโดดแรงๆ\nลิฟต์จะได้ทำงาน 💪",
   dict(ch=dict(BOSS={"pose": "jump", "expr": "determined"})), sfx=[(0.5, "thud"), (1.0, "thud"), (1.5, "thud")])
sh("PLOY", "พี่บอส หยุดกระโดดเถอะ เดี๋ยวลิฟต์ค้างหนักกว่าเดิม", "พี่บอส หยุดกระโดดเถอะ!\nเดี๋ยวค้างหนักกว่าเดิม", dict(ch=dict(PLOY={"pose": "stand", "expr": "angry"})))
sh("MINT", "เดี๋ยวหนูไลฟ์สดก่อนนะ ยอดวิวต้องพุ่ง", "เดี๋ยวหนูไลฟ์สดก่อนนะ\nยอดวิวต้องพุ่ง 📱", dict(torch=[850, 960], ch=dict(BOSS={"pose": "stand", "expr": "determined"}, MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})))
sh("PLOY", "ฉันกดปุ่มฉุกเฉิน แล้วโทรหา รปภ. ให้มาช่วย", "ฉันกดปุ่มฉุกเฉิน 🔔\nแล้วโทรหา รปภ.", dict(ch=dict(PLOY={"pose": "phone", "expr": "calm"})), sfx=[(0.2, "pop")])
sh("NARR", "ใครทำอันตรายที่สุด", "", dict(count=True, title=["ใครทำอันตรายที่สุด?", ""]), sfx=[(0.6, "clock"), (1.6, "clock"), (2.6, "clock"), (3.5, "drumroll")], hold=CNT)
sh("NARR", "คำตอบคือ ต้น", "คำตอบคือ... ต้น!", dict(stamp="WORK", ch=dict(WORK={"pose": "stand", "expr": "shock", "x": 270})), sfx=[(0.6, "trombone")])
sh("NARR", "การงัดประตูปีนออกเอง อันตรายที่สุด เพราะลิฟต์อาจขยับกะทันหัน และอาจพลัดตกลงไปในช่องลิฟต์",
   "", dict(card="❌ ห้ามงัดประตูปีนออกเอง\nลิฟต์อาจขยับกะทันหัน\nอาจพลัดตกช่องลิฟต์", cardCol="#ff6a5a", ch=dict(WORK={"pose": "sitout", "expr": "sad", "out": True, "x": 150})))
sh("NARR", "ที่ถูกคือ กดปุ่มฉุกเฉิน แล้วรอเจ้าหน้าที่", "", dict(card="✅ กดปุ่มฉุกเฉิน\nแล้วรอเจ้าหน้าที่", cardCol="#7ee08a", cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "happy"})), sfx=[(0.0, "ding")])
sh("WORK", "ผมแค่อยากกลับบ้าน", "ผมแค่อยากกลับบ้าน 😭", dict(cam="WORK", ch=dict(PLOY={"pose": "stand", "expr": "calm"})))
sh("BOSS", "เห็นไหม ฟังพี่ก็ไม่ตกรอบแล้ว", "เห็นไหม ฟังพี่\nก็ไม่ตกรอบแล้ว 😎", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "smug"})))
sh("PLOY", "พี่ก็กระโดดเหมือนกันนะ", "...พี่ก็กระโดดเหมือนกันนะ", dict(ch=dict(PLOY={"pose": "stand", "expr": "normal"}, BOSS={"pose": "stand", "expr": "shock"})))

# ---------- ด่าน 2 ----------
sh("NARR", "ด่านที่สอง ผ่านไปสามชั่วโมง ยังไม่มีใครมา", "ด่าน 2: ผ่านไป 3 ชั่วโมง\nยังไม่มีใครมา...",
   dict(banner="ด่าน 2 · ผ่านไป 3 ชั่วโมง", clock="03:00", mode="dark", ch=dict(PLOY={"pose": "sit", "expr": "calm"}, MINT={"pose": "phone", "expr": "normal", "phoneGlow": 1})),
   sfx=[(0.0, "whoosh"), (0.3, "clock"), (0.8, "clock")])
sh("BOSS", "อากาศกำลังจะหมด ทุกคนห้ามหายใจ", "อากาศกำลังจะหมด!\nทุกคนห้ามหายใจ!", dict(shake=4, cam="BOSS", ch=dict(BOSS={"pose": "breath", "expr": "breath"})))
sh("MINT", "หนูเปิดไฟฉาย เล่นเกมรอ แบตเหลือสามเปอร์เซ็นต์", "หนูเปิดไฟฉายเล่นเกมรอ\nแบตเหลือ 3% 🔋", dict(torch=[850, 960], ch=dict(MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})), sfx=[(0.3, "pop")])
sh("PLOY", "ฉันนั่งพัก หายใจช้าๆ ปิดมือถือไว้ประหยัดแบต", "ฉันนั่งพัก หายใจช้าๆ\nปิดมือถือประหยัดแบต 🧘", dict(torch=None, ch=dict(PLOY={"pose": "sit", "expr": "calm"})))
sh("WORK", "ผมมีมาม่าหนึ่งซอง แต่ไม่มีน้ำร้อน", "ผมมีมาม่า 1 ซอง\nแต่ไม่มีน้ำร้อน 🍜", dict(cam="WORK"))
sh("PLOY", "แกตกรอบแล้ว เงียบไปเลย", "แกตกรอบแล้ว เงียบไปเลย", dict(ch=dict(PLOY={"pose": "sit", "expr": "angry"})))
sh("NARR", "รอบนี้ ใครตกรอบ", "", dict(count=True, title=["รอบนี้ใครตกรอบ?", ""]), sfx=[(0.6, "clock"), (1.6, "clock"), (2.6, "clock"), (3.5, "drumroll")], hold=CNT)
sh("NARR", "คำตอบคือ พี่บอส ตกใจจนเป็นลมเอง", "คำตอบคือ... พี่บอส!\nตกใจจนเป็นลมเอง 😵",
   dict(stamp="BOSS", ch=dict(BOSS={"pose": "faint", "expr": "dizzy", "x": 690})), sfx=[(0.3, "thud"), (0.7, "trombone")])
sh("NARR", "ตู้ลิฟต์ไม่ได้ปิดสนิท มีช่องระบายอากาศ อากาศไม่หมดง่ายๆ", "", dict(card="💨 ลิฟต์มีช่องระบายอากาศ\nอากาศไม่หมดง่ายๆ", cardCol="#7ec8ff"))
sh("NARR", "แต่ยิ่งตื่นตกใจ ยิ่งหายใจเร็ว จนเวียนหัว เป็นลมได้", "", dict(card="😵 ยิ่งตกใจ ยิ่งหายใจเร็ว\nเวียนหัว เป็นลมได้", cardCol="#ffc94a", ch=dict(BOSS={"pose": "faint", "expr": "dizzy", "out": True, "x": 690})))
sh("MINT", "แบตหมดแล้ว ไลฟ์ตัด คนดูหายหมดเลย", "แบตหมดแล้ว! ไลฟ์ตัด\nคนดูหายหมดเลย 😭", dict(cam="MINT", torch=None, ch=dict(MINT={"pose": "stand", "expr": "sad", "phoneGlow": 0})))

# ---------- ด่าน 3 ----------
sh("NARR", "ด่านสุดท้าย ลิฟต์สั่น แล้วร่วงลงไปนิดนึง", "ด่าน 3: ลิฟต์สั่น\nแล้วร่วงลงไปนิดนึง!",
   dict(banner="ด่าน 3 · ลิฟต์ร่วง!", mode="red", shake=22, drop=True, flash=.4,
        ch=dict(PLOY={"pose": "stand", "expr": "shock"}, MINT={"pose": "panic", "expr": "scared"}, WORK={"pose": "sitout", "expr": "shock", "out": True, "x": 150})),
   sfx=[(0.0, "boom"), (0.1, "rumble"), (0.4, "creak")])
sh("MINT", "ลิฟต์ตกแล้ว หนูจะกระโดด ตอนมันกระแทกพื้น", "ลิฟต์ตกแล้ว! หนูจะกระโดด\nตอนมันกระแทกพื้น!", dict(mode="dark", ch=dict(MINT={"pose": "jump", "expr": "determined"})), sfx=[(0.6, "swish")])
sh("PLOY", "ฉันนั่งลง จับราวไว้ ตั้งสติ", "ฉันนั่งลง จับราวไว้\nตั้งสติ 🧘", dict(ch=dict(PLOY={"pose": "sit", "expr": "determined"}, MINT={"pose": "jump", "expr": "determined"})))
sh("BOSS", "กดทุกชั้นเลย ลิฟต์จะได้หยุด", "กดทุกชั้นเลย!\nลิฟต์จะได้หยุด!", dict(cam="BOSS", ch=dict(BOSS={"pose": "panic", "expr": "scared", "out": True, "x": 690})))
sh("PLOY", "พี่บอส พี่ตกรอบไปแล้ว นอนต่อเถอะ", "พี่บอส พี่ตกรอบไปแล้ว\nนอนต่อเถอะ 😑", dict(ch=dict(PLOY={"pose": "sit", "expr": "determined"}, BOSS={"pose": "faint", "expr": "dizzy", "out": True, "x": 690})))
sh("WORK", "ผมตกรอบไปแล้ว ขอดูเฉยๆ", "ผมตกรอบไปแล้ว\nขอดูเฉยๆ 🍿", dict(cam="WORK", ch=dict(WORK={"pose": "sitout", "expr": "grin", "out": True, "x": 150})))
sh("NARR", "ใครทำถูก", "", dict(count=True, title=["ใครทำถูก?", ""], countLabel="ใครรอด? พิมพ์ชื่อเลย!"), sfx=[(0.6, "clock"), (1.6, "clock"), (2.6, "clock"), (3.5, "drumroll")], hold=CNT)
sh("NARR", "คำตอบคือ พลอย ส่วนน้องมิ้น กระโดดหัวโขกเพดาน", "คำตอบคือ... พลอย!\nน้องมิ้นกระโดดหัวโขกเพดาน 💥",
   dict(stamp="MINT", ch=dict(MINT={"pose": "sitout", "expr": "dizzy", "x": 880})), sfx=[(0.2, "thud"), (0.8, "trombone")])
sh("NARR", "ลิฟต์แขวนด้วยสลิงหลายเส้น แต่ละเส้นรับน้ำหนักได้ทั้งตู้ และยังมีเบรกฉุกเฉิน จับรางไว้อีกชั้น", "",
   dict(card="🛗 ลิฟต์มีสลิงหลายเส้น\nเส้นเดียวก็รับได้ทั้งตู้\n+ เบรกฉุกเฉินจับราง", cardCol="#7ec8ff", ch=dict(MINT={"pose": "sitout", "expr": "dizzy", "out": True, "x": 880})))
sh("NARR", "ส่วนการกระโดด ไม่ช่วยเลย เพราะต้องกระโดดขึ้น ให้เร็วเท่ากับความเร็วที่ตก", "",
   dict(card="🦘 กระโดดไม่ช่วยเลย\nต้องเร็วเท่าความเร็วที่ตก", cardCol="#ffc94a"))
sh("NARR", "และการกดทุกปุ่มชั้น ก็ไม่ทำให้ลิฟต์หยุด เพราะเบรกฉุกเฉินทำงานเองอัตโนมัติ", "", dict(card="🔘 กดทุกชั้นไม่ช่วยให้หยุด\nเบรกฉุกเฉินทำงานเอง\nอัตโนมัติ", cardCol="#7ec8ff"))

# ---------- จบ ----------
sh("NARR", "ไม่นาน ช่างก็มาเปิดประตู", "ไม่นาน... ช่างก็มาเปิดประตู ✨",
   dict(banner=None, light=1, mode="normal", doorOpen=True, flash=.3, alarmBtn=False, ch=dict(PLOY={"pose": "stand", "expr": "happy"})),
   sfx=[(0.0, "ding"), (0.3, "sparkle")])
sh("NARR", "ผู้รอดชีวิต คือ พลอย", "ผู้รอดชีวิต = พลอย! 🏆", dict(stamp="PLOY", win=True, cam="PLOY", ch=dict(PLOY={"pose": "cheer", "expr": "happy"})), sfx=[(0.2, "applause")])
sh("PLOY", "เห็นไหม ใจเย็นอย่างเดียว ก็รอด", "เห็นไหม ใจเย็นอย่างเดียว\nก็รอด 😌", dict(ch=dict(PLOY={"pose": "point", "expr": "smug"})))
sh("WORK", "งั้นต่อไป ผมขอเดินบันไดยี่สิบชั้น", "งั้นต่อไป ผมขอเดินบันได\n20 ชั้น 🥵", dict(cam="WORK", ch=dict(WORK={"pose": "stand", "expr": "sad", "out": False, "x": 230})))
sh("NARR", "สรุป ติดลิฟต์ต้องทำสามข้อ", "",
   dict(card="สรุป ติดลิฟต์ทำ 3 ข้อ\n1. กดปุ่มฉุกเฉิน/โทรขอช่วย\n2. ห้ามงัดประตูปีนออก\n3. ตั้งสติ หายใจช้าๆ", cardCol="#7ee08a",
        ch=dict(PLOY={"pose": "stand", "expr": "happy"})), hold=1.6)
sh("NARR", "ใครทายพลอยถูก พิมพ์ว่า รอด แล้วภาคหน้า อยากให้ติดอยู่ที่ไหน ไฟดับทั้งเมือง หรือหลงป่า คอมเมนต์เลย", "",
   dict(card="ทายถูก พิมพ์ \"รอด\" 👇\nภาคหน้าติดที่ไหนดี?\n⚡ ไฟดับทั้งเมือง  🌲 หลงป่า", cardCol="#ffc94a",
        title=["ภาคหน้า...", "ติดที่ไหนดี?"]), sfx=[(0.0, "pop")], hold=1.4)
