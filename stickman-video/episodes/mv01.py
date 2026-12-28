"""MV01 "อย่ารับสาย" (ชั้น 13) — MV เล่าเรื่อง ภาพตรงกับเนื้อทุกบรรทัด
เรื่อง: พลอยทำโอทีคนเดียว โทรศัพท์ดัง เธอเต้นชวนทุกคน "อย่ารับสาย" ... หักมุม: พลอยที่ร้องมาทั้งเพลงคือตัวปลอม (PLOY2 ป้ายชื่อผิดข้าง)
ที่ห้ามรับสาย เพราะคนที่โทรมาคือพลอยตัวจริงในกระจก
    python3 studio/mv/make_mv.py  -> lift/out/mv01.json + mv01_mix.wav (เวลา at = วินาทีที่ร้องจริงในเพลงแบบ A)
"""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("m5", os.path.join(HERE, "midnight05.py")); E5 = importlib.util.module_from_spec(sp); sp.loader.exec_module(E5)
SHOTS = E5.SHOTS; SHOTS.clear(); E4 = E5.E4
P, SHD, F, B, PI, RUN = E5.P, E5.SHD, E4.F, E4.B, E5.PI, E5.RUN
D1, D2 = [0, 9.6], E5.D2
ALL = ("WORK", "PLOY2", "BOSS", "MINT")
def _wrap(fn, at, spk, lyr, ch, cam, choir=(), sung=True, until=None, **kw):
    """at = เริ่มช็อต (วินาทีในเพลง) · lyr = เนื้อเพลงในช็อต · spk = คนขยับปากร้อง · sung=False = ขึ้นตัวหนังสือแต่ไม่ร้อง · until = ร้องจบวินาทีไหน"""
    if str(cam).startswith("fit:WORK+PLOY2+BOSS+MINT") and kw.get("light") == "night": kw["fill"] = 190      # ช็อตหมู่กล้องไกล เติมไฟหน้าให้เห็นหน้าชัด
    fn([], ch, cam, **kw); SHOTS[-1]["mv"] = dict(at=at, spk=spk if sung else None, lyr=lyr, until=until); SHOTS[-1]["v"]["choir"] = list(choir)
def S(at, spk, lyr, ch, cam, **kw): _wrap(E5.shot, at, spk, lyr, ch, cam, **kw)
def BA(at, spk, lyr, ch, cam, **kw): _wrap(E5.bath, at, spk, lyr, ch, cam, **kw)
def P2(x, z, e="normal", mo=None, ry=0): return P(x, z, ry, e, mo, ng=True)
def team(mo, e="happy", z=0, shade=None, **kw):
    d = dict(WORK=P2(-2.9, 3.9 + z, e, mo, .1), PLOY2=P2(-1.5, 7.0 + z, e, mo, .04), BOSS=P2(2.9, 3.9 + z, e, mo, -.1), MINT=P2(1.5, 7.0 + z, e, mo, -.04))
    if shade: d["SHADE"] = dict(SHD(*shade), mo=mo)
    d.update(kw); return d
T4 = "fit:WORK+PLOY2+BOSS+MINT"
HOOK, RING, GRV, STOP, RAP = "mv_hook", "mv_ring", "mv_groove", "mv_stop", "mv_rap"
Y1, Y2 = "อย่ารับสาย อย่ารับสาย", "กริ๊ง กริ๊ง กริ๊ง"
NIGHT, RED = dict(light="night", fill=95), dict(light="alarm", fill=75)

TAG = lambda t=.3: dict(ring=[[t, 99, "PLOY2", .45, 3.3, 84]])
KNOWN = "รับเมื่อไหร่ มันรู้ว่าเธออยู่ไหน"
D_ON = dict(desk=D1, dring=[[0, 9]])

