#!/usr/bin/env python3
"""นักล่าตาเดียว — ฉบับตัดต่อใหม่ (ไม่ใช้โควต้า AI เพิ่มแม้แต่ภาพเดียว)

ใช้ภาพที่ผ่าน QA แล้วจาก ep03 มาทำให้เป็นมังงะมากขึ้น:
  - จัดหน้าแบบมังงะ 2 ช่องต่อหน้า (ขอบดำ ช่องไฟขาว) กล้องแพนจากช่องบนลงช่องล่าง
  - ครอปภาพเดิมเป็นช็อตใกล้ (หน้า/ตา/ปาก) -> หน้าตัวละครเหมือนกันแน่นอน เพราะมาจากภาพเดียวกัน
  - ตาเรืองแสง + วงเวท วาดด้วยโค้ดบนภาพหน้าพระเอกจริง
    python3 make_ep04.py         # สร้างภาพ + project + เรนเดอร์ + เร่ง 1.5x -> output/ep04_final_9x16.mp4
"""
import os, sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
from make_episode import CAM, N, T, FX, TOP, TOP_L, TOP_R, BOT

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "ep03")
DIR = os.path.join(HERE, "ep04")
W, H = 1080, 1920
SPEEDUP, HOLD = 1.5, 4.0


def src(name): return Image.open(os.path.join(SRC, name + ".png")).convert("L")


def trim(im, pad=0.03):
    """ตัดกรอบขาวของภาพ AI บางภาพออก"""
    w, h = im.size; return im.crop((int(w * pad), int(h * pad * 0.6), int(w * (1 - pad)), int(h * (1 - pad * 0.6))))


def cover(im, size, focus=(0.5, 0.5)):
    tw, th = size; s = max(tw / im.width, th / im.height)
    im = im.resize((max(tw, round(im.width * s)), max(th, round(im.height * s))), Image.LANCZOS)
    x = int((im.width - tw) * focus[0]); y = int((im.height - th) * focus[1])
    return im.crop((x, y, x + tw, y + th))


def crop(name, cx, cy, w, out):
    """ครอปช็อตใกล้ (พิกัด 0-1 ของภาพต้นฉบับ, w = ความกว้างสัดส่วน) อัตราส่วน 9:16"""
    im = src(name); iw, ih = im.size; cw = w * iw; ch = cw * 16 / 9
    x0 = min(max(0, cx * iw - cw / 2), iw - cw); y0 = min(max(0, cy * ih - ch / 2), ih - ch)
    c = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    c = c.filter(ImageFilter.UnsharpMask(3, 120, 2))
    c.save(os.path.join(DIR, out + ".png")); return out


