#!/usr/bin/env python3
"""สร้างภาพช่องมังงะด้วย AI ฟรี (Pollinations / FLUX, ไม่ต้องใช้คีย์) จากตารางใน pro_panels/PROMPTS.md

    python3 make_ai_panels.py              # สร้างทุกภาพที่ยังไม่มี
    python3 make_ai_panels.py 05 07        # สร้างใหม่เฉพาะภาพหมายเลข 05, 07
    SEED=7 python3 make_ai_panels.py 05    # ลองแบบอื่น (เปลี่ยน seed)
แล้วรัน: python3 make_from_drawings.py pro_panels/project.json
"""
import os, re, sys, time, io, urllib.parse, urllib.request
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.abspath(os.environ.get("PANELS", os.path.join(HERE, "pro_panels")))   # PANELS=โฟลเดอร์อื่นได้
W, H = 768, 1344           # 9:16


def parse():
    md = open(os.path.join(DIR, "PROMPTS.md"), encoding="utf-8").read()
    style = re.search(r"## สไตล์.*?\n`([^`]+)`", md, re.S).group(1)
    chars = dict(re.findall(r"- \*\*(\w+)\*\* = `([^`]+)`", md))
    rows = re.findall(r"^\| `(\d\d_\w+\.png)` \| [^|]+ \| (.+?) \|$", md, re.M)
    out = []
    for fn, p in rows:
        for k, v in chars.items(): p = re.sub(rf"\b{k}\b", v, p)
        out.append((fn, f"{style.split(', ')[0]}, {style.split(', ')[1]}: {p}. {style}"))
    return out


def fetch(prompt, path, seed):
    q = urllib.parse.quote(prompt[:1800])
    url = f"https://image.pollinations.ai/prompt/{q}?width={W}&height={H}&nologo=true&seed={seed}&model=flux"
    for att in range(8):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "manga-video-tool"}), timeout=240).read()
            im = Image.open(io.BytesIO(data)).convert("RGB" if os.environ.get("COLOR") else "L")   # COLOR=1 = ภาพสี
            im = im.crop((0, 0, im.width, int(im.height * 0.965)))             # ตัดลายน้ำด้านล่าง
            if not os.environ.get("COLOR"): im = ImageOps.autocontrast(im, cutoff=(0.5, 0.5))
            im.save(path); time.sleep(16); return             # บริการฟรี: ~1 ภาพ / 15 วิ
        except Exception as e:
            print("  retry", att + 1, e, flush=True); time.sleep(20 * (att + 1))
    raise RuntimeError("failed: " + path)


def main():
    only = sys.argv[1:]; seed = int(os.environ.get("SEED", "11"))
    for i, (fn, prompt) in enumerate(parse()):
        path = os.path.join(DIR, fn)
        if only and fn[:2] not in only: continue
        if not only and os.path.exists(path): continue
        print("->", fn, flush=True); fetch(prompt, path, seed + i)


if __name__ == "__main__":
    main()
