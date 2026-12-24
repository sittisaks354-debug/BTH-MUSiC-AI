"""MV01 "อย่ารับสาย" (ชั้น 13) — MV เล่าเรื่อง ภาพตรงกับเนื้อทุกบรรทัด
เรื่อง: พลอยทำโอทีคนเดียว โทรศัพท์ดัง เธอเต้นชวนทุกคน "อย่ารับสาย" ... หักมุม: พลอยที่ร้องมาทั้งเพลงคือตัวปลอม (PLOY2 ป้ายชื่อผิดข้าง)
ที่ห้ามรับสาย เพราะคนที่โทรมาคือพลอยตัวจริงในกระจก
    python3 studio/mv/make_mv.py [ไฟล์เวลาเนื้อเพลง.json]  -> lift/out/mv01.json (ไม่มีเวลาจริง = ใช้เวลาประมาณ บรรทัดละ LINE วินาที)
"""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("m5", os.path.join(HERE, "midnight05.py")); E5 = importlib.util.module_from_spec(sp); sp.loader.exec_module(E5)
SHOTS = E5.SHOTS; SHOTS.clear(); E4 = E5.E4
P, SHD, F, B, PI, RUN = E5.P, E5.SHD, E4.F, E4.B, E5.PI, E5.RUN
D1, D2 = [0, 9.6], E5.D2
ALL = ("WORK", "PLOY2", "BOSS", "MINT")
def _wrap(fn, spk, lyr, ch, cam, choir=(), **kw):
    """lyr = เนื้อเพลงในช็อตนี้ (ทีละบรรทัด) · spk = คนที่ขยับปากร้อง"""
    fn([], ch, cam, **kw); SHOTS[-1]["mv"] = dict(spk=spk, lyr=list(lyr)); SHOTS[-1]["v"]["choir"] = list(choir)
def S(spk, lyr, ch, cam, **kw): _wrap(E5.shot, spk, lyr, ch, cam, **kw)
def BA(spk, lyr, ch, cam, **kw): _wrap(E5.bath, spk, lyr, ch, cam, **kw)
def P2(x, z, e="normal", mo=None, ry=0): return P(x, z, ry, e, mo, ng=True)
def team(mo, e="happy", z=0, shade=None, **kw):
    d = dict(WORK=P2(-2.9, 3.9 + z, e, mo, .1), PLOY2=P2(-1.5, 7.0 + z, e, mo, .04), BOSS=P2(2.9, 3.9 + z, e, mo, -.1), MINT=P2(1.5, 7.0 + z, e, mo, -.04))
    if shade: d["SHADE"] = dict(SHD(*shade), mo=mo)
    d.update(kw); return d
T4 = "fit:WORK+PLOY2+BOSS+MINT"
HOOK, RING, GRV, STOP, RAP = "mv_hook", "mv_ring", "mv_groove", "mv_stop", "mv_rap"
Y1, Y2 = "อย่ารับสาย อย่ารับสาย", "กริ๊ง กริ๊ง กริ๊ง"
NIGHT, RED = dict(light="night", fill=95), dict(light="alarm", fill=75)

