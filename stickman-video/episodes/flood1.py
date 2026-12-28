"""ถ้า... ใครจะรอด? ภาค 4: "ถ้าน้ำท่วมออฟฟิศ ใครจะรอด?" (คลิปยาว 2-3 นาที แนวตั้ง)
    python3 lift/make_lift.py flood1 episodes/flood1.py
ฉาก: ออฟฟิศน้ำท่วม (lift/engine.js set='office') / ผู้รอดภาคนี้ = พี่บอส (พลิกโผ ครั้งแรกที่ทำถูก)
ความรู้ในคลิป (คำแนะนำรับมือน้ำท่วมทั่วไป / ปภ.):
- น้ำเริ่มเข้าอาคาร: สับคัทเอาท์/เบรกเกอร์ตัดไฟก่อน ห้ามจับปลั๊ก สายไฟ เครื่องใช้ไฟฟ้าขณะตัวเปียกหรือยืนในน้ำ (ไฟดูดเป็นอันตรายถึงชีวิต)
- น้ำไหลเชี่ยว แม้สูงแค่ราวข้อเท้า-เข่า (ประมาณ 15 ซม. ขึ้นไป) ก็ทำให้คนล้มได้ ห้ามลุยน้ำไหลแรง
- น้ำท่วมสกปรก มีเชื้อโรค เช่น ฉี่หนู (เลปโตสไปโรซิส) เข้าทางแผล ควรใส่รองเท้าบูท ล้างตัวให้สะอาด
- ห้ามใช้ลิฟต์ช่วงน้ำท่วม/ไฟฟ้าไม่แน่นอน ใช้บันไดหนีไฟ ขึ้นที่สูง
- โทรขอความช่วยเหลือ สายด่วน ปภ. 1784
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
sh("NARR", "ถ้าน้ำท่วมออฟฟิศ ใครจะรอด", "",
   dict(set="office", title=["ถ้าน้ำท่วมออฟฟิศ", "ใครจะรอด?"], light=1, mode="normal", rain=True, water=.15, shake=10, flash=.6,
        ch=dict(WORK={"pose": "panic", "expr": "scared"}, PLOY={"pose": "stand", "expr": "shock"},
                BOSS={"pose": "stand", "expr": "shock"}, MINT={"pose": "phone", "expr": "shock", "phoneGlow": 1})),
   sfx=[(0.0, "boom"), (0.05, "rumble")], hold=0.3)
sh("NARR", "สามภาคที่ผ่านมา พลอยรอด ต้นรอด น้องมิ้นรอด", "ภาคก่อนๆ: พลอยรอด · ต้นรอด · มิ้นรอด\nเหลือใครที่ยังไม่เคยรอด? 🤔",
   dict(ch=dict(WORK={"pose": "stand", "expr": "smug"}, PLOY={"pose": "stand", "expr": "smug"}, MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})))
sh("BOSS", "ใช่ พี่เอง ยังไม่เคยรอดสักภาค", "ใช่... พี่เอง\nยังไม่เคยรอดสักภาค 🥲", dict(cam="BOSS", ch=dict(BOSS={"pose": "stand", "expr": "sad"})))
sh("BOSS", "แต่ภาคนี้ ออฟฟิศพี่ พี่ดูแลตึกนี้มาสิบปี", "แต่ภาคนี้ออฟฟิศพี่!\nพี่ดูแลตึกนี้มา 10 ปี 😤", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "determined"})))
sh("WORK", "พี่ครับ ภาคที่แล้วพี่หลงป่าไปไหนมา", "พี่ครับ... ภาคที่แล้ว\nพี่หลงป่าไปไหนมา 🌲", dict(cam="WORK", ch=dict(WORK={"pose": "stand", "expr": "smug"})))
sh("BOSS", "เดินออกมาเองได้ สามวันพอดี", "เดินออกมาเองได้...\n3 วันพอดี 😅", dict(cam="BOSS", ch=dict(BOSS={"pose": "stand", "expr": "grin"})))
sh("MINT", "หนูจะไลฟ์ น้ำท่วมออฟฟิศ ยอดวิวต้องปัง", "หนูจะไลฟ์ น้ำท่วมออฟฟิศ\nยอดวิวต้องปัง 📱", dict(cam="MINT"))
sh("NARR", "ทายไว้ก่อน ภาคนี้ใครรอด พิมพ์ชื่อในคอมเมนต์เลย", "ทายไว้ก่อน! ภาคนี้ใครรอด?\nพิมพ์ชื่อในคอมเมนต์เลย 👇",
   dict(title=["ภาคนี้ใครรอด?", "ทายเลย!"], ch=dict(BOSS={"pose": "stand", "expr": "normal"})))

# ---------- ด่าน 1: ไฟฟ้า ----------
sh("NARR", "ด่านที่หนึ่ง น้ำเริ่มทะลักเข้าออฟฟิศ", "ด่าน 1: น้ำเริ่มทะลัก\nเข้าออฟฟิศ! 🌊",
   dict(banner="ด่าน 1 · น้ำเข้าออฟฟิศ", water=.35, shake=6, ch=dict(WORK={"pose": "panic", "expr": "scared"})), sfx=[(0.0, "sting"), (0.2, "whoosh")])
sh("WORK", "งานผมยังไม่ได้เซฟ ขอดึงปลั๊กคอมก่อน", "งานผมยังไม่ได้เซฟ!\nขอดึงปลั๊กคอมก่อน 💻", dict(cam="WORK", ch=dict(WORK={"pose": "pry", "expr": "scared", "x": 230})))
sh("PLOY", "ฉันเก็บเอกสารสำคัญ ขึ้นชั้นบน", "ฉันเก็บเอกสารสำคัญ\nขึ้นชั้นบน 📁", dict(ch=dict(PLOY={"pose": "point", "expr": "calm"})))
sh("BOSS", "พี่สับเบรกเกอร์ ตัดไฟทั้งชั้นก่อน", "พี่สับเบรกเกอร์\nตัดไฟทั้งชั้นก่อน! ⚡", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "determined"})), sfx=[(0.6, "thud")])
sh("MINT", "สวัสดีค่ะทุกคน ตอนนี้น้ำท่วมถึงข้อเท้าแล้ว", "สวัสดีค่ะทุกคน 📱\nตอนนี้น้ำท่วมถึงข้อเท้าแล้ว!", dict(cam="MINT", ch=dict(MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})))
sh("NARR", "ใครทำอันตรายที่สุด", "", dict(count=True, title=["ใครทำอันตรายที่สุด?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ ต้น โดนไฟดูด", "คำตอบคือ... ต้น!\nโดนไฟดูด ⚡",
   dict(stamp="WORK", spark=1, flash=.7, shake=12, ch=dict(WORK={"pose": "panic", "expr": "dizzy", "x": 230})), sfx=[(0.0, "boom"), (0.6, "trombone")])
sh("NARR", "แต่โชคดี พี่บอส สับเบรกเกอร์ทัน ไฟเลยตัด", "แต่โชคดี... พี่บอสสับเบรกเกอร์ทัน\nไฟตัดพอดี 😮‍💨",
   dict(spark=0, breaker=1, light=0, mode="dark", ch=dict(WORK={"pose": "sitout", "expr": "dizzy", "x": 230})), sfx=[(0.0, "thud")])
sh("NARR", "น้ำเข้าอาคาร ต้องตัดไฟที่เบรกเกอร์ก่อน ห้ามจับปลั๊ก สายไฟ หรือเครื่องใช้ไฟฟ้า ตอนตัวเปียก หรือยืนในน้ำ", "",
   dict(card="⚡ น้ำเข้า = ตัดไฟที่เบรกเกอร์ก่อน\nห้ามจับปลั๊ก/สายไฟ\nตอนตัวเปียกหรือยืนในน้ำ", cardCol="#ff6a5a",
        ch=dict(WORK={"pose": "sitout", "expr": "sad", "out": True, "x": 230})))
sh("WORK", "งานไม่ได้เซฟ แล้วผมก็ไม่รอดด้วย", "งานไม่ได้เซฟ...\nแล้วผมก็ไม่รอดด้วย 😭", dict(cam="WORK"))
sh("BOSS", "เห็นไหม ฟังพี่สักครั้ง", "เห็นไหม! ฟังพี่สักครั้ง 😎", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "smug"})))
sh("PLOY", "ครั้งแรกในรอบสามภาค ที่พี่พูดถูก", "ครั้งแรกในรอบ 3 ภาค\nที่พี่พูดถูก 😑", dict(ch=dict(PLOY={"pose": "stand", "expr": "smug"})))

# ---------- ด่าน 2: ลุยน้ำ ----------
sh("NARR", "ด่านที่สอง น้ำสูงถึงเข่า ข้างนอกไหลเชี่ยว", "ด่าน 2: น้ำสูงถึงเข่า\nข้างนอกไหลเชี่ยว! 🌊",
   dict(banner="ด่าน 2 · น้ำถึงเข่า", water=.6, shake=5, ch=dict(PLOY={"pose": "stand", "expr": "shock"}, MINT={"pose": "phone", "expr": "shock", "phoneGlow": 1})),
   sfx=[(0.0, "whoosh"), (0.3, "rumble")])
sh("MINT", "หนูจะลุยน้ำ ใส่รองเท้าแตะ ไปไลฟ์หน้าตึก ภาพสวยกว่า", "หนูจะใส่รองเท้าแตะ ลุยน้ำ\nไปไลฟ์หน้าตึก ภาพสวยกว่า 🩴📱", dict(cam="MINT", ch=dict(MINT={"pose": "point", "expr": "grin", "phoneGlow": 1})))
sh("PLOY", "ฉันรออยู่ชั้นบน ไม่ลุยน้ำไหล", "ฉันรออยู่ชั้นบน\nไม่ลุยน้ำไหล ✋", dict(ch=dict(PLOY={"pose": "stand", "expr": "calm"})))
sh("BOSS", "พี่โทรสายด่วน ปภ. หนึ่งเจ็ดแปดสี่ แจ้งว่าติดอยู่ในตึก", "พี่โทรสายด่วน ปภ. 1784\nแจ้งว่าติดอยู่ในตึก 📞", dict(cam="BOSS", ch=dict(BOSS={"pose": "phone", "expr": "calm", "phoneGlow": 1})), sfx=[(0.3, "pop")])
sh("PLOY", "น้องมิ้น ใส่รองเท้าแตะลุยน้ำจริงเหรอ", "น้องมิ้น... ใส่รองเท้าแตะ\nลุยน้ำจริงเหรอ 😨", dict(ch=dict(PLOY={"pose": "point", "expr": "shock"})))
sh("MINT", "ชิลๆค่ะ คนดูไลฟ์ขึ้นแล้ว ห้าสิบคน", "ชิลๆ ค่ะ คนดูไลฟ์ขึ้นแล้ว\n50 คน! 📈", dict(cam="MINT", ch=dict(MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})))
sh("NARR", "รอบนี้ ใครตกรอบ", "", dict(count=True, title=["รอบนี้ใครตกรอบ?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ น้องมิ้น โดนน้ำพัดล้ม แถมเท้าเป็นแผล", "คำตอบคือ... น้องมิ้น!\nโดนน้ำพัดล้ม เท้าเป็นแผล 🤕",
   dict(stamp="MINT", shake=8, ch=dict(MINT={"pose": "sitout", "expr": "dizzy", "x": 870}, BOSS={"pose": "stand", "expr": "shock", "phoneGlow": 0})),
   sfx=[(0.1, "swish"), (0.3, "thud"), (0.8, "trombone")])
sh("NARR", "น้ำไหลเชี่ยว แม้สูงแค่ราวข้อเท้าถึงเข่า ก็พัดคนล้มได้ ห้ามลุยน้ำไหลแรง", "",
   dict(card="🌊 น้ำไหลเชี่ยว แค่ข้อเท้า-เข่า\nก็พัดคนล้มได้\nห้ามลุยน้ำไหลแรง", cardCol="#7ec8ff",
        ch=dict(MINT={"pose": "sitout", "expr": "sad", "out": True, "x": 870})))
sh("NARR", "และน้ำท่วมสกปรก มีเชื้อโรคอย่างฉี่หนู เข้าทางแผลได้ ควรใส่รองเท้าบูท", "",
   dict(card="🐀 น้ำท่วมมีเชื้อโรค เช่น ฉี่หนู\nเข้าทางแผลได้\nใส่รองเท้าบูท ล้างตัวให้สะอาด", cardCol="#ffc94a"))
sh("MINT", "ไลฟ์ล่ม โทรศัพท์จมน้ำ หนูเสียใจที่สุด", "ไลฟ์ล่ม โทรศัพท์จมน้ำ\nหนูเสียใจที่สุด 😭", dict(cam="MINT"))
sh("WORK", "ผมนั่งดูอยู่บนโต๊ะ ปลอดภัยดี", "ผมนั่งดูอยู่บนโต๊ะ\nปลอดภัยดี 🍿", dict(cam="WORK"))

# ---------- ด่าน 3: ลิฟต์ ----------
sh("NARR", "ด่านสุดท้าย คืนแรก ทุกคนหิว ร้านอาหารอยู่ชั้นล่าง", "ด่าน 3: คืนแรก ทุกคนหิว\nร้านอาหารอยู่ชั้นล่าง 🍱",
   dict(banner="ด่าน 3 · หิวกลางดึก", water=.45, torch=[650, 960], ch=dict(PLOY={"pose": "stand", "expr": "sad"}, BOSS={"pose": "phone", "expr": "normal", "phoneGlow": 1})),
   sfx=[(0.0, "sting"), (0.4, "clock")])
sh("PLOY", "ไฟสำรองยังมี ฉันขอกดลิฟต์ลงไป เร็วกว่า", "ไฟสำรองยังมี\nฉันขอกดลิฟต์ลงไป เร็วกว่า 🛗", dict(cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "grin", "x": 760})), sfx=[(0.5, "ding")])
sh("BOSS", "พี่เดินบันไดหนีไฟ แล้วรอทีมกู้ภัยที่จุดสูง", "พี่เดินบันไดหนีไฟ\nแล้วรอทีมกู้ภัยที่จุดสูง 🏃", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "determined"})))
sh("WORK", "เดี๋ยวนะ พลอย ภาคแรกเธอก็ติดลิฟต์นะ", "เดี๋ยวนะพลอย...\nภาคแรกเธอก็ติดลิฟต์นะ 🤨", dict(cam="WORK", ch=dict(WORK={"pose": "sitout", "expr": "smug", "out": True, "x": 230})))
sh("NARR", "ใครรอด", "", dict(count=True, title=["ใครรอด?", ""], countLabel="ใครรอด? พิมพ์ชื่อเลย!"), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ พี่บอส ส่วนพลอย ลิฟต์ค้าง ติดอยู่ในลิฟต์อีกแล้ว", "คำตอบคือ... พี่บอส!\nพลอยติดลิฟต์อีกแล้ว 🛗😱",
   dict(stamp="PLOY", mode="red", light=0, shake=10, ch=dict(PLOY={"pose": "panic", "expr": "scared", "x": 760})), sfx=[(0.0, "boom"), (0.6, "trombone")])
sh("NARR", "ช่วงน้ำท่วม ห้ามใช้ลิฟต์ ไฟอาจตัดกะทันหัน และน้ำอาจเข้าบ่อลิฟต์ ให้ใช้บันไดหนีไฟ", "",
   dict(card="🛗 น้ำท่วม ห้ามใช้ลิฟต์\nไฟอาจตัด น้ำเข้าบ่อลิฟต์\nใช้บันไดหนีไฟ ขึ้นที่สูง", cardCol="#ff6a5a", mode="dark",
        ch=dict(PLOY={"pose": "sitout", "expr": "sad", "out": True, "x": 760})))
sh("PLOY", "ทำไมฉันต้องติดลิฟต์ทุกภาคเลย", "ทำไมฉันต้องติดลิฟต์\nทุกภาคเลยยย 😭", dict(cam="PLOY"))

# ---------- จบ ----------
sh("NARR", "เช้าวันต่อมา เรือกู้ภัยมาถึง", "เช้าวันต่อมา... เรือกู้ภัยมาถึง! 🚤",
   dict(banner=None, light=1, mode="normal", rain=False, water=.3, torch=None, flash=.4, ch=dict(BOSS={"pose": "cheer", "expr": "happy", "phoneGlow": 0})),
   sfx=[(0.0, "ding"), (0.3, "sparkle")])
sh("NARR", "ผู้รอดชีวิต คือ พี่บอส", "ผู้รอดชีวิต = พี่บอส! 🏆", dict(stamp="BOSS", win=True, cam="BOSS"), sfx=[(0.2, "applause")])
sh("BOSS", "สามภาคที่แล้ว พี่ซ้อมตกรอบมาเพื่อวันนี้", "3 ภาคที่แล้ว...\nพี่ซ้อมตกรอบมาเพื่อวันนี้ 😎🏆", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "smug"})))
sh("MINT", "พี่บอสคะ หนูขอยืมโทรศัพท์ไลฟ์หน่อย", "พี่บอสคะ...\nหนูขอยืมโทรศัพท์ไลฟ์หน่อย 🥺", dict(cam="MINT"))
sh("NARR", "สรุป น้ำท่วมออฟฟิศ ทำสามข้อ", "",
   dict(card="สรุป น้ำท่วม ทำ 3 ข้อ\n1. ตัดไฟที่เบรกเกอร์ ห้ามจับปลั๊ก\n2. ห้ามลุยน้ำไหลเชี่ยว\n3. ห้ามใช้ลิฟต์ โทร ปภ. 1784", cardCol="#7ee08a",
        ch=dict(BOSS={"pose": "stand", "expr": "happy"})), hold=1.6)
sh("NARR", "ใครทายพี่บอสถูก พิมพ์ว่า รอด แล้วภาคหน้า ติดเกาะ หรือแผ่นดินไหว คอมเมนต์เลย", "",
   dict(card="ทายถูก พิมพ์ \"รอด\" 👇\nภาคหน้าเอาอะไรดี?\n🏝️ ติดเกาะ  🌋 แผ่นดินไหว", cardCol="#ffc94a",
        title=["ภาคหน้า...", "เอาอะไรดี?"]), sfx=[(0.0, "pop")], hold=1.4)
