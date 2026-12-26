"""MV03 "เธอมาแค่วันเดียว" : ช็อตทั้งเพลง (เวลา = เวลาในไฟล์เพลงแบบ B ก่อนตัด · make_mv03.py ตัดดนตรี 8.31-14.31)
กติกา: เหตุการณ์ในภาพใช้เวลาของ "คำ" (w = เวลาในเพลง) ไม่ใช่เวลาต้นช็อต · พื้นยืน y = -4.6"""
SHOTS = []; END = 146.3; Y = -4.6
R = "เธอมาแค่วันเดียว"; G = "เธอกลับมาแล้ว"
def C(x, mo="mv_oneday", expr="happy", s=.85, ry=0, z=1.0, y=Y, **k): return dict(p=[x, y, z], mo=mo, expr=expr, s=s, ry=ry, **k)
def D(t, x=0, w=12, **k): return dict(k="date", text=str(t), p=[x, k.pop("y", Y), 0], w=w, **k)
def L(text, x, y, w, h, z=.4, **k): return dict(k="label", text=text, p=[x, y, z], w=w, h=h, **k)
def I(k, x=0, y=Y, z=0, s=1.0, **o): return dict(k=k, p=[x, y, z], s=s, **o)
def bill(text, amt, x, col="#ff4a5e", s=.9, z=0, **o): return I("bill", x, Y, z, s, text=text, amt=amt, col=col, **o)
def K(d, x=0, dy=0, px=0, py=0, d2=None, x2=None, dy2=None, px2=None, py2=None, **k):   # d = ระยะกล้อง · จัดให้เนื้อเพลงอยู่ใต้บล็อกวันที่เสมอ
    ty = lambda q: -9.05 + .183 * q if q >= 20 else -5.4 + (20 - q) * .42
    d2 = d2 or d; x2 = x if x2 is None else x2; dy2 = dy if dy2 is None else dy2; px2 = 0 if px2 is None else px2; py2 = py if py2 is None else py2
    a, b = ty(d) + dy, ty(d2) + dy2
    return dict(p=[x + px, a + .4 + py, d], t=[x, a, 0], p2=[x2 + px2, b + .4 + py2, d2], t2=[x2, b, 0], **k)
def S(at, lyr, cm, ch=None, items=(), voice=None, **v):
    if lyr and "\n" in lyr: cm = {k: ([q[0], q[1] - .8, q[2]] if isinstance(q, list) else q) for k, q in cm.items()}   # เนื้อสองบรรทัด: ยกฉากขึ้นให้พ้นเลขวันที่
    def rel(o):                                                              # ค่าที่ขึ้นต้นด้วย w: เวลาในเพลง -> เวลาในช็อต
        for a, b in (("wt", "t"), ("woff", "off"), ("wring", "ring")):
            if a in o: o[b] = round(o.pop(a) - at, 3)
        if "wpath" in o: o["path"] = [[round(t - at, 3), X] for t, X in o.pop("wpath")]
        if "whop" in o: o["hop"] = [[round(t - at, 3), X] for t, X in o.pop("whop")]
        if "wmx" in o: o["mx"] = [[round(t - at, 3), e] for t, e in o.pop("wmx")]
        return o
    for q in ("rayt", "rayoff", "conf", "stop", "st"):
        if q in v: v[q] = round(v[q] - at, 3)
    if "stamp" in v: v["stamp"] = [[round(t - at, 3), n] for t, n in v["stamp"]]
    if "mood2" in v: v["mood2"] = [round(v["mood2"][0] - at, 3), v["mood2"][1]]
    if "txt" in v: v["txt"] = [[round(t[0] - at, 3)] + list(t[1:]) for t in v["txt"]]
    if "count" in v: v["count"] = [round(v["count"][0] - at, 3), round(v["count"][1] - at, 3)] + list(v["count"][2:])
    SHOTS.append(dict(at=at, lyr=lyr, voice=voice, v=dict(cam=cm, ch={k: rel(dict(c)) for k, c in (ch or {}).items()}, items=[rel(dict(i)) for i in items], **v)))
