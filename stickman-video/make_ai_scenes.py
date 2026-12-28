#!/usr/bin/env python3
"""สร้างฉากหลังการ์ตูนด้วย AI ฟรี (Pollinations) + ขยายให้คมด้วย Real-ESRGAN anime (CPU)
    python3 make_ai_scenes.py [ชื่อฉาก ...]       -> office_bg/ai/<ชื่อ>.jpg (1300x2310 สำหรับ Revideo)
กฎ: สั่ง "no people" เสมอ + เว้นพื้นที่ว่างกลางล่างให้ตัวละครยืน / ฉากคู่ day-sunset-night ใช้ seed เดียวกันให้มุมใกล้กัน
"""
import os, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageEnhance, ImageFilter
import upscale_panels as U

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "office_bg", "ai"); os.makedirs(OUT, exist_ok=True)
STYLE = ("2D cartoon animation background art, no people, no characters, empty scene, flat cel-shaded painting, clean thin dark outlines, "
         "soft gradients, vibrant colors, high quality webcomic background, vertical composition, eye level camera")
DESK = "view of an office wall behind a work cubicle, large window with city skyline, bookshelf, potted plant, wall clock, empty space in lower half"
WIDE = "spacious modern open plan office, rows of desks with computer monitors, office chairs, big windows with city skyline, plants, empty floor in center foreground"
SCENES = {
    "office_day":  (WIDE + ", bright daytime, warm sunlight beams", 21),
    "office_night": (WIDE + ", late at night, dark blue mood, only a few desk lamps on, city lights through windows", 21),
    "desk_day":    (DESK + ", bright daytime, sunny blue sky", 33),
    "desk_sunset": (DESK + ", golden sunset, orange sky, long warm shadows", 33),
    "desk_night":  (DESK + ", late night, dark sky with city lights, cool blue light", 33),
    "meeting_sunset": ("empty corporate meeting room, long conference table with chairs, whiteboard, projector screen, glass wall, plants, golden sunset light through windows, orange sky", 45),
    "meeting_day": ("empty corporate meeting room, long conference table with chairs, whiteboard, projector screen, glass wall, plants, bright daylight", 45),
}

def fetch(prompt, seed, path):
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt + ", " + STYLE) + f"?width=768&height=1344&seed={seed}&nologo=true&model=flux"
    for k in range(6):
        try:
            data = urllib.request.urlopen(url, timeout=180).read()
            if len(data) > 20000: open(path, "wb").write(data); return True
        except Exception as e:
            print("  retry", k + 1, e, flush=True)
        time.sleep(6 * (k + 1))
    return False

def upscale_tiled(im, net, tile=192, pad=12):
    """ขยายทีละชิ้น (ประหยัดแรม) แล้วต่อกลับ"""
    out = Image.new("RGB", (im.width * 4, im.height * 4))
    for y in range(0, im.height, tile):
        for x in range(0, im.width, tile):
            box = (max(0, x - pad), max(0, y - pad), min(im.width, x + tile + pad), min(im.height, y + tile + pad))
            up = U.upscale(im.crop(box), net)
            cx, cy = (x - box[0]) * 4, (y - box[1]) * 4
            w, h = min(tile, im.width - x) * 4, min(tile, im.height - y) * 4
            out.paste(up.crop((cx, cy, cx + w, cy + h)), (x * 4, y * 4))
    return out

def main(names):
    net = U.ncnn.Net(); net.opt.use_vulkan_compute = False; net.opt.num_threads = 2
    net.load_param(U.MODEL + ".param"); net.load_model(U.MODEL + ".bin")
    for nm in names:
        prompt, seed = SCENES[nm]; raw = os.path.join(OUT, nm + "_raw.jpg"); dst = os.path.join(OUT, nm + ".jpg")
        if os.path.exists(dst): print("skip", nm); continue
        if not os.path.exists(raw) and not fetch(prompt, seed, raw): print("FAIL", nm); continue
        im = Image.open(raw).convert("RGB"); im = im.crop((0, 0, im.width, int(im.height * 0.95)))       # ตัดลายน้ำล่าง
        im = im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS) if im.width > 640 else im
        up = upscale_tiled(im, net)
        W, H = 1300, 2310; sc = max(W / up.width, H / up.height)
        up = up.resize((int(up.width * sc) + 1, int(up.height * sc) + 1), Image.LANCZOS)
        up = up.crop(((up.width - W) // 2, (up.height - H) // 2, (up.width - W) // 2 + W, (up.height - H) // 2 + H))
        up = ImageEnhance.Color(up.filter(ImageFilter.GaussianBlur(2.5))).enhance(1.15)          # เบลอนิดๆ ให้ตัวละครเด่น
        up.save(dst, quality=90); print(nm, im.size, "->", up.size, flush=True)

if __name__ == "__main__":
    main(sys.argv[1:] or list(SCENES))
