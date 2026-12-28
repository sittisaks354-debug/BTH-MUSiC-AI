"""ถ้า... ใครจะรอด? ภาค 2: "ถ้าไฟดับทั้งเมือง 7 วัน ใครจะรอด?" (คลิปยาว 2-3 นาที แนวตั้ง)
    python3 lift/make_lift.py blackout1 episodes/blackout1.py
ฉาก: ห้องคอนโด (lift/engine.js set='room') / ผู้รอดภาคนี้ = ต้น (แก้ตัวจากภาค 1)
ความรู้ในคลิป (ตรวจแล้ว ตามคำแนะนำ USDA / หน่วยงานรับมือภัยพิบัติ):
- ตู้เย็นที่ไม่เปิดเก็บความเย็นได้ราว 4 ชม. ช่องฟรีซที่ของเต็มราว 48 ชม. ยิ่งเปิดบ่อย ความเย็นยิ่งหาย
- อาหารสดที่อุ่นเกิน 4°C นานกว่า 2 ชม. เสี่ยงเสีย ห้ามชิมเพื่อเช็ก ถ้าไม่แน่ใจให้ทิ้ง
- ห้ามใช้เตาถ่าน/เครื่องปั่นไฟในห้องปิด: คาร์บอนมอนอกไซด์ไม่มีสี ไม่มีกลิ่น ทำให้หมดสติได้
- ไฟดับใช้ไฟฉายดีกว่าเทียน ถ้าจุดเทียนห้ามทิ้งไว้ตอนหลับ/ห่างผ้าม่าน (สาเหตุไฟไหม้บ้านช่วงไฟดับ)
- ตึกสูงใช้ปั๊มไฟฟ้าส่งน้ำ ไฟดับนานน้ำอาจไม่ไหล ควรรองน้ำสำรองไว้ก่อน
"""
import importlib.util, os
_s = importlib.util.spec_from_file_location("lift1", os.path.join(os.path.dirname(__file__), "lift1.py"))
L1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(L1)
SPEED = 1.0
setup = L1.setup

SHOTS = []
def sh(spk, say, txt, v=None, sfx=(), hold=0.0, mn=0.5):
    SHOTS.append(dict(name=f"s{len(SHOTS)}", min=mn, lead=0.1, hold=hold, lines=[(spk, say, txt, None, None)],
                      sfx=list(sfx), v=v or {}))
CNT = 3.2
CLK = [(0.6, "clock"), (1.6, "clock"), (2.6, "clock"), (3.5, "drumroll")]
DARK = dict(light=0, mode="dark", city=0)

# ---------- เปิด ----------
sh("NARR", "ถ้าไฟดับทั้งเมือง เจ็ดวัน ใครจะรอด", "",
   dict(set="room", title=["ถ้าไฟดับทั้งเมือง 7 วัน", "ใครจะรอด?"], **DARK, shake=10, flash=.7, candle=None,
        ch=dict(WORK={"pose": "panic", "expr": "scared"}, PLOY={"pose": "stand", "expr": "shock"},
                BOSS={"pose": "stand", "expr": "shock"}, MINT={"pose": "phone", "expr": "shock", "phoneGlow": 1})),
   sfx=[(0.0, "boom"), (0.05, "thud")], hold=0.3)
sh("NARR", "สี่คนเดิม จากภาคติดลิฟต์ ตอนนี้ อยู่ห้องเดียวกัน ทั้งเมืองมืดสนิท", "4 คนเดิมจากภาคติดลิฟต์\nทั้งเมืองมืดสนิท 🌃",
   dict(ch=dict(WORK={"pose": "stand", "expr": "scared"}, MINT={"pose": "phone", "expr": "normal", "phoneGlow": 1})))
