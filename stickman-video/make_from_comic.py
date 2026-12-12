#!/usr/bin/env python3
"""ภาพคอมิกของผู้ใช้ (หลายช่อง) -> วิดีโอ 9:16 ที่หน้าตาเหมือนภาพต้นฉบับ 100%

  1) ตัดภาพเป็นช่องตามกรอบ (PANELS_BOX)
  2) ขยายภาพด้วย AI super-resolution ฟรี (OpenCV EDSR x4) ให้เส้นคม
  3) จัดลงเฟรมแนวตั้ง: พื้นหลังเบลอจากภาพเดียวกัน + ช่องคอมิกตรงกลาง
  4) พากย์เสียงตามข้อความในลูกโป่ง (ไม่วาดลูกโป่งซ้ำ เพราะในภาพมีอยู่แล้ว) + SFX + กล้อง + เร่ง 1.5x

    python3 make_from_comic.py /path/comic.jpg
"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
from make_episode import CAM, N, T, FX, TOP

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "comic_office")
SR_MODEL = os.environ.get("SR_MODEL", "/tmp/claude-0/s/943266640788/scratchpad/sr/EDSR_x4.pb")
W, H = 1080, 1920
SPEEDUP = 1.5

# กรอบช่อง (x0, y0, x1, y1) ในภาพ 738x415 ของผู้ใช้ — หาจากเส้นขอบดำ
PANELS_BOX = [(3, 3, 245, 206), (249, 3, 492, 206), (496, 3, 735, 206),
              (3, 209, 245, 412), (249, 209, 492, 412), (496, 209, 735, 412)]

LINES = [  # ต่อช่อง: (บทพูด, กล้อง, SFX ตัวหนังสือ, เสียง SFX, ทรานสิชัน, สั่น)
    ([T("BOSS", "งานนี้ด่วนมาก! ต้องเสร็จวันนี้!", "")], "slam", [], [(0, "whoosh"), (0.1, "impact")], "cut", [0.1, 0.5, 10]),
    ([T("WORK", "ครับ! ผมจะรีบทำให้เสร็จครับ!", "")], "in", [], [(0, "swish")], "push", [0.4, 2.5, 3]),
    ([T("WORK", "เสร็จแล้วครับ!", "")], "in", [], [(0, "sparkle")], "push", None),
    ([T("BOSS", "ดีมาก! ต่อไปอีกสิบงานนะ เอาด่วนเหมือนเดิม!", "")], "slam", [], [(0, "sting2")], "flash", [0, 0.6, 9]),
    ([T("WORK", "ชีวิตผม... เหลืออะไรบ้างเนี่ย...", "")], "down", [], [(0, "thud")], "flash", [0, 0.4, 8]),
    ([T("WORK", "หัวหน้าครับ... ผมขอลาไปเกิดใหม่ได้ไหมครับ?", ""), T("BOSS", "ได้! แต่ส่งงานก่อนนะ!", "")],
     [1.0, 1.08, [0.4, 0.5], [0.6, 0.5]], [], [], "push", None),
]


def upscale(im):
    try:
        import cv2
        sr = cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(SR_MODEL); sr.setModel("edsr", 4)
        a = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
        return Image.fromarray(cv2.cvtColor(sr.upsample(a), cv2.COLOR_BGR2RGB))
    except Exception as e:
        print("  (super-res ไม่ได้ ใช้ Lanczos แทน:", e, ")")
        return im.resize((im.width * 4, im.height * 4), Image.LANCZOS)


def compose(panel, out):
    pw = 1020; ph = round(panel.height * pw / panel.width)
    big = panel.resize((pw, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    bg = panel.resize((round(panel.width * H / panel.height), H), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, 0, (bg.width - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    y = (H - ph) // 2 - 40
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle([30 + 14, y + 18, 30 + pw + 14, y + ph + 18], fill=150)
    bg.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(bg); d.rectangle([30 - 8, y - 8, 30 + pw + 8, y + ph + 8], fill="white")
    bg.paste(big, (30, y)); d.rectangle([30 - 8, y - 8, 30 + pw + 8, y + ph + 8], outline=(20, 20, 24), width=6)
    bg.save(os.path.join(DIR, out))


def end_card():
    from PIL import ImageFont
    import make_manga as M
    im = Image.open(os.path.join(DIR, "p5.png")).convert("RGB"); im = ImageEnhance.Brightness(im).enhance(0.6)
    d = ImageDraw.Draw(im)
    for txt, y, size, col in (("ใครเคยโดนแบบนี้บ้าง?", 260, 92, (255, 214, 40)), ("คอมเมนต์บอกหน่อย!", 400, 70, (255, 255, 255))):
        f = ImageFont.truetype(M.FONT_B, size)
        d.text((W / 2, y), txt, font=f, fill=col, stroke_width=10, stroke_fill=(20, 20, 24), anchor="ma")
    im.save(os.path.join(DIR, "end.png"))


def main(src):
    os.makedirs(DIR, exist_ok=True)
    im = Image.open(src).convert("RGB")
    slides = []
    for i, (box, (lines, cam, fx, sfx, trans, shake)) in enumerate(zip(PANELS_BOX, LINES)):
        fn = f"p{i + 1}.png"
        if not os.path.exists(os.path.join(DIR, fn)):
            print("upscale panel", i + 1, flush=True); compose(upscale(im.crop(box)), fn)
        d = dict(name=f"p{i + 1}", image=fn, clean=False, margin=0, cam=CAM[cam] if isinstance(cam, str) else cam,
                 trans=trans, lines=lines, fx=fx, sfx=[list(x) for x in sfx], hold=3.2)
        if shake: d["shake"] = shake
        slides.append(d)
    end_card()
    slides.append(dict(name="end", image="end.png", clean=False, margin=0, cam=CAM["slow"], trans="flash",
                       lines=[N("ใครเคยโดนแบบนี้บ้าง? คอมเมนต์บอกหน่อย!", "ใครเคยโดนแบบนี้บ้าง?\nคอมเมนต์บอกหน่อย!", pos=[0.5, 0.16], size=56)],
                       fx=[], sfx=[[0, "pop"]], hold=3.0))
    render(slides)


def render(slides):
    """เรนเดอร์สี (RGB): Ken Burns + สั่น + ทรานสิชัน push/flash, ไม่วาดลูกโป่งซ้ำ"""
    import make_manga as M, neural_voice, make_office_comic as OC
    import make_manga_ink  # noqa: F401
    SR, FPS = M.SR, 30
    neural_voice.CAST.update({"BOSS": ("th-TH-NiwatNeural", "-14Hz", "+4%", ""), "WORK": ("th-TH-NiwatNeural", "+14Hz", "+8%", "")})
    neural_voice.install()
    LEAD, GAP, TAIL, MIN = 0.35, 0.3, 0.7, 3.0
    t = 0.0
    for S in slides:
        a = LEAD; S["L"] = []
        for L in S["lines"]:
            clip = M.voice(L["spk"], L["say"]); S["L"].append((a, clip)); a += len(clip) / SR + GAP
        S["D"] = max(MIN, a - GAP + TAIL); S["start"] = t; t += S["D"]
        S["img"] = Image.open(os.path.join(DIR, S["image"])).convert("RGB")
    total = t
    # ---- audio
    n = int((total + 0.5) * SR); vo = np.zeros(n); fx = np.zeros(n)
    for S in slides:
        for a, clip in S["L"]:
            s0 = int((S["start"] + a) * SR); vo[s0:s0 + len(clip)] += clip[: n - s0]
        for ft, name in S["sfx"]:
            x = M.SFX(name); x = x * min(1.0, 0.35 / (np.abs(x).max() + 1e-9)); s0 = int((S["start"] + ft) * SR); fx[s0:s0 + len(x)] += x[: n - s0]
        if S["name"] == "p2":
            x = OC.typing(S["D"]) * 0.5; s0 = int(S["start"] * SR); fx[s0:s0 + len(x)] += x[: n - s0]
        if S["name"] == "p6":
            x = M.SFX("sting"); x = x * 0.3 / np.abs(x).max(); s0 = int((S["start"] + S["D"] - 0.8) * SR); fx[s0:s0 + len(x)] += x[: n - s0]
    bgm = OC.music(total + 0.5)
    act = np.convolve((np.abs(vo) > 0.01).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    duck = 1 - 0.6 * np.clip(act * 3, 0, 1); fade = np.minimum(1, (n - np.arange(n)) / (0.8 * SR))
    mix = np.tanh((vo * 1.15 + fx * 0.6 * (1 - 0.5 * np.clip(act * 3, 0, 1)) + bgm * 0.22 * duck) * fade * 1.1) * 0.92
    import wave
    wav = os.path.join(DIR, "mix.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    # ---- video
    def cam_view(S, lt):
        z0, z1, c0, c1 = S["cam"]; u = lt / S["D"]; u = u * u * (3 - 2 * u)
        z = z0 + (z1 - z0) * u; cx = c0[0] + (c1[0] - c0[0]) * u; cy = c0[1] + (c1[1] - c0[1]) * u
        sh = S.get("shake")
        dx = dy = 0
        if sh and sh[0] <= lt <= sh[0] + sh[1]:
            k = 1 - (lt - sh[0]) / sh[1]; dx = np.sin(lt * 87) * sh[2] * k; dy = np.cos(lt * 71) * sh[2] * k
        cw, ch = W / z, H / z
        x0 = min(max(0, cx * W - cw / 2 + dx), W - cw); y0 = min(max(0, cy * H - ch / 2 + dy), H - ch)
        return S["img"].resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    raw = os.path.join(DIR, "video_1x.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-shortest", raw], stdin=subprocess.PIPE)
    TR = 0.25
    for i in range(int(total * FPS)):
        T = i / FPS
        k = max(j for j, S in enumerate(slides) if S["start"] <= T) if T < total else len(slides) - 1
        S = slides[k]; lt = T - S["start"]
        fr = np.asarray(cam_view(S, lt)).astype(np.float32)
        if k > 0 and lt < TR:
            u = lt / TR
            if S["trans"] == "push":
                prev = np.asarray(cam_view(slides[k - 1], slides[k - 1]["D"] - 0.001)).astype(np.float32)
                off = int(W * (1 - u) ** 3)                                   # ภาพใหม่เลื่อนเข้าจากขวา
                if off > 0: fr = np.concatenate([prev[:, W - off:], fr[:, :W - off]], 1)
            elif S["trans"] == "flash":
                fr = fr + (255 - fr) * (1 - u)
        fr[:12, : int(W * T / total)] = (255, 205, 40)                        # แถบความคืบหน้า
        p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    dst = os.path.join(HERE, "output", "comic_office_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    os.remove(raw); print("final ->", dst)


if __name__ == "__main__":
    main(sys.argv[1])
