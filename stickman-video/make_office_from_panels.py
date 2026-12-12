#!/usr/bin/env python3
"""วิดีโอ 9:16 จากคอมิก 6 ช่องของผู้ใช้ ("งานด่วน") — ใช้ภาพจริงตามตัวอย่าง ไม่วาดใหม่

ขั้นตอน (ฟรีทั้งหมด):
  1) python3 upscale_panels.py office_src/sample.jpg office_src   # ตัดช่อง + ขยายคมด้วย Real-ESRGAN anime (CPU)
  2) python3 make_office_from_panels.py                           # ตัดต่อ + พากย์ + SFX + เร่ง 1.5x
รูปแบบจอ: ข้อความฮุกด้านบน / ช่องคอมิกเต็มความกว้างตรงกลาง (กล้องซูม-แพนหาคนพูด) / พื้นหลังเบลอจากภาพเดียวกัน
"""
import os, sys, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

import make_manga as M
import make_office_comic as OC          # เสียงตัวละคร BOSS/WORK, typing(), music()
import neural_voice

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "office_src")
BUILD = os.path.join(HERE, "build_office"); os.makedirs(BUILD, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, M.SR
SPEEDUP = 1.5
BOX_Y, BOX_H = 470, 906                  # พื้นที่ช่องคอมิกบนจอ
FONT = M.FONT_B
HOOK = "เมื่อหัวหน้าบอกว่า\n\"งานนี้ด่วนมาก!\""

# ช่อง: บทพูด + กล้อง (keyframe: (เวลาสัมพัทธ์ 0-1 ของช็อต, zoom, cx, cy)) + เอฟเฟกต์
SHOTS = [
    dict(p=1, lines=[("BOSS", "งานนี้ด่วนมาก! ต้องเสร็จวันนี้!")], min=3.6,
         cam=[(0, 1.0, .5, .5), (.15, 1.1, .42, .45), (.75, 1.12, .42, .45), (1, 1.14, .62, .5)],
         sfx=[(0.05, "impact"), ("end-0.6", "sting2")], shake=[(0.0, 0.35, 14)], flash=[0.0]),
    dict(p=2, lines=[("WORK", "ครับ! ผมจะรีบทำให้เสร็จครับ!")], min=3.4, typing=True, papers=True,
         cam=[(0, 1.0, .5, .5), (1, 1.1, .5, .45)], sfx=[(0.0, "whoosh")], jitter=4),
    dict(p=2, lines=[("NARR", "แปดชั่วโมงต่อมา...")], min=2.4, typing=True, timelapse=True,
         cam=[(0, 1.1, .5, .45), (1, 1.0, .5, .5)], sfx=[(0.1, "whoosh")]),
    dict(p=3, lines=[("WORK", "เสร็จแล้วครับ!")], min=3.2,
         cam=[(0, 1.0, .5, .5), (1, 1.12, .45, .5)], sfx=[(0.15, "sparkle")]),
    dict(p=4, lines=[("BOSS", "ดีมาก! ต่อไปอีกสิบงานนะ เอาด่วนเหมือนเดิม!")], min=4.4,
         cam=[(0, 1.25, .4, .5), (.08, 1.0, .5, .5), (.35, 1.0, .5, .5), (1, 1.1, .55, .45)],
         sfx=[(0.0, "impact"), (0.05, "thud")], shake=[(0.0, 0.5, 18)], flash=[0.0]),
    dict(p=5, lines=[("WORK", "ชีวิตผม... เหลืออะไรบ้างเนี่ย...")], min=4.0, papers_fall=True,
         cam=[(0, 1.0, .5, .5), (1, 1.12, .5, .5)], sfx=[(0.0, "thud"), (0.1, "whoosh")], shake=[(0.0, 0.4, 16)], tilt=True),
    dict(p=6, lines=[("WORK", "หัวหน้าครับ... ผมขอลาไปเกิดใหม่ได้ไหมครับ?"), ("BOSS", "ได้! แต่ส่งงานก่อนนะ!")], min=6.0,
         cam=[(0, 1.0, .5, .5), (.1, 1.12, .35, .5), ("L1", 1.12, .35, .5), ("L1+0.25", 1.15, .72, .45), (1, 1.2, .75, .42)],
         sfx=[("L1end+0.15", "sting")], punch=True),
    dict(p=0, lines=[("NARR", "ใครเคยโดนแบบนี้บ้าง? คอมเมนต์บอกหน่อย!")], min=3.4, cam=[(0, 1, .5, .5), (1, 1, .5, .5)], sfx=[(0, "pop")]),
]
LEAD, GAP, TAIL, WHIP = 0.4, 0.3, 0.75, 0.22


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def back_out(u): u = clamp(u); c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def font(sz): return ImageFont.truetype(FONT, sz)


def text_img(text, size, fill=(255, 255, 255), stroke=(15, 15, 20), sw=9):
    f = font(size); rows = text.split("\n"); lh = int(size * 1.3); d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = max(d0.textbbox((0, 0), r, font=f, stroke_width=sw)[2] for r in rows)
    im = Image.new("RGBA", (tw + 40, lh * len(rows) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, r in enumerate(rows):
        d.text((im.width / 2, 20 + k * lh), r, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor="ma")
    return im


def paste_scaled(base, im, cx, cy, sc, alpha=1.0, rot=0.0):
    if sc <= 0.02 or alpha <= 0: return
    s = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if rot: s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 1: s.putalpha(s.getchannel("A").point(lambda v: int(v * alpha)))
    base.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


# ---------------------------------------------------------------- timeline
def resolve_t(v, S):
    if not isinstance(v, str): return v * S["D"]
    if v.startswith("end"): return S["D"] + float(v[3:])
    if v.startswith("L1end"): return S["L"][1]["b"] + float(v[5:] or 0)
    if v.startswith("L1"): return S["L"][1]["a"] + float(v[2:] or 0)
    return float(v)


def build():
    neural_voice.install(); t = 0.0
    for S in SHOTS:
        a = LEAD; S["L"] = []
        for spk, say in S["lines"]:
            clip = M.voice(spk, say); S["L"].append(dict(spk=spk, a=a, b=a + len(clip) / SR, clip=clip)); a += len(clip) / SR + GAP
        S["D"] = max(S["min"], a - GAP + TAIL) + (1.2 if S.get("punch") else 0)
        S["start"] = t; t += S["D"]
        S["camk"] = sorted((resolve_t(k[0], S), k[1], k[2], k[3]) for k in S["cam"])
    return t


def cam_at(S, t):
    ks = S["camk"]
    if t <= ks[0][0]: return ks[0][1:]
    for (t0, *a), (t1, *b) in zip(ks, ks[1:]):
        if t0 <= t <= t1:
            u = smooth((t - t0) / max(1e-3, t1 - t0)); return tuple(x + (y - x) * u for x, y in zip(a, b))
    return ks[-1][1:]


# ---------------------------------------------------------------- frame
PANELS, BLURS = {}, {}
def load():
    for k in range(1, 7):
        p = Image.open(os.path.join(SRC, f"p{k}.png")).convert("RGB"); PANELS[k] = p
        bg = p.resize((int(H * p.width / p.height), H), Image.LANCZOS)
        bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(28))
        BLURS[k] = ImageEnhance.Brightness(bg).enhance(0.45).convert("RGBA")


def panel_view(k, z, cx, cy, tilt=0.0):
    p = PANELS[k]; ar = W / BOX_H
    ww = p.width / z; wh = ww / ar
    if wh > p.height / z * 1.0001: wh = p.height / z; ww = wh * ar
    x0 = clamp(cx * p.width - ww / 2, 0, p.width - ww); y0 = clamp(cy * p.height - wh / 2, 0, p.height - wh)
    v = p.crop((int(x0), int(y0), int(x0 + ww), int(y0 + wh))).resize((W, BOX_H), Image.BILINEAR)
    if tilt: v = v.rotate(tilt, resample=Image.BILINEAR, fillcolor=(20, 20, 24))
    return v


HOOK_IM = None
def frame(T, tl, total):
    global HOOK_IM
    i = next((j for j, s in enumerate(tl) if s["start"] <= T < s["start"] + s["D"]), len(tl) - 1)
    S = tl[i]; t = T - S["start"]
    if S["p"] == 0: return outro(t, S)
    z, cx, cy = cam_at(S, t)
    tilt = math.sin(t * 3) * 2.5 * (1 - clamp(t / 1.5)) if S.get("tilt") else 0.0
    view = panel_view(S["p"], z, cx, cy, tilt)
    if S.get("jitter"): view = view.rotate(math.sin(t * 37) * 0.6, resample=Image.BILINEAR)
    if S.get("timelapse"):
        dark = 0.5 + 0.5 * math.cos(t * 7)
        view = ImageEnhance.Brightness(view).enhance(0.55 + 0.35 * dark)
    fr = BLURS[S["p"]].copy()
    dx = dy = 0
    for a, b, amp in S.get("shake", []):
        if a <= t <= b: k = 1 - (t - a) / (b - a); dx += math.sin(t * 95) * amp * k; dy += math.cos(t * 83) * amp * k
    # whip pan เข้า/ออก
    if i > 0 and t < WHIP and tl[i - 1]["p"]:
        u = 1 - smooth(t / WHIP); dx += u * W * 0.9
    fr.alpha_composite(Image.new("RGBA", (W, BOX_H + 24), (255, 255, 255, 255)), (0, BOX_Y - 12))
    fr.paste(view, (int(dx), BOX_Y + int(dy)))
    d = ImageDraw.Draw(fr)
    if S.get("papers") or S.get("timelapse"): flying(d, t, up=True)
    if S.get("papers_fall"): flying(d, t, up=False)
    if S.get("timelapse"):
        paste_scaled(fr, text_img("8 ชั่วโมงต่อมา...", 76, (255, 230, 90)), W / 2, BOX_Y + BOX_H / 2, back_out(t / 0.3))
        clock(d, W - 150, BOX_Y + 140, t)
    for ft in S.get("flash", []):
        if ft <= t < ft + 0.15: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(255 * (1 - (t - ft) / 0.15)))))
    if S.get("punch") and t > S["L"][1]["b"] + 0.15:
        u = back_out((t - S["L"][1]["b"] - 0.15) / 0.3)
        paste_scaled(fr, text_img("โอ๊ยยย...", 96, (255, 80, 80)), W / 2, BOX_Y + BOX_H + 120, u, rot=4)
    # ฮุกด้านบน + ป้ายด้านล่าง
    if HOOK_IM is None: HOOK_IM = text_img(HOOK, 82, (255, 255, 255))
    paste_scaled(fr, HOOK_IM, W / 2, 255, 1.0 if T > 0.4 else back_out(T / 0.4))
    d = ImageDraw.Draw(fr)
    tag = "มนุษย์เงินเดือน EP.1"
    d.rounded_rectangle([W / 2 - 230, BOX_Y + BOX_H + 30, W / 2 + 230, BOX_Y + BOX_H + 96], 30, fill=(255, 210, 40))
    d.text((W / 2, BOX_Y + BOX_H + 63), tag, font=font(40), fill=(20, 20, 24), anchor="mm")
    d.rectangle([0, 0, W * T / total, 12], fill=(255, 210, 40))
    return fr.convert("RGB")


