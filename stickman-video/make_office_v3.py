#!/usr/bin/env python3
"""Stickman Animation แนวคอมิกออฟฟิศ — "งานด่วน" (สไตล์ตามภาพตัวอย่างของผู้ใช้)

หัวกลมขาวเส้นหนา + เสื้อผ้าสี (พนักงานเสื้อเขียวผมชี้ / หัวหน้าสูทน้ำเงินเนกไทแดง) + ฉากออฟฟิศ
หน้าตาแสดงอารมณ์ชัด เหงื่อ เครื่องหมาย !! ลูกโป่งคำพูด — วาดด้วยโค้ดทั้งหมด (cairo) ไม่ใช้โควต้า AI
เสียงพากย์ neural (edge-tts) + SFX + เพลงตลกเบาๆ แล้วเร่งทั้งคลิป 1.5x

    python3 make_office_comic.py --preview   # ภาพนิ่งตรวจงาน -> build_office/prev_*.png
    python3 make_office_comic.py             # วิดีโอ -> output/office_rush_9x16.mp4
"""
import os, sys, math, subprocess, wave
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont

import make_manga as M
import neural_voice
import make_manga_ink  # noqa: F401  (เพิ่มเสียง SFX: boom/wind/step...)

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_office_v3"); os.makedirs(BUILD, exist_ok=True)
OUT_NAME = "office_rush_v3_9x16.mp4"
OUT = os.path.join(HERE, "output")
W, H, FPS, SR = 1080, 1920, 30, M.SR
SPEEDUP = 1.5
FONT = M.FONT_B

INK = (0.11, 0.11, 0.14)
SKIN = (1, 1, 1)
GREEN, GREEN_D = (0.45, 0.80, 0.27), (0.30, 0.60, 0.16)
BLUE, BLUE_D = (0.17, 0.33, 0.66), (0.10, 0.21, 0.46)
PANTS_W, PANTS_B = (0.13, 0.13, 0.17), (0.12, 0.15, 0.28)
RED = (0.86, 0.12, 0.14)
SWEAT = (0.55, 0.80, 0.98)
YEL = (1.0, 0.83, 0.10)

neural_voice.CAST.update({
    "BOSS": ("th-TH-NiwatNeural", "-14Hz", "+4%", ""),
    "WORK": ("th-TH-NiwatNeural", "+14Hz", "+8%", ""),
})


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def back_out(u):
    u = clamp(u); c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u
def mixc(c1, c2, u): return tuple(lerp(a, b, u) for a, b in zip(c1, c2))
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


BOIL = [0]          # เปลี่ยน 8 ครั้ง/วินาที -> เส้นสั่นเหมือนวาดมือ (line boil)


def _wob(x, y, k=1.0):
    b = BOIL[0]
    return (x + (math.sin(x * 0.043 + y * 0.021 + b * 1.93) * 1.7 + math.sin(y * 0.11 + b * 0.7) * 0.8) * k,
            y + (math.cos(y * 0.047 + x * 0.017 + b * 1.37) * 1.7 + math.cos(x * 0.09 + b * 1.1) * 0.8) * k)


def ink_path(ctx, flat, k=1.0, dx=0.0, dy=0.0):
    ctx.new_path()
    for kind, pts in flat:
        if kind == cairo.PATH_MOVE_TO: ctx.move_to(*_wob(pts[0] + dx, pts[1] + dy, k))
        elif kind == cairo.PATH_LINE_TO: ctx.line_to(*_wob(pts[0] + dx, pts[1] + dy, k))
        elif kind == cairo.PATH_CLOSE_PATH: ctx.close_path()


def fs(ctx, fill, w=6, ink=INK):
    """เติมสี + เส้นหมึกแบบปากกามาร์กเกอร์ (เส้นสั่น หนาไม่เท่ากัน มีเส้นซ้อนบางๆ)"""
    flat = list(ctx.copy_path_flat()); ctx.set_source_rgb(*fill); ctx.fill()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ink_path(ctx, flat); ctx.set_source_rgb(*ink); ctx.set_line_width(w * 1.25); ctx.stroke()
    ink_path(ctx, flat, 1.8, 1.2, 0.8); ctx.set_source_rgba(*ink, 0.35); ctx.set_line_width(max(1.5, w * 0.35)); ctx.stroke()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()


def limb(ctx, pts, col, w):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]
    ctx.set_source_rgb(*INK); ctx.set_line_width(w + 12); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()


def mitten(ctx, p, ang):
    """มือถุงมือขาว มีนิ้วโป้ง (แบบการ์ตูน)"""
    ctx.save(); ctx.translate(*p); ctx.rotate(-math.radians(ang))
    ctx.save(); ctx.scale(19, 21); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); fs(ctx, SKIN, 6)
    ctx.save(); ctx.translate(-15, -6); ctx.rotate(-0.5); ctx.scale(7, 10); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); fs(ctx, SKIN, 5)
    ctx.restore()


def vec(a, L): r = math.radians(a); return (math.sin(r) * L, math.cos(r) * L)


_keep = []
def pil_surface(im):
    im = im.convert("RGBA"); a = np.asarray(im).astype(np.float32)
    al = a[..., 3:4] / 255.0; rgb = a[..., :3] * al
    bgra = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3]]).astype(np.uint8)
    bgra = np.ascontiguousarray(bgra)
    s = cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)
    _keep.append(bgra)
    return s


def blit(ctx, s, cx, cy, sc=1.0, alpha=1.0, rot=0.0):
    if sc <= 0.02 or alpha <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.set_source_surface(s, -s.get_width() / 2, -s.get_height() / 2); ctx.paint_with_alpha(alpha); ctx.restore()


