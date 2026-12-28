#!/usr/bin/env python3
"""ภาพคอมิกของผู้ใช้ (6 ช่อง) -> วิดีโอ 9:16 แบบเลื่อนอ่านเว็บตูน + เสียงพากย์ + SFX + เร่ง 1.5x

ภาพตรงตามต้นฉบับ 100% เพราะใช้ภาพของผู้ใช้เอง: ตัดเป็น 6 ช่อง -> ขยาย 4x ด้วย EDSR (OpenCV dnn_superres, ฟรี)
-> เรียงเป็นหน้ายาวแนวตั้ง -> กล้องเลื่อนไปทีละช่อง (ช่องอื่นมืดลง), ซูมกระแทก/สั่นตามจังหวะ

    python3 make_office_ref.py   # อ่าน drawings/office_ref/p1..p6.png -> output/office_ref_9x16.mp4
(ไฟล์ภาพ/วิดีโอของผู้ใช้อยู่ใน .gitignore — ไม่ commit)
"""
import os, sys, subprocess, wave
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

import make_manga as M
import neural_voice
import make_office_comic as C          # music(), typing(), CAST (BOSS/WORK), FONT

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "drawings", "office_ref")
BUILD = C.BUILD
W, H, FPS, SR = 1080, 1920, 30, M.SR
SPEEDUP = 1.5
BG = (244, 240, 232)
PW, MARGIN, GUT, HEAD, FOOT = 1010, 35, 70, 760, 900

BEATS = [  # (ช่อง, [(ผู้พูด, คำพูด)], sfx [(เวลา, ชื่อ)], เอฟเฟกต์กล้อง)
    (0, [("NARR", "เมื่อหัวหน้าบอกว่า... งานนี้ด่วน")], [(0.2, "sting")], None),
    (1, [("BOSS", "งานนี้ด่วนมาก! ต้องเสร็จวันนี้!")], [(0.3, "impact")], "punch"),
    (2, [("WORK", "ครับ! ผมจะรีบทำให้เสร็จครับ!")], [(0.1, "swish")], "typing"),
    (3, [("WORK", "เสร็จแล้วครับ!")], [(0.3, "sparkle")], None),
    (4, [("BOSS", "ดีมาก! ต่อไปอีกสิบงานนะ เอาด่วนเหมือนเดิม!")], [(0.25, "thud")], "punch"),
    (5, [("WORK", "ชีวิตผม... เหลืออะไรบ้างเนี่ย...")], [(0.2, "whoosh"), (0.5, "thud")], "shake"),
    (6, [("WORK", "หัวหน้าครับ... ผมขอลาไปเกิดใหม่ได้ไหมครับ?"), ("BOSS", "ได้! แต่ส่งงานก่อนนะ!")], [], "end"),
    (7, [("NARR", "ใครเคยโดนแบบนี้บ้าง? คอมเมนต์บอกหน่อย!")], [(0.0, "pop")], None),
]
LEAD, GAP, TAIL, TR, MIN = 0.55, 0.3, 0.75, 0.45, 2.4