def trio(mo="mv_oneday", e=("happy", "happy", "happy"), sing=("WORK", "PLOY", "MINT"), sx=3.3, **k):
    o = dict(WORK=C(0, mo, e[0], .85, z=1.6), PLOY=C(-sx, mo, e[1], .74, .1, .2), MINT=C(sx, mo, e[2], .74, -.1, .2))
    for w in sing: o[w]["sing"] = 1
    for w, q in k.items(): o[w].update(q)
    return o
def pig(thin, x=-3.9, y=Y, z=1.8, s=.6): return I("pig", x, y, z, s, thin=thin)
def rise(h=3.0): return dict(k="date", text=" ", p=[0, Y + h, -1.6], w=4.2, h=h + .2)
RENT, POWER, PHONE = ("ค่าห้อง", "-4,500"), ("ค่าไฟ", "-1,850"), ("ผ่อนมือถือ", "งวด 1")

# ---------- ฮุกเปิด: เธอเป็นแค่เงา ----------
S(0.0, R, K(31, px=2, d2=27), dict(WORK=C(-2.3, "mv_oneday", "happy", .85, .25, sing=1)), [D(25, on=1), I("coin", 2.0, z=-.3, s=1.05, dark=1, up=[1.0, 1.0])], (.3, 2.2), mood="gold", ray=[2.0, -1.6], flash=1, day=24)
S(2.31, R, K(26, x=1, px=-5, d2=24, px2=-2), dict(WORK=C(-1.6, "mv_oneday", "smile", .85, .4, 1.6, sing=1)), [D(25, on=1), I("coin", 2.1, z=-.6, s=1.15, dark=1, up=[1.2, .4])], (2.4, 4.3), mood="gold", ray=[2.1, -1.3], day=24)
S(4.31, "แล้วเธอก็ไป", K(30, d2=26), dict(WORK=C(-2.0, "mv_bye", "surprised", .85, .3, sing=1, wmx=[[6.1, "cry"]])), [D(25, on=1), I("coin", 1.6, z=-.3, s=1.0, dark=1, wpath=[[4.8, 1.6], [6.2, 7.5]])], (4.8, 6.7), mood="gold", mood2=[6.15, "sad"], ray=[1.6, -1.6], rayoff=6.15, day=24)
S(7.0, "", K(38, dy=3, px=-7, d2=33, dy2=1.4), dict(WORK=C(-1.3, "mv_fall", "happy", .8, .2, y=Y + 1.4)), [D(1, -3.8, 2.9), D(2, -1.3, 2.1, y=-5.0), D(3, 1.27, 2.5), D(4, 3.85, 2.5), pig(1.45, 3.7, 1.6, 0, .9)], day=0, stamp=[[7.8, 1]], txt=[[7.3, R, 330, 150, "#ffd84a"], [7.7, "MV เพลงใหม่", 440, 66, "#ffffff"]])
# ---------- ท่อน 1 ----------
S(17.2, "นับวันรอเธอทั้งเดือน", K(33, px=-3), dict(WORK=C(-3.8, "mv_groove", "happy", .8, .2, sing=1, whop=[[17.3, -3.8], [17.9, -1.27], [18.5, 1.27], [19.1, 3.8]])), [D(n, X, 2.45) for n, X in ((1, -3.8), (2, -1.27), (3, 1.27), (4, 3.8))], (17.4, 19.3), day=0, stamp=[[17.9, 1], [18.5, 2], [19.1, 3]])
S(19.35, "ขีดปฏิทินทีละวัน", K(32, px=2, d2=29), dict(WORK=C(0, "point", "determined", .85, .2, sing=1)), [D(21)], (19.5, 21.2), day=20, stamp=[[20.45, 21], [20.72, 22], [20.95, 23]], shake=.12, st=20.45)
S(21.3, "เที่ยงคืน\nเสียงเธอดังเตือน", K(29, px=-3, d2=25), dict(WORK=C(-2.2, "sad", "dizzy", .85, .5, sing=1, wmx=[[22.65, "surprised"]])), [D(24), I("clock", 1.9, s=.95, wring=22.65)], (21.4, 23.4), mood="sad", mood2=[22.65, "blue"], day=23, stamp=[[22.65, 24]])
S(23.45, "เธอมาแล้ว ไม่ใช่ฝัน", K(33, d2=27), dict(WORK=C(-2.4, "surprise", "happy", .85, .6, sing=1)), [D(25, on=1), I("coin", 1.8, z=-.4, s=1.05, dark=1, up=[1.1, 1.1], wt=23.72)], (23.5, 25.4), mood="sad", mood2=[23.72, "gold"], ray=[1.8, -1.6], rayt=23.72, stop=23.72, day=24)
# ---------- พรีฮุก ----------
S(25.9, "กอดเธอไว้ให้แน่นๆ", K(27, d2=24.5), dict(WORK=C(-1.75, "mv_hug", "laugh", .9, 1.15, 1.0, sing=1)), [D(25, on=1), I("coin", .9, z=0, s=1.0, dark=1, up=[.5, .9]), I("heart", 0, 1.9, .3, .6, wt=26.9), I("heart", -2.4, 1.2, .3, .45, wt=27.3, col="#ff7fa8")], (26.2, 27.6), mood="gold", ray=[.8, -1.6], day=24)
S(27.7, "อย่าเพิ่งไป ขออีกวัน", K(27, px=3), dict(WORK=C(-2.5, "mv_beg", "cry", .88, .8, sing=1)), [D(25, on=1), I("coin", 1.0, z=-.2, s=1.0, dark=1, up=[1.0, .3], wpath=[[28.05, 1.0], [28.45, 1.9], [29.0, 1.9], [29.4, 2.9]])], (27.8, 29.7), mood="gold", ray=[1.6, -1.6], day=24)
def n123(a, b, c): return [L("1", -3, 1.7, 2.2, 2.2, wt=a, col="#ffffff", stroke="#b0265c"), L("2", 0, 2.3, 2.4, 2.4, wt=b, col="#ffffff", stroke="#b0265c"), L("3", 3, 1.7, 2.2, 2.2, wt=c, col="#ffffff", stroke="#b0265c")]
S(29.8, "หนึ่ง สอง สาม\nหายไปไหน", K(28, d2=26), dict(WORK=C(-1.3, "look", "surprised", .88, .5, sing=1, wmx=[[31.2, "shock"]])), [D(25, on=1), I("coin", 1.7, z=-.2, s=1.0, dark=1, woff=31.15)] + n123(29.9, 30.15, 30.65), (29.9, 32.5), mood="gold", mood2=[31.15, "dark"], ray=[1.7, -1.6], rayoff=31.15, stop=31.15, day=24)
S(32.6, "เดี๋ยวก่อน!", K(24, d2=22), dict(WORK=C(0, "mv_stop", "determined", .92, sing=1)), [D(25, on=1)], (32.65, 33.9), mood="red", shake=.3, st=32.6, day=24)
# ---------- ฮุก 1: เฉลย เธอคือเงินเดือน แล้วบิลก็มา ----------
S(34.31, R, K(34, d2=30), trio("mv_oneday", sx=3.6, WORK=dict(p=[-1.75, Y, 1.4]), PLOY=dict(p=[-4.2, Y, -.4]), MINT=dict(p=[4.0, Y, -.4])), [D(25, on=1), I("coin", 1.4, z=.2, s=1.0, up=[1.3, 1.3])], (34.2, 36.1), mood="party", ray=[1.4, -1.8], conf=34.31, flash=1, day=24)
S(36.31, R, K(26, x=.8, px=-6, d2=24.5, px2=-3), dict(WORK=C(-1.2, "mv_oneday", "laugh", .85, .3, sing=1)), [D(25, on=1), I("coin", 2.1, z=.2, s=1.05, up=[.4, 1.6])], (36.4, 38.1), mood="party", conf=34.31, day=24)
S(38.31, R, K(31, px=7, px2=3), trio("mv_oneday"), [D(25, on=1), I("coin", 0, z=-1.2, y=Y + 3.4, s=.95, up=[1.2, 1.2]), rise(3.4)], (38.4, 40.2), mood="party", conf=34.31, day=24)
S(40.35, "ค่าห้องมารับเธอไป", K(33), dict(WORK=C(-3.4, "mv_beg", "surprised", .78, .8, sing=1, wmx=[[41.6, "cry"]])), [D(25, on=1), I("coin", -.6, z=.5, s=.85, up=[0, .9], wpath=[[41.35, -.6], [42.5, 6.0]]), bill(*RENT, 6.5, z=.3, up=[.9, 0], wpath=[[40.35, 6.4], [41.0, 2.2], [41.35, 2.2], [42.5, 8.8]])], (40.5, 42.4), mood="hot", day=25)
S(42.5, R, K(32), dict(WORK=C(0, "mv_oneday", "cry", .85, z=1.7, sing=1)), [D(26), bill(*RENT, -3.3, s=.85, up=[1.2, 1.2]), bill(*RENT, 3.3, s=.85, up=[1.2, 1.2])], (42.7, 44.2), mood="hot", flash=1, day=25)
S(44.31, R, K(27, px=-7, d2=25, px2=-4), dict(WORK=C(-.6, "mv_oneday", "sad", .88, .2, 1.6, sing=1)), [D(26), bill(*RENT, 2.7, s=.9, z=-.4, up=[1.4, .2]), pig(1.05, -3.2)], (44.4, 46.3), mood="hot", day=25)
S(46.55, "ค่าไฟก็ตามมาไว", K(33, px=2), dict(WORK=C(0, "defend", "shock", .78, z=-.7, sing=1)), [D(26), I("coin", -1, z=1.4, s=.7, fast=1, wpath=[[46.6, -4.6], [48.0, 7.0]]), bill(*POWER, -8, "#ff9d1e", z=1.4, fast=1, wpath=[[47.1, -7.5], [48.95, 7.5]]), L("⚡", 0, 0, .1, .1)], (46.7, 49.2), mood="red", day=26, shake=.25, st=47.8)
S(50.2, R, K(35, d2=32), dict(WORK=C(0, "mv_oneday", "cry", .82, z=1.9, sing=1)), [D(26), bill(*RENT, -3.4, s=.8, z=.2, up=[1.2, 1.2]), bill(*POWER, 3.4, "#ff9d1e", s=.8, z=.2, up=[1.2, 1.2]), bill("ค่าเน็ต", "-599", 0, "#2e9bff", s=.95, z=-1.0, up=[1.3, 1.3])], (50.4, 52.1), mood="red", flash=1, day=26)
S(52.31, R, K(30, px=6, px2=2), trio("mv_oneday", ("cry", "doubt", "surprised")), [D(26), pig(.85, -3.4, Y, 2.4, .5)], (52.4, 54.2), mood="hot", day=26)
S(54.4, "ผ่อนมือถือ\nอีกสองงวด", K(33), dict(WORK=C(0, "surprise", "shock", .75, z=2.4, sing=1)), [D(26), bill(*PHONE, 0, "#7a4bff", s=1.0, z=-.6, up=[1.2, .2], wpath=[[55.7, 0], [56.0, -3.1]]), bill("ผ่อนมือถือ", "งวด 2", 0, "#7a4bff", s=1.0, z=-.65, up=[.2, 1.2], wt=55.7, wpath=[[55.7, 0], [56.0, 3.1]])], (54.6, 56.4), mood="red", stop=55.7, day=26)
S(56.55, R, K(33, d2=36), dict(WORK=C(0, "mv_oneday", "cry", .8, z=2.2, sing=1)), [D(26)] + [bill(a, b, X, c, s=.72, z=z, up=[1.1, 1.1]) for a, b, X, c, z in (("ค่าห้อง", "-4,500", -3.8, "#ff4a5e", .6), ("ค่าไฟ", "-1,850", 3.8, "#ff9d1e", .6), ("ค่าเน็ต", "-599", -1.9, "#2e9bff", -1.1), ("ค่ามือถือ", "งวด 1", 1.9, "#7a4bff", -1.1))], (56.7, 58.2), mood="red", flash=1, day=26)
S(58.31, R, K(28, px=4, d2=25, px2=1), dict(WORK=C(0, "mv_oneday", "cry", .92, sing=1)), [D(26), pig(.6, -2.7, Y, 1.6, .6)], (58.5, 60.2), mood="hot", day=26)
S(60.3, "เหลือแต่ฉันที่เจ็บปวด", K(28, d2=22, dur=2.6), dict(WORK=C(0, "mv_heart", "sad", .9, sing=1, wmx=[[61.6, "cry"]])), [D(26), I("spot", 0, 4)], (60.4, 62.7), mood="sad", punch=0, day=26)
# ---------- แร็ปพลอย ----------
S(62.9, "เพื่อนเอ๊ย ตื่น!", K(25, px=-4), dict(WORK=C(1.9, "sad", "sad", .85, -.4, .2, wmx=[[64.15, "surprised"]]), PLOY=C(-1.5, "mv_rap", "smug", .92, .3, 1.3, sing=1)), [D(26)], (63.2, 64.5), mood="hot", shake=.12, st=64.15, day=26)
S(64.6, "เธอคนนั้น\nชื่อเงินเดือน", K(30, d2=27), dict(PLOY=C(-2.8, "point", "smug", .85, .5, 1.2, sing=1)), [D(25, on=1), I("coin", 1.3, z=0, s=1.05, up=[.5, .5]), I("tag", 1.3, 1.75, 1.0, .82, text="เงินเดือน", wt=65.35)], (64.65, 65.8), mood="party", stop=65.35, day=24)
S(65.85, "มาวันที่ยี่สิบห้า\nยี่สิบหกก็เลือน", K(32), dict(PLOY=C(-3.9, "mv_rap", "doubt", .7, .5, 2.2, sing=1)), [D(25, -2.5, 4.8, on=1), D(26, 2.5, 4.8), I("coin", -1.7, z=0, s=.85, up=[.8, .8], woff=67.5, wpath=[[66.85, -1.7], [67.2, 2.5]]), L("หาย!", 2.5, -1.6, 4.2, 1.7, wt=67.5, col="#ff7a8a")], (65.9, 67.9), mood="dusk", mood2=[67.5, "sad"], day=24, stamp=[[67.2, 25]])
S(67.95, "กาแฟวันละแก้ว\nของลดราคาอีกเพียบ", K(32), dict(WORK=C(0, "holdhands", "happy", .8, z=.6), PLOY=C(-3.6, "mv_rap", "smug", .78, .3, .6, sing=1)), [D(26), I("cup", -1.9, z=2.3, s=.7, wt=68.05)] + [dict(I("box", X, Yy, z, s, wt=t, text=tx)) for X, Yy, z, s, t, tx in ((3.4, Y, .8, .95, 68.75, "SALE"), (1.8, Y, 2.0, .85, 69.05, "-50%"), (3.5, Y + 1.9, .8, .9, 69.45, "1 แถม 1"), (3.3, Y + 3.7, .8, .85, 69.72, "SALE"))], (68.0, 69.98), mood="party", day=26)
S(70.0, "กดใส่ตะกร้าไว้\nจ่ายทีเดียวเงียบ", K(31, px=-3), dict(WORK=C(-2.4, "holdhands", "laugh", .85, .9, .8), PLOY=C(3.7, "mv_rap", "doubt", .72, -.4, -.4, sing=1)), [D(26), I("cart", .7, z=1.0, s=.95), I("box", .0, Y + 1.15, .9, .75, text="SALE", wt=70.1), I("box", 1.5, Y + 1.15, .9, .75, text="-50%", wt=70.45), I("box", .7, Y + 2.6, .9, .75, text="SALE", wt=71.2)], (70.0, 72.0), mood="party", day=26)
S(72.1, "กดใส่ไว้\nจ่ายทีเดียวเงียบ", K(32, d2=29), dict(WORK=C(0, "surprise", "shock", .85, z=-.6), PLOY=C(-3.8, "mv_rap", "smug", .72, .4, .2, sing=1)), [D(26)] + [I("box", X, Yy, z, .85, text=tx, wt=t) for X, Yy, z, t, tx in ((-1.5, Y, 1.6, 72.2, "SALE"), (.6, Y, 1.7, 72.5, "-50%"), (2.7, Y, 1.5, 72.8, "SALE"), (-.4, Y + 1.7, 1.6, 73.2, "1 แถม 1"), (1.7, Y + 1.7, 1.6, 73.5, "SALE"))], (72.3, 73.9), mood="hot", day=26)
S(74.0, "เปิดดูยอดเงิน\nเหลืออยู่ร้อยเดียว", K(33, d2=30), dict(WORK=C(-1.2, "look", "happy", .85, .2, 1.4, wmx=[[75.0, "surprised"], [75.5, "shock"]]), PLOY=C(2.0, "mv_rap", "smug", .82, -.3, .4, sing=1)), [D(26)], (74.0, 75.9), mood="dusk", mood2=[75.5, "red"], count=[74.1, 75.5, 15000, 100, 270, 210], shake=.3, st=75.5, day=26)
S(76.0, "อีกตั้งยี่สิบเก้าวัน\nอีกตั้งยี่สิบเก้าวัน", K(33, d2=37), dict(WORK=C(-1.4, "shocked", "shock", .85, .1), PLOY=C(1.7, "mv_rap", "doubt", .8, -.2, .6, sing=1)), [D(26)], (76.0, 78.5), mood="sad", day=0, txt=[[76.3, "29 วัน!", 240, 190, "#ff7a8a"]], shake=.2, st=77.6)
S(78.6, "กินบะหมี่ห่อเดียว", K(28, d2=24), dict(WORK=C(-1.5, "look", "cry", .88, .4, .6), PLOY=C(2.0, "mv_rap", "laugh", .82, -.3, .2, sing=1)), [D(26), I("noodle", .3, z=2.0, s=.72, wt=78.95), I("spot", .3, 4, 1)], (78.6, 80.1), mood="sad", day=26)
# ---------- พรีฮุก 2: ชักเย่อ ----------
S(80.15, "กอดเธอไว้ให้แน่นๆ", K(29, d2=26), dict(WORK=C(-1.9, "mv_hug", "laugh", .85, 1.15, 1.2, sing=1), PLOY=C(2.1, "mv_hug", "happy", .8, -1.15, .8, sing=1), MINT=C(-4.0, "mv_hug", "happy", .74, 1.0, .1, sing=1)), [D(25, on=1), I("coin", .1, z=0, s=.95, up=[1.0, 1.0]), I("heart", 0, 1.9, .2, .7, wt=81.2)], (80.3, 81.7), mood="gold", ray=[0, -1.8], day=24)
S(81.8, "อย่าเพิ่งไป ขออีกวัน", K(33), dict(WORK=C(-2.2, "mv_beg", "determined", .82, 1.1, 1.0, sing=1), MINT=C(-4.0, "mv_beg", "scared", .74, 1.1, .4)), [D(25, on=1), I("coin", 0, z=.3, s=.85, up=[1.1, 1.1], wpath=[[81.9, -.2], [82.4, .6], [82.8, -.2], [83.3, .9], [83.8, 1.2]]), bill(*RENT, 3.1, s=.85, up=[1.1, 0], wpath=[[81.9, 2.8], [82.4, 3.5], [82.8, 2.8], [83.3, 3.8], [83.8, 4.1]])], (81.9, 83.7), mood="hot", day=24)
S(83.85, "หนึ่ง สอง สาม\nหายไปไหน", K(31, d2=29), trio("look", ("surprised", "surprised", "surprised"), **{w: dict(wmx=[[85.2, "shock"]]) for w in ("WORK", "PLOY", "MINT")}, sx=3.4), [D(25, on=1), I("coin", 0, Y + 2.6, -1.0, 1.0, up=[1, 1], woff=85.15)] + n123(83.9, 84.15, 84.6), (83.9, 86.6), mood="gold", mood2=[85.15, "dark"], stop=85.15, day=24)
S(86.75, "เดี๋ยวก่อน!", K(28, d2=26), trio("mv_stop", ("determined",) * 3), [D(25, on=1)], (86.8, 88.1), mood="red", shake=.3, st=86.8, day=24)
# ---------- ฮุก 2 ----------
def four(mo="mv_oneday", e=("happy",) * 4, bm=None, **k): o = trio(mo, e[:3], **k); o["BOSS"] = C(0, bm or mo, e[3], .84, z=-1.3, y=Y + 3.0, sing=1); return o
S(88.31, R, K(35, d2=32), four(e=("laugh", "happy", "happy", "smug")), [D(25, on=1), rise()], (88.4, 90.2), mood="party", flash=1, conf=88.31, day=24)
S(90.31, R, K(26, px=-7, d2=25, px2=-4), dict(WORK=C(-1.8, "mv_oneday", "laugh", .85, .2, sing=1), BOSS=C(1.8, "mv_oneday", "smug", .85, -.1, .6, sing=1)), [D(25, on=1)], (90.4, 92.2), mood="party", conf=88.31, day=24)
S(92.31, R, K(32, px=7, px2=3, py=2), four(e=("happy", "laugh", "laugh", "laugh")), [D(25, on=1), rise()], (92.4, 94.2), mood="party", conf=88.31, day=24)
S(94.35, "ค่าห้องมารับเธอไป", K(33), dict(WORK=C(-2.6, "mv_run", "shock", .78, .8, 1.4, sing=1), BOSS=C(-4.3, "mv_run", "shock", .76, .8, .2)), [D(26), dict(I("coin", 0, Y + 4.4, .2, .62, up=[1.4, 1.4]), wpath=[[94.35, 5.8], [95.0, 1.8], [95.5, 1.8], [96.5, 7.5]]), bill(*RENT, 5.8, z=.2, up=[2.4, 2.4], wpath=[[94.35, 5.8], [95.0, 1.8], [95.5, 1.8], [96.5, 7.5]])], (94.5, 96.4), mood="hot", day=25)
S(96.6, R, K(33), dict(WORK=C(-1.7, "mv_oneday", "cry", .82, z=1.7, sing=1), BOSS=C(1.7, "mv_oneday", "cry", .82, z=1.4, sing=1)), [D(26), bill(*RENT, -4.0, s=.72, z=-.7, up=[1.2, 1.2]), bill(*POWER, 4.0, "#ff9d1e", s=.72, z=-.7, up=[1.2, 1.2])], (96.7, 98.2), mood="hot", flash=1, day=26)
S(98.31, R, K(31, px=-6, px2=-2), trio("mv_oneday", ("cry", "cry", "cry")), [D(26), pig(.4, -3.2, Y, 2.6, .5)], (98.5, 100.3), mood="red", day=26)
S(100.5, "ค่าไฟก็ตามมาไว", K(34), dict(WORK=C(0, "mv_run", "shock", .78, 1.2, 1.4, sing=1)), [D(26), bill(*POWER, -8, "#ff9d1e", s=.95, z=.4, fast=1, up=[1.4, 1.4], wpath=[[101.0, -8], [102.4, -2.7], [103.3, -2.4]]), I("coin", 3.4, z=1.0, s=.62, walk=1.6, up=[1.2, 1.2])], (100.7, 103.2), mood="red", shake=.25, st=101.6, day=27)
# ---------- บริดจ์: ช้าตามเพลง ----------
far = I("coin", 2.5, Y + 4.4, -1.2, .42, up=[0, 2.2])
S(103.6, "ฉันไม่เคยโกรธเธอเลย", K(29, d2=25, lin=1), dict(WORK=C(-1.0, "mv_heart", "sad", .88, .35, sing=1, wmx=[[105.6, "smile"]])), [D(27), I("spot", -1, 4), far], (104.2, 106.6), mood="sad", punch=0, day=27)
S(107.0, "เดือนหน้าถ้าเธอกลับมา", K(17, x=.3, d2=15, lin=1, dy=.6, dy2=.9), dict(WORK=C(0, "mv_heart", "smile", .95, .15, sing=1)), [D(28), I("heart", 1.9, 1.0, -.9, .8, wt=108.7)], (107.2, 109.0), mood="sad", punch=0, day=27)
S(109.1, "อยู่สักสองวันก็ยังดี", K(33, d2=29, lin=1), dict(WORK=C(-2.5, "mv_heart", "smile", .85, .5, sing=1)), [D(25, -2.5, 4.8, on=1), D(26, 2.5, 4.8), D(26, 2.5, 4.84, y=Y + .02, on=1, wt=109.8), I("coin", 2.3, z=0, s=.85, up=[.4, 1.9], wt=110.3)], (109.2, 112.6), mood="sad", mood2=[109.8, "blue"], punch=0, day=24)
S(112.8, "", K(34, dy=4.8, d2=26, dy2=4.4), dict(WORK=C(0, "mv_groove", "happy", .85)), [D(24)], day=0, stamp=[[112.9 + i * .085, i + 1] for i in range(24)], mood="dusk")
# ---------- ฮุกท้าย: เธอกลับมาแล้ว ----------
S(115.15, G, K(33, d2=29), dict(WORK=C(-2.3, "mv_ring", "laugh", .85, .3, sing=1)), [D(25, on=1), I("coin", 1.8, z=0, s=1.05, up=[1.4, 1.4], wt=115.7)], (115.3, 116.9), mood="dusk", mood2=[115.7, "party"], ray=[1.8, -1.7], rayt=115.7, stop=115.7, conf=115.7, day=24)
S(117.15, G, K(32, px=-7, px2=-3), trio("mv_ring", ("laugh", "laugh", "laugh")), [D(25, on=1), I("coin", 0, Y + 3.4, -1.2, .95, up=[1.4, 1.4]), rise(3.4)], (117.3, 119.0), mood="party", conf=115.7, day=24)
S(119.6, "ทั้งออฟฟิศร้องไชโย", K(36, d2=32), four("mv_ring", ("laugh", "laugh", "laugh", "laugh")), [D(25, on=1), rise(), L("ไชโย!", 0, 4.4, 6.4, 2.4, wt=121.65)], (120.3, 122.9), mood="party", conf=121.6, day=24)
S(123.15, G, K(28, px=5, d2=26, px2=2), dict(WORK=C(-1.5, "mv_ring", "laugh", .85, .2, sing=1), MINT=C(1.7, "mv_ring", "laugh", .82, -.2, .6, sing=1)), [D(25, on=1)], (123.3, 124.9), mood="party", conf=121.6, flash=1, day=24)
S(125.15, G, K(33, py=3, d2=31), four("mv_oneday", ("laugh", "laugh", "laugh", "laugh")), [D(25, on=1), rise(), pig(1.3, -3.6, Y, 2.6, .55)], (125.3, 127.0), mood="party", conf=121.6, day=24)
S(127.6, "บิลก็มา ตัวโตๆ", K(37, py=-2, d2=34), trio("mv_stop", ("shock", "shock", "shock"), sx=3.2, **{w: dict(s=.62) for w in ("PLOY", "MINT", "WORK")}), [D(25, on=1), dict(bill("บิลรวม", "-14,900", 0, s=1.75, z=-1.1, up=[1.2, 1.2], wt=128.5), p=[0, Y + 2.0, -1.1])], (128.3, 130.3), mood="party", mood2=[128.5, "red"], shake=.55, st=129.4, day=24)
def run(x, w, z, e="shock"): return C(x, "mv_run", e, .74, 1.1, z)
S(130.7, "", K(36, px=-4), dict(WORK=run(.4, "W", 1.6), PLOY=run(2.4, "P", -.4), MINT=run(4.2, "M", 1.0), BOSS=run(-1.5, "B", .2)), [D(25, on=1), bill(*RENT, -4.0, s=.85, z=1.2, walk=1.6, up=[1.5, 1.5]), bill(*POWER, -4.6, "#ff9d1e", s=.95, z=-1.0, walk=1.6, up=[1.5, 1.5])], mood="red", shake=.12, st=130.7, day=24)
S(133.7, "เธอมาแค่ นาทีเดียว", K(32, d2=30), dict(WORK=C(-3.2, "mv_beg", "surprised", .8, .7, 1.2, sing=1, wmx=[[135.6, "cry"]])), [D(25, on=1), I("clock", -.1, s=.75, z=-.4, text="1 นาที", wring=135.4), I("coin", 2.9, z=.6, s=.85, up=[.3, 1.4], wpath=[[135.5, 2.9], [136.7, 7.4]])], (134.2, 136.6), mood="gold", mood2=[136.1, "sad"], day=24)
# ---------- จบ: คนข้างๆ คือพี่บอส ----------
S(137.1, "", K(27, x=-1.0, d2=24), dict(WORK=C(-1.6, "mv_heart", "sad", .88, .15)), [D(26), I("pot", -.2, z=2.0, s=.6, wt=138.2), I("spot", -1.6, 4)], mood="sad", punch=0, day=25)
S(140.0, "", K(23, x=-1.5, px=0, d2=30, x2=0, dur=1.6), dict(WORK=C(-1.8, "look", "surprised", .88, .5), BOSS=C(1.9, "mv_heart", "cry", .86, -.25)), [D(26), I("pot", 0, z=2.0, s=.7), pig(.3, -3.7, Y, 1.6, .6), I("spot", 0, 4)], mood="sad", punch=0, day=25, txt=[[141.6, "เงินเดือนคุณอยู่ได้กี่วัน?", 1500, 96, "#ffd84a"], [142.2, "พิมพ์ตัวเลขในคอมเมนต์เลย", 1610, 66, "#ffffff"]])