def flying(d, t, up=True, n=6):
    rng = np.random.default_rng(3 if up else 8)
    for k in range(n):
        ph = rng.uniform(0, 1); sp = rng.uniform(0.5, 0.9); x0 = rng.uniform(0, W)
        u = (t * sp + ph) % 1.0
        y = BOX_Y + BOX_H * (1.02 - u * 0.55) if up else BOX_Y + BOX_H * (0.45 + u * 0.6)
        x = x0 + math.sin(t * 3 + k) * 60
        a = t * rng.uniform(-4, 4) + k
        pts = [(-26, -34), (26, -34), (26, 34), (-26, 34)]
        rp = [(x + px * math.cos(a) - py * math.sin(a) * 0.6, y + px * math.sin(a) + py * math.cos(a) * 0.6) for px, py in pts]
        d.polygon(rp, fill=(255, 255, 255), outline=(30, 30, 36), width=4)


def clock(d, x, y, t):
    d.ellipse([x - 80, y - 80, x + 80, y + 80], fill=(255, 255, 255), outline=(20, 20, 24), width=8)
    a = t * 14; d.line([x, y, x + 58 * math.sin(a), y - 58 * math.cos(a)], fill=(20, 20, 24), width=7)
    d.line([x, y, x + 36 * math.sin(a / 12), y - 36 * math.cos(a / 12)], fill=(20, 20, 24), width=10)