_cache = {}
def bubble_surf(text, size=54, kind="speech", tail=(0, 1)):
    """ลูกโป่งคำพูดแบบคอมิก (ขาว ขอบดำหนา หางชี้ไปหาคนพูด)"""
    key = (text, size, kind, tail)
    if key in _cache: return _cache[key]
    f = ImageFont.truetype(FONT, size); rows = text.split("\n")
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = max(d0.textbbox((0, 0), r, font=f)[2] for r in rows); lh = int(size * 1.32)
    bw, bh = tw + 90, lh * len(rows) + 60; pad = 110
    im = Image.new("RGBA", (bw + 2 * pad, bh + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = pad, pad
    if kind == "box":
        d.rectangle([x0, y0, x0 + bw, y0 + bh], fill=(255, 250, 225), outline=(25, 25, 30), width=7)
    else:
        tx, ty = x0 + bw / 2 + tail[0] * bw * 0.32, y0 + bh / 2
        ex, ey = x0 + bw / 2 + tail[0] * bw * 0.42, y0 + bh + 80 if tail[1] > 0 else y0 - 80
        poly = [(tx - 34, ty), (tx + 34, ty), (ex, ey)]
        d.polygon(poly, fill=(25, 25, 30)); d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=min(70, bh // 2), fill=(25, 25, 30))
        d.polygon([(tx - 24, ty), (tx + 24, ty), (ex + (-6 if tail[0] > 0 else 6), ey - (12 if tail[1] > 0 else -12))], fill="white")
        d.rounded_rectangle([x0 + 7, y0 + 7, x0 + bw - 7, y0 + bh - 7], radius=min(64, bh // 2 - 7), fill="white")
    for k, r in enumerate(rows):
        d.text((x0 + bw / 2, y0 + 30 + k * lh), r, font=f, fill=(20, 20, 24), anchor="ma")
    s = pil_surface(im); _cache[key] = s; return s


def big_text(text, size, fill=(255, 255, 255), stroke=(20, 20, 24), sw=10):
    key = ("T", text, size, fill, stroke, sw)
    if key in _cache: return _cache[key]
    f = ImageFont.truetype(FONT, size); rows = text.split("\n"); lh = int(size * 1.3)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = max(d0.textbbox((0, 0), r, font=f, stroke_width=sw)[2] for r in rows)
    im = Image.new("RGBA", (tw + 40, lh * len(rows) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, r in enumerate(rows):
        d.text((im.width / 2, 20 + k * lh), r, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor="ma")
    s = pil_surface(im); _cache[key] = s; return s


# ---------------------------------------------------------------- set dressing
_BG = {}
_AIBG = {}
def office_bg(ctx, tod=0.0, t=0.0):
    """ฉากหลังวาดด้วย AI (กลางวัน/กลางคืน) + เบลอระยะชัดลึก + ไล่สีเย็นตอนพระอาทิตย์ตก"""
    from PIL import ImageFilter, ImageEnhance
    key = round(tod * 20)
    if key in _BG: ctx.set_source_surface(_BG[key], 0, 0); ctx.paint(); return
    if not _AIBG:
        for nm in ("day", "night"):
            p = os.path.join(HERE, "office_bg", nm + ".jpg")
            im = Image.open(p).convert("RGB"); im = im.crop((0, 0, im.width, int(im.height * 0.96)))   # ตัดลายน้ำ
            sc = max(W / im.width, H / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
            im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
            _AIBG[nm] = ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(7))).enhance(1.25)
    u = key / 20
    im = Image.blend(_AIBG["day"], _AIBG["night"], smooth(clamp((u - 0.35) / 0.55)))
    if 0.15 < u < 0.85:                                               # แสงส้มตอนเย็น
        k = math.sin((u - 0.15) / 0.7 * math.pi) * 0.35
        im = Image.blend(im, Image.new("RGB", (W, H), (255, 140, 60)), k * 0.5)
    _BG[key] = pil_surface(im); ctx.set_source_surface(_BG[key], 0, 0); ctx.paint()


def office_bg_old(ctx, tod=0.0, t=0.0):
    key = round(tod * 24)
    if key not in _BG:
        from PIL import ImageFilter
        sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c2 = cairo.Context(sf)
        BOIL[0], keep = 0, BOIL[0]; office_bg_sharp(c2, key / 24); plant(c2, 980, 1370, 1.1); chair(c2, 130, 1380, 0.9)
        BOIL[0] = keep; sf.flush()
        a = np.frombuffer(sf.get_data(), np.uint8).reshape(H, W, 4)[..., :3][..., ::-1]
        im = Image.fromarray(a.copy()).filter(ImageFilter.GaussianBlur(5))
        glow = Image.new("RGB", (W, H), (255, 255, 255)).filter(ImageFilter.GaussianBlur(1))
        _BG[key] = pil_surface(Image.blend(im, glow, 0.06 * (1 - key / 24)))
    ctx.set_source_surface(_BG[key], 0, 0); ctx.paint()


def office_bg_sharp(ctx, tod=0.0, t=0.0):
    """tod: 0 กลางวัน -> 0.5 เย็น -> 1 กลางคืน"""
    wall = mixc(hexc("dfe8f1"), hexc("9fa9c4"), tod)
    ctx.rectangle(0, 0, W, 1360); ctx.set_source_rgb(*wall); ctx.fill()
    # หน้าต่างบานใหญ่
    wx, wy, ww, wh = 90, 170, 900, 760
    day, eve, night = (hexc("a9d8ff"), hexc("e8f6ff")), (hexc("ff9a5a"), hexc("ffd59a")), (hexc("14203f"), hexc("2c3d6e"))
    c0 = mixc(day[0], eve[0], clamp(tod * 2)) if tod < 0.5 else mixc(eve[0], night[0], clamp(tod * 2 - 1))
    c1 = mixc(day[1], eve[1], clamp(tod * 2)) if tod < 0.5 else mixc(eve[1], night[1], clamp(tod * 2 - 1))
    g = cairo.LinearGradient(0, wy, 0, wy + wh); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source(g); ctx.fill()
    if tod < 0.6:                                                     # ดวงอาทิตย์
        sy = wy + 120 + tod * 900
        ctx.arc(wx + 700, sy, 60, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.6, 0.9 * (1 - tod)); ctx.fill()
    else:
        ctx.arc(wx + 700, wy + 140, 46, 0, 6.3); ctx.set_source_rgba(1, 1, 0.9, clamp((tod - 0.6) * 3)); ctx.fill()
    rng = np.random.default_rng(4)                                    # ตึกเมือง
    x = wx
    while x < wx + ww:
        bw = rng.uniform(70, 150); bh = rng.uniform(180, 470)
        bcol = mixc(hexc("8fb3d9"), hexc("0c1430"), tod)
        ctx.rectangle(x, wy + wh - bh, bw - 8, bh); ctx.set_source_rgb(*bcol); ctx.fill()
        if tod > 0.55:
            for yy in np.arange(wy + wh - bh + 20, wy + wh - 20, 36):
                for xx in np.arange(x + 12, x + bw - 24, 26):
                    if rng.random() < 0.45:
                        ctx.rectangle(xx, yy, 12, 16); ctx.set_source_rgba(1, 0.88, 0.45, clamp((tod - 0.55) * 4)); ctx.fill()
        x += bw
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.rectangle(wx, wy, ww, wh); ctx.stroke()
    ctx.set_line_width(10)
    for k in (1, 2):
        ctx.move_to(wx + ww * k / 3, wy); ctx.line_to(wx + ww * k / 3, wy + wh); ctx.stroke()
    ctx.move_to(wx, wy + wh * 0.5); ctx.line_to(wx + ww, wy + wh * 0.5); ctx.stroke()
    # ไฟเพดาน + นาฬิกา
    ctx.rectangle(0, 0, W, 70); ctx.set_source_rgb(*mixc(hexc("eef2f7"), hexc("7d86a3"), tod)); ctx.fill()
    for lx in (220, 540, 860):
        rrect(ctx, lx - 90, 70, 180, 26, 8); fs(ctx, (1, 1, 0.94), 5)
    # พื้น
    floor = mixc(hexc("c9cfd8"), hexc("6e7590"), tod)
    ctx.rectangle(0, 1360, W, H - 1360); ctx.set_source_rgb(*floor); ctx.fill()
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3)
    for k in range(-6, 14):
        ctx.move_to(W / 2 + k * 40, 1360); ctx.line_to(W / 2 + k * 190, H); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.move_to(0, 1360); ctx.line_to(W, 1360); ctx.stroke()
    if tod > 0:                                                       # มืดลงทั้งห้อง
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.06, 0.2, 0.28 * tod); ctx.fill()


def plant(ctx, x, y, s=1.0, sway=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, a in enumerate((-40, -15, 10, 35)):
        ctx.save(); ctx.rotate(math.radians(a + sway * 4))
        ctx.move_to(0, -60); ctx.curve_to(-30, -150, 30, -190, 0, -230); ctx.curve_to(40, -170, 25, -110, 0, -60)
        fs(ctx, hexc("4caf50") if k % 2 else hexc("66c96a"), 5); ctx.restore()
    ctx.move_to(-55, -70); ctx.line_to(55, -70); ctx.line_to(40, 0); ctx.line_to(-40, 0); ctx.close_path(); fs(ctx, hexc("e07a3f"), 6)
    ctx.restore()


def chair(ctx, x, y, s=1.0, col=hexc("2d3142")):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -260, 120, 150, 24); fs(ctx, col, 6)
    ctx.rectangle(-70, -120, 140, 34); fs(ctx, col, 6)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.move_to(0, -86); ctx.line_to(0, -20); ctx.stroke()
    ctx.move_to(-60, -10); ctx.line_to(60, -10); ctx.stroke()
    for cx in (-60, 60): ctx.arc(cx, -4, 10, 0, 6.3); fs(ctx, INK, 3)
    ctx.restore()


def papers(ctx, x, y, n, w=150, tilt=0.0):
    for k in range(n):
        dx = math.sin(k * 1.7) * 6
        ctx.save(); ctx.translate(x + dx, y - k * 9); ctx.rotate(tilt + math.sin(k * 2.3) * 0.03)
        ctx.rectangle(-w / 2, -9, w, 9); fs(ctx, (1, 1, 1) if k % 2 else (0.95, 0.96, 0.98), 3); ctx.restore()


def cup(ctx, x, y, steam_t=None):
    ctx.move_to(x - 26, y - 60); ctx.line_to(x + 26, y - 60); ctx.line_to(x + 20, y); ctx.line_to(x - 20, y); ctx.close_path()
    fs(ctx, (1, 1, 1), 5); ctx.rectangle(x - 24, y - 44, 48, 16); ctx.set_source_rgb(*hexc("c8833f")); ctx.fill()
    ctx.arc(x + 30, y - 34, 14, -1.4, 1.4); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def desk(ctx, x, y, w, front=True):
    """y = ระดับโต๊ะ, front=True วาดหน้าโต๊ะทึบ (บังขาคน)"""
    ctx.rectangle(x - w / 2, y, w, 30); fs(ctx, hexc("d9dde6"), 7)
    if front:
        ctx.rectangle(x - w / 2 + 20, y + 30, w - 40, 1360 + 120 - y - 30); fs(ctx, hexc("aeb5c6"), 7)
        ctx.rectangle(x + w / 2 - 230, y + 70, 170, 90); fs(ctx, hexc("c4cad8"), 5)


def monitor(ctx, x, y, face=-1, glow=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(face, 1)
    ctx.rectangle(-20, -70, 40, 70); fs(ctx, hexc("3a3f50"), 5)
    ctx.move_to(-90, 0); ctx.line_to(90, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    rrect(ctx, -40, -290, 180, 230, 14); fs(ctx, hexc("2d3142"), 7)
    ctx.restore()
    if glow > 0:
        ctx.arc(x - 60 * face, y - 180, 160, 0, 6.3); ctx.set_source_rgba(0.6, 0.85, 1, 0.12 * glow); ctx.fill()


# ---------------------------------------------------------------- character rig
POSES = {
    "stand": dict(la=(8, 4), ra=(-8, -4), ll=(4, 0), rl=(-4, 0)),
    "point": dict(la=(8, 4), ra=(96, -6), ll=(10, 0), rl=(-12, 0)),
    "shock": dict(la=(115, 30), ra=(-115, -30), ll=(10, 0), rl=(-10, 0), lean=-8),
    "proud": dict(la=(60, 150), ra=(-60, -150), ll=(6, 0), rl=(-6, 0)),           # ถือกองเอกสารหน้าอก
    "hold_up": dict(la=(150, 25), ra=(-150, -25), ll=(14, 0), rl=(-14, 0)),    # แบกกองยักษ์เหนือหัว
    "drop": dict(la=(70, 80), ra=(-20, -10), ll=(4, 0), rl=(-4, 0)),
    "arms_crossed": dict(la=(50, 140), ra=(-50, -140), ll=(4, 0), rl=(-4, 0)),
    "type": dict(la=(50, 40), ra=(62, 32), ll=(90, -10), rl=(80, -20)),        # นั่งพิมพ์ (ขาถูกโต๊ะบัง)
    "reach": dict(la=(6, 2), ra=(92, -4), ll=(4, 0), rl=(-4, 0)),             # ยกมือขึ้น (ตอนนอน)
    "run": dict(la=(-50, -10), ra=(60, 110), ll=(40, -30), rl=(-40, -80), lean=10),
}


def pose_mix(a, b, u):
    out = {}
    for k in set(a) | set(b):
        va, vb = a.get(k, (0, 0) if k != "lean" else 0), b.get(k, (0, 0) if k != "lean" else 0)
        out[k] = tuple(lerp(p, q, u) for p, q in zip(va, vb)) if isinstance(va, tuple) else lerp(va, vb, u)
    return out


def character(ctx, x, y, who="work", pose="stand", expr="normal", face=1, s=1.6, talk=0.0, t=0.0, rot=0.0,
              bob=None, extra=None):
    P = POSES[pose] if isinstance(pose, str) else pose
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot)); ctx.scale(s * face, s)
    br = math.sin(t * 2 * math.pi * 0.6) * 3 if bob is None else bob
    ctx.translate(0, br); ctx.rotate(math.radians(P.get("lean", 0)) * 0.6)
    shirt, shirt_d, pants = (GREEN, GREEN_D, PANTS_W) if who == "work" else (BLUE, BLUE_D, PANTS_B)
    hip = (0, -175); sh_l, sh_r = (-44, -318), (44, -318)
    if abs(rot) < 1:                                                  # เงาตกพื้น
        ctx.save(); ctx.translate(0, -br + 6); ctx.scale(1, 0.18); ctx.arc(0, 0, 120, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0, 0, 0.1, 0.28); ctx.fill()
    # ขา
    for side, key in ((-1, "ll"), (1, "rl")):
        a1, a2 = P[key]; h0 = (hip[0] + side * 20, hip[1]); k = (h0[0] + vec(a1, 88)[0], h0[1] + vec(a1, 88)[1])
        f = (k[0] + vec(a1 + a2, 86)[0], k[1] + vec(a1 + a2, 86)[1])
        limb(ctx, [h0, k, f], pants, 30)
        ctx.save(); ctx.translate(*f); ctx.rotate(math.radians(-(a1 + a2)) * 0.5)
        ctx.scale(1, 0.55); ctx.arc(14, 0, 26, 0, 6.3); ctx.restore(); fs(ctx, INK, 3)
    # แขนหลัง
    def arm(side, key):
        a1, a2 = P[key]; s0 = sh_l if side < 0 else sh_r
        e = (s0[0] + vec(a1, 78)[0], s0[1] + vec(a1, 78)[1]); hnd = (e[0] + vec(a1 + a2, 74)[0], e[1] + vec(a1 + a2, 74)[1])
        if who == "work":                                          # แขนเสื้อสั้น + แขนก้านสีดำแบบภาพตัวอย่าง
            sl = (s0[0] + vec(a1, 30)[0], s0[1] + vec(a1, 30)[1])
            limb(ctx, [s0, e, hnd], INK, 14); limb(ctx, [s0, sl], shirt, 30)
        else:
            limb(ctx, [s0, e, hnd], shirt, 30)
        mitten(ctx, hnd, a1 + a2)
        return hnd
    hl = arm(-1, "la")
    # ลำตัว
    ctx.move_to(-62, -330); ctx.curve_to(-70, -260, -58, -200, -52, -165); ctx.line_to(52, -165)
    ctx.curve_to(58, -200, 70, -260, 62, -330); ctx.curve_to(30, -348, -30, -348, -62, -330); ctx.close_path()
    torso = ctx.copy_path(); fs(ctx, shirt, 7)
    ctx.save(); ctx.append_path(torso); ctx.clip()                     # เงาด้านมืด (cel shading) + แสงขอบ
    ctx.rectangle(18, -360, 80, 220); ctx.set_source_rgba(0, 0, 0.12, 0.22); ctx.fill()
    ctx.rectangle(-70, -360, 14, 220); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    ctx.restore()
    if who == "boss":                                                 # ปกเสื้อขาว + เนกไทแดง
        ctx.move_to(-24, -340); ctx.line_to(0, -280); ctx.line_to(24, -340); ctx.close_path(); fs(ctx, (1, 1, 1), 4)
        ctx.save(); ctx.translate(0, -322); ctx.rotate(math.sin(t * 5.5) * 0.07 + P.get("lean", 0) * -0.01); ctx.translate(0, 322)
        ctx.move_to(0, -328); ctx.line_to(-11, -310); ctx.line_to(-8, -235); ctx.line_to(0, -222); ctx.line_to(8, -235)
        ctx.line_to(11, -310); ctx.close_path(); fs(ctx, RED, 4); ctx.restore()
        ctx.move_to(-30, -336); ctx.line_to(-12, -250); ctx.set_source_rgb(*BLUE_D); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(30, -336); ctx.line_to(12, -250); ctx.stroke()
    else:
        ctx.move_to(-28, -338); ctx.curve_to(-10, -318, 10, -318, 28, -338); ctx.set_source_rgb(*shirt_d); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-54, -182, 108, 16); fs(ctx, INK, 3)                # เข็มขัด
    hr = arm(1, "ra")
    if extra: extra(ctx, hl, hr)
    # หัว
    ctx.save(); ctx.translate(0, -432); ctx.rotate(math.radians(P.get("lean", 0)) * 0.3 + clamp(talk) * math.sin(t * 9) * 0.05)
    ctx.arc(0, 0, 84, 0, 6.3); ctx.set_source_rgb(*SKIN); ctx.fill()
    ctx.save(); ctx.arc(0, 0, 84, 0, 6.3); ctx.clip()                  # เงาจันทร์เสี้ยวบนหัว
    ctx.arc(0, 0, 90, 0, 6.3); ctx.set_source_rgb(0.80, 0.84, 0.92); ctx.fill()
    ctx.arc(-16, -14, 86, 0, 6.3); ctx.set_source_rgb(*SKIN); ctx.fill()
    ctx.arc(-40, -42, 18, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.restore()
    ctx.arc(0, 0, 84, 0, 6.3); ctx.set_source_rgba(0, 0, 0, 0); ctx.fill_preserve(); fs(ctx, (1, 1, 1), 8) if False else None
    flat = list(ctx.copy_path_flat()); ink_path(ctx, flat); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    if who == "work":                                                 # ผมชี้สีดำ
        ctx.move_to(-84, -6)
        pts = [(-86, -34), (-96, -58), (-64, -60), (-62, -92), (-30, -78), (-14, -112), (10, -82), (38, -108), (46, -74),
               (82, -80), (74, -44), (90, -24), (84, -6)]
        for p in pts: ctx.line_to(*p)
        ctx.curve_to(60, -40, -60, -40, -84, -6); ctx.close_path(); fs(ctx, INK, 4)
    face_draw(ctx, expr, talk, t)
    ctx.restore()
    ctx.restore()


def face_draw(ctx, expr, talk, t):
    ex = 14                                                            # หน้าหันไปทางขวาเล็กน้อย
    L, R = (-26 + ex, -2), (28 + ex, -2)
    ctx.set_source_rgb(*INK)
    def dot(p, w=9, h=13): ctx.save(); ctx.translate(*p); ctx.scale(w, h); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.fill()
    def line(pts, w=6):
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]
        ctx.set_source_rgb(*INK); ctx.set_line_width(w); ctx.stroke()
    blink = (t % 3.7) < 0.1
    if expr in ("normal", "angry", "determined", "grin", "deadpan"):
        if blink: line([(L[0] - 9, L[1]), (L[0] + 9, L[1])]); line([(R[0] - 9, R[1]), (R[0] + 9, R[1])])
        elif expr == "deadpan": line([(L[0] - 12, L[1]), (L[0] + 12, L[1])], 7); line([(R[0] - 12, R[1]), (R[0] + 12, R[1])], 7); dot((L[0] + 3, L[1] + 6), 5, 5); dot((R[0] + 3, R[1] + 6), 5, 5)
        elif expr == "grin": line([(L[0] - 12, L[1] + 4), (L[0], L[1] - 2), (L[0] + 12, L[1] + 4)], 7); line([(R[0] - 12, R[1] + 4), (R[0], R[1] - 2), (R[0] + 12, R[1] + 4)], 7)
        else: dot(L); dot(R)
    if expr in ("angry", "determined", "grin"):
        line([(L[0] - 18, L[1] - 34), (L[0] + 12, L[1] - 20)], 9); line([(R[0] + 18, R[1] - 34), (R[0] - 12, R[1] - 20)], 9)
    if expr == "shock":
        for p in (L, R):
            ctx.arc(p[0], p[1] - 4, 17, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            dot((p[0] + 2, p[1] - 2), 5, 6)
        line([(L[0] - 14, L[1] - 40), (L[0] + 10, L[1] - 46)], 6); line([(R[0] - 10, R[1] - 46), (R[0] + 14, R[1] - 40)], 6)
    if expr in ("happy", "calm"):
        for p in (L, R):
            if expr == "happy": line([(p[0] - 12, p[1] + 4), (p[0], p[1] - 9), (p[0] + 12, p[1] + 4)], 7)
            else: line([(p[0] - 12, p[1] - 2), (p[0], p[1] + 6), (p[0] + 12, p[1] - 2)], 6)
    if expr in ("dizzy",):
        for p in (L, R):
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.move_to(*p)
            for k in range(1, 40):
                a = k * 0.45 + t * 6; r = k * 0.42; ctx.line_to(p[0] + r * math.cos(a), p[1] + r * math.sin(a))
            ctx.stroke()
    if expr == "tired":
        for p in (L, R):
            line([(p[0] - 12, p[1] - 4), (p[0] + 12, p[1] - 4)], 6); dot((p[0], p[1] + 2), 6, 6)
    # ปาก
    mx, my = 16, 38
    o = clamp(talk)
    if expr in ("angry", "determined") or (expr in ("shock", "happy", "grin") ):
        base = {"angry": 0.7, "determined": 0.35, "shock": 0.8, "happy": 0.6, "grin": 0.3}[expr]
        oo = max(base * (0.4 if talk == 0 else 0.6), o)
        if expr == "grin":
            ctx.move_to(mx - 34, my - 8); ctx.curve_to(mx - 10, my + 26, mx + 20, my + 26, mx + 38, my - 12); ctx.close_path(); fs(ctx, (1, 1, 1), 5)
            ctx.move_to(mx - 30, my - 2); ctx.line_to(mx + 34, my - 4); ctx.set_line_width(3); ctx.stroke(); return
        ctx.save(); ctx.translate(mx, my + 4); ctx.scale(28 if expr != "shock" else 20, 6 + 30 * oo)
        ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); fs(ctx, hexc("5a1a22"), 5)
        if oo > 0.3:
            ctx.save(); ctx.translate(mx, my + 4 + 14 * oo); ctx.scale(16, 8 * oo); ctx.arc(0, 0, 1, 0, 3.14); ctx.restore()
            ctx.set_source_rgb(*hexc("ff6b7a")); ctx.fill()
        if expr == "angry":
            ctx.rectangle(mx - 20, my + 4 - (6 + 30 * oo) + 2, 40, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif expr in ("calm",):
        line([(mx - 14, my), (mx, my + 6), (mx + 14, my)], 5) if o < 0.2 else None
        if o >= 0.2:
            ctx.save(); ctx.translate(mx, my + 2); ctx.scale(14, 4 + 14 * o); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); fs(ctx, hexc("5a1a22"), 4)
    elif expr in ("dizzy", "tired"):
        if o > 0.15:
            ctx.save(); ctx.translate(mx, my + 4); ctx.scale(16, 4 + 16 * o); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); fs(ctx, hexc("5a1a22"), 4)
        else:
            line([(mx - 20, my + 4), (mx - 8, my - 2), (mx + 4, my + 6), (mx + 18, my - 2)], 5)
    else:  # normal / deadpan
        if o > 0.15:
            ctx.save(); ctx.translate(mx, my + 4); ctx.scale(18, 4 + 18 * o); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); fs(ctx, hexc("5a1a22"), 4)
        else:
            line([(mx - 14, my + 2), (mx + 14, my + 2)] if expr == "deadpan" else [(mx - 14, my), (mx, my + 5), (mx + 14, my)], 6)


# ---------------------------------------------------------------- effects
def sweat(ctx, x, y, s=1.0, t=0.0, n=2):
    for k in range(n):
        u = ((t * 1.3 + k * 0.5) % 1.0)
        px, py = x + k * 34 * s, y + u * 60 * s
        ctx.save(); ctx.translate(px, py); ctx.scale(s, s)
        ctx.move_to(0, -26); ctx.curve_to(16, -2, 14, 16, 0, 16); ctx.curve_to(-14, 16, -16, -2, 0, -26); ctx.close_path()
        ctx.restore(); fs(ctx, SWEAT, 4)


def bang(ctx, x, y, s=1.0, rot=-0.2, col=RED):
    """เครื่องหมาย !! สีแดง"""
    if s <= 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for dx in (0, 36):
        ctx.move_to(dx - 10, -70); ctx.line_to(dx + 10, -70); ctx.line_to(dx + 5, -10); ctx.line_to(dx - 5, -10); ctx.close_path(); fs(ctx, col, 4)
        ctx.arc(dx, 8, 9, 0, 6.3); fs(ctx, col, 4)
    ctx.restore()


def pop_lines(ctx, x, y, s=1.0, rot=0.0, col=YEL):
    if s <= 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k, a in enumerate((-0.5, 0, 0.5)):
        ctx.save(); ctx.rotate(a); ctx.move_to(0, -30); ctx.line_to(14, -90); ctx.line_to(-6, -90); ctx.close_path(); fs(ctx, col, 4); ctx.restore()
    ctx.restore()


def swirl(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.45); ctx.rotate(t * 5)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6)
    for k in range(3):
        ctx.arc(0, 0, 30 + k * 22, k, k + 4.2); ctx.stroke()
    ctx.restore()