# 1 INTRO (ดนตรี)
S(0, None, None, {}, "desk:1.5:6.4:7.4:3.7:42", v2=True, v3=True, bigroom=True, clock="00:00", noteText=E5.NOTE, title=["อย่ารับสาย", "ชั้น 13 : 00:00"], titleY=420, move="push", scene="Intro", **D_ON, **RED)
S(3.0, None, None, dict(SHADE=dict(SHD(0, -24), to=[0, -17])), "corridor", move="static", scene="Intro", **NIGHT)
S(5.0, "PLOY2", "เที่ยงคืนแล้ว... ใครโทรมา?", dict(PLOY2=P2(0, 6.8, "scared")), "fit:PLOY2:-8:3:.68", sung=False, move="push", scene="Intro", **NIGHT)
# 2 VERSE 1: พลอยคนเดียว
S(9.3, "PLOY2", "ไฟกะพริบอยู่บนชั้นสิบสาม", dict(PLOY2=P2(0, 5.6, "scared", GRV)), "fit:PLOY2:14:5:1.3", light="flicker", fill=60, until=12.4, scene="V1")
S(13.1, "PLOY2", "ทำโอทีจนลืมเวลา", dict(PLOY2=P2(0, 6.6, "sad", GRV)), "fit:PLOY2:-10:4:.8", until=16.4, scene="V1", **NIGHT)
S(17.1, "PLOY2", "นาฬิกามันหยุดเดินต่อหน้า", dict(PLOY2=P2(-.8, 5.4, "shock", GRV)), "fit:PLOY2:-16:6:1.5", until=20.2, move="static", scene="V1", **NIGHT)
S(20.8, "PLOY2", "แล้วโทรศัพท์ก็ดังขึ้นมา", dict(PLOY2=P2(0, 6.2, "shock")), "desk:.9:6.2:7.0:4.0:44", until=24.6, move="push", scene="V1", **D_ON, **RED)
# 3 PRE 1
S(25.7, "WORK", "สายที่หนึ่ง ใครไม่รู้", dict(WORK=P2(0, 6.6, "doubt", GRV)), "fit:WORK:8:3:.7", cap=[[0, 9, "1"]], scene="Pre1", **NIGHT)
S(27.8, "MINT", "สายที่สอง อย่าไปฟัง", dict(MINT=P2(0, 6.6, "scared", GRV)), "fit:MINT:-8:3:.7", cap=[[0, 9, "2"]], scene="Pre1", **NIGHT)
S(29.8, "BOSS", "สายที่สาม ถ้ามันดัง", dict(BOSS=P2(0, 6.6, "shock", GRV)), "fit:BOSS:8:3:.7", cap=[[0, 9, "3"]], scene="Pre1", **RED)
S(32.2, "PLOY2", "หยุดก่อน!", team(STOP, "shock"), T4 + ":0:4:1.0", choir=ALL, until=33.8, move="static", scene="Pre1", **RED)
S(34.8, None, None, team(GRV), T4 + ":0:5:1.2", scene="Pre1", **NIGHT)
S(36.8, None, None, dict(PLOY2=P2(-1.4, 6.6, "happy", GRV), MINT=P2(1.4, 6.6, "happy", GRV)), "fit:PLOY2+MINT:8:3:.95", scene="Pre1", **NIGHT)
# 4 CHORUS 1
S(38.8, "PLOY2", Y1, team(HOOK), T4 + ":0:5:1.1", choir=ALL, scene="Chorus1", **NIGHT)
S(40.8, "PLOY2", Y2 + " ปล่อยให้ดังไป", team(RING), T4 + ":10:3:1.05", choir=ALL, scene="Chorus1", **NIGHT)
S(42.8, "PLOY2", Y1, dict(PLOY2=P2(-1.45, 6.6, "happy", HOOK, .05), MINT=P2(1.45, 6.6, "happy", HOOK, -.05)), "fit:PLOY2+MINT:-6:4:.95", choir=("MINT",), scene="Chorus1", **NIGHT)
S(44.8, "PLOY2", KNOWN, team(GRV, "scared", shade=(0, 1.2)), T4 + ":0:5:1.1", choir=ALL, scene="Chorus1", **RED)
S(46.8, "PLOY2", Y1, dict(WORK=P2(-1.8, -15.6, "happy", HOOK), PLOY2=P2(-1.25, -12.2, "happy", HOOK), BOSS=P2(1.8, -15.6, "happy", HOOK), MINT=P2(1.25, -12.2, "happy", HOOK)), T4 + ":0:4:1.0", choir=ALL, scene="Chorus1", **NIGHT)
S(48.8, "BOSS", Y2 + " ใจจะขาดแล้วไง", dict(WORK=P2(-1.5, 6.6, "scared", RING, .05), BOSS=P2(1.5, 6.6, "scared", RING, -.05)), "fit:WORK+BOSS:6:4:1.05", choir=("WORK",), scene="Chorus1", **NIGHT)
S(50.8, "PLOY2", Y1, team(HOOK), T4 + ":-12:6:1.1", choir=ALL, scene="Chorus1", **NIGHT)
S(52.8, "PLOY2", "ชั้นสิบสาม ใครก็กลับไม่ได้", team(STOP, "scared"), T4 + ":0:5:1.35", choir=ALL, light="flicker", fill=70, move="pull", scene="Chorus1")
# 5 BREAK + VERSE 2
S(54.8, None, None, team(RING), T4 + ":-8:3:1.15", scene="Break", **NIGHT)
S(56.8, None, None, dict(SHADE=dict(SHD(0, -20), mo=GRV)), "corridor", move="static", scene="Break", **RED)
S(58.8, None, None, dict(WORK=P2(0, 6.2, "smug", RAP)), "fit:WORK:12:2:1.1", scene="Break", **NIGHT)
S(60.8, "WORK", "เฮ้ย ใครโทรมา", dict(WORK=P2(0, 6.6, "doubt", RAP)), "fit:WORK:-10:2:.85", until=62.4, scene="V2", **NIGHT)
S(63.2, "WORK", "บอกว่าได้โบนัส", dict(WORK=P2(0, 6.6, "happy", RAP)), "fit:WORK:8:3:.65", scene="V2", **NIGHT)
S(64.8, "WORK", "หกเดือนเต็มๆ ฟังแล้วมันชัด", dict(WORK=P2(-1.75, 5.4, "happy", RAP, .1), BOSS=P2(1.5, 7.4, "doubt", None, -.15)), "fit:WORK+BOSS:0:3:.95", cap=[[0, 9, "6 เดือน!"]], scene="V2", **NIGHT)
S(66.5, "WORK", "แต่พี่บอสยืนตรงนี้\nยังไม่เซ็นสักนัด", dict(WORK=P2(-1.25, 6.6, "smug", RAP, .2), BOSS=dict(P2(1.35, 6.6, "smug", None, -.1), pose="cross")), "fit:WORK+BOSS:8:3:.85", scene="V2", **NIGHT)
S(68.9, "WORK", "ปลอมทั้งนั้น วางสายให้มันชะงัด", dict(WORK=P2(0, 6.2, "angry", RAP)), "fit:WORK:10:2:.8", scene="V2", **RED)
BA(70.7, "WORK", "เงาในกระจก ทำไมมันยิ้ม", dict(PLOY=B(0, 3.0, "scared")), "mir:3.4:5.8:9.6:-.4:4.4:-2:44", mx=dict(PLOY=[[0, "smug"]]), scene="V2", **NIGHT)
S(72.7, "WORK", "เพื่อนข้างๆ ทำไมมันนิ่ม", dict(WORK=P2(-1.75, 5.4, "doubt", RAP, .1), PLOY2=P2(1.4, 7.4, "smug")), "fit:WORK+PLOY2:0:3:.85", scene="V2", **NIGHT)
FIVE = dict(shade=(0, 1.6))
S(74.7, "WORK", "นับหนึ่งถึงสี่ เอ๊ะ ทำไมมีห้า", team(GRV, "doubt", **FIVE), T4 + ":0:9:1.15", move="static", scene="V2", **NIGHT)
S(76.7, "WORK", "ใครเกินมา ยกมือหน่อยจ้า!", team("wave", "shock", **FIVE), T4 + ":0:9:1.05", move="push", scene="V2", **RED)
# 6 PRE 2: โทรศัพท์ใกล้เข้ามาทุกสาย
for i, (at, l, e, c) in enumerate([(78.9, "สายที่หนึ่ง ใครไม่รู้", "doubt", "desk:1.2:6.4:9.0:3.9:44"), (80.9, "สายที่สอง อย่าไปฟัง", "scared", "desk:-.8:5.8:7.0:3.5:40"), (82.9, "สายที่สาม ถ้ามันดัง", "shock", "desk:.4:5.8:6.6:4.0:46")]):
    S(at, "PLOY2", l, team(None, e, z=-2), c, choir=ALL, cap=[[0, 9, str(i + 1)]], scene="Pre2", **D_ON, **(RED if i == 2 else NIGHT))
