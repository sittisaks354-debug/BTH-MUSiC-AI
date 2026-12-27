"""คลิปพากย์ 3 "รถไฟเที่ยวสุดท้าย" · ทุกคนในตู้สงสัยว่าอีกคนเป็นผี หักมุม 1: รถไฟจอดล้างอยู่ ไม่ได้วิ่งเลย (หน้าต่างเป็นจอ)
หักมุม 2: ป้าแม่บ้านนับคนได้ 4 แต่คนดูเห็น 5 · เบาะแส: มิ้นนั่งอยู่ทุกฉาก ไม่มีใครคุยกับมิ้นเลยสักคำ และมิ้นไม่เคยพูด"""
from kit import *
PACE = .2
T = lambda x, z, mo="idle", e="normal", ry=0, **k: P("WORK", x, z, mo, e, ry, **k)
SEAT = {"PLOY": (-3.9, 1.6, 1.2), "GRAN": (3.9, 1.6, -1.2), "RIDER": (-3.9, -2.2, 1.2), "MINT": (3.9, -2.4, -1.2)}
def SEATS(e="normal", skip=(), **ex):
    o = {}
    for w, (x, z, r) in SEAT.items():
        if w not in skip: o.update({w: V.B.SIT(x, z, ex.get(w, e), r) if hasattr(V, "B") and hasattr(V.B, "SIT") else SIT_(x, z, ex.get(w, e), r)}); o[w]["s"] = SZ[w]
    return o
