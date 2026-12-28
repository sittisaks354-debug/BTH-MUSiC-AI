"""MV02 "อ่านแล้วไม่ตอบ" : ช็อตทั้งเพลง (เวลา = เวลาในไฟล์เพลงแบบ B ก่อนตัด · make_mv02.py ตัดดนตรี 6-14 วิออก)
หน่วย: จอมือถือกว้าง 13.4 สูง 25 (y -12.5..12.5) ตัวละครสูงราว 5.6 x s"""
SHOTS = []; END = 154.8
R = "อ่านแล้วไม่ตอบ"
def B(text, x, y, w, h=1.7, **k): return dict(k="bubble", text=text, x=x, y=y, w=w, h=h, **k)
def L(text, p, w, h, **k): return dict(k="label", text=text, p=p, w=w, h=h, **k)
def C(p, mo="mv_tap", expr="happy", s=.9, ry=0, **k): return dict(p=p, mo=mo, expr=expr, s=s, ry=ry, **k)
def cam(p, t, p2=None, t2=None, **k): d = dict(p=p, t=t, **k); d.update({a: b for a, b in (("p2", p2), ("t2", t2)) if b}); return d
XS, ZS = .76, 1.12   # จอแนวตั้งแคบ: บีบตำแหน่งซ้ายขวาเข้ากลาง + ถอยกล้องช็อตกว้าง
def S(at, lyr, cm, ch=None, items=(), until=None, raw=0, **v):
    items = [dict(i) for i in items]; ch = ch or {}
    if not raw:
        for q in ("p", "p2"):
            if q in cm and 16 <= cm["p"][2] < 36: cm[q] = [cm[q][0], cm[q][1], cm[q][2] * ZS]
        for it in items:
            if "x" in it: it["x"] *= XS
            if "p" in it: it["p"] = [it["p"][0] * XS] + list(it["p"][1:])
        for c in ch.values():
            for q in ("p", "p2"):
                if q in c: c[q] = [c[q][0] * XS] + list(c[q][1:])
            if "hop" in c: c["hop"] = [[t, X * XS] for t, X in c["hop"]]
    if lyr:                                                                   # แท่นคือกล่องข้อความที่เนื้อเพลงอยู่บนนั้น ไม่ใส่ตัวหนังสือซ้ำ
        for it in items:
            if it["k"] == "bubble" and it["w"] >= 11 and it["y"] < -3: it["text"] = ""
    SHOTS.append(dict(at=at, lyr=lyr, until=until, v=dict(cam=cm, ch=ch, items=items, **v)))
def stage(y=-4.6, text="ตอบหน่อย!", **k): return B(text, 0, y, 12.2, 2.4, tw=.64, **k)
def trio(mo="mv_tap", e=("happy",) * 3, y=-4.6, sing=("WORK",), **k):
    o = dict(WORK=C([0, y, 1.0], mo, e[0], .92), PLOY=C([-3.9, y, -.1], mo, e[1], .78, .1), MINT=C([3.9, y, -.1], mo, e[2], .78, -.1))
    for w in sing: o[w]["sing"] = 1
    for w, q in k.items(): o[w].update(q)
    return o
def rd(n, p=(-4.3, -3.2, 1.8), **k): return L(f"อ่านแล้ว {n}", list(p), 4.6, 1.25, **k)

