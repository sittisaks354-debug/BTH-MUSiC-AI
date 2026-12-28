"""ชั้น 13 : 00:00 EP.04 กระจกห้องน้ำ (กฎข้อที่ 4: ห้ามมองกระจกเกิน 3 วินาที) — ปริศนาหาที่ผิดในเงา 3 จุด
ต่อจาก EP03: มิ้นตัวจริงติดอยู่ในกระจก ต้องหาที่ผิดในเงาให้ครบ 3 จุด (มองได้ครั้งละ 3 วินาที) ถึงจะได้มิ้นคืน
  จุด 1 ในกระจกมีคนเกิน · จุด 2 เงาต้นยกมือเอง · จุด 3 ป้ายในกระจกไม่กลับด้าน
หักมุม: พลอยมองนานเกินไป เงาพลอยแอบยิ้ม (ช็อตมิ้นกลับมา ด้านหลัง) แล้วสลับตัว ป้ายชื่อย้ายข้าง

    python3 lift/make_lift.py midnight04 episodes/midnight04.py
    PAGE=movie_hd node lift3d/render3d.js midnight04
"""
import importlib.util, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("m3", os.path.join(HERE, "midnight03.py")); E3 = importlib.util.module_from_spec(sp); sp.loader.exec_module(E3)
SHOTS = E3.SHOTS; SHOTS.clear(); SPEED = 1.0; setup = E3.setup
ln, P, SHD, M, hl = E3.ln, E3.P, E3.SHD, E3.M, E3.hl
PI = math.pi; BX = 60; shot = E3.shot
NOTE = ["กฎของชั้น 13", "ข้อที่ 4", "ห้ามมองกระจก", "เกิน 3 วินาที", "ใครมองเกิน", "จะถูกสลับตัว"]

def bath(lines, ch, cam, no=(), mx=None, **kw):
    """ห้องน้ำ: ใส่ตัวจริง (x,z ในห้อง) แล้วเงาในกระจกสร้างให้เอง · no = ใครไม่มีเงาอัตโนมัติ · mx = สีหน้าเฉพาะของเงา {ใคร: [[วินาที, หน้า]]}"""
    full = {}
    for w, c in ch.items():
        full[w] = dict(c, x=c["x"] + BX, **({"to": [c["to"][0] + BX, c["to"][1]]} if c.get("to") else {}))
        if w in ("WORK", "PLOY", "BOSS", "MINT") and c["z"] > 0 and w not in no:
            full[w + "2"] = dict(P(BX + c["x"], -c["z"]), mir=True, mx=(mx or {}).get(w))
    shot(lines, full, cam, room="bath", **kw)
def B(x, z, e="scared", mo=None, hold=None, ry=PI): return P(x, z, ry, e, mo, hold, ng=True)      # หันหน้าเข้ากระจก
def F(x, z, e="normal", ry=0, mo=None, hold=None): return P(x, z, ry, e, mo, hold, ng=True)       # หันหน้าหากล้อง
def quiz(lv, t0, sec=3): return dict(quiz=dict(t0=t0, sec=sec, lab={}, q="อะไรผิด?", lv=lv))
def TICK(t0, n=3): return [(t0 + i, "tick") for i in range(n)] + [(t0 + n, "hit")]
WIDE = "mir:0:9.6:13.4:0:5.5:-1:54"
THREE = lambda e="scared", **k: dict(dict(WORK=B(-1.7, 3.4, e), PLOY=B(.4, 3.0, e), BOSS=B(2.5, 3.4, e)), **k)

# ---- ฮุก ----
bath([ln("PLOY", "SELF", "กลัว", "fear", "เงาฉัน*ยิ้ม* // แต่ฉัน... / ไม่ได้ยิ้ม")], dict(PLOY=B(-1.5, 2.7, "scared")), "mir:4.6:6.0:9:-1.75:4.1:-2:44", mx=dict(PLOY=[[.5, "smug"]]),
     sfx=[(0.0, "sting"), (1.4, "heart")], scene="SC01 Hook", v2=True, v3=True, bigroom=True, clock="00:00", noteText=NOTE, cap=[[0, 9, "แล้วใครยิ้ม?"]], move="push")
bath([ln("NARR", "VIEWER", "กฎข้อ 4", "suspicious", "กฎข้อที่สี่ // ห้ามมองกระจก / เกิน*สามวินาที*")], dict(SHADE=SHD(0, -5)), "mir:0:5.4:11.5:0:5.5:-3:48", light="alarm", sfx=[(0.0, "hit"), (0.1, "glitch")],
     title=["ชั้น 13 : 00:00", "EP.04 กระจกห้องน้ำ"], titleY=330, glitch=.6, move="push", fill=45, scene="SC01 Hook")