def speed_lines(ctx, t, a=0.5):
    rng = np.random.default_rng(int(t * 12))
    ctx.set_source_rgba(1, 1, 1, a);
    for _ in range(26):
        ang = rng.uniform(0, 6.28); r0 = rng.uniform(560, 700)
        ctx.move_to(W / 2 + r0 * math.cos(ang), H / 2 + r0 * math.sin(ang))
        ctx.line_to(W / 2 + 1500 * math.cos(ang + 0.02), H / 2 + 1500 * math.sin(ang + 0.02))
        ctx.line_to(W / 2 + 1500 * math.cos(ang - 0.02), H / 2 + 1500 * math.sin(ang - 0.02)); ctx.close_path(); ctx.fill()


def flying_paper(ctx, t, t0, n=14, cx=540, cy=1350, spread=1.0):
    if t < t0: return
    u = t - t0; rng = np.random.default_rng(9)
    for k in range(n):
        vx = rng.uniform(-700, 700) * spread; vy = rng.uniform(-1200, -500); spin = rng.uniform(-6, 6)
        x = cx + vx * u; y = cy + vy * u + 1300 * u * u * 0.5
        y = min(y, 1700 + k * 8)
        ctx.save(); ctx.translate(x, y); ctx.rotate(spin * min(u, 1.2))
        ctx.rectangle(-44, -58, 88, 116); fs(ctx, (1, 1, 1), 4)
        for j in range(4):
            ctx.move_to(-30, -36 + j * 22); ctx.line_to(30, -36 + j * 22); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()


