"""VIDEO AUDIT — ดึงภาพ ต้น/กลาง/ท้าย ของทุกช็อตจากไฟล์วิดีโอจริง (อ่านอย่างเดียว ไม่แก้ไฟล์ต้นฉบับ)
    python3 studio/system/audit_video.py midnight01 [video.mp4]
 -> output/audit/<name>_sheet{1..}.jpg  (7 ช็อต/แผ่น: 3 เฟรม + กล้อง/ท่า/บท)
 -> studio/system/data/audit/<name>_stats.json  (ความยาวช็อต, กล้อง, การเคลื่อนกล้อง, ท่า, ความสว่างเฉลี่ย, ช็อตมืดเกิน)
"""
import collections, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageStat
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
name = sys.argv[1]
video = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "output", "covers", f"{name}_cover.mp4")
J = json.load(open(os.path.join(ROOT, "lift", "out", f"{name}.json")))
OUT = os.path.join(ROOT, "output", "audit"); TMP = os.path.join(ROOT, f"build_audit_{name}"); DAT = os.path.join(HERE, "data", "audit")
for d in (OUT, TMP, DAT): os.makedirs(d, exist_ok=True)
TH = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansThai-Bold.ttf", 22)
EN = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
W, H = 200, 356
rows, stats = [], []
for i, s in enumerate(J["shots"]):
    t0, D, v = s["start"], s["D"], s["v"]; fr = []
    for k, t in enumerate((t0 + .25, t0 + D / 2, t0 + D - .25)):
        f = os.path.join(TMP, f"s{i:02d}_{k}.jpg")
        if not os.path.exists(f):
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", "scale=270:480", "-y", f], check=True)
        fr.append(f)
    lum = [round(ImageStat.Stat(Image.open(f).convert("L")).mean[0], 1) for f in fr]
    ch = {a: f"{b.get('pose', '-')}/{b.get('expr', '-')}" for a, b in v.get("ch", {}).items()}
    spk = sorted({l["spk"] for l in s["lines"]})
    st = dict(shot=f"SH{i + 1:02d}", start=round(t0, 2), dur=round(D, 2), cam=v.get("cam", ""), move=v.get("move", ""), light=v.get("light", ""),
              chars=ch, speakers=spk, speaker_off_screen=[x for x in spk if x not in ch and x not in ("NAR", "NARR", "???", "SHADE")],
              luma=lum, dark=max(lum) < 25, line=(s["lines"][0]["txt"].replace("\n", " ") if s["lines"] else ""))
    stats.append(st); rows.append((st, fr))
for p in range(0, len(rows), 7):
    grp = rows[p:p + 7]; im = Image.new("RGB", (3 * W + 560, len(grp) * H), (18, 18, 28)); d = ImageDraw.Draw(im)
    for r, (st, fr) in enumerate(grp):
        for k, f in enumerate(fr): im.paste(Image.open(f).resize((W, H)), (k * W, r * H))
        y = r * H + 8
        d.text((3 * W + 12, y), f"{st['shot']}  {st['start']:.1f}s  ({st['dur']:.1f}s)", font=EN, fill=(255, 220, 90)); y += 32
        d.text((3 * W + 12, y), f"cam {st['cam']} / {st['move']} {st['light']}", font=EN, fill=(255, 255, 255)); y += 32
        for a, b in list(st["chars"].items())[:4]: d.text((3 * W + 12, y), f"{a}: {b}", font=EN, fill=(170, 200, 255)); y += 28
        d.text((3 * W + 12, y), st["line"][:30], font=TH, fill=(220, 220, 220)); y += 32
        if st["dark"]: d.text((3 * W + 12, y), "DARK", font=EN, fill=(255, 90, 90))
    im.save(os.path.join(OUT, f"{name}_sheet{p // 7 + 1}.jpg"), quality=86)
summary = dict(name=name, video=os.path.relpath(video, ROOT), total=round(J["total"], 1), shots=len(stats),
               dur_counter=collections.Counter(round(s["dur"], 1) for s in stats).most_common(4),
               cam_counter=collections.Counter(s["cam"].split(":")[0] for s in stats).most_common(),
               move_counter=collections.Counter(s["move"] for s in stats).most_common(),
               pose_counter=collections.Counter(b.split("/")[0] for s in stats for b in s["chars"].values()).most_common(),
               dark_shots=[s["shot"] for s in stats if s["dark"]], speaker_off_screen=[(s["shot"], s["speaker_off_screen"]) for s in stats if s["speaker_off_screen"]])
json.dump(dict(summary=summary, shots=stats), open(os.path.join(DAT, f"{name}_stats.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1))