sh("NARR", "พลอย คนรอดภาคที่แล้ว", "พลอย = ผู้รอดภาคที่แล้ว 🏆", dict(cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "smug"})), sfx=[(0.0, "whoosh")])
sh("NARR", "ต้น ตกรอบแรก ภาคที่แล้ว", "ต้น = ตกรอบแรกภาคที่แล้ว 😭", dict(cam="WORK", ch=dict(PLOY={"pose": "stand", "expr": "normal"}, WORK={"pose": "stand", "expr": "sad"})), sfx=[(0.0, "whoosh")])
sh("WORK", "ภาคนี้ผมเตรียมตัวมาแล้ว ไม่ตกรอบแน่นอน", "ภาคนี้ผมเตรียมตัวมาแล้ว!\nไม่ตกรอบแน่นอน 😤", dict(cam="WORK", ch=dict(WORK={"pose": "point", "expr": "determined"})))
sh("NARR", "พี่บอส ยังมั่นใจเหมือนเดิม", "พี่บอส = ยังมั่นใจเหมือนเดิม 😎", dict(cam="BOSS", ch=dict(WORK={"pose": "stand", "expr": "determined"}, BOSS={"pose": "point", "expr": "smug"})), sfx=[(0.0, "whoosh")])
sh("NARR", "น้องมิ้น ไม่มีเน็ต เหมือนจะขาดใจ", "น้องมิ้น = ไม่มีเน็ต\nเหมือนจะขาดใจ 📵", dict(cam="MINT", ch=dict(BOSS={"pose": "stand", "expr": "normal"}, MINT={"pose": "breath", "expr": "breath", "phoneGlow": 0})), sfx=[(0.0, "whoosh")])
sh("NARR", "ทายไว้ก่อน ภาคนี้ ใครรอดคนสุดท้าย พิมพ์ชื่อในคอมเมนต์เลย", "ทายไว้ก่อน! ภาคนี้ใครรอด?\nพิมพ์ชื่อในคอมเมนต์เลย 👇",
   dict(title=["ภาคนี้ใครรอด?", "ทายเลย!"], ch=dict(MINT={"pose": "stand", "expr": "sad"})))

# ---------- ด่าน 1: ตู้เย็น ----------
sh("NARR", "ด่านที่หนึ่ง วันแรก ตู้เย็นดับ ของสดเต็มตู้", "ด่าน 1: วันแรก\nตู้เย็นดับ ของสดเต็มตู้!",
   dict(banner="ด่าน 1 · ตู้เย็นดับ", day=1, candle=[360, 1022], shake=6,
        ch=dict(PLOY={"pose": "stand", "expr": "normal"}, MINT={"pose": "stand", "expr": "shock"})),
   sfx=[(0.0, "sting"), (0.3, "whoosh")])
sh("MINT", "หนูขอเปิดดูทุกชั่วโมง ว่าไอติมละลายยัง", "หนูขอเปิดดูทุกชั่วโมง\nว่าไอติมละลายยัง 🍦",
   dict(fridge=1, cam="MINT", ch=dict(MINT={"pose": "point", "expr": "grin", "x": 820})), sfx=[(0.3, "creak")])
sh("BOSS", "ของจะเสีย งั้นพี่กินให้หมดตอนนี้เลย", "ของจะเสีย งั้นพี่กิน\nให้หมดตอนนี้เลย 🍗", dict(fridge=0, cam="BOSS", ch=dict(MINT={"pose": "stand", "expr": "normal", "x": 850}, BOSS={"pose": "cheer", "expr": "happy"})), sfx=[(0.2, "pop")])
sh("PLOY", "ปิดตู้ไว้เถอะ เปิดบ่อย ความเย็นหายหมด", "ปิดตู้ไว้เถอะ!\nเปิดบ่อย ความเย็นหายหมด", dict(ch=dict(BOSS={"pose": "stand", "expr": "smug"}, PLOY={"pose": "stand", "expr": "angry"})))
sh("WORK", "ผมรองน้ำใส่ถังไว้แล้ว เผื่อน้ำไม่ไหล", "ผมรองน้ำใส่ถังไว้แล้ว\nเผื่อน้ำไม่ไหล 🪣", dict(buckets=True, cam="WORK", ch=dict(WORK={"pose": "point", "expr": "smug", "x": 260})), sfx=[(0.2, "swish")])
sh("NARR", "สองวันต่อมา น้องมิ้นหยิบไก่ในตู้ มาดม แล้วชิมดูว่าเสียยัง", "2 วันต่อมา... มิ้นชิมไก่ในตู้\nว่าเสียยัง 🍗",
   dict(day=3, fridge=1, ch=dict(WORK={"pose": "stand", "expr": "normal", "x": 250}, MINT={"pose": "think", "expr": "grin", "x": 820})), sfx=[(0.0, "whoosh"), (0.8, "creak")])
sh("NARR", "ใครทำอันตรายที่สุด", "", dict(count=True, title=["ใครทำอันตรายที่สุด?", ""], fridge=0), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ น้องมิ้น ท้องเสียทั้งคืน", "คำตอบคือ... น้องมิ้น!\nท้องเสียทั้งคืน 🤢",
   dict(stamp="MINT", ch=dict(MINT={"pose": "sitout", "expr": "dizzy", "x": 860})), sfx=[(0.2, "thud"), (0.7, "trombone")])
