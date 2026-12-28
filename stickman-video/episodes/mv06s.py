"""MV06 "ริงโทนปีใหม่" เวอร์ชันเพลงร้อง (song_mv06s_A) · make: studio/mv/make_mv06s.py · PAGE=story_mv4 · ภาพทุกช็อตตรงเนื้อร้อง
เพลงตัดต่อ: 0-4 วิ = ท่อนฮุก (เพลง 33.53) แล้วต่อด้วยเพลงตั้งแต่ 5.53 -> เวลาในคลิป = เวลาในเพลง - 1.53 · พลอยเป็นคนร้องนำ (เสียงผู้หญิง)
คืนสิ้นปี มือถือพลอยดัง ใครได้ยินต้องเต้น ตามรับไปทั้งเมือง เที่ยงคืนรับได้ ทายกันว่าใครโทรมา... บอส! แล้วแม่บอสก็โทรมา"""
import copy, importlib.util, os
_s = importlib.util.spec_from_file_location("mv06", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mv06.py")); O = importlib.util.module_from_spec(_s); _s.loader.exec_module(O)
OLD = {s["at"]: s for s in O.SHOTS}; O.SHOTS.clear(); O.BLK.clear()
SHOTS, C, SIT, I, H, cam, near, orb, R, W, GRP, N3, ROOF, SZ = O.SHOTS, O.C, O.SIT, O.I, O.H, O.cam, O.near, O.orb, O.R, O.W, O.GRP, O.N3, O.ROOF, O.SZ; NAME, END = "mv06s", 154.0
SW = {"WORK": "PLOY", "PLOY": "WORK"}; ALLS = "*"
def _sing(ch, sing):
    for w, q in ch.items(): q.pop("sing", None); (sing == ALLS or w in sing) and q.update(sing=1)
def P(at, old, sing=(), cams=None, ch=None, swap=1, **v):   # ช็อตเดิมจาก mv06 วางเวลาใหม่ สลับให้พลอยเป็นตัวนำ
    s = copy.deepcopy(OLD[old]); s["at"] = at; w = s["v"]
    if swap:
        w["ch"] = {SW.get(k, k): q for k, q in w["ch"].items()}; w["hero"] = SW.get(w.get("hero"), w.get("hero"))
        for i in w["items"]:
            if "hold" in i: i["hold"][0] = SW.get(i["hold"][0], i["hold"][0])
        for k in SW: k in w["ch"] and w["ch"][k].update(s=SZ[k])
    if cams is not None: w["cams"] = [[t, w["cams"][i][1]] for i, t in enumerate(cams)]
    _sing(w["ch"], sing)
    for q, o in (ch or {}).items(): w["ch"][q].update(o)
    w.update(v); [w.pop(k) for k in [k for k, x in w.items() if x is None]]; SHOTS.append(s)
def S(at, set_, mood, cm, ch, items=(), sing=(), blk=0, **k):
    if set_ == "street": O.BLK[at] = blk
    k.setdefault("hero", "PLOY"); _sing(ch, sing); O.S(at, set_, mood, cm, ch, items, **k)
RUN, DK = O.RUN, O.DK; L = "PLOY"; BIG = R(0, -5.4, 3.3, flat=1); CR7 = ["PLOY", "WORK", "GUARD", "MINT", "RIDER", "AUNT", "GRAN"]; SHAKE = [[0, 0]]
# ===== ฮุกเปิด =====
P(0, 88, ALLS, conf=.0, flash=None); S(2.4, "roof", "party", near([-1.4, 4.0, 15.4], [.2, 4.2, 2.6], [-.8, 4.0, 14.2]), {**W("PLOY", -1.0, 2.8, "gesture", "shock", .35), **W("WORK", 2.2, 1.0, "mv_ring", "laugh", -.1), **W("GUARD", -3.6, .6, "mv_ring", "laugh", .1)}, [R(1.75, 2.8, .85, y=.9, ry=-.35)], ALLS, conf=1, tr="z", **ROOF())
# ===== ท่อน 1 =====
P(4.0, 0, L, cam=cam([.8, 6.6, 9.6], [.6, 3.7, .6], [.6, 6.4, 8.8], [.6, 3.7, .6]), ch=dict(PLOY=dict(mx=[[1.0, "sad"]])), txt=[[.1, "ริงโทน", 300, 180, "#ffd84a"], [.35, "ปีใหม่", 470, 130, "#ffffff"]])
S(7.4, "office", "gold", cam([3.6, 5.2, 13.0], [0, 3.6, .6], [2.4, 4.9, 12.0], [0, 3.6, .6]), dict(PLOY=SIT(0, 0, "dizzy", .25), GUARD=C(-3.6, -2.6, "idle", "smile", .88, .4)), DK + [R(2.1, 1.9, .55, 2.26, ry=-.2, still=0)], L)
S(9.6, "office", "gold", near([3.0, 4.2, 7.2], [1.9, 3.3, 1.6], [2.6, 4.1, 6.4]), dict(PLOY=SIT(0, 0, "surprised", .3)), DK + [R(2.0, 1.9, .62, 2.26, ry=.12)], L, tr="z", shake=.05, st=9.6, cams=[(11.4, near([-1.6, 6.0, 11.4], [.9, 3.6, .8], [-1.0, 5.8, 10.6]))])
S(13.5, "office", "gold", cam([-1.4, 3.6, 13.0], [.4, 4.1, 2.6], [-.7, 3.6, 12.2], [.4, 4.1, 2.6]), W("PLOY", -.9, 2.8, "gesture", "determined", .45, mos=[[15.1, "mv_ring"]], mx=[[15.1, "shock"]]), [R(1.75, 2.6, .8, y=.5, ry=-.25)], L, cams=[(15.1, near([1.6, 3.8, 14.0], [.4, 4.1, 3], [1.0, 3.8, 13.0]))])
S(17.6, "office", "gold", near([1.6, 1.5, 9.0], [0, 1.25, 3], [.9, 1.5, 8.4]), W("PLOY", -.3, 3.0, "mv_hook", "shock", .1), [R(1.7, 2.2, .75, y=.5, ry=-.2)], L, tr="z", cams=[(19.2, near([-1.4, 4.1, 13.4], [.4, 4.1, 3], [-.8, 4.1, 12.4]))])
P(20.9, 16, (), conf=0, flash=None, cams=None)
# ===== ลุงยาม + ทั้งถนน =====
P(22.4, 20, L, cams=[1.7], ch=dict(GUARD=dict(mos=[[1.3, "mv_ring"]], mx=[[.4, "surprised"], [1.3, "laugh"]])))
P(26.1, 28, L, cams=[1.5]); P(28.9, 24, tr="l")
# ===== ฮุก 1 =====
P(32.0, 48, ALLS, cams=None); S(34.3, "market", "party", near([1.0, 3.8, 15.4], [0, 4.2, 3], [.5, 3.8, 14.4]), {**W("GUARD", -2.0, 3.0, "gesture", "surprised", .3), **W("MINT", 2.0, 3.0, "gesture", "surprised", -.3)}, [R(0, .6, 1.5, y=.4)], ALLS, life=2, tr="z", hero="MINT")
P(36.3, 38, ALLS, cams=None); P(38.4, 46, ALLS)
P(40.2, 52, ALLS, conf=0); S(42.4, "cafe", "party", near([-1.0, 3.8, 15.4], [0, 4.2, 3], [-.5, 3.8, 14.4]), {**W("GRAN", -2.0, 3.0, "gesture", "surprised", .3), **W("BARI", 2.0, 3.0, "gesture", "surprised", -.3)}, [R(0, .6, 1.5, y=.4)], ALLS, tr="z", hero="BARI")
P(44.2, 56, ALLS, conf=0, cams=None); P(46.4, 34, ALLS, conf=0); P(48.4, 61, ())
# ===== ท่อน 2 =====
c, i = RUN(49.8, 3.2, -6.5, 3.5, 4.4, ["PLOY", "WORK", "GUARD"]); S(49.8, "street", "night", cam([-1.8, 3.2, 18.5], [-2.4, 4.0, 4], [.6, 3.2, 17.8], [.8, 4.0, 4], lin=1), c, i, L, blk=-3, life=2, tr="l")
P(51.4, 32, L)
S(53.6, "train", "night", near([-1.0, 4.6, 11.0], [2.8, 3.5, 1.4], [-.4, 4.5, 10.0]), dict(GRAN=SIT(3.9, 1.4, "surprised", -.9), PLOY=C(.4, .6, "mv_groove", "dizzy", .8, .3)), [], L, hero="GRAN")
P(55.1, 36, L); P(57.6, 42, L, cams=[2.0], ch=dict(BARI=dict(mos=[[.8, "mv_ring"]], mx=[[.8, "shock"]])))
S(61.5, "street", "night", near([1.2, 4.1, 14.6], [.4, 4.1, 3], [.6, 4.1, 13.2]), W("PLOY", -.7, 3.0, "mv_beg", "cry", .1), [R(1.8, 2.6, .8, y=.6, ry=-.2)], L, blk=2, life=2)
S(63.6, "street", "party", cam([-1.0, 3.4, 17.6], [0, 4.1, 2.6], [-.4, 3.4, 16.6], [0, 4.1, 2.6]), GRP(["MINT", "RIDER", "AUNT", "BARI", "GUARD"], ("mv_hook", "mv_ring")), N3, blk=2, life=2, hero="RIDER")
P(66.0, 72, L, flash=None); P(70.0, 84, L, cams=None); P(73.9, 92, (), conf=0)
# ===== ฮุก 2 =====
S(76.0, "roof", "party", cam([0, 2.2, 17.0], [0, 4.8, 1], [0, 2.4, 15.6], [0, 4.8, 1]), GRP(["PLOY", "GUARD", "WORK", "MINT", "AUNT"], "mv_ring", z=3.4), [BIG], ALLS, conf=76, flash=1, **ROOF())
P(78.4, 96, ALLS); P(80.3, 98, ALLS); P(82.4, 76, ALLS, conf=0); P(84.2, 78, ALLS); P(86.4, 82, ALLS); P(88.2, 80, ALLS); P(90.4, 100, ALLS)
# ===== ท่อนเบา + นับ =====
BEN = {}; S(92.6, "roof", "lone", near([-1.6, 4.6, 12.0], [0, 4.0, 3], [-.8, 4.5, 10.4]), {**W("PLOY", 0, 3.2, "idle", "sad"), **W("WORK", -2.6, 1.0, "idle", "dizzy", .2), **W("GUARD", 2.6, 1.0, "idle", "sad", -.2)}, [], L, **ROOF())
S(94.5, "roof", "lone", cam([3.0, 4.4, 14.5], [1.4, 4.0, 2], [-3.0, 4.4, 14.5], [-1.4, 4.0, 2], lin=1), GRP(["GRAN", "MINT", "WORK", "AUNT", "GUARD"], "idle", "dizzy"), [], hero="MINT", **ROOF())
S(96.6, "roof", "gold", cam([0, 3.8, 16.6], [0, 4.4, 2], [0, 3.8, 14.8], [0, 4.4, 2]), GRP(["GUARD", "PLOY", "WORK", "MINT", "GRAN"], "holdhands", "happy"), [], L, cams=[(98.6, near([1.2, 4.3, 10.8], [0, 4.2, 3.0], [.6, 4.3, 9.8]))], **ROOF())
for k, o in enumerate((104, 105, 106, 107)): P(100.4 + k, o, ALLS)
P(104.5, 108, conf=0); P(106.6, 116, conf=None)
# ===== ฮุกสุดท้าย =====
S(108.7, "roof", "party", near([-1.4, 3.8, 14.4], [0, 4.3, 3], [-.6, 3.8, 13.0]), GRP(["WORK", "PLOY", "GUARD", "MINT"][:3] + ["MINT", "RIDER"], ("mv_oneday", "mv_ring")), [], ALLS, conf=108.7, flash=1, fwk=1, **ROOF())
P(110.9, 120, ALLS); P(115.0, 112, ALLS, cams=[2.0], conf=0)
S(119.3, "roof", "gold", near([1.2, 4.1, 15.0], [.5, 4.1, 3], [.7, 4.1, 13.4]), W("PLOY", -.8, 3.2, "gesture", "surprised", .3), [R(1.8, 2.8, .85, y=.7, ry=-.3)], L, **ROOF())
# ===== ทายว่าใครโทร =====
for k, (w, st, g, no, mo) in enumerate((("GRAN", "beach", "ยาย?", "ไม่ใช่!", "mv_hook"), ("RIDER", "street", "พัสดุ?", "ส่งแล้ว!", "mv_ring"), ("GUARD", "lobby", "ลุงยาม?", "ลุงเต้นอยู่!", "mv_hook"), ("WORK", "market", "แฟน?", "ยังโสด!", "mv_oneday"))):
    S(122.5 + 2 * k, st, "party", near([.9 * (-1) ** k, 3.8, 12.2], [0, 4.7, 3], [.4 * (-1) ** k, 3.8, 11.2]), W(w, 0, 3, "idle", "smile", mos=[[123.5 + 2 * k, mo]], mx=[[123.4 + 2 * k, "laugh"]]), hero=w, tr="lr"[k % 2], blk=1, conf=123.5 + 2 * k, txt=[[122.55 + 2 * k, g, 330, 190, "#ffd84a"], [123.5 + 2 * k, no, 510, 120, "#ffffff"]], life=2 if st in ("street", "market") else 0, **(dict(clock="00:05") if st == "lobby" else {}))
S(130.5, "roof", "party", cam([0, 3.0, 18.0], [0, 4.6, 1], [0, 3.2, 16.0], [0, 4.6, 1]), GRP(["GUARD", "PLOY", "WORK", "MINT", "RIDER", "AUNT", "GRAN"], ("mv_ring", "mv_hook"), z=3.0), [BIG], conf=130.5, cams=[(132.5, orb(0, 4.8, 1.2, 16.0, -.4, .3, 3.0, 5.0))], **ROOF())
S(134.5, "roof", "night", near([-1.2, 4.1, 14.6], [.5, 4.1, 3], [-.5, 4.1, 12.8]), W("PLOY", -.8, 3.0, "gesture", "scared", .4), [R(1.8, 2.8, .85, y=.7, ry=-.3)], **ROOF())
S(136.5, "roof", "night", near([-.6, 1.9, 11.6], [0, 1.75, 4.6], [0, 1.8, 9.6]), {}, [R(0, 4.6, 1.0, ry=0)], shake=.06, st=136.5, **ROOF())
S(138.4, "roof", "red", near([.5, 1.9, 11.0], [0, 1.75, 4.6], [0, 1.8, 10.2]), {}, [R(0, 4.6, 1.0, ry=0, text="บอส", face="😎", col="#2b6cff")], shake=.12, st=138.4, tr="z", **ROOF())
P(139.6, 129.2, ALLS, tr=None)
# ===== ตอนจบ =====
P(141.4, 126, ["BOSS"]); S(144.0, "roof", "red", near([1.0, 4.2, 14.4], [0, 4.3, 3], [.4, 4.2, 11.8]), {**W("PLOY", 0, 3.2, "shocked", "shock"), **W("WORK", -2.5, 1.0, "shocked", "shock", .15), **W("GUARD", 2.6, 1.0, "shocked", "shock", -.15)}, [], ALLS, shake=.16, st=144.0, **ROOF()); P(145.4, 132, ()); P(146.8, 134, ()); P(149.0, 136.2, ["BOSS"]); P(151.0, 138.5, (), txt=[[.1, "ใครโทรมาทีไร", 370, 120, "#ffffff"], [.4, "งานเข้าทุกที?", 520, 160, "#ffd84a"], [.8, "แท็กเขามา 👇", 680, 92, "#ffffff"]])
Y, P_, G_ = "#ffd84a", "#ff9ec4", "#8fe0ff"
_h, _p = "ฮัลโหล ฮัลโหล\nใครโทรมา", "รับสิ รับสิ\nรับไม่ได้"; _y = "ยิ่งดัง ยิ่งเต้น\nหยุดไม่ไหว"; T = lambda s: s - 1.532
HK = lambda s: [(s, 2.25, _h), (s + 2.35, 1.75, _p), (s + 4.3, 1.95, _h), (s + 6.4, 1.75, _y)]
RAW = [(6.9, 1.35, "คืนสิ้นปี"), (9.55, 1.55, "ยังนั่งทำงาน"), (11.3, 1.3, "มือถือดัง"), (13.1, 1.2, "อยู่บนโต๊ะ"), (15.3, 1.1, "จะกดรับ"), (16.6, 1.5, "แต่มือไม่ว่าง"), (19.3, 1.2, "ขามันเต้น"), (20.9, 1.5, "ไม่ยอมหยุด"), (23.9, 2.6, "ลุงยามได้ยิน\nลุงก็เต้น"), (27.75, 2.7, "คนทั้งถนน\nก็เต้นตาม")] + HK(33.55) + HK(41.6) + \
  [(51.4, 2.7, "วิ่งไล่ไป\nถึงบนรถไฟ"), (55.3, 3.0, "คุณยายลุก\nขึ้นมาเต้น"), (59.3, 3.0, "ร้านกาแฟ\nก็หกทั้งแก้ว"), (63.2, 2.9, "ใครก็ได้\nกดรับที"), (67.6, 2.9, "มือถือหนีไป\nถึงทะเล"), (71.6, 3.0, "กระโดดขึ้นไป\nบนดาดฟ้า")] + HK(77.5) + HK(85.6) + \
  [(94.3, 2.6, "ปีนี้เหนื่อย\nมามากแล้ว"), (98.2, 2.8, "คืนนี้ขอ\nเต้นด้วยกัน"), (110.4, 2.1, "สวัสดี\nสวัสดีปีใหม่"), (112.65, 3.8, "ฮัลโหล ฮัลโหล\nรับได้แล้ว"), (116.6, 4.0, "สวัสดี\nสวัสดีปีใหม่"), (121.0, 2.0, "ใครโทรมา"), (140.85, 1.4, "บอสโทรมา!")]
LY = [(.0, 2.35, _h, .02, 2.2), (2.42, 3.98, _p, 2.45, 3.95)] + [(round(T(s) - .1, 3), round(T(s) + d + .15, 3), w, round(T(s), 3), round(T(s) + d, 3)) for s, d, w in RAW]
LY = [(a, min(b, LY[i + 1][0] - .02) if i + 1 < len(LY) else b, *r) for i, (a, b, *r) in enumerate(LY)]
SUBS = [(130.7, 134.4, "แล้วใครล่ะ?\nทายก่อน!", Y), (141.5, 143.9, "\"พรุ่งนี้มาทำงาน\nด้วยนะ\"", G_), (144.05, 145.3, "\"ห๊าาา!!\"", Y), (145.5, 146.7, "แต่แล้ว...\nมือถือบอสก็ดัง"), (146.9, 148.9, "\"กลับบ้านได้แล้วลูก\"", P_), (149.05, 150.95, "\"ครับแม่!\nทุกคน หยุดยาว!\"", G_)]
M_, F_, CR = O.M_, O.F_, O.CR
VO = [(141.6, "BOSS", "พรุ่งนี้มาทำงานด้วยนะ", M_, -10, -4, 1.2), (146.9, "MOM", "กลับบ้านได้แล้วลูก", F_, -18, -6, 1.2), (149.05, "BOSS", "ครับแม่! ทุกคน หยุดยาว!", M_, -6, 22, 1.2)] + [(144.05, "*", "ห๊า!", v, p, r, .5) for v, p, r in CR]
