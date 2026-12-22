"""ถ้า... ใครจะรอด? ภาค 5 (สไตล์เกมบล็อก): "ถ้าติดอยู่ในเกมด่านลาวา ใครจะรอด?" (คลิปยาว 2-3 นาที แนวตั้ง)
    python3 lift/make_lift.py obby1 episodes/obby1.py
ฉาก: โลกเกมบล็อก ด่านลาวา (lift/engine.js set='obby' ตัวละครหัวกล่องอัตโนมัติ) / ผู้รอด = พลอย
โลกเกมเป็นของเราเอง ไม่ใช้ชื่อ โลโก้ ตัวละคร หรือ UI ของเกมจริง
ความรู้ในคลิป (ความปลอดภัยออนไลน์ทั่วไป):
- "แจกเพชร/ของฟรี แค่กรอกรหัสผ่าน" = มิจฉาชีพขโมยบัญชี ไม่มีใครแจกฟรีจริง ห้ามบอกรหัสผ่านใคร เปิดยืนยันตัวตน 2 ขั้นตอน (2FA)
- คนแปลกหน้าในเกมขอที่อยู่ โรงเรียน เบอร์ รูป = ห้ามให้ บล็อก + รีพอร์ต แล้วบอกพ่อแม่/ผู้ใหญ่
- เล่นนาน: กฎ 20-20-20 ทุก 20 นาที มองไกล 20 ฟุต (~6 เมตร) 20 วินาที พักสายตา นอนให้พอ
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
sh("NARR", "ถ้าติดอยู่ในเกมด่านลาวา ใครจะรอด", "",
   dict(set="obby", clay=True, title=["ถ้าติดอยู่ในเกม", "ด่านลาวา ใครจะรอด?"], light=1, lava=.45, flag=True, shake=10, flash=.6,
        ch=dict(WORK={"pose": "panic", "expr": "scared"}, PLOY={"pose": "stand", "expr": "shock"},
                BOSS={"pose": "stand", "expr": "shock"}, MINT={"pose": "phone", "expr": "shock", "phoneGlow": 1})),
   sfx=[(0.0, "whoosh"), (0.2, "boom")], hold=0.3)
sh("NARR", "สี่คนนี้ กดเล่นเกมพร้อมกัน แล้วโดนดูดเข้ามาในเกม", "4 คนนี้กดเล่นเกมพร้อมกัน\nแล้วโดนดูดเข้ามาในเกม! 🌀", dict(ch=dict(WORK={"pose": "stand", "expr": "shock"})), sfx=[(0.0, "swish")])
sh("WORK", "ทำไมตัวผมเป็นกล่อง หัวผมเหลี่ยม", "ทำไมตัวผมเป็นกล่อง!\nหัวผมเหลี่ยม 😱", dict(cam="WORK", ch=dict(WORK={"pose": "panic", "expr": "scared"})))
sh("PLOY", "ไม่ใช่กล่อง เราเป็นดินปั้น บีบได้ด้วย", "ไม่ใช่กล่อง...\nเราเป็นดินปั้น บีบได้ด้วย 🤏", dict(ch=dict(PLOY={"pose": "point", "expr": "grin"})), sfx=[(0.5, "pop")])
sh("BOSS", "หัวพี่เหลี่ยมก็ยังหล่อ", "หัวพี่เหลี่ยม... ก็ยังหล่อ 😎", dict(cam="BOSS", ch=dict(BOSS={"pose": "point", "expr": "smug"})))
sh("MINT", "หนูเล่นเกมนี้ทุกวัน เดี๋ยวพาทุกคนรอดเอง", "หนูเล่นเกมนี้ทุกวัน\nเดี๋ยวพาทุกคนรอดเอง 🎮", dict(cam="MINT", ch=dict(MINT={"pose": "cheer", "expr": "grin"})))
sh("PLOY", "ลาวามันขึ้นมาเรื่อยๆ นะ", "ลาวามันขึ้นมาเรื่อยๆ นะ 🌋", dict(ch=dict(PLOY={"pose": "point", "expr": "scared"})), sfx=[(0.2, "rumble")])
sh("NARR", "สามด่าน ต้องไปถึงประตูทางออก ทายไว้ก่อน ใครรอด พิมพ์ชื่อในคอมเมนต์เลย", "3 ด่าน ต้องไปถึงประตูทางออก 🚪\nทายไว้ก่อน ใครรอด? พิมพ์ชื่อเลย 👇",
   dict(title=["ภาคนี้ใครรอด?", "ทายเลย!"], ch=dict(PLOY={"pose": "stand", "expr": "normal"}, MINT={"pose": "stand", "expr": "happy"})))

# ---------- ด่าน 1: ของฟรี ----------
sh("NARR", "ด่านที่หนึ่ง ป้ายของฟรี", "ด่าน 1: ป้ายของฟรี! 🎁",
   dict(banner="ด่าน 1 · ของฟรี", lava=.5, sign=["🎁 รับเพชรฟรี 10,000!", "กรอกชื่อ + รหัสผ่านที่นี่ 👉"], ch=dict(MINT={"pose": "stand", "expr": "shock"})), sfx=[(0.0, "sting"), (0.3, "sparkle")])
sh("MINT", "เพชรฟรีหนึ่งหมื่น หนูกรอกรหัสผ่านเลย", "เพชรฟรี 10,000!\nหนูกรอกรหัสผ่านเลย 💎", dict(cam="MINT", ch=dict(MINT={"pose": "phone", "expr": "grin", "phoneGlow": 1})), sfx=[(0.5, "pop")])
sh("WORK", "ผมขอสองหมื่น", "ผมขอ 20,000! 🤑", dict(cam="WORK", ch=dict(WORK={"pose": "jump", "expr": "grin"})))
sh("PLOY", "ของฟรี ที่ต้องใส่รหัสผ่าน ไม่มีจริงหรอก", "ของฟรีที่ต้องใส่รหัสผ่าน\nไม่มีจริงหรอก 🤨", dict(ch=dict(PLOY={"pose": "think", "expr": "smug"}, WORK={"pose": "stand", "expr": "normal"})))
sh("BOSS", "พี่ไม่ได้กรอก เพราะพี่จำรหัสไม่ได้", "พี่ไม่ได้กรอก...\nเพราะพี่จำรหัสไม่ได้ 😅", dict(cam="BOSS", ch=dict(BOSS={"pose": "stand", "expr": "grin"})))
sh("NARR", "ใครตกรอบ", "", dict(count=True, title=["ใครตกรอบ?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ น้องมิ้น โดนขโมยบัญชี ตัวละครหายเกลี้ยง", "คำตอบคือ... น้องมิ้น!\nโดนขโมยบัญชี 😱",
   dict(stamp="MINT", sign=["😈 ขอบคุณสำหรับรหัสผ่าน", "บัญชีนี้เป็นของฉันแล้ว!"], mode="red", shake=10, ch=dict(MINT={"pose": "panic", "expr": "scared", "phoneGlow": 0})),
   sfx=[(0.0, "boom"), (0.6, "trombone")])
sh("NARR", "ป้ายแจกของฟรี ให้กรอกรหัสผ่าน คือมิจฉาชีพขโมยบัญชี ห้ามบอกรหัสผ่านใคร และเปิดยืนยันตัวตนสองขั้นตอน", "",
   dict(card="🔑 แจกของฟรี + ขอรหัสผ่าน = มิจฉาชีพ!\nห้ามบอกรหัสผ่านใคร\nเปิดยืนยันตัวตน 2 ขั้นตอน (2FA)", cardCol="#ff6a5a", sign=None, mode="normal",
        ch=dict(MINT={"pose": "sitout", "expr": "sad", "out": True})))
sh("MINT", "เก็บเพชรมาสามปี หายในสามวินาที", "เก็บเพชรมา 3 ปี...\nหายใน 3 วินาที 😭", dict(cam="MINT"))
sh("WORK", "ดีนะ ผมกรอกไม่ทัน", "ดีนะ... ผมกรอกไม่ทัน 😮‍💨", dict(cam="WORK", ch=dict(WORK={"pose": "breath", "expr": "breath"})))

# ---------- ด่าน 2: คนแปลกหน้า ----------
sh("NARR", "ด่านที่สอง สะพานบล็อกลอย กับแชทจากคนแปลกหน้า", "ด่าน 2: สะพานบล็อกลอย\nกับแชทจากคนแปลกหน้า 💬",
   dict(banner="ด่าน 2 · สะพานลอย", lava=.65, bridge=True, chat=["เพื่อนใหม่123", "บอกที่อยู่บ้านหน่อย จะส่งของขวัญให้ 🎁"], shake=4,
        ch=dict(WORK={"pose": "jump", "expr": "scared"}, PLOY={"pose": "stand", "expr": "determined"}, BOSS={"pose": "phone", "expr": "happy", "phoneGlow": 1})),
   sfx=[(0.0, "sting"), (0.4, "pop")])
sh("BOSS", "มีคนอยากส่งของขวัญให้พี่ เดี๋ยวพิมพ์ที่อยู่บ้าน เบอร์โทร แล้วก็ชื่อโรงเรียนลูกไปด้วย", "มีคนอยากส่งของขวัญให้พี่ 🥰\nพิมพ์ที่อยู่ เบอร์โทร ชื่อโรงเรียนลูก...",
   dict(cam="BOSS", ch=dict(BOSS={"pose": "phone", "expr": "grin", "phoneGlow": 1})), sfx=[(0.6, "pop"), (1.0, "pop")])
sh("PLOY", "พี่บอส คนแปลกหน้าในเกม อย่าให้ข้อมูลส่วนตัวนะ", "พี่บอส! คนแปลกหน้าในเกม\nอย่าให้ข้อมูลส่วนตัวนะ ✋", dict(cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "angry"})))
sh("BOSS", "เขาชื่อเพื่อนใหม่ เป็นเพื่อนแล้วนะ", "เขาชื่อ \"เพื่อนใหม่\"\nก็เป็นเพื่อนแล้วสิ 🤷", dict(cam="BOSS", ch=dict(BOSS={"pose": "stand", "expr": "smug"})))
sh("MINT", "ชื่อเพื่อนใหม่หนึ่งสองสาม ยังไม่สงสัยอีกเหรอพี่", "ชื่อ \"เพื่อนใหม่123\"\nยังไม่สงสัยอีกเหรอพี่ 🤦", dict(cam="MINT"))
sh("WORK", "ผมกระโดดข้ามสะพานต่อนะ อย่าคุยกันนาน ลาวาขึ้นแล้ว", "ผมกระโดดข้ามสะพานต่อนะ!\nลาวาขึ้นแล้ว 🔥", dict(cam="WORK", ch=dict(WORK={"pose": "jump", "expr": "determined"})), sfx=[(0.2, "swish"), (0.6, "swish")])
sh("NARR", "รอบนี้ ใครตกรอบ", "", dict(count=True, title=["รอบนี้ใครตกรอบ?", ""]), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ พี่บอส ส่งข้อมูลส่วนตัวไปหมด", "คำตอบคือ... พี่บอส!\nส่งข้อมูลส่วนตัวไปหมด 📵",
   dict(stamp="BOSS", chat=["เพื่อนใหม่123", "ได้ที่อยู่แล้ว ขอบคุณนะ 😈"], mode="red", shake=8, ch=dict(BOSS={"pose": "panic", "expr": "scared", "phoneGlow": 0})),
   sfx=[(0.0, "boom"), (0.6, "trombone")])
sh("NARR", "คนแปลกหน้าในเกม ขอที่อยู่ โรงเรียน เบอร์ หรือรูป ห้ามให้ ให้บล็อก รีพอร์ต แล้วบอกพ่อแม่หรือผู้ใหญ่", "",
   dict(card="💬 คนแปลกหน้าขอ ที่อยู่ / โรงเรียน /\nเบอร์ / รูป = ห้ามให้!\nบล็อก + รีพอร์ต แล้วบอกผู้ใหญ่", cardCol="#7ec8ff", chat=None, mode="normal",
        ch=dict(BOSS={"pose": "sitout", "expr": "sad", "out": True})))
sh("BOSS", "ภาคที่แล้วพี่รอด ภาคนี้ตกรอบเร็วสุด", "ภาคที่แล้วพี่รอด...\nภาคนี้ตกรอบเร็วสุด 🥲", dict(cam="BOSS"))
sh("MINT", "พี่บอส มานั่งด้วยกัน หนูมีป๊อปคอร์น", "พี่บอส มานั่งด้วยกัน\nหนูมีป๊อปคอร์น 🍿", dict(cam="MINT"))

# ---------- ด่าน 3: เล่นข้ามคืน ----------
sh("NARR", "ด่านสุดท้าย ด่านยาวข้ามคืน เหลือต้นกับพลอย", "ด่าน 3: ด่านยาวข้ามคืน 🌙\nเหลือต้นกับพลอย!",
   dict(banner="ด่าน 3 · ข้ามคืน", light=0, lava=.75, bridge=False, flag=True, ch=dict(WORK={"pose": "stand", "expr": "determined"}, PLOY={"pose": "stand", "expr": "calm"})),
   sfx=[(0.0, "sting"), (0.4, "clock")])
sh("WORK", "ผมไม่พักเลย เล่นรวดเดียวสิบชั่วโมง ตาไม่กะพริบ", "ผมไม่พักเลย! เล่นรวดเดียว 10 ชม.\nตาไม่กะพริบ 👀", dict(cam="WORK", ch=dict(WORK={"pose": "point", "expr": "determined"})))
sh("PLOY", "ฉันพักสายตาทุกยี่สิบนาที มองไกลยี่สิบวินาที", "ฉันพักสายตาทุก 20 นาที\nมองไกล 20 วินาที 👁️", dict(cam="PLOY", ch=dict(PLOY={"pose": "think", "expr": "calm"})))
sh("WORK", "พักทำไม เดี๋ยวลาวาก็ท่วมพอดี", "พักทำไม!\nเดี๋ยวลาวาก็ท่วมพอดี 🙄", dict(cam="WORK", ch=dict(WORK={"pose": "stand", "expr": "smug"})))
sh("NARR", "ตีสาม ต้นตาแห้ง ง่วงจนตาจะปิด", "ตี 3... ต้นตาแห้ง ง่วงจนตาจะปิด 😵‍💫",
   dict(ch=dict(WORK={"pose": "stand", "expr": "dizzy"})), sfx=[(0.3, "clock"), (1.0, "clock")])
sh("NARR", "ใครรอด", "", dict(count=True, title=["ใครรอด?", ""], countLabel="ใครรอด? พิมพ์ชื่อเลย!"), sfx=CLK, hold=CNT)
sh("NARR", "คำตอบคือ พลอย ส่วนต้น หลับคาจอ ร่วงลงลาวา", "คำตอบคือ... พลอย!\nต้นหลับคาจอ ร่วงลงลาวา 💤🔥",
   dict(stamp="WORK", lava=.85, shake=10, flash=.4, ch=dict(WORK={"pose": "faint", "expr": "dizzy"})), sfx=[(0.0, "thud"), (0.3, "boom"), (0.8, "trombone")])
sh("NARR", "เล่นเกมนาน ใช้กฎยี่สิบ ยี่สิบ ยี่สิบ ทุกยี่สิบนาที มองไกลยี่สิบฟุต หรือราวหกเมตร นานยี่สิบวินาที และนอนให้พอ", "",
   dict(card="👁️ กฎ 20-20-20\nทุก 20 นาที มองไกล 20 ฟุต (~6 ม.)\nนาน 20 วินาที + นอนให้พอ", cardCol="#ffc94a",
        ch=dict(WORK={"pose": "sitout", "expr": "dizzy", "out": True})))
sh("WORK", "ผมไม่ได้แพ้ ผมแค่หลับ", "ผมไม่ได้แพ้...\nผมแค่หลับ 😴", dict(cam="WORK"))

# ---------- จบ ----------
sh("NARR", "ฟ้าสาง ประตูทางออกเปิดแล้ว", "ฟ้าสาง... ประตูทางออกเปิดแล้ว! 🚪✨",
   dict(banner=None, light=1, lava=.5, portal=1, flash=.4, ch=dict(PLOY={"pose": "cheer", "expr": "happy"})), sfx=[(0.0, "whoosh"), (0.3, "sparkle")])
sh("NARR", "ผู้รอดชีวิต คือ พลอย", "ผู้รอดชีวิต = พลอย! 🏆", dict(stamp="PLOY", win=True, cam="PLOY"), sfx=[(0.2, "applause")])
sh("PLOY", "ไม่ต้องเก่งเกม แค่ไม่โดนหลอก แล้วก็รู้จักพัก", "ไม่ต้องเก่งเกม...\nแค่ไม่โดนหลอก + รู้จักพัก 😌", dict(cam="PLOY", ch=dict(PLOY={"pose": "point", "expr": "smug"})))
sh("MINT", "พี่พลอยคะ ขอยืมบัญชีหน่อย", "พี่พลอยคะ...\nขอยืมบัญชีหน่อย 🥺", dict(cam="MINT"))
sh("PLOY", "ไม่ให้ รหัสผ่านห้ามบอกใคร", "ไม่ให้! รหัสผ่านห้ามบอกใคร 🔒", dict(cam="PLOY", ch=dict(PLOY={"pose": "stand", "expr": "determined"})), sfx=[(0.3, "ding")])
sh("NARR", "สรุป เล่นเกมให้รอด จำสามข้อ", "",
   dict(card="สรุป เล่นเกมให้รอด 3 ข้อ\n1. ห้ามบอกรหัสผ่าน เปิด 2FA\n2. ห้ามให้ข้อมูลส่วนตัวคนแปลกหน้า\n3. พักสายตา 20-20-20", cardCol="#7ee08a",
        ch=dict(PLOY={"pose": "stand", "expr": "happy"})), hold=1.6)
sh("NARR", "ใครทายพลอยถูก พิมพ์ว่า รอด แล้วแชร์ให้เพื่อนที่ชอบเล่นเกม ภาคหน้า ติดเกาะ หรือแผ่นดินไหว คอมเมนต์เลย", "",
   dict(card="ทายถูก พิมพ์ \"รอด\" 👇\nแชร์ให้เพื่อนที่ชอบเล่นเกม 🎮\nภาคหน้า: 🏝️ ติดเกาะ  🌋 แผ่นดินไหว", cardCol="#ffc94a",
        title=["ภาคหน้า...", "เอาอะไรดี?"]), sfx=[(0.0, "pop")], hold=1.4)
