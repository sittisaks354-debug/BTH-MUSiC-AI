#!/usr/bin/env python3
"""ตัดคอมิก 6 ช่อง (3x2) ออกเป็นภาพแยก แล้วขยายให้คมด้วย AI (Real-ESRGAN anime, ฟรี/โอเพนซอร์ส, รันบน CPU ผ่าน ncnn)

    python3 upscale_panels.py office_src/sample.jpg office_src
ผลลัพธ์: office_src/p1.png ... p6.png (ขยาย 4 เท่า)
"""
import os, sys
import numpy as np
import ncnn
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, "models", "realesrgan-x4plus-anime")


def find_cuts(a, axis, n):
    """หาเส้นขอบช่อง (แถว/คอลัมน์ที่มืดที่สุด) แบ่งเป็น n ช่อง"""
    prof = a.mean(axis); L = len(prof); cuts = [0]
    for k in range(1, n):
        c = int(L * k / n); w = int(L * 0.06)
        cuts.append(c - w + int(np.argmin(prof[c - w:c + w])))
    cuts.append(L); return cuts


def upscale(im, net):
    rgb = np.asarray(im.convert("RGB"))
    m = ncnn.Mat.from_pixels(rgb, ncnn.Mat.PixelType.PIXEL_RGB, im.width, im.height)
    m.substract_mean_normalize([], [1 / 255.0] * 3)
    ex = net.create_extractor(); ex.input("data", m)
    _, out = ex.extract("output")
    o = np.clip(np.array(out).transpose(1, 2, 0) * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(o)


def main(src, out_dir, cols=3, rows=2, inset=5):
    os.makedirs(out_dir, exist_ok=True)
    im = Image.open(src).convert("RGB"); g = np.asarray(im.convert("L")).astype(float)
    xs, ys = find_cuts(g, 0, cols), find_cuts(g, 1, rows)
    net = ncnn.Net(); net.opt.use_vulkan_compute = False; net.opt.num_threads = os.cpu_count()
    net.load_param(MODEL + ".param"); net.load_model(MODEL + ".bin")
    k = 0
    for r in range(rows):
        for c in range(cols):
            k += 1
            box = (xs[c] + inset, ys[r] + inset, xs[c + 1] - inset, ys[r + 1] - inset)
            up = upscale(im.crop(box), net)
            up.save(os.path.join(out_dir, f"p{k}.png")); print(f"p{k}", box, "->", up.size, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
