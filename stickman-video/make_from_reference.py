#!/usr/bin/env python3
"""ทำวิดีโอ 9:16 จากภาพคอมิกหลายช่องของผู้ใช้ (หน้าตาเหมือนต้นฉบับ 100%)

ตัดภาพเป็นช่อง -> แต่ละช่องเต็มจอแนวตั้ง (ฉากหลังเป็นภาพเดียวกันเบลอ) + กล้องซูม/แพนไปหาคนพูด
+ จอสั่น + กระดาษปลิว + แฟลชตัดฉาก + เสียงพากย์ neural + SFX + เพลง แล้วเร่งทั้งคลิป 1.5x

    python3 make_from_reference.py build_ref/ref.jpg     # -> output/ref_comic_9x16.mp4
"""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont

import make_office_comic as C          # เสียง/เพลง/ฟอนต์/neural voice cast (BOSS, WORK)
import make_manga as M

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_ref"); os.makedirs(BUILD, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, M.SR
SPEEDUP = 1.5
COLS, ROWS = [0, 247, 495, 738], [0, 208, 415]          # เส้นขอบช่องที่ตรวจจากภาพ

# ช่อง: บทพูด, กล้อง [(t_rel 0-1, zoom, fx, fy)], เอฟเฟกต์
PANELS = [
    dict(lines=[("BOSS", "งานนี้ด่วนมาก! ต้องเสร็จวันนี้!")], cam=[(0, 1.0, .56, .5), (.6, 1.03, .56, .5), (1, 1.08, .75, .5)],
         sfx=[(0.05, "impact")], shake=(0.05, 0.4, 10)),
    dict(lines=[("WORK", "ครับ! ผมจะรีบทำให้เสร็จครับ!")], cam=[(0, 1.0, .5, .5), (1, 1.04, .5, .5)],
         sfx=[(0.0, "swish")], jitter=4, paper=True, typing=True),
    dict(lines=[("WORK", "เสร็จแล้วครับ!")], cam=[(0, 1.0, .5, .5), (.6, 1.02, .5, .5), (1, 1.05, .72, .5)], sfx=[(0.1, "sparkle")]),
    dict(lines=[("BOSS", "ดีมาก! ต่อไปอีกสิบงานนะ เอาด่วนเหมือนเดิม!")], cam=[(0, 1.0, .37, .5), (.6, 1.0, .37, .5), (.72, 1.06, .25, .5), (1, 1.1, .25, .5)],
         sfx=[(0.0, "sting2")], shake=(0.62, 0.9, 12), thud=0.62),
    dict(lines=[("WORK", "ชีวิตผม... เหลืออะไรบ้างเนี่ย...")], cam=[(0, 1.06, .55, .52), (1, 1.0, .55, .5)],
         sfx=[(0.0, "thud")], shake=(0.0, 0.18, 14), paper=True),
    dict(lines=[("WORK", "หัวหน้าครับ... ผมขอลาไปเกิดใหม่ได้ไหมครับ?"), ("BOSS", "ได้! แต่ส่งงานก่อนนะ!")],
         cam=[(0, 1.0, .37, .5), (.55, 1.0, .37, .5), (.66, 1.0, .74, .5), (1, 1.05, .74, .5)], sting=True),
]
LEAD, GAP, TAIL = 0.35, 0.3, 0.8