# ---- มิ้นตัวปลอมหายไป ----
shot([ln("MINT2", "ALL", "ท้าทาย", "eerie@MINT", "ไปเจอกัน // ใน*กระจก*นะคะ")], M("MINT2", 0, 7.4, 0, "smug", ng=True), "fit:MINT2:0:2:.75", light="alarm", fill=50, sfx=[(0.0, "ghost")], scene="SC02 มิ้นหาย")
TRIO = lambda e: dict(WORK=P(-2.3, 7.4, .2, e, ng=True), BOSS=P(0, 6.6, 0, e, ng=True), PLOY=P(2.3, 7.4, -.2, e, ng=True))
shot([ln("BOSS", "ALL", "ตกใจ", "shock", "หาย... // หายไป*ต่อหน้าเลย!*")], TRIO("shock"), "fit:WORK+BOSS+PLOY:0:4:1", light="flicker", fill=35, glitch=.8, sfx=[(0.0, "buzz"), (0.2, "boom")], scene="SC02 มิ้นหาย")
CALL = dict(view=0, call="น้องมิ้น", chat=[])
shot([ln("MINT", "BOSS", "โทรมา", "fear", "พี่คะ... // ที่นี่ไม่ใช่ลิฟต์ // หนูอยู่*ในกระจก*", sub="(เสียงจากมือถือ) พี่คะ...\nที่นี่ไม่ใช่ลิฟต์\nหนูอยู่ในกระจก")], dict(BOSS=P(-1.3, 7.0, .2, "shock", None, "phone"), PLOY=P(1.5, 6.8, -.3, "shock", ng=True)), "fit:BOSS+PLOY:0:4:.7", phone=CALL, sfx=[(0.2, "heart")], scene="SC02 มิ้นหาย")
hl("ในกระจก")
shot([ln("PLOY", "ALL", "นึกออก", "shock", "กระจกบานใหญ่... // *ห้องน้ำ!*")], dict(PLOY=P(0, 7.4, 0, "shock", ng=True)), "fit:PLOY:0:3:.6", sfx=[(1.4, "hit")], scene="SC02 มิ้นหาย")
RUN = lambda x, z: dict(P(x, z, PI, "scared"), to=[x * .9, z - 17], pose="run")
shot([], dict(WORK=RUN(-1.7, -14), PLOY=RUN(0, -16.5), BOSS=RUN(1.7, -14)), "corridor", light="night", fill=45, mn=2.2, move="static", sfx=[(0.0, "steps"), (.9, "steps")], scene="SC02 มิ้นหาย")
# ---- ในห้องน้ำ ----
bath([ln("WORK", "BOSS", "ทึ่ง", "suspicious", "ห้องน้ำบริษัท / *สวยกว่าคอนโด*ผมอีก"), ln("BOSS", "WORK", "สารภาพ", "smug", "โบนัสพวกเธอ // *อยู่ในนี้แหละ*")],
     dict(WORK=F(-1.5, 5.0, "doubt", .25), BOSS=F(1.5, 5.0, "smug", -.2)), [[0, "mir:-.6:5.4:13.8:0:3.4:5:52"], [2.9, "mir:.2:5.4:13:1.4:4.0:5:40", "snap"]], sfx=[(2.9, "ding")], scene="SC03 ห้องน้ำ", light="office")