# ---------------------------------------------------------------- script
# (สปีกเกอร์, คำพูด (ส่งเข้าเสียงพากย์), ข้อความในลูกโป่ง, ตำแหน่งลูกโป่ง (x,y), หาง (dx,dy))
SHOTS = [
    dict(name="order", min=4.6, lead=0.95, lines=[("BOSS", "งานนี้ด่วนมาก! ต้องเสร็จวันนี้!", "งานนี้ด่วนมาก!\nต้องเสร็จวันนี้!", (400, 330), (-1, 1))],
         sfx=[(0.15, "whoosh"), (0.75, "impact")]),
    dict(name="rush", min=3.6, lines=[("WORK", "ครับ! ผมจะรีบทำให้เสร็จครับ!", "ครับ!\nผมจะรีบทำให้เสร็จครับ!", (540, 330), (-1, 1))],
         sfx=[(0.1, "swish")]),
    dict(name="timelapse", min=3.4, lines=[("NARR", "แปดชั่วโมงต่อมา...", "8 ชั่วโมงต่อมา...", (540, 300), None)],
         sfx=[(0.2, "whoosh")]),
    dict(name="done", min=3.4, lines=[("WORK", "เสร็จแล้วครับ!", "เสร็จแล้วครับ!", (330, 380), (-1, 1))], sfx=[(0.2, "sparkle")]),
    dict(name="more", min=5.0, lines=[("BOSS", "ดีมาก! ต่อไปอีกสิบงานนะ เอาด่วนเหมือนเดิม!", "ดีมาก! ต่อไปอีก 10 งานนะ\nเอาด่วนเหมือนเดิม!", (560, 300), (1, 1))],
         sfx=[(0.0, "sting2")]),
    dict(name="collapse", min=4.6, lines=[("WORK", "ชีวิตผม... เหลืออะไรบ้างเนี่ย...", "ชีวิตผม...\nเหลืออะไรบ้างเนี่ย...", (540, 420), (0, 1))],
         sfx=[(0.25, "whoosh"), (0.75, "thud")]),
    dict(name="resign", min=6.2, lines=[("WORK", "หัวหน้าครับ... ผมขอลาไปเกิดใหม่ได้ไหมครับ?", "หัวหน้าครับ...\nผมขอลาไปเกิดใหม่\nได้ไหมครับ?", (360, 330), (-1, 1)),
                                        ("BOSS", "ได้! แต่ส่งงานก่อนนะ!", "ได้!\nแต่ส่งงานก่อนนะ!", (720, 620), (1, 1))],
         sfx=[]),
    dict(name="outro", min=3.6, lines=[("NARR", "ใครเคยโดนแบบนี้บ้าง? คอมเมนต์บอกหน่อย!", None, None, None)], sfx=[(0.0, "pop")]),
]
LEAD, GAP, TAIL = 0.45, 0.3, 0.9