def text_img(text, size, fill=(255, 255, 255), stroke=(20, 20, 24), sw=10):
    f = ImageFont.truetype(C.FONT, size); rows = text.split("\n"); lh = int(size * 1.3)
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = max(d0.textbbox((0, 0), r, font=f, stroke_width=sw)[2] for r in rows)
    im = Image.new("RGBA", (tw + 40, lh * len(rows) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, r in enumerate(rows):
        d.text((im.width / 2, 20 + k * lh), r, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor="ma")
    return im


def build_page():
    panels = [Image.open(os.path.join(SRC, f"p{k}.png")).convert("RGB") for k in range(1, 7)]
    sizes = [(PW, round(p.height * PW / p.width)) for p in panels]
    total = HEAD + sum(h for _, h in sizes) + GUT * 5 + FOOT
    page = Image.new("RGB", (W, total), BG); d = ImageDraw.Draw(page)
    # หัวเรื่อง
    t = text_img("งานด่วน!", 190, fill=(255, 214, 40)); page.paste(t, ((W - t.width) // 2, 200), t)
    t = text_img("ชีวิตมนุษย์เงินเดือน EP.1", 64, fill=(255, 255, 255)); page.paste(t, ((W - t.width) // 2, 470), t)
    rects = [(0, 0, W, HEAD)]
    y = HEAD
    for p, (pw, ph) in zip(panels, sizes):
        x = (W - pw) // 2
        d.rectangle([x + 12, y + 14, x + pw + 12, y + ph + 14], fill=(200, 194, 182))      # เงา
        page.paste(p.resize((pw, ph), Image.LANCZOS), (x, y))
        d.rectangle([x - 4, y - 4, x + pw + 4, y + ph + 4], outline=(20, 20, 24), width=8)
        rects.append((x, y, x + pw, y + ph)); y += ph + GUT
    y += -GUT + 120
    t = text_img("ใครเคยโดน\nแบบนี้บ้าง?", 130, fill=(255, 214, 40)); page.paste(t, ((W - t.width) // 2, y), t)
    t = text_img("คอมเมนต์บอกหน่อย!", 76); page.paste(t, ((W - t.width) // 2, y + 400), t)
    rects.append((0, y - 80, W, total))
    # หัว/ท้าย: พื้นเข้มให้ตัวหนังสือเด่น
    arr = np.asarray(page).copy()
    for (y0, y1) in ((0, HEAD - 40), (y - 80, total)):
        sl = arr[y0:y1].astype(float); sl = sl * 0.25 + np.array([30, 34, 60]) * 0.75
        arr[y0:y1] = sl.astype(np.uint8)
    page = Image.fromarray(arr)
    for (yy, im) in ((200, text_img("งานด่วน!", 190, fill=(255, 214, 40))), (470, text_img("ชีวิตมนุษย์เงินเดือน EP.1", 64)),
                     (y, text_img("ใครเคยโดน\nแบบนี้บ้าง?", 130, fill=(255, 214, 40))), (y + 400, text_img("คอมเมนต์บอกหน่อย!", 76))):
        page.paste(im, ((W - im.width) // 2, yy), im)
    return np.asarray(page), rects


def build_timeline():
    neural_voice.install()
    t = 0.0; tl = []
    for idx, lines, sfx, fx in BEATS:
        a = LEAD + (TR if tl else 0); L = []
        for spk, say in lines:
            clip = M.voice(spk, say); L.append(dict(spk=spk, a=a, b=a + len(clip) / SR, clip=clip)); a += len(clip) / SR + GAP
        D = max(MIN, a - GAP + TAIL) + (1.2 if fx == "end" else 0)
        tl.append(dict(idx=idx, L=L, sfx=sfx, fx=fx, start=t, D=D)); t += D
    return tl, t


def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)


def cam_for(rect):
    x0, y0, x1, y1 = rect; cy = (y0 + y1) / 2
    z = min(W / (x1 - x0 + 40), H / (y1 - y0 + 40), 1.08)
    return cy, max(1.0, z)


def render_frame(page, rects, tl, T):
    i = max(k for k, b in enumerate(tl) if b["start"] <= T) if T >= 0 else 0
    b = tl[i]; t = T - b["start"]
    cy1, z1 = cam_for(rects[b["idx"]])
    if i > 0 and t < TR:
        cy0, z0 = cam_for(rects[tl[i - 1]["idx"]]); u = ease(t / TR)
        cy, z = cy0 + (cy1 - cy0) * u, z0 + (z1 - z0) * u; focus = u
    else:
        cy, z = cy1, z1 + 0.04 * min(1, (t - TR) / max(1, b["D"] - TR)) if i > 0 else z1 + 0.03 * t / b["D"]; focus = 1.0
    dx = dy = 0.0
    if b["fx"] in ("punch", "shake", "end") and b["L"]:
        hit = b["L"][0]["a"] if b["fx"] != "end" else b["L"][-1]["a"]
        k = t - hit
        if 0 <= k < 0.35:
            z *= 1 + 0.08 * (1 - k / 0.35); dx = np.sin(k * 85) * 18 * (1 - k / 0.35); dy = np.cos(k * 70) * 12 * (1 - k / 0.35)
    if b["fx"] == "typing" and t > TR:
        dx = np.sin(t * 60) * 2.5
    ww, hh = W / z, H / z; cy = min(max(cy, hh / 2), page.shape[0] - hh / 2)
    x0 = W / 2 - ww / 2 + dx; y0 = cy - hh / 2 + dy
    M_ = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    fr = cv2.warpAffine(page, M_, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=BG)
    if 1 <= b["idx"] <= 6:                                             # ช่องอื่นมืดลง โฟกัสช่องปัจจุบัน
        rx0, ry0, rx1, ry1 = rects[b["idx"]]
        sx0, sy0 = int((rx0 - x0) * z), int((ry0 - y0) * z); sx1, sy1 = int((rx1 - x0) * z), int((ry1 - y0) * z)
        dim = (fr * (1 - 0.5 * focus)).astype(np.uint8)
        sy0c, sy1c, sx0c, sx1c = max(0, sy0), min(H, sy1), max(0, sx0), min(W, sx1)
        dim[sy0c:sy1c, sx0c:sx1c] = fr[sy0c:sy1c, sx0c:sx1c]; fr = dim
    fr[:12, : int(W * T / tl[-1]["end"])] = (40, 214, 255)                # แถบความคืบหน้า (BGR)
    return fr


def mix(tl, total):
    n = int((total + 0.5) * SR); vo = np.zeros(n); fx = np.zeros(n)
    def add(buf, x, t0, g=1.0):
        s0 = int(t0 * SR); buf[s0:s0 + len(x)] += x[: max(0, n - s0)] * g
    for b in tl:
        for L in b["L"]: add(vo, L["clip"], b["start"] + L["a"])
        if b is not tl[0]: add(fx, C.M.SFX("whoosh") * 0.25 / (np.abs(C.M.SFX("whoosh")).max() + 1e-9), b["start"])
        for ft, name in b["sfx"]:
            x = M.SFX(name); add(fx, x * 0.35 / (np.abs(x).max() + 1e-9), b["start"] + TR + ft)
        if b["fx"] == "typing": add(fx, C.typing(b["D"] - TR) * 0.5, b["start"] + TR)
        if b["fx"] == "end":
            x = M.SFX("sting"); add(fx, x * 0.3 / (np.abs(x).max() + 1e-9), b["start"] + b["L"][-1]["b"] + 0.1)
    bgm = C.music(total + 0.5)
    act = np.convolve((np.abs(vo) > 0.01).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    duck = 1 - 0.6 * np.clip(act * 3, 0, 1); fade = np.minimum(1, (n - np.arange(n)) / (0.8 * SR))
    m = np.tanh((vo * 1.15 + fx * 0.6 * (1 - 0.5 * np.clip(act * 3, 0, 1)) + bgm * 0.22 * duck) * fade * 1.1) * 0.92
    path = os.path.join(BUILD, "ref_mix.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    return path


def main():
    page, rects = build_page(); page = cv2.cvtColor(page, cv2.COLOR_RGB2BGR)
    tl, total = build_timeline(); tl[-1]["end"] = total
    print(f"timeline {total:.1f}s -> final {total / SPEEDUP:.1f}s", flush=True)
    if "--preview" in sys.argv:
        for k, b in enumerate(tl):
            cv2.imwrite(os.path.join(BUILD, f"ref_prev_{k}.png"), render_frame(page, rects, tl, b["start"] + b["D"] * 0.7))
        return
    wav = mix(tl, total); raw = os.path.join(BUILD, "ref_1x.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-shortest", raw], stdin=subprocess.PIPE)
    for f in range(int(total * FPS)): p.stdin.write(render_frame(page, rects, tl, f / FPS).tobytes())
    p.stdin.close(); p.wait()
    dst = os.path.join(HERE, "output", "office_ref_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    print("final ->", dst)


if __name__ == "__main__":
    main()