import importlib.util as _u
_q = _u.spec_from_file_location("mv04x", E + "/mv04.py"); _m = _u.module_from_spec(_q); _q.loader.exec_module(_m); SIT_ = _m.SIT
MI = lambda x=3.0, z=-2.6, **k: P("MINT", x, z, "idle", "smile", k.pop("ry", -.2), **k)     # มิ้น: อยู่ทุกฉาก ยิ้มอย่างเดียว ไม่ขยับ
# ===== ขึ้นรถ =====
A("train", "night", cam([0, 4.6, 17.4], [0, 4.0, 1.4], [0, 4.4, 14.6]), {**T(0, 0, "nervous", "scared", way=[[0, 0, -4.0], [1.6, 0, 3.0]], gait="mv_run"), **SEATS()}, [], [("WORK", "ทันแล้ว|เที่ยวสุดท้าย!", {"gap": 0})], pre=1.3, hero="WORK", txt=[[.1, "00:13", 330, 200, WH, 1.4]] if 0 else [[.1, "เที่ยงคืนตรง", 330, 150, WH, 1.6]], fx=[("bell", .1)], mus="tense")
A("train", "night", one(0, 4.3, 3.6, 9.2, .8, .5), {**T(0, 3.6, "look", "doubt"), **MI(1.7, -1.4)}, [], [("WORK", "ทำไมเงียบ|แปลกๆ", {"r": -8, "sub": "ทำไมมันเงียบ|แปลกๆ"})], hero="WORK", post=.6)
A("train", "lone", cam([-.4, 4.2, 15.4], [0, 3.8, .6], [.2, 4.2, 13.8]), {**P("PLOY", -1.5, 2.6, "idle", "surprised", .1), **P("GRAN", 1.5, 2.6, "idle", "surprised", -.1), **P("RIDER", -2.5, -.4, "idle", "surprised", .15), **MI(2.4, -2.2)}, [], d=2.2, hero="PLOY", fx=[("wind", 0, .9), ("dun", .4, .6)], txt=[[.4, "ทุกคนจ้องมา", 330, 150, BL]])
A("train", "night", one(0, 4.3, 3.6, 8.8, 1.0, -.5), T(0, 3.6, "nervous", "scared"), [], [("WORK", "อย่าบอกนะว่า|เป็นผีทั้งตู้", {"r": 4})], hero="WORK", fx=[("thunder", "E0-.3", .5)], post=.5)
A("train", "night", one(0, 4.0, 2.6, 9.0, .9, .6), {**P("PLOY", 0, 2.6, "suspicious", "scared"), **MI(-2.0, -1.6, ry=.2)}, [], [("PLOY", "คนนั้นวิ่งขึ้นมา|ไม่มีเสียงเท้า"), ("PLOY", "ผีแน่ๆ", {"gap": .3, "r": -8})], hero="PLOY", mus="sneak", fx=[("pop", "E1", .6)])
A("train", "night", one(0, 4.2, 2.6, 9.0, .9, -.6), {**P("RIDER", 0, 2.6, "nervous", "scared"), **MI(2.0, -1.6)}, [], [("RIDER", "ยายคนนั้นนั่งนิ่ง|มาสามสถานีแล้ว"), ("RIDER", "ผีชัวร์", {"gap": .3})], hero="RIDER", fx=[("pop", "E1", .6)])
A("train", "night", one(0, 4.0, 2.6, 9.0, .9, .6), {**P("GRAN", 0, 2.6, "suspicious", "doubt"), **MI(-2.0, -1.6, ry=.2)}, [], [("GRAN", "เด็กพวกนี้|ไม่เล่นมือถือสักคน"), ("GRAN", "ไม่ใช่คนแล้ว", {"gap": .3})], hero="GRAN", fx=[("womp", "E1-.2", .5)], post=.6)
A("train", "lone", cam([1.6, 3.8, 16.6], [0, 3.8, 1], [.4, 3.8, 14.6]), {**T(-1.5, 3.4, "scared", "scared", .1), **P("RIDER", 1.5, 3.2, "scared", "scared", -.1), **P("PLOY", -2.6, .2, "scared", "scared", .2), **P("GRAN", 2.6, .2, "scared", "doubt", -.2), **MI(0, -2.6, ry=0)}, [], d=2.4, hero="WORK", fx=[("wind", 0), ("knock", 1.2, .8)], txt=[[.3, "ทุกคนกลัวกันเอง", 330, 125, BL]])
# ===== พิสูจน์ผี =====
A("train", "night", two(15.0, 4.1, 1.6, 3), {**T(-1.6, 3.4, "talking", "scared", .5), **P("PLOY", 1.7, 3.0, "nervous", "scared", -.5), **MI(0, -2.2, ry=0)}, [], [("WORK", "ขอโทษนะครับ|เป็นคนไหมครับ"), ("PLOY", "คุณนั่นแหละ|เป็นคนไหม!", {"gap": .2, "r": 8})], hero="PLOY", tr="r")
A("train", "night", cam([-3.2, 4.6, 12.0], [.4, 4.0, 3], [-2.6, 4.5, 11.0]), {**T(-1.5, 4.0, "gesture", "determined", .8), **P("RIDER", 1.4, 2.8, "suspicious", "doubt", -.6)}, [], [("RIDER", "งั้นพิสูจน์|ผีไม่รู้ราคาไข่"), ("RIDER", "ไข่ฟองละเท่าไหร่!", {"gap": .25, "r": 8})], hero="RIDER")
A("train", "night", one(0, 4.3, 3, 9.0, .8, .5), {**T(0, 3, "sad", "sad"), **MI(1.8, -1.8)}, [], [("WORK", "สี่บาท เมื่อก่อน|สามบาทเอง")], hero="WORK", post=.35)
A("train", "night", cam([2.6, 4.8, 13.0], [0, 3.8, 3], [2.0, 4.6, 11.8]), {**P("PLOY", 1.4, 3.8, "point", "doubt", -.8), **T(-1.2, 2.8, "surprise", "surprised", .5)}, [], [("PLOY", "ผีไม่มีเงา ของคุณ|ทำไมเงากลมๆ"), ("WORK", "อันนั้นพุงครับ", {"gap": .3, "r": -10})], hero="WORK", fx=[("womp", "E1-.1", .6)], post=.6)
A("train", "night", cam([0, 4.0, 15.6], [0, 4.0, 2.4], [0, 4.0, 14.4]), {**P("PLOY", -1.7, 3, "crying", "cry", .1), **P("RIDER", 1.7, 3, "crying", "cry", -.1), **MI(0, -2.4, ry=0)}, [], [("PLOY", "คนจริงด้วย|เจ็บเหมือนกันเลย", {"r": -4})], hero="PLOY", mus="warm", fx=[("womp", "E0", .5)], post=.8)
A("train", "night", one(0, 4.0, 2.8, 9.2, .8, -.5), {**P("GRAN", 0, 2.8, "gesture", "smile"), **MI(-1.9, -1.8, ry=.2)}, [], [("GRAN", "ยายก็คนจ้ะ|เมื่อยเฉยๆ")], hero="GRAN", mus="sneak")
A("train", "night", cam([1.4, 4.4, 17.0], [0, 4.0, 1.6], [.4, 4.4, 15.4]), {**T(-1.6, 3.2, "laughing", "laugh", .2), **P("PLOY", 1.6, 3.2, "laughing", "laugh", -.2), **P("RIDER", -2.6, .4, "laughing", "laugh", .2), **P("GRAN", 2.6, .4, "laughing", "laugh", -.2), **MI(0, -2.6, ry=0)}, [], [("WORK", "โธ่ คนกันหมด|สี่คนครบเลย")], hero="WORK", mus="funny", fx=[("cheer", "E0", .5)], post=.8)
# ===== ขนมยาย (เบาะแสใหญ่) + เสียงประกาศ =====
A("train", "night", one(0, 4.0, 2.8, 9.4, .8, .5), {**P("GRAN", 0, 2.8, "gesture", "smile"), **MI(1.9, -1.8)}, [H("bag", "GRAN", 1, (0, -.9, .4), .4, col="#ff9ec4")], [("GRAN", "กินขนมไหมลูก"), ("GRAN", "ยายมีพอดี|ห้าชิ้น ห้าคน", {"gap": .3, "r": -6})], hero="GRAN", mus="warm")
A("train", "night", two(15.2, 4.1, 1.4, 3), {**T(-1.6, 3.4, "gesture", "smile", .4), **P("GRAN", 1.6, 3.0, "idle", "doubt", -.4), **MI(0, -2.4, ry=0)}, [], [("WORK", "สี่คนครับยาย|นับเกินแล้ว"), ("GRAN", "อ้าว เหรอ", {"gap": .3, "r": -14})], hero="GRAN", post=.8, fx=[("ding", "E1", .7)])
A("train", "night", cam([-1.4, 4.6, 15.0], [0, 4.1, 2.4], [-.4, 4.6, 13.6]), {**T(-1.6, 3.2, "look", "doubt", .2), **P("PLOY", 1.6, 3.2, "look", "doubt", -.2), **MI(0, -2.4, ry=0)}, [], [("GUARD", "สถานีต่อไป", {"fx": "tel", "r": -6}), ("GUARD", "สถานีต่อไป", {"fx": "tel", "r": -6, "gap": .5}), ("GUARD", "สถานีต่อไป", {"fx": "tel", "r": -6, "gap": .5})], hero="PLOY", mus="tense", fx=[("bell", 0, .8)], pre=.6)
A("train", "night", one(0, 4.3, 3, 9.0, .8, .5), T(0, 3, "arguing", "shock"), [], [("WORK", "ต่อไปน่ะ|สถานีไหน!", {"r": 6}), ("GUARD", "ต่อไป", {"fx": "tel", "gap": .3, "r": -14})], hero="WORK", fx=[("womp", "E1", .5)], post=.8)
A("train", "night", two(15.2, 4.1, -1.4, 3), {**P("RIDER", -1.6, 3.2, "nervous", "scared", .3), **T(1.6, 3.2, "nervous", "scared", -.3), **MI(0, -2.4, ry=0)}, [H("ringp", "RIDER", 1, (0, .1, .55), .3)], [("RIDER", "เหลือขีดเดียว|โทรหาบอสพี่ไหม"), ("WORK", "ไม่", {"gap": .3}), ("WORK", "อยู่กับผีดีกว่า", {"gap": .35})], hero="WORK", mus="sneak", fx=[("pop", "E2")], post=.7)
# ===== เดี๋ยวก่อน =====
A("train", "night", one(0, 4.2, 2.8, 9.0, .8, .6), P("RIDER", 0, 2.8, "look", "doubt"), [], [("RIDER", "เอ๊ะ ทำไม|ยังไม่ถึงสักสถานี")], hero="RIDER", mus="tense", fx=[("scratch", 0, .6)])
A("train", "night", one(0, 4.0, 2.8, 9.0, .8, -.6), {**P("PLOY", 0, 2.8, "look", "surprised"), **MI(1.9, -1.8)}, [], [("PLOY", "ฉันนั่งมา|สองชั่วโมงแล้วนะ")], hero="PLOY")
A("train", "red", cam([0, 4.6, 16.0], [0, 4.0, 1.6], [0, 4.4, 11.6]), {**T(-1.2, 3.2, "scared", "scared", .1), **P("PLOY", 1.2, 3.2, "scared", "scared", -.1), **P("RIDER", -2.4, .6, "scared", "scared", .2), **P("GRAN", 2.4, .6, "scared", "scared", -.2), **MI(0, -2.6, ry=0)}, [], [("ALL", "ช่วยด้วย!", {"z": 140})], hero="WORK", shake=.25, st=.2, fx=[("knock", .9), ("knock", 1.7), ("thunder", 0, .6)], post=1.5)
A("train", "dark", cam([0, 4.4, 15.0], [0, 4.2, 1], [0, 4.4, 12.4]), P("AUNT", 0, 1.6, "idle", "doubt"), [], d=1.9, hero="AUNT", moods=[[1.0, "day"]], fx=[("dun", .1, .7), ("ding", 1.0)], mus="off")
A("train", "day", one(0, 4.1, 2.6, 9.4, .8, .5), P("AUNT", 0, 2.6, "arguing", "surprised"), [], [("AUNT", "เข้ามาทำอะไรกัน|ป้าจะล้างรถไฟ!", {"r": 8})], hero="AUNT", post=.4, mus="funny")
A("train", "day", two(15.4, 4.1, -1.6), {**T(-1.6, 3.2, "confused", "surprised", .5), **P("AUNT", 1.7, 3.0, "gesture", "doubt", -.4)}, [], [("WORK", "แต่รถมันวิ่ง|อยู่นะป้า"), ("AUNT", "วิ่งอะไร จอดอยู่|ตั้งแต่สี่ทุ่ม", {"gap": .25})], hero="AUNT")
A("train", "day", one(0, 4.1, 2.8, 9.2, .8, -.5), P("AUNT", 0, 2.8, "point", "smug"), [], [("AUNT", "หน้าต่างนั่น|จอโฆษณาจ้ะ")], hero="AUNT", fx=[("womp", "E0", .8)], post=1.0)
A("train", "day", cam([0, 3.8, 17.0], [0, 4.0, 1.8], [0, 3.8, 15.4]), {**T(-1.7, 3.2, "sad", "dizzy", .1), **P("PLOY", 1.7, 3.2, "sad", "dizzy", -.1), **P("RIDER", -2.6, .4, "sad", "dizzy", .2), **P("GRAN", 2.6, .4, "laughing", "laugh", -.2)}, [], [("PLOY", "สองชั่วโมง|ของฉัน")], hero="PLOY", post=.5)
A("train", "day", two(15.4, 4.1, 1.6), {**P("RIDER", -1.6, 3.2, "confused", "dizzy", .4), **P("AUNT", 1.7, 3.0, "talking", "smile", -.4)}, [], [("RIDER", "แล้วเสียงประกาศ|ล่ะครับ"), ("AUNT", "เทปค้าง ค้างมา|สามปีแล้ว", {"gap": .25})], hero="AUNT", fx=[("womp", "E1", .5)], post=.7)
# ===== หักมุมสุดท้าย =====
A("train", "day", one(0, 4.1, 2.8, 9.4, .7, .5), P("AUNT", 0, 2.8, "talking", "smile"), [], [("AUNT", "ลงได้แล้ว|หนึ่ง สอง สาม สี่คน")], hero="AUNT", mus="warm")
A("train", "day", two(15.2, 4.1, 1.6), {**T(-1.6, 3.2, "talking", "smile", .5), **P("AUNT", 1.7, 3.0, "idle", "smile", -.4)}, [], [("WORK", "แล้วน้องเสื้อเหลือง|ข้างหลังล่ะครับ")], hero="WORK", post=.5)
A("train", "day", one(0, 4.2, 2.8, 8.8, 1.0, -.5), P("AUNT", 0, 2.8, "confused", "doubt"), [], [("AUNT", "น้องไหน")], hero="AUNT", mus="off", post=.9)
A("train", "lone", cam([0, 4.2, 15.0], [0, 3.8, 0], [0, 4.0, 11.6]), {}, [], d=2.2, fx=[("wind", 0)], txt=[[.6, "ที่นั่งว่าง", 330, 150, BL]])
A("train", "red", cam([0, 4.0, 9.6], [0, 4.0, 1.6], [0, 4.0, 6.6], dur=1.2), P("MINT", 0, 1.4, "idle", "smile"), [], d=1.8, hero="MINT", fx=[("dundun", 0, 1)], shake=.2, st=.1)
A("street", "night", one(0, 4.0, 3, 9.2, .9, -.5), P("GRAN", 0, 3, "idle", "smile"), [], [("GRAN", "ยายบอกแล้ว|ว่าห้าคน", {"r": -10})], hero="GRAN", life=0, post=.9, mus="tense", fx=[("dun", "E0", .6)])
A("street", "night", one(0, 4.3, 3, 9.8, 1.2, .5), T(0, 3, "nervous", "scared"), [], [("WORK", "น้องอยู่ในคลิป|ตั้งแต่ฉากแรก"), ("WORK", "คุณเห็นกี่ฉาก|พิมพ์มาเลย", {"gap": .25})], hero="WORK", life=0, mus="sneak", post=1.4, tr="z", txt=[["E1-.3", "เห็นน้องกี่ฉาก? 👇", 330, 135, Y]])
A("street", "night", cam([0, 4.2, 13.8], [0, 4.1, 2.6], [0, 4.2, 12.6]), {**T(-1.2, 3.2, "nervous", "scared", .1), **P("MINT", 1.6, 1.0, "idle", "smile", -.2, t=.7)}, [], d=2.0, hero="WORK", life=0, mus="off", fx=[("dun", .7, 1)])
