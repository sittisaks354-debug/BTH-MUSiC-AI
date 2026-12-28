#!/usr/bin/env python3
"""มังงะขาวดำแบบสไลด์ 9:16 — "ฮีโร่ประจำซอย ตอนที่ 1"  (ฟรีทั้งหมด: Pillow + numpy + ffmpeg + Google TTS)

    python3 make_manga.py            -> output/manga_slide_9x16.mp4
    PREVIEW=1 python3 make_manga.py  -> build_manga/prev_XX.png (หนึ่งภาพต่อสไลด์)
ทีมงาน (ดูสกิล .claude/skills/manga-bw-slide): นักเขียน / ผู้กำกับ / นักพากย์ / คนคิดไอเดีย
"""
import os, sys, math, hashlib, subprocess, urllib.parse, urllib.request, time, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_manga"); OUT = os.path.join(HERE, "output")
os.makedirs(BUILD, exist_ok=True); os.makedirs(OUT, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
F = 2.3                       # supersampling ของภาพวาด
AK = 1.15                     # ความละเอียดภาพ/หน้าจอ (เผื่อซูม Ken Burns)
AW, AH = int(W * AK), int(H * AK)
SPEED = 1.0                   # ความเร็วเสียงพากย์ (ปกติ)
CUT = 1.5                     # ความเร็ววิดีโอ: ตัดภาพทุก 1.5 วินาที (None = ไม่บังคับ)
LEAD, GAP, TAIL, TR = 0.28, 0.12, 0.50, 0.22
OUT_NAME, PREFIX = "manga_slide_9x16.mp4", ""
FONT_B = "/usr/share/fonts/truetype/tlwg/Waree-Bold.ttf"      # ไทย+ละติน (มี ! ? ... ตัวเลข)
FONT_C = "/usr/share/fonts/truetype/tlwg/Purisa-Bold.ttf"     # ลายมือการ์ตูน สำหรับลูกโป่งคำพูด

_fc = {}
def font(path, size):
    k = (path, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(path, int(size), layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]


# ================================================================ ink primitives (design space 1080x1920)
class Ink:
    def __init__(s, bg=255, alpha=False):
        s.f = F; s.mode = "LA" if alpha else "L"
        s.img = Image.new(s.mode, (int(W * F), int(H * F)), (bg, 0) if alpha else bg)
        s.d = ImageDraw.Draw(s.img)
    def c(s, v): return None if v is None else ((v, 255) if s.mode == "LA" else v)
    def P(s, pts): return [(x * s.f, y * s.f) for x, y in pts]
    def poly(s, pts, fill=None, outline=None, width=0):
        if fill is not None: s.d.polygon(s.P(pts), fill=s.c(fill))
        if outline is not None and width: s.line(list(pts) + [pts[0], pts[1]], outline, width, caps=False)
    def line(s, pts, fill=0, width=4, caps=True):
        w = max(1, int(width * s.f))
        s.d.line(s.P(pts), fill=s.c(fill), width=w, joint="curve")
        if caps:
            r = w / 2
            for x, y in (pts[0], pts[-1]): s.d.ellipse([x * s.f - r, y * s.f - r, x * s.f + r, y * s.f + r], fill=s.c(fill))
    def ell(s, cx, cy, rx, ry, fill=None, outline=None, width=0):
        b = [(cx - rx) * s.f, (cy - ry) * s.f, (cx + rx) * s.f, (cy + ry) * s.f]
        s.d.ellipse(b, fill=s.c(fill), outline=s.c(outline), width=max(1, int(width * s.f)) if outline is not None else 0)
    def rr(s, x0, y0, x1, y1, r, fill=None, outline=None, width=0):
        s.d.rounded_rectangle([x0 * s.f, y0 * s.f, x1 * s.f, y1 * s.f], r * s.f, fill=s.c(fill),
                              outline=s.c(outline), width=max(1, int(width * s.f)) if outline is not None else 0)
    def paste_layer(s, lay, angle=0.0, center=(540, 960), dx=0, dy=0):
        im = lay.img
        if angle: im = im.rotate(angle, Image.BICUBIC, center=(center[0] * F, center[1] * F))
        if dx or dy: im = im.transform(im.size, Image.AFFINE, (1, 0, -dx * F, 0, 1, -dy * F), Image.BICUBIC)
        if s.mode == "L": s.img.paste(im.getchannel("L"), (0, 0), im.getchannel("A"))
        else: s.img.alpha_composite(im) if False else s.img.paste(im, (0, 0), im.getchannel("A"))


def bez(p0, p1, p2, n=18):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]
def T(cx, cy, s, pts): return [(cx + x * s, cy + y * s) for x, y in pts]


def tone(k, pts=None, mask=None, sp=8.0, r0=1.6, r1=None, val=0):
    """สกรีนโทนจุดฮาล์ฟโทน (มุม 45°) ภายในพอลิกอน; r1 = ไล่ขนาดจุดจากบนลงล่าง"""
    if mask is None:
        mask = Image.new("L", k.img.size, 0); ImageDraw.Draw(mask).polygon(k.P(pts), fill=255)
    bb = mask.getbbox()
    if not bb: return
    x0, y0, x1, y1 = bb
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    s = sp * k.f
    u = (xs + ys) * 0.70710678; v = (xs - ys) * 0.70710678
    du = u - np.round(u / s) * s; dv = v - np.round(v / s) * s
    d = np.sqrt(du * du + dv * dv)
    r = r0 * k.f if r1 is None else (r0 + (r1 - r0) * (ys - y0) / max(1, y1 - y0)) * k.f
    dots = Image.fromarray(((d < r) * 255).astype(np.uint8))
    m = ImageChops.multiply(dots, mask.crop(bb))
    k.img.paste(k.c(val), bb, m)


def focus_lines(k, cx, cy, rin, n=170, seed=1, col=0, wmax=0.016):
    rng = np.random.default_rng(seed); R = 2600
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi); w = rng.uniform(0.003, wmax); r0 = rin * rng.uniform(0.9, 1.5)
        k.poly([(cx + math.cos(a - w) * R, cy + math.sin(a - w) * R), (cx + math.cos(a + w) * R, cy + math.sin(a + w) * R),
                (cx + math.cos(a) * r0, cy + math.sin(a) * r0)], fill=col)


def speed_lines(k, ang, n, seed, box, col=0, wmax=5):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang)); px, py = -dy, dx
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); L = rng.uniform(250, 1000); w = rng.uniform(0.8, wmax)
        k.poly([(x - dx * L / 2, y - dy * L / 2), (x + px * w, y + py * w), (x + dx * L / 2, y + dy * L / 2), (x - px * w, y - py * w)], fill=col)


def sparkle(k, x, y, r, col=0, fill=255):
    pts = []
    for i in range(8):
        a = i * math.pi / 4 - math.pi / 2; rr = r if i % 2 == 0 else r * 0.22
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    k.poly(pts, fill=fill, outline=col, width=3)


def sweat(k, x, y, s, ang=0):
    pts = [(0, -30), (12, -5), (14, 8), (8, 18), (0, 21), (-8, 18), (-14, 8), (-12, -5)]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    pts = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    k.poly(pts, fill=255, outline=0, width=3.5)
    k.line([(x - 4 * s, y + 4 * s), (x - 5 * s, y + 10 * s)], 0, 2)


def puff(k, x, y, s, seed=0):
    rng = np.random.default_rng(seed)
    for i in range(5):
        k.ell(x + rng.uniform(-40, 40) * s, y + rng.uniform(-12, 8) * s, rng.uniform(14, 24) * s, rng.uniform(10, 16) * s, fill=255, outline=0, width=3)