def page(names, out, focus=None):
    """หน้ามังงะ 2-3 ช่องเรียงลง (ขอบดำ, ช่องไฟขาว, ช่องเอียงเล็กน้อยให้ดูไดนามิก)"""
    pg = Image.new("L", (W, H), 255); d = ImageDraw.Draw(pg)
    m, g, n = 34, 28, len(names); ph = (H - 2 * m - g * (n - 1)) / n
    for i, nm in enumerate(names):
        y0 = m + i * (ph + g); tilt = 26 if n > 1 else 0
        poly = [(m, y0 + (tilt if i else 0)), (W - m, y0), (W - m, y0 + ph - (tilt if i < n - 1 else 0)), (m, y0 + ph)]
        box = (m, int(y0), W - m, int(y0 + ph))
        img = cover(trim(src(nm)), (box[2] - box[0], box[3] - box[1]), (focus or {}).get(nm, (0.5, 0.45)))
        mask = Image.new("L", pg.size, 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
        layer = Image.new("L", pg.size, 255); layer.paste(img, box[:2])
        pg.paste(layer, (0, 0), mask); d.line(poly + [poly[0]], fill=0, width=7)
    pg.save(os.path.join(DIR, out + ".png")); return out


def glow_eye(out):
    """ตาซ้ายของเรน (ข้างแผลเป็น) เรืองแสง + วงเวท — วาดบนภาพหน้าจริง"""
    im = src("13_rain"); iw, ih = im.size
    ex, ey = 0.232 * iw, 0.389 * ih                          # ตำแหน่งตาข้างแผลเป็นในภาพต้นฉบับ
    cw = 0.62 * iw; ch = cw * 16 / 9
    x0 = max(0, min(ex - cw * 0.42, iw - cw)); y0 = max(0, min(ey - ch * 0.45, ih - ch))
    c = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    c = ImageEnhance.Brightness(c).enhance(0.55)
    c = c.filter(ImageFilter.UnsharpMask(3, 120, 2))
    px, py = (ex - x0) / cw * W, (ey - y0) / ch * H
    fx = Image.new("L", (W, H), 0); d = ImageDraw.Draw(fx)
    for r, wd in ((70, 5), (105, 4), (150, 3)):
        d.ellipse([px - r, py - r * 0.75, px + r, py + r * 0.75], outline=255, width=wd)
    for k in range(12):                                     # ลายวงเวท
        a = k * math.pi / 6; r0, r1 = 75, 150
        d.line([(px + r0 * math.cos(a), py + r0 * 0.75 * math.sin(a)), (px + r1 * math.cos(a), py + r1 * 0.75 * math.sin(a))], fill=255, width=3)
    rng = np.random.default_rng(5)
    for _ in range(140):                                    # เส้นแสงพุ่งออก
        a = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(160, 230); r1 = r0 + rng.uniform(60, 420)
        d.line([(px + r0 * math.cos(a), py + r0 * math.sin(a)), (px + r1 * math.cos(a), py + r1 * math.sin(a))], fill=int(rng.uniform(120, 255)), width=2)
    core = Image.new("L", (W, H), 0); ImageDraw.Draw(core).ellipse([px - 60, py - 42, px + 60, py + 42], fill=255)
    glow = core.filter(ImageFilter.GaussianBlur(70))
    out_im = np.maximum(np.asarray(c), np.asarray(fx)).astype(float)
    out_im = np.clip(out_im + np.asarray(glow) * 1.3 + np.asarray(core.filter(ImageFilter.GaussianBlur(12))) * 1.0, 0, 255)
    Image.fromarray(out_im.astype(np.uint8)).save(os.path.join(DIR, out + ".png")); return out


def copy(name, out=None):
    out = out or name; src(name).save(os.path.join(DIR, out + ".png")); return out


def build_images():
    os.makedirs(DIR, exist_ok=True)
    for n in ["02_title", "04_pim", "07_face", "09_claw", "10_block", "11_back", "13_rain", "16_lunge", "17_slash",
              "18_dissolve", "20_mom", "21_empty", "22_roof", "23_eyes"]:
        copy(n)
    glow_eye("eye_glow")
    crop("13_rain", 0.28, 0.42, 0.5, "rain_eyes")            # ช็อตแรก: ตาพระเอก (ฮุก)
    crop("04_pim", 0.5, 0.42, 0.62, "pim_close")             # หน้าพิมใกล้ (ตอนกลัว)
    crop("07_face", 0.5, 0.62, 0.62, "mon_mouth")            # ปากปีศาจ
    crop("13_rain", 0.74, 0.8, 0.55, "rain_katana")          # ด้ามดาบที่ไหล่ (เก็บดาบ)
    page(["01_street", "03_busstop"], "page_open")
    page(["05_lamp", "06_far"], "page_dark", {"06_far": (0.5, 0.3)})
    page(["04_pim", "13_rain"], "page_meet", {"04_pim": (0.5, 0.3), "13_rain": (0.5, 0.3)})


SHOTS = [  # (ภาพ, กล้อง, บท, SFX ตัวหนังสือ, เสียง SFX, ทรานสิชัน, สั่น)
    ("rain_eyes", "in", [N("คืนที่ฝนตกหนักที่สุดของปี...", pos=BOT)], [], [(0, "wind"), (0, "sting")], "cut", None),
    ("02_title", "up", [N("นักล่าตาเดียว", "ตอนที่ 1 : คืนฝนตก", pos=[0.5, 0.6])],
     [FX("นักล่าตาเดียว", (0.5, 0.44), 140, 0, 0.05)], [(0.05, "impact")], "flash", None),
    ("page_open", "down", [N("คืนนั้น ถนนว่างเปล่า...", pos=[0.5, 0.1]),
                           N("เด็กหญิงชื่อพิม นั่งรอแม่อยู่คนเดียว", "เด็กหญิงชื่อ \"พิม\"\nนั่งรอแม่อยู่คนเดียว", pos=[0.5, 0.36])], [], [(0, "wind")], "push", None),
    ("04_pim", "in", [T("GIRL", "แม่... ทำไมยังไม่มาอีก", "แม่...\nทำไมยังไม่มาอีก", TOP_R)], [], [], "push", None),
    ("page_dark", "down", [N("ไฟถนนดับลง... ทีละดวง", "ไฟถนนดับลง...\nทีละดวง", pos=[0.5, 0.1]),
                           N("แล้วมีบางอย่าง... เดินเข้ามา", "แล้วมีบางอย่าง...\nเดินเข้ามา", pos=[0.5, 0.86])],
     [FX("แปะ... แปะ...", (0.72, 0.36), 70, 8)], [(0, "creak"), (2.2, "step"), (2.9, "step")], "push", None),
    ("07_face", "slam", [T("MON", "เด็กหลงทาง... อร่อยที่สุด", "เด็กหลงทาง...\nอร่อยที่สุด", TOP, style="shout")], [], [(0, "roar")], "flash", [0, 1.0, 10]),
    ("pim_close", "slam", [T("GIRL", "อย่า... อย่าเข้ามานะ!", "อย่า...\nอย่าเข้ามานะ!", TOP_R, style="wobble")], [], [(0, "sting2")], "push", [0, 0.6, 6]),
    ("09_claw", "down", [N("มือปีศาจยื่นลงมาหาพิม", pos=TOP)], [FX("ฟุ่บ!", (0.3, 0.75), 120, -10)], [(0, "whoosh")], "flash", None),
    ("10_block", "slam", [N("แต่ดาบเล่มหนึ่ง... รับไว้ได้ทัน!", "แต่ดาบเล่มหนึ่ง...\nรับไว้ได้ทัน!", pos=TOP)],
     [FX("เคร้ง!!", (0.5, 0.78), 160, -6)], [(0, "impact")], "flash", [0, 0.8, 14]),
    ("11_back", "out", [T("RAIN", "หลับตาไว้นะ หนู", "หลับตาไว้นะ หนู", TOP_R)], [], [(0, "wind")], "push", None),
    ("page_meet", "down", [T("GIRL", "พี่... เป็นใครคะ", "พี่...\nเป็นใครคะ", [0.7, 0.1]),
                           T("RAIN", "พี่ชื่อเรน... นักล่าปีศาจ", "พี่ชื่อ \"เรน\"...\nนักล่าปีศาจ", [0.32, 0.58])], [], [(1.6, "sting")], "push", None),
    ("mon_mouth", "slam", [T("MON", "นักล่า!? ข้าจะกินเจ้าก่อน!", "นักล่า!?\nข้าจะกินเจ้าก่อน!!", TOP, style="shout")],
     [FX("กร๊าาา!!", (0.3, 0.8), 120, 12)], [(0, "roar")], "flash", [0, 1.4, 9]),
    ("eye_glow", "in", [T("RAIN", "ตาข้างนี้... มองเห็นจุดตายของปีศาจ", "ตาข้างนี้...\nมองเห็นจุดตายของปีศาจ", BOT)], [], [(0, "sparkle"), (0, "sting2")], "flash", None),
    ("16_lunge", "slam", [T("MON", "ตายซะ!!", "ตายซะ!!!", TOP, style="shout", size=58)], [FX("ซู่ววว!!", (0.4, 0.8), 120, -8)], [(0, "whoosh")], "flash", [0, 0.8, 10]),
    ("17_slash", "slam", [N("ฟันเดียว...", pos=TOP)], [FX("ฉัวะ!!", (0.5, 0.78), 170, -6, 0.05)], [(0, "swish"), (0.1, "boom")], "flash", [0, 1.0, 18]),
    ("18_dissolve", "out", [N("...ปีศาจก็สลายเป็นควัน", pos=TOP)], [], [(0, "wind"), (0, "sparkle")], "flash", None),
    ("rain_katana", "in", [N("เรนเก็บดาบเข้าฝัก", pos=TOP)], [FX("แกร๊ก", (0.65, 0.4), 90, 8, 0.6)], [(0.6, "impact")], "push", None),
    ("20_mom", "in", [T("MOM", "พิม! แม่ขอโทษนะลูก แม่มาช้า", "พิม! แม่ขอโทษนะลูก\nแม่มาช้า", TOP_L)], [], [], "push", None),
    ("21_empty", "slow", [T("GIRL", "พี่เรน ขอบคุณ... เอ๊ะ หายไปแล้ว", "พี่เรน ขอบคุณ...\nเอ๊ะ หายไปแล้ว", TOP)], [], [(0, "wind")], "push", None),
    ("22_roof", "right", [N("ทุกคืนที่ฝนตก... เขาจะออกล่า", "ทุกคืนที่ฝนตก...\nเขาจะออกล่า")], [], [(0, "wind")], "push", None),
    ("23_eyes", "in", [T("EYES", "ตาข้างนั้น... ต้องเป็นของข้า", "ตาข้างนั้น...\nต้องเป็นของข้า", TOP, style="wobble")], [], [(0, "sting")], "flash", None),
    ("02_title", "slow", [N("เขาคือใคร? ติดตามตอนต่อไป", "นักล่าตาเดียว... คือใคร?", pos=[0.5, 0.42], size=54),
                          N("กดติดตามไว้เลย!", "กดติดตาม! ตอนต่อไปมาแน่", pos=BOT, style="box_light")],
     [FX("ตอนต่อไป...", (0.5, 0.22), 100, 0, 0)], [(0, "sting")], "flash", None),
]


def write():
    slides = []
    for i, (img, cam, lines, fx, sfx, trans, shake) in enumerate(SHOTS):
        d = dict(name=f"{i + 1:02d}_{img}", image=img + ".png", clean=False, margin=0 if img.startswith("page") else 30,
                 cam=CAM[cam] if not img.startswith("page") else [1.06, 1.06, [0.5, 0.36], [0.5, 0.64]],
                 trans=trans, lines=lines, fx=fx, sfx=[list(x) for x in sfx],
                 hold=HOLD + (2.0 if img.startswith("page") else 0))
        if shake: d["shake"] = shake
        slides.append(d)
    json.dump(dict(out="ep04_edit_1x.mp4", music_lift="15_17_slash", slides=slides),
              open(os.path.join(DIR, "project.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def render():
    import make_manga as M, neural_voice, make_from_drawings as D
    neural_voice.install()
    M.CUT = None
    M.LEAD, M.GAP, M.TAIL, M.TR = 0.35, 0.3, 0.7, 0.3
    M.VO_GAIN, M.FX_GAIN, M.MUSIC_GAIN = 1.15, 0.3, 0.32
    M.FX_PEAK, M.FX_DUCK = 0.35, 0.7
    sys.argv = [sys.argv[0], os.path.join(DIR, "project.json")]
    D.main()
    s, dst = os.path.join(M.OUT, "ep04_edit_1x.mp4"), os.path.join(M.OUT, "ep04_final_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", s, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    os.remove(s); print("final ->", dst)


if __name__ == "__main__":
    build_images(); write()
    if "noren" not in sys.argv: render()