def build():
    neural_voice.install()
    t = 0.0
    for S in SHOTS:
        a = S.get("lead", LEAD); S["L"] = []
        for spk, say, txt, pos, tail in S["lines"]:
            clip = M.voice(spk, say)
            hop = SR // 30; env = np.array([np.sqrt(np.mean(clip[i:i + hop] ** 2)) for i in range(0, len(clip), hop)])
            env = np.clip(env / (np.percentile(env, 90) + 1e-6), 0, 1.2)
            S["L"].append(dict(spk=spk, a=a, b=a + len(clip) / SR, clip=clip, txt=txt, pos=pos, tail=tail, env=env))
            a += len(clip) / SR + GAP
        S["D"] = max(S["min"], a - GAP + TAIL) + S.get("hold", 0)   # hold = เวลานิ่งท้ายช็อต (เช่น นับถอยหลังให้คนดูคิด)
        if S["name"] == "resign": S["D"] += 1.4               # ค้างมุกท้าย
        S["start"] = t; t += S["D"]
    return t


def talking(S, spk, t):
    for L in S["L"]:
        if L["spk"] == spk and L["a"] <= t <= L["b"]:
            i = int((t - L["a"]) * 30); e = L["env"]
            return float(np.mean(e[max(0, i - 1): i + 2])) if len(e) else 0.0
    return 0.0


