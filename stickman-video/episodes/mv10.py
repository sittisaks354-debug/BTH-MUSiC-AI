"""MV10 "ปีนี้เอาจริง" (เนื้อใหม่ เพลง ACE-Step แบบ A) · make: studio/mv/make_found.py mv10 · PAGE=story_mv8
เรื่อง: ปณิธาน 5 ข้อพังใน 6 วัน เจอลิสต์ปีที่แล้วเหมือนเดิมเป๊ะ มีข้อเดียวที่ทำได้ทุกปี กลับบ้านกินข้าวกับแม่ · มุกซ่อน: พี่บอสเป็นคนล่อทุกฉาก · เวลาผูกกับ BEAT_ANALYSIS/mv10_lines.json"""
import importlib.util, json, os
D0 = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("mv09", os.path.join(D0, "mv09.py")); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
V.SHOTS.clear(); SHOTS, C, I, H, cam, near, orb, ROOF, S, P, T, M_ = V.SHOTS, V.C, V.I, V.H, V.cam, V.near, V.orb, V.ROOF, V.S, V.P, V.T, V.M_; Y, PK, BL, WH = V.Y, V.PK, V.BL, V.WH; GR = "#8dff9a"
J = json.load(open(os.path.join(D0, "../studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv10_lines.json"))); LN = J["lines"]
SONG, KEEP, TAIL = "mv10_A", [(0, 999)], J["tail"]
h = "ปีนี้เอาจริง\nจริงนะ"
TX = ["ปีนี้เอาจริง\nจริงเหรอ", "ปีนี้เอาจริง\nจริงดิ", "เขียนไว้ห้าข้อ\nแปะข้างฝา", "ตั้งปลุกตีห้า\nจะไปวิ่ง", "เสียงปลุกมันดัง\nกลิ้งไปกลิ้งมา", "บอกว่าวันนี้\nขอพักก่อน", "จะกินแต่ผัก\nลดน้ำหนัก", "เพื่อนชวนหมูกระทะ\nไปก็ได้", "จะเก็บเงินบ้าง\nเดือนละพัน", "เจอป้ายลดราคา\nมือมันไป",
  h, "เริ่มพรุ่งนี้แล้วกัน", h, "พรุ่งนี้ของทุกวัน", "ล้มแล้วก็ลุก\nลุกแล้วก็ล้ม", "หัวเราะให้มัน", h, "ไปด้วยกัน", "วันแรกวิ่ง\nวันสองเดิน", "วันสามนั่งดู\nคนอื่นเพลิน", "วันสี่ลืม\nวันห้าเมิน", "วันหกเปิดลิสต์\nแล้วก็เขิน", h, "เริ่มพรุ่งนี้แล้วกัน", h, "พรุ่งนี้ของทุกวัน",
  "เจอกระดาษเก่า\nปีที่แล้ว", "ห้าข้อเดิม\nไม่มีเปลี่ยน", "แต่มีหนึ่งข้อ\nที่ทำได้", "กลับบ้าน\nกินข้าวกับแม่", h, "ขอแค่ได้\nอยู่ด้วยกัน", h, "กอดแม่ก่อน\nทุกวัน", "ปีนี้เอาจริง"]
assert len(TX) == len(LN) == 35, len(LN)
LYT = [(t, a, e) for t, (a, e) in zip(TX, LN)]
def t(i, f=0):
    a = LN[i][0]; b = LN[i + 1][0] if i + 1 < len(LN) else TAIL
    return round(a + f * min(b - a, 5.0), 3)
