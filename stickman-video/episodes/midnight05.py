"""ชั้น 13 : 00:00 EP.05 สายที่สาม (กฎข้อที่ 5: ห้ามรับสายที่สาม) — คนดูทาย 3 สาย
ต่อจาก EP04: พลอยตัวจริงติดในกระจก พลอยที่เดินมาด้วยคือตัวปลอม (PLOY2) คนดูรู้ แต่ทีมยังไม่รู้
  สาย 1 ตำรวจ = ปลอม (รู้ชื่อทุกคนทั้งที่ยังไม่ได้บอก) · สาย 2 ฝ่ายบุคคล = ปลอม (พี่บอสยืนอยู่ตรงนี้ จะไปอนุมัติตอนไหน)
  สาย 3 = พลอยตัวจริงโทรมาจากในกระจก แต่รับแล้วผู้ไร้หน้ารู้ที่อยู่
คำถามท้ายคลิป: จะรับสายที่สามไหม (รับ / ไม่รับ) · ของแถมให้คนย้อนดู: ป้ายชื่อพลอยอยู่ผิดข้างตลอดเรื่อง และยิ้มเวลาคนอื่นกลัว

    python3 lift/make_lift.py midnight05 episodes/midnight05.py
    PAGE=movie_hd node lift3d/render3d.js midnight05
"""
import importlib.util, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("m4", os.path.join(HERE, "midnight04.py")); E4 = importlib.util.module_from_spec(sp); sp.loader.exec_module(E4)
E3 = E4.E3; SHOTS = E3.SHOTS; SHOTS.clear(); SPEED = 1.0; setup = E3.setup
ln, P, SHD, hl, shot, bath, F = E3.ln, E3.P, E3.SHD, E3.hl, E3.shot, E4.bath, E4.F
PI = math.pi
NOTE = ["กฎของชั้น 13", "ข้อที่ 5", "ห้ามรับสายที่ 3", "ใครรับ", "มันจะหาคุณเจอ"]
D1, D2, D3 = [0, 9.6], [0, -11.2], [0, 9.6]                                # ตำแหน่งโทรศัพท์: ออฟฟิศ / ทางเดิน / ออฟฟิศ
RING = lambda *t: dict(dring=[[a, a + 1.0] for a in t]); RS = lambda *t: [(a, "ring") for a in t]
def quiz(lv, t0, q="จริง หรือ ปลอม?", sec=4): return dict(quiz=dict(t0=t0, sec=sec, lab={}, q=q, lv=lv))
def TICK(t0, n=4): return [(t0 + i, "tick") for i in range(n)] + [(t0 + n, "hit")]
def four(e="scared", ploy=None, z=0, k=1.0, **kw):
    """4 คน (พลอย = ตัวปลอม PLOY2) ยืนหลังโต๊ะโทรศัพท์"""
    d = dict(WORK=P(-2.7 * k, 5.6 + z, .22, e, ng=True), PLOY2=P(-1.0 * k, 6.8 + z, .08, ploy or e, ng=True), BOSS=P(1.0 * k, 6.6 + z, -.08, e, ng=True), MINT=P(2.7 * k, 5.6 + z, -.22, e, ng=True))
    d.update(kw); return d
F4 = "fit:WORK+PLOY2+BOSS+MINT"
CARD = lambda n, who, t=0: dict(card=["สายที่ %d" % n, who, t])

# ---- ฮุก ----
shot([ln("NARR", "VIEWER", "ฮุก", "suspicious", "ถ้ารับสายนี้ // มันจะรู้ว่า*คุณอยู่ที่ไหน* // จะรับไหม?")], dict(BOSS=P(0, 6.6, 0, "scared", ng=True)), [[0, "desk:1.5:6.4:7.4:3.7:42"], [2.6, "fit:BOSS:0:3:.62", "push"]], light="alarm", fill=50,
     desk=D1, scene="SC01 Hook", v2=True, v3=True, bigroom=True, clock="00:00", noteText=NOTE, cap=[[0, 9, "รับไหม?"]], sfx=RS(0.0, 1.5) + [(2.6, "heart")], **RING(0, 1.5))
shot([ln("SHADE", "VIEWER", "ชื่อตอน", "eerie", "สายที่สาม... // ฉันโทรเอง")], dict(SHADE=SHD(0, -12)), "fit:SHADE:0:1:.7", light="alarm", fill=50, sfx=[(0.0, "hit"), (0.1, "glitch")],
     title=["ชั้น 13 : 00:00", "EP.05 สายที่สาม"], titleY=330, glitch=.6, move="push", scene="SC01 Hook")