def flames(k, cx, cy, R, seed=0, n=26, fill=255, width=6):
    rng = np.random.default_rng(seed); pts = []
    for i in range(n * 2):
        a = i * math.pi / n
        if i % 2 == 0: rr = R * rng.uniform(1.15, 1.55)
        else: rr = R * rng.uniform(0.85, 0.95)
        x = math.cos(a) * rr; y = math.sin(a) * rr
        if y < 0: y *= 1.45                       # เปลวลุกขึ้นด้านบน
        a2 = a + (0.09 if i % 2 == 0 else 0)
        pts.append((cx + x + math.cos(a2) * 4, cy + y))
    k.poly(pts, fill=fill, outline=0, width=width)


# ================================================================ characters
def face_shape(cx, cy, s):
    pts = [(88 * math.cos(math.pi + math.pi * i / 24), -30 + 105 * math.sin(math.pi + math.pi * i / 24)) for i in range(25)]
    pts += [(86, 10), (80, 48), (55, 88), (0, 118), (-55, 88), (-80, 48), (-86, 10)]
    return T(cx, cy, s, pts)


def eye(k, ex, ey, s, kind, side, look=(0, 0)):
    lx, ly = look[0] * s, look[1] * s
    if kind == "closed":
        k.line(bez((ex - 22 * s, ey + 4 * s), (ex, ey - 16 * s), (ex + 22 * s, ey + 4 * s)), 0, 5 * s); return
    if kind == "shock":
        k.ell(ex, ey + 5 * s, 17 * s, 22 * s, fill=255, outline=0, width=3 * s)
        k.ell(ex + lx, ey + 5 * s + ly, 3.8 * s, 3.8 * s, fill=0)
    else:
        k.ell(ex + lx, ey + 6 * s + ly, 15 * s, 20 * s, fill=0)
        k.ell(ex + lx, ey + 11 * s + ly, 10.5 * s, 11 * s, fill=95)
        k.ell(ex + lx, ey + 7 * s + ly, 6 * s, 7.5 * s, fill=0)
        if s > 2.5:                                   # รายละเอียดม่านตาสำหรับโคลสอัป
            for i in range(28):
                a = i * 2 * math.pi / 28
                k.line([(ex + lx + math.cos(a) * 7 * s, ey + 7 * s + ly + math.sin(a) * 8 * s),
                        (ex + lx + math.cos(a) * 13.5 * s, ey + 7 * s + ly + math.sin(a) * 18 * s)], 30, 0.35 * s, caps=False)
        k.ell(ex + lx - 6 * s, ey - 2 * s + ly, 5 * s, 5.5 * s, fill=255)
        k.ell(ex + lx + 6 * s, ey + 15 * s + ly, 2.3 * s, 2.3 * s, fill=255)
        if kind == "deadpan":
            k.poly([(ex - 24 * s, ey - 30 * s), (ex + 24 * s, ey - 30 * s), (ex + 24 * s, ey + 4 * s), (ex - 24 * s, ey + 4 * s)], fill=255)
            k.line([(ex - 22 * s, ey + 4 * s), (ex + 22 * s, ey + 3 * s)], 0, 5 * s)
    if kind != "deadpan":
        k.line(bez((ex + side * 25 * s, ey - 2 * s), (ex + side * 2 * s, ey - 22 * s), (ex - side * 22 * s, ey - 6 * s)), 0, 6 * s)
        k.line([(ex + side * 24 * s, ey - 3 * s), (ex + side * 33 * s, ey - 11 * s)], 0, 3.5 * s)
    k.line([(ex - 10 * s, ey + 28 * s), (ex + 9 * s, ey + 27 * s)], 0, 2 * s)


def brow(k, ex, ey, s, side, kind):
    if kind == "angry": pts = [(ex + side * 26 * s, ey - 38 * s), (ex - side * 20 * s, ey - 22 * s)]
    elif kind == "up": pts = bez((ex + side * 26 * s, ey - 40 * s), (ex, ey - 54 * s), (ex - side * 20 * s, ey - 46 * s))
    elif kind == "worry": pts = [(ex + side * 26 * s, ey - 34 * s), (ex - side * 20 * s, ey - 48 * s)]
    else: pts = bez((ex + side * 26 * s, ey - 34 * s), (ex, ey - 44 * s), (ex - side * 20 * s, ey - 38 * s))
    k.line(pts, 0, 6 * s)


def mouth(k, cx, cy, s, kind):
    M = lambda pts: T(cx, cy, s, pts)
    if kind == "shout":
        k.poly(M([(-30, 56), (30, 56), (22, 82), (0, 98), (-22, 82)]), fill=0)
        k.poly(M([(-26, 58), (26, 58), (24, 66), (-24, 66)]), fill=255)
        k.ell(cx, cy + 88 * s, 11 * s, 6 * s, fill=110)
    elif kind == "grin":
        k.poly(M([(-26, 62), (26, 62), (14, 80), (-14, 80)]), fill=0)
        k.poly(M([(-24, 63), (24, 63), (22, 69), (-22, 69)]), fill=255)
    elif kind == "flat": k.line(M([(-11, 76), (11, 75)]), 0, 3 * s)
    elif kind == "wavy": k.line(M([(-20, 76), (-12, 70), (-4, 78), (4, 70), (12, 78), (20, 71)]), 0, 3 * s)
    elif kind == "o": k.ell(cx, cy + 76 * s, 8 * s, 10 * s, fill=0)
    elif kind == "smile": k.line(bez(*M([(-14, 70), (0, 80), (14, 70)])), 0, 3 * s)


def head(k, cx, cy, s, who="kai", eyes="normal", brows="normal", mth="flat", look=(0, 0), blush=False, sweat_n=0):
    if who == "mint":                                   # ผมบ๊อบด้านหลัง
        k.ell(cx, cy - 22 * s, 116 * s, 128 * s, fill=0)
        k.poly(T(cx, cy, s, [(-116, -20), (-114, 108), (-66, 116), (-78, 0)]), fill=0)
        k.poly(T(cx, cy, s, [(116, -20), (114, 108), (66, 116), (78, 0)]), fill=0)
    for sd in (-1, 1): k.ell(cx + sd * 87 * s, cy + 14 * s, 13 * s, 23 * s, fill=255, outline=0, width=4 * s)
    k.poly(face_shape(cx, cy, s), fill=255, outline=0, width=5 * s)
    for sd in (-1, 1):
        eye(k, cx + sd * 38 * s, cy + 18 * s, s, eyes, sd, look)
        brow(k, cx + sd * 38 * s, cy + 18 * s, s, sd, brows)
    k.line(T(cx, cy, s, [(-1, 44), (4, 56), (0, 58)]), 0, 2.5 * s)
    mouth(k, cx, cy, s, mth)
    if blush:
        for sd in (-1, 1):
            for i in range(4):
                x = cx + sd * 52 * s + (i - 1.5) * 8 * s
                k.line([(x + 4 * s, cy + 50 * s), (x - 4 * s, cy + 62 * s)], 0, 1.8 * s)
    if who == "kai":
        hair = [(-102, -8), (-124, -72), (-96, -78), (-114, -134), (-70, -124), (-72, -180), (-30, -142), (2, -196), (26, -146),
                (72, -178), (66, -122), (118, -132), (96, -80), (122, -64), (100, -8), (82, -36), (62, -2), (46, -42), (22, 4),
                (6, -42), (-18, -4), (-34, -46), (-60, -2), (-74, -42)]
        k.poly(T(cx, cy, s, hair), fill=0)
        k.line(T(cx, cy, s, [(-52, -118), (-22, -136), (14, -132)]), 255, 4 * s)
        k.line(T(cx, cy, s, [(32, -112), (58, -122)]), 255, 3.5 * s)
    else:
        bang = [(98 * math.cos(math.pi + math.pi * i / 24), -26 + 118 * math.sin(math.pi + math.pi * i / 24)) for i in range(25)]
        bang += [(94, -8), (72, -26), (56, -10), (36, -28), (16, -12), (-4, -28), (-24, -12), (-44, -28), (-64, -10), (-94, -8)]
        k.poly(T(cx, cy, s, bang), fill=0)
        for i in range(9):
            a0 = math.radians(205 + i * 15); a1 = math.radians(205 + i * 15 + 8)
            k.line(T(cx, cy, s, [(86 * math.cos(a0), -26 + 100 * math.sin(a0)), (86 * math.cos(a1), -26 + 100 * math.sin(a1))]), 255, 5 * s)
        k.rr(cx + 62 * s, cy - 70 * s, cx + 96 * s, cy - 58 * s, 4 * s, fill=255, outline=0, width=3 * s)
    for i in range(sweat_n): sweat(k, cx + (110 + 18 * i) * s, cy + (-60 + 50 * i) * s, s * 1.1, 15)


