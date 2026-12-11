#!/usr/bin/env python3
"""มังงะสไลด์ 9:16 จาก "ภาพวาดจริง" (ไม่วาดด้วยรูปทรงในโค้ด)

ใส่ภาพของคุณไว้ใน stickman-video/manga_panels/ ตามชื่อ (png/jpg/webp ได้หมด):
    01_hook  02_title  03_alley  04_mint  05_power  06_leap  07_land  08_stuck  09_punch  10_cta
ภาพจะถูกแปลงเป็นขาวดำแบบหมึกมังงะ ครอปเต็มจอ 9:16 + ซูมกล้อง + ลูกโป่งคำพูด + เสียงพากย์ 1.5x + เอฟเฟกต์ + เพลง
ภาพไหนยังไม่มี จะขึ้นหน้าว่าง "ใส่ภาพ ..." แทน

    python3 make_manga_images.py            -> output/manga_images_9x16.mp4
    PREVIEW=1 python3 make_manga_images.py  -> build_manga/img_prev_XX.png
คำสั่งสร้างภาพ (prompt) สำหรับเครื่องมือ AI วาดภาพฟรี: manga_panels/PROMPTS.md
"""
import os, glob
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFilter
import make_manga as M
from make_manga import bubble, sfx, W, H, AW, AH, FONT_B, font

PANELS = os.path.join(M.HERE, "manga_panels")
ORDER = ["hook", "title", "alley", "mint", "power", "leap", "land", "stuck", "punch", "cta"]


def find(i, name):
    for f in sorted(glob.glob(os.path.join(PANELS, f"{i + 1:02d}_{name}.*"))):
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")): return f
    return None


def load(i, name):
    f = find(i, name)
    if not f:
        im = Image.new("L", (AW, AH), 235); d = ImageDraw.Draw(im)
        d.rectangle([40, 40, AW - 40, AH - 40], outline=0, width=8)
        d.text((AW / 2, AH / 2), f"ใส่ภาพ\n{i + 1:02d}_{name}.png", font=font(FONT_B, 90), fill=0, anchor="mm", align="center")
        return im
    im = ImageOps.exif_transpose(Image.open(f)).convert("L")
    im = ImageOps.autocontrast(im, cutoff=1)                       # หมึกดำสนิท กระดาษขาว
    im = ImageEnhance.Contrast(im).enhance(1.25).filter(ImageFilter.UnsharpMask(2, 80, 3))
    return ImageOps.fit(im, (AW, AH), Image.LANCZOS, centering=(0.5, 0.4))   # ครอปเต็มจอ 9:16


# ลูกโป่งคำพูดวางโซนบน/กลาง (ไม่รู้ตำแหน่งปากในภาพ จึงไม่ใส่หาง) — เลี่ยงขอบล่าง 380px ของแอป
SPOTS = [(540, 300), (540, 560), (540, 820)]
for i, S in enumerate(M.SLIDES):
    S["art"] = (lambda i=i, n=S["name"]: load(i, n))
    S["cam"] = (1.0, 1.08, (540, 900), (540, 960))
    new = []
    for j, (spk, say, ov) in enumerate(S["lines"]):
        txt = say.replace("... ", "...\n") if len(say) > 18 else say
        style = "box_light" if spk == "NARR" else ("shout" if "!" in say and spk == "KAI" else "round")
        x, y = SPOTS[j % len(SPOTS)]
        new.append((spk, say, None if ov is None else (lambda t=txt, st=style, x=x, y=y: bubble(t, x, y, 50, st))))
    S["lines"] = new
    if S["name"] == "title":
        S["fx"] = [(0.05, lambda: sfx("ฮีโร่ประจำซอย", 540, 1250, 150, -4, inv=True, width=940)),
                   (0.35, lambda: bubble("ตอนที่ 1 : ภารกิจแรก", 540, 1420, 48, "box_dark"))]
    if S["name"] == "cta":
        S["fx"] = [(0.0, lambda: sfx("ตอนหน้า...", 540, 1250, 96, 0, inv=True))]
M.OUT_NAME, M.PREFIX = "manga_images_9x16.mp4", "img_"

if __name__ == "__main__":
    os.makedirs(PANELS, exist_ok=True)
    print("ภาพที่พบ:", [os.path.basename(find(i, n) or "-") for i, n in enumerate(ORDER)])
    M.main()
