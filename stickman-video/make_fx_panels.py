#!/usr/bin/env python3
"""ช่องเอฟเฟกต์มังงะ (ไม่ใช้โควต้า AI): เส้นสปีด + ประกายดาบ วาดด้วยโค้ด
    python3 make_fx_panels.py ep03
  - 10_block.png : ภาพ 09_claw + ใบดาบขาวพาดเฉียง + ประกายไฟตรงจุดปะทะ
  - 17_slash.png : พื้นดำ + เส้นสปีดรัศมี + รอยฟันขาวใหญ่
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "ep03")
rng = np.random.default_rng(3)


def radial(im, cx, cy, n=160, inner=0.18, col=255, width=(2, 7)):
    d = ImageDraw.Draw(im); W, H = im.size; R = math.hypot(W, H)
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi); r0 = R * rng.uniform(inner, inner + 0.15)
        w = rng.uniform(*width)
        p0 = (cx + r0 * math.cos(a), cy + r0 * math.sin(a)); p1 = (cx + R * math.cos(a), cy + R * math.sin(a))
        a2 = a + w / R * 6
        p2 = (cx + R * math.cos(a2), cy + R * math.sin(a2))
        d.polygon([p0, p1, p2], fill=col)


def streak(size, p0, p1, w):
    """แถบแสงขาวเรียวสองปลาย + glow"""
    W, H = size; m = Image.new("L", size, 0); d = ImageDraw.Draw(m)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); nx, ny = -math.sin(ang), math.cos(ang)
    mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    d.polygon([p0, (mid[0] + nx * w, mid[1] + ny * w), p1, (mid[0] - nx * w * 0.4, mid[1] - ny * w * 0.4)], fill=255)
    glow = m.filter(ImageFilter.GaussianBlur(w * 1.2))
    return Image.fromarray(np.maximum(np.asarray(m), (np.asarray(glow) * 1.6).clip(0, 255).astype(np.uint8)))


def sparks(im, cx, cy, n=60, L=(40, 260)):
    d = ImageDraw.Draw(im)
    for _ in range(n):
        a = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(10, 50); r1 = r0 + rng.uniform(*L)
        d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))],
               fill=255, width=int(rng.uniform(2, 6)))
    g = Image.new("L", im.size, 0); ImageDraw.Draw(g).ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=255)
    return Image.fromarray(np.maximum(np.asarray(im), np.asarray(g.filter(ImageFilter.GaussianBlur(45)))))


def block():
    base = Image.open(os.path.join(D, "09_claw.png")).convert("L")
    W, H = base.size
    im = Image.fromarray((np.asarray(base) * 0.55).astype(np.uint8))           # มืดลงให้ดาบเด่น
    cx, cy = int(W * 0.5), int(H * 0.42)
    s = streak((W, H), (-W * 0.1, H * 0.95), (W * 1.1, H * 0.05), 34)
    im = Image.fromarray(np.maximum(np.asarray(im), np.asarray(s)))
    im = sparks(im, cx, cy, 80)
    im.save(os.path.join(D, "10_block.png"))


def slash():
    W, H = Image.open(os.path.join(D, "09_claw.png")).size
    im = Image.new("L", (W, H), 0)
    radial(im, W * 0.5, H * 0.5, 220, 0.12, 200)
    s = streak((W, H), (-W * 0.2, H * 0.85), (W * 1.2, H * 0.12), 70)
    im = Image.fromarray(np.maximum(np.asarray(im), np.asarray(s)))
    d = ImageDraw.Draw(im)
    for _ in range(500):                                                       # สายฝน
        x, y = rng.uniform(0, W), rng.uniform(0, H); d.line([(x, y), (x - 6, y + 40)], fill=int(rng.uniform(90, 200)), width=2)
    im.save(os.path.join(D, "17_slash.png"))


if __name__ == "__main__":
    block(); slash(); print("fx panels ->", D)
