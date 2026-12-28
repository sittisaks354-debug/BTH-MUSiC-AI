#!/usr/bin/env python3
"""มังงะขาวดำ v2 — สไตล์อนิเมะ/โชเน็นแบบลงหมึกละเอียด (hatching + cross-hatching + น้ำหมึกเทา)
วาดใหม่ทั้งหมดด้วยตัวละครออริจินัล (ไค / มิ้นท์ / แมว) — ใช้ระบบเสียง/ตัดต่อจาก make_manga.py

    python3 make_manga_v2.py            -> output/manga_anime_v2_9x16.mp4
    PREVIEW=1 python3 make_manga_v2.py  -> build_manga/v2_prev_XX.png
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageChops, ImageFilter
import make_manga as M
from make_manga import Ink, bez, T, tone, focus_lines, speed_lines, sparkle, sweat, bubble, sfx, F, W, H, AW, AH, PANEL

SZ = (int(W * F), int(H * F))
def P(pts): return [(x * F, y * F) for x, y in pts]
def mask(pts):
    m = Image.new("L", SZ, 0); ImageDraw.Draw(m).polygon(P(pts), fill=255); return m
def mask_ell(cx, cy, rx, ry):
    m = Image.new("L", SZ, 0); ImageDraw.Draw(m).ellipse([(cx - rx) * F, (cy - ry) * F, (cx + rx) * F, (cy + ry) * F], fill=255); return m
sub, mul = ImageChops.subtract, ImageChops.multiply
def shift(pts, dx, dy): return [(x + dx, y + dy) for x, y in pts]


# ================================================================ ink techniques
def wash(k, m, val=160, var=10, seed=0, feather=0, grad=0):
    """น้ำหมึกเทาแบบพู่กัน (เข้มได้อย่างเดียว ไม่ทับเส้นหมึก)"""
    if feather: m = mul(m.filter(ImageFilter.GaussianBlur(feather * F)), m) if feather > 0 else m
    bb = m.getbbox()
    if not bb: return
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    rng = np.random.default_rng(seed)
    tex = np.asarray(Image.fromarray((rng.random((h // 150 + 3, w // 150 + 3)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255 - 0.5
    arr = val + var * 2 * tex + grad * np.linspace(-1, 1, h)[:, None]
    g = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    cur = k.img.crop(bb)
    k.img.paste(ImageChops.darker(cur, g), bb, m.crop(bb))


def hatch(k, m, ang=55, sp=7, w=1.3, seed=0, val=0, dens=1.0, seg=(40, 120), gap=(4, 18)):
    """เส้นแรเงาลายมือ: เส้นขนานสั้นๆ ขาดเป็นช่วง"""
    bb = m.getbbox()
    if not bb: return
    x0, y0, x1, y1 = bb; ww, hh = x1 - x0, y1 - y0
    lay = Image.new("L", (ww, hh), 0); d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(seed)
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    L = math.hypot(ww, hh); cx, cy = ww / 2, hh / 2; step = sp * F
    for i in range(-int(L / 2 / step) - 1, int(L / 2 / step) + 2):
        if rng.random() > dens: continue
        o = i * step + rng.uniform(-0.3, 0.3) * step
        px, py = cx + nx * o, cy + ny * o
        t = -L / 2 + rng.uniform(0, seg[1]) * F
        while t < L / 2:
            sl = rng.uniform(*seg) * F
            lw = max(1, int(w * F * rng.uniform(0.7, 1.25)))
            d.line([(px + dx * t, py + dy * t), (px + dx * (t + sl), py + dy * (t + sl))], fill=255, width=lw)
            t += sl + rng.uniform(*gap) * F
    k.img.paste(val, bb, mul(lay, m.crop(bb)))


def stroke(k, pts, w0, w1=None, val=0, both=False):
    """เส้นปากกาหมึกแบบเรียวปลาย"""
    w1 = w0 * 0.15 if w1 is None else w1
    n = len(pts); Lf, Rt = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, n - 1)]; b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; l = math.hypot(dx, dy) or 1
        t = i / max(1, n - 1)
        wd = (w0 * math.sin(math.pi * t) ** 0.6 if both else w0 + (w1 - w0) * t) / 2 + 0.3
        Lf.append((x - dy / l * wd, y + dx / l * wd)); Rt.append((x + dy / l * wd, y - dx / l * wd))
    k.poly(Lf + Rt[::-1], fill=val)


def part(k, pts, depth=22, light=(-0.75, -0.65), base=255, shade=None, sp=6, ang=50, ow=4.5, seed=0, mid=True, outline=True, cross=False):
    """เติมรูปทรง + เงาจันทร์เสี้ยวฝั่งตรงข้ามแสง (น้ำหมึก + hatching) + เส้นขอบ"""
    shade = max(0, base - 95) if shade is None else shade
    k.poly(pts, fill=base)
    m = mask(pts)
    cres = sub(m, mask(shift(pts, light[0] * depth, light[1] * depth)))
    wash(k, mul(cres.filter(ImageFilter.GaussianBlur(1.5 * F)), m), shade, 14, seed)
    hatch(k, cres, ang, sp, 1.2, seed, 0 if base > 80 else 15)
    if cross: hatch(k, cres, ang + 70, sp * 1.2, 1.0, seed + 1, 0 if base > 80 else 15, dens=0.8)
    if mid:
        c2 = sub(sub(m, mask(shift(pts, light[0] * depth * 2.2, light[1] * depth * 2.2))), cres)
        hatch(k, c2, ang + 8, sp * 1.4, 0.9, seed + 2, 0 if base > 80 else 30, dens=0.7, seg=(15, 50), gap=(8, 30))
    if outline: k.poly(pts, outline=0, width=ow)


def limb_pts(p0, p1, w0, w1, bulge=0.12, n=12):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    Lf, Rt = [], []
    for t in np.linspace(0, 1, n):
        w = (w0 + (w1 - w0) * t) * (1 + bulge * math.sin(math.pi * t))
        cx, cy = p0[0] + dx * t, p0[1] + dy * t
        Lf.append((cx + nx * w, cy + ny * w)); Rt.append((cx - nx * w, cy - ny * w))
    cap1 = [(p1[0] + (nx * math.cos(a) + ux * math.sin(a)) * w1, p1[1] + (ny * math.cos(a) + uy * math.sin(a)) * w1) for a in np.linspace(0, math.pi, 8)]
    cap0 = [(p0[0] + (-nx * math.cos(a) - ux * math.sin(a)) * w0, p0[1] + (-ny * math.cos(a) - uy * math.sin(a)) * w0) for a in np.linspace(0, math.pi, 8)]
    return Lf + cap1 + Rt[::-1] + cap0


def ribbon_pts(pts, w0, w1, wave=0.0):
    n = len(pts); Lf, Rt = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, n - 1)]; b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; l = math.hypot(dx, dy) or 1
        t = i / (n - 1); wd = (w0 + (w1 - w0) * t) * (1 + wave * math.sin(t * 9))
        Lf.append((x - dy / l * wd, y + dx / l * wd)); Rt.append((x + dy / l * wd, y - dx / l * wd))
    return Lf + Rt[::-1]


def smoke(k, cx, cy, rx, ry, seed=0, n=14, val=205, curls=False):
    """เมฆ/ฝุ่นควันลงหมึก: ขอบเป็นก้อน + เส้นม้วนด้านใน + แรเงาด้านล่าง"""
    rng = np.random.default_rng(seed)
    cl = sorted([(cx + rng.uniform(-rx, rx), cy + rng.uniform(-ry, ry), rng.uniform(28, 70)) for _ in range(n * 2)], key=lambda c: c[1])
    m = Image.new("L", SZ, 0); dm = ImageDraw.Draw(m)
    for x, y, r in cl: dm.ellipse([(x - r) * F, (y - r * 0.8) * F, (x + r) * F, (y + r * 0.8) * F], fill=255)
    edge = sub(m.filter(ImageFilter.MaxFilter(7)), m)
    k.img.paste(255, (0, 0), m)
    low = mul(m, mask([(cx - rx - 120, cy + ry * 0.05), (cx + rx + 120, cy + ry * 0.05), (cx + rx + 120, cy + ry + 120), (cx - rx - 120, cy + ry + 120)]))
    wash(k, mul(low.filter(ImageFilter.GaussianBlur(10 * F)), m), val, 12, seed)
    hatch(k, low, 70, 6, 1.0, seed, 0, dens=0.7, seg=(12, 40), gap=(6, 30))
    k.img.paste(0, (0, 0), edge)
    for x, y, r in cl[len(cl) // 2::4]:
        a0 = rng.uniform(3.4, 4.2)
        stroke(k, [(x + math.cos(a) * r, y + math.sin(a) * r * 0.8) for a in np.linspace(a0, a0 + 0.9, 6)], 3, both=True)
    if curls:
        for x, y, r in cl[::2]:
            stroke(k, bez((x - r * 0.5, y - r * 0.05), (x - r * 0.1, y - r * 0.5), (x + r * 0.45, y - r * 0.25)), 4, both=True)


def debris(k, box, n=40, seed=0, big=False):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(2, 7) if not big else rng.uniform(8, 26)
        pts = [(x + math.cos(a) * r * rng.uniform(0.6, 1.3), y + math.sin(a) * r * rng.uniform(0.6, 1.3)) for a in np.linspace(0, 2 * math.pi, 6)[:-1]]
        if big: part(k, pts, depth=r * 0.4, base=200, sp=3, ow=2.5, seed=int(x), mid=False)
        else: k.poly(pts, fill=0)


def rubble(k, box, n=30, seed=0):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    rocks = sorted([(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(25, 85)) for _ in range(n)], key=lambda r: r[1])
    for x, y, r in rocks:
        pts = [(x + math.cos(a) * r * rng.uniform(0.7, 1.25), y + math.sin(a) * r * 0.6 * rng.uniform(0.7, 1.3)) for a in np.linspace(0, 2 * math.pi, 8)[:-1]]
        part(k, pts, depth=r * 0.35, base=int(rng.choice([255, 225, 190])), sp=4.5, ow=3.5, seed=int(x * 7), mid=False)
        stroke(k, [(x - r * 0.3, y - r * 0.1), (x + r * 0.1, y + r * 0.15)], 2.5, both=True)


# ================================================================ characters (ออริจินัล)
def face_pts(who):
    top = [(82 * math.cos(math.pi + math.pi * i / 24), -40 + 100 * math.sin(math.pi + math.pi * i / 24)) for i in range(25)]
    if who == "kai": low = [(82, -30), (80, 2), (74, 42), (62, 80), (40, 112), (14, 130), (0, 132), (-14, 130), (-40, 112), (-62, 80), (-74, 42), (-80, 2)]
    else: low = [(80, -30), (78, 4), (70, 46), (52, 88), (26, 118), (0, 128), (-26, 118), (-52, 88), (-70, 46), (-78, 4)]
    return top + low


def eye2(k, x, y, s, side, kind, look=(0, 0), big=False):
    lx, ly = look[0] * s, look[1] * s
    sc = 1.35 if big else 1.0
    if kind == "closed":
        stroke(k, bez((x + side * 20 * s, y), (x, y + 8 * s), (x - side * 16 * s, y + 1 * s)), 5 * s, both=True); return
    if kind == "shock":
        k.ell(x, y + 3 * s, 13 * s * sc, 12 * s * sc, fill=255, outline=0, width=2.2 * s)
        k.ell(x + lx, y + 3 * s + ly, 2.6 * s, 2.6 * s, fill=0)
    else:
        k.ell(x + lx, y + 4 * s + ly, 8.5 * s * sc, 10.5 * s * sc, fill=0)
        k.ell(x + lx, y + 7 * s + ly, 5.5 * s * sc, 5.5 * s * sc, fill=85)
        k.ell(x + lx, y + 4 * s + ly, 3 * s * sc, 3.5 * s * sc, fill=0)
        k.ell(x + lx - 3 * s, y + 0.5 * s + ly, 2.4 * s * sc, 2.4 * s * sc, fill=255)
        if s > 2.5:
            for i in range(30):
                a = i * 2 * math.pi / 30
                k.line([(x + lx + math.cos(a) * 3.8 * s * sc, y + 4 * s + ly + math.sin(a) * 4.5 * s * sc),
                        (x + lx + math.cos(a) * 8 * s * sc, y + 4 * s + ly + math.sin(a) * 10 * s * sc)], 25, 0.25 * s, caps=False)
        if kind in ("calm", "deadpan"):
            k.poly([(x - 22 * s, y - 20 * s), (x + 22 * s, y - 20 * s), (x + 22 * s, y - 1 * s), (x - 22 * s, y - 1 * s)], fill=255)
    lid_y = -1 if kind in ("calm", "deadpan") else -9 * sc
    stroke(k, bez((x + side * 22 * s * sc, y - 1 * s), (x + side * 3 * s, y + lid_y * s - 4 * s), (x - side * 15 * s * sc, y + 3 * s)), 5.5 * s, 2 * s)
    if big:
        for j in range(3): stroke(k, [(x + side * (18 - j * 5) * s, y - (4 + j * 3) * s), (x + side * (26 - j * 4) * s, y - (12 + j * 4) * s)], 2.6 * s)
    stroke(k, [(x + side * 12 * s, y + 13 * s * sc), (x - side * 6 * s, y + 14 * s * sc)], 2 * s, both=True)


def brow2(k, x, y, s, side, kind):
    if kind == "angry": pts = bez((x - side * 14 * s, y - 10 * s), (x + side * 10 * s, y - 22 * s), (x + side * 26 * s, y - 24 * s))
    elif kind == "up": pts = bez((x - side * 14 * s, y - 28 * s), (x + side * 6 * s, y - 36 * s), (x + side * 26 * s, y - 28 * s))
    elif kind == "worry": pts = bez((x - side * 14 * s, y - 30 * s), (x + side * 8 * s, y - 24 * s), (x + side * 26 * s, y - 18 * s))
    else: pts = bez((x - side * 14 * s, y - 18 * s), (x + side * 8 * s, y - 25 * s), (x + side * 26 * s, y - 21 * s))
    stroke(k, pts, 7 * s, 2 * s)


def mouth2(k, cx, cy, s, kind):
    Q = lambda pts: T(cx, cy, s, pts)
    if kind == "shout":
        k.poly(Q([(-30, 78), (30, 78), (24, 104), (0, 118), (-24, 104)]), fill=20)
        k.poly(Q([(-26, 80), (26, 80), (24, 88), (-24, 88)]), fill=255)
        k.ell(cx, cy + 108 * s, 12 * s, 6 * s, fill=110)
        stroke(k, Q([(-34, 76), (-28, 80)]), 3 * s, both=True)
    elif kind == "grin":
        k.poly(Q([(-30, 82), (30, 82), (24, 98), (-24, 98)]), fill=255, outline=0, width=3 * s)
        for i in range(-2, 3): k.line(Q([(i * 10, 83), (i * 10, 97)]), 0, 1.4 * s)
        k.line(Q([(-28, 90), (28, 90)]), 0, 1.6 * s)
    elif kind == "wavy": stroke(k, Q([(-22, 90), (-12, 84), (-2, 92), (8, 84), (18, 92)]), 3.5 * s, both=True)
    else:
        stroke(k, Q([(-20, 89), (0, 88), (20, 89)]), 4 * s, both=True)
        stroke(k, Q([(-8, 102), (8, 102)]), 2.2 * s, both=True)


def head2(k, cx, cy, s, who="kai", eyes="calm", brows="normal", mth="line", look=(0, 0), sweat_n=0, seed=1):
    Q = lambda pts: T(cx, cy, s, pts)
    rng = np.random.default_rng(seed)
    if who == "mint":
        back = [(110 * math.cos(math.pi * 0.95 + math.pi * 1.1 * i / 30), -36 + 120 * math.sin(math.pi * 0.95 + math.pi * 1.1 * i / 30)) for i in range(31)]
        back += [(106, 100), (60, 118), (40, 60), (-40, 60), (-60, 118), (-106, 100)]
        part(k, Q(back), 20 * s, base=45, shade=15, sp=5, seed=seed + 9, ow=4 * s)
    for sd in (-1, 1):
        part(k, Q([(sd * 76 + sd * 18 * math.cos(a), 18 + 26 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14)[:-1]]), 6 * s, ow=3.5 * s, mid=False, seed=seed)
    part(k, Q(face_pts(who)), 15 * s, base=255, shade=185, sp=5.5, ang=62, ow=4.5 * s, seed=seed)
    for sd in (-1, 1):
        ex, ey = cx + sd * 31 * s, cy + 14 * s
        eye2(k, ex, ey, s, sd, eyes, look, big=(who == "mint"))
        brow2(k, ex, ey, s, sd, brows)
    stroke(k, Q([(6, 22), (10, 40), (14, 56)]), 3.5 * s, 1.5 * s)
    stroke(k, bez(*Q([(70, 20), (60, 46), (58, 64)])), 2.4 * s, both=True)
    stroke(k, bez(*Q([(-66, 24), (-60, 44), (-62, 60)])), 1.8 * s, both=True)
    if who == "kai": stroke(k, bez(*Q([(30, 116), (52, 98), (66, 72)])), 2.2 * s, both=True)
    stroke(k, Q([(-8, 62), (2, 64), (10, 60)]), 2.6 * s, both=True)
    hatch(k, mask(Q([(4, 60), (22, 54), (24, 70), (6, 70)])), 40, 3.5, 1, seed)
    mouth2(k, cx, cy, s, mth)
    for i in range(4): stroke(k, Q([(46 + i * 7, 52), (40 + i * 7, 66)]), 2 * s, both=True)
    if who == "kai":
        mass = [(90 * math.cos(math.pi * 0.98 + math.pi * 1.04 * i / 30), -44 + 108 * math.sin(math.pi * 0.98 + math.pi * 1.04 * i / 30)) for i in range(31)]
        mass += [(88, -20), (60, -46), (-60, -46), (-88, -20)]
        k.poly(Q(mass), fill=30)
        spikes = []
        for i, a in enumerate(np.linspace(math.radians(195), math.radians(345), 9)):
            bx, by = 86 * math.cos(a), -44 + 104 * math.sin(a)
            L = rng.uniform(60, 105); aa = a + rng.uniform(-0.25, 0.25)
            spikes.append(((bx * 0.75, by * 0.8), (bx + math.cos(aa) * L * 0.55, by + math.sin(aa) * L * 0.55 - 8), (bx + math.cos(aa) * L, by + math.sin(aa) * L)))
        for xb in (-66, -38, -10, 18, 46, 70):          # หน้าม้าแหลมลงหน้าผาก
            tipx = xb + rng.uniform(-14, 14)
            spikes.append(((xb, -70), (xb + 4, -40), (tipx, rng.uniform(-14, 12))))
        for sp_ in spikes:
            pts = [Q([p])[0] for p in sp_]
            stroke(k, bez(*pts), 44 * s, 1.5 * s, val=30)
        for sp_ in spikes[::2]:
            pts = [Q([p])[0] for p in sp_]
            pp = bez(*pts)[3:12]
            stroke(k, [(x + 6 * s, y) for x, y in pp], 3 * s, both=True, val=235)
        hatch(k, mask(Q([(-70, -40), (70, -40), (74, -10), (-74, -10)])), 30, 4, 1, seed)
    else:
        bang = [(84 * math.cos(math.pi + math.pi * i / 24), -40 + 104 * math.sin(math.pi + math.pi * i / 24)) for i in range(25)]
        bang += [(84, -20), (66, -10), (50, -24), (30, -8), (10, -22), (-12, -6), (-32, -22), (-54, -8), (-72, -20), (-84, -20)]
        k.poly(Q(bang), fill=40)
        for i in range(12):
            x0 = -76 + i * 14
            stroke(k, bez(*Q([(x0 * 0.6, -130), (x0 * 1.05, -80), (x0, -26)])), 2.2 * s, both=True, val=150)
        for i in range(10):
            a0 = math.radians(206 + i * 13)
            stroke(k, Q([(74 * math.cos(a0), -44 + 92 * math.sin(a0)), (74 * math.cos(a0 + 0.12), -44 + 92 * math.sin(a0 + 0.12))]), 6 * s, both=True, val=255)
    for i in range(sweat_n): sweat(k, cx + (100 + 16 * i) * s, cy + (-40 + 44 * i) * s, s * 1.1, 15)


def head_sil(who):
    return face_pts(who) if who == "mint" else face_pts(who)


def head_rot(k, cx, cy, s, angle, **kw):
    """วาดหัวลงเลเยอร์แยกแล้วหมุน (ใช้ตอนห้อยหัว)"""
    tmp = Ink(); head2(tmp, 540, 960, s, **kw)
    box = (int((540 - 170 * s) * F), int((960 - 260 * s) * F), int((540 + 170 * s) * F), int((960 + 170 * s) * F))
    nw = tmp.img.crop(box).point(lambda v: 255 if v < 250 else 0)
    r = max(3, int(9 * s * F) | 1)
    nw = nw.filter(ImageFilter.MaxFilter(r)).filter(ImageFilter.MinFilter(r))
    m = Image.new("L", SZ, 0); m.paste(nw, box[:2])
    ImageDraw.Draw(m).polygon(P(T(540, 960, s, face_pts(kw.get("who", "kai")))), fill=255)
    img = tmp.img.rotate(angle, Image.BICUBIC, center=(540 * F, 960 * F), translate=((cx - 540) * F, (cy - 960) * F), fillcolor=255)
    mm = m.rotate(angle, Image.BICUBIC, center=(540 * F, 960 * F), translate=((cx - 540) * F, (cy - 960) * F))
    k.img.paste(img, (0, 0), mm)


def fist2(k, x, y, s, ang=0, seed=0):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda pts: [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    base = [(36 * np.sign(math.cos(a)) * abs(math.cos(a)) ** 0.5, 34 * np.sign(math.sin(a)) * abs(math.sin(a)) ** 0.5) for a in np.linspace(0, 2 * math.pi, 28)[:-1]]
    part(k, R(base), 10 * s, ow=4 * s, sp=4, seed=seed, mid=False)
    for i in (-1, 0, 1): stroke(k, R([(i * 17, -30), (i * 17 + 2, -8)]), 3 * s, both=True)
    stroke(k, R(bez((-34, 4), (0, 18), (30, 4))), 3.5 * s, both=True)


def scarf_tail(k, pts, s, seed=0):
    part(k, ribbon_pts(pts, 46 * s, 26 * s, 0.18), 16 * s, base=250, shade=170, sp=5, ang=35, ow=4 * s, seed=seed)
    for i in range(1, len(pts) - 2, 3):
        x, y = pts[i]; stroke(k, [(x - 20 * s, y - 10 * s), (x + 18 * s, y + 12 * s)], 2.5 * s, both=True)


def figure(k, J, s, who="kai", face=None, scarf=None, seed=0, head=True, legs=True, fists=True):
    """ตัวละครทั้งตัวจากตำแหน่งข้อต่อ J (พิกัดหน้าจอ) — วาดเรียงจากหลังไปหน้า"""
    face = face or {}
    jacket, jshade = (150, 55) if who == "kai" else (250, 175)
    if scarf: scarf_tail(k, scarf, s, seed)
    if legs:
        for side in ("a", "b"):
            if "hip" + side not in J: continue
            part(k, limb_pts(J["hip" + side], J["kn" + side], 58 * s, 46 * s, 0.1), 18 * s, base=105, shade=40, sp=5, ow=4.5 * s, seed=seed + 3)
            part(k, limb_pts(J["kn" + side], J["an" + side], 46 * s, 36 * s, 0.08), 16 * s, base=105, shade=40, sp=5, ow=4.5 * s, seed=seed + 4)
            ax, ay = J["an" + side]; d = J.get("toe" + side, (1, 0))
            shoe = [(ax + math.cos(a) * 46 * s + d[0] * 30 * s, ay + math.sin(a) * 22 * s + d[1] * 30 * s) for a in np.linspace(0, 2 * math.pi, 16)[:-1]]
            part(k, shoe, 10 * s, base=40, shade=10, sp=4, ow=4 * s, seed=seed, mid=False)
    order = J.get("order", ("a", "b"))
    def arm(side):
        sh, el, wr = J["sh" + side], J["el" + side], J["wr" + side]
        sg = 1 if J["neck"][0] > sh[0] else -1
        sh = (sh[0] + sg * 22 * s, sh[1] + 14 * s)
        part(k, limb_pts(sh, el, 58 * s, 42 * s, 0.2), 20 * s, base=jacket, shade=jshade, sp=5, ow=4.5 * s, seed=seed + 5, cross=True)
        ex, ey = el; rr = np.random.default_rng(seed + int(ex))
        for j in range(4):
            ox, oy = rr.uniform(-28, 28) * s, rr.uniform(-40, 30) * s
            stroke(k, bez((ex + ox - 22 * s, ey + oy), (ex + ox, ey + oy + 10 * s), (ex + ox + 20 * s, ey + oy - 4 * s), 8), 3 * s, both=True)
        part(k, limb_pts(el, wr, 42 * s, 34 * s, 0.1), 16 * s, base=jacket, shade=jshade, sp=5, ow=4.5 * s, seed=seed + 6, cross=True)
        dx, dy = wr[0] - el[0], wr[1] - el[1]; L = math.hypot(dx, dy) or 1
        if who == "kai": stroke(k, [(wr[0] - dy / L * 34 * s, wr[1] + dx / L * 34 * s), (wr[0] + dy / L * 34 * s, wr[1] - dx / L * 34 * s)], 4 * s, val=235)
        if fists: fist2(k, wr[0] + dx / L * 36 * s, wr[1] + dy / L * 36 * s, s * 1.05, math.degrees(math.atan2(dy, dx)) - 90, seed)
    n = J["neck"]; sa, sb = J["sha"], J["shb"]; ha, hb = J["hipa"] if "hipa" in J else J["waista"], J["hipb"] if "hipb" in J else J["waistb"]
    part(k, [(n[0] - 30 * s, n[1] - 80 * s), (n[0] + 30 * s, n[1] - 80 * s), (n[0] + 34 * s, n[1] + 20 * s), (n[0] - 34 * s, n[1] + 20 * s)], 12 * s, shade=170, ow=4 * s, seed=seed)
    hatch(k, mask_ell(n[0] + 6 * s, n[1] - 78 * s, 36 * s, 24 * s), 20, 3, 1.1, seed)
    for sd in (-1, 1): stroke(k, [(n[0] + sd * 20 * s, n[1] - 66 * s), (n[0] + sd * 8 * s, n[1] + 6 * s)], 2.2 * s, both=True)
    def lerp(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    def inw(p, q, t, d):
        x, y = lerp(p, q, t); sg = 1 if n[0] > p[0] else -1
        return (x + sg * d * s, y)
    torso = [(n[0] - 44 * s, n[1] - 6 * s), lerp(sa, n, 0.45), (sa[0] + 6 * s, sa[1] - 12 * s), (sa[0] - 14 * s, sa[1] + 40 * s),
             inw(sa, ha, 0.3, 6), inw(sa, ha, 0.72, 34), ha, hb, inw(sb, hb, 0.72, 34), inw(sb, hb, 0.3, 6),
             (sb[0] + 14 * s, sb[1] + 40 * s), (sb[0] - 6 * s, sb[1] - 12 * s), lerp(sb, n, 0.45), (n[0] + 44 * s, n[1] - 6 * s)]
    part(k, torso, 26 * s, base=jacket, shade=jshade, sp=5.5, ow=5 * s, seed=seed + 7, cross=(who == "kai"))
    mid_hip = lerp(ha, hb, 0.5)
    if who == "kai":
        v = [(n[0] - 34 * s, n[1]), (n[0] + 34 * s, n[1]), lerp((n[0] + 12 * s, n[1]), mid_hip, 0.42), lerp((n[0] - 12 * s, n[1]), mid_hip, 0.42)]
        part(k, v, 10 * s, base=250, shade=170, ow=3.5 * s, seed=seed, mid=False)
        for t in (0.2, 0.45, 0.7, 0.92):
            p = lerp((n[0] + 40 * s, n[1] + 10 * s), (mid_hip[0] + 30 * s, mid_hip[1]), t); k.ell(p[0], p[1], 7 * s, 7 * s, fill=230, outline=0, width=2 * s)
        stroke(k, [(n[0] - 46 * s, n[1] - 4 * s), (n[0] - 50 * s, n[1] + 30 * s), (n[0] - 8 * s, n[1] + 40 * s)], 4 * s, both=True, val=230)
        rng = np.random.default_rng(seed)
        for i in range(6):
            p = lerp(sa, hb, rng.uniform(0.25, 0.85)); q = (p[0] + rng.uniform(40, 90) * s, p[1] + rng.uniform(10, 50) * s)
            stroke(k, bez(p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 14 * s), q, 8), 3.2 * s, both=True, val=20)
    else:
        col = [(n[0] - 44 * s, n[1] - 6 * s), (sa[0] + 10 * s, sa[1] + 18 * s), lerp(n, mid_hip, 0.28), (sb[0] - 10 * s, sb[1] + 18 * s), (n[0] + 44 * s, n[1] - 6 * s), lerp(n, mid_hip, 0.4)]
        k.poly([col[0], col[1], col[5], col[3], col[4]], fill=30)
        part(k, [(n[0] - 30 * s, n[1]), (n[0] + 30 * s, n[1]), lerp(n, mid_hip, 0.36)], 8 * s, base=250, ow=3 * s, mid=False, seed=seed)
        stroke(k, [(sa[0] + 24 * s, sa[1] + 22 * s), lerp(n, mid_hip, 0.3)], 4 * s, val=240)
        stroke(k, [(sb[0] - 24 * s, sb[1] + 22 * s), lerp(n, mid_hip, 0.3)], 4 * s, val=240)
        r = lerp(n, mid_hip, 0.34)
        for sd in (-1, 1): k.poly([r, (r[0] + sd * 46 * s, r[1] - 22 * s), (r[0] + sd * 40 * s, r[1] + 30 * s)], fill=20)
        k.ell(r[0], r[1], 11 * s, 10 * s, fill=20)
    arm(order[0]); arm(order[1])
    if scarf is not None:
        top = [(n[0] + 66 * s * math.cos(a), n[1] - 30 * s + 22 * s * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 12)]
        bot = [(n[0] + 74 * s * math.cos(a), n[1] + 8 * s + 26 * s * math.sin(a)) for a in np.linspace(0, math.pi, 12)]
        part(k, top + bot, 14 * s, base=250, shade=165, sp=4, ang=20, ow=4 * s, seed=seed)
        for i in range(5): stroke(k, bez((n[0] - 56 * s + i * 26 * s, n[1] - 34 * s), (n[0] - 46 * s + i * 26 * s, n[1] - 10 * s), (n[0] - 52 * s + i * 26 * s, n[1] + 20 * s)), 2.4 * s, both=True)
    if head:
        hx, hy = J["head"]
        if "head_rot" in J: head_rot(k, hx, hy, s * 1.1, J["head_rot"], who=who, seed=seed, **face)
        else: head2(k, hx, hy, s * 1.1, who, seed=seed, **face)


def cat2(k, cx, cy, s, eyes="dots", tail=1, seed=0):
    Q = lambda pts: T(cx, cy, s, pts)
    tp = bez(*Q([(55, 95), (160 * tail, 70), (130 * tail, -40)]))
    part(k, ribbon_pts(tp, 15 * s, 9 * s), 6 * s, base=255, shade=180, sp=3.5, ow=4 * s, seed=seed, mid=False)
    body = [(70 * math.cos(a), 62 + 66 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 30)[:-1]]
    part(k, Q(body), 18 * s, base=255, shade=175, sp=4.5, ow=4.5 * s, seed=seed)
    for sd in (-1, 1): part(k, Q([(sd * 28 + 20 * math.cos(a), 122 + 12 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14)[:-1]]), 5 * s, ow=3.5 * s, mid=False)
    for sd in (-1, 1):
        part(k, Q([(sd * 52, -46), (sd * 40, -104), (sd * 10, -70)]), 8 * s, ow=4.5 * s, mid=False, seed=seed)
        hatch(k, mask(Q([(sd * 42, -56), (sd * 38, -88), (sd * 22, -66)])), 80, 2.5, 0.9, seed)
    hd = [(58 * math.cos(a), -18 + 52 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 30)[:-1]]
    part(k, Q(hd), 14 * s, base=255, shade=180, sp=4, ow=4.5 * s, seed=seed + 1)
    rng = np.random.default_rng(seed)
    for a in np.linspace(0.3, 2.8, 9):        # ขนฟู
        x, y = Q([(70 * math.cos(a), 62 + 66 * math.sin(a))])[0]
        stroke(k, [(x, y), (x + math.cos(a) * 10 * s, y + math.sin(a) * 10 * s + 4 * s)], 3 * s)
    for sd in (-1, 1):
        ex, ey = cx + sd * 22 * s, cy - 22 * s
        if eyes == "happy": stroke(k, bez((ex - 11 * s, ey + 4 * s), (ex, ey - 8 * s), (ex + 11 * s, ey + 4 * s)), 4.5 * s, both=True)
        elif eyes == "flat":
            k.ell(ex, ey + 3 * s, 7 * s, 7 * s, fill=0); k.poly([(ex - 10 * s, ey - 9 * s), (ex + 10 * s, ey - 9 * s), (ex + 10 * s, ey + 1 * s), (ex - 10 * s, ey + 1 * s)], fill=255)
            stroke(k, [(ex - 11 * s, ey + 1 * s), (ex + 11 * s, ey + 1 * s)], 4 * s, both=True)
        else:
            k.ell(ex, ey, 7 * s, 9 * s, fill=0); k.ell(ex - 2 * s, ey - 3 * s, 2.2 * s, 2.2 * s, fill=255)
        for dy in (-4, 6): stroke(k, [(cx + sd * 36 * s, cy - 2 * s + dy * s), (cx + sd * 82 * s, cy - 8 * s + dy * 2 * s)], 2.2 * s)
    stroke(k, Q([(-10, 0), (-5, 6), (0, 0), (5, 6), (10, 0)]), 2.6 * s, both=True)
    k.poly(Q([(-5, -8), (5, -8), (0, -3)]), fill=0)


def tree2(k, x, ybot, ytop, s=1.0, seed=4):
    rng = np.random.default_rng(seed)
    tr = [(x - 64 * s, ybot), (x - 40 * s, (ybot + ytop) / 2), (x - 34 * s, ytop), (x + 30 * s, ytop), (x + 40 * s, (ybot + ytop) / 2), (x + 70 * s, ybot)]
    part(k, tr, 30 * s, base=250, shade=140, sp=5, ang=80, ow=5, seed=seed, cross=True)
    for i in range(12):
        bx = x - 50 * s + i * 9 * s; y0 = rng.uniform(ytop + 20, ybot - 100)
        stroke(k, bez((bx, y0), (bx + rng.uniform(-10, 10), y0 + 80), (bx + rng.uniform(-6, 6), y0 + rng.uniform(120, 260))), 2.4, both=True)


def branch2(k, pts, w=24, seed=0):
    part(k, ribbon_pts(pts, w, w * 0.55), w * 0.5, base=250, shade=150, sp=4, ang=10, ow=4.5, seed=seed, mid=False)


def foliage2(k, cx, cy, rx, ry, seed=1, n=16):
    rng = np.random.default_rng(seed)
    cl = [(cx + rng.uniform(-rx, rx), cy + rng.uniform(-ry, ry), rng.uniform(60, 110)) for _ in range(n)]
    m = Image.new("L", SZ, 0); dm = ImageDraw.Draw(m)
    for x, y, r in cl: dm.ellipse([(x - r) * F, (y - r * 0.85) * F, (x + r) * F, (y + r * 0.85) * F], fill=255)
    edge = sub(m.filter(ImageFilter.MaxFilter(9)), m)
    k.img.paste(255, (0, 0), m)
    sh = sub(m, mask_ell(cx - 30, cy - 60, rx * 1.05, ry * 1.0))
    wash(k, mul(sh.filter(ImageFilter.GaussianBlur(6 * F)), m), 150, 16, seed)
    hatch(k, sh, 60, 5, 1.1, seed, dens=0.9, seg=(10, 30), gap=(4, 12))
    k.img.paste(0, (0, 0), edge)
    for _ in range(int(rx * ry / 900)):           # ใบไม้เป็นขีดสั้น
        x, y = cx + rng.uniform(-rx, rx) * 0.9, cy + rng.uniform(-ry, ry) * 0.9
        if 0 <= x < W and 0 <= y < H and m.getpixel((int(x * F), int(y * F))) > 0:
            a = rng.uniform(0, math.pi); stroke(k, [(x, y), (x + math.cos(a) * 14, y + math.sin(a) * 9)], 3, both=True)


# ================================================================ page composition with overlap
def compose(panels, bg=255, over=None, border=0):
    pg = Ink(bg=bg)
    for ink, pts in panels:
        m = mask(pts); pg.img.paste(ink.img, (0, 0), m)
        pg.poly(pts, outline=border, width=6)
    if over: over(pg)
    return pg.img.resize((AW, AH), Image.LANCZOS)


# --------------------------------------------------------------- poses (พิกัดหน้าจอ)
def stand_pose(cx, top, s, arms="down"):
    u = s
    J = dict(head=(cx, top), neck=(cx, top + 185 * u), sha=(cx - 190 * u, top + 265 * u), shb=(cx + 190 * u, top + 265 * u),
             hipa=(cx - 125 * u, top + 900 * u), hipb=(cx + 125 * u, top + 900 * u),
             kna=(cx - 130 * u, top + 1330 * u), knb=(cx + 130 * u, top + 1330 * u), ana=(cx - 140 * u, top + 1720 * u), anb=(cx + 140 * u, top + 1720 * u))
    if arms == "down":
        J.update(ela=(cx - 240 * u, top + 580 * u), elb=(cx + 235 * u, top + 585 * u), wra=(cx - 215 * u, top + 860 * u), wrb=(cx + 225 * u, top + 865 * u))
    else:   # กำหมัดขึ้นข้างหนึ่ง
        J.update(ela=(cx - 240 * u, top + 580 * u), elb=(cx + 360 * u, top + 450 * u), wra=(cx - 215 * u, top + 860 * u), wrb=(cx + 310 * u, top + 150 * u))
    return J


# ================================================================ slides (วาดใหม่ทั้งหมด)
def art_hook():
    bgk = Ink(bg=255)
    wash(bgk, mask(PANEL), 45, 25, 2, grad=20)
    hatch(bgk, mask(PANEL), 70, 6, 1.2, 3, val=0, dens=0.8)
    hatch(bgk, mask(PANEL), -20, 8, 1.0, 4, val=0, dens=0.5)
    debris(bgk, (36, 36, 1044, 1884), 90, 5, big=True)
    debris(bgk, (36, 36, 1044, 1884), 160, 6)
    b = Ink()
    head2(b, 540, 780, 4.4, "kai", eyes="normal", brows="angry", mth="line", seed=7)
    hatch(b, mask([(36, 560), (1044, 520), (1044, 640), (36, 680)]), 70, 4, 1.2, 9, dens=0.9)
    band = [(36, 560), (1044, 520), (1044, 1110), (36, 1160)]
    return compose([(bgk, PANEL), (b, band)], border=0)


def art_title():
    p1 = Ink(); wash(p1, mask(PANEL), 235, 10, 1); smoke(p1, 240, 300, 260, 200, seed=11, n=16)
    debris(p1, (36, 36, 440, 560), 60, 2)
    p2 = Ink(); wash(p2, mask(PANEL), 120, 20, 3)
    foliage2(p2, 240, 760, 230, 160, seed=5)
    cat2(p2, 260, 820, 0.75, "dots", seed=2)
    p3 = Ink(); wash(p3, mask(PANEL), 230, 10, 4, grad=-10)
    for i in range(5): stroke(p3, [(36, 1200 + i * 30), (440, 1180 + i * 34)], 1.5, both=True)
    rubble(p3, (40, 1350, 450, 1880), 26, 7)
    smoke(p3, 260, 1280, 220, 80, seed=9, val=200)
    for x in (150, 300):
        figure(p3, dict(head=(x, 1460), neck=(x, 1490), sha=(x - 20, 1500), shb=(x + 20, 1500), hipa=(x - 14, 1580), hipb=(x + 14, 1580),
                        ela=(x - 26, 1540), elb=(x + 26, 1540), wra=(x - 26, 1575), wrb=(x + 26, 1575),
                        kna=(x - 14, 1625), knb=(x + 14, 1625), ana=(x - 16, 1670), anb=(x + 16, 1670)), 0.12, head=False, fists=False, seed=x)
        k = p3; k.ell(x, 1462, 15, 18, fill=255, outline=0, width=2.5); k.poly([(x - 16, 1450), (x, 1430), (x + 16, 1450)], fill=0)
    big = Ink(); wash(big, mask(PANEL), 250, 6, 6)
    focus_lines(big, 760, 420, 520, n=90, seed=5, col=120, wmax=0.008)
    def over(pg):
        J = stand_pose(720, 360, 0.95)
        figure(pg, J, 0.95, "kai", face=dict(eyes="calm", brows="normal", mth="line", look=(0, 2)),
               scarf=bez((640, 600), (380, 700), (200, 1050), 16) + bez((200, 1050), (90, 1300), (150, 1500), 10)[1:], seed=3)
        debris(pg, (480, 100, 1040, 900), 50, 8)
    return compose([(p1, [(36, 36), (440, 36), (440, 560), (36, 560)]), (p2, [(36, 590), (440, 590), (440, 1060), (36, 1060)]),
                    (p3, [(36, 1090), (440, 1090), (440, 1884), (36, 1884)]), (big, [(470, 36), (1044, 36), (1044, 1884), (470, 1884)])], over=over)


def art_alley():
    k = Ink()
    wash(k, mask([(36, 36), (1044, 36), (1044, 700), (36, 700)]), 240, 8, 1, grad=-12)
    for i in range(18): stroke(k, [(36, 60 + i * 14), (1044, 50 + i * 14)], 1.2, both=True, val=120)
    smoke(k, 820, 200, 200, 70, seed=2, n=10, val=225)
    lw = [(36, 480), (330, 820), (330, 1250), (36, 1884)]
    part(k, lw, 60, base=200, shade=120, sp=5, ang=15, ow=5, seed=3, cross=True)
    for i in range(1, 9):
        y = 480 + i * 170; k.line([(36, y), (330, 820 + (y - 480) * (430 / 1404))], 0, 2)
        for j in range(3):
            xx = 36 + (j + 0.5 + (i % 2) * 0.5) * 98; stroke(k, [(xx, y - 60 + j * 10), (xx, y - 10 + j * 8)], 2, both=True)
    rw = [(760, 860), (1044, 640), (1044, 1700), (760, 1240)]
    part(k, rw, 40, base=215, shade=140, sp=5, ang=-20, ow=5, seed=4)
    for i in range(16):
        x = 36 + i * 70; stroke(k, [(x, 1884), (560 + (x - 560) * 0.25, 1250)], 2, 0.6)
    hatch(k, mask([(36, 1884), (1044, 1884), (1044, 1700), (760, 1240), (330, 1250), (36, 1884)]), 0, 9, 1.0, 5, dens=0.5)
    k.poly([(130, 120), (186, 120), (194, 1884), (122, 1884)], fill=255)
    part(k, [(130, 120), (186, 120), (194, 1884), (122, 1884)], 20, base=245, shade=120, sp=4, ang=80, ow=5, seed=6)
    k.line([(60, 240), (260, 240)], 0, 14)
    for yy in (230, 262, 290): stroke(k, bez((186, yy), (620, yy + 170), (1044, yy - 40)), 3, 2)
    tree2(k, 720, 1270, 560, 1.0)
    branch2(k, bez((740, 720), (860, 650), (980, 640)), 16)
    foliage2(k, 720, 460, 260, 140, seed=7)
    cat2(k, 870, 550, 0.72, "dots", seed=3)
    J = dict(head=(300, 1330), neck=(300, 1540), sha=(150, 1600), shb=(450, 1600), waista=(190, 2000), waistb=(410, 2000),
             ela=(110, 1850), elb=(560, 1500), wra=(130, 2050), wrb=(620, 1300), order=("a", "b"))
    figure(k, J, 0.95, "kai", face=dict(eyes="normal", brows="up", mth="shout", look=(3, -4)), legs=False, seed=4)
    stroke(k, [(630, 1250), (660, 1150)], 18); stroke(k, [(630, 1250), (660, 1150)], 9, val=250)
    return compose([(k, PANEL)])


def art_mint_kai():
    a = Ink(); wash(a, mask(PANEL), 215, 14, 1, grad=-14)
    for x, y in ((820, 520), (900, 700), (760, 820)): sparkle(a, x, y, 26)
    hatch(a, mask([(36, 36), (1044, 36), (1044, 300), (36, 300)]), 0, 7, 1.0, 2, dens=0.6)
    Jm = dict(head=(380, 600), neck=(380, 790), sha=(230, 850), shb=(530, 850), waista=(260, 1200), waistb=(500, 1200),
              ela=(190, 1100), elb=(570, 1100), wra=(200, 1300), wrb=(560, 1300))
    figure(a, Jm, 1.05, "mint", face=dict(eyes="deadpan", brows="normal", mth="line", look=(5, 0)), legs=False, fists=False, seed=8)
    b = Ink(); focus_lines(b, 600, 1500, 380, n=260, seed=8)
    Jk = dict(head=(600, 1480), neck=(600, 1700), sha=(420, 1760), shb=(780, 1760), waista=(460, 2100), waistb=(740, 2100),
              ela=(380, 1990), elb=(820, 1990), wra=(400, 2200), wrb=(800, 2200))
    figure(b, Jk, 1.2, "kai", face=dict(eyes="normal", brows="angry", mth="shout", sweat_n=1), legs=False, fists=False, seed=9)
    return compose([(a, [(36, 36), (1044, 36), (1044, 900), (36, 960)]), (b, [(36, 990), (1044, 930), (1044, 1884), (36, 1884)])])


def art_power():
    k = Ink(); wash(k, mask(PANEL), 200, 20, 3, grad=30)
    focus_lines(k, 540, 820, 380, n=300, seed=11, wmax=0.018)
    smoke(k, 540, 1000, 430, 520, seed=12, n=26, val=190)
    rubble(k, (40, 1560, 1040, 1880), 30, 3)
    debris(k, (60, 300, 1020, 1600), 34, 9, big=True)
    debris(k, (36, 36, 1044, 1884), 120, 10)
    J = stand_pose(540, 560, 0.78, arms="up")
    figure(k, J, 0.78, "kai", face=dict(eyes="normal", brows="angry", mth="grin"),
           scarf=bez((470, 770), (250, 720), (80, 560), 14), seed=5)
    for i in range(14):
        a = i * 0.45
        stroke(k, [(540 + math.cos(a) * 460, 1100 + math.sin(a) * 640), (540 + math.cos(a) * 520, 1100 + math.sin(a) * 720)], 6)
    return compose([(k, PANEL)])


def art_leap():
    k = Ink(); wash(k, mask(PANEL), 150, 20, 4)
    speed_lines(k, -60, 260, 21, (-200, -200, 1300, 2200), col=255, wmax=6)
    speed_lines(k, -60, 160, 22, (-200, -200, 1300, 2200), col=0, wmax=4)
    smoke(k, 260, 1700, 380, 140, seed=6, val=170)
    debris(k, (36, 1300, 700, 1884), 25, 4, big=True)
    J = dict(head=(600, 620), neck=(580, 820), sha=(420, 880), shb=(720, 860), hipa=(470, 1380), hipb=(640, 1380),
             ela=(320, 1080), elb=(860, 700), wra=(230, 1250), wrb=(930, 480), kna=(420, 1600), knb=(800, 1500),
             ana=(250, 1760), anb=(740, 1720), toea=(-1, 0.3), toeb=(0.2, 1), order=("a", "b"))
    figure(k, J, 0.9, "kai", face=dict(eyes="normal", brows="angry", mth="shout"),
           scarf=bez((520, 790), (260, 860), (60, 1020), 14), seed=6)
    return compose([(k, PANEL)])


def art_cat_land():
    k = Ink(); wash(k, mask(PANEL), 245, 6, 1)
    wash(k, mask([(36, 1300), (1044, 1300), (1044, 1884), (36, 1884)]), 215, 12, 2, grad=20)
    for i in range(6): stroke(k, [(36, 1380 + i * 40), (1044, 1376 + i * 42)], 1.6, both=True)
    foliage2(k, 900, 160, 240, 130, seed=3)
    for x in (840, 930):
        part(k, limb_pts((x, 220), (x + 8, 380), 22, 18), 8, base=70, shade=25, ow=4, seed=x)
        part(k, [(x + 8 + math.cos(a) * 36, 398 + math.sin(a) * 18) for a in np.linspace(0, 2 * math.pi, 16)[:-1]], 6, base=40, ow=4, mid=False)
    for i in range(4): stroke(k, bez((900 - i * 30, 430 + i * 25), (780 - i * 20, 700), (600 - i * 20, 1150 - i * 10)), 4 - i * 0.6, both=True)
    smoke(k, 420, 1420, 160, 50, seed=21, n=8, val=210)
    smoke(k, 680, 1425, 160, 50, seed=22, n=8, val=210)
    cat2(k, 540, 1220, 1.6, "happy", tail=-1, seed=4)
    for x, y, r in ((360, 980, 34), (730, 950, 24), (780, 1120, 30), (300, 1200, 22)): sparkle(k, x, y, r)
    return compose([(k, PANEL)])


def hang_pose(cx, hy, s):
    """ห้อยหัว: ขาเกี่ยวกิ่งด้านบน หัวอยู่ล่าง"""
    u = s
    return dict(head=(cx, hy), head_rot=180, neck=(cx, hy - 185 * u), sha=(cx + 190 * u, hy - 265 * u), shb=(cx - 190 * u, hy - 265 * u),
                waista=(cx + 120 * u, hy - 900 * u), waistb=(cx - 120 * u, hy - 900 * u),
                ela=(cx + 260 * u, hy - 60 * u), elb=(cx - 270 * u, hy - 40 * u), wra=(cx + 220 * u, hy + 180 * u), wrb=(cx - 250 * u, hy + 200 * u),
                hipa=(cx + 110 * u, hy - 900 * u), hipb=(cx - 110 * u, hy - 900 * u), kna=(cx + 90 * u, hy - 1270 * u), knb=(cx - 90 * u, hy - 1270 * u),
                ana=(cx + 10 * u, hy - 1150 * u), anb=(cx - 10 * u, hy - 1160 * u), toea=(0, 1), toeb=(0, 1))


def art_stuck():
    k = Ink(); wash(k, mask(PANEL), 225, 12, 3, grad=-18)
    tree2(k, 140, 1884, 300, 1.4)
    foliage2(k, 260, 270, 330, 170, seed=12)
    branch2(k, bez((170, 620), (600, 590), (1000, 640)), 22)
    foliage2(k, 900, 560, 140, 70, seed=13, n=7)
    J = hang_pose(520, 1270, 0.62)
    figure(k, J, 0.62, "kai", face=dict(eyes="shock", brows="worry", mth="wavy"), seed=7)
    for x, y, a in ((700, 1330, 20), (330, 1250, -20), (720, 1160, 30)): sweat(k, x, y, 1.6, a)
    for i in range(6): stroke(k, [(820 + i * 16, 560), (812 + i * 16, 520)], 2.5, both=True)
    return compose([(k, PANEL)])


def art_punch():
    k = Ink(); wash(k, mask(PANEL), 130, 20, 5, grad=-50)
    branch2(k, [(36, 170), (540, 160), (1044, 150)], 20)
    for x in (480, 600):
        part(k, limb_pts((x, 120), (x - 6, 320), 22, 18), 8, base=60, shade=20, ow=4, seed=x)
        fist2(k, x - 6, 352, 0.7, 0, x)
    for i in range(18):
        x = 100 + i * 52; stroke(k, [(x, 420 + (i % 3) * 30), (x, 800 + (i % 4) * 40)], 2.5, both=True, val=20)
    Jm = dict(head=(330, 1080), neck=(330, 1270), sha=(180, 1330), shb=(480, 1330), waista=(210, 1700), waistb=(450, 1700),
              ela=(140, 1580), elb=(520, 1580), wra=(150, 1800), wrb=(510, 1800))
    figure(k, Jm, 1.05, "mint", face=dict(eyes="deadpan", brows="normal", mth="line", look=(4, -4)), legs=False, fists=False, seed=11)
    cat2(k, 800, 1330, 1.15, "flat", seed=5)
    return compose([(k, PANEL)])


def art_cta():
    k = Ink()
    branch2(k, [(240, 820), (540, 805), (840, 800)], 16)
    J = hang_pose(540, 1280, 0.3)
    figure(k, J, 0.3, "kai", face=dict(eyes="shock", brows="worry", mth="wavy"), seed=7)
    for x, y in ((380, 980), (720, 1000)): sparkle(k, x, y, 26)
    return ImageChops.invert(compose([(k, PANEL)]))


ART = dict(hook=art_hook, title=art_title, alley=art_alley, mint=art_mint_kai, power=art_power, leap=art_leap,
           land=art_cat_land, stuck=art_stuck, punch=art_punch, cta=art_cta)

# ตำแหน่งลูกโป่งคำพูดใหม่ให้เข้ากับเลย์เอาต์ v2 (บท/เสียงเดิม)
REPOS = {
    "title": dict(fx=[(0.05, lambda: sfx("ฮีโร่ประจำซอย", 540, 1380, 150, -4, inv=True, width=940)),
                      (0.35, lambda: bubble("ตอนที่ 1 : ภารกิจแรก", 640, 1520, 46, "box_dark"))]),
    "alley": dict(lines=[("CAT", "เมี้ยว...", lambda: bubble("เมี้ยว...", 880, 250, 44, "wobble", tail=(870, 470))),
                         ("KAI", "แมวติดต้นไม้!", lambda: bubble("แมวติดต้นไม้!!", 560, 900, 56, "shout", tail=(400, 1200))),
                         ("KAI", "นี่แหละ... ภารกิจแรกของฮีโร่!", lambda: bubble("นี่แหละ...\nภารกิจแรกของฮีโร่!", 760, 1130, 44, "round", tail=(470, 1360)))]),
    "power": dict(lines=[("NARR", "พลังในตัวเขา... ลุกโชน!!", lambda: bubble("พลังในตัวเขา... ลุกโชน!!", 540, 250, 48, "box_dark")),
                         ("KAI", "รอก่อนนะ เจ้าเหมียว!", lambda: bubble("รอก่อนนะ\nเจ้าเหมียว!", 260, 470, 48, "shout", tail=(440, 620)))],
                  fx=[(0.15, lambda: sfx("ครืนนน", 140, 1000, 110, 80)), (0.5, lambda: sfx("ครืน!", 960, 1380, 90, -70))]),
    "leap": dict(lines=[("KAI", "ท่าไม้ตาย! กระโดดฮีโร่!!", lambda: bubble("ท่าไม้ตาย!\nกระโดดฮีโร่!!", 330, 330, 56, "shout", tail=(520, 560)))],
                 fx=[(0.1, lambda: sfx("ฟิ้ววว!!", 790, 1250, 130, -25))]),
    "stuck": dict(lines=[("KAI", "เอ่อ... ใครก็ได้ ช่วยด้วย...", lambda: bubble("เอ่อ... ใครก็ได้\nช่วยด้วยยย...", 780, 1460, 44, "wobble", tail=(560, 1330)))]),
    "punch": dict(lines=[("MINT", "ตกลง... ใครช่วยใครเนี่ย?", lambda: bubble("ตกลง...\nใครช่วยใครเนี่ย?", 420, 560, 50, "round", tail=(360, 860))),
                         ("CAT", "เมี้ยว.", lambda: bubble("เมี้ยว.", 860, 1050, 46, "round", tail=(820, 1200)))]),
}

for S in M.SLIDES:
    S["art"] = ART[S["name"]]
    S.update(REPOS.get(S["name"], {}))
M.OUT_NAME, M.PREFIX = "manga_anime_v2_9x16.mp4", "v2_"

if __name__ == "__main__":
    M.main()