# 1 INTRO
S(None, ["(กริ๊ง กริ๊ง กริ๊ง กริ๊ง)"], {}, "desk:1.5:6.4:7.4:3.7:42", desk=D1, dring=[[0, 9]], v2=True, v3=True, bigroom=True, clock="00:00", noteText=E5.NOTE, title=["อย่ารับสาย", "ชั้น 13 : 00:00"], titleY=420, move="push", scene="Intro", **RED)
S("PLOY2", ["เที่ยงคืนแล้ว ใครโทรมา"], dict(PLOY2=P2(0, 6.8, "scared")), "fit:PLOY2:-8:3:.62", move="push", scene="Intro", **NIGHT)
# 2 VERSE 1: พลอยคนเดียว
S("PLOY2", ["ไฟกะพริบอยู่บนชั้นสิบสาม"], dict(PLOY2=P2(0, 5.6, "scared", GRV)), "fit:PLOY2:14:5:1.3", light="flicker", fill=40, scene="V1")
S("PLOY2", ["ทำโอทีจนลืมเวลา"], dict(PLOY2=P2(0, 6.6, "sad", GRV)), "fit:PLOY2:-10:4:.8", scene="V1", **NIGHT)
S("PLOY2", ["นาฬิกามันหยุดเดินต่อหน้า"], dict(PLOY2=P2(-.8, 5.4, "shock")), "fit:PLOY2:-16:6:1.5", clock="00:00", move="static", scene="V1", **NIGHT)
S("PLOY2", ["แล้วโทรศัพท์ก็ดังขึ้นมา"], dict(PLOY2=P2(0, 6.2, "shock")), "desk:.9:6.2:7.0:4.0:44", desk=D1, dring=[[0, 9]], move="push", scene="V1", **RED)
# 3 PRE: เพื่อนวิ่งเข้ามาทีละคน ตามเลขสาย
S("WORK", ["สายที่หนึ่ง ใครไม่รู้"], dict(WORK=P2(0, 6.6, "doubt", GRV)), "fit:WORK:8:3:.7", cap=[[0, 9, "1"]], scene="Pre1", **NIGHT)
S("MINT", ["สายที่สอง อย่าไปฟัง"], dict(MINT=P2(0, 6.6, "scared", GRV)), "fit:MINT:-8:3:.7", cap=[[0, 9, "2"]], scene="Pre1", **NIGHT)
S("BOSS", ["สายที่สาม ถ้ามันดัง"], dict(BOSS=P2(0, 6.6, "shock", GRV)), "fit:BOSS:8:3:.7", cap=[[0, 9, "3"]], scene="Pre1", **RED)
S("PLOY2", ["หยุดก่อน!"], team(STOP, "shock"), T4 + ":0:4:1.0", choir=ALL, move="static", scene="Pre1", **RED)
# 4 CHORUS 1: สี่คนเต้น
S("PLOY2", [Y1], team(HOOK), T4 + ":0:5:1.1", choir=ALL, scene="Chorus1", **NIGHT)
S("PLOY2", [Y2 + " ปล่อยให้ดังไป"], team(RING), T4 + ":10:3:1.05", choir=ALL, scene="Chorus1", **NIGHT)
S("PLOY2", [Y1], dict(PLOY2=P2(-.95, 6.6, "happy", HOOK, .05), MINT=P2(.95, 6.6, "happy", HOOK, -.05)), "fit:PLOY2+MINT:-6:4:.95", choir=("MINT",), scene="Chorus1", **NIGHT)
S("PLOY2", ["รับเมื่อไหร่ มันรู้ว่าเธออยู่ไหน"], team(GRV, "scared", shade=(0, 1.2)), T4 + ":0:5:1.1", choir=ALL, scene="Chorus1", **RED)
S("PLOY2", [Y1], team(HOOK, z=-19, WORK=P2(-1.7, -15.4, "happy", HOOK), PLOY2=P2(-1.1, -12.2, "happy", HOOK), BOSS=P2(1.7, -15.4, "happy", HOOK), MINT=P2(1.1, -12.2, "happy", HOOK)), T4 + ":0:4:1.0", choir=ALL, scene="Chorus1", **NIGHT)
S("BOSS", [Y2 + " ใจจะขาดแล้วไง"], dict(WORK=P2(-.95, 6.6, "scared", RING, .05), BOSS=P2(.95, 6.6, "scared", RING, -.05)), "fit:WORK+BOSS:6:4:1.05", choir=("WORK",), scene="Chorus1", **NIGHT)
S("PLOY2", [Y1], team(HOOK), T4 + ":-12:6:1.1", choir=ALL, desk=D1, dring=[[0, 9]], scene="Chorus1", **NIGHT)
S("PLOY2", ["ชั้นสิบสาม ใครก็กลับไม่ได้"], team(STOP, "scared"), T4 + ":0:5:1.35", choir=ALL, light="flicker", fill=40, move="pull", scene="Chorus1")
# 5 VERSE 2: ต้นแร็ป
S("WORK", ["เฮ้ย ใครโทรมา บอกว่าได้โบนัส"], dict(WORK=P2(0, 6.6, "happy", RAP)), "fit:WORK:-10:2:.85", scene="V2", **NIGHT)
S("WORK", ["หกเดือนเต็มๆ ฟังแล้วมันชัด"], dict(WORK=P2(-1.05, 6.6, "happy", RAP, .15), BOSS=P2(1.05, 6.6, "doubt", None, -.2)), "fit:WORK+BOSS:0:3:.95", cap=[[0, 9, "6 เดือน!"]], scene="V2", **NIGHT)
S("WORK", ["แต่พี่บอสยืนตรงนี้ ยังไม่เซ็นสักนัด"], dict(WORK=P2(-1.05, 6.6, "smug", RAP, .3), BOSS=P2(1.05, 6.6, "smug", "cross", -.1)), "fit:WORK+BOSS:8:3:.85", scene="V2", **NIGHT)
S("WORK", ["ปลอมทั้งนั้น วางสายให้มันชะงัด"], dict(WORK=P2(0, 6.2, "angry", RAP)), "fit:WORK:10:2:.8", scene="V2", **RED)
BA("WORK", ["เงาในกระจก ทำไมมันยิ้ม"], dict(PLOY=B(0, 3.0, "scared")), "mir:3.4:5.8:9.6:-.4:4.4:-2:44", mx=dict(PLOY=[[0, "smug"]]), scene="V2", **NIGHT)
S("WORK", ["เพื่อนข้างๆ ทำไมมันนิ่ม"], dict(WORK=P2(-1.3, 6.6, "doubt", RAP, .1), PLOY2=P2(1.3, 6.6, "smug")), "fit:WORK+PLOY2:0:3:.85", scene="V2", **NIGHT)
FIVE = dict(shade=(0, 1.6))
S("WORK", ["นับหนึ่งถึงสี่ เอ๊ะ ทำไมมีห้า"], team(GRV, "doubt", **FIVE), T4 + ":0:9:1.15", move="static", scene="V2", **NIGHT)
S("WORK", ["ใครเกินมา ยกมือหน่อยจ้า!"], team("wave", "shock", **FIVE), T4 + ":0:9:1.05", move="push", scene="V2", **RED)
# 6 PRE 2: สายเดียวกัน แต่โทรศัพท์ใกล้เข้ามาทุกสาย
for i, (l, e, c) in enumerate([("สายที่หนึ่ง ใครไม่รู้", "doubt", "desk:1.2:6.4:9.0:3.9:44"), ("สายที่สอง อย่าไปฟัง", "scared", "desk:-.8:5.8:7.0:3.5:40"), ("สายที่สาม ถ้ามันดัง", "shock", "desk:.4:5.0:5.4:3.0:36")]):
    S("PLOY2", [l], team(None, e, z=-2), c, choir=ALL, desk=D1, dring=[[0, 9]], cap=[[0, 9, str(i + 1)]], scene="Pre2", **(RED if i == 2 else NIGHT))