bath([ln("SHADE", "ALL", "ตั้งเกม", "eerie", "หาที่ผิดในเงา // ให้ครบ*สามจุด* // แล้วเอาเพื่อนคืนไป")], dict(SHADE=SHD(0, -4.4)), [[0, "mir:.8:5.6:9:0:4.3:-3:42"], [3.6, "mir:-1.6:4.4:5:0:4.9:-4.4:38", "push"]], light="alarm", fill=45, glitch=.7, sfx=[(0.0, "sting")], scene="SC03 ห้องน้ำ")
bath([ln("PLOY", "ALL", "เตือน", "whisper", "มองได้ครั้งละ / *สามวินาที*เท่านั้นนะ")], THREE("scared"), "mir:0:5.6:-6.6:0:5.2:6:52", no=("WORK", "PLOY", "BOSS"), sfx=[(0.3, "heart")], scene="SC03 ห้องน้ำ", fill=20, cap=[[.2, 9, "ครั้งละ 3 วิ"]], move="static")
bath([ln("PLOY", "ALL", "อ่านกฎ", "fear", "ในกฎบอกว่า... // ใครมองเกินสามวินาที / จะถูก*สลับตัว*", sub="")], dict(PLOY=dict(F(0, 6.0, "scared"), hold="paper")), "paper:PLOY", note=NOTE, fill=30, move="static", sfx=[(0.0, "paper"), (3.4, "boom")], scene="SC03 ห้องน้ำ")
# ---- จุดที่ 1: คนเกิน ----
bath([ln("NARR", "VIEWER", "จุด 1", "suspicious", "จุดแรก // มอง!", sub="")], THREE(SHADE=SHD(1.6, -6.6)), WIDE, mn=5.4, move="static", sfx=TICK(1.6), scene="SC04 จุด 1", **quiz("จุดที่ 1 : ง่าย", 1.6))
bath([ln("WORK", "ALL", "เฉลย", "shock", "เรามี*สามคน* // แต่ในกระจก... / *สี่!*")], THREE("shock", SHADE=SHD(1.6, -6.6)), WIDE, move="static", pt=[[.3, 9, 1.6, 5.6, -6.6, 130]], score=[2.2, 1], sfx=[(2.2, "ding")], scene="SC04 จุด 1")
bath([ln("BOSS", "ALL", "มุก", "angry", "คนที่สี่น่ะ // *ยังไม่ตอกบัตร!*")], dict(BOSS=F(0, 5.0, "angry")), "mir:1.2:5.2:13.6:0:3.9:5:42", sfx=[(1.6, "hit")], scene="SC04 จุด 1")
bath([ln("WORK", "BOSS", "เสริมมุก", "smug", "ผีมาทำงาน / *ก่อนพวกเรา*อีกนะพี่")], dict(WORK=F(-1.4, 5.4, "smug", .3), BOSS=F(1.4, 5.4, "doubt", -.3)), "mir:0:5.4:13.9:0:3.6:5:50", sfx=[(2.2, "ding")], scene="SC04 จุด 1")
# ---- จุดที่ 2: เงาต้นยกมือเอง ----
W2 = dict(P(BX - 1.7, -3.4, 0, "happy", "wave", ng=True))
def two(lines, **kw):
    bath(lines, THREE(kw.pop("e", "scared")), WIDE, no=("WORK",), move="static", **kw); SHOTS[-1]["v"]["ch"]["WORK2"] = W2
two([ln("NARR", "VIEWER", "จุด 2", "suspicious", "จุดที่สอง // มอง!", sub="")], mn=5.4, sfx=TICK(1.6), scene="SC05 จุด 2", **quiz("จุดที่ 2 : กลาง", 1.6))
two([ln("PLOY", "WORK", "เฉลย", "shock", "ต้น! // *เงาต้นยกมือ* / แต่ต้นไม่ได้ยก")], e="shock", pt=[[.3, 9, -3.1, 5.6, -3.4, 150]], score=[1.6, 2], sfx=[(1.6, "ding")], scene="SC05 จุด 2")
bath([ln("WORK", "ALL", "มุก", "smug", "ไม่ใช่ผมแน่ // ผม*ไม่เคยยกมือ* / รับงานเพิ่มครับ")], dict(WORK=F(0, 5.0, "smug")), "mir:-1.2:5.2:13.6:0:3.9:5:42", sfx=[(3.0, "ding")], scene="SC05 จุด 2")
# ---- จุดที่ 3: ป้ายไม่กลับด้าน ----
bath([ln("NARR", "VIEWER", "จุด 3", "suspicious", "จุดสุดท้าย // ยากที่สุด", sub="")], THREE(), WIDE, mn=6.6, move="static", signOdd=True, sfx=TICK(2.4), scene="SC06 จุด 3", **quiz("จุดที่ 3 : ยาก", 2.4))
bath([ln("PLOY", "ALL", "เฉลย", "calm", "ป้าย! // ป้ายในกระจก / ต้อง*กลับด้าน*สิ")], THREE("shock"), WIDE, move="static", signOdd=True, pt=[[.2, 9, 0, 8.2, -14.2, [330, 130]]], score=[1.5, 3], sfx=[(1.5, "ding")], scene="SC06 จุด 3")
bath([ln("SHADE", "ALL", "ใบ้หักมุม", "eerie", "เก่งนี่... // แต่มีคนหนึ่ง / *มองนานเกินไป*")], dict(SHADE=SHD(0, -4.0)), "mir:-.8:5.4:9:0:4.4:-3:40", light="alarm", fill=45, glitch=.8, sfx=[(0.0, "hit"), (0.1, "glitch")], scene="SC06 จุด 3")
# ---- มิ้นกลับมา ----
bath([ln("MINT", "ALL", "ดีใจ", "sad", "พี่! // *หนูอยู่นี่!*"), ln("BOSS", "MINT", "ช่วย", "angry", "จับมือพี่ไว้!")], dict(MINT=F(.5, -2.6, "cry"), BOSS=B(-1.1, 3.0, "shock")), "mir:3.4:6.2:10.4:.1:4.0:-2:46", muffle="MINT", no=("BOSS",), sfx=[(0.0, "whoosh"), (2.0, "heart")], scene="SC07 มิ้นกลับมา", light="night", fill=45)
bath([ln("WORK", "MINT", "พิสูจน์", "suspicious", "พิสูจน์ก่อน // โบนัสกี่เดือน"), ln("MINT", "WORK", "ตอบทันที", "angry", "*ไม่มีค่ะ!*"), ln("BOSS", "ALL", "โล่ง", "relief", "ตัวจริง!")],
     dict(WORK=F(-1.5, 7.3, "doubt", .6), MINT=dict(F(1.1, 6.3, "angry", .46), hold="phone"), BOSS=F(3.9, 5.2, "happy", .3), PLOY=B(-2.2, 2.4, "normal")), "mir:5:8.6:14:-.6:3.2:3:58", mx=dict(PLOY=[[0, "smug"]]), sfx=[(0.0, "whoosh")], move="static", scene="SC07 มิ้นกลับมา")
