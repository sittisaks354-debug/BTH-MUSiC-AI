#!/usr/bin/env python3
"""ทำวิดีโอมังงะ 9:16 จาก "ภาพวาดจริง" (สแกน/ถ่ายรูปหน้ากระดาษ) — ใส่กล้องเคลื่อนไหว ลูกโป่งคำพูด เสียงพากย์ 1.5x เพลง เอฟเฟกต์

วิธีใช้
  1) แบบเร็ว: ทุกภาพในโฟลเดอร์ = 1 สไลด์ (ไม่มีบทพูด)
       python3 make_from_drawings.py --images my_pages/*.jpg --out my_manga.mp4
  2) แบบมีบท: เขียนไฟล์โปรเจกต์ JSON (ดูตัวอย่าง drawings/example_project.json)
       python3 make_from_drawings.py drawings/example_project.json
     PREVIEW=1 = เซฟภาพตัวอย่างทุกสไลด์ไว้ใน build_manga/

JSON ต่อสไลด์:
  image   : พาธรูป (สัมพัทธ์กับไฟล์ JSON)
  crop    : [x0, y0, x1, y1] พิกเซลในรูป (ตัดเฉพาะช่องที่ต้องการ) ไม่ใส่ = ทั้งภาพ
  cam     : [z0, z1, [fx0, fy0], [fx1, fy1]]  ซูมเริ่ม/จบ + จุดโฟกัส (0-1 ของจอ)  ไม่ใส่ = ซูมเข้าช้าๆ
  trans   : "push" | "flash" | "cut"
  shake   : [เริ่ม, จบ, แรง]
  clean   : false = ไม่ปรับแสง (ใช้กับภาพจาก AI/ดิจิทัล), true = เกลี่ยแสงภาพถ่ายกระดาษ
  margin  : ขอบรอบภาพ (พิกเซล) 0 = เต็มจอ (เหมาะกับภาพ 9:16 จาก AI)
  lines   : [{"spk": "NARR|HERO|MON|KID|GIRL", "say": "ข้อความพากย์", "text": "ข้อความในลูกโป่ง (\\n ขึ้นบรรทัด)",
              "style": "round|shout|wobble|box_dark|box_light", "pos": [x, y], "tail": [x, y], "size": 50}]   (pos/tail = 0-1 ของจอ)
  fx      : [{"t": 0.1, "text": "ตูม!!", "pos": [0.5, 0.8], "size": 140, "rot": -8}]   ตัวหนังสือเอฟเฟกต์เสียง
  sfx     : [[เวลา, "impact|whoosh|swish|thud|sting|sting2|rumble|sparkle|boom|roar|step|wind"]]
"""
import os, sys, json, glob, argparse, math
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageChops
import make_manga as M
import make_manga_ink as I          # เสียงเอฟเฟกต์/ดนตรีโทนจริงจัง + ฟอนต์ตัวตรง

W, H, AW, AH = M.W, M.H, M.AW, M.AH
M.VOICE.update({"HERO": (0.80, M.SPEED, "shifted"), "GIRL": (1.12, M.SPEED, "preserved")})