def w4(i, j): return round(LN[i][0] + (LN[i][1] - LN[i][0]) * j / 4, 3)    # แบ่งคำร้องเป็น 4 ช็อต
def gap(i, m=1.5): return i + 1 < len(LN) and LN[i + 1][0] - LN[i][1] > m
BO = lambda x, z, mo="dn_ask", e="laugh", ry=0, **k: P("BOSS", x, z, mo, e, ry, **k)      # คนล่อ
RW = ["วิ่งทุกเช้า", "กินผัก", "เก็บเงิน", "นอนเร็ว", "กินข้าวกับแม่"]
LS = lambda marks, x=0, z=0, s=1.0, y=5.4, **k: I("list10", x, z, s, y=y, rows=[[r, m] for r, m in zip(RW, marks)], **k)
RUN = lambda w, x, z, e="smile", ry=0, **k: P(w, x, z, "mv_run", e, ry, **k)
BED = lambda e="sad", mo="idle", **k: {**P("WORK", 0, 1.6, mo, e, sing=1, **k)}
GANG = lambda mo="mv_ring", z=2.6: {**T(0, z, mo, "laugh"), **M_(-2.5, z - .4, mo, "laugh", .1), **P("MINT", 2.5, z - .4, mo, "laugh", -.1), **P("GUARD", -1.4, z - 3, mo, "smile"), **P("RIDER", 1.4, z - 3, mo, "smile")}
# ===== เปิด: เคานต์ดาวน์ =====
S(0, "roof", "party", cam([0, 3.0, 21.0], [0, 4.6, 1], [0, 3.0, 18.0], [0, 4.4, 1]), GANG("mv_ring"), [], conf=.2, txt=[[.3, "สวัสดีปีใหม่", 300, 150, WH], [1.0, "2570", 500, 220, Y]], **ROOF())
S(t(0), "home9", "day", near([1.0, 4.2, 15.0], [0, 4.1, 3], [.4, 4.2, 12.6]), {**T(-1.4, 2.8, "mv_hook", "determined", .2), **M_(1.7, 2.6, "dn_ask", "doubt", -.4)}, [], hero="WORK", flash=1, tr="z")
S(t(1), "street", "day", cam([-2.0, 2.8, 19.0], [-.3, 3.8, 3], [1.2, 2.8, 17.6], [.3, 3.8, 3], lin=1), GANG("mv_hook"), [], kx=1, tr="l")
# ===== ท่อน 1 =====
S(t(2), "home9", "day", cam([-1.4, 5.0, 19.4], [0, 5.2, 0], [-.4, 5.0, 17.0], [0, 5.2, 0]), {**T(-3.0, 3.2, "mv_hook", "smug", .6)}, [LS([0, 0, 0, 0, 0], .8, -.6, 1.12, 6.2)], hero="WORK", tr="r")
S(t(3), "home9n", "night", near([1.2, 4.4, 15.0], [0, 4.2, 3], [.6, 4.4, 13.0]), {**T(-1.0, 2.6, "mv_hook", "determined", .2)}, [I("clock", 1.9, 2.6, .5, y=3.6, text="05:00")], hero="WORK", txt=[[t(3) + .1, "ตี 5!", 330, 200, BL]])
S(t(4), "home9n", "night", cam([0, 4.6, 18.4], [0, 4.0, 2], [0, 4.4, 15.6], [0, 4.0, 2]), BED("dizzy", "bb_rock"), [I("bed10", 0, 1.6, 1.0), I("clock", 2.7, 3.2, .42, y=2.2, text="05:00")], hero="WORK", shake=.18, st=t(4, .1), tr="z", txt=[[t(4) + .1, "กริ๊งงง!", 330, 200, Y]])
S(t(5), "home9", "day", near([-.8, 4.8, 13.6], [0, 4.1, 2], [-.2, 4.6, 11.8]), BED("smile"), [I("bed10", 0, 1.6, 1.0, col="#ff9ec4")], hero="WORK", txt=[[t(5) + .1, "10:47 น.", 330, 170, WH]])
# ===== ท่อน 2 =====
S(t(6), "cafe", "day", cam([1.4, 4.0, 16.6], [0, 3.9, 2.4], [.4, 4.0, 14.2], [0, 3.9, 2.4]), {**T(0, 1.4, "zm_munch", "sad")}, [I("table", 0, 3.2, .95), I("caul8", -.9, 3.4, .75, y=2.1), I("caul8", 1.0, 3.4, .75, y=2.1)], hero="WORK", tr="l")
S(t(7), "market", "night", cam([-1.6, 3.6, 18.4], [0, 3.9, 2.2], [-.5, 3.6, 16.0], [0, 3.9, 2.2]), {**T(-2.4, 1.8, "zm_munch", "laugh", .3), **P("RIDER", 2.5, 1.8, "mv_ring", "laugh", -.3), **BO(0, .4, "mv_ring")}, [I("table", 0, 3.4, 1.0), I("grill10", 0, 3.6, .8, y=2.05)], hero="WORK", flash=1, txt=[[t(7) + .1, "หมูกระทะ!", 330, 180, Y]])
S(t(8), "home9", "day", near([1.0, 4.2, 15.6], [0, 3.9, 3], [.5, 4.2, 13.6]), {**T(-1.2, 2.6, "mv_heart", "smug", .3)}, [I("pig", 1.8, 3.2, 1.2)], hero="WORK", tr="r")
S(t(9), "mart", "day", cam([1.6, 4.0, 18.6], [0, 4.4, 2], [.4, 4.0, 16.0], [0, 4.4, 2]), {**T(-1.7, 2.8, "surprise", "surprised", .3), **BO(2.0, 2.2, "dn_ask", "laugh", -.3)}, [I("board7", 0, -.6, .95, y=8.4, text="ลด 90%\nวันนี้วันเดียว", w=6.4, h=2.6), I("bag", -3.4, 4.0, .9), I("bag", .2, 4.4, .9)], hero="WORK", shake=.1, st=t(9, .3))
# ===== ฮุก 1 =====
S(t(10), "street", "party", cam([-2.4, 2.8, 20.0], [-.4, 3.9, 2], [1.4, 2.8, 18.4], [.4, 3.9, 2], lin=1), GANG("dn_boogie"), [], conf=t(10), flash=1, tr="z")
S(t(11), "home9", "day", near([-1.0, 4.2, 14.6], [0, 4.0, 3], [-.4, 4.2, 12.8]), T(0, 2.6, "mv_bye", "smile"), [], hero="WORK", txt=[[t(11) + .1, "พรุ่งนี้!", 330, 200, PK]])
S(t(12), "beach", "sunset", cam([1.8, 2.6, 20.0], [0, 3.9, 2], [-.6, 2.6, 18.4], [0, 3.9, 2]), GANG("mv_ring"), [], conf=t(12), tr="l")
for j, (st, md, w) in enumerate([("office", "day", "จันทร์"), ("cafe", "gold", "อังคาร"), ("train", "day", "พุธ"), ("home9n", "night", "พฤหัส")]):
    x = [-1, 1][j % 2]; S(w4(13, j), st, md, near([x * .8, 4.1, 15.4], [0, 4.0, 3], [x * .4, 4.1, 14.4]), T(0, 2.6, "mv_bye" if j % 2 else "dn_shrug", ["smile", "laugh", "smug", "dizzy"][j], x * .15), [], hero="WORK", txt=[[w4(13, j), w, 330, 180, [Y, PK, BL, WH][j]]])