# ---------------------------------------------------------------- scenes
def sc_order(ctx, t, S):
    office_bg(ctx, 0.0, t);
    bx = lerp(-260, 330, ease_out(seg(t, 0.1, 0.7)))
    arrive = seg(t, 0.6, 0.9)
    pose = pose_mix(POSES["run"], POSES["point"], smooth(arrive))
    character(ctx, bx, 1640, "boss", pose, "angry", 1, 1.55, talking(S, "BOSS", t), t, bob=0 if arrive < 1 else None)
    ws = seg(t, 0.75, 1.0)
    character(ctx, 735, 1640, "work", pose_mix(POSES["stand"], POSES["shock"], smooth(ws)), "shock" if ws > 0.3 else "normal", -1, 1.5, 0, t)
    if t > 0.8:
        bang(ctx, 180, 760, 1.0 * back_out(seg(t, 0.8, 1.0))); pop_lines(ctx, 560, 900, 0.8 * back_out(seg(t, 0.85, 1.05)), 0.9)
        sweat(ctx, 820, 870, 1.0, t)
    if t < 0.75: speed_lines(ctx, t, 0.35)


def sc_rush(ctx, t, S, timelapse=False):
    tod = smooth(seg(t, 0.4, S["D"] - 0.5)) if timelapse else 0.15
    office_bg(ctx, tod, t);
   
    hands = POSES["type"].copy(); bob = math.sin(t * 40) * 6
    hands = dict(hands); hands["la"] = (50 + bob, 40 - bob); hands["ra"] = (62 - bob, 32 + bob)
    character(ctx, 380, 1600, "work", hands, "determined", 1, 1.5, talking(S, "WORK", t), t, bob=math.sin(t * 20) * 2)
    desk(ctx, 600, 1240, 1000)
    monitor(ctx, 800, 1240, -1, 1.0)
    ctx.rectangle(520, 1222, 190, 18); fs(ctx, hexc("3a3f50"), 4)  # คีย์บอร์ด
    n = 4 + int(30 * seg(t, 0.3, S["D"])) if timelapse else 6
    papers(ctx, 220, 1236, n, 150); papers(ctx, 960, 1236, n // 2 + 3, 130)
    cups = 1 + int(4 * seg(t, 0.2, S["D"] - 0.4)) if timelapse else 1
    for k in range(cups): cup(ctx, 420 + k * 62, 1236)
    sweat(ctx, 520, 860, 1.0, t, 3)
    if timelapse:
        speed_lines(ctx, t, 0.25)
        clk = (lerp(0, 8 * 2 * math.pi, seg(t, 0.3, S["D"] - 0.3)))
        ctx.arc(170, 1060, 70, 0, 6.3); fs(ctx, (1, 1, 1), 7)
        ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.move_to(170, 1060); ctx.line_to(170 + 50 * math.sin(clk), 1060 - 50 * math.cos(clk)); ctx.stroke()
        ctx.set_line_width(9); ctx.move_to(170, 1060); ctx.line_to(170 + 32 * math.sin(clk / 12), 1060 - 32 * math.cos(clk / 12)); ctx.stroke()


def hold_stack(n, w=170):
    def f(ctx, hl, hr):
        cx = (hl[0] + hr[0]) / 2; cy = max(hl[1], hr[1]) + 75
        papers(ctx, cx, cy, n, w)
    return f


def sc_done(ctx, t, S):
    office_bg(ctx, 1.0, t);
    character(ctx, 340, 1640, "work", "proud", "happy", 1, 1.5, talking(S, "WORK", t), t, extra=hold_stack(12, 150))
    character(ctx, 790, 1640, "boss", "arms_crossed", "calm", -1, 1.55, 0, t)
    for k, (x, y, r) in enumerate(((150, 860, -0.6), (560, 850, 0.6))):
        pop_lines(ctx, x, y, 0.8 * back_out(seg(t, 0.3 + k * 0.1, 0.6 + k * 0.1)), r)


def sc_more(ctx, t, S):
    office_bg(ctx, 1.0, t);
    fall = seg(t, 1.4, 1.75)
    ny = lerp(-900, 0, ease_out(fall) if fall < 1 else 1)
    shake = (math.sin(t * 90) * 16 * (1 - seg(t, 1.75, 2.2))) if t > 1.75 else 0
    ctx.save(); ctx.translate(0, shake)
    character(ctx, 330, 1640, "work", "hold_up" if t > 1.6 else "proud", "shock" if t > 1.7 else "happy", 1, 1.5, 0, t,
              extra=None)
    # กองเอกสารยักษ์ "10"
    sx, sy = 330, 868 + ny
    if t > 1.35:
        papers(ctx, sx, sy, 46, 230)
        lbl = big_text("10", 150, fill=(220, 30, 40), stroke=(255, 255, 255), sw=10)
        blit(ctx, lbl, sx + 150, sy - 280, 1.0, 1.0, 0.15)
    character(ctx, 800, 1640, "boss", "drop" if t > 1.3 else "stand", "grin", -1, 1.55, talking(S, "BOSS", t), t)
    if t > 1.75:
        bang(ctx, 80, 640, 1.1 * back_out(seg(t, 1.75, 1.95))); sweat(ctx, 450, 820, 1.0, t, 3)
    ctx.restore()


def sc_collapse(ctx, t, S):
    office_bg(ctx, 1.0, t);
    fall = ease_out(seg(t, 0.25, 0.75)); rot = lerp(0, -88, fall)
    fx0 = 860
    character(ctx, fx0, 1660, "work", pose_mix(POSES["shock"], POSES["stand"], fall), "dizzy" if t > 0.7 else "shock", 1, 1.5,
              talking(S, "WORK", t) * 0.6, t, rot=rot)
    flying_paper(ctx, t, 0.3, 16, 540, 1450)
    if t > 0.8:
        r = math.radians(rot); hx = fx0 + 1.5 * 432 * math.sin(r); hy = 1660 - 1.5 * 432 * math.cos(r)
        swirl(ctx, hx, hy - 150, t, 1.4)


def sc_resign(ctx, t, S):
    office_bg(ctx, 1.0, t);
    papers(ctx, 760, 1800, 8, 170, 0.05); papers(ctx, 420, 1830, 5, 150, -0.08)
    reach = smooth(seg(t, 0.3, 0.8))
    P = pose_mix(POSES["stand"], POSES["reach"], reach)
    character(ctx, 690, 1700, "work", P, "tired", 1, 1.3, talking(S, "WORK", t), t, rot=-88)
    b = S["L"][1]
    boss_talk = talking(S, "BOSS", t)
    held = lambda ctx, hl, hr: (ctx.rectangle(hr[0] - 40, hr[1] - 60, 80, 100), fs(ctx, (1, 1, 1), 4))
    character(ctx, 860, 1640, "boss", "stand" if t < b["a"] else "point", "deadpan" if t < b["a"] else "angry", -1, 1.45, boss_talk, t, extra=held)
    if t > b["b"] + 0.1:                                               # มุกจบ: ซูม + ตัวหนังสือ
        u = back_out(seg(t, b["b"] + 0.1, b["b"] + 0.4))
        blit(ctx, big_text("โอ๊ย...", 110, fill=(255, 255, 255)), 330, 1380, u, 1.0, -0.1)


def sc_outro(ctx, t, S):
    office_bg(ctx, 0.0, t)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.05, 0.1, 0.55); ctx.fill()
    character(ctx, 330, 1700, "work", "proud", "tired", 1, 1.2, 0, t)
    character(ctx, 790, 1700, "boss", "arms_crossed", "grin", -1, 1.25, 0, t)
    u = back_out(seg(t, 0.1, 0.5))
    blit(ctx, big_text("ใครเคยโดน\nแบบนี้บ้าง?", 120, fill=(255, 220, 60)), 540, 600, u)
    u2 = back_out(seg(t, 0.8, 1.2))
    blit(ctx, big_text("คอมเมนต์บอกหน่อย!", 76), 540, 900, u2)