# ---- กลับออฟฟิศ ----
shot([ln("MINT", "ALL", "โล่ง", "happy", "ครบสี่คนแล้ว // *ปลอดภัยแล้ว*ใช่ไหมคะ"), ln("PLOY2", "MINT", "ตอบแปลกๆ", "calm@PLOY", "ค่ะ... // ครบแล้ว")], four("happy", "normal"), [[0, F4 + ":0:5:1.0"], [2.9, "fit:PLOY2:-10:3:.6", "push"]], sfx=[(2.9, "heart")], scene="SC02 โทรศัพท์ดัง")
shot([ln("BOSS", "ALL", "ตกใจ", "shock", "โทรศัพท์?! // ห้องนี้ / *ไม่มีใครใช้มาสิบปี*แล้วนะ")], dict(BOSS=P(1.0, 6.2, -.1, "shock", ng=True), WORK=P(-1.3, 6.2, .2, "shock", ng=True)), [[0, "desk:-.8:6.6:6.0:2.2:33", "static"], [1.5, "fit:WORK+BOSS:0:4:.8", "snap"]], desk=D1, fill=25,
     sfx=RS(0.0, 1.4) + [(0.0, "sting")], scene="SC02 โทรศัพท์ดัง", **RING(0, 1.4))
shot([ln("PLOY", "ALL", "อ่านกฎ", "fear", "กฎข้อที่ห้า // ห้ามรับ*สายที่สาม* // ใครรับ / มันจะหาคุณเจอ", sub="")], dict(PLOY=P(0, 7.0, 0, "normal", None, "paper")), "paper:PLOY", note=NOTE, fill=30, move="static", sfx=[(0.0, "paper"), (3.4, "boom")], scene="SC02 โทรศัพท์ดัง")
shot([ln("WORK", "BOSS", "มุก", "smug", "แปลว่าสองสายแรก // *รับฟรี*ใช่ไหมพี่"), ln("BOSS", "WORK", "ดุ", "angry", "นี่ไม่ใช่*โปรโมชั่น!*")], dict(WORK=P(-1.3, 6.8, .3, "smug", ng=True), BOSS=P(1.3, 6.8, -.3, "doubt", ng=True)), [[0, "fit:WORK+BOSS:0:4:.8"], [3.1, "fit:BOSS:-12:3:.6", "snap"]], sfx=[(3.1, "hit")], scene="SC02 โทรศัพท์ดัง")
# ---- สายที่ 1 ตำรวจ ----
shot([ln("NARR", "ALL", "ปลายสาย", "calm", "สวัสดีครับ ผมตำรวจ // ไม่ต้องกลัวนะครับ")], dict(BOSS=P(-1.2, 6.4, .15, "doubt", ng=True), MINT=P(1.3, 6.4, -.2, "happy", ng=True)), "fit:BOSS+MINT:0:5:1.0", desk=D1, dlive=True, line="NARR", nm=dict(NARR="ปลายสาย"), sfx=[(0.0, "ding")], scene="SC03 สาย 1", **CARD(1, "ตำรวจ"))
shot([ln("NARR", "ALL", "ปลายสายพลาด", "calm", "คุณบอส คุณต้น / คุณมิ้น คุณพลอย // เปิดประตู*ให้ผมด้วย*")], {}, "desk:.9:5.0:5.8:2.9:36", desk=D1, dlive=True, line="NARR", nm=dict(NARR="ปลายสาย"), sfx=[(2.4, "heart")], scene="SC03 สาย 1", fill=25, **CARD(1, "ตำรวจ"))
shot([ln("NARR", "VIEWER", "ทาย 1", "suspicious", "ตำรวจคนนี้ // จริง หรือ ปลอม", sub="")], four("doubt", "smug"), F4 + ":0:5:.84", desk=D1, dlive=True, mn=6.6, move="static", sfx=TICK(2.2), scene="SC03 สาย 1", **quiz("สายที่ 1 : ง่าย", 2.2))
shot([ln("MINT", "ALL", "เฉลย", "shock", "เดี๋ยว! // เรายัง / *ไม่ได้บอกชื่อ*เลยนะ")], dict(MINT=P(0, 6.8, 0, "shock", ng=True)), "fit:MINT:-8:3:.62", score=[1.4, 1], sfx=[(1.4, "ding")], scene="SC03 สาย 1")
shot([ln("SHADE", "ALL", "โดนจับได้", "eerie", "ฉลาดนี่... // เหลืออีก*สองสาย*")], dict(SHADE=SHD(0, -9)), "fit:SHADE:0:1:.55", light="alarm", fill=50, glitch=.8, sfx=[(0.0, "hit"), (0.1, "glitch")], scene="SC03 สาย 1")
# ---- หนีไปทางเดิน โทรศัพท์ตามมา ----
RUN = lambda x, z: dict(P(x, z, PI, "scared"), to=[x * .9, z - 15], pose="run")
shot([ln("WORK", "ALL", "ชวนหนี", "panic", "หนี! // ไปให้ไกล*โทรศัพท์*!")], dict(WORK=RUN(-1.8, -15), BOSS=RUN(1.8, -15), MINT=RUN(.9, -18.5), PLOY2=RUN(-.9, -18.5)), "corridor", light="night", fill=45, move="static", sfx=[(0.0, "steps"), (.9, "steps")], scene="SC04 สาย 2")
CO = dict(k=.8, z=-19.4)
shot([ln("MINT", "ALL", "ช็อก", "fear", "มัน... // *ตามเรามา!*")], four("shock", "normal", **CO), [[0, "desk:.8:6.6:6.0:2.2:33", "push"], [1.2, F4 + ":0:4:1.0", "snap"]], light="night", fill=50, desk=D2, sfx=RS(0.0, 1.4) + [(1.2, "sting")], scene="SC04 สาย 2", **RING(0, 1.4))
shot([ln("NARR", "BOSS", "ปลายสาย", "happy@MINT", "ฝ่ายบุคคลค่ะ // เมื่อกี้คุณบอส / เพิ่งเซ็นอนุมัติ // โบนัส*หกเดือน*ค่ะ!")], dict(WORK=P(-1.1, -13.4, .2, "happy", ng=True), BOSS=P(1.1, -13.4, -.2, "shock", ng=True)), "fit:WORK+BOSS:0:4:.95", light="night", fill=50, desk=D2, dlive=True, line="NARR", nm=dict(NARR="ปลายสาย"), sfx=[(0.0, "ding")], scene="SC04 สาย 2", **CARD(2, "ฝ่ายบุคคล"))
shot([ln("NARR", "VIEWER", "ทาย 2", "suspicious", "สายนี้ล่ะ // จริง หรือ ปลอม", sub="")], four("doubt", "smug", **CO), F4 + ":0:5:.84", light="night", fill=50, desk=D2, dlive=True, mn=6.2, move="static", sfx=TICK(1.9), scene="SC04 สาย 2", **quiz("สายที่ 2 : กลาง", 1.9))
shot([ln("BOSS", "ALL", "เฉลย", "angry", "ปลอม! // พี่*ยืนอยู่ตรงนี้* / จะไปเซ็นตอนไหน"), ln("WORK", "BOSS", "มุก", "sad", "แล้วโบนัส... // ก็ปลอมด้วยเหรอ")], dict(BOSS=P(1.6, -13.4, -.15, "angry", ng=True), WORK=P(-1.5, -13.0, .25, "sad", ng=True)), [[0, "fit:BOSS:-10:3:.62"], [3.6, "fit:WORK:10:3:.6", "snap"]], light="night", fill=50, score=[.8, 2], sfx=[(.8, "ding")], scene="SC04 สาย 2")
# ---- สายที่ 3 ----
shot([ln("NARR", "VIEWER", "มืด", "eerie", "แล้วสายที่สาม... // *ก็ดัง*")], four("scared", "smug"), [[0, "desk:0:6.6:6.0:2.2:33", "push"], [2.0, F4 + ":0:5:.84", "static"]], light="alarm", fill=60, desk=D1, mn=4.6, sfx=RS(0.4, 1.8, 3.2) + [(0.0, "boom")], scene="SC05 สาย 3", **RING(.4, 1.8, 3.2))
shot([ln("PLOY2", "ALL", "ห้าม", "calm@PLOY", "อย่ารับนะคะ // *ปล่อยให้ดังไป*"), ln("BOSS", "PLOY2", "สงสัย", "suspicious", "ทำไมหนู... // *รีบห้าม*จัง")], dict(PLOY2=P(-1.2, 6.6, .2, "normal", ng=True), BOSS=P(1.2, 6.6, -.3, "doubt", ng=True)), [[0, "fit:PLOY2:-8:3:.65"], [2.9, "fit:PLOY2+BOSS:0:4:.75", "snap"]], sfx=RS(2.4), scene="SC05 สาย 3", light="night", fill=50)
shot([ln("NARR", "VIEWER", "ทาย 3", "suspicious", "ถ้าเป็นคุณ // รับ หรือ ไม่รับ", sub="")], dict(BOSS=P(0, 6.4, 0, "scared", ng=True)), "fit:BOSS:0:5:1.0", desk=D1, light="alarm", fill=60, mn=6.4, move="push", sfx=TICK(2.0), scene="SC05 สาย 3", dring=[[0, 6]], **quiz("สายที่ 3 : ห้ามรับ!", 2.0, "รับ หรือ ไม่รับ?"))
shot([ln("BOSS", "ALL", "ตัดสินใจ", "angry", "พี่รับเอง! // ...ฮัลโหล")], dict(BOSS=P(0, 6.4, 0, "angry", ng=True)), "fit:BOSS:12:3:.62", light="alarm", fill=60, sfx=[(0.0, "hit"), (1.3, "ding")], scene="SC05 สาย 3")
bath([ln("PLOY", "BOSS", "ขอความช่วยเหลือ", "panic", "พี่บอส! // *หนูพลอยเอง!* // หนูติดอยู่ในกระจก")], dict(PLOY=dict(F(0, -2.6, "cry"), hold="phone")), "mir:.6:5.4:8.8:0:4.2:-2.6:42", line="PLOY", light="alarm", fill=45, move="handheld", sfx=[(0.0, "sting"), (2.6, "knock")], scene="SC05 สาย 3", **CARD(3, "พลอย"))
# ---- หักมุม ----
shot([ln("WORK", "PLOY2", "รู้ตัว", "whisper", "งั้น... // พลอยที่ยืนอยู่ตรงนี้ / *คือใคร*")], dict(WORK=P(-2.0, 7.2, .5, "shock", ng=True), MINT=P(2.0, 7.2, -.5, "shock", ng=True), PLOY2=P(0, 5.4, PI, "normal", ng=True)), [[0, "fit:WORK:8:3:.6"], [2.1, "fit:WORK+PLOY2+MINT:0:4:1.0", "push"]], light="night", fill=50, sfx=[(2.0, "boom")], scene="SC06 หักมุม")
shot([ln("PLOY2", "ALL", "เผยตัว", "eerie@PLOY", "รับไปแล้วสินะ // *ขอบคุณค่ะ*")], dict(PLOY2=P(0, 6.8, 0, "smug", ng=True)), "fit:PLOY2:0:2:.6", light="alarm", fill=55, glitch=.7, sfx=[(0.0, "ghost"), (1.8, "hit")], scene="SC06 หักมุม")
shot([ln("SHADE", "ALL", "เจอตัว", "eerie", "เจอแล้ว... // *อยู่นี่เอง*")], dict(WORK=P(-2.4, 7.4, .2, "shock", ng=True), BOSS=P(-.7, 7.0, 0, "shock", ng=True), MINT=P(2.5, 7.4, -.2, "shock", ng=True), SHADE=SHD(1.05, 4.2)), "fit:WORK+BOSS+MINT:0:5:1.0", light="alarm", fill=60, glitch=.8, sfx=[(0.0, "buzz"), (0.2, "boom")], scene="SC06 หักมุม")
# ---- ปิดท้าย ----
shot([ln("NARR", "VIEWER", "ชวนคอมเมนต์", "calm", "ถ้าเป็นคุณ // จะ*รับสายที่สาม*ไหม? // พิมพ์คำเดียว / รับ หรือ ไม่รับ", sub="จะรับสายที่ 3 ไหม? 👇\nพิมพ์: รับ / ไม่รับ")], dict(BOSS=P(-1.3, 6.4, .15, "scared", ng=True), PLOY2=P(1.3, 6.4, -.15, "smug", ng=True)), "fit:BOSS+PLOY2:0:5:.95", desk=D1, fill=30, move="push", cap=[[.2, 20, "รับไหม?"]], sfx=RS(0.0, 2.2), scene="SC07 ปิดท้าย", **RING(0, 2.2))
hl("รับ / ไม่รับ")
shot([ln("PLOY2", "VIEWER", "หันมาหาคนดู", "eerie@PLOY", "ส่วนสายต่อไป... // จะโทรหา*คุณ*นะคะ")], dict(PLOY2=P(0, 6.4, 0, "smug", ng=True)), [[0, "fit:PLOY2:0:2:.55", "push"], [2.9, "desk:0:4.4:5.0:2.9:34", "push"]], desk=[0, 9.6], light="alarm", fill=55, glitch=.6, hold=1.0, sfx=[(0.0, "ghost")] + RS(2.9), scene="SC07 ปิดท้าย", dring=[[2.9, 6]])
shot([ln("NARR", "VIEWER", "ติดตาม", "calm", "กดติดตามไว้ // รอกฎข้อที่หก")], four("scared", "smug"), F4 + ":0:5:1.1", light="alarm", fill=60, desk=D1, end=["EP.06", "กฎข้อที่ 6", "เร็วๆ นี้"], hold=1.0, scene="SC07 ปิดท้าย", move="static")