# ---------- ฮุกเปิด ----------
S(0.0, f"{R}\n{R}", cam([1.5, -1.6, 27], [0, -1.6, 0], [0, -1.6, 20]), dict(WORK=C([0, -4.6, .8], "mv_tap", "scared", 1.05, sing=1)), [stage(), rd(1, (0, 3.6, .3))], until=2.35, flash=1)
S(2.42, "เธออ่านอยู่ใช่ไหม", cam([0, .6, 15.5], [0, .3, 0], [0, .7, 12.8]), dict(WORK=C([0, -4.6, 1.4], "mv_knock", "doubt", 1.05, sing=1)), [stage()], until=4.6)
S(5.0, "", cam([-9, 2, 62], [0, 0, 0], [0, 0, 33], [0, -.5, 0]), dict(WORK=C([2.4, -4.6, .3], "mv_groove", "happy", .8)), [B("ทำอะไรอยู่เหรอ?", 2.0, 8.4, 7.6), B("คิดถึงนะ", 3.3, 4.6, 5.2, col="#e8562f"), dict(k="bear", p=[4.2, 4.6, .3], s=.9), dict(k="dots", x=-3.4, y=1.4), B("ตอบหน่อยยย!", 1.1, -4.6, 9.4, 2.2)], txt=[[.35, R, 1500, 150, "#ffd84a"], [.7, "MV ในโลกแชต", 1610, 64, "#ffffff"]])
# ---------- ท่อน 1 ----------
KEYS = [("ก", -4.6), ("ด", -1.55), ("ฟ", 1.5)]
def keys(hit=None, red=None): return [dict(k="key", text=t, p=[X, -5.2, 1.0], w=2.05, hit=(hit or {}).get(t)) for t, X in KEYS] + [dict(k="key", text="ลบ", p=[4.75, -5.2, 1.0], w=2.3, col="#ff4a5e", tc="#ffffff", hit=red)] + [dict(k="key", text=t, p=[X, -5.6, -1.2], w=2.0, col="#c9c2ea") for t, X in (("ห", -5.2), ("ส", -2.4), ("ว", .4), ("ง", 3.2))]
S(15.3, "พิมพ์ว่าทำอะไรอยู่", cam([-3, 0, 27], [0, -1.3, 0], [2, 0, 25]), dict(WORK=C([-4.6, -5.2, 1.0], "mv_groove", "happy", .85, hop=[[0, -4.6], [.5, -1.55], [1.0, 1.5], [1.6, 1.5]], sing=1)), keys({"ก": [0], "ด": [.5], "ฟ": [1.0]}) + [B("ทำอะ", .4, 5.0, 4.2, t=.15, off=.75), B("ทำอะไรอยู่", .4, 5.0, 7.6, t=.75)], until=16.7)
S(16.8, "ลบแล้วพิมพ์ใหม่อีกที", cam([4, 1.4, 24], [2.2, -1.2, 0], [1, .5, 26]), dict(WORK=C([4.75, -5.2, 1.0], "mv_ring", "scared", .85, -.1, sing=1)), keys(red=[0, .5, 1.0, 1.5]) + [B("ทำอะไรอยู่", .4, 5.0, 7.6, off=.4), B("ทำอะ", .4, 5.0, 4.2, off=.9, t=.4), B("...", .4, 5.0, 2.6, off=1.3, t=.9), B("ทำไรอยู่อะ~", .4, 5.0, 8.4, t=1.3)], until=18.8)
S(19.1, "ส่งสติกเกอร์หมีไปสี่ตัว", cam([0, 1, 31], [0, -.6, 0], [0, .4, 27]), dict(WORK=C([0, -4.6, 1.5], "mv_groove", "laugh", .9, sing=1)), [stage(text="ส่งหมีไปแล้วน้าา")] + [dict(k="bear", p=[X, Y, -.2], s=1.15, t=t) for X, Y, t in ((-4.4, -4.6, .15), (4.4, -4.6, .65), (-3.1, 2.4, 1.15), (3.1, 2.4, 1.65))] + [B("", -3.1, 2.4, 4.4, 1.2, t=1.1), B("", 3.1, 2.4, 4.4, 1.2, t=1.6)], until=22.2)
S(22.6, "เธออ่านตอนสองทุ่มพอดี", cam([-2.5, .2, 23], [0, -.6, 0], [0, .2, 20]), dict(WORK=C([1.6, -4.6, 1], "mv_heart", "smile", .95, -.1, sing=1, mx=[[1.4, "happy"]])), [stage(text="ตอบหน่อย!"), L("20:00", [-1.0, 4.9, .4], 5.2, 2.0, t=.5, col="#8fe6ff"), rd(1, (-1.3, 2.7, .8), t=1.2, sc=.85)], until=25.2, eyes=1, look=[1, -1])
# ---------- พรีฮุก ----------
def dotstage(drop=None): return [dict(k="dots", x=0, y=-3.4, s=1.9, **(dict(t1=drop, to=[0, -26, 0], spin=.9, dur=.9) if drop is not None else {}))]
S(26.8, "จุด จุด จุด\nกำลังพิมพ์...", cam([0, 1.5, 27], [0, -1.6, 0], [0, .4, 22]), dict(WORK=C([0, -3.4, .8], "mv_ring", "surprised", .9, sing=1)), dotstage(), until=29.1, mood="blue")
S(29.2, "ใจมันเต้น จะตอบแล้ว", cam([1.6, .8, 17], [0, .1, 0], [-.6, .8, 14]), dict(WORK=C([0, -3.4, 1.2], "mv_heart", "happy", .95, sing=1)), dotstage() + [dict(k="heart", p=[0, 2.2, -1.0], s=3.1)], until=31.2, mood="hot")
S(31.4, "จุด จุด จุด\nหายไปแล้ว", cam([0, .5, 24], [0, -1.8, 0], [0, -1, 26]), dict(WORK=C([0, -3.4, .8], "idle", "surprised", .9, sing=1, mx=[[1.5, "shock"]])), dotstage(1.7), until=33.6, mood="blue")
S(34.0, "อ้าว... เฮ้ย!", cam([0, -1, 21], [0, -1.6, 0], [0, -1, 17]), dict(WORK=C([0, -3.4, .8], "mv_fall", "shock", .95, sing=1, p2=[0, -15, .8], ease="fall", dur=2.1, spin=.5)), [], until=35.7, mood="blue", shake=.25)
S(36.0, "", cam([3.5, 5, 30], [0, 0, 0], [0, 0, 26], [0, -2, 0]), dict(WORK=C([0, 12, 1], "mv_fall", "shock", .92, p2=[0, -4.6, 1], ease="fall", dur=1.5, spin=-6.28), PLOY=C([-3.9, -4.6, -.1], "look", "surprised", .86, .2), MINT=C([3.9, -4.6, -.1], "look", "surprised", .86, -.2)), [stage(text=R)], shake=.5, st=1.5)
# ---------- ฮุก 1 ----------
S(38.0, f"{R}\n{R}", cam([0, 0, 29], [0, -1.7, 0], [0, -.6, 25]), trio(), [stage(text=R), dict(k="heart", p=[-4.0, 4.4, -.8], s=1.2), dict(k="heart", p=[4.0, 4.4, -.8], s=1.2), B("ตอบหน่อยยย!", 0, 5.2, 6.4, 1.6, col="#7a3cf0")], until=40.2, mood="hot", flash=1)
S(40.4, "จิ้มจอจนนิ้วจะหัก", cam([2.4, -.4, 13], [.4, -.7, 0], [.8, -.2, 11.5]), dict(WORK=C([0, -4.6, 1.0], "mv_knock", "determined", .95, -.05, sing=1)), [stage(text=R)], until=42.0, mood="hot")
S(42.1, f"{R}\n{R}", cam([-11, .8, 25], [0, -1.7, 0], [-6, .2, 25]), trio(), [stage(text=R), dict(k="heart", p=[-4.0, 4.4, -.8], s=1.2), dict(k="heart", p=[4.0, 4.4, -.8], s=1.2), B("ตอบหน่อยยย!", 0, 5.2, 6.4, 1.6, col="#7a3cf0")], until=44.0, mood="hot")
S(44.2, "หรือว่าเธอพิมพ์ไม่ถนัด", cam([0, .4, 19], [0, -.9, 0], [0, .4, 17]), dict(PLOY=C([-2.0, -4.6, .8], "gesture", "smug", .92, .2), MINT=C([2.0, -4.6, .8], "laughing", "laugh", .92, -.2, sing=1)), [stage(text="พิมพ์ไม่ถนัด?")], until=46.0, mood="hot")
S(46.1, f"{R}\n{R}", cam([0, -5.2, 24], [0, -1.0, 0], [2.5, -5.0, 22.5]), trio(), [stage(text=R), dict(k="heart", p=[0, 7.0, -1], s=2)], until=48.2, mood="hot")
S(48.4, "นั่งเฝ้าจนแบตจะหมด", cam([0, 1.4, 25], [0, -.2, 0], [0, 1.2, 22]), dict(WORK=C([0, -4.6, 1], "sad", "scared", .9, sing=1)), [stage(), dict(k="battery", p=[0, 4.0, .2], dur=1.2, sc=.85)], until=50.0, mood="red")
S(50.1, f"{R}\n{R}", cam([7, .4, 25], [0, -1.7, 0], [3, 0, 24]), trio(), [stage(text=R), dict(k="battery", p=[0, 6.6, -.4], dur=.05, sc=.7)], until=52.2, mood="dark")
S(52.3, "ตอบมาสักคำได้ไหม", cam([0, .8, 18], [0, -.8, 0], [0, 1.2, 14.5], [0, -.4, 0]), dict(WORK=C([0, -4.6, 1.2], "mv_beg", "cry", 1.0, sing=1)), [stage()], until=54.7, mood="sad")
# ---------- เบรก 1 ----------
S(55.0, "", cam([-8, 1, 27], [0, -1.7, 0], [6, 1, 27], lin=1), trio("mv_groove"), [stage(text=R), rd(4, (0, 4.4, .6), t=.9)], eyes=4, pop=1.2, look=[0, -2])
S(58.0, "", cam([-5.5, .2, 17], [-2.6, -.7, 0], [-4.5, .2, 15]), dict(PLOY=C([-2.6, -4.6, .6], "suspicious", "doubt", .95, .1), WORK=C([1.9, -4.6, -.2], "mv_groove", "happy", .85)), [stage(text=R), rd(4, (-3.4, 3.0, .2), sc=.8)], eyes=4, es=1.3, look=[-1, -1])
# ---------- แร็ปพลอย ----------
S(61.2, "เพื่อนเอ๊ย ฟังนะ\nวางมือถือก่อน", cam([-3, -1.2, 20], [-.6, -1.2, 0], [1.2, -.9, 17.5]), dict(PLOY=C([-1.7, -4.6, 1.1], "mv_rap", "smug", 1.0, .12, sing=1), WORK=C([2.5, -4.6, 0], "sad", "sad", .85, -.3)), [stage(text="วางก่อน!", col="#7a3cf0")], until=64.2, mood="hot")
S(64.4, "ตีสองแล้ว\nเธอยังไม่ยอมนอน", cam([3, 1, 24], [0, -.6, 0], [0, .8, 21]), dict(PLOY=C([-3.0, -4.6, .8], "mv_rap", "doubt", .92, .3, sing=1), WORK=C([2.2, -4.6, .8], "nervous", "dizzy", .9, -.15)), [stage(text="ง่วงแล้วว", col="#7a3cf0"), L("02:00", [0, 3.9, .3], 6, 2.2, col="#ff7a8a")], until=66.4, mood="sad")
S(66.55, "ส่งไปร้อยข้อความ\nทั้งรูปทั้งกลอน", cam([0, 2, 33], [0, -.4, 0], [0, 1, 29]), dict(WORK=C([0, -6.2, 1.4], "defend", "shock", .85), PLOY=C([-4.4, -6.2, .4], "mv_rap", "smug", .8, .3, sing=1)), [B("ขอโทษนะ", 0, -6.2, 12.2, 2.2)] + [B(t, X, Y, w, 1.5, t=.12 + i * .2, **({"col": c} if c else {})) for i, (t, X, Y, w, c) in enumerate((("หลับยัง", 3.0, -1.2, 5.4, None), ("รูปแมว", -3.0, -.6, 5.0, "#e8562f"), ("กลอนรัก", 3.2, 1.5, 5.4, "#7a3cf0"), ("ฮัลโหล?", -2.6, 2.2, 5.6, None), ("555", 3.6, 4.2, 3.4, "#e8562f"), ("ตอบที", -3.2, 5.0, 4.6, "#7a3cf0"), ("หิวไหม", 2.4, 6.9, 5.2, None), ("คิดถึง", -3.0, 7.8, 4.8, "#e8562f")))], until=68.5, mood="dusk")
S(68.7, "ถ้าเป็นฉันนะ\nฉันบล็อกแน่นอน", cam([2, 1.2, 23], [0, -1.4, 0], [0, .8, 20]), dict(PLOY=C([0, -4.4, .9], "mv_ring", "determined", .95, sing=1)), [dict(k="key", text="บล็อก", p=[0, -4.4, .8], w=8.6, col="#ff3347", tc="#ffffff", hit=[0, .5, 1.0, 1.5]), L("บล็อก!", [0, 3.3, .3], 5.6, 2.2, col="#ffffff", stroke="#8a0f22", t=.5)], until=70.4, mood="red", shake=.2, st=.5)
S(70.6, "เดี๋ยวก่อน ดูดีๆ\nตรงมุมจอ", cam([0, 0, 21], [0, -.6, 0], [-1.8, 1, 18], [-1.2, .8, 0]), dict(MINT=C([2.0, -4.6, .9], "surprise", "surprised", .95, -.3, sing=1), WORK=C([-1.9, -4.6, .4], "look", "doubt", .88, .1)), [stage(text="ดูดีๆ สิ", col="#7a3cf0"), rd("??", (-1.3, 3.6, .6), t=.9)], until=72.6, eyes=9, pop=1.4, look=[0, -1])
S(72.8, "คนอ่านยี่สิบสาม\nมันเยอะไปมั้งพ่อ", cam([0, 1.5, 34], [0, .3, 0], [0, 1.0, 29]), trio("mv_rap", ("shock", "surprised", "surprised"), y=-5.9, sing=("PLOY",), WORK=dict(mo="idle")), [B("คุยกันสองคนนะ!", 0, -5.9, 12.2, 2.2), L("อ่านแล้ว 23", [0, 3.2, 1.0], 8.4, 2.4, t=.35)], until=74.8, eyes=23, pop=1.0, es=1.15, look=[0, 3], mood="red", shake=.25, st=.35)
S(74.9, "คุยกันสองคน\nแล้วใครมาอ่านต่อ", cam([-4, .2, 20], [0, -.7, 0], [3, .2, 20], lin=1), dict(WORK=C([-1.8, -4.6, .9], "nervous", "scared", .92, .2), PLOY=C([2.0, -4.6, .9], "mv_rap", "doubt", .9, -.2, sing=1)), [stage(text="เธอ กับ ฉัน")], until=76.7, eyes=23, look=[0, -1], es=1.2)
S(76.9, "ชื่อห้องมันเขียนว่า\nอะไรนะ รอ รอ", cam([0, 2, 41], [0, 3.4, 0], [0, 3, 38], [0, 4.2, 0]), dict(PLOY=C([-2.9, -1.2, 1], "point", "doubt", 1.5, .2, sing=1), MINT=C([3.1, -1.2, .8], "look", "surprised", 1.4, -.2)), [B("", 0, -1.2, 12.4, 2.6, col="#7a3cf0")], until=78.8, hearts="wob", eyes=9, look=[0, 11])
# ---------- พรีฮุก 2 ----------
def dtrio(mo, e, **k): return dict(WORK=C([0, -3.4, 1.3], mo, e[0], .82, sing=1, **k), PLOY=C([-3.2, -3.4, .3], mo, e[1], .76, .1, **k), MINT=C([3.2, -3.4, .3], mo, e[2], .76, -.1, **k))
S(79.0, "จุด จุด จุด\nกำลังพิมพ์...", cam([5, 1.5, 26], [0, -1.6, 0], [0, .4, 24]), dtrio("mv_ring", ("surprised", "happy", "happy")), dotstage(), until=81.1, mood="blue")
S(81.2, "ใจมันเต้น จะตอบแล้ว", cam([0, 1, 24], [0, 0, 0], [0, .6, 19]), dtrio("mv_heart", ("happy", "smile", "happy")), dotstage() + [dict(k="heart", p=[0, 3.6, -1.0], s=3.4)], until=83.2, mood="hot")
S(83.4, "จุด จุด จุด\nหายไปแล้ว", cam([-3, .5, 26], [0, -1.8, 0], [0, -1, 27]), dtrio("idle", ("surprised", "surprised", "surprised"), mx=[[1.4, "shock"]]), dotstage(1.6), until=85.1, mood="blue")
S(85.6, "", cam([0, -1, 23], [0, -1.6, 0], [0, -1, 21]), dtrio("nervous", ("shock", "shock", "shock")), [], mood="blue")
S(86.8, "อ้าว... เฮ้ย!", cam([0, 0, 26], [0, -2.0, 0], [0, -.6, 24]), {w: dict(q, p2=[q["p"][0], -16, q["p"][2]], ease="fall", dur=1.7 + i * .25, spin=(i - 1) * .7) for i, (w, q) in enumerate(dtrio("mv_fall", ("shock", "shock", "shock")).items())}, [], until=88.6, mood="blue", shake=.3)
S(88.9, "", cam([0, 9, 34], [0, 2, 0], [0, 0, 27], [0, -1.7, 0], dur=.95), trio("mv_stop", ("surprised", "surprised", "surprised"), sing=()), [stage(text=R)], mood="dark")
# ---------- ฮุก 2 ----------
S(90.0, f"{R}\n{R}", cam([0, .2, 24], [0, -1.7, 0], [0, -.4, 28]), trio(sing=("WORK", "PLOY", "MINT")), [stage(text=R)], until=92.2, mood="hot", flash=1, eyes=9, look=[0, -2])
S(92.4, "จิ้มจอจนนิ้วจะหัก", cam([-2, -.2, 15], [0, -.7, 0], [2, -.2, 15], lin=1), dict(WORK=C([-1.7, -4.6, .8], "mv_tap", "determined", .92, sing=1), MINT=C([2.0, -4.6, .8], "mv_tap", "happy", .88, -.1)), [stage(text="จิ้ม! จิ้ม! จิ้ม!", col="#7a3cf0")], until=94.0, mood="hot")
S(94.1, f"{R}\n{R}", cam([10, 1.5, 25], [0, -1.7, 0], [5, .4, 25]), trio(sing=("WORK", "PLOY", "MINT")), [stage(text=R), dict(k="heart", p=[-3.4, 6.2, -.8], s=1.5), dict(k="heart", p=[3.4, 6.2, -.8], s=1.5)], until=96.2, mood="hot", eyes=9, look=[0, -2])
S(96.4, "ตอบมาสักคำได้ไหม", cam([-1.5, .8, 17], [0, -.7, 0], [0, 1.2, 14], [0, -.4, 0]), dict(WORK=C([0, -4.6, 1.2], "mv_beg", "cry", 1.0, sing=1)), [stage()], until=98.8, mood="sad")
# ---------- เบรก 2 ----------
S(99.0, "", cam([-3, 3, 30], [0, -1, 0], [0, -.4, 25], [0, -1.6, 0]), trio("mv_ring", sing=()), [stage(text=R)] + [dict(k="bear", p=[X, 3.2, -.4], s=1.0, t=.2 + i * .25) for i, X in enumerate((-4.4, 0, 4.4))] + [B("", 0, 3.2, 12.4, 1.1, col="#7a3cf0")], mood="hot")
S(102.0, "", cam([0, 3, 30], [0, 3, 0], [0, 4, 38], [0, 4.6, 0]), dict(WORK=C([0, -4.6, .8], "mv_groove", "happy", 1.2)), [stage(text=R)], hearts="wob", eyes=9, look=[0, 11])
S(104.6, "", cam([4, 1, 32], [0, -1, 0], [0, .4, 25]), dict(WORK=C([0, -4.6, .8], "nervous", "smile", .9)), [stage(text="..."), dict(k="spot", p=[0, 4, .8])], mood="sad")
# ---------- บริดจ์ ----------
S(106.9, "คืนนี้ฉันขอบอก\nความในใจ", cam([-2, 0, 22], [0, -1.1, 0], [0, .2, 18]), dict(WORK=C([0, -4.6, 1], "mv_heart", "smile", .95, sing=1)), [stage(text="มีอะไรจะบอก..."), dict(k="spot", p=[0, 4, .8])], until=109.7, mood="sad", punch=0)
S(110.0, "รักเธอมานาน\nไม่กล้าบอกใคร", cam([2.2, 1.2, 13], [.2, .3, 0], [.8, 1, 11]), dict(WORK=C([0, -4.6, 1], "mv_heart", "sad", .95, .08, sing=1, mx=[[1.8, "smile"]])), [stage(text="รักเธอนะ"), dict(k="heart", p=[0, 2.4, -1.1], s=2.6)], until=113.3, mood="sad", punch=0)
S(113.8, "กดส่งไปแล้ว\nดึงคืนไม่ได้", cam([0, .6, 25], [0, -1.2, 0], [0, 1.6, 27], [0, 0, 0]), dict(WORK=C([0, -6.0, 1], "surprise", "surprised", .9, sing=1)), [B("", 0, -6.0, 12, 2.2, col="#7a3cf0"), B("รักเธอนะ", 0, .8, 7.4, 2.2, t1=.5, to=[0, 7.4, 0], dur=1.6), L("ส่งแล้ว", [3.0, 4.2, 1.0], 3.6, 1.2, t=2.3)], until=117.1, mood="blue", punch=0)
S(118.0, "ทำไมพี่บอส\nกดหัวใจ", cam([0, 1.4, 27], [0, -.6, 0], [0, .8, 22], [0, 0, 0]), dict(WORK=C([-3.0, -5.6, 1], "idle", "surprised", .86, .35, sing=1, mx=[[1.4, "shock"]]), BOSS=C([2.4, -1.2, .6], "mv_heart", "smug", .86, -.15)), [B("รักเธอนะ", -.4, -5.6, 11.4, 2.2), B("", 2.4, -1.2, 6.4, 1.3, me=False), dict(k="heart", p=[2.4, 6.0, .4], s=1.7, t=.9), L("พี่บอส", [2.4, -1.85, 1.75], 4, 1.1, col="#3a2a5c", stroke="#f4f1ff", t=.05)], until=120.4, mood="dusk", punch=0)
S(121.0, "", cam([0, 3, 41], [0, 4.4, 0], [0, 4, 37.5], [0, 5.2, 0]), dict(WORK=C([0, -4.2, 1], "surprise", "shock", 1.25, .1)), [stage(-4.2, "")], hearts="fall", ht=.7, eyes=23, look=[0, 11], punch=0, mood="red", shake=.35, st=.9, txt=[[1.5, "ส่งผิดห้อง!!!", 1560, 150, "#ff5a6a"]])
S(123.7, "", cam([0, -.1, 19], [0, 0, 0], [0, .1, 9.6], [0, .2, 0]), dict(WORK=C([0, -4.6, 1], "shocked", "shock", 1.0, freeze=.7)), [stage(text="รักเธอนะ")], hearts="off", eyes=23, look=[0, 0], mood="dark", shake=.15, punch=0)
# ---------- ฮุกท้าย: ส่งผิดห้อง ----------
W2 = "ส่งผิดห้อง"
def four(mo="mv_tap", e=("cry", "laugh", "laugh", "smug"), y=-4.6, bm="mv_groove", **k):
    o = trio(mo, e[:3], y, ("WORK", "PLOY", "MINT")); o["BOSS"] = C([0, y + 3.2, -.9], bm, e[3], .95); o["WORK"]["p"] = [0, y, 1.3]; return o