bath([ln("MINT", "ALL", "เล่า", "fear", "ในนั้น... // หนูเห็นอีกคน // หน้าเหมือน*พี่พลอย*เลย")], dict(MINT=dict(F(0, 6.4, "scared"), hold="phone")), "mir:1.0:5.2:14:0:3.7:6:46", sfx=[(2.6, "heart")], scene="SC07 มิ้นกลับมา")
bath([ln("BOSS", "PLOY", "ชวนออก", "calm", "พลอย / *ไปกันได้แล้ว*"), ln("PLOY2", "BOSS", "ตอบแปลกๆ", "eerie@PLOY", "ค่ะ... // ไปกันเถอะ")], dict(BOSS=F(-1.4, 6.0, "happy", .3), PLOY2=F(1.4, 6.0, "smug", -.2)), [[0, "mir:0:5.2:14:0:3.6:6:54"], [1.9, "mir:.6:5:13.8:1.4:3.8:6:42", "push"]], no=("BOSS",), sfx=[(1.9, "heart")], hold=.3, scene="SC08 หักมุม")
bath([ln("PLOY", "ALL", "ทุบกระจก", "panic", "อย่าไป! // นั่น*ไม่ใช่ฉัน!*")], dict(PLOY=F(0, -2.4, "cry")), "mir:.6:5.4:8.6:0:4.3:-2.4:42", muffle="PLOY", light="alarm", fill=45, sfx=[(0.0, "knock"), (1.7, "knock")], scene="SC08 หักมุม", move="handheld")
# ---- ปิดท้าย ----
bath([ln("NARR", "VIEWER", "ชวนย้อนดู", "calm", "เงาพลอย*แอบยิ้มอีกครั้ง* / อยู่วินาทีไหน? // ย้อนไปหา / แล้วคอมเมนต์บอกที", sub="เงาพลอยแอบยิ้มอีกครั้ง\nอยู่วินาทีไหน?\nคอมเมนต์บอกที 👇")],
     dict(PLOY=B(-1.5, 2.7, "scared")), "mir:4.6:6.0:9:-1.75:4.1:-2:44", mx=dict(PLOY=[[0, "smug"]]), move="push", sfx=[(0.0, "whoosh")], scene="SC09 ปิดท้าย")
hl("แอบยิ้มอีกครั้ง", "วินาทีไหน")
bath([ln("SHADE", "VIEWER", "หันมาหาคนดู", "eerie", "ส่วนคุณ... // มองกระจก / ไป*กี่วินาทีแล้ว*")], dict(SHADE=SHD(0, -2.2)), "mir:0:5.0:8.6:0:4.4:-2.2:42", light="alarm", fill=45, glitch=.6, hold=.4, sfx=[(0.0, "ghost"), (2.6, "boom")], scene="SC09 ปิดท้าย")
bath([ln("NARR", "VIEWER", "ติดตาม", "calm", "กดติดตามไว้ // รอกฎข้อที่ห้า")], THREE("scared", SHADE=SHD(1.6, -6.6)), WIDE, light="alarm", fill=60, end=["EP.05", "กฎข้อที่ 5", "เร็วๆ นี้"], hold=1.0, scene="SC09 ปิดท้าย", move="static")