sh("NARR", "ตู้เย็นที่ไม่เปิด เก็บความเย็นได้ราวสี่ชั่วโมง ช่องฟรีซที่ของเต็ม ได้ราวสองวัน แต่ยิ่งเปิด ความเย็นยิ่งหาย",
   "", dict(card="🧊 ปิดตู้ไว้ = เย็นได้ราว 4 ชม.\nช่องฟรีซของเต็ม ~2 วัน\nยิ่งเปิดบ่อย ยิ่งเสียเร็ว", cardCol="#7ec8ff",
            ch=dict(MINT={"pose": "sitout", "expr": "sad", "out": True, "x": 860})))
sh("NARR", "อาหารสดที่ไม่เย็น นานเกินสองชั่วโมง เสี่ยงเสีย ห้ามชิมเพื่อเช็ก ไม่แน่ใจให้ทิ้ง", "",
   dict(card="❌ ห้ามชิมเพื่อเช็กว่าเสียยัง\nไม่เย็นเกิน 2 ชม. = เสี่ยง\nไม่แน่ใจ ทิ้งเลย", cardCol="#ff6a5a"))
sh("MINT", "ไอติมก็ละลาย ไลฟ์ก็ไม่ได้ ชีวิตพังหมดแล้ว", "ไอติมก็ละลาย ไลฟ์ก็ไม่ได้\nชีวิตพังหมดแล้ว 😭", dict(cam="MINT"))
sh("BOSS", "เห็นไหม กินหมดตั้งแต่แรก ไม่มีอะไรเสีย", "เห็นไหม กินหมดตั้งแต่แรก\nไม่มีอะไรเสีย 😎", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "smug"})))
sh("PLOY", "แล้ววันที่สาม พี่จะกินอะไร", "...แล้ววันที่ 3 พี่จะกินอะไร", dict(ch=dict(BOSS={"pose": "stand", "expr": "shock"}, PLOY={"pose": "stand", "expr": "smug"})))

# ---------- ด่าน 2: เตาถ่าน ----------
sh("NARR", "ด่านที่สอง วันที่สี่ ทุกคนหิว", "ด่าน 2: วันที่ 4\nทุกคนหิวมาก!",
   dict(banner="ด่าน 2 · ทุกคนหิว", day=4, ch=dict(WORK={"pose": "sit", "expr": "sad", "x": 250}, PLOY={"pose": "stand", "expr": "sad"}, BOSS={"pose": "stand", "expr": "sad"})),
   sfx=[(0.0, "whoosh"), (0.3, "rumble")])
sh("BOSS", "พี่จัดหมูกระทะ เตาถ่าน ในห้องนี้แหละ ปิดหน้าต่างด้วย เดี๋ยวลมเข้า", "พี่จัดหมูกระทะเตาถ่าน\nในห้องนี้แหละ! ปิดหน้าต่างด้วย 🔥",
   dict(stove=[560, 1430], cam="BOSS", ch=dict(BOSS={"pose": "cheer", "expr": "grin"})), sfx=[(0.3, "pop"), (0.9, "swish")])
