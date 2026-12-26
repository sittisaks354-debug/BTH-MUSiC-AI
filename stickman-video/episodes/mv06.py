"""MV06 "ริงโทนปีใหม่" (Cover บรรเลง Auld Lang Syne: studio/mv/song_mv06.py) · make: studio/mv/make_mv06.py · PAGE=story_mv4
คืนสิ้นปี มือถือต้นดัง ใครได้ยินต้องเต้น กดรับไม่ได้ มือถือกระโดดหนีไปทั้งเมือง เที่ยงคืนถึงรับได้... พี่บอสโทรมา แล้วแม่บอสก็โทรมา"""
import importlib.util, os
_s = importlib.util.spec_from_file_location("mv04", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mv04.py")); B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
B.SHOTS.clear(); SHOTS, C, SIT, I, H, cam, near, orb = B.SHOTS, B.C, B.SIT, B.I, B.H, B.cam, B.near, B.orb; NAME, END = "mv06", 144.0
BLK = {24: 0, 28: 2, 46: -2, 56: 4, 63: 1, 64: -1, 66: -1, 68: -1, 70: -1, 104: 3, 112: 5}   # ถนน: คนละร้านต่อช่วง
def S(at, set_, mood, cm, *a, **k):
    k.setdefault("hero", "WORK")
    if set_ == "street":
        d = BLK.get(at, 0) * 9.6; B.B.BLOCK[at] = BLK.get(at, 0)
        for _, c in k.get("cams", []):
            for q in ("p", "t", "p2", "t2"): c[q] = [round(c[q][0] + d, 3)] + list(c[q][1:])
    B.S(at, set_, mood, cm, *a, **k)
R = lambda x, z, s=1.0, y=0, **o: I("ringp", x, z, s, y=y, **o)
SZ = dict(WORK=.84, PLOY=.8, MINT=.8, BOSS=.88, GUARD=.88, GRAN=.84, AUNT=.83, RIDER=.84, BARI=.84)
def W(who, x, z, mo="mv_ring", e="laugh", ry=0, **k): return {who: C(x, z, mo, e, SZ[who], ry, **k)}
def GRP(ws, mo="mv_ring", e="laugh", z=3.0, sx=2.35, dz=-2.6, **k):   # แถวหน้า 2-3 ที่เหลือแถวหลัง
    o = {}; f = ws[:3] if len(ws) != 4 else ws[:2]; b = ws[len(f):]
    for r, (row, zz) in enumerate(((f, z), (b, z + dz))):
        for i, w in enumerate(row): x = (i - (len(row) - 1) / 2) * sx; o.update(W(w, x, zz, mo if isinstance(mo, str) else mo[(i + r) % len(mo)], e, -.05 * x, **k))
    return o
NT = lambda *p: [I("note8", x, z, .8, y=y, col=c) for x, y, z, c in p]; N3 = NT((-3.4, 7.4, .5, "#ffd23f"), (3.3, 8.2, .2, "#5fdcff"), (.4, 9.4, -1, "#ff7ad9")); ROOF = B.ROOF
def RUN(at, d, x0, x1, z, ws, gap=2.1, lead=3.2, s=1.0):   # มือถือกระโดดหนี คนวิ่งไล่
    ch = {w: C(0, 0, "mv_run", "shock" if i else "determined", SZ[w], way=[[at, x0 - i * gap, z - (i % 2) * 1.2], [at + d, x1 - i * gap, z - (i % 2) * 1.2]]) for i, w in enumerate(ws)}
    return ch, [R(0, 0, s, way=[[at, x0 + lead, z + .4], [at + d, x1 + lead, z + .4]], ry=.25)]
# ===== 0-16 ออฟฟิศคืนสิ้นปี =====
DK = [I("wdesk", 0, 0, 1.0)]
S(0, "office", "gold", cam([1.2, 4.2, 10.6], [.7, 3.6, 1.2], [.9, 4.1, 9.2], [.7, 3.6, 1.2]), dict(WORK=SIT(0, 0, "dizzy", .1, mx=[[1.0, "surprised"]])), DK + [R(2.1, 1.9, .62, 2.26, ry=-.2)])
S(2, "office", "gold", near([-1.2, 4.5, 9.6], [.6, 3.7, .8], [-.6, 4.4, 8.6]), dict(WORK=SIT(0, 0, "doubt", .3, mx=[[3.0, "shock"]])), DK + [R(1.75, 1.9, .55, 2.26, ry=-.25)], tr="z")
S(4, "office", "gold", cam([-1.6, 3.4, 15.5], [0, 4.6, 1.5], [-.6, 3.4, 14.4], [0, 4.6, 1.5]), W("WORK", -.8, 2.6, "mv_groove", "shock"), [R(2.0, 3.4, .8, ry=-.2)], txt=[[4.2, "ริงโทน", 330, 190, "#ffd84a"], [4.7, "ปีใหม่", 500, 170, "#ffffff"]])
S(8, "office", "gold", cam([2.6, 3.0, 15.4], [.2, 4.0, 2], [1.6, 3.0, 14.4], [.4, 4.0, 2]), dict(WORK=C(0, 0, "mv_ring", "shock", .84, way=[[8, -1.7, 2.8], [8.9, -1.7, 2.8], [10, 0, 3.0]], face=1, ry=.4)), [R(0, 0, .85, way=[[8, 1.5, 3.4], [9, 1.5, 3.4], [10, 3.4, 3.4]], ry=-.2)],
  cams=[(10, near([-1.6, 4.4, 11.4], [.2, 4.2, 3], [-1.0, 4.4, 10.4]))])
S(12, "office", "gold", cam([-1.6, 4.4, 17.6], [0, 4.0, 1.4], [-.8, 4.2, 16.6], [0, 4.0, 1.4]), dict(WORK=C(0, 3.0, "mv_groove", "dizzy", .84), PLOY=C(0, 0, "mv_groove", "shock", .8, .1, way=[[12, -5.0, 1.4], [13.0, -2.3, 2.0]], gait="walk"), MINT=C(0, 0, "mv_groove", "shock", .8, -.1, way=[[12, 5.6, 1.2], [13.5, 2.3, 2.0]], gait="walk")), [R(1.7, 5.0, .55, ry=-.2)], tr="l",
  cams=[(14, near([1.0, 3.6, 16.4], [0, 4.1, 2.2], [.6, 3.6, 15.4]))])
# ===== 16-32 แดนซ์เข้า ล็อบบี้ ถนน =====
S(16, "office", "party", cam([0, 2.6, 16.6], [0, 4.4, 2], [0, 2.8, 15.2], [0, 4.4, 2]), GRP(["WORK", "PLOY", "MINT"][1::-1] + ["MINT"], "mv_hook"), N3, conf=16, flash=1, cams=[(18, cam([-4.2, 5.4, 14.4], [0, 3.9, 2.4], [-3.2, 5.0, 14.0]))])
S(20, "lobby", "night", cam([-.6, 4.2, 15.8], [-.6, 4.1, 2], [.2, 4.2, 14.8], [-.4, 4.1, 2]), {**W("GUARD", -2.6, 3.0, "idle", "smile", .4, mos=[[21.0, "mv_ring"]], mx=[[21.0, "shock"]]), **W("WORK", 1.6, 2.4, "mv_groove", "dizzy", -.3)}, [R(3.6, 4.0, .8, ry=-.3)], clock="21:00", tr="r", cams=[(22, near([-1.2, 4.6, 11.6], [-2.5, 4.4, 3], [-1.6, 4.6, 10.6]))])
c, i = RUN(24, 4, -8.5, 4.0, 4.6, ["WORK", "GUARD", "PLOY", "MINT"]); S(24, "street", "night", cam([-3.6, 3.2, 20.5], [-4.6, 4.0, 4], [3.2, 3.2, 19.5], [4.0, 4.0, 4], lin=1), c, i, life=2, tr="l")
S(28, "street", "party", cam([2.4, 3.0, 17.5], [0, 4.1, 2.4], [1.2, 3.0, 16.4], [0, 4.1, 2.4]), GRP(["RIDER", "AUNT", "GRAN", "WORK", "PLOY"], ("mv_ring", "mv_hook"), e="laugh"), N3, life=2, cams=[(30, near([-2.4, 3.0, 14.6], [-.6, 4.2, 3], [-1.6, 3.0, 13.6]))])
# ===== 32-48 รถไฟ ร้านสะดวกซื้อ คาเฟ่ =====
S(32, "train", "night", cam([.8, 4.6, 15.4], [0, 4.0, 1.6], [.2, 4.4, 14.4], [0, 4.0, 1.6]), {**W("WORK", 0, 4.0, "mv_groove", "dizzy"), "GUARD": SIT(-3.9, 1.4, "surprised", 1.2), "AUNT": SIT(3.9, 1.4, "doubt", -1.2), "GRAN": SIT(3.9, -2.4, "surprised", -1.2), "RIDER": SIT(-3.9, -2.4, "doubt", 1.2)}, [R(1.7, 5.2, .6, ry=-.2)], tr="z")
S(34, "train", "party", cam([-1.0, 3.0, 16.4], [0, 4.1, 2], [.2, 3.0, 15.4], [0, 4.1, 2]), {**W("WORK", 0, 4.4, "mv_ring", "laugh"), **W("GUARD", -2.5, 2.2, "mv_ring", "shock"), **W("AUNT", 2.5, 2.2, "mv_ring", "shock"), **W("GRAN", 1.3, -1.2, "mv_ring"), **W("RIDER", -1.3, -1.2, "mv_ring")}, conf=33.6)
S(36, "train", "party", near([.6, 4.4, 12.6], [.3, 4.1, 3.6], [-.2, 4.4, 11.6]), {**W("GRAN", 0, 3.8, "mv_hook", "laugh"), **W("GUARD", -2.4, .8, "mv_groove"), **W("AUNT", 2.4, .8, "mv_groove")}, hero="GRAN", tr="r")
S(38, "mart", "night", cam([-2.4, 3.8, 15.8], [0, 4.0, 2], [-1.2, 3.8, 14.8], [0, 4.0, 2]), GRP(["MINT", "RIDER"], "mv_ring", "laugh", 3.2, 3.0), [R(0, 5.0, .7), *N3[:2]], hero="MINT", tr="l", cams=[(40, near([2.8, 5.8, 13.0], [0, 3.9, 2.8], [1.8, 5.4, 12.6]))])
S(42, "cafe", "night", cam([2.2, 4.4, 14.4], [0, 4.2, 1], [1.2, 4.4, 13.4], [0, 4.2, 1]), {**W("BARI", -1.5, 3.0, "idle", "smile", .1, mos=[[43, "mv_ring"]], mx=[[43, "shock"]]), **W("PLOY", 1.6, 2.6, "mv_groove", "laugh", -.2)}, [R(3.2, 4.2, .7, ry=-.3)], hero="BARI", tr="r", cams=[(44, near([-1.0, 3.0, 13.2], [0, 4.3, 2.8], [-.2, 3.0, 12.4]))])
S(46, "street", "party", near([-3.6, 6.4, 15.4], [0, 3.8, 2.6], [-2.8, 6.0, 15.0]), GRP(["BARI", "MINT", "RIDER", "GUARD", "AUNT"], ("mv_groove", "mv_hook")), N3, life=2, hero="BARI")
# ===== 48-64 ฮุก ตลาดคืนปีใหม่ =====
S(48, "market", "party", cam([0, 2.6, 19.5], [0, 4.4, 2], [0, 2.8, 17.4], [0, 4.4, 2]), GRP(["WORK", "GRAN", "PLOY", "GUARD", "AUNT", "MINT"], "mv_hook"), N3, life=2, conf=48, flash=1, tr="z", cams=[(50, near([3.4, 3.0, 14.8], [.5, 4.0, 2.6], [2.4, 3.0, 14.0]))])
S(52, "market", "party", orb(0, 4.2, 2.2, 15.4, -.45, .35, 3.4, 5.0), GRP(["AUNT", "RIDER", "MINT", "BARI", "WORK"], ("mv_ring", "mv_oneday")), N3[:2], life=2, hero="RIDER", conf=51)
S(56, "street", "party", cam([-2.6, 2.4, 18.0], [0, 4.2, 2.4], [-1.2, 2.6, 16.8], [0, 4.2, 2.4]), GRP(["GUARD", "WORK", "BARI", "GRAN", "RIDER"], ("mv_hook", "mv_ring")), N3, life=2, hero="WORK", conf=55, tr="l", cams=[(58, near([1.6, 5.6, 15.0], [0, 3.9, 2.6], [.8, 5.2, 14.6]))])
for k, (w, st) in enumerate((("GRAN", "cafe"), ("GUARD", "lobby"), ("AUNT", "market"), ("WORK", "street"))): S(60 + k, st, "party", near([.6 * (-1) ** k, 3.8, 11.6], [0, 4.3, 3], [.2 * (-1) ** k, 3.8, 10.8]), W(w, 0, 3, "mv_ring"), hero=w, **(dict(clock="22:30") if st == "lobby" else {}))
# ===== 64-72 เงียบ... =====
S(64, "street", "night", cam([0, 4.0, 18.0], [0, 4.0, 2.6], [0, 4.0, 17.2], [0, 4.0, 2.6]), GRP(["WORK", "PLOY", "GUARD", "AUNT", "MINT"], "idle", "surprised"), [R(-2.0, 5.6, .7, still=.05, ry=.3)], life=1)
S(66, "street", "night", near([1.0, 4.4, 10.2], [0, 4.2, 3], [.6, 4.4, 9.2]), W("WORK", 0, 3, "idle", "dizzy", 0, sing=1, mx=[[67.2, "smile"]]), life=0)
S(68, "street", "night", near([-1.4, 1.8, 10.0], [0, 1.5, 4.6], [-.8, 1.7, 8.2]), {}, [R(0, 4.6, 1.0, ry=0)], life=0, shake=.06, st=68)
S(70, "street", "red", cam([0, 3.6, 14.6], [0, 4.2, 2.8], [0, 3.8, 12.8], [0, 4.2, 2.8]), GRP(["PLOY", "WORK", "MINT"], "shocked", "shock", sing=1), life=0, shake=.14, st=70)
# ===== 72-88 เร็ว 2 เท่า ไล่ทั่วเมือง =====
c, i = RUN(72, 4, -7.5, 4.0, 4.0, ["WORK", "PLOY", "GUARD"]); S(72, "beach", "night", cam([-3.0, 3.0, 19.5], [-3.6, 4.0, 3], [3.0, 3.0, 18.5], [3.4, 4.0, 3], lin=1), c, i, flash=1)
S(76, "beach", "party", cam([2.4, 2.8, 16.5], [0, 4.2, 2], [1.0, 2.8, 15.4], [0, 4.2, 2]), GRP(["PLOY", "WORK", "GUARD", "GRAN", "BARI"], ("mv_ring", "mv_hook")), N3, conf=75, tr="z")
S(78, "train", "party", cam([.8, 2.8, 15.0], [0, 4.1, 2.4], [-.2, 2.8, 14.0], [0, 4.1, 2.4]), GRP(["WORK", "AUNT", "RIDER"], ("mv_ring", "mv_groove"), sx=2.3), conf=77, tr="l")
S(80, "cafe", "party", near([-2.6, 5.4, 14.0], [0, 4.0, 2.4], [-1.8, 5.0, 13.4]), GRP(["BARI", "MINT", "GRAN"], ("mv_hook", "mv_ring")), N3[:2], hero="BARI", conf=79, tr="r")
S(82, "mart", "party", cam([2.0, 2.6, 15.0], [0, 4.1, 2.4], [1.0, 2.6, 14.0], [0, 4.1, 2.4]), GRP(["RIDER", "GUARD", "PLOY"], ("mv_oneday", "mv_ring")), hero="GUARD", conf=81, tr="l")
c, i = RUN(84, 4, -7.5, 2.4, 3.4, ["WORK", "PLOY", "GUARD", "MINT", "RIDER"]); S(84, "roof", "night", cam([2.8, 3.6, 19.5], [-3.0, 4.2, 2], [1.2, 3.4, 18.0], [1.6, 4.2, 2], lin=1), c, i, tr="z", **ROOF())
# ===== 88-104 ดาดฟ้า มือถือยักษ์ =====
BIG = R(0, -5.4, 3.3, flat=1); CR7 = ["WORK", "PLOY", "GUARD", "MINT", "RIDER", "AUNT", "GRAN"]
S(88, "roof", "party", cam([0, 3.0, 21.0], [0, 5.4, 0], [0, 3.6, 18.6], [0, 5.2, 0]), GRP(CR7, "mv_hook", z=3.4), [BIG], conf=88, flash=1, **ROOF())
S(92, "roof", "party", orb(0, 4.8, 1.2, 17.5, .5, -.4, 2.6, 5.4), GRP(CR7, ("mv_ring", "mv_hook"), z=3.4), [BIG], conf=91, **ROOF())
S(96, "roof", "party", near([1.4, 3.6, 13.0], [0, 4.2, 3.2], [.6, 3.6, 12.0]), GRP(["GRAN", "AUNT"], ("mv_oneday", "mv_hook"), z=3.4), [BIG], hero="GRAN", conf=95, tr="l", **ROOF())
S(98, "roof", "party", near([-1.4, 3.4, 13.0], [0, 4.2, 3.2], [-.6, 3.4, 12.0]), GRP(["GUARD", "RIDER"], ("mv_hook", "mv_oneday"), z=3.4), [BIG], hero="GUARD", conf=97, tr="r", **ROOF())
S(100, "roof", "party", cam([3.0, 7.6, 17.0], [0, 4.4, .6], [1.4, 6.4, 17.6], [0, 4.6, .6]), GRP(CR7, ("mv_ring", "mv_oneday"), z=3.4), [BIG], conf=99, **ROOF())
# ===== 104-108 นับถอยหลัง =====
for k, (ws, st, z) in enumerate(((["AUNT", "RIDER"], "street", 0), (["GRAN", "BARI"], "market", 0), (["GUARD", "MINT"], "roof", 0), (["WORK", "PLOY"], "roof", 0))):
    S(104 + k, st, "party", near([.5 * (-1) ** k, 3.6, 12.8], [0, 4.6, 3], [0, 3.6, 11.8]), GRP(ws, "mv_ring", sing=1), hero=ws[0], txt=[[104 + k, str(4 - k), 470, 340, "#ffd84a"]], life=2, **(ROOF() if st == "roof" else {}))
# ===== 108-124 พลุ =====
S(108, "roof", "night", cam([0, 2.2, 20.5], [0, 7.4, 0], [0, 3.0, 23.0], [0, 8.0, 0]), GRP(CR7, "mv_ring", z=3.4), [], fwk=1, conf=108, flash=1, txt=[[108.1, "สวัสดีปีใหม่!", 330, 150, "#ffd84a"]], **ROOF())
S(112, "street", "party", cam([-2.8, 2.4, 18.5], [0, 4.4, 2.4], [-1.2, 2.6, 17.2], [0, 4.4, 2.4]), GRP(["AUNT", "BARI", "RIDER", "GRAN", "MINT"], ("mv_hook", "mv_ring")), N3, life=2, conf=111, hero="BARI", tr="l", cams=[(114, near([2.4, 5.6, 15.2], [0, 4.0, 2.6], [1.4, 5.2, 14.8]))])
S(116, "roof", "night", orb(0, 5.6, 0, 20.0, -.4, .4, 3.0, 6.4), GRP(CR7, ("mv_oneday", "mv_ring"), z=3.4), [], fwk=1, conf=115, **ROOF())
S(120, "roof", "party", cam([-1.6, 3.2, 14.4], [.4, 4.2, 2.6], [-.6, 3.4, 12.6], [.6, 4.2, 2.6]), dict(WORK=C(0, 0, "mv_run", "determined", .84, way=[[120, -5.4, 2.4], [122.2, .2, 3.4]], mos=[[122.2, "mv_ring"]], mx=[[122.2, "laugh"]], ry=.2), **W("PLOY", -3.0, -.4), **W("GUARD", 3.4, -.6), **W("MINT", .2, -1.6)), [R(2.4, 4.2, .9, ry=-.35)], conf=119, **ROOF())
# ===== 124 รับสาย =====
TALK = dict(ra=[-1.2, -.3], re=1.9)
S(124, "roof", "night", near([1.0, 4.4, 12.6], [0, 4.2, 2.6], [.5, 4.4, 11.0]), {**W("WORK", 0, 3.4, "idle", "smile", .1, sing=1, q=TALK), **W("PLOY", -2.5, .8, "idle", "surprised", .3), **W("GUARD", 2.6, .8, "idle", "surprised", -.3)}, [H("mob", "WORK", 1, (-.3, .55, .5), 1.35, hr=2.7)], **ROOF())
S(126, "office", "lone", cam([-2.2, 4.2, 13.4], [0, 4.2, 2], [-1.0, 4.2, 11.2], [0, 4.3, 2]), W("BOSS", 0, 2.8, "mv_groove", "smile", .1, sing=1, q=TALK), [H("mob", "BOSS", 1, (-.3, .55, .5), 1.35, hr=2.7)], hero="BOSS", tr="z")
S(129.2, "roof", "red", cam([0, 3.4, 16.6], [0, 4.3, 2.4], [0, 3.8, 14.2], [0, 4.3, 2.4]), GRP(["PLOY", "WORK", "GUARD", "MINT", "RIDER"], "shocked", "shock", sing=1), shake=.2, st=129.2, flash=1, **ROOF())
S(132, "office", "gold", cam([1.8, 3.6, 13.4], [.5, 4.1, 2.6], [1.0, 3.6, 12.2], [.5, 4.1, 2.6]), W("BOSS", -.7, 2.8, "mv_ring", "shock", .1), [R(2.1, 4.0, .9, ry=-.3, text="แม่", face="❤", col="#35c9a0")], hero="BOSS", flash=1)
S(134, "office", "gold", near([-1.0, 4.4, 10.4], [0, 4.3, 2.8], [-.5, 4.4, 9.0]), W("BOSS", 0, 2.8, "idle", "surprised", 0, q=TALK, mx=[[135.0, "cry"]]), [H("mob", "BOSS", 1, (-.3, .55, .5), 1.35, hr=2.7)], hero="BOSS")
S(136.2, "roof", "party", cam([0, 3.0, 17.6], [0, 4.8, 1.4], [0, 3.4, 19.0], [0, 5.0, 1.4]), {**GRP(["PLOY", "BOSS", "WORK", "GUARD", "MINT", "AUNT"], "mv_ring", "laugh", 3.2, sing=1)}, [], hero="BOSS", conf=136.2, flash=1, **ROOF())
S(138.5, "roof", "sunset", cam([0, 4.0, 17.0], [0, 5.6, 0], [0, 4.4, 19.0], [0, 6.2, 0]), GRP(["PLOY", "BOSS", "WORK", "GUARD", "MINT", "GRAN"], "mv_bye", "laugh", 2.6), [], hero="BOSS", txt=[[138.7, "ใครโทรมาทีไร", 370, 120, "#ffffff"], [139.3, "งานเข้าทุกที?", 520, 160, "#ffd84a"], [140.3, "แท็กเขามา 👇", 680, 92, "#ffffff"]], **ROOF())
Y, P_, G_ = "#ffd84a", "#ff9ec4", "#8fe0ff"
SUBS = [(.1, 1.95, "คืนสิ้นปี\nยังไม่ได้กลับบ้าน"), (2.05, 3.95, "มือถือดัง...\nใครโทรมา?"), (5.9, 7.95, "\"ขามันขยับเอง!\"", Y), (8.1, 11.9, "เต้นอยู่\nกดรับไม่ได้!"), (12.3, 15.9, "\"ทำไมหยุดไม่ได้!\"", P_), (16.2, 19.9, "ใครได้ยิน...ต้องเต้น!"), (21.1, 23.9, "ลุงยามก็ไม่รอด"), (24.1, 27.9, "มือถือหนีไปแล้ว!\nตามเร็ว!"), (28.2, 31.9, "ลามไปทั้งถนน"),
  (32.1, 33.9, "ขึ้นรถไฟหนี..."), (34.1, 37.9, "ไม่ทันแล้ว!"), (38.2, 41.9, "ร้านสะดวกซื้อก็โดน"), (43.1, 45.9, "\"กาแฟหกหมดแล้ว!\"", P_), (50.1, 55.9, "ใครก็ได้\nกดรับสายที!"), (64.3, 65.9, "หยุดแล้ว...?"), (66.2, 67.9, "\"หยุดสักที\"", Y), (68.2, 69.9, "..."), (70.1, 71.9, "\"ไม่นะ!!\"", Y), (72.1, 75.9, "หนีไปถึงทะเล!"), (84.1, 87.9, "ขึ้นดาดฟ้าแล้ว!"), (88.2, 91.9, "ทายซิ\nใครโทรมา?"), (92.2, 95.9, "ดูดีๆ...\nใครหายไปทั้งคลิป?"),
  (120.2, 123.9, "เที่ยงคืนพอดี\nกดรับได้แล้ว!"), (124.2, 125.95, "\"ฮัลโหล?\"", Y), (126.2, 129.1, "\"พรุ่งนี้มาทำงาน\nด้วยนะ\"", G_), (129.3, 131.9, "\"ห๊าาา!!\"", Y), (132.1, 133.9, "แต่แล้ว...\nมือถือบอสก็ดัง"), (134.1, 136.1, "\"กลับบ้านได้แล้วลูก\"", P_), (136.3, 138.4, "\"ครับแม่!\nทุกคน หยุดยาว!\"", G_)]
M_, F_, CR = B.M_, B.F_, B.CR
VO = [(5.9, "WORK", "ขามันขยับเอง!", M_, 12, 10, 1.1), (12.7, "PLOY", "ทำไมหยุดไม่ได้!", F_, 20, 10, 1.1), (43.3, "BARI", "กาแฟหกหมดแล้ว!", F_, 12, 10, 1.1), (66.2, "WORK", "หยุดสักที", M_, 10, -8, 1.1), (124.5, "WORK", "ฮัลโหล", M_, 10, -4, 1.1), (126.4, "BOSS", "พรุ่งนี้มาทำงานด้วยนะ", M_, -10, -4, 1.2), (134.1, "MOM", "กลับบ้านได้แล้วลูก", F_, -18, -6, 1.2), (136.25, "BOSS", "ครับแม่! ทุกคน หยุดยาว!", M_, -6, 22, 1.2)]
VO += [(t, "*", w, v, p, r, .5) for t, w in ((70.1, "ไม่นะ!"), (104, "สี่!"), (105, "สาม!"), (106, "สอง!"), (107, "หนึ่ง!"), (108.05, "สวัสดีปีใหม่!"), (129.25, "ห๊า!")) for v, p, r in CR]
# เสียงหมู่ร้องรับเข้าจังหวะ: (เวลาเริ่มห้อง, [(จังหวะที่, กว้างกี่จังหวะ, คำ)]) 1 จังหวะ = .5 วิ
HELLO = [(0, 2, "ฮัลโหล!"), (2, 2, "ฮัลโหล!"), (4, 3, "ใครโทรมา!")]; PICK = [(0, 2, "รับสิ!"), (2, 2, "รับสิ!"), (4, 3, "รับสายที!")]
MOVE = [(0, 2, "เต้นสิ!"), (2, 2, "เต้นสิ!"), (4, 3, "อย่าหยุด!")]; NEWY = [(0, 2, "ปีใหม่!"), (2, 2, "ปีใหม่!"), (4, 3, "สุขสันต์นะ!")]; RUNN = [(0, 2, "ตามไป!"), (2, 2, "ตามไป!"), (4, 3, "อย่าหนี!")]
CHANT = [(16, MOVE), (28, MOVE), (48, HELLO), (52, PICK), (56, HELLO), (60, PICK), (72, RUNN), (84, RUNN), (88, HELLO), (92, PICK), (96, HELLO), (100, MOVE), (112, NEWY), (116, MOVE), (120, NEWY)]
