"""ถ้า... ใครจะรอด? ภาค 3: "ถ้าหลงป่า 3 วัน ใครจะรอด?" (คลิปยาว 2-3 นาที แนวตั้ง)
    python3 lift/make_lift.py forest1 episodes/forest1.py
ฉาก: ป่า (lift/engine.js set='forest') / ผู้รอดภาคนี้ = น้องมิ้น (พลิกโผ)
ความรู้ในคลิป (คำแนะนำเดินป่า/หน่วยกู้ภัยทั่วไป):
- หลงป่า: หยุดอยู่กับที่ ตั้งสติ (หลัก STOP) อย่าเดินมั่ว ยิ่งเดินยิ่งห่างจุดที่ทีมค้นหาจะตามหา
- กฎเลข 3: ขาดอากาศ ~3 นาที / ที่กำบังในอากาศโหด ~3 ชม. / ขาดน้ำ ~3 วัน / ขาดอาหาร ~3 สัปดาห์
- น้ำลำธารใสก็อาจมีเชื้อโรค/พยาธิ ต้องต้มให้เดือดก่อนดื่ม
- ห้ามกินเห็ดป่าที่ไม่รู้จัก เห็ดพิษบางชนิดหน้าตาคล้ายเห็ดกินได้ อาหารสำคัญน้อยกว่าน้ำ
- ขอความช่วยเหลือ: สัญญาณชุด 3 ครั้ง (นกหวีด/แสงไฟ) = ขอความช่วยเหลือ, ทำ SOS ในที่โล่ง, ประหยัดแบตมือถือ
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

# ---------- เปิด ----------
sh("NARR", "ถ้าหลงป่า สามวัน ใครจะรอด", "",
   dict(set="forest", title=["ถ้าหลงป่า 3 วัน", "ใครจะรอด?"], light=0, mode="dark", shake=10, flash=.6,
        ch=dict(WORK={"pose": "panic", "expr": "scared"}, PLOY={"pose": "stand", "expr": "shock"},
                BOSS={"pose": "stand", "expr": "shock"}, MINT={"pose": "phone", "expr": "shock", "phoneGlow": 1})),
   sfx=[(0.0, "boom"), (0.05, "thud")], hold=0.3)
sh("NARR", "ภาคก่อน พลอยรอด แล้วก็ต้นรอด ภาคนี้ จะเป็นใคร", "ภาค 1 พลอยรอด · ภาค 2 ต้นรอด\nภาคนี้จะเป็นใคร? 🤔",
   dict(ch=dict(WORK={"pose": "stand", "expr": "smug"}, PLOY={"pose": "stand", "expr": "smug"}, MINT={"pose": "phone", "expr": "normal", "phoneGlow": 1})))
sh("NARR", "สี่คนนี้ ไปเดินป่าทีมบิวดิ้ง แล้วหลงทาง", "4 คนนี้ไปเดินป่าทีมบิวดิ้ง\nแล้วหลงทาง! 🌲", dict(ch=dict(BOSS={"pose": "point", "expr": "smug"})), sfx=[(0.0, "whoosh")])
sh("BOSS", "ไม่ต้องห่วง พี่เคยดูสารคดีเอาตัวรอด มาสามตอน", "ไม่ต้องห่วง! พี่เคยดู\nสารคดีเอาตัวรอดมา 3 ตอน 😎", dict(cam="BOSS"))
sh("PLOY", "ดูจบสักตอนไหมคะ", "ดูจบสักตอนไหมคะ 🤨", dict(ch=dict(PLOY={"pose": "stand", "expr": "smug"})))
sh("BOSS", "ดูแต่ตัวอย่าง", "...ดูแต่ตัวอย่าง 😅", dict(cam="BOSS", ch=dict(BOSS={"pose": "stand", "expr": "grin"})))
sh("MINT", "ไม่มีเน็ตเลย หนูจะตายแล้ว", "ไม่มีเน็ตเลย\nหนูจะตายแล้ว 📵", dict(cam="MINT", ch=dict(MINT={"pose": "breath", "expr": "breath", "phoneGlow": 0})))
sh("WORK", "ผมเอาขนมมาถุงเดียว กินหมดตั้งแต่ขึ้นรถแล้ว", "ผมเอาขนมมาถุงเดียว\nกินหมดตั้งแต่ขึ้นรถแล้ว 🍿", dict(cam="WORK", ch=dict(WORK={"pose": "stand", "expr": "sad"})))
sh("NARR", "ทายไว้ก่อน ภาคนี้ใครรอด พิมพ์ชื่อในคอมเมนต์เลย", "ทายไว้ก่อน! ภาคนี้ใครรอด?\nพิมพ์ชื่อในคอมเมนต์เลย 👇",
   dict(title=["ภาคนี้ใครรอด?", "ทายเลย!"], ch=dict(MINT={"pose": "stand", "expr": "sad"}, BOSS={"pose": "stand", "expr": "normal"})))

# ---------- ด่าน 1: หลงทาง ----------
sh("NARR", "ด่านที่หนึ่ง ฟ้าเริ่มมืด หาทางกลับไม่เจอ", "ด่าน 1: ฟ้าเริ่มมืด\nหาทางกลับไม่เจอ!",
   dict(banner="ด่าน 1 · หลงทาง", day=1, shake=5, ch=dict(WORK={"pose": "panic", "expr": "scared"})), sfx=[(0.0, "sting"), (0.3, "whoosh")])
sh("BOSS", "ตามพี่มา พี่จำทางได้ เดินลึกเข้าไปอีกนิด เดี๋ยวก็เจอ", "ตามพี่มา! พี่จำทางได้\nเดินลึกเข้าไปอีกนิดก็เจอ 👉", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "determined"})))
sh("WORK", "ผมจะปีนต้นไม้ ตะโกนให้ดังที่สุด", "ผมจะปีนต้นไม้\nตะโกนให้ดังที่สุด! 📢", dict(cam="WORK", ch=dict(WORK={"pose": "jump", "expr": "scared"})), sfx=[(0.4, "swish")])
sh("PLOY", "หยุดก่อน อยู่กับที่ ตั้งสติ คนจะได้ตามหาเจอ", "หยุดก่อน! อยู่กับที่ ตั้งสติ\nทีมค้นหาจะได้ตามเจอ ✋", dict(ch=dict(WORK={"pose": "stand", "expr": "scared"}, PLOY={"pose": "point", "expr": "calm"})))
sh("MINT", "หนูส่งพิกัดให้แม่ ตอนสัญญาณขึ้นขีดเดียว แล้วปิดเครื่องประหยัดแบต", "หนูส่งพิกัดให้แม่ตอนสัญญาณขึ้น 1 ขีด\nแล้วปิดเครื่องประหยัดแบต 🔋",
   dict(cam="MINT", ch=dict(MINT={"pose": "phone", "expr": "determined", "phoneGlow": 1})), sfx=[(0.3, "pop")])
sh("BOSS", "พวกเธอรอไปเถอะ พี่ไปก่อนนะ", "พวกเธอรอไปเถอะ\nพี่ไปก่อนนะ 🚶", dict(cam="BOSS", ch=dict(MINT={"pose": "stand", "expr": "normal", "phoneGlow": 0}, BOSS={"pose": "point", "expr": "smug"})))
sh("NARR", "ใครทำอันตรายที่สุด", "", dict(count=True, title=["ใครทำอันตรายที่สุด?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ พี่บอส เดินหายเข้าป่าลึกไปเลย", "คำตอบคือ... พี่บอส!\nเดินหายเข้าป่าลึกไปเลย 🌲",
   dict(stamp="BOSS", ch=dict(BOSS={"pose": "stand", "expr": "shock", "out": True, "x": 990})), sfx=[(0.3, "whoosh"), (0.7, "trombone")])
sh("NARR", "หลงป่า ให้หยุดอยู่กับที่ ยิ่งเดินมั่ว ยิ่งห่างจากจุดที่ทีมค้นหาจะตามหา", "",
   dict(ch=dict(BOSS={"hide": True}), card="✋ หลงป่า = หยุดอยู่กับที่\nยิ่งเดินมั่ว ยิ่งห่างจุดที่\nทีมค้นหาจะตามหา", cardCol="#ff6a5a"))
sh("NARR", "หลักจำง่าย หยุด คิด สังเกต วางแผน", "", dict(card="✅ หยุด · คิด · สังเกต · วางแผน", cardCol="#7ee08a"), sfx=[(0.0, "ding")])
sh("BOSS", "ทุกคน พี่อยู่นี่ ได้ยินไหม", "(เสียงไกลๆ) ทุกคน~ พี่อยู่นี่!\nได้ยินไหม~ 🥲", dict(shake=3))
sh("WORK", "ได้ยินครับ แต่ไม่รู้ว่ามาจากทางไหน", "ได้ยินครับ...\nแต่ไม่รู้ว่ามาจากทางไหน 😅", dict(cam="WORK", ch=dict(WORK={"pose": "think", "expr": "grin"})))

# ---------- ด่าน 2: น้ำ ----------
sh("NARR", "ด่านที่สอง วันที่สอง แดดร้อน ทุกคนหิวน้ำ", "ด่าน 2: วันที่ 2\nแดดร้อน ทุกคนหิวน้ำ! 🥵",
   dict(banner="ด่าน 2 · หิวน้ำ", day=2, light=1, mode="normal", stream=True, ch=dict(WORK={"pose": "breath", "expr": "breath"}, PLOY={"pose": "stand", "expr": "sad"}, MINT={"pose": "stand", "expr": "sad"})),
   sfx=[(0.0, "whoosh"), (0.3, "sparkle")])
sh("WORK", "เจอลำธารแล้ว น้ำใสขนาดนี้ กินได้เลย", "เจอลำธารแล้ว!\nน้ำใสขนาดนี้ กินได้เลย 💦", dict(cam="WORK", ch=dict(WORK={"pose": "cheer", "expr": "happy"})), sfx=[(0.4, "swish")])
sh("PLOY", "ฉันก่อไฟไว้ เดี๋ยวต้มน้ำก่อนค่อยกิน", "ฉันก่อไฟไว้ 🔥\nต้มน้ำก่อนค่อยกิน", dict(campfire=[545, 1440], ch=dict(PLOY={"pose": "point", "expr": "calm"})), sfx=[(0.2, "pop")])
sh("MINT", "หนูรอน้ำต้ม ใช้ขวดน้ำเปล่าที่เหลือ เป็นภาชนะ", "หนูรอน้ำต้ม\nใช้ขวดน้ำที่เหลือเป็นภาชนะ 🍶", dict(cam="MINT", ch=dict(MINT={"pose": "think", "expr": "calm"})))
sh("BOSS", "พี่เจอน้ำตกแล้ว แต่หาทางกลับไม่เจอ", "(เสียงไกลๆ) พี่เจอน้ำตกแล้ว!\nแต่หาทางกลับไม่เจอ 🥲", dict(shake=3))
sh("NARR", "รอบนี้ ใครตกรอบ", "", dict(count=True, title=["รอบนี้ใครตกรอบ?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ ต้น ปวดท้อง ทั้งคืน", "คำตอบคือ... ต้น!\nปวดท้องทั้งคืน 🤢",
   dict(stamp="WORK", ch=dict(WORK={"pose": "sitout", "expr": "dizzy", "x": 230})), sfx=[(0.2, "thud"), (0.7, "trombone")])
sh("NARR", "น้ำลำธาร ใสแค่ไหน ก็อาจมีเชื้อโรค และพยาธิ ต้องต้มให้เดือดก่อนดื่ม", "",
   dict(card="💧 น้ำลำธารใสแค่ไหน\nก็อาจมีเชื้อโรค/พยาธิ\nต้องต้มให้เดือดก่อนดื่ม", cardCol="#7ec8ff", ch=dict(WORK={"pose": "sitout", "expr": "sad", "out": True, "x": 230})))
sh("NARR", "กฎเลขสาม ขาดน้ำได้ราวสามวัน แต่ขาดอาหารได้ราวสามสัปดาห์ น้ำจึงสำคัญกว่าอาหาร", "",
   dict(card="กฎเลข 3 ⏳\nขาดน้ำได้ ~3 วัน\nขาดอาหารได้ ~3 สัปดาห์", cardCol="#ffc94a"))
sh("WORK", "ภาคที่แล้วผมรอด ภาคนี้ผมแพ้ลำธาร", "ภาคที่แล้วผมรอด\nภาคนี้ผมแพ้ลำธาร 😭", dict(cam="WORK"))

# ---------- ด่าน 3: เห็ด + สัญญาณ ----------
sh("NARR", "ด่านสุดท้าย คืนที่สาม ทุกคนหิวมาก", "ด่าน 3: คืนที่ 3\nทุกคนหิวมาก...",
   dict(banner="ด่าน 3 · หิวจนตาลาย", day=3, light=0, mode="dark", stream=False, mush=True, ch=dict(PLOY={"pose": "stand", "expr": "sad"}, MINT={"pose": "stand", "expr": "normal"})),
   sfx=[(0.0, "sting"), (0.4, "rumble")])
sh("PLOY", "เห็ดพวกนี้ หน้าตาเหมือนในซูเปอร์ เก็บมาย่างกินดีกว่า", "เห็ดพวกนี้หน้าตาเหมือนในซูเปอร์\nเก็บมาย่างกินดีกว่า 🍄", dict(cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "grin"})))
sh("MINT", "หนูเอาก้อนหิน มาเรียงเป็นคำว่า เอสโอเอส ในที่โล่ง", "หนูเอาหินมาเรียงเป็น SOS\nในที่โล่ง 🪨", dict(sos=1, cam="MINT", ch=dict(MINT={"pose": "point", "expr": "determined"})), sfx=[(0.3, "thud"), (0.6, "thud"), (0.9, "thud")])
sh("MINT", "แล้วเปิดไฟฉาย กะพริบทีละสามครั้ง สัญญาณขอความช่วยเหลือ", "แล้วเปิดไฟฉายกะพริบทีละ 3 ครั้ง\nสัญญาณขอความช่วยเหลือ 🔦", dict(torch=[850, 960], ch=dict(MINT={"pose": "phone", "expr": "determined", "phoneGlow": 1})), sfx=[(0.2, "pop"), (0.5, "pop"), (0.8, "pop")])
sh("WORK", "ผมปวดท้องอยู่ ขอนอนดูเฉยๆ", "ผมปวดท้องอยู่\nขอนอนดูเฉยๆ 🍿", dict(cam="WORK"))
sh("NARR", "ใครรอด", "", dict(count=True, title=["ใครรอด?", ""], countLabel="ใครรอด? พิมพ์ชื่อเลย!"), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ น้องมิ้น ส่วนพลอย กินเห็ดพิษ อาเจียนทั้งคืน", "คำตอบคือ... น้องมิ้น!\nพลอยกินเห็ดพิษ 🤮",
   dict(stamp="PLOY", mush=False, ch=dict(PLOY={"pose": "sitout", "expr": "dizzy", "x": 430})), sfx=[(0.2, "thud"), (0.8, "trombone")])
sh("NARR", "ห้ามกินเห็ดป่าที่ไม่รู้จัก เห็ดพิษบางชนิด หน้าตาคล้ายเห็ดที่กินได้มาก", "",
   dict(card="🍄 ห้ามกินเห็ดป่าที่ไม่รู้จัก\nเห็ดพิษบางชนิด\nหน้าตาคล้ายเห็ดกินได้", cardCol="#ff6a5a", ch=dict(PLOY={"pose": "sitout", "expr": "sad", "out": True, "x": 430})))
sh("NARR", "สัญญาณชุดละสามครั้ง ทั้งนกหวีด และแสงไฟ หมายถึงขอความช่วยเหลือ", "",
   dict(card="🔦 สัญญาณชุดละ 3 ครั้ง\n(นกหวีด / แสงไฟ)\n= ขอความช่วยเหลือ", cardCol="#7ec8ff"))

# ---------- จบ ----------
sh("NARR", "ไม่นาน เฮลิคอปเตอร์ก็เห็นสัญญาณ", "ไม่นาน... ฮ. เห็นสัญญาณ! 🚁",
   dict(banner=None, heli=True, flash=.4, ch=dict(MINT={"pose": "cheer", "expr": "happy", "phoneGlow": 0})), sfx=[(0.0, "rumble"), (1.2, "sparkle")])
sh("NARR", "ผู้รอดชีวิต คือ น้องมิ้น", "ผู้รอดชีวิต = น้องมิ้น! 🏆", dict(stamp="MINT", win=True, cam="MINT", torch=None, campfire=[545, 1440]), sfx=[(0.2, "applause")])
sh("MINT", "ติดโซเชียล แต่รู้จักประหยัดแบตนะคะ", "ติดโซเชียล...\nแต่รู้จักประหยัดแบตนะคะ 😎🔋", dict(cam="MINT", ch=dict(MINT={"pose": "point", "expr": "smug"})))
sh("BOSS", "ทุกคน พี่ยังหลงอยู่นะ", "(เสียงไกลๆ) ทุกคน~\nพี่ยังหลงอยู่นะ!! 😭", dict(shake=3))
sh("PLOY", "ต่อไป ฉันขอดูเห็ด ในซูเปอร์อย่างเดียวพอ", "ต่อไปฉันขอดูเห็ด\nในซูเปอร์อย่างเดียวพอ 😵", dict(cam="PLOY", ch=dict(PLOY={"pose": "sitout", "expr": "sad", "out": True, "x": 430})))
sh("NARR", "สรุป หลงป่า ทำสามข้อ", "",
   dict(card="สรุป หลงป่า ทำ 3 ข้อ\n1. หยุดอยู่กับที่ ตั้งสติ\n2. ต้มน้ำก่อนดื่ม ห้ามกินเห็ดป่า\n3. SOS + สัญญาณ 3 ครั้ง", cardCol="#7ee08a",
        ch=dict(MINT={"pose": "stand", "expr": "happy"})), hold=1.6)
sh("NARR", "ใครทายน้องมิ้นถูก พิมพ์ว่า รอด แล้วภาคหน้า น้ำท่วมออฟฟิศ หรือติดเกาะ คอมเมนต์เลย", "",
   dict(card="ทายถูก พิมพ์ \"รอด\" 👇\nภาคหน้าเอาอะไรดี?\n🌊 น้ำท่วมออฟฟิศ  🏝️ ติดเกาะ", cardCol="#ffc94a",
        title=["ภาคหน้า...", "เอาอะไรดี?"]), sfx=[(0.0, "pop")], hold=1.4)
