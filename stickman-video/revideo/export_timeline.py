"""Python -> Revideo: สร้างเสียงพากย์/มิกซ์ (ระบบเดิม) แล้วส่งจังหวะเวลาเป็น JSON ให้ Revideo วาดภาพ
ใช้:  python3 revideo/export_timeline.py [ไฟล์ตอน.py ที่มี SHOTS] [ชื่อ]
      ไม่ใส่อะไร = ตอน "office" (SHOTS ใน make_office_v3.py)
ผลลัพธ์: src/timelines/<ชื่อ>.json + public/<ชื่อ>_mix.wav
"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import make_office_v3 as O
from PIL import Image, ImageEnhance, ImageFilter

PUB = os.path.join(HERE, "public"); os.makedirs(os.path.join(PUB, "bg"), exist_ok=True)
import importlib.util
EP = sys.argv[1] if len(sys.argv) > 1 else None
NAME = sys.argv[2] if len(sys.argv) > 2 else ("office" if not EP else os.path.splitext(os.path.basename(EP))[0])
if EP:                                                    # ตอนใหม่: ใช้ SHOTS จากไฟล์ตอน
    spec = importlib.util.spec_from_file_location("ep", os.path.abspath(EP)); ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
    O.SHOTS = ep.SHOTS
    O.SPEEDUP = getattr(ep, "SPEED", O.SPEEDUP)          # ตอนยาวเร่งน้อยลงได้ (เช่น SPEED = 1.15)
    if hasattr(ep, "setup"): ep.setup(O)                  # เสียงตัวละคร/SFX/เพลงเฉพาะตอน
O.BUILD = os.path.join(ROOT, "build_revideo_" + NAME); os.makedirs(O.BUILD, exist_ok=True)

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
def _ct(v, S):                                            # เวลาเสียงเอฟเฟกต์แบบอิงบทพูด "a0" / "b1+0.2"
    if isinstance(v, str):
        k, off = v[:2], float(v[2:] or 0); L = S["L"][int(k[1])]; return (L["a"] if k[0] == "a" else L["b"]) + off   # รองรับ "+x" และ "-x"
    return v
for S in O.SHOTS: S["sfx"] = [(_ct(t, S), n) for t, n in S["sfx"]]
wav = O.mix_audio(O.SHOTS, total); shutil.copy(wav, os.path.join(PUB, NAME + "_mix.wav"))
tl = dict(total=total, speed=O.SPEEDUP, shots=[dict(name=S["name"], start=S["start"], D=S["D"], lines=[
    dict(spk=L["spk"], a=L["a"], b=L["b"], txt=L["txt"], pos=L["pos"], tail=L["tail"], env=[round(float(e), 2) for e in L["env"]])
    for L in S["L"]]) for S in O.SHOTS])
os.makedirs(os.path.join(HERE, "src", "timelines"), exist_ok=True)
json.dump(tl, open(os.path.join(HERE, "src", "timelines", NAME + ".json"), "w"), ensure_ascii=False)
print(f"timeline {total:.1f}s -> src/timelines/{NAME}.json + public/{NAME}_mix.wav")
