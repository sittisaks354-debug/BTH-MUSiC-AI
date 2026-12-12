"""Python -> Revideo: สร้างเสียงพากย์/มิกซ์ (ระบบเดิม) แล้วส่งจังหวะเวลาเป็น JSON ให้ Revideo วาดภาพ
ใช้:  python3 revideo/export_timeline.py            (เรื่องออฟฟิศตอนแรก)
"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import make_office_v3 as O
from PIL import Image, ImageEnhance, ImageFilter

PUB = os.path.join(HERE, "public"); os.makedirs(os.path.join(PUB, "bg"), exist_ok=True)
O.BUILD = os.path.join(ROOT, "build_office_revideo"); os.makedirs(O.BUILD, exist_ok=True)

# ฉากหลัง AI: ตัดลายน้ำ + ครอปเต็มจอ + เบลอ + เร่งสี (ทำครั้งเดียว Revideo แค่ผสม)
for nm in ("day", "night"):
    dst = os.path.join(PUB, "bg", nm + ".jpg")
    if os.path.exists(dst): continue
    im = Image.open(os.path.join(ROOT, "office_bg", nm + ".jpg")).convert("RGB"); im = im.crop((0, 0, im.width, int(im.height * 0.96)))
    W, H = 1300, 2310                                     # ใหญ่กว่าจอนิดหน่อย กล้องแพนได้
    sc = max(W / im.width, H / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(7))).enhance(1.25).save(dst, quality=92)

# ฉาก AI หลายมุม (make_ai_scenes.py)
os.makedirs(os.path.join(PUB, "bg", "ai"), exist_ok=True)
AI = os.path.join(ROOT, "office_bg", "ai")
for f in os.listdir(AI) if os.path.isdir(AI) else []:
    if f.endswith(".jpg") and not f.endswith("_raw.jpg"): shutil.copy(os.path.join(AI, f), os.path.join(PUB, "bg", "ai", f))

total = O.build(); O.SHOTS[-1]["end"] = total
wav = O.mix_audio(O.SHOTS, total); shutil.copy(wav, os.path.join(PUB, "mix.wav"))
tl = dict(total=total, speed=O.SPEEDUP, shots=[dict(name=S["name"], start=S["start"], D=S["D"], lines=[
    dict(spk=L["spk"], a=L["a"], b=L["b"], txt=L["txt"], pos=L["pos"], tail=L["tail"], env=[round(float(e), 2) for e in L["env"]])
    for L in S["L"]]) for S in O.SHOTS])
json.dump(tl, open(os.path.join(HERE, "src", "timeline.json"), "w"), ensure_ascii=False)
print(f"timeline {total:.1f}s -> src/timeline.json + public/mix.wav")
