"""คลิปพากย์ 1 "ใครกินขนมของบอส?" · คดีเค้กหาย: ทุกคนแอบกินคนละคำ แต่คนที่กินที่เหลือทั้งก้อนคือบอสเอง (ละเมอ)
เบาะแสที่คนดูจับได้: บอสถือส้อมตั้งแต่ฉากแรก · เศษเค้กอยู่บนหมวกนักสืบทุกฉาก"""
from kit import *
WEAR["WORK"] = ["det", "crumb"]; F = H("fork", "BOSS", 1, (0, .1, .35), .8); MG = H("magn", "WORK", 1, (0, .3, .35), .8); TB = I("table", 0, 3.6, 1.0)
CK = lambda left=0, x=0, z=3.35, s=.72, y=2.5, **k: I("cake11", x, z, s, y=y, left=left, **k)
UP = dict(la=[-.95, -.06], le=1.8)      # แขนที่ถือส้อมยกค้าง ให้เห็นส้อมทุกฉาก
def BO(x, z, mo="talking", e="angry", ry=0, **k): k.setdefault("q", UP); return P("BOSS", x, z, mo, e if e != "angry" else "determined", ry, **k)
def SUS(n, name): return dict(txt=[[.15, "ผู้ต้องสงสัยคนที่ %d" % n, 300, 92, WH], [.4, name, 440, 150, Y]])
CREW = lambda mo="shocked", e="shock", z=0: {**P("WORK", -2.5, 2.4 + z, mo, e, .15, wear=[]), **P("PLOY", 2.5, 2.4 + z, mo, e, -.15), **P("MINT", -4.2, .2 + z, mo, e, .2), **P("RIDER", 4.2, .2 + z, mo, e, -.2)}
# ===== คดีเกิด =====
A("office", "day", one(.35, 4.5, 2.4, 10.4, 2.0, .3), BO(0, 2.4, "arguing", "shock"), [F], [("BOSS", "ใครกินเค้กของผม!", {"r": 8, "p": 8, "z": 118})], pre=.1, fx=[("dun", 0)], shake=.3, st=.1, hero="BOSS", mus="off")
A("office", "day", cam([1.6, 8.6, 12.0], [0, 2.6, 3.2], [.6, 7.4, 9.8]), BO(0, 1.2, "point", "sad"), [F, TB, CK(0, sign="ของบอส ห้ามกิน!")], [("BOSS", "เค้กกล้วยหอมทั้งก้อน|เหลือแต่จาน!")], hero="BOSS", tr="z", mus="sneak")
A("office", "day", two(17, 4.2, -1.4, 2), {**CREW("nervous", "surprised"), **BO(0, 1.0, "arguing", "angry")}, [F], [("BOSS", "หาคนกินให้เจอ|ก่อนเที่ยง!"), ("BOSS", "ไม่งั้นหักโบนัส|ทั้งแผนก!", {"gap": .2})], hero="BOSS", clock="11:00", fx=[("tick", 0, .6)])
A("office", "day", cam([0, 3.4, 16.8], [0, 4.0, 2.0], [0, 3.6, 14.6]), {**P("WORK", -1.75, 2.8, "surprise", "shock", .15, wear=[]), **P("PLOY", 1.75, 2.8, "surprise", "shock", -.15), **P("MINT", 0, .4, "surprise", "shock"), **P("RIDER", -3.2, -.6, "surprise", "shock"), **P("GUARD", 3.2, -.6, "surprise", "shock")}, [], [("ALL", "ห๊า!", {"z": 150})], post=.35, hero="PLOY", shake=.2, st=.1, fx=[("boom", 0)])
A("office", "gold", cam([-1.2, 2.2, 11.5], [0, 4.4, 2.6], [.3, 2.6, 10.0]), P("WORK", 0, 2.6, "hero", "smug"), [MG], [("WORK", "ใจเย็นครับทุกคน", {"r": -6}), ("WORK", "คดีนี้ นักสืบต้น|จัดการเอง!")], hero="WORK", flash=1, fx=[("dundun", 0, .8)], txt=[["L1", "คดีเค้กหาย", 330, 190, Y]], tr="z")
A("office", "day", one(0, 4.1, 2.6, 9.6, .8, -.6), P("PLOY", 0, 2.6, "idle", "doubt"), [], [("PLOY", "แกอยู่ฝ่ายบัญชี")], hero="PLOY")
A("office", "day", one(0, 4.4, 2.6, 9.4, .8, .6), P("WORK", 0, 2.6, "determined", "determined"), [MG], [("WORK", "ก็สืบใบเสร็จ|มาทั้งชีวิตนี่ไง!")], hero="WORK", fx=[("pop", "E0", .6)])
A("office", "day", cam([-2.4, 3.6, 13.0], [0, 3.1, 3.4], [-1.0, 3.4, 10.6]), P("WORK", 0, 1.3, "suspicious", "doubt"), [MG, TB, CK(0)], [("WORK", "คนร้ายลงมือ|หลังสองทุ่ม"), ("WORK", "ต้องเป็นคน|ในตึกนี้แน่นอน")], hero="WORK", tr="l")
# ===== พลอย =====
A("office", "day", two(14.5, 4.0, 1.6), {**P("WORK", -1.9, 2.6, "suspicious", "doubt", .5), **P("PLOY", 1.9, 2.4, "idle", "normal", -.4)}, [MG], [("WORK", "เมื่อคืนอยู่ที่ไหน")], hero="PLOY", tr="r", fx=[("shut", .1)], post=.1, **SUS(1, "พลอย"))
A("office", "day", one(0, 4.0, 2.6, 9.4, .7, -.8), P("PLOY", 0, 2.6, "gesture", "normal"), [], [("PLOY", "อยู่บ้าน ดูซีรีส์"), ("WORK", "มีพยานไหม", {"gap": .1}), ("PLOY", "มี พระเอก", {"gap": .18})], hero="PLOY", fx=[("pop", "E2", .7)])
A("office", "day", cam([-3.6, 4.6, 10.4], [.6, 4.0, 2.4], [-2.8, 4.5, 9.8]), {**P("WORK", -1.6, 3.6, "suspicious", "doubt", .9), **P("PLOY", 1.4, 2.0, "gesture", "smile", -.7)}, [MG], [("WORK", "พระเอกชื่ออะไร"), ("PLOY", "ไม่รู้ หลับตั้งแต่|ตอนแรก")], hero="PLOY")
A("office", "red", one(0, 4.4, 2.6, 8.2, 1.4, .3), P("WORK", 0, 2.6, "point", "shock"), [], [("WORK", "น่าสงสัยมาก!")], hero="WORK", fx=[("dun", 0, .8)], shake=.15, st=.1)
# ===== มิ้น =====
FR = I("fridge", 2.2, -.6, 1.0, open=1)
A("home9n", "night", cam([-2.0, 4.4, 17.4], [.3, 4.1, 1.6], [-1.0, 4.4, 16.0]), {**P("WORK", -1.7, 3.0, "suspicious", "doubt", .5), **P("MINT", 1.6, 3.0, "idle", "surprised", -.3)}, [FR, MG], [("WORK", "เมื่อคืนเปิดตู้เย็น|กี่ครั้ง")], hero="MINT", tr="l", fx=[("shut", .1)], post=.1, **SUS(2, "มิ้น"))
A("home9n", "night", one(0, 3.9, 2.8, 9.2, .8, .6), P("MINT", 0, 2.8, "nervous", "sad"), [I("fridge", 2.6, -1.4, 1.0, open=1)], [("MINT", "เจ็ดครั้งค่ะ"), ("WORK", "สารภาพแล้ว!", {"gap": .08, "r": 10})], hero="MINT", fx=[("dun", "L1", .6)])
A("home9n", "night", cam([1.8, 4.6, 14.0], [.4, 4.1, 1.6], [1.0, 4.5, 12.6]), {**P("MINT", .2, 2.6, "gesture", "smile", .2)}, [FR], [("MINT", "เปิดดูเฉยๆ|แล้วก็ปิด"), ("MINT", "เผื่อมันจะมี|ของใหม่โผล่มา", {"gap": .2})], hero="MINT")
A("home9n", "lone", one(0, 4.4, 2.6, 8.6, 1.0, -.4), P("WORK", 0, 2.6, "idle", "sad"), [], [("WORK", "อันนี้ ผมก็ทำ", {"r": -14, "p": -4})], pre=.5, post=.5, hero="WORK", fx=[("ding", "E0", .6)], mus="off")
# ===== ลุงยาม =====
A("lobby", "day", two(15.5, 4.2, -1.8), {**P("WORK", -2.0, 2.8, "talking", "determined", .5), **P("GUARD", 2.0, 2.4, "idle", "normal", -.4)}, [MG], [("WORK", "ลุงเห็นใคร|น่าสงสัยไหม")], hero="GUARD", clock="11:30", tr="r", fx=[("shut", .1)], mus="sneak", post=.1, **SUS(3, "ลุงยาม"))
A("lobby", "day", one(0, 4.3, 2.6, 8.8, 1.2, .5), P("GUARD", 0, 2.6, "head", "doubt"), [], [("GUARD", "เห็นสิ", {"r": -8}), ("WORK", "ใครครับ!", {"gap": .05, "r": 10})], hero="GUARD", clock="11:30", fx=[("drum", "L1", .7)], post=.3)
A("lobby", "day", cam([2.6, 4.8, 12.6], [-.4, 4.2, 2.6], [2.0, 4.7, 11.6]), {**P("GUARD", 1.7, 3.4, "point", "smug", -1.0), **P("WORK", -1.6, 2.4, "shocked", "shock", .5)}, [], [("GUARD", "เอ็งนี่แหละ|ใส่หมวกในตึก")], hero="WORK", clock="11:31", fx=[("womp", "E0-.1", .8)], post=.7)
# ===== ไรเดอร์ =====
A("street", "day", two(15.5, 4.1, 1.8), {**P("WORK", -2.0, 2.8, "talking", "determined", .5), **P("RIDER", 1.9, 2.6, "idle", "smile", -.4)}, [MG, I("bag", 4.2, 3.0, .9)], [("WORK", "เคยเห็นเค้ก|ก้อนนี้ไหม")], hero="RIDER", life=2, tr="l", fx=[("shut", .1)], post=.1, **SUS(4, "พี่ไรเดอร์"))
A("street", "day", one(0, 4.2, 2.8, 9.4, .8, -.7), P("RIDER", 0, 2.8, "gesture", "sad"), [I("bag", 2.4, 2.0, .9)], [("RIDER", "เคยครับ ผมส่งเอง"), ("RIDER", "แต่บอสให้ผม|แค่สามดาว", {"gap": .2, "r": -8})], hero="RIDER", life=1)
A("street", "red", one(0, 4.4, 2.6, 8.2, 1.4, -.3), P("WORK", 0, 2.6, "point", "shock"), [], [("WORK", "มีแรงจูงใจ!")], hero="WORK", life=0, fx=[("dun", 0, .8)], shake=.15, st=.1)
# ===== ป้าแม่บ้าน (ใบ้ส้อม) =====
A("cafe", "day", two(15.0, 4.1, -1.6), {**P("WORK", -1.9, 2.8, "talking", "determined", .5), **P("AUNT", 1.9, 2.6, "idle", "normal", -.4)}, [MG], [("WORK", "เมื่อเช้าป้า|เห็นจานไหม")], hero="AUNT", tr="r", fx=[("shut", .1)], txt=[[.15, "พยานปากเอก", 300, 92, WH], [.4, "ป้าแม่บ้าน", 440, 150, Y]])
A("cafe", "day", one(0, 4.1, 2.8, 9.2, .8, .7), P("AUNT", 0, 2.8, "gesture", "smile"), [], [("AUNT", "เห็นสิ เกลี้ยงเชียว|ไม่ต้องล้างเลย"), ("AUNT", "แต่ส้อมในครัว|หายไปหนึ่งคัน", {"gap": .3})], hero="AUNT", fx=[("ding", "E1", .7)], post=.5)
A("cafe", "day", one(0, 4.4, 2.8, 9.0, .8, -.5), P("WORK", 0, 2.8, "head", "smug"), [], [("WORK", "ส้อมไม่เกี่ยวครับ|ป้า ผมหาเค้ก")], hero="WORK", post=.5, fx=[("womp", "E0-.1", .6)])
# ===== บอร์ดคดี หักมุม 1 =====
EV = I("evid", .4, -1.2, .92, y=5.9, rows=[["พลอย", "#ff7ab0", "#5a2f22"], ["มิ้น", "#a884ff", "#2a1c1c"], ["ลุงยาม", "#4a7ad0", "#26345c"], ["ไรเดอร์", "#4fbf6a", "#1c1c2a"]])
A("office", "day", cam([1.2, 5.6, 19.0], [0, 5.2, 0], [.3, 5.4, 16.2]), P("WORK", -3.0, 3.0, "point", "determined", .5), [EV], [("WORK", "พลอยหลับ|มิ้นเปิดตู้เย็น"), ("WORK", "ไรเดอร์แค้น|เรื่องสามดาว"), ("WORK", "คนร้ายก็คือ", {"gap": .3, "r": -10})], hero="WORK", tr="z", mus="tense", clock="11:55", fx=[("drum", "L2", .9)], cams=[["L1", one(-3, 4.4, 3, 9.8, .8, 1.6)]])
A("office", "day", one(0, 4.1, 2.6, 8.8, .9, .6), P("PLOY", 0, 2.6, "point", "doubt"), [], [("PLOY", "เดี๋ยว"), ("PLOY", "เมื่อคืนใคร|ทำโอทีคนเดียว", {"gap": .3})], hero="PLOY", fx=[("scratch", 0, .9)], mus="off")
A("office", "day", cam([0, 4.4, 13.4], [0, 4.2, 2.4], [0, 4.4, 10.8]), {**P("WORK", 0, 2.6, "nervous", "scared"), **P("MINT", -2.9, .4, "suspicious", "doubt", .5), **P("GUARD", 2.9, .4, "suspicious", "doubt", -.5)}, [], [("PLOY", "แล้วเศษเค้ก|บนหมวกแกล่ะ", {"pan": -.4})], post=.7, hero="WORK", fx=[("dundun", "E0-.2")])
A("office", "lone", cam([2.2, 5.0, 15.0], [0, 3.5, 2.6], [1.0, 4.4, 12.0]), P("WORK", 0, 1.2, "suspicious", "smug", wear=[]), [TB, CK(.86, sign="ของบอส ห้ามกิน!")], [("WORK", "คำเดียวเอง|ไม่มีใครรู้หรอก", {"r": -6, "fx": "echo"})], post=.9, hero="WORK", clock="21:00", tr="z", txt=[[.2, "เมื่อคืน", 540, 150, BL]], fx=[("munch", "E0")], cctv="21:04")
# ===== สารภาพหมู่ =====
A("office", "day", cam([1.4, 3.6, 13.4], [0, 3.4, 3], [.6, 3.6, 12.0]), P("WORK", 0, 2.8, "mv_beg", "cry"), [], [("WORK", "ผมกินไป|คำเดียวเอง!", {"r": -4})], hero="WORK", tr="z", mus="funny", post=.45)
A("office", "day", one(0, 4.0, 2.6, 9.2, .5, -.5), P("PLOY", 0, 2.6, "nervous", "smile"), [], [("PLOY", "ฉันก็|คำหนึ่ง", {"r": -10})], hero="PLOY", fx=[("pop", 0)], pre=.35)
A("office", "day", one(0, 3.9, 2.6, 9.2, .5, .5), P("MINT", 0, 2.6, "nervous", "sad"), [], [("MINT", "หนูก็|คำหนึ่ง")], hero="MINT", fx=[("pop", 0)])
A("office", "day", one(0, 4.3, 2.6, 9.2, .5, -.5), P("GUARD", 0, 2.6, "laughing", "laugh"), [], [("GUARD", "ลุงสองคำ")], hero="GUARD", fx=[("pop", 0)])
A("office", "day", one(0, 4.2, 2.6, 9.2, .5, .5), P("RIDER", 0, 2.6, "nervous", "smug"), [], [("RIDER", "ผมชิมก่อนส่งด้วย")], hero="RIDER", fx=[("pop", 0), ("womp", "E0-.2", .5)], post=.5)
A("office", "day", two(16.5, 4.2, 1.6, 2), {**P("WORK", 0, 3.4, "confused", "doubt"), **P("PLOY", -2.6, 2.0, "idle", "doubt", .3), **P("MINT", 2.6, 2.0, "idle", "surprised", -.3), **P("GUARD", -4.0, -.4, "idle", "normal", .3), **P("RIDER", 4.0, -.4, "idle", "normal", -.3)}, [], [("WORK", "เดี๋ยวนะ รวมกัน|แค่หกคำ"), ("PLOY", "แล้วที่เหลือทั้งก้อน|ใครกิน?", {"gap": .3})], hero="WORK", post=.4, mus="tense", cams=[["L1", one(-2.6, 4.0, 2.0, 9.4, .6, .8)]])
# ===== หักมุม 2 =====
A("office", "red", cam([0, 4.6, 14.0], [0, 4.4, 2.4], [.9, 4.5, 10.0], [.75, 4.3, 2.4], dur=1.5), BO(0, 2.4, "idle", "normal"), [F], d=2.0, hero="BOSS", fx=[("dundun", .3)], txt=[[.9, "ส้อม!?", 400, 210, Y]])
A("office", "day", cam([-3.4, 4.7, 11.6], [.6, 4.3, 2.4], [-2.8, 4.6, 10.8]), {**P("WORK", -1.7, 3.6, "point", "doubt", .9), **BO(1.5, 2.0, "idle", "doubt", -.6)}, [F], [("WORK", "บอสครับ ส้อมนั่น|ถือมาตั้งแต่เมื่อไหร่"), ("BOSS", "ส้อมอะไร", {"gap": .25})], hero="BOSS", mus="off")
A("office", "day", one(0, 4.6, 2.4, 8.4, 1.0, .3), BO(0, 2.4, "shocked", "shock"), [F], [("BOSS", "อ้าว!", {"r": -10})], pre=.55, post=.6, hero="BOSS", fx=[("pop", .3), ("dun", "L0", .7)])
A("office", "lone", cam([4.6, 9.6, 14.0], [0, 3.0, 2.4], [4.6, 9.6, 13.8]), {"BOSS": C(0, 0, "zm_walk", "happy", .88, 0, way=[[0, -4.6, .8], [2.4, -.4, 1.0]], gait="zm_walk")}, [F, TB, CK(.7, sign="ของบอส ห้ามกิน!")], [("BOSS", "กล้วยหอม หอมจัง", {"r": -28, "fx": "echo", "gap": 0})], pre=2.0, post=.3, hero="BOSS", tr="z", cctv="02:13", fx=[("snore", .2, .7)], mus="sneak")
A("office", "lone", cam([-4.4, 8.8, 13.4], [0, 3.2, 2.6], [-4.4, 8.8, 13.0]), {"BOSS": C(0, 1.2, "zm_munch", "happy", .88, 0)}, [F, TB, CK(.7, off=.9), CK(.35, t=.9, off=1.8), CK(0, t=1.8)], [("MINT", "บอสละเมอ|กินเอง!", {"gap": 0})], pre=1.6, post=.5, hero="BOSS", cctv="02:15", fx=[("munch", 0), ("munch", .95), ("pop", 1.8)])
# ===== จบ =====
ALL5 = lambda mo, e="laugh": {**P("WORK", -2.5, 3.0, mo, e, .2), **P("PLOY", 2.5, 3.0, mo, e, -.2), **P("MINT", -3.6, .4, mo, e, .2), **P("GUARD", 3.6, .4, mo, e, -.2), **P("RIDER", 1.2, -1.4, mo, e, -.1)}
A("office", "day", two(17.0, 4.1, -1.4, 2), {**ALL5("suspicious", "doubt"), **BO(0, 1.2, "nervous", "smile")}, [F], [("PLOY", "งั้นหักโบนัส|ใครดีคะ")], hero="BOSS", post=.35, fx=[("ding", "E0", .6)], tr="z")
A("office", "day", one(0, 4.5, 2.4, 9.2, .8, -.4), BO(0, 2.4, "laughing", "laugh"), [F], [("BOSS", "ปิดคดี! วันนี้ผมเลี้ยง|เค้กก้อนใหม่!", {"r": 8})], hero="BOSS", post=.15)
A("office", "party", cam([0, 4.0, 18.6], [0, 4.0, 2.4], [0, 4.2, 15.6]), {**ALL5("happy"), **BO(0, .8, "happy", "laugh")}, [TB, CK(1)], [("ALL", "เย้!", {"z": 150})], d=2.4, hero="PLOY", conf=.1, flash=1, fx=[("cheer", .05)], mus="party")
A("office", "dark", cam([0, 6.4, 12.0], [0, 3.0, 3.4], [0, 6.2, 11.4]), {}, [TB, CK(1, off=.9), CK(0, t=.9)], d=1.7, hero="BOSS", fx=[("munch", .15), ("munch", .7)], mus="off", txt=[[.1, "พรึ่บ!", 400, 190, WH]], moods=[[1.15, "day"]])
A("office", "day", cam([0, 3.6, 16.6], [0, 4.1, 2.4], [0, 3.8, 13.4]), {**ALL5("point", "shock"), **BO(0, .8, "arguing", "shock")}, [TB, CK(0)], [("BOSS", "ใครกินเค้กก้อนใหม่!", {"r": 8, "p": 8})], hero="BOSS", shake=.3, st=.1, fx=[("dun", 0)], post=.35)
A("office", "day", one(0, 4.3, 2.8, 9.6, 1.4, .5), P("WORK", 0, 2.8, "gesture", "smug"), [MG], [("WORK", "บอสถือส้อม|ตั้งแต่วินาทีแรก"), ("WORK", "ใครจับได้ก่อนผม|พิมพ์มาเลย!", {"gap": .2})], hero="WORK", post=2.6, mus="funny", tr="z", txt=[["E1", "พิมพ์มาเลย 👇", 330, 150, Y]])
