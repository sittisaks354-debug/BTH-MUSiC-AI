#!/usr/bin/env python3
"""มังงะลายเส้นวาดมือ (hand-inked) แบบสไลด์ 9:16 — "คนผ่านทาง ตอนที่ 1"

เครื่องมือวาด: เส้นพู่กันหนา-บางไม่สม่ำเสมอ, แรเงาเส้นขนาน/เส้นไขว้ (hatching), น้ำหมึกเทา (ink wash),
ผมเป็นช่อเส้น, ลายกระดาษ — ตัวละคร/เรื่องเป็นของใหม่ทั้งหมด
    python3 make_manga_ink.py            -> output/manga_ink_9x16.mp4
    PREVIEW=1 python3 make_manga_ink.py  -> build_manga/ink_prev_XX.png
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageChops, ImageFilter
import make_manga as M
from make_manga import Ink, PANEL, focus_lines, speed_lines, bubble, sfx, F, W, H, AW, AH, SR

M.OUT_NAME, M.PREFIX = "manga_ink_9x16.mp4", "ink_"
M.FONT_C = M.FONT_B                     # โทนจริงจัง: ตัวหนังสือในลูกโป่งใช้ฟอนต์ตัวตรง
FS = 4                                  # ความละเอียดแผนที่เงา (1/FS)
def _rng(seed): return np.random.default_rng(abs(int(seed)))
LIGHT = (-0.7, -0.7)                    # ทิศไปหาแสง (บนซ้าย)


# ================================================================ brush engine
def _lf(n, rng, k):
    k = max(1, int(k)); x = rng.standard_normal(n + 2 * k)
    x = np.convolve(x, np.hanning(2 * k + 1), "same")[k:k + n]
    return x / (np.abs(x).max() + 1e-9)


def catmull(pts, n=10):
    P = np.asarray(pts, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2]); return np.array(out)


def closed_spline(pts, n=8):
    P = np.asarray(pts, float); N = len(P); out = []
    for i in range(N):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % N], P[(i + 2) % N]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.array(out)


def stroke_pts(pts, w, taper=(0.2, 0.35), jit=0.8, seed=0, spline=True, minw=0.15):
    """เส้นพู่กัน: สั่นเล็กน้อยแบบมือ + น้ำหนักเส้นเรียวหัวท้าย -> พอลิกอน"""
    rng = _rng(seed)
    C = catmull(pts) if spline and len(pts) > 2 else np.asarray(pts, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; L = d[-1]
    if L < 0.5: return None
    m = int(np.clip(L / 2.5, 4, 700)); s = np.linspace(0, L, m)
    x = np.interp(s, d, C[:, 0]); y = np.interp(s, d, C[:, 1])
    tx, ty = np.gradient(x), np.gradient(y); nn = np.hypot(tx, ty) + 1e-9; nx, ny = -ty / nn, tx / nn
    if jit: off = _lf(m, rng, m / 5) * jit; x = x + nx * off; y = y + ny * off
    u = s / L
    a = np.clip(u / taper[0], 0, 1) if taper[0] > 0 else np.ones(m)
    b = np.clip((1 - u) / taper[1], 0, 1) if taper[1] > 0 else np.ones(m)
    prof = np.sqrt(a * b)
    wid = w * 0.5 * (minw + (1 - minw) * prof) * (0.85 + 0.15 * _lf(m, rng, m / 3))
    return np.vstack([np.c_[x + nx * wid, y + ny * wid], np.c_[x - nx * wid, y - ny * wid][::-1]])


def _poly(d, P, fill, ox=0, oy=0):
    if P is not None and len(P) > 2: d.polygon(list(map(tuple, P * F - (ox, oy))), fill=fill)


def stroke(k, pts, w=3, col=0, **kw): _poly(k.d, stroke_pts(pts, w, **kw), k.c(col))


def outline(k, D, w, seed=0, parts=3):
    """เส้นขอบปิด แบ่งเป็นหลายเส้น (ทับกันเล็กน้อย) ให้ดูเหมือนตัดเส้นด้วยมือ"""
    n = len(D); step = n // parts
    for i in range(parts):
        a, b = i * step, min(n, (i + 1) * step + max(2, n // 30))
        seg = D[a:b] if b <= n else D[a:]
        if i == parts - 1: seg = np.vstack([D[a:], D[: max(2, n // 30)]])
        _poly(k.d, stroke_pts(seg, w, taper=(0.12, 0.12), jit=w * 0.18, seed=seed + i, spline=False, minw=0.35), k.c(0))


def hatch(k, mask, origin, ang, sp=7, w=1.5, seed=0, dash=(30, 110), col=0):
    """แรเงาเส้นขนานแบบมือ (เส้นสั้นต่อกัน หัวท้ายเรียว) ภายในมาสก์"""
    bb = mask.getbbox()
    if not bb: return
    ox, oy = origin; X0, Y0, X1, Y1 = bb
    tmp = Image.new("L", (X1 - X0, Y1 - Y0), 0); d = ImageDraw.Draw(tmp)
    x0, y0, x1, y1 = (ox + X0) / F, (oy + Y0) / F, (ox + X1) / F, (oy + Y1) / F
    rng = _rng(seed); a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a); px, py = -dy, dx
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = math.hypot(x1 - x0, y1 - y0) / 2 + 5
    o = -R + rng.uniform(0, sp)
    while o < R:
        pos = -R + rng.uniform(-dash[1], 0)
        while pos < R:
            L = rng.uniform(*dash); a0, a1 = pos, pos + L
            j0, j1 = rng.normal(0, sp * 0.12), rng.normal(0, sp * 0.15)
            p0 = (cx + dx * a0 + px * (o + j0), cy + dy * a0 + py * (o + j0))
            p1 = (cx + dx * a1 + px * (o + j1), cy + dy * a1 + py * (o + j1))
            _poly(d, stroke_pts([p0, p1], w * rng.uniform(0.7, 1.25), taper=(0.3, 0.45), jit=0.25, seed=int(rng.integers(1e9)), spline=False, minw=0.05),
                  255, ox + X0, oy + Y0)
            pos = a1 + rng.uniform(0, sp * 1.6)
        o += sp * rng.uniform(0.8, 1.2)
    k.img.paste(k.c(col), (ox + X0, oy + Y0, ox + X1, oy + Y1), ImageChops.multiply(tmp, mask.crop(bb)))


def shade(k, m, light=LIGHT, depth=0.8, rim=0.3, base=0.0, hatches=None, wash=0.3, soft=40, seed=0, jitter=0.22):
    """แผนที่เงาจากรูปทรง (ทิศแสง + ขอบ) -> น้ำหมึกเทา + แรเงาเส้น 1-3 ชั้นตามความมืด"""
    bb = m.getbbox()
    if not bb: return
    pad = int(soft * F * 1.6)
    box = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(m.size[0], bb[2] + pad), min(m.size[1], bb[3] + pad))
    mc = m.crop(box); bw, bh = mc.size
    small = mc.resize((max(2, bw // FS), max(2, bh // FS)), Image.BILINEAR)
    a = np.asarray(small, np.float32) / 255; r = soft * F / FS
    b = np.asarray(small.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    rb = np.roll(b, (int(round(light[1] * r * 1.3)), int(round(light[0] * r * 1.3))), (0, 1))
    s = np.clip(base + (1 - rb) * depth + (1 - b) * rim, 0, 1) * a
    rng = _rng(seed)
    nz = np.asarray(Image.fromarray((rng.random(a.shape) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.5)), np.float32) / 255 - 0.5
    S = Image.fromarray((s * 255).astype(np.uint8)).resize((bw, bh), Image.BILINEAR)
    if wash:
        reg = k.img.crop(box) if k.mode == "L" else k.img.getchannel("L").crop(box)
        dark = ImageChops.darker(reg, S.point(lambda v: 255 - int(v * wash)))
        if k.mode == "L": k.img.paste(dark, box)
        else: k.img.paste(Image.merge("LA", (dark, k.img.getchannel("A").crop(box))), box)
    for i, (th, ang, sp, w) in enumerate(hatches or []):
        hm = Image.fromarray((((s + nz * jitter) > th) * (a > 0.5) * 255).astype(np.uint8)).resize((bw, bh), Image.BILINEAR).point(lambda v: 255 if v > 127 else 0)
        hm = ImageChops.multiply(hm, mc)
        hatch(k, hm, box[:2], ang, sp, w, seed=seed * 7 + i)


H2 = [(0.32, 40, 6.5, 1.5), (0.62, -45, 6.5, 1.4)]
H3 = [(0.25, 40, 6, 1.6), (0.5, -40, 6, 1.5), (0.75, 85, 5.5, 1.4)]


def region(k, pts, fill=255, light=LIGHT, depth=0.8, rim=0.3, base=0.0, hatches=H2, wash=0.3, ow=3.5, seed=0,
           smooth=True, soft=40, n=8):
    D = closed_spline(pts, n) if smooth else np.asarray(pts, float)
    m = Image.new("L", k.img.size, 0); ImageDraw.Draw(m).polygon(list(map(tuple, D * F)), fill=255)
    bb = m.getbbox()
    if not bb: return m
    if fill is not None: k.img.paste(k.c(fill), bb, m.crop(bb))
    if fill != 0 and (depth or base or rim) and (hatches or wash):
        shade(k, m, light, depth, rim, base, hatches, wash, soft, seed)
    if ow: outline(k, D, ow, seed)
    return m


def clump(k, root, tip, w, bend=0.15, col=0, seed=0, hl=True):
    """ช่อผม: กว้างที่โคน เรียวแหลมที่ปลาย + ไฮไลต์ขาว"""
    (x0, y0), (x1, y1) = root, tip; L = math.hypot(x1 - x0, y1 - y0) + 1e-9
    px, py = -(y1 - y0) / L, (x1 - x0) / L
    mid = ((x0 + x1) / 2 + px * bend * L, (y0 + y1) / 2 + py * bend * L)
    _poly(k.d, stroke_pts([root, mid, tip], w, taper=(0.04, 0.92), jit=w * 0.04, seed=seed, minw=0.02), k.c(col))
    if hl and col == 0:
        q = lambda t, o: ((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mid[0] + t * t * x1 + px * o, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * mid[1] + t * t * y1 + py * o)
        stroke(k, [q(0.25, -w * 0.12), q(0.45, -w * 0.1), q(0.62, -w * 0.05)], max(1.2, w * 0.06), 255, taper=(0.4, 0.4), seed=seed + 1)


def limb_poly(cl, w0, w1, n=10):
    C = catmull(cl, n); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; u = d / d[-1]
    tx, ty = np.gradient(C[:, 0]), np.gradient(C[:, 1]); nn = np.hypot(tx, ty) + 1e-9; nx, ny = -ty / nn, tx / nn
    wd = (w0 + (w1 - w0) * u) / 2
    return [tuple(p) for p in np.vstack([np.c_[C[:, 0] + nx * wd, C[:, 1] + ny * wd], np.c_[C[:, 0] - nx * wd, C[:, 1] - ny * wd][::-1]])]


def xf(cx, cy, s, rot=0.0):
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda pts: [(cx + (x * c - y * sn) * s, cy + (x * sn + y * c) * s) for x, y in pts]


def jag(cx, cy, rx, ry, n, amp, seed, a0=0):
    rng = _rng(seed)
    return [(cx + math.cos(a0 + 2 * math.pi * i / n) * rx * (1 + rng.uniform(-amp, amp)),
             cy + math.sin(a0 + 2 * math.pi * i / n) * ry * (1 + rng.uniform(-amp, amp))) for i in range(n)]


def specks(k, n, box, seed, rmax=4):
    rng = _rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, r = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(0.8, rmax)
        k.poly(jag(x, y, r, r * rng.uniform(0.5, 1), 5, 0.4, int(rng.integers(1e9))), fill=0)


def cracks(k, x, y, n, L, seed, w=2.2, col=0):
    rng = _rng(seed)
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi); px, py = x, y; pts = [(px, py)]
        for _ in range(rng.integers(3, 7)):
            a += rng.normal(0, 0.6); st = L * rng.uniform(0.1, 0.3); px += math.cos(a) * st; py += math.sin(a) * st; pts.append((px, py))
        stroke(k, pts, w, col, taper=(0.1, 0.8), jit=0.6, seed=int(rng.integers(1e9)), spline=False)


# ================================================================ backgrounds
def smoke(k, cx, cy, rx, ry, seed, base=0.0, wash=0.25, nb=11, ow=3.5, light=(0, -1)):
    rng = _rng(seed); pts = []
    for i in range(nb):
        a0, a1 = 2 * math.pi * i / nb, 2 * math.pi * (i + 1) / nb; bulge = rng.uniform(0.12, 0.32)
        for t in np.linspace(0, 1, 6, endpoint=False):
            a = a0 + (a1 - a0) * t; bb = 1 + bulge * math.sin(math.pi * t)
            pts.append((cx + math.cos(a) * rx * bb, cy + math.sin(a) * ry * bb))
    region(k, pts, light=light, depth=0.75, rim=0.25, base=base, hatches=[(0.38, 30, 7, 1.3), (0.7, -30, 7, 1.2)],
           wash=wash, ow=ow, seed=seed, smooth=False, soft=55)
    for i in range(3):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.3, 0.6)
        x, y = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r
        stroke(k, [(x - 40, y + 10), (x - 10, y - 18), (x + 30, y - 12)], 2.5, taper=(0.3, 0.6), seed=seed + 10 + i)


def buildings(k, ybase, seed, x0=0, x1=1080, hmin=250, hmax=700, base=0.25):
    rng = _rng(seed); x = x0 - 40
    while x < x1:
        w = rng.uniform(110, 220); top = ybase - rng.uniform(hmin, hmax); lean = rng.uniform(-25, 25)
        pts = [(x, ybase)]; nj = int(rng.integers(3, 7))
        for j in range(nj + 1):
            pts.append((x + lean + w * j / nj + rng.uniform(-8, 8), top + rng.uniform(0, 90) * (0 < j < nj)))
        pts.append((x + w, ybase))
        region(k, pts, light=LIGHT, depth=0.5, rim=0.15, base=base, hatches=[(0.3, 90, 6, 1.4), (0.55, 25, 6, 1.3)],
               wash=0.3, ow=3, seed=int(rng.integers(1e6)), smooth=False)
        for wy in np.arange(top + 60, ybase - 40, 52):
            for wx in np.arange(x + 22, x + w - 30, 40):
                r = rng.random()
                if r < 0.55: k.poly([(wx, wy), (wx + 18, wy), (wx + 18, wy + 26), (wx, wy + 26)], fill=0 if r < 0.3 else 90)
        cracks(k, x + w * 0.5, top + 80, 2, 220, int(rng.integers(1e6)), 1.8)
        x += w * rng.uniform(0.75, 1.05)


def rubble(k, n, box, seed, smin=30, smax=110):
    rng = _rng(seed); x0, y0, x1, y1 = box
    gy = [(x0 - 10, y0 + 20)] + [(x, y0 + rng.uniform(-10, 30)) for x in np.linspace(x0, x1, 9)] + [(x1 + 10, y0 + 20), (x1 + 10, 1930), (x0 - 10, 1930)]
    region(k, gy, depth=0.0, rim=0.0, base=0.35, hatches=[(0.3, 8, 9, 1.3), (0.55, -12, 9, 1.2)], wash=0.25, ow=0, seed=seed + 999, smooth=False, soft=20)
    items = sorted([(rng.uniform(y0, y1), rng.uniform(x0, x1)) for _ in range(n)])
    for y, x in items:
        sz = smin + (smax - smin) * (y - y0) / max(1, y1 - y0) * rng.uniform(0.6, 1.2)
        region(k, jag(x, y, sz, sz * rng.uniform(0.45, 0.8), int(rng.integers(5, 8)), 0.35, int(rng.integers(1e6)), rng.uniform(0, 3)),
               depth=0.9, rim=0.3, base=0.12, hatches=[(0.3, 50, 5, 1.3), (0.58, -30, 5, 1.2), (0.82, 90, 5, 1.1)], wash=0.4, ow=2.8, seed=int(rng.integers(1e6)),
               smooth=False, soft=max(8, sz * 0.25))
        if rng.random() < 0.12:
            stroke(k, [(x, y - sz * 0.3), (x + rng.uniform(-60, 60), y - sz - rng.uniform(20, 80))], 3, taper=(0.1, 0.3), seed=int(rng.integers(1e6)))


def ground(k, y, seed):
    rng = _rng(seed)
    for i in range(40):
        yy = y + rng.uniform(0, 1884 - y); xx = rng.uniform(0, 1080); L = rng.uniform(40, 160)
        stroke(k, [(xx, yy), (xx + L, yy + rng.uniform(-6, 6))], 1.8, taper=(0.4, 0.4), seed=i + seed)


# ================================================================ characters (ตัวละครใหม่: "ราม", เด็ก "นิว", อสูรหิน)
FACE = [(-72, -60), (-74, 0), (-70, 45), (-58, 92), (-30, 128), (0, 142), (28, 128), (56, 92), (68, 45), (72, 0), (70, -60), (50, -112), (0, -128), (-50, -112)]


def ram_head(k, cx, cy, s, rot=0.0, expr="stoic", seed=1, light=LIGHT, sil=False):
    X = xf(cx, cy, s, rot); P = lambda x, y: X([(x, y)])[0]; rng = _rng(seed)
    hl = not sil
    for i in range(20):                                     # ผมด้านหลัง
        a = math.radians(rng.uniform(185, 355)); L = rng.uniform(95, 165) * (1.25 if abs(math.cos(a)) > 0.7 else 1)
        root = (math.cos(a) * 40, -50 + math.sin(a) * 55)
        tip = (root[0] + math.cos(a) * L * 0.85, root[1] + math.sin(a) * L * 0.75 + 70 * abs(math.cos(a)))
        clump(k, P(*root), P(*tip), rng.uniform(60, 90) * s, rng.uniform(-0.25, 0.25), 0, seed * 100 + i, hl)
    for sd in (-1, 1):
        for j in range(3):
            clump(k, P(sd * 55, -70), P(sd * (88 + j * 14), 40 + j * 45), (52 - j * 6) * s, sd * 0.12, 0, seed * 50 + j + sd, hl)
    if sil:
        k.poly(X(FACE), fill=0); k.poly(X([(-38, 100), (38, 100), (42, 205), (-42, 205)]), fill=0); return
    region(k, X([(-38, 100), (38, 100), (42, 205), (-42, 205)]), light=light, depth=0.5, base=0.4, hatches=H2, wash=0.35, ow=3.5 * s, seed=seed + 1, soft=25)
    for sd in (-1, 1):
        region(k, X([(sd * 66, -12), (sd * 86, -18), (sd * 92, 20), (sd * 78, 52), (sd * 64, 44)]), light=light, depth=0.6, base=0.1,
               hatches=H2[:1], wash=0.3, ow=3 * s, seed=seed + 3 + sd, soft=12)
        stroke(k, X([(sd * 74, -4), (sd * 84, 16), (sd * 74, 34)]), 2 * s, seed=seed + 5)
    region(k, X(FACE), light=light, depth=0.75, rim=0.22, hatches=[(0.36, 38 + rot, 5.5, 1.25 * s ** 0.5), (0.64, -40 + rot, 5.5, 1.15 * s ** 0.5)],
           wash=0.3, ow=4.2 * s, seed=seed + 7, soft=36 * s)
    band = region(k, X([(-74, -66), (74, -66), (74, -24), (40, -6), (0, -26), (-40, -8), (-74, -22)]), fill=None, ow=0, seed=seed)
    shade(k, ImageChops.multiply(band, _mask(k, X(FACE))), light, 0.2, 0, 0.7, H2[:1], 0.25, 20 * s, seed + 9)
    k.poly(X([(-80, -40), (-86, -95), (-50, -140), (0, -152), (50, -140), (86, -95), (80, -40), (40, -95), (-40, -95)]), fill=0)
    # ใบหน้า
    for sd in (-1, 1):
        ex = sd * 32
        if expr == "closed":
            stroke(k, X([(ex - sd * 24, 12), (ex, 18), (ex + sd * 20, 10)]), 4.5 * s, taper=(0.2, 0.5), seed=seed + 11 + sd)
        else:
            k.poly([tuple(p) for p in closed_spline(X([(ex + sd * 28, 8), (ex + sd * 6, -2), (ex - sd * 22, 4), (ex - sd * 14, 22), (ex + sd * 14, 24)]), 6)], fill=255)
            k.ell(*P(ex + 1, 13), 14 * s, 15 * s, fill=0)
            k.ell(*P(ex + 1, 15), 8 * s, 8 * s, fill=60)
            k.ell(*P(ex + 1, 14), 4.5 * s, 4.5 * s, fill=0)
            k.ell(*P(ex - 4, 8), 4 * s, 4 * s, fill=255)
            k.poly(X([(ex - 32, -12), (ex + 32, -14), (ex + 32, 3 + sd), (ex - 32, 3 - sd)]), fill=255)
            stroke(k, X([(ex + sd * 31, 8), (ex + sd * 8, -1), (ex - sd * 22, 3)]), 6.5 * s, taper=(0.1, 0.3), seed=seed + 13 + sd)
            stroke(k, X([(ex + sd * 29, 8), (ex + sd * 38, 2)]), 3 * s, taper=(0.1, 0.7), seed=seed + 14 + sd)
            stroke(k, X([(ex + sd * 20, 25), (ex - sd * 14, 25)]), 2.2 * s, taper=(0.4, 0.4), seed=seed + 15 + sd)
            for j in range(3): stroke(k, X([(ex - 12 + j * 9, 32), (ex - 15 + j * 9, 38)]), 1.4 * s, seed=seed + 90 + j + sd * 5)
        by = -22 if expr != "angry" else -16
        stroke(k, X([(ex + sd * 34, by + 4), (ex + sd * 6, by - 6), (ex - sd * 22, by + (6 if expr == "angry" else 0))]), 7.5 * s,
               taper=(0.15, 0.6), seed=seed + 17 + sd)
    stroke(k, X([(6, 18), (11, 52), (2, 63)]), 3 * s, taper=(0.3, 0.2), seed=seed + 19)
    stroke(k, X([(-9, 64), (0, 67)]), 2.4 * s, seed=seed + 20)
    if expr == "smile": stroke(k, X([(-20, 90), (0, 96), (22, 86)]), 3.6 * s, taper=(0.3, 0.4), seed=seed + 21)
    elif expr == "angry": stroke(k, X([(-18, 94), (0, 90), (18, 94)]), 4 * s, taper=(0.3, 0.3), seed=seed + 21)
    else: stroke(k, X([(-16, 92), (0, 90), (16, 92)]), 3.4 * s, taper=(0.3, 0.3), seed=seed + 21)
    stroke(k, X([(-6, 105), (7, 104)]), 2 * s, taper=(0.4, 0.4), seed=seed + 22)
    region(k, X([(30, 50), (54, 46), (56, 58), (32, 62)]), depth=0, rim=0, hatches=None, wash=0, ow=2.2 * s, seed=seed + 23, smooth=False)
    stroke(k, X([(36, 50), (42, 62)]), 1.6 * s, seed=seed + 24); stroke(k, X([(46, 48), (50, 60)]), 1.6 * s, seed=seed + 25)
    stroke(k, X([(-60, 30), (-48, 52)]), 2 * s, taper=(0.4, 0.4), seed=seed + 26)
    for j in range(11):                                     # ผมหน้า
        x = -78 + j * 15.5 + rng.uniform(-4, 4)
        root = (x * 0.9, -112 + abs(x) * 0.25); tip = (x + rng.uniform(-22, 18) - 6, rng.uniform(-34, 8))
        clump(k, P(*root), P(*tip), rng.uniform(34, 48) * s, rng.uniform(-0.18, 0.18), 0, seed * 300 + j, True)


def _mask(k, pts):
    m = Image.new("L", k.img.size, 0); ImageDraw.Draw(m).polygon(k.P(pts), fill=255); return m


def scarf_tail(k, X, wind, s, seed, sil=False):
    rng = _rng(seed)
    cl = [(wind * 40, 205), (wind * 200, 170), (wind * 360, 215), (wind * 520, 165), (wind * 660, 200)]
    poly = limb_poly(cl, 95, 70)
    end = poly[len(poly) // 2 - 1], poly[len(poly) // 2]
    tear = [(end[0][0] + wind * rng.uniform(10, 50), end[0][1] + (end[1][1] - end[0][1]) * t) for t in np.linspace(0.15, 0.85, 5)]
    pts = X(poly[: len(poly) // 2] + tear + poly[len(poly) // 2:])
    if sil: k.poly(pts, fill=0); return
    region(k, pts, depth=0.7, rim=0.2, base=0.1, hatches=H2, wash=0.3, ow=3.5 * s, seed=seed, smooth=False, soft=30)
    for i in range(4):
        x = wind * (140 + i * 120)
        stroke(k, X([(x, 185), (x + wind * 30, 205), (x + wind * 10, 230)]), 2.4 * s, taper=(0.3, 0.6), seed=seed + i)


def jacket(k, X, s, seed, full=False, sil=False, wind=1):
    hem = 640 if full else 540
    pts = [(-80, 172), (-190, 215), (-245, 300), (-232, hem)]
    rng = _rng(seed)
    for t in np.linspace(0, 1, 9)[1:-1]: pts.append((-232 + 464 * t, hem + rng.uniform(-10, 34) * full))
    pts += [(232, hem), (245, 300), (190, 215), (80, 172)]
    if sil: k.poly(X(pts), fill=0); return
    region(k, X(pts), depth=0.75, rim=0.3, base=0.12, hatches=H3, wash=0.3, ow=4.2 * s, seed=seed, smooth=False, soft=60)
    for x0 in (-6, 6): stroke(k, X([(x0, 240), (x0 + 3, 420), (x0, hem)]), 2.2 * s, taper=(0.1, 0.1), seed=seed + 2 + x0)
    for y in range(250, int(hem), 22): stroke(k, X([(-9, y), (9, y + 3)]), 1.6 * s, taper=(0.3, 0.3), seed=seed + y)
    for (a, b, c) in (((-180, 250), (-140, 320), (-150, 420)), ((170, 260), (130, 330), (150, 440)), ((-90, 300), (-60, 380), (-80, 470))):
        stroke(k, X([a, b, c]), 3 * s, taper=(0.3, 0.6), seed=seed + int(a[0]))
    for (x, y) in ((-150, 470), (120, 300)):
        k.poly(X(jag(x, y, 22, 12, 7, 0.5, seed + x)), fill=0)
    region(k, X([(-128, 200), (-112, 150), (-40, 168), (0, 176), (40, 168), (112, 150), (128, 200), (60, 216), (-60, 216)]),
           depth=0.7, base=0.25, hatches=H2, wash=0.3, ow=3.5 * s, seed=seed + 5, soft=25)


def scarf_wrap(k, X, s, seed, sil=False):
    pts = [(-92, 148), (-30, 168), (30, 168), (92, 148), (100, 212), (40, 246), (-40, 246), (-100, 212)]
    if sil: k.poly(X(pts), fill=0); return
    region(k, X(pts), depth=0.6, rim=0.25, base=0.1, hatches=H2, wash=0.3, ow=4 * s, seed=seed, soft=25)
    for i in range(3): stroke(k, X([(-80 + i * 60, 180 + i * 4), (-50 + i * 60, 200), (-20 + i * 60, 232)]), 2.4 * s, taper=(0.3, 0.6), seed=seed + i)


def ram_bust(k, cx, cy, s, rot=0.0, expr="stoic", wind=1, seed=3, light=LIGHT):
    X = xf(cx, cy, s, rot)
    jacket(k, X, s, seed + 10)
    ram_head(k, cx, cy, s, rot, expr, seed, light)
    scarf_wrap(k, X, s, seed + 30)


def bandage_fist(k, X, s, seed, sil=False):
    pts = [(-60, -40), (60, -40), (72, 30), (55, 85), (-55, 85), (-72, 30)]
    if sil: k.poly(X(pts), fill=0); return
    region(k, X(pts), depth=0.7, rim=0.25, hatches=H2, wash=0.3, ow=3.8 * s, seed=seed, soft=20)
    for i, y in enumerate((-15, 15, 45)):
        stroke(k, X([(-66, y), (0, y + 10), (68, y - 4)]), 2.2 * s, taper=(0.2, 0.2), seed=seed + i)
    for i in range(3): stroke(k, X([(-30 + i * 30, 60), (-28 + i * 30, 84)]), 2.4 * s, seed=seed + 9 + i)


def ram_full(k, cx, cy, s, sil=False, wind=-1, seed=5):
    """รามทั้งตัว (จุดอ้างอิง = กลางหัว) สูง ~1600*s"""
    X = xf(cx, cy, s)
    scarf_tail(k, X, wind, s, seed + 40, sil)
    legs = [[(-150, 600), (-8, 600), (-36, 960), (-60, 1340), (-150, 1340), (-160, 960)],
            [(8, 600), (150, 600), (170, 960), (165, 1340), (70, 1340), (40, 960)]]
    for i, L in enumerate(legs):
        if sil: k.poly(X(L), fill=0)
        else:
            region(k, X(L), depth=0.8, rim=0.3, base=0.1, hatches=H3, wash=0.3, ow=4 * s, seed=seed + i, smooth=False, soft=40)
            for j in range(3): stroke(k, X([(L[0][0] + 30, 820 + j * 150), (L[0][0] + 70, 800 + j * 150 + 20), (L[1][0] - 20, 825 + j * 150)]), 2.6 * s, taper=(0.3, 0.6), seed=seed + 20 + i * 5 + j)
    for i, (x0, x1) in enumerate(((-165, -45), (55, 175))):
        B = [(x0, 1320), (x1, 1320), (x1 + 10, 1420), (x0 - 22, 1430), (x0 - 14, 1380)]
        if sil: k.poly(X(B), fill=0)
        else: region(k, X(B), depth=0.6, base=0.35, hatches=H2, wash=0.4, ow=4 * s, seed=seed + 30 + i, smooth=False, soft=15)
    for sd in (-1, 1):
        A = finger_poly([(sd * 200, 235), (sd * 250, 420), (sd * 262, 520), (sd * 250, 700)], [130, 110, 104, 88])
        if sil: k.poly(X(A), fill=0)
        else: region(k, X(A), depth=0.85, rim=0.3, base=0.1, hatches=H3, wash=0.3, ow=4 * s, seed=seed + 50 + sd, smooth=False, soft=35)
        bandage_fist(k, xf(*X([(sd * 250, 735)])[0], s), s, seed + 60 + sd, sil)
    jacket(k, X, s, seed + 10, full=True, sil=sil)
    ram_head(k, cx, cy, s, 0, "stoic", seed, LIGHT, sil)
    scarf_wrap(k, X, s, seed + 30, sil)


def kid(k, cx, cy, s, seed=9, expr="cry"):
    X = xf(cx, cy, s); P = lambda x, y: X([(x, y)])[0]; rng = _rng(seed)
    for sd in (-1, 1):
        region(k, X([(sd * 20, 200), (sd * 120, 170), (sd * 150, 260), (sd * 120, 330), (sd * 30, 330)]), depth=0.8, base=0.15, hatches=H2, wash=0.3, ow=4 * s, seed=seed + 80 + sd, soft=25)
        region(k, X([(sd * 40, 320), (sd * 140, 320), (sd * 150, 352), (sd * 30, 356)]), depth=0.5, base=0.45, hatches=H2, wash=0.4, ow=3.6 * s, seed=seed + 85 + sd, soft=10)
    region(k, X([(-80, 80), (80, 80), (105, 220), (60, 250), (-60, 250), (-105, 220)]), depth=0.75, base=0.1, hatches=H2, wash=0.3, ow=4 * s, seed=seed, soft=30)
    for sd in (-1, 1):
        region(k, X(limb_poly([(sd * 95, 120), (sd * 150, 20), (sd * 90, -110)], 60, 48)), depth=0.7, hatches=H2, wash=0.3, ow=3.6 * s, seed=seed + sd, smooth=False, soft=20)
    for i in range(12):
        a = math.radians(rng.uniform(180, 360)); root = (math.cos(a) * 30, -30 + math.sin(a) * 30)
        clump(k, P(*root), P(root[0] + math.cos(a) * 120, root[1] + math.sin(a) * 110 + 20), rng.uniform(40, 60) * s, rng.uniform(-0.2, 0.2), 0, seed * 10 + i)
    region(k, X([(-82, -40), (-84, 20), (-62, 76), (0, 100), (62, 76), (84, 20), (82, -40), (40, -82), (-40, -82)]),
           depth=0.6, rim=0.2, hatches=H2[:1], wash=0.25, ow=4 * s, seed=seed + 4, soft=30 * s)
    for sd in (-1, 1):
        ex = sd * 32
        k.ell(*P(ex, 14), 19 * s, 23 * s, fill=0)
        k.ell(*P(ex - 5, 6), 6.5 * s, 6.5 * s, fill=255); k.ell(*P(ex + 6, 24), 3 * s, 3 * s, fill=255)
        stroke(k, X([(ex + sd * 24, 0), (ex, -12), (ex - sd * 20, -4)]), 4.5 * s, taper=(0.2, 0.3), seed=seed + 30 + sd)
        stroke(k, X([(ex + sd * 22, -34), (ex - sd * 18, -44)]), 4 * s, taper=(0.2, 0.5), seed=seed + 32 + sd)
        for j in range(2): stroke(k, X([(ex + sd * 6 + j * 8, 38), (ex + sd * 8 + j * 8, 78)]), 2 * s, taper=(0.3, 0.6), seed=seed + 40 + j + sd)
    stroke(k, X([(-16, 70), (-6, 64), (4, 70), (14, 64)]), 3 * s, taper=(0.2, 0.2), seed=seed + 50)
    for j in range(5): stroke(k, X([(-60 + j * 10, 46), (-66 + j * 10, 58)]), 1.6 * s, seed=seed + 60 + j)
    for sd in (-1, 1):
        region(k, X([(sd * 70, -130), (sd * 110, -135), (sd * 120, -95), (sd * 80, -88)]), depth=0.5, hatches=H2[:1], wash=0.2, ow=3.4 * s, seed=seed + 70 + sd, soft=12)


def mon_head(k, cx, cy, s, state="roar", seed=21):
    X = xf(cx, cy, s); P = lambda x, y: X([(x, y)])[0]; rng = _rng(seed)
    for sd in (-1, 1):
        horn = stroke_pts(X([(sd * 170, -170), (sd * 300, -330), (sd * 230, -500)]), 120 * s, taper=(0.0, 0.95), jit=3, seed=seed + sd, minw=0.03)
        region(k, [tuple(p) for p in horn], depth=0.9, rim=0.3, base=0.15, hatches=H3, wash=0.4, ow=4 * s, seed=seed + 2 + sd, smooth=False, soft=30)
        for j in range(4): stroke(k, X([(sd * (180 + j * 28), -200 - j * 55), (sd * (225 + j * 26), -215 - j * 55)]), 2.4 * s, seed=seed + 10 + j)
    skull = jag(0, -10, 340, 285, 26, 0.07, seed)
    region(k, X(skull), depth=1.0, rim=0.35, base=0.22, hatches=H3, wash=0.5, ow=5 * s, seed=seed + 5, smooth=False, soft=80 * s)
    for i in range(7): cracks(k, *P(rng.uniform(-260, 260), rng.uniform(-220, 180)), 2, 140 * s, seed + 30 + i, 2.6 * s)
    region(k, X([(-140, -150), (40, -190), (230, -205), (280, -120), (160, -100), (20, -95), (-120, -95)]), depth=0.9, base=0.5, hatches=H3, wash=0.5, ow=4 * s, seed=seed + 6, soft=30)
    ex, ey = 60, -20
    k.poly(X(jag(ex, ey, 132, 100, 18, 0.06, seed + 7)), fill=0)
    region(k, X(jag(ex, ey, 110, 80, 20, 0.03, seed + 8)), depth=0.5, rim=0.3, hatches=H2[:1], wash=0.2, ow=3 * s, seed=seed + 9, soft=25)
    if state == "out":
        stroke(k, X([(ex - 80, ey), (ex - 20, ey + 10), (ex + 70, ey - 6)]), 6 * s, taper=(0.2, 0.2), seed=seed + 12)
        for j in range(3): k.ell(*P(ex - 40 + j * 40, ey + 34), 6 * s, 6 * s, fill=0)
    else:
        for i in range(14):
            a = rng.uniform(0, 2 * math.pi)
            cracks(k, *P(ex + math.cos(a) * 100, ey + math.sin(a) * 72), 1, 50 * s, seed + 100 + i, 1.4 * s)
        k.ell(*P(ex, ey), 56 * s, 56 * s, fill=255, outline=0, width=4 * s)
        for i in range(36):
            a = i * 2 * math.pi / 36
            stroke(k, [P(ex + math.cos(a) * 20, ey + math.sin(a) * 20), P(ex + math.cos(a) * 54, ey + math.sin(a) * 54)], 1.8 * s, taper=(0.3, 0.3), seed=seed + 200 + i, spline=False)
        k.ell(*P(ex, ey), 56 * s, 56 * s, outline=0, width=9 * s)
        k.poly(X([(ex, ey - 54), (ex + 15, ey), (ex, ey + 54), (ex - 15, ey)]), fill=0)
        k.ell(*P(ex - 22, ey - 22), 11 * s, 8 * s, fill=255)
    mouth = [(-250, 100), (-100, 70), (150, 66), (260, 140), (200, 262), (-140, 278), (-275, 185)]
    if state == "out": mouth = [(-200, 150), (180, 140), (200, 210), (-190, 225)]
    k.poly([tuple(p) for p in closed_spline(X(mouth), 8)], fill=0)
    if state != "out":
        region(k, X([(-120, 220), (100, 210), (150, 265), (-140, 275)]), fill=110, depth=0, rim=0, hatches=None, wash=0, ow=0, seed=seed + 13)
        top = catmull(X(mouth[:4]), 12); bot = catmull(X(mouth[4:] + [mouth[0]]), 12)
        for T, sgn in ((top, 1), (bot, -1)):
            for i in range(2, len(T) - 2, 3):
                x, y = T[i]; h = rng.uniform(50, 90) * s
                region(k, [(x - 18 * s, y), (x + 18 * s, y), (x + rng.uniform(-6, 6) * s, y + sgn * h)], depth=0.4, base=0.05, hatches=H2[:1],
                       wash=0.2, ow=2.6 * s, seed=seed + 300 + i, smooth=False, soft=6)
    for sd in (-1, 1): k.poly(X(jag(sd * 70 - 30, 20, 14, 26, 7, 0.3, seed + sd)), fill=0)


def finger_poly(pts, widths, n=8):
    """นิ้ว/แขนที่มีข้อ: ความกว้างต่างกันในแต่ละจุดควบคุม (ข้อนิ้วโป่ง)"""
    C = catmull(pts, n); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; u = d / d[-1]
    ku = np.linspace(0, 1, len(widths)); wd = np.interp(u, ku, widths) / 2
    tx, ty = np.gradient(C[:, 0]), np.gradient(C[:, 1]); nn = np.hypot(tx, ty) + 1e-9; nx, ny = -ty / nn, tx / nn
    return [tuple(p) for p in np.vstack([np.c_[C[:, 0] + nx * wd, C[:, 1] + ny * wd], np.c_[C[:, 0] - nx * wd, C[:, 1] - ny * wd][::-1]])]


def claw(k, cx, cy, s, rot=0.0, seed=31, dark=0.2):
    """มืออสูร: แขนต่อฝ่ามือ นิ้วงอ 3 ข้อ + เล็บดำ"""
    X = xf(cx, cy, s, rot); rng = _rng(seed)
    arm = finger_poly([(640, -820), (420, -520), (190, -230), (60, -60)], [330, 300, 250, 300])
    region(k, X(arm), depth=0.9, rim=0.3, base=dark, hatches=H3, wash=0.45, ow=5 * s, seed=seed, smooth=False, soft=70)
    region(k, X([(-120, -150), (20, -190), (130, -110), (120, 40), (40, 100), (-70, 70), (-140, -10)]), depth=0.9, rim=0.3, base=dark,
           hatches=H3, wash=0.45, ow=5 * s, seed=seed + 6, soft=50)
    fingers = [[(-110, -110), (-250, -150), (-370, -90), (-430, 20)],
               [(-120, -20), (-270, 10), (-360, 120), (-370, 250)],
               [(-60, 60), (-150, 170), (-190, 300), (-160, 420)],
               [(30, 90), (40, 220), (10, 340), (-40, 430)]]
    for i, cl in enumerate(fingers):
        region(k, X(finger_poly(cl, [110, 84, 92, 70, 78, 52])), depth=0.9, rim=0.3, base=dark, hatches=H3, wash=0.45, ow=4.5 * s,
               seed=seed + 10 + i, smooth=False, soft=25)
        for j in (1, 2):
            x, y = cl[j]; stroke(k, X([(x - 22, y - 8), (x, y + 6), (x + 22, y - 4)]), 2.6 * s, taper=(0.3, 0.3), seed=seed + 40 + i * 3 + j)
        (bx, by), (cx2, cy2) = cl[-2], cl[-1]; dx, dy = cx2 - bx, cy2 - by; L = math.hypot(dx, dy)
        tip = (cx2 + dx / L * 150 + dy / L * 40, cy2 + dy / L * 150 - dx / L * 40)
        _poly(k.d, stroke_pts(X([(cx2 - dx / L * 10, cy2 - dy / L * 10), ((cx2 + tip[0]) / 2 + dy / L * 18, (cy2 + tip[1]) / 2 - dx / L * 18), tip]), 62 * s,
                              taper=(0.0, 0.95), jit=1, seed=seed + 20 + i, minw=0.02), k.c(0))
        stroke(k, X([(cx2 + dx / L * 30, cy2 + dy / L * 30), (cx2 + dx / L * 90 + dy / L * 14, cy2 + dy / L * 90 - dx / L * 14)]), 3.5 * s, 255, taper=(0.3, 0.6), seed=seed + 30 + i)
    thumb = [(90, -40), (200, 30), (230, 150), (190, 250)]
    region(k, X(finger_poly(thumb, [140, 110, 96, 70])), depth=0.9, rim=0.3, base=dark, hatches=H3, wash=0.45, ow=4.5 * s, seed=seed + 60, smooth=False, soft=25)
    _poly(k.d, stroke_pts(X([(190, 250), (180, 330), (130, 380)]), 58 * s, taper=(0.0, 0.95), jit=1, seed=seed + 61, minw=0.02), k.c(0))
    for i in range(6): cracks(k, *X([(rng.uniform(-100, 400), rng.uniform(-600, 0))])[0], 2, 120 * s, seed + 50 + i, 2.4 * s)
    for i in range(5): stroke(k, X([(-60 + i * 40, -150 + i * 10), (-20 + i * 40, -60 + i * 12)]), 2 * s, taper=(0.3, 0.6), seed=seed + 70 + i)


def fist_big(k, cx, cy, s, seed=41):
    """กำปั้นพุ่งเข้ากล้อง (มุมหน้าตรง): ข้อนิ้ว 4 + นิ้วงอ 4 + นิ้วโป้งพาด + ผ้าพันมือ"""
    X = xf(cx, cy, s)
    region(k, X(finger_poly([(-40, -60), (-260, -380), (-470, -700)], [400, 330, 240])), depth=0.9, rim=0.3, base=0.15, hatches=H3,
           wash=0.35, ow=5 * s, seed=seed, smooth=False, soft=70)
    for i in range(4):
        y = -330 - i * 90
        stroke(k, X([(-300 - i * 50 + 40, y + 120), (-200 - i * 50 + 40, y + 60), (-150 - i * 50 + 40, y + 90)]), 2.6 * s, taper=(0.3, 0.5), seed=seed + 60 + i)
    region(k, X([(-250, -150), (-150, -230), (0, -250), (150, -232), (250, -160), (262, -40), (-262, -30)]), depth=0.7, rim=0.3,
           hatches=H2, wash=0.3, ow=5 * s, seed=seed + 1, soft=50)
    for j in range(3):
        y0 = -210 + j * 50
        stroke(k, X([(-235, y0 + 40), (0, y0 + 10), (240, y0 + 30)]), 2.2 * s, taper=(0.2, 0.2), seed=seed + 70 + j)
    xs = [(-250, -128), (-125, -5), (0, 125), (128, 252)]
    for i, (x0, x1) in enumerate(xs):
        top = -60 - (10 if i in (1, 2) else 0); bot = 150 - abs(i - 1.5) * 26
        fp = [(x0 + 6, top), ((x0 + x1) / 2, top - 30), (x1 - 6, top), (x1, (top + bot) / 2), (x1 - 12, bot), ((x0 + x1) / 2, bot + 18), (x0 + 12, bot), (x0, (top + bot) / 2)]
        region(k, X(fp), depth=0.75, rim=0.35, hatches=H2, wash=0.3, ow=4.6 * s, seed=seed + 10 + i, soft=30)
        stroke(k, X([(x0 + 22, top + 40), ((x0 + x1) / 2, top + 30), (x1 - 22, top + 40)]), 2.4 * s, taper=(0.3, 0.3), seed=seed + 20 + i)
        stroke(k, X([((x0 + x1) / 2 - 18, bot - 14), ((x0 + x1) / 2 + 16, bot - 10)]), 2 * s, taper=(0.3, 0.3), seed=seed + 30 + i)
    region(k, X([(-280, 60), (-150, 70), (-10, 110), (40, 160), (10, 210), (-160, 225), (-270, 170)]), depth=0.7, rim=0.35,
           hatches=H2, wash=0.3, ow=5 * s, seed=seed + 40, soft=40)
    stroke(k, X([(-60, 140), (-20, 150), (10, 175)]), 2.4 * s, taper=(0.3, 0.3), seed=seed + 41)
    region(k, X([(-10, 120), (40, 140), (45, 185), (5, 190)]), fill=255, depth=0.2, hatches=None, wash=0.1, ow=2.4 * s, seed=seed + 42, soft=8)


def burst(k, cx, cy, r, seed, n=28, col=255):
    rng = _rng(seed); pts = []
    for i in range(n * 2):
        a = i * math.pi / n; rr = r * (rng.uniform(1.0, 1.6) if i % 2 == 0 else rng.uniform(0.45, 0.6))
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    k.poly(pts, fill=col); outline(k, np.array(pts), 4, seed, parts=4)


def paper(img, seed=3):
    rng = _rng(seed); w, h = img.size
    n = Image.fromarray((rng.random((h // 3, w // 3)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).resize((w, h), Image.BILINEAR)
    fib = np.asarray(n, np.float32) / 255
    a = np.asarray(img, np.float32)
    a = a * (0.955 + 0.045 * fib)
    yy, xx = np.mgrid[0:h, 0:w]; v = 1 - 0.07 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    return Image.fromarray(np.clip(a * v, 0, 255).astype(np.uint8))


def page(panels, bg=255): return paper(M.page(panels, bg))


# ================================================================ slides art
def art_ruins():
    k = Ink()
    for i, (x, y, rx, ry) in enumerate(((260, 300, 330, 190), (800, 230, 300, 170), (560, 560, 420, 160), (150, 700, 240, 120), (930, 640, 220, 130))):
        smoke(k, x, y, rx, ry, 100 + i, base=0.05 * i)
    specks(k, 160, (36, 100, 1044, 900), 4, 5)
    buildings(k, 1230, 7, hmin=200, hmax=560, base=0.3)
    smoke(k, 540, 1230, 520, 90, 120, base=0.0, wash=0.15)
    rubble(k, 26, (36, 1280, 1044, 1900), 8, 40, 170)
    specks(k, 90, (36, 900, 1044, 1880), 5, 3)
    return page([(k, PANEL)])


def art_monster():
    k = Ink(); focus_lines(k, 560, 960, 560, n=260, seed=12, wmax=0.012)
    smoke(k, 200, 1650, 300, 160, 140); smoke(k, 900, 1700, 280, 150, 141)
    mon_head(k, 560, 960, 1.28, "roar")
    specks(k, 120, (36, 36, 1044, 1884), 6, 5)
    return page([(k, PANEL)])


def art_kid():
    k = Ink()
    buildings(k, 1150, 17, hmin=200, hmax=520, base=0.35)
    smoke(k, 600, 1120, 560, 100, 150, wash=0.15)
    claw(k, 800, 420, 0.92, rot=8, seed=33, dark=0.45)
    rubble(k, 16, (36, 1250, 1044, 1900), 18, 40, 150)
    kid(k, 470, 1330, 1.25)
    for x, y in ((300, 1220), (650, 1230)): k.line([(x, y), (x + 20, y - 60)], 0, 3)
    specks(k, 80, (36, 600, 1044, 1880), 19, 3)
    return page([(k, PANEL)])


def art_arrival():
    k = Ink()
    rng = _rng(3)
    for i in range(70):
        a = rng.uniform(-math.pi, 0); L = rng.uniform(500, 1400)
        stroke(k, [(540, 900), (540 + math.cos(a) * L, 900 + math.sin(a) * L)], rng.uniform(1, 3), taper=(0.6, 0.2), seed=i)
    for i, (x, y, rx, ry) in enumerate(((180, 1100, 260, 160), (900, 1080, 260, 170), (140, 1480, 280, 160), (940, 1460, 260, 160), (540, 1660, 520, 170))):
        smoke(k, x, y, rx, ry, 160 + i, wash=0.2)
    ram_full(k, 540, 860, 0.42, sil=True, wind=-1)
    rubble(k, 14, (36, 1680, 1044, 1900), 28, 50, 140)
    specks(k, 140, (36, 300, 1044, 1880), 29, 4)
    return page([(k, PANEL)])


def art_face():
    k = Ink()
    M.tone(k, PANEL, sp=8, r0=0.4, r1=2.2)
    speed_lines(k, 0, 90, 41, (0, 100, 1080, 1800), col=255, wmax=6)
    ram_bust(k, 540, 900, 1.9, rot=-3, expr="angry", wind=-1)
    specks(k, 60, (36, 36, 1044, 600), 42, 4)
    return page([(k, PANEL)])


def art_lunge():
    k = Ink()
    speed_lines(k, 125, 260, 51, (-300, -300, 1400, 2200), wmax=4)
    claw(k, 560, 1000, 1.35, rot=-8, seed=35, dark=0.25)
    specks(k, 140, (36, 36, 1044, 1884), 52, 5)
    return page([(k, PANEL)])


def art_punch():
    k = Ink(); focus_lines(k, 560, 980, 380, n=320, seed=61, wmax=0.02)
    burst(k, 560, 980, 520, 62)
    fist_big(k, 600, 1020, 1.45)
    specks(k, 200, (36, 36, 1044, 1884), 63, 6)
    return page([(k, PANEL)])


def art_after():
    a = Ink()
    smoke(a, 200, 300, 260, 160, 170)
    mon_head(a, 200, 650, 0.48, "out", seed=24)
    rubble(a, 12, (36, 650, 380, 920), 71, 30, 80)
    b = Ink()
    smoke(b, 200, 1100, 260, 110, 171, wash=0.15)
    rubble(b, 10, (36, 1500, 380, 1884), 72, 30, 90)
    kid(b, 200, 1500, 0.72, seed=12)
    c = Ink()
    for i, (x, y, rx, ry) in enumerate(((560, 200, 380, 200), (900, 520, 260, 180), (560, 1700, 420, 180))):
        smoke(c, x, y, rx, ry, 180 + i, wash=0.2)
    ram_bust(c, 720, 640, 1.25, rot=-2, expr="stoic", wind=-1, seed=4)
    smoke(c, 560, 1330, 330, 150, 185, wash=0.2); smoke(c, 900, 1360, 300, 160, 186, wash=0.2)
    rubble(c, 14, (390, 1520, 1044, 1900), 74, 40, 120)
    specks(c, 120, (380, 36, 1044, 1884), 73, 4)
    return page([(a, [(36, 36), (360, 36), (360, 900), (36, 940)]), (b, [(36, 970), (360, 930), (360, 1884), (36, 1884)]),
                 (c, [(390, 36), (1044, 36), (1044, 1884), (390, 1884)])])


def art_smile():
    k = Ink()
    M.tone(k, [(36, 36), (1044, 36), (1044, 1884), (36, 1884)], sp=8, r0=2.3, r1=0.2)
    for i in range(16): stroke(k, [(36, 260 + i * 32), (1044, 250 + i * 32)], 1.4, 255, taper=(0.2, 0.2), seed=i)
    ram_bust(k, 520, 930, 1.75, rot=6, expr="smile", wind=1, seed=8, light=(0.7, -0.7))
    return page([(k, PANEL)])


def art_cta():
    k = Ink()
    M.tone(k, PANEL, sp=8, r0=1.4, r1=2.6)
    for i, (x, y, rx, ry) in enumerate(((200, 1250, 260, 120), (880, 1240, 240, 120))):
        smoke(k, x, y, rx, ry, 190 + i, wash=0.15)
    ram_full(k, 540, 1000, 0.3, sil=True, wind=1)
    rubble(k, 12, (36, 1500, 1044, 1900), 91, 40, 130)
    return page([(k, PANEL)])


# ================================================================ script
SLIDES = [
    dict(name="ruins", art=art_ruins, cam=(1.1, 1.0, (540, 700), (540, 1100)), trans="cut", sfx=[(0.0, "wind"), (0.0, "sting")],
         lines=[("NARR", "เมืองนี้... เหลือเพียงซากปรักหักพัง", lambda: bubble("เมืองนี้...\nเหลือเพียงซากปรักหักพัง", 540, 250, 48, "box_dark"))]),
    dict(name="monster", art=art_monster, cam=(1.0, 1.12, (560, 960), (600, 930)), trans="flash", shake=(0.0, 3.0, 7),
         sfx=[(0.0, "roar"), (0.0, "impact")],
         fx=[(0.15, lambda: sfx("กร๊าววว!!", 290, 1480, 130, 14))],
         lines=[("MON", "มนุษย์ตัวจ้อย! ใครจะหยุดข้าได้!", lambda: bubble("มนุษย์ตัวจ้อย!!\nใครจะหยุดข้าได้!!", 520, 270, 50, "shout", tail=(560, 520)))]),
    dict(name="kid", art=art_kid, cam=(1.0, 1.08, (560, 800), (480, 1250)), trans="push", sfx=[(0.0, "swish")],
         lines=[("KID", "ช่วยด้วย...!", lambda: bubble("ช่วยด้วย...!", 300, 930, 50, "wobble", tail=(420, 1170)))]),
    dict(name="arrival", art=art_arrival, cam=(1.12, 1.0, (540, 1050), (540, 980)), trans="push",
         sfx=[(0.0, "wind"), (0.35, "step"), (0.95, "step"), (1.55, "step")],
         fx=[(0.35, lambda: sfx("ตึก...", 260, 1480, 70, -8)), (0.95, lambda: sfx("ตึก...", 820, 1500, 70, 8))],
         lines=[("NARR", "แล้ว... เขาก็มา", lambda: bubble("แล้ว... เขาก็มา", 540, 260, 50, "box_dark"))]),
    dict(name="face", art=art_face, cam=(1.0, 1.1, (540, 900), (540, 960)), trans="flash", sfx=[(0.0, "sting2")],
         lines=[("RAM", "เสียงดังไปหน่อยนะ", lambda: bubble("เสียงดัง\nไปหน่อยนะ", 840, 330, 50, "round", tail=(760, 560)))]),
    dict(name="lunge", art=art_lunge, cam=(1.14, 1.0, (700, 700), (540, 1000)), trans="flash", shake=(0.0, 0.6, 12),
         sfx=[(0.0, "whoosh"), (0.05, "roar")],
         fx=[(0.1, lambda: sfx("ฟุ่บ!!", 260, 1480, 140, -16))],
         lines=[("MON", "ตายซะ!!", lambda: bubble("ตายซะ!!!", 300, 300, 64, "shout", tail=(520, 520)))]),
    dict(name="punch", art=art_punch, cam=(1.2, 1.0, (580, 1000), (560, 980)), trans="flash", shake=(0.0, 1.0, 22),
         sfx=[(0.0, "boom")],
         fx=[(0.05, lambda: sfx("ตูม!!!", 540, 1500, 190, -6))], lines=[]),
    dict(name="after", art=art_after, cam=(1.0, 1.06, (540, 960), (640, 900)), trans="flash", sfx=[(0.0, "thud"), (0.2, "wind")],
         fx=[(0.0, lambda: sfx("ครืน...", 200, 830, 56, -10))],
         lines=[("KID", "พี่... เป็นใครครับ?", lambda: bubble("พี่...\nเป็นใครครับ?", 250, 1180, 42, "round", tail=(200, 1360)))]),
    dict(name="smile", art=art_smile, cam=(1.06, 1.0, (540, 950), (540, 900)), trans="push", sfx=[(0.0, "swish")],
         lines=[("RAM", "แค่คนผ่านทางน่ะ", lambda: bubble("แค่...\nคนผ่านทางน่ะ", 300, 330, 52, "round", tail=(400, 560)))]),
    dict(name="cta", art=art_cta, cam=(1.0, 1.08, (540, 960), (540, 1000)), trans="flash", sfx=[(0.0, "sting")],
         fx=[(0.0, lambda: sfx("ตอนต่อไป...", 540, 330, 100, 0))],
         lines=[("NARR", "เขาคือใครกันแน่? ติดตามตอนต่อไป", lambda: bubble("เขาคือใครกันแน่?", 540, 560, 60, "box_dark")),
                ("NARR", "กดติดตามไว้เลย!", lambda: bubble("กดติดตาม! ตอนต่อไปมาแน่", 540, 1440, 48, "box_light"))]),
]

M.VOICE.update({
    "NARR": (0.80, M.SPEED, "shifted"),
    "RAM": (0.78, M.SPEED, "shifted"),
    "MON": (0.58, 1.35, "shifted", "aecho=0.8:0.7:60|110:0.35|0.25,acrusher=bits=10:mix=0.25,volume=1.4"),
    "KID": (1.28, M.SPEED, "preserved"),
})

_SFX0 = M.SFX
def SFX2(name):
    rng = _rng(11)
    if name == "roar":
        n = int(1.6 * SR); t = np.arange(n) / SR
        saw = 2 * ((t * (70 + 15 * np.sin(2 * np.pi * 3 * t))) % 1) - 1
        x = M.lp(rng.standard_normal(n), 14) * 3 + saw * (0.6 + 0.4 * np.sin(2 * np.pi * 17 * t))
        return 0.45 * np.tanh(2 * x) * np.minimum(1, t / 0.15) * np.exp(-np.maximum(0, t - 0.9) * 4)
    if name == "step":
        n = int(0.35 * SR); t = np.arange(n) / SR
        return 0.5 * np.sin(2 * np.pi * (60 + 40 * np.exp(-t * 30)) * t) * M.env(n, 0.002, 0.07) + 0.08 * M.lp(rng.standard_normal(n), 4) * M.env(n, 0.001, 0.03)
    if name == "boom":
        n = int(2.2 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (38 + 80 * np.exp(-t * 10)) * t) * M.env(n, 0.002, 0.6) + M.lp(rng.standard_normal(n), 8) * 1.5 * M.env(n, 0.001, 0.5)
        return 0.9 * np.tanh(2.2 * x)
    if name == "wind":
        n = int(3.0 * SR); t = np.arange(n) / SR
        x = M.lp(rng.standard_normal(n), 30) * 8 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t))
        return 0.1 * x * np.sin(np.pi * t / t[-1])
    return _SFX0(name)
M.SFX = SFX2


def music_dark(dur):
    """ดนตรีประกอบมืดๆ: โดรนต่ำ + กลองไทโกะ + เปียโนไมเนอร์ (สังเคราะห์เอง)"""
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    out += 0.05 * (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.4 * t) + 0.3 * np.sin(2 * np.pi * 110 * t * 1.003)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.1 * t))
    beat = 60 / 84
    for i in range(int(dur / beat)):
        s0 = int(i * beat * SR); m = int(0.5 * SR); tt = np.arange(m) / SR
        amp = 0.28 if i % 4 == 0 else (0.14 if i % 2 == 0 else 0.0)
        if amp:
            h = amp * np.sin(2 * np.pi * (52 + 70 * np.exp(-tt * 25)) * tt) * M.env(m, 0.002, 0.18)
            out[s0:s0 + m] += h[: n - s0]
    mel = [220.0, 261.6, 246.9, 196.0, 220.0, 329.6, 293.7, 261.6]
    for i, fq in enumerate(mel * 6):
        s0 = int(i * beat * 2 * SR)
        if s0 >= n: break
        m = int(1.6 * SR); tt = np.arange(m) / SR
        p = 0.05 * (np.sin(2 * np.pi * fq * tt) + 0.3 * np.sin(4 * np.pi * fq * tt)) * M.env(m, 0.004, 0.5)
        out[s0:s0 + m] += p[: n - s0]
    return out
M.music = music_dark
M.SLIDES = SLIDES

if __name__ == "__main__":
    M.main()