S(t(14), "beach", "day", cam([-1.4, 3.4, 17.6], [0, 3.6, 2.6], [-.4, 3.4, 16.0], [0, 3.6, 2.6]), {**T(0, 2.8, "mv_fall", "shock"), **BO(3.0, .4, "mv_ring", "laugh", -.3)}, [], hero="WORK", shake=.2, st=t(14, .2))
S(t(14, .5), "suburb", "day", cam([1.4, 3.4, 17.6], [0, 3.8, 2.6], [.4, 3.4, 16.0], [0, 3.8, 2.6]), {**T(0, 2.8, "mv_hook", "determined"), **M_(-2.8, .8, "mv_ring", "laugh", .3)}, [], hero="WORK", flash=1)
S(t(15), "roof", "sunset", near([.8, 4.2, 15.6], [0, 4.1, 3], [.3, 4.2, 13.6]), {**T(-1.3, 2.8, "mv_groove", "laugh", .3), **M_(1.4, 2.8, "mv_groove", "laugh", -.3)}, [], hero="WORK", **ROOF())
S(t(16), "market", "party", cam([-1.8, 2.4, 19.0], [0, 4.0, 2], [-.4, 2.4, 17.0], [0, 4.0, 2]), GANG("dn_shake"), [], conf=t(16), flash=1)
S(t(17), "ballroom", "gold", cam([0, 3.0, 20.0], [0, 4.2, 1], [0, 3.0, 17.4], [0, 4.2, 1]), {**GANG("mv_ring"), **P("GRAN", -4.0, 1.0, "mv_ring", "laugh", .2), **P("AUNT", 4.0, 1.0, "mv_ring", "laugh", -.2)}, [], conf=t(17))
if gap(17): S(LN[17][1] + .3, "home9", "day", cam([1.4, 5.0, 18.4], [0, 5.4, 0], [.4, 5.0, 16.0], [0, 5.4, 0]), {**T(-3.2, 3.2, "dn_shrug", "dizzy", .6)}, [LS([1, 1, 1, 0, 0], .8, -.6, 1.12, 6.2)], hero="WORK", tr="z")
# ===== แร็ป 6 วัน =====
DAY = lambda i, f, n: [[t(i, f), "วันที่ %d" % n, 330, 170, Y]]
S(t(18), "suburb", "day", cam([-2.0, 3.0, 18.0], [0, 3.9, 3], [1.0, 3.0, 17.0], [0, 3.9, 3], lin=1), RUN("WORK", 0, 3.0, "determined", sing=1), [], hero="WORK", kx=3, tr="l", txt=DAY(18, 0, 1))
S(t(18, .5), "beach", "day", cam([1.6, 3.4, 17.4], [0, 3.8, 3], [.4, 3.4, 16.0], [0, 3.8, 3]), T(0, 2.8, "zm_walk", "dizzy"), [], hero="WORK", txt=DAY(18, .5, 2))
S(t(19), "home9", "day", cam([-1.8, 4.0, 18.6], [0, 4.2, 1.4], [-.4, 4.0, 16.6], [0, 4.2, 1.4]), {**P("GUARD", 1.8, 1.0, "mv_run", "smile", -.2, y=.5), **T(-2.2, 3.4, "zm_munch", "smile", .5)}, [I("tread10", 1.8, .8, 1.0, ry=-.15, text="9.9 กม."), I("ncup", -.4, 4.6, .9)], hero="WORK", txt=DAY(19, 0, 3))
S(t(20), "office", "day", near([.8, 4.2, 15.0], [0, 4.0, 3], [.4, 4.2, 13.8]), {**T(-.8, 2.6, "dn_shrug", "doubt", .1), **BO(2.0, 1.2, "mv_bye", "laugh", -.3)}, [H("coffee", "BOSS", 1, (0, .1, .6), 1.1)], hero="WORK", tr="r", txt=DAY(20, 0, 4))
S(t(20, .5), "cafe", "gold", near([-.8, 4.2, 15.0], [0, 4.0, 3], [-.4, 4.2, 13.8]), {**T(0, 2.6, "mv_stop", "smug")}, [H("coffee", "WORK", 1, (0, .1, .6), 1.1)], hero="WORK", txt=DAY(20, .5, 5))
S(t(21), "home9n", "night", cam([1.2, 5.0, 18.4], [0, 5.4, 0], [.2, 5.0, 15.6], [0, 5.4, 0]), {**T(-3.0, 3.2, "shocked", "shock", .5)}, [LS([1, 1, 1, 1, 0], .8, -.6, 1.12, 6.2)], hero="WORK", shake=.14, st=t(21, .4))
if gap(21): S(LN[21][1] + .3, "train", "day", cam([-1.4, 3.2, 18.0], [0, 4.0, 2], [-.3, 3.2, 15.8], [0, 4.0, 2]), GANG("dn_boogie"), [], tr="l")
# ===== ฮุก 2 =====
S(t(22), "office", "party", cam([0, 5.0, 21.0], [0, 4.0, 1], [0, 4.0, 18.0], [0, 4.0, 1]), {**GANG("dn_shake"), **BO(0, -2.4, "dn_shake")}, [], conf=t(22), flash=1)
S(t(23), "roof", "night", near([1.0, 4.2, 14.6], [0, 4.1, 3], [.4, 4.2, 12.8]), T(0, 2.8, "dn_shrug", "smug"), [], hero="WORK", **ROOF())
S(t(24), "beach", "party", cam([2.4, 2.6, 20.0], [.4, 3.9, 2], [-1.6, 2.6, 18.6], [-.4, 3.9, 2], lin=1), GANG("dn_rug"), [], conf=t(24))
for j, (st, md, w) in enumerate([("mart", "day", "มกรา"), ("lobby", "day", "เมษา"), ("street", "sunset", "กันยา"), ("roof", "party", "ธันวา")]):
    x = [1, -1][j % 2]; S(w4(25, j), st, md, near([x * .8, 4.1, 15.4], [0, 4.0, 3], [x * .4, 4.1, 14.4]), T(0, 2.6, "dn_shrug" if j % 2 else "mv_bye", ["smile", "smug", "doubt", "dizzy"][j], x * .15), [], hero="WORK", txt=[[w4(25, j), w, 330, 180, [Y, PK, BL, WH][j]]], **(ROOF() if st == "roof" else {}))