SCENES = dict(order=sc_order, rush=sc_rush, timelapse=lambda c, t, S: sc_rush(c, t, S, True), done=sc_done, more=sc_more,
              collapse=sc_collapse, resign=sc_resign, outro=sc_outro)
CAMS = dict(order=(1.18, 1.28), rush=(1.35, 1.22), timelapse=(1.2, 1.2), done=(1.2, 1.28), more=(1.15, 1.2),
            collapse=(1.15, 1.25), resign=(1.12, 1.2), outro=(1.0, 1.0))


# กล้องหลายมุมต่อช็อต: (เวลา, ซูม, cx, cy, เอียง°, ตัดชน?) — เวลา = สัดส่วนของช็อต หรือ "a0"/"b0"/"a1"/"b1"+offset (จังหวะบทพูด)
SHOTCAM = dict(
    order=[(0, 1.12, 540, 1150, 0, 0), (0.75, 1.15, 540, 1120, 0, 0), ("a0", 1.7, 380, 1010, 0, 1), ("b0", 1.82, 400, 1000, 0, 0),
           ("b0+0.1", 1.9, 720, 1010, -7, 1), (1, 2.0, 720, 1010, -7, 0)],
    rush=[(0, 1.3, 520, 1150, 0, 0), ("a0", 1.6, 430, 1000, 0, 1), ("b0", 1.7, 440, 1000, 0, 0), ("b0+0.1", 2.4, 620, 1235, 4, 1), (1, 2.6, 620, 1235, 4, 0)],
    timelapse=[(0, 1.15, 540, 1120, 0, 0), (1, 1.3, 500, 1100, 0, 0)],
    done=[(0, 1.15, 560, 1150, 0, 0), ("a0", 1.7, 350, 1010, 0, 1), ("b0", 1.75, 350, 1010, 0, 0), ("b0+0.15", 1.8, 790, 1010, 0, 1), (1, 1.9, 790, 1010, 0, 0)],
    more=[(0, 1.15, 560, 1150, 0, 0), ("a0", 1.75, 790, 990, 0, 1), (1.3, 1.8, 790, 990, 0, 0), (1.31, 1.1, 540, 1050, 0, 1),
          (2.3, 1.15, 540, 1050, 0, 0), (2.31, 1.8, 330, 960, -6, 1), (1, 1.95, 330, 960, -6, 0)],
    collapse=[(0, 1.15, 600, 1250, 0, 0), (0.8, 1.2, 600, 1250, 0, 0), (0.81, 1.7, 280, 1580, 8, 1), (1, 1.85, 280, 1580, 8, 0)],
    resign=[(0, 1.12, 540, 1250, 0, 0), ("a0", 1.6, 300, 1560, 0, 1), ("b0", 1.65, 300, 1560, 0, 0), ("a1", 1.75, 860, 1020, 0, 1),
            ("b1+0.1", 1.8, 860, 1020, 0, 0), ("b1+0.15", 2.2, 860, 1010, 5, 1), (1, 2.3, 860, 1010, 5, 0)],
    outro=[(0, 1.0, 540, 1056, 0, 0), (1, 1.0, 540, 1056, 0, 0)],
)
IMPACT = dict(order=[0.75], more=[1.75], collapse=[0.75])


def _ct(v, S):
    if isinstance(v, str):
        k, off = (v.split("+") + ["0"])[:2]; L = S["L"][int(k[1])]; return (L["a"] if k[0] == "a" else L["b"]) + float(off)
    return v * S["D"] if v <= 1 else v


def camera(S, t):
    ks = sorted((_ct(k[0], S),) + tuple(k[1:]) for k in SHOTCAM[S["name"]])
    if t <= ks[0][0]: return ks[0][1:5]
    for a, b in zip(ks, ks[1:]):
        if a[0] <= t < b[0]:
            if b[5]: return a[1:5] if t < b[0] else b[1:5]
            u = smooth((t - a[0]) / max(1e-3, b[0] - a[0])); return tuple(x + (y - x) * u for x, y in zip(a[1:5], b[1:5]))
    return ks[-1][1:5]


def frame(ctx, T, tl):
    S = next((s for s in tl if s["start"] <= T < s["start"] + s["D"]), tl[-1]); t = T - S["start"]
    z, cx, cy, rot = camera(S, t); BOIL[0] = int(T * 8)
    ctx.save(); ctx.translate(W / 2, H * 0.55); ctx.rotate(math.radians(rot)); ctx.scale(z, z); ctx.translate(-cx, -cy)
    S["_impact"] = any(0 <= t - it < 0.07 for it in IMPACT.get(S["name"], []))
    SCENES[S["name"]](ctx, t, S)
    ctx.restore()
    for L in S["L"]:                                                   # ลูกโป่งคำพูด (screen space)
        if not L["txt"] or t < L["a"] - 0.12: continue
        if S["name"] == "timelapse" or L["tail"] is None:      # ไม่มีหาง = กล่องคำบรรยาย
            s = bubble_surf(L["txt"], 64, "box"); blit(ctx, s, L["pos"][0], L["pos"][1], back_out(seg(t, L["a"] - 0.12, L["a"] + 0.1))); continue
        s = bubble_surf(L["txt"], 56, "speech", L["tail"])
        blit(ctx, s, L["pos"][0], L["pos"][1], back_out(seg(t, L["a"] - 0.12, L["a"] + 0.1)))
    if t < 0.12 and S is not tl[0]:                                    # แฟลชตัดฉาก
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 1 - t / 0.12); ctx.fill()
    ctx.rectangle(0, 0, W * T / tl[-1]["end"], 12); ctx.set_source_rgb(*YEL); ctx.fill()   # แถบความคืบหน้า