sh("WORK", "ผมกินปลากระป๋อง กับขนมปังแห้งก็พอ", "ผมกินปลากระป๋อง\nกับขนมปังแห้งก็พอ 🥫", dict(cam="WORK", ch=dict(WORK={"pose": "sit", "expr": "calm"})))
sh("PLOY", "ฉันไปกินข้างนอก แล้วจุดเทียนรอไว้ตรงหน้าต่าง", "ฉันออกไปกินข้างนอก\nจุดเทียนรอไว้ตรงหน้าต่าง 🕯️", dict(ch=dict(PLOY={"pose": "point", "expr": "calm"})))
sh("BOSS", "หอมจัง ทำไมพี่ง่วงๆ มึนๆ", "หอมจัง... ทำไมพี่\nง่วงๆ มึนๆ 😵‍💫", dict(smoke=.6, shake=3, cam="BOSS", ch=dict(BOSS={"pose": "breath", "expr": "dizzy"})), sfx=[(0.4, "creak")])
sh("NARR", "รอบนี้ ใครตกรอบ", "", dict(count=True, title=["รอบนี้ใครตกรอบ?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ พี่บอส ควันเตาถ่าน ทำให้หมดสติ", "คำตอบคือ... พี่บอส!\nควันเตาถ่านทำให้หมดสติ 😵",
   dict(stamp="BOSS", ch=dict(BOSS={"pose": "faint", "expr": "dizzy", "x": 720})), sfx=[(0.3, "thud"), (0.7, "trombone")])
sh("NARR", "เตาถ่าน และเครื่องปั่นไฟ ปล่อยก๊าซคาร์บอนมอนอกไซด์ ไม่มีสี ไม่มีกลิ่น ทำให้หมดสติได้โดยไม่รู้ตัว", "",
   dict(card="☠️ เตาถ่าน/เครื่องปั่นไฟ ในห้องปิด\nปล่อยก๊าซ CO ไม่มีสี ไม่มีกลิ่น\nหมดสติได้ไม่รู้ตัว", cardCol="#ff6a5a",
        ch=dict(BOSS={"pose": "faint", "expr": "dizzy", "out": True, "x": 720})))
sh("NARR", "ห้ามใช้ในห้องเด็ดขาด ต้องใช้ข้างนอก ที่อากาศถ่ายเท", "", dict(card="✅ ใช้นอกอาคารเท่านั้น\nที่อากาศถ่ายเท", cardCol="#7ee08a", stove=None, smoke=0), sfx=[(0.0, "ding")])
sh("WORK", "ผมเปิดหน้าต่าง แล้วลากพี่บอส ออกไปตากลมแล้วครับ", "ผมเปิดหน้าต่าง แล้วลากพี่บอส\nออกไปตากลมแล้วครับ 💨", dict(cam="WORK", ch=dict(WORK={"pose": "point", "expr": "determined"})), sfx=[(0.3, "whoosh")])
sh("BOSS", "หมูกระทะ ยังไม่ได้กินเลย", "หมูกระทะ... ยังไม่ได้กินเลย 🥲", dict(cam="BOSS", ch=dict(BOSS={"pose": "sitout", "expr": "sad", "out": True, "x": 720})))

# ---------- ด่าน 3: เทียน ----------
sh("NARR", "ด่านสุดท้าย วันที่หก คืนที่มืดที่สุด", "ด่าน 3: วันที่ 6\nคืนที่มืดที่สุด...",
   dict(banner="ด่าน 3 · คืนที่มืดที่สุด", day=6, candle=[360, 1022], ch=dict(PLOY={"pose": "stand", "expr": "calm"}, WORK={"pose": "stand", "expr": "normal"})),
   sfx=[(0.0, "sting"), (0.4, "clock")])
sh("PLOY", "ฉันเหนื่อยแล้ว ขอนอนเลย ไม่ต้องดับเทียนหรอก", "ฉันเหนื่อยแล้ว ขอนอนเลย\nไม่ต้องดับเทียนหรอก 😴", dict(ch=dict(PLOY={"pose": "sit", "expr": "calm"})))
sh("WORK", "ผมใช้ไฟฉายแทนเทียน แล้วฟังข่าว จากวิทยุใส่ถ่าน", "ผมใช้ไฟฉายแทนเทียน 🔦\nฟังข่าวจากวิทยุใส่ถ่าน 📻", dict(torch=[250, 1050], cam="WORK", ch=dict(WORK={"pose": "phone", "expr": "smug", "phoneGlow": 1})), sfx=[(0.2, "pop")])
sh("MINT", "หนูเพิ่งได้ยินว่า ข้างนอกมีจุดชาร์จแบต หนูไปก่อนนะ", "ได้ยินว่าข้างนอกมีจุดชาร์จแบต\nหนูไปก่อนนะ! 🏃‍♀️", dict(cam="MINT", ch=dict(MINT={"pose": "point", "expr": "grin", "out": True, "x": 860})))
sh("NARR", "ตีสาม ลมพัดผ้าม่าน มาโดนเปลวเทียน", "ตีสาม... ลมพัดผ้าม่าน\nมาโดนเปลวเทียน! 🔥",
   dict(fire=.5, mode="red", shake=8, torch=None, cam="PLOY", ch=dict(WORK={"pose": "stand", "expr": "normal", "x": 140}, PLOY={"pose": "sit", "expr": "calm"})),
   sfx=[(0.0, "whoosh"), (0.5, "rumble")])
sh("NARR", "ใครรอด", "", dict(count=True, title=["ใครรอด?", ""], fire=.8, countLabel="ใครรอด? พิมพ์ชื่อเลย!"), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ ต้น ส่วนพลอย ต้องหนีไฟ ออกจากห้อง กลางดึก", "คำตอบคือ... ต้น!\nพลอยต้องหนีไฟกลางดึก 🔥",
   dict(stamp="PLOY", fire=1, ch=dict(PLOY={"pose": "panic", "expr": "scared", "x": 480})), sfx=[(0.2, "boom"), (0.8, "trombone")])
sh("WORK", "ผมดับไฟ ด้วยถังน้ำที่รองไว้ วันแรกครับ", "ผมดับไฟด้วยถังน้ำ\nที่รองไว้วันแรกครับ! 🪣💦",
   dict(fire=0, mode="dark", flash=.5, cam="WORK", ch=dict(WORK={"pose": "cheer", "expr": "determined"}, PLOY={"pose": "sitout", "expr": "shock", "out": True, "x": 480})),
   sfx=[(0.1, "swish"), (0.4, "whoosh")])
sh("NARR", "ไฟดับ ใช้ไฟฉายดีกว่าเทียน ถ้าจำเป็นต้องจุด ห้ามวางใกล้ผ้าม่าน และห้ามทิ้งไว้ตอนหลับ", "",
   dict(card="🕯️ ไฟดับ ใช้ไฟฉายดีกว่าเทียน\nห้ามวางใกล้ผ้าม่าน\nห้ามทิ้งไว้ตอนหลับ", cardCol="#ffc94a", candle=None))
sh("NARR", "ส่วนตึกสูง ใช้ปั๊มไฟฟ้าส่งน้ำ ไฟดับนาน น้ำอาจไม่ไหล ต้องรองน้ำสำรองไว้ก่อน", "",
   dict(card="🏢 ตึกสูงใช้ปั๊มไฟฟ้าส่งน้ำ\nไฟดับนาน น้ำอาจไม่ไหล\nรองน้ำสำรองไว้ก่อน", cardCol="#7ec8ff"))

# ---------- จบ ----------
sh("NARR", "วันที่เจ็ด ไฟฟ้ากลับมา", "วันที่ 7... ไฟฟ้ากลับมา! ✨",
   dict(banner=None, day=7, light=1, mode="normal", city=1, flash=.6, ch=dict(WORK={"pose": "stand", "expr": "happy", "x": 250})),
   sfx=[(0.0, "ding"), (0.3, "sparkle")])
sh("NARR", "ผู้รอดชีวิต คือ ต้น", "ผู้รอดชีวิต = ต้น! 🏆", dict(stamp="WORK", win=True, cam="WORK", ch=dict(WORK={"pose": "cheer", "expr": "happy"})), sfx=[(0.2, "applause")])
sh("WORK", "ภาคที่แล้วตกรอบแรก ภาคนี้แก้ตัวได้แล้ว", "ภาคที่แล้วตกรอบแรก\nภาคนี้แก้ตัวได้แล้ว! 😭🏆", dict(cam="WORK"))
sh("PLOY", "ครั้งหน้า ฉันขอเอาคืน", "ครั้งหน้า ฉันขอเอาคืน 😤", dict(cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "angry", "out": False, "x": 445})))
sh("NARR", "สรุป ไฟดับนาน ทำสามข้อ", "",
   dict(card="สรุป ไฟดับนาน ทำ 3 ข้อ\n1. ปิดตู้เย็นไว้ ไม่เปิดบ่อย\n2. ห้ามใช้เตาถ่านในห้อง\n3. ใช้ไฟฉาย + รองน้ำสำรอง", cardCol="#7ee08a",
        ch=dict(WORK={"pose": "stand", "expr": "happy"}, PLOY={"pose": "stand", "expr": "normal"})), hold=1.6)
sh("NARR", "ใครทายต้นถูก พิมพ์ว่า รอด แล้วภาคหน้า หลงป่าสามวัน หรือน้ำท่วมออฟฟิศ คอมเมนต์เลย", "",
   dict(card="ทายถูก พิมพ์ \"รอด\" 👇\nภาคหน้าเอาอะไรดี?\n🌲 หลงป่า  🌊 น้ำท่วมออฟฟิศ", cardCol="#ffc94a",
        title=["ภาคหน้า...", "เอาอะไรดี?"]), sfx=[(0.0, "pop")], hold=1.4)