if gap(25): S(LN[25][1] + .3, "home9", "gold", cam([0, 4.2, 18.0], [0, 3.9, 2], [0, 4.2, 15.6], [0, 3.9, 2]), {**T(0, 2.4, "dn_ask", "doubt")}, [I("box", 0, 4.4, 1.2, text="ของเก่า")], hero="WORK", life=0, tr="z")
# ===== Bridge =====
S(t(26), "home9", "gold", near([-1.0, 4.2, 14.8], [0, 3.9, 3], [-.3, 4.2, 12.4]), {**T(0, 2.6, "bb_rock", "surprised")}, [H("paper", "WORK", 2, (0, -2.0, .4), .3, text="ปี 2569")], hero="WORK", life=0)
S(t(27), "home9n", "night", cam([0, 5.6, 21.0], [0, 5.4, 0], [0, 5.6, 19.0], [0, 5.4, 0]), {**P("WORK", 0, 1.8, "shocked", "shock", sing=1)}, [LS([1, 1, 1, 1, 0], -2.25, -.6, .62, 8.2, text="ปี 2569"), LS([1, 1, 1, 1, 0], 2.25, -.6, .62, 8.2, text="ปี 2570", fr="#4a8ae8", col="#2f6ae0")], hero="WORK", life=0)
S(t(28), "home9n", "night", cam([.8, 5.6, 17.4], [.6, 5.4, 0], [.6, 4.8, 13.2], [.6, 4.6, 0]), {**T(-3.6, 1.6, "idle", "smile", .5)}, [LS([1, 1, 1, 1, 2], .8, -.6, 1.12, 6.2, text="ปี 2569")], hero="WORK", life=0, tr="z")
S(t(29), "home9", "gold", cam([1.4, 4.0, 17.6], [0, 3.8, 2], [.2, 4.0, 14.6], [0, 3.8, 2]), {**T(-1.7, 1.6, "zm_munch", "laugh", .3), **P("GRAN", 1.7, 1.6, "mv_heart", "smile", -.3)}, [I("table", 0, 3.4, 1.0), I("ncup", -.6, 3.6, 1.0, y=2.15), I("ncup", .6, 3.6, 1.0, y=2.15), I("heart", 0, .6, .5, y=7.6)], hero="WORK")
if gap(29): S(LN[29][1] + .3, "home9", "gold", near([-.8, 4.2, 15.0], [0, 3.9, 3], [-.2, 4.2, 12.6]), {**T(-1.1, 2.8, "mv_hug", "smile", .5), **P("GRAN", 1.1, 2.8, "mv_hug", "smile", -.5)}, [I("heart", 0, 1.6, .6, y=7.2)], hero="WORK")
# ===== ฮุกสุดท้าย =====
FAM = lambda mo, z=2.6: {**T(-1.2, z, mo, "laugh", .1), **P("GRAN", 1.2, z, mo, "laugh", -.1), **M_(-3.2, z - 1.0, mo, "laugh", .2), **P("MINT", 3.2, z - 1.0, mo, "laugh", -.2), **P("GUARD", -1.6, z - 3.4, mo), **P("RIDER", 1.6, z - 3.4, mo), **P("AUNT", 3.6, z - 3.6, mo)}
S(t(30), "home9", "party", cam([0, 5.2, 21.0], [0, 4.0, 1], [0, 4.4, 18.4], [0, 4.0, 1]), FAM("mv_ring"), [], conf=t(30), flash=1, tr="z")
S(t(31), "roof", "sunset", cam([-1.4, 3.0, 18.6], [0, 4.0, 2], [-.2, 3.0, 16.0], [0, 4.0, 2]), {**T(-1.2, 2.8, "mv_hug", "smile", .4), **P("GRAN", 1.2, 2.8, "mv_hug", "smile", -.4), **M_(-3.4, 1.4, "mv_heart", "smile", .3), **P("MINT", 3.4, 1.4, "mv_heart", "smile", -.3)}, [], **ROOF())
S(t(32), "market", "party", cam([2.0, 2.6, 20.0], [0, 4.0, 2], [.4, 2.6, 17.8], [0, 4.0, 2]), {**FAM("dn_shake"), **BO(-3.8, -1.2, "dn_shake")}, [], conf=t(32), flash=1)
S(t(33), "home9", "day", near([.8, 4.2, 14.6], [0, 3.9, 3], [.2, 4.2, 12.0]), {**T(-1.0, 2.8, "mv_hug", "laugh", .3), **P("GRAN", 1.3, 2.6, "mv_heart", "laugh", -.1)}, [I("heart", -2.6, 1.6, .5, y=6.8), I("heart", 2.6, 1.6, .5, y=6.4)], hero="WORK")
S(t(34), "home9", "party", cam([0, 5.0, 20.0], [0, 5.0, 0], [0, 5.0, 17.6], [0, 5.0, 0]), {**T(-3.0, 3.4, "mv_ring", "laugh", .4), **P("GRAN", 3.2, 3.2, "mv_ring", "laugh", -.4)}, [LS([0, 0, 0, 0, 2], 0, -.8, .9, 7.6, text="เริ่มใหม่พรุ่งนี้")], conf=t(34), txt=[[max(LN[34][1] + .1, TAIL - 4.2), "ปีนี้คุณตั้งใจทำอะไร?", 1330, 112, WH], [max(LN[34][1] + .5, TAIL - 3.7), "พิมพ์ไว้ สิ้นปีมาเช็กกัน 👇", 1470, 92, Y]])