def outro(t, S):
    fr = BLURS[6].copy()
    paste_scaled(fr, PANELS_SMALL, W / 2, 1080, 1.05)
    paste_scaled(fr, text_img("ใครเคยโดน\nแบบนี้บ้าง?", 120, (255, 220, 60)), W / 2, 330, back_out(t / 0.4))
    paste_scaled(fr, text_img("คอมเมนต์บอกหน่อย!\nกดติดตามด้วยนะ", 64), W / 2, 1610, back_out((t - 0.6) / 0.4))
    return fr.convert("RGB")


# ---------------------------------------------------------------- audio
def mix(tl, total):
    n = int((total + 0.5) * SR); vo = np.zeros(n); fx = np.zeros(n)
    def add(buf, x, t0, peak):
        x = x * min(1.0, peak / (np.abs(x).max() + 1e-9)); s0 = int(t0 * SR)
        if 0 <= s0 < n: buf[s0:s0 + len(x)] += x[: n - s0]
    for S in tl:
        for L in S["L"]: add(vo, L["clip"], S["start"] + L["a"], 10)
        for ft, name in S["sfx"]: add(fx, M.SFX(name), S["start"] + resolve_t(ft, S) if isinstance(ft, str) else S["start"] + ft, 0.35)
        if S.get("typing"): add(fx, OC.typing(S["D"]), S["start"], 0.25)
        if S["p"] and S is not tl[0]: add(fx, M.SFX("whoosh"), S["start"] - 0.05, 0.22)
    bgm = OC.music(total + 0.5)
    act = np.convolve((np.abs(vo) > 0.01).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    m = (vo * 1.15 + fx * 0.7 * (1 - 0.5 * np.clip(act * 3, 0, 1)) + bgm * 0.2 * (1 - 0.6 * np.clip(act * 3, 0, 1)))
    m *= np.minimum(1, (n - np.arange(n)) / (0.8 * SR)); m = np.tanh(m * 1.1) * 0.92
    p = os.path.join(BUILD, "panels_mix.wav")
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    return p


PANELS_SMALL = None
def main():
    global PANELS_SMALL
    load()
    grid = Image.new("RGBA", (980, 560), (255, 255, 255, 255))
    for k in range(6):
        im = PANELS[k + 1].resize((316, 266), Image.LANCZOS); grid.paste(im, (8 + (k % 3) * 324, 10 + (k // 3) * 274))
    PANELS_SMALL = grid
    total = build(); print(f"timeline {total:.1f}s -> final {total / SPEEDUP:.1f}s", flush=True)
    if "--preview" in sys.argv:
        for j, S in enumerate(SHOTS):
            for k, u in enumerate((0.1, 0.5, 0.92)):
                frame(S["start"] + S["D"] * u, SHOTS, total).save(os.path.join(BUILD, f"pp_{j}_{k}.png"))
        return
    wav = mix(SHOTS, total); raw = os.path.join(BUILD, "panels_1x.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-shortest", raw], stdin=subprocess.PIPE)
    nf = int(total * FPS)
    for f in range(nf):
        pr.stdin.write(frame(f / FPS, SHOTS, total).tobytes())
        if f % 150 == 0: print(f"  frame {f}/{nf}", flush=True)
    pr.stdin.close(); pr.wait()
    dst = os.path.join(HERE, "output", "office_comic_panels_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    print("final ->", dst)


if __name__ == "__main__":
    main()