def bust(k, cx, cy, s, who="kai"):
    """ลำตัวครึ่งบน (วาดก่อนหัว): ไค = ชุดนักเรียนคอตั้งสีดำ, มิ้นท์ = ชุดกะลาสี"""
    k.poly(T(cx, cy, s, [(-24, 96), (24, 96), (27, 150), (-27, 150)]), fill=255, outline=0, width=4 * s)
    if who == "kai":
        k.poly(T(cx, cy, s, [(-42, 138), (42, 138), (162, 188), (188, 470), (-188, 470), (-162, 188)]), fill=0)
        k.line(T(cx, cy, s, [(-44, 140), (-50, 172), (0, 188), (50, 172), (44, 140)]), 255, 5 * s)
        for y in (240, 315, 390): k.ell(cx, cy + y * s, 7 * s, 7 * s, fill=255)
        k.line(T(cx, cy, s, [(-150, 200), (-128, 300)]), 255, 2.5 * s)
    else:
        k.poly(T(cx, cy, s, [(-40, 138), (40, 138), (152, 192), (174, 470), (-174, 470), (-152, 192)]), fill=255, outline=0, width=5 * s)
        k.poly(T(cx, cy, s, [(-40, 138), (-156, 198), (-66, 252), (0, 322), (66, 252), (156, 198), (40, 138), (0, 290)]), fill=0)
        k.poly(T(cx, cy, s, [(-30, 146), (0, 286), (30, 146)]), fill=255, outline=0, width=3 * s)
        k.line(T(cx, cy, s, [(-138, 206), (-60, 244), (0, 306), (60, 244), (138, 206)]), 255, 4 * s)
        k.poly(T(cx, cy, s, [(0, 300), (-46, 278), (-40, 330)]), fill=0)
        k.poly(T(cx, cy, s, [(0, 300), (46, 278), (40, 330)]), fill=0)
        k.ell(cx, cy + 302 * s, 11 * s, 10 * s, fill=0)
        k.poly(T(cx, cy, s, [(-6, 306), (-26, 380), (-6, 372)]), fill=0)
        k.poly(T(cx, cy, s, [(6, 306), (26, 380), (6, 372)]), fill=0)


def fist(k, x, y, s):
    k.rr(x - 38 * s, y - 34 * s, x + 38 * s, y + 34 * s, 18 * s, fill=255, outline=0, width=5 * s)
    for i in (-1, 0, 1): k.line([(x + i * 19 * s, y - 32 * s), (x + i * 19 * s, y - 10 * s)], 0, 3 * s)
    k.line(bez((x - 36 * s, y + 4 * s), (x, y + 16 * s), (x + 30 * s, y + 2 * s)), 0, 3.5 * s)


def limb(k, pts, w, s):
    k.line([(x, y) for x, y in pts], 0, w * s)


def kai_body(k, cx, cy, s, pose="leap", face=None):
    """ไคทั้งตัว (จุดอ้างอิง = สะโพก)"""
    P = lambda pts: T(cx, cy, s, pts)
    shoe = lambda x, y, a=0: k.ell(cx + x * s, cy + y * s, 30 * s, 17 * s, fill=255, outline=0, width=5 * s)
    if pose == "leap":
        limb(k, P([(-30, 0), (-120, 110), (-230, 170)]), 46, s); shoe(-248, 178)
        limb(k, P([(30, 0), (125, 80), (95, 200)]), 46, s); shoe(102, 222)
        limb(k, P([(-66, -226), (-160, -160), (-235, -198)]), 40, s); fist(k, cx - 250 * s, cy - 205 * s, s * 0.8)
        k.poly(P([(-80, -250), (80, -250), (66, 6), (-66, 6)]), fill=0)
        limb(k, P([(66, -226), (150, -330), (205, -432)]), 40, s); fist(k, cx + 214 * s, cy - 452 * s, s * 0.8)
        k.line(P([(-40, -240), (0, -222), (40, -240)]), 255, 4 * s)
        for y in (-180, -110, -40): k.ell(cx, cy + y * s, 6 * s, 6 * s, fill=255)
        head(k, cx, cy - 360 * s, s * 0.95, "kai", "normal", "angry", "shout")
    elif pose == "hang":            # วาดแบบหัวตั้ง แล้วหมุน 180° ภายหลัง
        limb(k, P([(-30, 0), (-60, 150), (-20, 250)]), 46, s); shoe(-14, 262)
        limb(k, P([(30, 0), (70, 140), (34, 248)]), 46, s); shoe(40, 260)
        limb(k, P([(-66, -226), (-150, -320), (-140, -440)]), 40, s)
        limb(k, P([(66, -226), (160, -300), (175, -420)]), 40, s)
        for x, y in ((-140, -458), (175, -440)): k.ell(cx + x * s, cy + y * s, 26 * s, 30 * s, fill=255, outline=0, width=5 * s)
        k.poly(P([(-80, -250), (80, -250), (66, 6), (-66, 6)]), fill=0)
        k.line(P([(-40, -240), (0, -222), (40, -240)]), 255, 4 * s)
        for y in (-180, -110, -40): k.ell(cx, cy + y * s, 6 * s, 6 * s, fill=255)
        head(k, cx, cy - 360 * s, s * 0.95, "kai", "shock", "worry", "wavy")
        for i, (x, y) in enumerate(((-60, -330), (60, -330))):    # น้ำตาพุ่ง
            k.line(P([(x, y), (x * 1.6, y - 40)]), 0, 3 * s)


def cat(k, cx, cy, s, eyes="dots", tail=1):
    P = lambda pts: T(cx, cy, s, pts)
    k.line(bez(*P([(55, 95), (150 * tail, 60), (120 * tail, -40)])), 0, 28 * s)
    k.line(bez(*P([(55, 95), (150 * tail, 60), (120 * tail, -40)])), 255, 17 * s)
    k.ell(cx, cy + 62 * s, 70 * s, 66 * s, fill=255, outline=0, width=5 * s)
    for sd in (-1, 1): k.ell(cx + sd * 28 * s, cy + 122 * s, 20 * s, 12 * s, fill=255, outline=0, width=4 * s)
    for sd in (-1, 1):
        k.poly(P([(sd * 52, -46), (sd * 40, -104), (sd * 10, -70)]), fill=255, outline=0, width=5 * s)
        k.poly(P([(sd * 42, -56), (sd * 38, -86), (sd * 22, -66)]), fill=150)
    k.ell(cx, cy - 18 * s, 58 * s, 52 * s, fill=255, outline=0, width=5 * s)
    for sd in (-1, 1):
        ex, ey = cx + sd * 22 * s, cy - 22 * s
        if eyes == "happy": k.line(bez((ex - 10 * s, ey + 4 * s), (ex, ey - 8 * s), (ex + 10 * s, ey + 4 * s)), 0, 4 * s)
        elif eyes == "flat": k.line([(ex - 10 * s, ey), (ex + 10 * s, ey)], 0, 4 * s); k.ell(ex, ey + 5 * s, 4 * s, 4 * s, fill=0)
        else: k.ell(ex, ey, 6 * s, 8 * s, fill=0); k.ell(ex - 2 * s, ey - 3 * s, 2 * s, 2 * s, fill=255)
        for dy in (-4, 6): k.line([(cx + sd * 36 * s, cy - 2 * s + dy * s), (cx + sd * 78 * s, cy - 8 * s + dy * 2 * s)], 0, 2 * s)
    k.line(P([(-10, 0), (-5, 6), (0, 0), (5, 6), (10, 0)]), 0, 2.5 * s)
    k.poly(P([(-5, -8), (5, -8), (0, -3)]), fill=0)