S(85.3, "PLOY2", "หยุดก่อน!", team(STOP, "shock", **FIVE), T4 + ":0:5:1.0", choir=ALL, until=86.8, move="static", scene="Pre2", **RED)
S(87.8, None, None, dict(SHADE=dict(SHD(0, 4.6), mo=GRV)), "fit:SHADE:0:2:1.1", scene="Pre2", **RED)
S(89.8, None, None, team(GRV, "shock", **FIVE), T4 + ":10:5:1.15", scene="Pre2", **NIGHT)
S(91.8, None, None, team(RING, "happy", **FIVE), T4 + ":-10:4:1.1", scene="Pre2", **NIGHT)
# 7 CHORUS 2: ห้าคนเต้น
S(93.8, "PLOY2", Y1, team(HOOK, **FIVE), T4 + ":0:7:1.15", choir=ALL, scene="Chorus2", **NIGHT)
S(95.8, "PLOY2", Y2 + " ปล่อยให้ดังไป", team(RING, **FIVE), T4 + ":-10:5:1.1", choir=ALL, scene="Chorus2", **NIGHT)
S(97.8, "BOSS", Y1, dict(BOSS=P2(-1.5, 6.6, "happy", HOOK, .05), MINT=P2(1.5, 6.6, "happy", HOOK, -.05)), "fit:BOSS+MINT:6:4:1.0", choir=("MINT",), scene="Chorus2", **NIGHT)
S(99.8, "PLOY2", KNOWN, dict(SHADE=dict(SHD(0, -16), to=[0, -9])), "fit:SHADE:0:1:.8", scene="Chorus2", **RED)
S(101.8, "PLOY2", Y1, team(HOOK, "scared", **FIVE), T4 + ":10:7:1.0", choir=ALL, scene="Chorus2", **RED)
S(103.8, None, None, {}, "desk:.6:5.0:5.6:2.9:34", move="push", scene="Chorus2", **D_ON, **NIGHT)
S(105.8, "PLOY2", Y1, dict(PLOY2=P2(0, 6.6, "smug", HOOK)), "fit:PLOY2:-8:3:.9", scene="Chorus2", **NIGHT)
S(107.8, "PLOY2", "ชั้นสิบสาม ใครก็กลับไม่ได้", team(STOP, "scared"), T4 + ":0:5:1.35", choir=ALL, light="flicker", fill=70, move="pull", scene="Chorus2")
# 8 BRIDGE: พลอยตัวจริงในกระจก
BA(110.0, "PLOY", "ฮัลโหล... ได้ยินฉันไหม", dict(PLOY=dict(F(0, -2.6, "sad"), hold="phone")), "mir:.6:5.4:8.8:0:4.2:-2.6:42", move="push", scene="Bridge", **NIGHT)
BA(112.4, "PLOY", "ฉันติดอยู่ข้างในกระจก", dict(PLOY=F(0, -2.4, "cry")), "mir:0:5.4:11.0:0:4.6:-2.4:46", scene="Bridge", **NIGHT)
BA(114.8, "PLOY", "คนที่ยืนข้างเธอนั้น", dict(PLOY=F(-1.5, -2.4, "cry"), WORK=B(.9, 2.6, "shock"), PLOY2=F(2.9, 2.2, "smug")), "mir:-.2:5.8:14:.5:4.5:-1:52", no=("WORK",), scene="Bridge", **NIGHT)
BA(117.0, "PLOY", "ไม่ใช่ฉัน...", dict(PLOY=F(0, -2.2, "cry")), "mir:-.4:5.4:7.6:0:4.5:-2.2:40", move="push", scene="Bridge", **NIGHT)
BA(118.9, "PLOY", "ไม่ใช่ฉัน!", dict(PLOY=F(0, -2.2, "cry")), "mir:.4:5.4:6.8:0:4.7:-2.2:36", glitch=.5, move="push", until=123.0, scene="Bridge", **RED)
# ช่วงเงียบก่อนพีค: ต้นหันไปเจอ
S(123.4, None, None, dict(WORK=P2(-1.4, 6.8, "shock", None, .5), PLOY2=P2(1.4, 5.6, "normal")), "fit:WORK+PLOY2:0:3:.95", move="push", scene="Reveal", **NIGHT)
S(125.4, None, None, dict(PLOY2=P2(0, 6.6, "smug")), "fit:PLOY2:0:2:.72", move="push", cap=[[.6, 9, "ป้ายผิดข้าง!"]], scene="Reveal", **TAG(.5), **NIGHT)
S(127.8, None, None, dict(WORK=RUN(-1.8, -15), BOSS=RUN(1.8, -15), MINT=RUN(0, -17.5)), "corridor", move="static", scene="Reveal", **RED)
# 9 FINAL
FIN = dict(WORK=P2(-2.6, 3.6, "scared", HOOK, .1), BOSS=P2(2.6, 3.6, "scared", HOOK, -.1), PLOY2=P2(0, 7.2, "smug", HOOK), SHADE=dict(SHD(0, 2.2), mo=HOOK))
def fin(mo): return {k: dict(a, mo=mo) for k, a in FIN.items()}
FC, WB = "fit:WORK+PLOY2+BOSS+SHADE:", ("WORK", "BOSS")
S(129.8, "PLOY2", Y1, fin(HOOK), FC + "0:4:1.1", choir=WB, scene="Final", **RED)
S(131.8, "PLOY2", Y2 + " ปล่อยให้ดังไป", fin(RING), FC + "10:3:1.1", choir=WB, scene="Final", **RED)
S(133.8, "PLOY2", Y1, dict(PLOY2=P2(0, 6.8, "smug", HOOK)), "fit:PLOY2:-6:3:.9", scene="Final", **RED)
S(135.8, "PLOY2", KNOWN, dict(PLOY2=P2(-1.3, 6.8, "smug", GRV), SHADE=dict(SHD(1.6, 5.4), mo=GRV)), "fit:PLOY2+SHADE:0:3:1.0", scene="Final", **RED)
S(137.8, "PLOY2", Y1, fin(HOOK), FC + "-10:5:1.05", choir=WB, scene="Final", **RED)
S(139.8, "MINT", Y2 + " มันอยู่ข้างหลังไง", dict(MINT=P2(-.5, 7.0, "shock"), SHADE=SHD(1.3, 3.6)), "fit:MINT:0:4:.85", move="push", scene="Final", **RED)
S(141.8, "PLOY2", Y1, fin(HOOK), FC + "0:4:1.0", choir=WB, scene="Final", **RED)
S(143.8, "PLOY2", "สายต่อไป... จะโทรหาใคร", dict(PLOY2=P2(0, 6.4, "smug")), "fit:PLOY2:0:2:.6", until=145.8, move="push", scene="Final", **RED)
# 10 OUTRO: เพลงจบ เหลือเสียงกริ๊ง
S(146.6, None, None, {}, "desk:0:5.4:6.4:2.9:36", desk=D1, dring=[[.2, 1.2], [1.9, 2.9]], cap=[[.3, 9, "คุณรับไหม?"]], move="push", scene="Outro", **RED)
END = 150.8