def clean(img):
    """ภาพถ่ายหน้ากระดาษ -> ขาวดำคมชัด: เกลี่ยแสงไม่สม่ำเสมอ + ยืดคอนทราสต์"""
    g = ImageOps.exif_transpose(img).convert("L")
    bg = g.resize((max(1, g.width // 16), max(1, g.height // 16))).filter(ImageFilter.GaussianBlur(3)).resize(g.size, Image.BILINEAR)
    a = np.asarray(g, np.float32) / (np.asarray(bg, np.float32) + 1) * 235
    g = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    g = ImageOps.autocontrast(g, cutoff=(1, 0.5))
    return g.filter(ImageFilter.UnsharpMask(2, 80, 2))


def frame_art(path, crop=None, margin=50, do_clean=True):
    """วางช่องภาพลงเฟรม 9:16: พื้นหลังเบลอจากภาพเดียวกัน + กรอบดำ"""
    src = clean(Image.open(path)) if do_clean else ImageOps.exif_transpose(Image.open(path)).convert("L")
    if crop: src = src.crop(tuple(int(v) for v in crop))
    sw, sh = src.size
    cover = max(AW / sw, AH / sh)
    bgimg = src.resize((int(sw * cover) + 2, int(sh * cover) + 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(28))
    bgimg = bgimg.crop(((bgimg.width - AW) // 2, (bgimg.height - AH) // 2, (bgimg.width - AW) // 2 + AW, (bgimg.height - AH) // 2 + AH))
    bgimg = bgimg.point(lambda v: int(150 + v * 0.38))
    fit = min((AW - 2 * margin) / sw, (AH - 2 * margin) / sh)
    p = src.resize((int(sw * fit), int(sh * fit)), Image.LANCZOS)
    x, y = (AW - p.width) // 2, (AH - p.height) // 2
    sh_ = Image.new("L", (AW, AH), 0); ImageDraw.Draw(sh_).rectangle([x + 14, y + 18, x + p.width + 14, y + p.height + 18], fill=120)
    bgimg = ImageChops.subtract(bgimg, sh_.filter(ImageFilter.GaussianBlur(14)))
    bgimg.paste(p, (x, y))
    ImageDraw.Draw(bgimg).rectangle([x - 4, y - 4, x + p.width + 4, y + p.height + 4], outline=0, width=8)
    return bgimg


def slides_from_project(pj, root):
    out = []
    for i, S in enumerate(pj["slides"]):
        path = os.path.join(root, S["image"])
        cam = S.get("cam", [1.0, 1.08, [0.5, 0.45], [0.5, 0.5]])
        lines = []
        for L in S.get("lines", []):
            def ov(L=L):
                if not L.get("text"): return None
                tail = (L["tail"][0] * W, L["tail"][1] * H) if L.get("tail") else None
                return M.bubble(L["text"], L["pos"][0] * W, L["pos"][1] * H, L.get("size", 50), L.get("style", "round"), tail)
            lines.append((L.get("spk", "NARR"), L["say"], ov if L.get("text") else None))
        fx = [(f.get("t", 0.0), (lambda f=f: M.sfx(f["text"], f["pos"][0] * W, f["pos"][1] * H, f.get("size", 120), f.get("rot", 0))))
              for f in S.get("fx", [])]
        d = dict(name=S.get("name", f"s{i:02d}"), art=(lambda p=path, c=S.get("crop"), mg=S.get("margin", 50), cl=S.get("clean", True): frame_art(p, c, mg, cl)),
                 cam=(cam[0], cam[1], (cam[2][0] * W, cam[2][1] * H), (cam[3][0] * W, cam[3][1] * H)),
                 trans=S.get("trans", "push" if i else "cut"), sfx=[tuple(x) for x in S.get("sfx", [[0.0, "swish"]] if i else [])],
                 fx=fx, lines=lines)
        if S.get("hold"): d["hold"] = S["hold"]
        if "shake" in S: d["shake"] = tuple(S["shake"])
        out.append(d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", nargs="?")
    ap.add_argument("--images", nargs="*")
    ap.add_argument("--out", default=None)
    ap.add_argument("--sec", type=float, default=2.6, help="ความยาวต่อสไลด์ (โหมด --images)")
    a = ap.parse_args()
    if a.project:
        pj = json.load(open(a.project, encoding="utf-8")); root = os.path.dirname(os.path.abspath(a.project))
        out_name = a.out or pj.get("out", "from_drawings_9x16.mp4")
    else:
        files = sorted(sum((glob.glob(g) for g in a.images or []), []))
        if not files: sys.exit("ไม่พบรูปภาพ")
        pj = {"slides": [{"image": os.path.abspath(f), "hold": a.sec, "cam": [1.0, 1.1, [0.5, 0.35], [0.5, 0.6]]} for f in files]}
        root = "/"; out_name = a.out or "from_drawings_9x16.mp4"
    M.SLIDES = slides_from_project(pj, root)
    for S in M.SLIDES:                      # สไลด์ไม่มีบทพูด: ยืดเวลาด้วย TAIL
        if not S["lines"] and S.get("hold"): S["lines"] = []; S["_hold"] = S["hold"]
    M.OUT_NAME, M.PREFIX = os.path.basename(out_name), "draw_"
    _build = M.build
    def build_hold():
        tl, t = _build()
        t = 0.0
        for sl in tl:
            hold = sl["S"].get("_hold")
            if hold: sl["D"] = max(sl["D"], hold)
            if M.CUT: sl["D"] = max(M.CUT, math.ceil(sl["D"] / M.CUT - 1e-6) * M.CUT)
            sl["start"] = t; t += sl["D"]
        return tl, t
    M.build = build_hold
    M.main()


if __name__ == "__main__":
    main()