# ---------------------------------------------------------------- audio
def typing(dur):
    n = int(dur * SR); out = np.zeros(n); rng = np.random.default_rng(2); t = 0.0
    while t < dur - 0.05:
        k = int(t * SR); m = int(0.03 * SR); e = np.exp(-np.arange(m) / (0.004 * SR))
        out[k:k + m] += rng.standard_normal(m) * e * rng.uniform(0.15, 0.3); t += rng.uniform(0.05, 0.11)
    return out


def ks(f, d, amp=0.3):
    n = int(d * SR); p = int(SR / f); buf = np.random.default_rng(int(f)).uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * amp


def music(dur):
    """เพลงตลกเบาๆ: เบสดีดสลับคอร์ด C-Am-F-G 116 bpm"""
    beat = 60 / 116; n = int(dur * SR); out = np.zeros(n)
    prog = [(130.8, 261.6, 329.6), (110.0, 220.0, 261.6), (87.3, 174.6, 220.0), (98.0, 196.0, 246.9)]
    notes = {}
    b = 0
    while b * beat < dur:
        root, a, c = prog[(b // 4) % 4]; f = root if b % 2 == 0 else root * 1.5
        key = (round(f, 1), 0.4)
        if key not in notes: notes[key] = ks(f, 0.4, 0.35)
        s0 = int(b * beat * SR); x = notes[key][: n - s0]; out[s0:s0 + len(x)] += x
        if b % 2 == 1:
            for ff in (a, c):
                k2 = (round(ff, 1), 0.25)
                if k2 not in notes: notes[k2] = ks(ff, 0.25, 0.12)
                s1 = int((b * beat + beat * 0.5) * SR); y = notes[k2][: max(0, n - s1)]; out[s1:s1 + len(y)] += y
        b += 1
    return out


def mix_audio(tl, total):
    n = int((total + 0.5) * SR); vo = np.zeros(n); fx = np.zeros(n)
    for S in tl:
        for L in S["L"]:
            s0 = int((S["start"] + L["a"]) * SR); vo[s0:s0 + len(L["clip"])] += L["clip"][: n - s0]
            if L["txt"]:
                p = M.SFX("pop"); s1 = int((S["start"] + L["a"] - 0.1) * SR); fx[s1:s1 + len(p)] += p[: n - s1] * 0.5
        for ft, name in S["sfx"]:
            x = M.SFX(name); x = x * min(1.0, 0.35 / (np.abs(x).max() + 1e-9))
            s0 = int((S["start"] + ft) * SR); fx[s0:s0 + len(x)] += x[: n - s0]
        if S["name"] in ("rush", "timelapse") or S.get("typing"):
            x = typing(S["D"]) * 0.5; s0 = int(S["start"] * SR); fx[s0:s0 + len(x)] += x[: n - s0]
        if S["name"] == "more":
            x = M.SFX("thud"); x = x * 0.4 / (np.abs(x).max() + 1e-9); s0 = int((S["start"] + 1.75) * SR); fx[s0:s0 + len(x)] += x[: n - s0]
        if S["name"] == "resign":
            x = M.SFX("sting"); x = x * 0.3 / (np.abs(x).max() + 1e-9); s0 = int((S["start"] + S["L"][1]["b"] + 0.1) * SR); fx[s0:s0 + len(x)] += x[: n - s0]
    bgm = music(total + 0.5)
    act = np.convolve((np.abs(vo) > 0.01).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    duck = 1 - 0.6 * np.clip(act * 3, 0, 1)
    fade = np.minimum(1, (n - np.arange(n)) / (0.8 * SR))
    m = (vo * 1.15 + fx * 0.6 * (1 - 0.5 * np.clip(act * 3, 0, 1)) + bgm * 0.22 * duck) * fade
    m = np.tanh(m * 1.1) * 0.92
    path = os.path.join(BUILD, "mix.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    return path


_VIG = None
_GRAIN = None
def post(surf, tl, T):
    """เกรนฟิล์ม + ขอบจอมืด + เฟรมกระแทก (กลับสีขาวดำ) ตอนจังหวะหนัก"""
    global _VIG, _GRAIN
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4).astype(np.int16)
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.5) / (H * 0.62)) ** 2)
        _VIG = (1 - 0.32 * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None]
        _GRAIN = [np.random.default_rng(k).integers(-7, 8, (H, W, 1)).astype(np.int16) for k in range(6)]
    S = next((s for s in tl if s["start"] <= T < s["start"] + s["D"]), tl[-1])
    if S.get("_impact"):
        g = a[..., :3].mean(2, keepdims=True); a[..., :3] = np.where(g > 140, 0, 255)
    a[..., :3] = a[..., :3] * _VIG + _GRAIN[int(T * 24) % 6]
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


# ---------------------------------------------------------------- main
def main():
    total = build(); tl = SHOTS; tl[-1]["end"] = total
    print(f"timeline {total:.1f}s (final {total / SPEEDUP:.1f}s)", flush=True)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    if "--preview" in sys.argv:
        for S in tl:
            for k, u in enumerate((0.1, 0.35, 0.6, 0.9)):
                T0 = S["start"] + S["D"] * u; frame(ctx, T0, tl); surf.flush(); b = np.frombuffer(post(surf, tl, T0), np.uint8).reshape(H, W, 4)[..., :3][..., ::-1]; Image.fromarray(b.copy()).save(os.path.join(BUILD, f"prev_{S['name']}_{k}.png"))
        files = [os.path.join(BUILD, f"prev_{S['name']}_{k}.png") for S in tl for k in range(4)]
        th = [Image.open(f).resize((216, 384)) for f in files]; cols = 8; rows = (len(th) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 220, rows * 388), "white")
        for i, im in enumerate(th): sheet.paste(im, ((i % cols) * 220 + 2, (i // cols) * 388 + 2))
        sheet.save(os.path.join(BUILD, "contact_sheet.png"))
        print("previews ->", BUILD, "| contact sheet ->", os.path.join(BUILD, "contact_sheet.png")); return
    wav = mix_audio(tl, total)
    raw = os.path.join(BUILD, "video_1x.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-shortest", raw], stdin=subprocess.PIPE)
    nf = int(total * FPS)
    for i in range(nf):
        frame(ctx, i / FPS, tl); surf.flush(); p.stdin.write(post(surf, tl, i / FPS))
        if i % 150 == 0: print(f"  frame {i}/{nf}", flush=True)
    p.stdin.close(); p.wait()
    dst = os.path.join(OUT, OUT_NAME)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "25", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    print("final ->", dst)


def run(out_name, build_name=None, **episode):
    """ใช้จากไฟล์ตอนใหม่: from make_office_v3 import *  แล้ว run("ep02.mp4", SHOTS=..., SCENES=..., SHOTCAM=..., IMPACT=...)"""
    global BUILD, OUT_NAME
    OUT_NAME = out_name
    BUILD = os.path.join(HERE, build_name or "build_" + os.path.splitext(out_name)[0]); os.makedirs(BUILD, exist_ok=True)
    g = globals()
    for k, v in episode.items():
        if k == "SCENES": g["SCENES"] = {**g["SCENES"], **v}
        elif k == "SHOTCAM": g["SHOTCAM"] = {**g["SHOTCAM"], **v}
        elif k == "IMPACT": g["IMPACT"] = {**g["IMPACT"], **v}
        else: g[k] = v
    main()


if __name__ == "__main__":
    main()