def tree(k, x, ybot, ytop, s=1.0, branch=None, seed=4):
    rng = np.random.default_rng(seed)
    k.poly([(x - 62 * s, ybot), (x - 34 * s, ytop), (x + 30 * s, ytop), (x + 66 * s, ybot)], fill=255, outline=0, width=5)
    for i in range(7):
        bx = x - 40 * s + i * 13 * s
        k.line([(bx + rng.uniform(-6, 6), ybot - rng.uniform(0, 60)), (bx + rng.uniform(-8, 8), ytop + rng.uniform(80, 300))], 0, 1.6)
    if branch:
        for b in branch:
            k.line(b, 0, 34 * s); k.line(b, 255, 24 * s)


def foliage(k, cx, cy, rx, ry, seed=1, n=16, shade=True):
    rng = np.random.default_rng(seed)
    cl = [(cx + rng.uniform(-rx, rx), cy + rng.uniform(-ry, ry), rng.uniform(70, 120)) for _ in range(n)]
    for x, y, r in cl: k.ell(x, y, r + 6, r * 0.85 + 6, fill=0)
    for x, y, r in cl: k.ell(x, y, r, r * 0.85, fill=255)
    if shade:
        m = Image.new("L", k.img.size, 0); dm = ImageDraw.Draw(m)
        for x, y, r in cl:
            if y > cy - ry * 0.2: dm.ellipse([(x - r * 0.8) * F, (y - r * 0.1) * F, (x + r * 0.8) * F, (y + r * 0.8) * F], fill=255)
        tone(k, mask=m, sp=8, r0=1.8)
    for x, y, r in cl[: n // 2]:
        k.line(bez((x - r * 0.4, y - r * 0.2), (x - r * 0.1, y - r * 0.45), (x + r * 0.3, y - r * 0.4)), 0, 2.5)


# ================================================================ page / panel composition
PANEL = [(36, 36), (1044, 36), (1044, 1884), (36, 1884)]
def page(panels, bg=255):
    pg = Ink(bg=bg)
    for ink, pts in panels:
        m = Image.new("L", pg.img.size, 0); ImageDraw.Draw(m).polygon(pg.P(pts), fill=255)
        pg.img.paste(ink.img, (0, 0), m)
        pg.poly(pts, outline=0 if bg == 255 else 255, width=7)
    return pg.img.resize((AW, AH), Image.LANCZOS)


def art_hook():
    bgk = Ink(bg=0); focus_lines(bgk, 540, 860, 620, n=140, seed=3, col=70)
    b = Ink(bg=255)
    tone(b, [(0, 540), (1080, 500), (1080, 700), (0, 740)], sp=7, r0=1.2, r1=2.6)
    for x0 in range(60, 1040, 22): b.line([(x0, 560), (x0 - 30, 640 + (x0 * 37) % 60)], 0, 1.4)
    for sd, ex in ((-1, 330), (1, 750)):
        eye(b, ex, 830, 5.3, "normal", sd)
        brow(b, ex, 830, 4.6, sd, "angry")
        for i in range(6): b.line([(ex - 70 + i * 26, 990), (ex - 90 + i * 26, 1030)], 0, 1.6)
    hair = [(150, 500), (240, 760), (280, 520), (420, 700), (470, 500), (560, 690), (640, 500), (700, 740), (790, 500), (930, 720), (980, 500)]
    b.poly(hair, fill=0)
    b.line([(540, 880), (560, 1010), (530, 1020)], 0, 5)
    band = [(36, 560), (1044, 510), (1044, 1110), (36, 1160)]
    return page([(bgk, PANEL), (b, band)], bg=0)


def art_title():
    k = Ink(); focus_lines(k, 540, 640, 470, n=220, seed=5, wmax=0.012)
    tone(k, [(36, 1000), (1044, 1000), (1044, 1884), (36, 1884)], sp=8, r0=0.6, r1=2.6)
    flames(k, 540, 1430, 330, seed=2)
    bust(k, 540, 1340, 1.45, "kai")
    k.line([(760, 1620), (860, 1400), (880, 1250)], 0, 58)
    fist(k, 885, 1210, 1.4)
    head(k, 540, 1340, 1.45, "kai", "normal", "angry", "grin")
    for x, y, r in ((200, 1250, 40), (300, 1120, 26), (860, 1080, 34)): sparkle(k, x, y, r)
    return page([(k, PANEL)])


def art_alley():
    k = Ink()
    tone(k, [(36, 36), (1044, 36), (1044, 600), (36, 600)], sp=8, r0=2.2, r1=0.2)
    for cx, cy in ((300, 330), (820, 250)):
        for dx, dy, r in ((-60, 10, 50), (0, -20, 70), (70, 5, 55)): k.ell(cx + dx, cy + dy, r, r * 0.7, fill=255, outline=0, width=3)
        k.poly([(cx - 120, cy + 20), (cx + 130, cy + 20), (cx + 130, cy + 60), (cx - 120, cy + 60)], fill=255)
    vp = (560, 1000)
    lw = [(36, 520), (330, 820), (330, 1250), (36, 1884)]
    tone(k, lw, sp=7, r0=2.0); k.poly(lw, outline=0, width=5)
    for i in range(1, 9):
        y = 520 + i * 160
        k.line([(36, y), (330, 820 + (y - 520) * (430 / 1364))], 0, 2)
    rw = [(760, 860), (1044, 640), (1044, 1700), (760, 1240)]
    tone(k, rw, sp=7, r0=1.4); k.poly(rw, outline=0, width=5)
    for i in range(14):
        x = 36 + i * 80
        k.line([(x, 1884), (vp[0] + (x - vp[0]) * 0.25, 1250)], 0, 1.5)
    k.line([(330, 1250), (760, 1240)], 0, 4)
    k.poly([(130, 140), (190, 140), (196, 1884), (124, 1884)], fill=255, outline=0, width=5)
    tone(k, [(160, 140), (190, 140), (196, 1884), (162, 1884)], sp=6, r0=2.0)
    k.line([(70, 260), (250, 260)], 0, 14)
    for yy in (250, 280): k.line(bez((190, yy), (620, yy + 160), (1044, yy - 40)), 0, 3)
    tree(k, 720, 1270, 560, 1.0, branch=[[(735, 720), (860, 650), (960, 640)]])
    foliage(k, 720, 470, 250, 130, seed=7)
    cat(k, 860, 545, 0.75, "dots")
    bust(k, 300, 1430, 0.95, "kai")
    k.line([(420, 1700), (520, 1520), (590, 1360)], 0, 44)
    k.rr(568, 1300, 618, 1360, 14, fill=255, outline=0, width=4)
    k.line([(594, 1300), (614, 1215)], 0, 13); k.line([(594, 1300), (614, 1215)], 255, 6)
    head(k, 300, 1430, 0.95, "kai", "normal", "up", "shout", look=(4, -5))
    return page([(k, PANEL)])


def art_mint_kai():
    a = Ink()
    tone(a, [(36, 36), (1044, 36), (1044, 980), (36, 980)], sp=8, r0=1.0)
    for x, y in ((820, 520), (900, 700), (760, 820)): sparkle(a, x, y, 28)
    bust(a, 380, 650, 1.15, "mint")
    head(a, 380, 650, 1.15, "mint", "deadpan", "normal", "flat", look=(5, 0))
    b = Ink(); focus_lines(b, 600, 1500, 380, n=200, seed=8)
    bust(b, 600, 1520, 1.5, "kai")
    head(b, 600, 1520, 1.5, "kai", "normal", "angry", "shout", sweat_n=0)
    for i in range(3): b.line([(400 - i * 30, 1300 + i * 40), (330 - i * 30, 1280 + i * 40)], 0, 6)
    return page([(a, [(36, 36), (1044, 36), (1044, 900), (36, 960)]),
                 (b, [(36, 990), (1044, 930), (1044, 1884), (36, 1884)])])


def art_power():
    k = Ink(); focus_lines(k, 540, 1000, 330, n=320, seed=11, wmax=0.02)
    flames(k, 540, 1150, 420, seed=5, n=30)
    flames(k, 540, 1170, 330, seed=6, n=24, fill=255, width=4)
    tone(k, [(36, 1600), (1044, 1600), (1044, 1884), (36, 1884)], sp=7, r0=2.4)
    bust(k, 540, 1060, 1.5, "kai")
    k.line([(330, 1560), (230, 1300), (240, 1150)], 0, 60); fist(k, 240, 1110, 1.4)
    head(k, 540, 1060, 1.5, "kai", "normal", "angry", "grin")
    for i in range(10):
        a = i * 0.63
        k.line([(540 + math.cos(a) * 470, 1120 + math.sin(a) * 600), (540 + math.cos(a) * 520, 1120 + math.sin(a) * 680)], 0, 5)
    return page([(k, PANEL)])


def art_leap():
    k = Ink()
    tone(k, PANEL, sp=8, r0=1.2)
    speed_lines(k, -55, 240, 21, (-200, -200, 1300, 2200), col=255, wmax=7)
    speed_lines(k, -55, 120, 22, (-200, -200, 1300, 2200), col=0, wmax=4)
    lay = Ink(bg=255, alpha=True)
    kai_body(lay, 520, 1250, 1.25, "leap")
    k.paste_layer(lay, angle=-14, center=(520, 1000))
    for i in range(5): k.line([(250 - i * 40, 1700 - i * 20), (120 - i * 40, 1880 - i * 20)], 0, 6)
    return page([(k, PANEL)])


def art_cat_land():
    k = Ink()
    tone(k, [(36, 1300), (1044, 1300), (1044, 1884), (36, 1884)], sp=8, r0=0.4, r1=2.4)
    k.line([(36, 1380), (1044, 1380)], 0, 3)
    foliage(k, 900, 140, 230, 120, seed=3)
    for x in (840, 930):
        k.line([(x, 220), (x + 10, 380)], 0, 40)
        k.ell(x + 14, 398, 30, 17, fill=255, outline=0, width=5)
    for i in range(4):
        k.line(bez((900 - i * 30, 430 + i * 25), (780 - i * 20, 700), (600 - i * 20, 1150 - i * 10)), 0, 3 + (i == 0) * 2)
    cat(k, 540, 1220, 1.6, "happy", tail=-1)
    puff(k, 420, 1420, 1.3, seed=1); puff(k, 670, 1425, 1.3, seed=2)
    for x, y, r in ((360, 980, 34), (730, 950, 24), (780, 1120, 30), (300, 1200, 22)): sparkle(k, x, y, r)
    return page([(k, PANEL)])


def art_stuck():
    k = Ink()
    tone(k, PANEL, sp=8, r0=0.3, r1=1.9)
    tree(k, 140, 1884, 300, 1.4)
    foliage(k, 260, 300, 330, 170, seed=12)
    k.line([(170, 640), (600, 610), (1000, 650)], 0, 38); k.line([(170, 640), (600, 610), (1000, 650)], 255, 26)
    foliage(k, 900, 560, 140, 70, seed=13, n=7)
    lay = Ink(bg=255, alpha=True)
    kai_body(lay, 540, 960, 1.15, "hang")
    k.paste_layer(lay, angle=178, center=(540, 960), dx=-80, dy=-25)
    for x, y, a in ((660, 1250, 20), (330, 1150, -20), (690, 1080, 30)): sweat(k, x, y, 1.6, a)
    for i in range(6): k.line([(820 + i * 16, 560), (812 + i * 16, 520)], 0, 2)
    return page([(k, PANEL)])


def art_punch():
    k = Ink()
    tone(k, PANEL, sp=8, r0=2.2, r1=0.6)
    k.line([(36, 170), (1044, 150)], 0, 34); k.line([(36, 170), (1044, 150)], 255, 22)
    for x in (480, 600):
        k.line([(x, 120), (x - 6, 330)], 0, 36)
        k.ell(x - 6, 352, 24, 28, fill=255, outline=0, width=5)
    for i in range(16):
        x = 120 + i * 58
        k.line([(x, 420 + (i % 3) * 30), (x, 760 + (i % 4) * 40)], 0, 2.2)
    bust(k, 330, 1150, 1.2, "mint")
    head(k, 330, 1150, 1.2, "mint", "deadpan", "normal", "flat", look=(4, -4))
    cat(k, 800, 1330, 1.15, "flat")
    return page([(k, PANEL)])


def art_cta():
    k = Ink()
    k.line([(240, 820), (840, 800)], 0, 30); k.line([(240, 820), (840, 800)], 255, 20)
    lay = Ink(bg=255, alpha=True)
    kai_body(lay, 540, 1060, 0.62, "hang")
    k.paste_layer(lay, angle=176, center=(540, 1060), dx=0, dy=-120)
    for x, y in ((380, 980), (720, 1000)): sparkle(k, x, y, 26)
    img = page([(k, PANEL)])
    return ImageChops.invert(img)


# ================================================================ overlays (screen space)
def _measure(lines, f):
    d = ImageDraw.Draw(Image.new("L", (10, 10)))
    ws = [d.textbbox((0, 0), ln, font=f)[2] for ln in lines]
    asc, desc = f.getmetrics()
    return max(ws), asc + desc


def bubble(text, cx, cy, size=52, style="round", tail=None):
    S = 2; lines = text.split("\n"); f = font(FONT_B if style.startswith("box") else FONT_C, size * S)
    tw, lh = _measure(lines, f); lh = int(lh * 1.12); th = lh * len(lines)
    img = Image.new("LA", (W * S, H * S), (255, 0)); d = ImageDraw.Draw(img)
    X, Y = cx * S, cy * S
    ink, paper, ow = (0, 255), (255, 255), 7 * S
    if style in ("box_dark", "box_light"):
        bw, bh = tw / 2 + 34 * S, th / 2 + 22 * S
        bgc, fg = ((0, 255), (255, 255)) if style == "box_dark" else ((255, 255), (0, 255))
        d.rectangle([X - bw, Y - bh, X + bw, Y + bh], fill=bgc, outline=(0, 255) if style == "box_light" else (255, 255), width=5 * S)
        if style == "box_light": d.rectangle([X - bw + 9 * S, Y - bh + 9 * S, X + bw - 9 * S, Y + bh - 9 * S], outline=(0, 255), width=2 * S)
    else:
        fg = ink
        rx, ry = tw / 2 * 1.22 + 34 * S, th / 2 * 1.3 + 30 * S
        def edge(a, k=1.0): return (X + math.cos(a) * rx * k, Y + math.sin(a) * ry * k)
        if tail:
            tx, ty = tail[0] * S, tail[1] * S; a = math.atan2((ty - Y) / ry, (tx - X) / rx)
            tri = [edge(a - 0.22, 0.85), (tx, ty), edge(a + 0.22, 0.85)]
            d.polygon(tri, fill=paper); d.line(tri, fill=ink, width=ow, joint="curve")
        if style == "shout":
            pts = []
            for i in range(44):
                a = i * math.pi / 22; k = 1.22 if i % 2 == 0 else 0.98
                pts.append(edge(a, k + (0.06 * math.sin(i * 2.3) if i % 2 == 0 else 0)))
            d.polygon(pts, fill=paper); d.line(pts + pts[:2], fill=ink, width=ow, joint="curve")
        elif style == "wobble":
            pts = [edge(a, 1 + 0.035 * math.sin(a * 9)) for a in np.linspace(0, 2 * math.pi, 120)]
            d.polygon(pts, fill=paper); d.line(pts, fill=ink, width=int(ow * 0.6), joint="curve")
            pts2 = [edge(a, 0.94 + 0.03 * math.sin(a * 9 + 1)) for a in np.linspace(0, 2 * math.pi, 120)]
            d.line(pts2, fill=ink, width=2 * S)
        else:
            d.ellipse([X - rx, Y - ry, X + rx, Y + ry], fill=paper, outline=ink, width=ow)
        if tail:
            tri2 = [edge(a - 0.16, 0.8), (tx - (tx - X) * 0.06, ty - (ty - Y) * 0.06), edge(a + 0.16, 0.8)]
            d.polygon(tri2, fill=paper)
    y = Y - th / 2 + lh / 2
    for ln in lines:
        d.text((X, y), ln, font=f, fill=fg, anchor="mm"); y += lh
    return _finish(img, S, "pop")


def sfx(text, cx, cy, size=140, rot=0, inv=False, width=None):
    S = 2; f = font(FONT_B, size * S)
    tw, lh = _measure([text], f)
    if width and tw > width * S: f = font(FONT_B, int(size * S * width * S / tw))
    img = Image.new("LA", (W * S, H * S), (255, 0)); d = ImageDraw.Draw(img)
    fill, stroke = ((0, 255), (255, 255)) if inv else ((255, 255), (0, 255))
    d.text((cx * S + 9 * S, cy * S + 9 * S), text, font=f, fill=(0, 255), anchor="mm", stroke_width=int(size * S * 0.09), stroke_fill=(0, 255))
    d.text((cx * S, cy * S), text, font=f, fill=fill, anchor="mm", stroke_width=int(size * S * 0.075), stroke_fill=stroke)
    if rot: img = img.rotate(rot, Image.BICUBIC, center=(cx * S, cy * S))
    return _finish(img, S, "slam")


def _finish(img, S, kind):
    img = img.resize((W, H), Image.LANCZOS); bb = img.getchannel("A").getbbox()
    c = img.crop(bb)
    return dict(L=c.getchannel("L"), A=c.getchannel("A"), x=bb[0], y=bb[1], kind=kind)


# ================================================================ script (นักเขียน + ผู้กำกับ)
# line: (speaker, voice text, overlay-factory or None)
# cam: (z0, z1, (fx0, fy0), (fx1, fy1))
SLIDES = [
    dict(name="hook", art=art_hook, cam=(1.0, 1.12, (540, 840), (540, 830)), trans="cut", sfx=[(0.0, "sting")],
         lines=[("KAI", "ทุกคน... มีวันที่ถูกเลือก", lambda: bubble("ทุกคน... มีวันที่ถูกเลือก", 540, 340, 50, "box_light")),
                ("KAI", "และวันนี้... คือวันของผม!", lambda: bubble("และวันนี้...\nคือวันของผม!", 540, 1330, 58, "box_light"))]),
    dict(name="title", art=art_title, cam=(1.06, 1.0, (540, 900), (540, 960)), trans="flash",
         sfx=[(0.05, "impact"), (0.05, "sting2")],
         fx=[(0.05, lambda: sfx("ฮีโร่ประจำซอย", 540, 470, 150, -4, inv=True, width=940)),
             (0.35, lambda: bubble("ตอนที่ 1 : ภารกิจแรก", 540, 690, 50, "box_dark"))],
         lines=[("NARR", "ฮีโร่ประจำซอย! ตอนที่หนึ่ง... ภารกิจแรก!", None)]),
    dict(name="alley", art=art_alley, cam=(1.0, 1.08, (560, 900), (680, 700)), trans="push", sfx=[(0.0, "swish")],
         lines=[("CAT", "เมี้ยว...", lambda: bubble("เมี้ยว...", 880, 250, 44, "wobble", tail=(860, 450))),
                ("KAI", "แมวติดต้นไม้!", lambda: bubble("แมวติดต้นไม้!!", 380, 980, 56, "shout", tail=(330, 1180))),
                ("KAI", "นี่แหละ... ภารกิจแรกของฮีโร่!", lambda: bubble("นี่แหละ...\nภารกิจแรกของฮีโร่!", 600, 1220, 46, "round", tail=(400, 1330)))]),
    dict(name="mint", art=art_mint_kai, cam=(1.04, 1.0, (540, 700), (540, 1100)), trans="push", sfx=[(0.0, "swish")],
         lines=[("MINT", "ไค... มันแค่นั่งเล่นเฉยๆ รึเปล่า?", lambda: bubble("ไค... มันแค่นั่งเล่น\nเฉยๆ รึเปล่า?", 700, 330, 46, "round", tail=(470, 520))),
                ("KAI", "ไม่! ผมได้ยินเสียงร้องขอความช่วยเหลือ!", lambda: bubble("ไม่!! ผมได้ยินเสียง\nร้องขอความช่วยเหลือ!", 470, 1130, 46, "shout", tail=(560, 1300)))]),
    dict(name="power", art=art_power, cam=(1.0, 1.14, (540, 1000), (540, 1050)), trans="flash", shake=(0.0, 9.0, 5),
         sfx=[(0.0, "rumble"), (0.0, "impact")],
         fx=[(0.15, lambda: sfx("ครืนนน", 190, 760, 118, 78)), (0.5, lambda: sfx("ครืน!", 900, 1380, 90, -70))],
         lines=[("NARR", "พลังในตัวเขา... ลุกโชน!!", lambda: bubble("พลังในตัวเขา... ลุกโชน!!", 540, 250, 48, "box_dark")),
                ("KAI", "รอก่อนนะ เจ้าเหมียว!", lambda: bubble("รอก่อนนะ\nเจ้าเหมียว!", 790, 560, 50, "shout", tail=(640, 800)))]),
    dict(name="leap", art=art_leap, cam=(1.12, 1.0, (500, 900), (560, 760)), trans="flash", shake=(0.0, 0.5, 14),
         sfx=[(0.0, "whoosh"), (0.0, "impact")],
         fx=[(0.1, lambda: sfx("ฟิ้ววว!!", 330, 1350, 140, 32))],
         lines=[("KAI", "ท่าไม้ตาย! กระโดดฮีโร่!!", lambda: bubble("ท่าไม้ตาย!\nกระโดดฮีโร่!!", 330, 330, 56, "shout", tail=(470, 520)))]),
    dict(name="land", art=art_cat_land, cam=(1.0, 1.08, (560, 760), (540, 1150)), trans="push", sfx=[(0.0, "swish"), (0.45, "thud"), (0.6, "sparkle")],
         fx=[(0.45, lambda: sfx("ตุบ", 820, 1460, 110, 8))],
         lines=[("NARR", "แต่ว่า... แมวลงมาเองแล้ว", lambda: bubble("แต่ว่า...\nแมวลงมาเองแล้ว", 380, 420, 50, "box_light"))]),
    dict(name="stuck", art=art_stuck, cam=(1.0, 1.1, (540, 900), (520, 1050)), trans="push", sfx=[(0.0, "creak")],
         fx=[(0.1, lambda: sfx("แกร๊ก...", 840, 470, 76, -10))],
         lines=[("KAI", "เอ่อ... ใครก็ได้ ช่วยด้วย...", lambda: bubble("เอ่อ... ใครก็ได้\nช่วยด้วยยย...", 750, 1440, 46, "wobble", tail=(520, 1340)))]),
    dict(name="punch", art=art_punch, cam=(1.08, 1.0, (540, 1100), (540, 960)), trans="push", sfx=[(0.0, "swish")],
         lines=[("MINT", "ตกลง... ใครช่วยใครเนี่ย?", lambda: bubble("ตกลง...\nใครช่วยใครเนี่ย?", 400, 620, 50, "round", tail=(360, 900))),
                ("CAT", "เมี้ยว.", lambda: bubble("เมี้ยว.", 860, 1050, 46, "round", tail=(820, 1200)))]),
    dict(name="cta", art=art_cta, cam=(1.0, 1.06, (540, 960), (540, 960)), trans="flash", sfx=[(0.0, "sting")],
         fx=[(0.0, lambda: sfx("ตอนหน้า...", 540, 330, 96, 0, inv=True))],
         lines=[("NARR", "ตอนหน้า! ไคจะลงจากต้นไม้ได้ไหม?", lambda: bubble("ไคจะลงจากต้นไม้\nได้ไหม!?", 540, 560, 60, "box_light")),
                ("NARR", "กดติดตามไว้ ภาคต่อมาแน่!", lambda: bubble("กดติดตาม! ภาคต่อมาแน่", 540, 1440, 50, "box_light"))]),
]


# ================================================================ voice (นักพากย์)
VOICE = {   # pitch, tempo, formant
    "NARR": (0.80, SPEED, "shifted"),
    "KAI": (0.92, SPEED, "shifted"),
    "MINT": (1.10, SPEED, "preserved"),
    "CAT": (1.70, 1.0, "preserved"),
}


def run(cmd): subprocess.run(cmd, check=True, capture_output=True)


def google_tts(text, out):
    q = urllib.parse.urlencode({"ie": "UTF-8", "q": text, "tl": "th", "client": "gtx"})
    req = urllib.request.Request("https://translate.googleapis.com/translate_tts?" + q, headers={"User-Agent": "Mozilla/5.0"})
    for att in range(6):
        try:
            open(out, "wb").write(urllib.request.urlopen(req, timeout=30).read()); time.sleep(0.25); return
        except Exception:
            time.sleep(2 ** att)
    raise RuntimeError("TTS failed: " + text)


def read_wav(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def voice(spk, text):
    pitch, tempo, formant = VOICE[spk][:3]; extra = VOICE[spk][3] if len(VOICE[spk]) > 3 else ""
    h = hashlib.md5(text.encode()).hexdigest()[:12]
    raw = os.path.join(BUILD, f"raw_{h}.mp3")
    if not os.path.exists(raw): google_tts(text, raw)
    xh = hashlib.md5(extra.encode()).hexdigest()[:6]
    wav = os.path.join(BUILD, f"v_{spk}_{h}_{pitch}_{tempo}_{xh}.wav")
    if not os.path.exists(wav):
        chain = ("highpass=f=75,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 f"aresample=44100,rubberband=pitch={pitch}:tempo={tempo}:formant={formant},"
                 "equalizer=f=300:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,bass=g=2:f=160,"
                 "acompressor=threshold=-20dB:ratio=3.5:attack=4:release=70")
        if spk == "NARR": chain += ",aecho=0.8:0.6:40|70:0.18|0.1"
        if extra: chain += "," + extra
        run(["ffmpeg", "-y", "-i", raw, "-af", chain, "-ac", "1", "-ar", str(SR), wav])
    a = read_wav(wav)
    return a * (10 ** (-18 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9))


# ================================================================ sfx + music (สังเคราะห์เอง ไม่ติดลิขสิทธิ์)
def env(n, att=0.005, dec=0.3):
    t = np.arange(n) / SR; return np.minimum(1, t / max(att, 1e-4)) * np.exp(-t / dec)
def lp(x, k): return np.convolve(x, np.ones(k) / k, mode="same")
VO_GAIN, FX_GAIN, MUSIC_GAIN = 1.0, 0.9, 0.55   # ระดับเสียงในมิกซ์ (ปรับต่อตอนได้)
FX_PEAK, FX_DUCK = 1.0, 0.0                       # เพดานความดังต่อเสียงเอฟเฟกต์ / หลบเสียงพูด
def SFX(name, rng=np.random.default_rng(7)):
    if name == "whoosh":
        n = int(0.55 * SR); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 6) * np.sin(np.pi * t / t[-1]) ** 2
        return 0.5 * x / np.abs(x).max()
    if name == "swish":
        n = int(0.22 * SR); t = np.arange(n) / SR; x = np.diff(rng.standard_normal(n + 1)) * np.sin(np.pi * t / t[-1]) ** 3
        return 0.18 * x / np.abs(x).max()
    if name == "impact":
        n = int(0.9 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (45 + 60 * np.exp(-t * 18)) * t) * env(n, 0.002, 0.28) + 0.5 * lp(rng.standard_normal(n), 3) * env(n, 0.001, 0.04)
        return 0.8 * np.tanh(1.6 * x)
    if name == "thud":
        n = int(0.4 * SR); t = np.arange(n) / SR
        return 0.7 * np.sin(2 * np.pi * (70 + 50 * np.exp(-t * 25)) * t) * env(n, 0.002, 0.09)
    if name in ("sting", "sting2"):
        n = int(1.6 * SR); t = np.arange(n) / SR; base = 98 if name == "sting" else 110
        x = sum(np.sin(2 * np.pi * base * m * t) / (i + 1) for i, m in enumerate((1, 1.5, 2, 2.38, 3)))
        return 0.45 * np.tanh(1.4 * x) * env(n, 0.003, 0.55)
    if name == "rumble":
        n = int(2.6 * SR); t = np.arange(n) / SR
        x = lp(rng.standard_normal(n), 60) * 6 + 0.4 * np.sin(2 * np.pi * 52 * t)
        return 0.55 * x * np.minimum(1, t / 1.2) * np.exp(-np.maximum(0, t - 2.0) * 6)
    if name == "sparkle":
        out = np.zeros(int(0.8 * SR))
        for i, fq in enumerate((2093, 2637, 3136, 4186)):
            s0 = int(i * 0.07 * SR); n = len(out) - s0; t = np.arange(n) / SR
            out[s0:] += 0.12 * np.sin(2 * np.pi * fq * t) * env(n, 0.002, 0.12)
        return out
    if name == "creak":
        n = int(0.7 * SR); t = np.arange(n) / SR; fq = 180 + 40 * np.sin(2 * np.pi * 3 * t)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(fq) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t))
        return 0.12 * lp(x, 8) * np.sin(np.pi * t / t[-1])
    if name == "pop":
        n = int(0.07 * SR); t = np.arange(n) / SR
        return 0.13 * np.sin(2 * np.pi * (500 + 900 * t / t[-1]) * t) * env(n, 0.001, 0.03)
    raise KeyError(name)


