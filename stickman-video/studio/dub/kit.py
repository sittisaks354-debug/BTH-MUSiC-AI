"""ชุดเขียนคลิปพากย์: episodes/dub_*.py ใช้ A(...) ทีละช็อต เวลาคิดจากความยาวเสียงพูดเอง (make_dub.py)
A(ฉาก, แสง, กล้อง, ตัวละคร, ของ, L=[(ใคร, "พูด|แบ่งซับ", {gap,r,p,v,sub})], d=วิ (ช็อตเงียบ), pre, post, fx=[(เสียง, เวลา)], **v) · เวลาใน v/fx/ch/items เขียน "L1+.2" (เริ่มประโยค 1) หรือ "E0" (จบประโยค 0) ได้"""
import importlib.util, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../episodes")
_s = importlib.util.spec_from_file_location("mv09", E + "/mv09.py"); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
C, I, H, ROOF = V.C, V.I, V.H, V.ROOF; Y, PK, BL, WH, GR, RD = V.Y, V.PK, V.BL, V.WH, "#8dff9a", "#ff5a6e"
SZ = dict(WORK=.84, PLOY=.82, MINT=.8, BOSS=.88, GUARD=.88, GRAN=.84, AUNT=.83, RIDER=.84, BARI=.84); SHOTS = []; WEAR = {}
def cam(p, t, p2=None, t2=None, **k): d = dict(p=list(p), t=list(t), **k); d.update({a: list(b) for a, b in (("p2", p2), ("t2", t2)) if b}); return d
def P(w, x, z, mo="idle", e="normal", ry=0, **k): k.setdefault("wear", list(WEAR.get(w, []))); return {w: C(x, z, mo, e, k.pop("s", SZ[w]), ry, **k)}
def A(set_, mood, cm, ch=None, items=(), L=(), d=None, pre=.2, post=.55, fx=(), mus=None, **v):
    v.setdefault("life", 0); SHOTS.append(dict(L=[(q[0], q[1], q[2] if len(q) > 2 else {}) for q in L], d=d, pre=pre, post=post, fx=list(fx), mus=mus, v=dict(set=set_, mood=mood, cam=cm, ch=ch or {}, items=list(items), **v)))
def one(x=0, y=4.2, z=3, d=10.5, push=1.2, a=.8, h=0, **k): return cam([x + a, y + h, z + d], [x, y, z], [x + a * .5, y + h, z + d - push], **k)     # เดี่ยวดันเข้า
def two(d=14.5, y=4.0, a=0, z=2.6, push=1.0, h=.2, **k): return cam([a, y + h, z + d], [0, y, z], [a * .6, y + h, z + d - push], **k)          # คู่
CD = lambda a=.15, y=360: [[round(a + i * .9, 2), str(3 - i), y, 330, [Y, "#ffb02e", RD][i], .88] for i in range(3)]      # นับถอยหลัง 3 2 1 (2.8 วิ)
def QZ(set_, mood, cm, ch, items=(), d=3.0, y=360, **v): A(set_, mood, cm, ch, items, d=d, fx=[("tick3", .15, .9)], txt=CD(y=y) + [[.15, "ตอบก่อนเฉลย!", y + 1010, 104, WH]], **v)
TAG = lambda text, x, z=3, y=6.6, w=2.4, **k: I("tag5", x, z, .8, y=y, text=text, w=w, **k)