def riser(y=-1.4): return B("", 0, y, 5.6, 3.2, me=False, d=1.4, z=-.9, bob=0)
S(126.45, f"{W2}\n{W2}", cam([0, 1, 26], [0, -.8, 0], [0, .2, 29]), four(), [stage(text=W2, col="#ff3347"), riser()], until=128.2, mood="red", flash=1, hearts="off", eyes=23, look=[0, -2])
S(128.4, "ทั้งออฟฟิศ\nอ่านหมดเลย", cam([-3, .6, 26], [0, 0, 0], [3, .6, 26], lin=1), dict(WORK=C([0, -4.6, 1.2], "nervous", "scared", .9, sing=1)), [stage(text="อ่านแล้ว 23", col="#ff3347")], until=130.1, mood="red", hearts="off", eyes=23, es=1.35, look=[0, -2])
S(130.35, f"{W2}\n{W2}", cam([-11, 1, 26], [0, -.8, 0], [-6, .4, 27]), four(), [stage(text=W2, col="#ff3347"), riser()], until=132.1, mood="red", hearts="off")
S(132.25, "พรุ่งนี้จะทำหน้า\nยังไงดี", cam([1.5, .6, 14], [0, .2, 0], [-.5, .8, 11.5]), dict(WORK=C([0, -4.6, 1.1], "nervous", "cry", .98, sing=1, mx=[[.6, "smile"], [1.0, "scared"], [1.4, "dizzy"], [1.75, "cry"]])), [stage()], until=134.2, mood="dusk", hearts="off")
S(134.4, f"{W2}\n{W2}", cam([0, -5.0, 26], [0, -.4, 0], [-2, -4.8, 25]), four(bm="mv_tap"), [stage(text=W2, col="#ff3347"), riser()], until=136.2, mood="red", hearts="off")
S(136.4, "ลาออกเลยดีไหมนี่", cam([0, .2, 20], [0, -.7, 0], [0, .4, 18]), dict(WORK=C([-2.3, -4.6, 1], "mv_beg", "sad", .95, .15, sing=1), PLOY=C([4.2, -4.6, -.2], "laughing", "laugh", .8, -.3)), [stage(text="โอ๊ยยย"), dict(k="paper", text="ใบลาออก", p=[1.6, 1.9, 1.0], w=3, h=3.9, rz=-.12, t=.15)], until=137.9, mood="dusk", hearts="off")
S(138.0, f"{R}\n{R}", cam([0, 1.5, 32], [0, -.6, 0], [0, .2, 27]), four(), [stage(text=R)], until=140.2, mood="hot", flash=1, hearts="off", eyes=23, look=[0, -2])
S(140.4, "ขอร้องล่ะ\nอย่าเพิ่งตอบ!", cam([0, 1, 17], [0, -.6, 0], [0, 1.3, 13], [0, -.2, 0]), dict(WORK=C([0, -4.6, 1.3], "mv_beg", "cry", 1.0, sing=1)), [stage(text="อย่าเพิ่งตอบ!")], until=142.3, mood="sad", hearts="off")
# ---------- ท้ายเรื่อง ----------
G = dict(k="dots", x=-2.3, y=2.6, s=.85)
S(142.8, "", cam([0, 1, 24], [0, -.8, 0], [0, .6, 21]), dict(WORK=C([1.6, -4.6, 1], "scared", "scared", .9, -.25)), [stage(text=""), dict(G, t=.5)], mood="blue", hearts="off", eyes=23, look=[-2, 2], punch=0, txt=[[.8, "พี่บอสกำลังพิมพ์...", 1500, 84, "#ffffff"]])
S(145.6, "", cam([0, 1, 21], [0, -.6, 0], [0, 1.2, 24], [0, -.2, 0], dur=1), dict(WORK=C([2.6, -4.6, 1.2], "fall", "shock", .88, -.2, sp=1.0, mx=[[1.2, "dizzy"]])), [stage(text="อย่าเพิ่งตอบ!"), B("พรุ่งนี้เข้าพบด้วย", 0, 5.0, 7.4, 1.9, me=False, t=.02, **{"from": [0, 9, 3]}, dur=.3)], mood="red", hearts="off", eyes=23, look=[2, -4], shake=.5, st=.25, punch=0)
S(148.8, "", cam([0, 4, 42], [0, 0, 0], [0, 9, 86], [0, 7, 0], dur=2.6), dict(BOSS=C([0, -17.5, -9.5], "smiling", "smug", 6.6, ry=0), WORK=C([5.0, -3.8, 1.2], "idle", "dizzy", .88, 0, freeze=0, rz=1.57)), [stage(text="อย่าเพิ่งตอบ!"), B("พรุ่งนี้เข้าพบด้วย", 0, 5.2, 12.0, 2.5, me=False)], raw=1, mood="office", hearts="off", punch=0, dust=0, txt=[[2.2, "คุณเคยส่งผิดห้องไหม?", 1660, 96, "#ffd84a"], [2.9, "เล่ามาในคอมเมนต์เลย", 1770, 62, "#ffffff"]])