def music(dur):
    """เพลงพิซซิคาโตคอมเมดี้ 132 BPM สังเคราะห์เอง"""
    n = int(dur * SR); out = np.zeros(n + SR); bpm = 132; beat = 60 / bpm
    scale = [261.6, 293.7, 329.6, 392.0, 440.0, 523.3]
    pat = [0, 2, 4, 2, 5, 4, 2, 1, 0, 2, 3, 4, 3, 1, 2, 0]
    bass = [130.8, 130.8, 110.0, 98.0]
    def note(fq, d, amp, dec):
        m = int(d * SR); t = np.arange(m) / SR
        return amp * (np.sin(2 * np.pi * fq * t) + 0.35 * np.sin(4 * np.pi * fq * t) + 0.12 * np.sin(6 * np.pi * fq * t)) * env(m, 0.003, dec)
    i = 0; t = 0.0
    while t < dur:
        s0 = int(t * SR); nt = note(scale[pat[i % 16]] * (2 if (i // 32) % 2 else 1), beat * 0.5, 0.10, 0.09)
        out[s0:s0 + len(nt)] += nt[: len(out) - s0]
        if i % 2 == 0:
            b = note(bass[(i // 8) % 4], beat * 0.9, 0.16, 0.18); out[s0:s0 + len(b)] += b[: len(out) - s0]
        t += beat / 2; i += 1
    return out[:n]


# ================================================================ timeline
def build():
    tl, t = [], 0.0
    for S in SLIDES:
        if "lines" not in S: S["lines"] = []
        lt = LEAD; L = []
        for spk, say, ov in S["lines"]:
            clip = voice(spk, say); d = len(clip) / SR
            L.append(dict(spk=spk, a=lt, z=lt + d, clip=clip, ov=ov() if ov else None))
            lt += d + GAP
        D = max(lt - GAP + TAIL, 1.6)
        if CUT: D = max(CUT, math.ceil((lt - GAP + 0.25) / CUT - 1e-6) * CUT)
        fx = [(ft, f()) for ft, f in S.get("fx", [])]
        print(f"  slide {S['name']:6s} {D:5.2f}s", flush=True)
        tl.append(dict(S=S, start=t, D=D, L=L, fx=fx)); t += D
    return tl, t


def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def back(u): u = min(1, max(0, u)); c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def paste_ov(fr, ov, t0, t):
    dt = t - t0
    if dt < 0: return
    if ov["kind"] == "pop": sc = 0.55 + 0.45 * back(dt / 0.16)
    else: sc = 1.0 + 0.7 * (1 - ease(dt / 0.13))
    Lc, Ac, x, y = ov["L"], ov["A"], ov["x"], ov["y"]
    if abs(sc - 1) > 0.01:
        w, h = Lc.size; nw, nh = max(1, int(w * sc)), max(1, int(h * sc))
        Lc, Ac = Lc.resize((nw, nh), Image.BILINEAR), Ac.resize((nw, nh), Image.BILINEAR)
        x, y = int(x + w / 2 - nw / 2), int(y + h / 2 - nh / 2)
    fr.paste(Lc, (x, y), Ac)


def render(sl, lt):
    S = sl["S"]; art = sl["art"]; D = sl["D"]
    z0, z1, f0, f1 = S["cam"]; u = ease(lt / D)
    if CUT and D > CUT * 1.01:                       # ตัดช็อตทุก CUT วินาที: สลับมุม กว้าง / ซูมเข้า / ถอยออก
        sg = int(lt // CUT); u = ease((lt - sg * CUT) / CUT)
        if sg % 3 == 1: z0, z1, f0 = max(z0, z1) * 1.22, max(z0, z1) * 1.3, f1
        elif sg % 3 == 2: z0, z1, f1 = 1.12, 1.0, f0
    z = z0 + (z1 - z0) * u; fx = f0[0] + (f1[0] - f0[0]) * u; fy = f0[1] + (f1[1] - f0[1]) * u
    if "shake" in S:
        a, b, amp = S["shake"]
        if a <= lt < b:
            k = amp * (1 - (lt - a) / (b - a)) if b - a < 2 else amp
            fx += math.sin(lt * 71) * k; fy += math.cos(lt * 53) * k
    for ft, ov in sl["fx"]:
        if ov["kind"] == "slam" and 0 <= lt - ft < 0.18:
            fx += math.sin(lt * 90) * 10; fy += math.cos(lt * 77) * 10
    cw, ch = AW / z, AH / z; cx, cy = fx * AK, fy * AK
    cx = min(max(cx, cw / 2), AW - cw / 2); cy = min(max(cy, ch / 2), AH - ch / 2)
    fr = art.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BILINEAR)
    for ft, ov in sl["fx"]: paste_ov(fr, ov, ft, lt)
    for l in sl["L"]:
        if l["ov"]: paste_ov(fr, l["ov"], l["a"] - 0.05, lt)
    return fr


def main():
    preview = os.environ.get("PREVIEW")
    print("voices + overlays ...", flush=True)
    tl, total = build()
    print(f"total {total:.2f}s; drawing slides ...", flush=True)
    for sl in tl:
        sl["art"] = sl["S"]["art"]()
        if preview:
            render(sl, sl["D"] - 0.05).save(os.path.join(BUILD, f"{PREFIX}prev_{tl.index(sl):02d}_{sl['S']['name']}.png"))
    if preview: return
    # ---- audio
    n = int((total + 0.5) * SR); vo = np.zeros(n); fxa = np.zeros(n)
    for sl in tl:
        for l in sl["L"]:
            s0 = int((sl["start"] + l["a"]) * SR); vo[s0:s0 + len(l["clip"])] += l["clip"]
            p = SFX("pop"); s1 = int((sl["start"] + l["a"] - 0.05) * SR) if l["ov"] else -1
            if s1 >= 0: fxa[s1:s1 + len(p)] += p
        for ft, name in sl["S"].get("sfx", []):
            x = SFX(name); x = x * min(1.0, FX_PEAK / (np.abs(x).max() + 1e-9)); s0 = int((sl["start"] + ft) * SR); fxa[s0:s0 + len(x)] += x[: n - s0]
    bgm = music(total + 0.5)
    act = lp((np.abs(vo) > 0.01).astype(float), int(0.25 * SR))
    duck = 1 - 0.55 * np.clip(act * 3, 0, 1)
    fx_duck = 1 - FX_DUCK * np.clip(act * 3, 0, 1)        # เสียงเอฟเฟกต์หลบให้เสียงพากย์
    fade = np.minimum(1, (n - np.arange(n)) / (0.8 * SR))
    mix = (vo * VO_GAIN + fxa * FX_GAIN * fx_duck + bgm * MUSIC_GAIN * duck) * fade
    mix = np.tanh(mix * 1.1) * 0.92
    st = np.stack([mix, mix], 1)
    wavp = os.path.join(BUILD, PREFIX + "mix.wav")
    with wave.open(wavp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    # ---- video
    out = os.path.join(OUT, OUT_NAME)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wavp, "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(total * FPS); last = {}
    for fi in range(nf):
        t = fi / FPS
        i = max(j for j, sl in enumerate(tl) if sl["start"] <= t + 1e-9)
        sl = tl[i]; lt = t - sl["start"]
        fr = render(sl, lt)
        tr = sl["S"]["trans"]
        if i > 0 and lt < TR:
            u = ease(lt / TR)
            if tr == "push":
                if i not in last: last[i] = render(tl[i - 1], tl[i - 1]["D"] - 1e-3)
                comp = Image.new("L", (W, H), 255)
                comp.paste(last[i], (int(-W * 0.35 * u), 0))
                xo = int(W * (1 - u)); comp.paste(fr, (xo, 0))
                ImageDraw.Draw(comp).rectangle([xo - 10, 0, xo, H], fill=0)
                fr = comp
            elif tr == "flash":
                fr = Image.blend(fr, Image.new("L", (W, H), 255), 1 - u)
        d = ImageDraw.Draw(fr)
        d.rectangle([0, 0, int(W * t / total), 9], fill=0)
        ff.stdin.write(fr.tobytes())
        if fi % 150 == 0: print(f"  frame {fi}/{nf}", flush=True)
    ff.stdin.close(); ff.wait()
    print("done ->", out)


if __name__ == "__main__":
    main()