def panels(ref):
    im = Image.open(ref).convert("RGB"); out = []
    for r in range(2):
        for c in range(3):
            p = im.crop((COLS[c] + 4, ROWS[r] + 4, COLS[c + 1] - 4, ROWS[r + 1] - 4))
            # ขยาย 2 ขั้น + เพิ่มความคม (ภาพต้นฉบับเล็ก)
            p = p.resize((p.width * 3, p.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
            p = p.resize((p.width * 2, p.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 60, 3))
            p = ImageEnhance.Contrast(p).enhance(1.06); out.append(p)
    return out


def interp(keys, u):
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if u <= t1:
            k = C.smooth((u - t0) / max(1e-6, t1 - t0)); return [C.lerp(x, y, k) for x, y in zip(a, b)]
    return keys[-1][1:]


def make_bg(p):
    bg = p.resize((int(H * p.width / p.height), H), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(28))
    return ImageEnhance.Brightness(bg).enhance(0.55)


def paper_layer(t, seed):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rng = np.random.default_rng(seed)
    for k in range(12):
        x0, vx = rng.uniform(0, W), rng.uniform(-160, 160); y0 = rng.uniform(-300, H); vy = rng.uniform(120, 260)
        x = x0 + vx * t; y = (y0 + vy * t) % (H + 300) - 150; a = rng.uniform(0, 6) + t * rng.uniform(-2, 2)
        w, h = 70, 92; pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
        pts = [(x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)) for px, py in pts]
        d.polygon(pts, fill=(255, 255, 255, 235), outline=(30, 30, 35, 255), width=4)
    return lay


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BUILD, "ref.jpg")
    C.neural_voice.install()
    P = panels(ref); bgs = [make_bg(p) for p in P]
    t = 0.0
    for S, p in zip(PANELS, P):
        a = LEAD; S["L"] = []
        for spk, say in S["lines"]:
            clip = M.voice(spk, say); S["L"].append(dict(a=a, b=a + len(clip) / SR, clip=clip, spk=spk)); a += len(clip) / SR + GAP
        S["D"] = a - GAP + TAIL + (1.2 if S.get("sting") else 0); S["start"] = t; t += S["D"]
    outro = 2.6; total = t + outro
    print(f"timeline {total:.1f}s -> final {total / SPEEDUP:.1f}s", flush=True)

    # ---------- เสียง
    n = int((total + 0.5) * SR); vo = np.zeros(n); fx = np.zeros(n)
    def put(arr, x, at, g=1.0):
        s0 = max(0, int(at * SR)); m = max(0, min(len(x), n - s0)); arr[s0:s0 + m] += x[:m] * g
    def sfx(name, at, peak=0.35):
        x = M.SFX(name); put(fx, x * peak / (np.abs(x).max() + 1e-9), at)
    for S in PANELS:
        for L in S["L"]: put(vo, L["clip"], S["start"] + L["a"])
        for ft, nm in S.get("sfx", []): sfx(nm, S["start"] + ft)
        if S.get("typing"): put(fx, C.typing(S["D"]), S["start"], 0.5)
        if "thud" in S: sfx("thud", S["start"] + S["thud"] * S["D"], 0.4)
        if S.get("sting"): sfx("sting", S["start"] + S["L"][-1]["b"] + 0.1, 0.3)
    sfx("pop", t + 0.1, 0.3)
    bgm = C.music(total + 0.5)
    act = np.convolve((np.abs(vo) > 0.01).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    duck = 1 - 0.6 * np.clip(act * 3, 0, 1); fade = np.minimum(1, (n - np.arange(n)) / (0.8 * SR))
    mix = np.tanh((vo * 1.15 + fx * 0.6 * (1 - 0.5 * np.clip(act * 3, 0, 1)) + bgm * 0.22 * duck) * fade * 1.1) * 0.92
    import wave
    wav = os.path.join(BUILD, "mix.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

    # ---------- ภาพ
    f_big = ImageFont.truetype(C.FONT, 120); f_sm = ImageFont.truetype(C.FONT, 74)
    raw = os.path.join(BUILD, "ref_1x.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-shortest", raw], stdin=subprocess.PIPE)
    PW = W - 40                                                     # ความกว้างช่องบนจอ
    nf = int(total * FPS)
    for i in range(nf):
        T = i / FPS
        if T >= t:                                                  # การ์ดปิดท้าย
            u = T - t; fr = bgs[-1].copy(); d = ImageDraw.Draw(fr)
            sc = C.back_out(C.seg(u, 0, 0.35))
            if sc > 0.05:
                d.text((W / 2, 700), "ใครเคยโดน\nแบบนี้บ้าง?", font=f_big, fill=(255, 220, 60), anchor="mm", align="center",
                       stroke_width=10, stroke_fill=(20, 20, 24))
            if u > 0.6:
                d.text((W / 2, 1000), "คอมเมนต์บอกหน่อย!", font=f_sm, fill="white", anchor="mm", stroke_width=8, stroke_fill=(20, 20, 24))
            pr.stdin.write(fr.tobytes()); continue
        k = max(j for j, S in enumerate(PANELS) if S["start"] <= T); S = PANELS[k]; lt = T - S["start"]; u = lt / S["D"]
        p = P[k]; z, fxn, fyn = interp(S["cam"], u)
        ph = 1200                                                   # ช่องเต็มจอแนวตั้ง: แพนกล้องข้ามช่องแนวนอน
        ch = p.height / z; cw = ch * PW / ph
        x0 = min(max(0, fxn * p.width - cw / 2), p.width - cw); y0 = min(max(0, fyn * p.height - ch / 2), p.height - ch)
        view = p.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((PW, ph), Image.BILINEAR)
        fr = bgs[k].copy()
        dx = dy = 0
        if "shake" in S and S["shake"][0] <= u <= S["shake"][1]:
            amp = S["shake"][2] * (1 - (u - S["shake"][0]) / (S["shake"][1] - S["shake"][0]))
            dx, dy = amp * math.sin(T * 95), amp * math.cos(T * 77)
        if S.get("jitter"): dx += S["jitter"] * math.sin(T * 50); dy += S["jitter"] * math.cos(T * 43)
        pop = C.back_out(C.seg(lt, 0, 0.22)); sc = 0.9 + 0.1 * pop
        vw, vh = int(PW * sc), int(ph * sc)
        v2 = view.resize((vw, vh), Image.BILINEAR) if sc != 1 else view
        frame = Image.new("RGB", (vw + 16, vh + 16), (20, 20, 24)); frame.paste(v2, (8, 8))
        fr.paste(frame, (int((W - vw) / 2 - 8 + dx), int(H * 0.5 - vh / 2 - 8 + dy)))
        if S.get("paper"): fr.paste(paper_layer(lt, k), (0, 0), paper_layer(lt, k))
        if lt < 0.1 and k > 0:                                       # แฟลชตัดฉาก
            fr = Image.blend(fr, Image.new("RGB", (W, H), "white"), 1 - lt / 0.1)
        d = ImageDraw.Draw(fr); d.rectangle([0, 0, int(W * T / total), 12], fill=(255, 210, 30))
        pr.stdin.write(fr.tobytes())
        if i % 150 == 0: print(f"  frame {i}/{nf}", flush=True)
    pr.stdin.close(); pr.wait()
    dst = os.path.join(HERE, "output", "ref_comic_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    print("final ->", dst)


if __name__ == "__main__":
    main()