S("PLOY2", ["หยุดก่อน!"], team(STOP, "shock", shade=(0, 1.6)), T4 + ":0:5:1.0", choir=ALL, move="static", scene="Pre2", **RED)
# 7 CHORUS 2: ห้าคนเต้น
for l, mo, c in [(Y1, HOOK, ":0:7:1.15"), (Y2 + " ปล่อยให้ดังไป", RING, ":-10:5:1.1"), (Y1, HOOK, ":10:7:1.0")]:
    S("PLOY2", [l], team(mo, "happy", shade=(0, 1.6)), T4 + c, choir=ALL, scene="Chorus2", **NIGHT)
S("PLOY2", ["รับเมื่อไหร่ มันรู้ว่าเธออยู่ไหน"], dict(SHADE=SHD(0, -9)), "fit:SHADE:0:1:.6", scene="Chorus2", **RED)
# 8 BRIDGE: พลอยตัวจริงในกระจก
BA("PLOY", ["ฮัลโหล... ได้ยินฉันไหม"], dict(PLOY=dict(F(0, -2.6, "sad"), hold="phone")), "mir:.6:5.4:8.8:0:4.2:-2.6:42", move="push", scene="Bridge", **NIGHT)
BA("PLOY", ["ฉันติดอยู่ข้างในกระจก"], dict(PLOY=F(0, -2.4, "cry")), "mir:0:5.4:11.0:0:4.6:-2.4:46", scene="Bridge", **NIGHT)
BA("PLOY", ["คนที่ยืนข้างเธอนั้น"], dict(PLOY=F(-1.5, -2.4, "cry"), WORK=B(.9, 2.6, "shock"), PLOY2=F(2.9, 2.2, "smug")), "mir:-.2:5.8:14:.5:4.5:-1:52", no=("WORK",), scene="Bridge", **NIGHT)
BA("PLOY", ["ไม่ใช่ฉัน... ไม่ใช่ฉัน"], dict(PLOY=F(0, -2.2, "cry")), "mir:-.4:5.4:7.6:0:4.5:-2.2:40", glitch=.5, move="push", scene="Bridge", **RED)
# 9 FINAL: ตัวปลอมเผยตัว เต้นกับผู้ไร้หน้า
FIN = dict(WORK=P2(-2.6, 3.6, "scared", HOOK, .1), BOSS=P2(2.6, 3.6, "scared", HOOK, -.1), PLOY2=P2(0, 7.2, "smug", HOOK), SHADE=dict(SHD(0, 2.2), mo=HOOK))
def fin(mo): return {k: dict(a, mo=mo) for k, a in FIN.items()}
S("PLOY2", [Y1], fin(HOOK), "fit:WORK+PLOY2+BOSS+SHADE:0:4:1.1", choir=("WORK", "BOSS"), scene="Final", **RED)
S("PLOY2", [Y2 + " ปล่อยให้ดังไป"], fin(RING), "fit:WORK+PLOY2+BOSS+SHADE:10:3:1.1", choir=("WORK", "BOSS"), scene="Final", **RED)
S("PLOY2", [Y1], dict(PLOY2=P2(0, 6.8, "smug", HOOK)), "fit:PLOY2:-6:3:.8", scene="Final", **RED)
S("PLOY2", ["รับเมื่อไหร่ มันรู้ว่าเธออยู่ไหน"], dict(WORK=RUN(-1.2, -15), BOSS=RUN(1.2, -15), MINT=RUN(0, -18)), "corridor", move="static", scene="Final", **RED)
S("PLOY2", [Y1], fin(HOOK), "fit:WORK+PLOY2+BOSS+SHADE:-10:5:1.05", choir=("WORK", "BOSS"), scene="Final", **RED)
S("MINT", [Y2 + " มันอยู่ข้างหลังไง"], dict(MINT=P2(-.3, 7.0, "shock"), SHADE=SHD(1.0, 4.4)), "fit:MINT:0:4:.85", move="push", scene="Final", **RED)
S("PLOY2", [Y1], fin(HOOK), "fit:WORK+PLOY2+BOSS+SHADE:0:4:1.0", choir=("WORK", "BOSS"), scene="Final", **RED)
S("PLOY2", ["สายต่อไป... จะโทรหาใคร"], dict(PLOY2=P2(0, 6.4, "smug")), "fit:PLOY2:0:2:.6", move="push", scene="Final", **RED)
# 10 OUTRO
S(None, ["(กริ๊ง กริ๊ง)"], {}, "desk:0:4.4:5.0:2.9:34", desk=D1, dring=[[0, 9]], move="push", scene="Outro", **RED)
S("PLOY", ["ฮัลโหล..."], {}, "desk:0:4.4:4.4:2.9:32", desk=D1, dlive=True, cap=[[.6, 9, "คุณรับไหม?"]], move="push", scene="Outro", **RED)
