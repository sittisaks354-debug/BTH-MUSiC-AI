#!/usr/bin/env python3
"""มังงะขาวดำแบบสไลด์ 9:16 — "นักล่าตาเดียว" (ทำใหม่ทั้งหมด, ประหยัดโควต้า)

หลักการ: ภาพไม่เพี้ยน + ไม่เปลืองโควต้า
  - ภาพใหม่แค่ 19 ภาพ (24 ช็อต) — หน้าตัวละครใช้ภาพพอร์ตเทรตที่ผ่านแล้วซ้ำ (REUSE) แทนการสุ่มหน้าใหม่ทุกช็อต
  - ช็อตแอ็กชันเลี่ยงหน้าคน: ด้านหลัง / เงา / มือ / ดาบ / มอนสเตอร์ไม่มีหน้าชัด
  - ทุกช็อตมีคำพูดหรือคำบรรยาย -> ดูแล้วเข้าใจเรื่อง

    python3 make_ep03.py write
    PANELS=ep03 SEED=31 python3 make_ai_panels.py
    python3 make_ep03.py render
"""
import os, sys, json, subprocess
from make_episode import CAM, N, T, FX, TOP, TOP_L, TOP_R, BOT

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "ep03")
OUT_FINAL = "ep03_final_9x16.mp4"
SPEEDUP = 1.5
HOLD = 4.0
MID = [0.5, 0.42]

STYLE = ("manga lineart, black and white manga panel, clean bold inked line art, screentone shading, anime style, "
         "Japanese shonen manga, not photorealistic, monochrome, rainy night, no text, no speech bubbles, no watermark")
CHARS = {
    "RAIN": "a young man with spiky white hair and a vertical scar over his left eye, wearing a black high-collar long coat",
    "PIM": "a little girl with black twin pigtails in a white raincoat hugging a teddy bear",
    "SHADOW": "a tall thin shadow monster made of black smoke with long claws and glowing white eyes",
}

#  (ไฟล์, prompt หรือ None ถ้าใช้ภาพซ้ำ, กล้อง, บทพูด, ตัวหนังสือ SFX, เสียง SFX, ทรานสิชัน, สั่น)
SHOTS = [
    ("01_street", "WIDE SHOT of an empty city street at night in heavy rain, glowing street lamps, wet road reflections",
     "in", [N("คืนที่ฝนตกหนักที่สุดของปี...")], [], [(0, "wind")], "cut", None),
    ("02_title", "VERY WIDE SHOT of a dark city skyline under a huge full moon, heavy rain, empty sky in the middle",
     "up", [N("นักล่าตาเดียว", "ตอนที่ 1 : คืนฝนตก", pos=[0.5, 0.6])],
     [FX("นักล่าตาเดียว", (0.5, 0.44), 140, 0, 0.05)], [(0.05, "impact")], "flash", None),
    ("03_busstop", "WIDE SHOT of PIM sitting alone on a bench at a bus stop at night, rain, one street lamp",
     "in", [N("เด็กหญิงชื่อพิม นั่งรอแม่อยู่คนเดียว", "เด็กหญิงชื่อ \"พิม\"\nนั่งรอแม่อยู่คนเดียว")], [], [], "push", None),
    ("04_pim", "CLOSE-UP portrait of PIM looking worried with big eyes, rain behind her",
     "in", [T("GIRL", "แม่... ทำไมยังไม่มาอีก", "แม่...\nทำไมยังไม่มาอีก", TOP_R)], [], [], "push", None),
    ("05_lamp", "CLOSE-UP of a street lamp flickering in the rain, sparks, darkness around",
     "slam", [N("แล้วไฟถนนก็ดับลง... ทีละดวง", "แล้วไฟถนนก็ดับลง...\nทีละดวง")], [FX("แปะ... แปะ...", (0.7, 0.3), 80, 8)], [(0, "creak")], "push", None),
    ("06_far", "WIDE SHOT of SHADOW standing at the far end of a dark rainy street, very tall, glowing eyes in the dark",
     "slow", [N("มีบางอย่าง... กำลังเดินเข้ามา", "มีบางอย่าง...\nกำลังเดินเข้ามา")], [], [(0, "step"), (0.9, "step")], "push", None),
    ("07_face", "EXTREME CLOSE-UP of the face of SHADOW, black smoke, glowing white eyes, wide grin with sharp teeth",
     "slam", [T("MON", "เด็กหลงทาง... อร่อยที่สุด", "เด็กหลงทาง...\nอร่อยที่สุด", TOP, style="shout")], [], [(0, "roar")], "flash", [0, 1.0, 10]),
    ("08_scared", None, "slam", [T("GIRL", "อย่า... อย่าเข้ามานะ!", "อย่า...\nอย่าเข้ามานะ!", TOP_R, style="wobble")], [], [(0, "sting2")], "push", [0, 0.6, 6], "04_pim"),
    ("09_claw", "CLOSE-UP of a black smoky monster claw with five long sharp black talons reaching toward the camera, rain, no humans, no girl",
     "down", [N("มือปีศาจยื่นลงมาหาพิม")], [FX("ฟุ่บ!", (0.3, 0.75), 120, -10)], [(0, "whoosh")], "flash", None),
    ("10_block", "object only: a single katana sword blade diagonally across the frame with bright sparks exploding around it, black background, rain streaks, no person, no character, no face",
     "slam", [N("แต่ดาบเล่มหนึ่ง... รับไว้ได้ทัน!", "แต่ดาบเล่มหนึ่ง...\nรับไว้ได้ทัน!")], [FX("เคร้ง!!", (0.5, 0.78), 160, -6)], [(0, "impact")], "flash", [0, 0.8, 14]),
    ("11_back", "SHOT FROM BEHIND of RAIN standing in the rain holding a katana, long coat, a small girl behind his legs",
     "out", [T("RAIN", "หลับตาไว้นะ หนู", "หลับตาไว้นะ หนู", TOP_R)], [], [(0, "wind")], "push", None),
    ("12_ask", None, "in", [T("GIRL", "พี่... เป็นใครคะ", "พี่...\nเป็นใครคะ", TOP_R)], [], [], "push", None, "04_pim"),
    ("13_rain", "MEDIUM CLOSE-UP portrait of RAIN with a calm serious face, katana on his shoulder, rain",
     "in", [T("RAIN", "พี่ชื่อเรน... นักล่าปีศาจ", "พี่ชื่อ \"เรน\"...\nนักล่าปีศาจ", TOP_L)], [], [(0, "sting")], "push", None),
    ("14_mock", None, "slam", [T("MON", "นักล่า!? ข้าจะกินเจ้าก่อน!", "นักล่า!?\nข้าจะกินเจ้าก่อน!!", TOP, style="shout")],
     [FX("กร๊าาา!!", (0.3, 0.8), 120, 12)], [(0, "roar")], "flash", [0, 1.4, 9], "07_face"),
    ("15_eye", "EXTREME CLOSE-UP of one human eye with a scar, the eye glowing bright white with a magic circle pattern inside",
     "in", [T("RAIN", "ตาข้างนี้... มองเห็นจุดตายของปีศาจ", "ตาข้างนี้...\nมองเห็นจุดตายของปีศาจ", TOP)], [], [(0, "sparkle")], "flash", None),
    ("16_lunge", "WIDE SHOT of SHADOW lunging forward with long claws, black smoke trailing, rain, speed lines",
     "slam", [T("MON", "ตายซะ!!", "ตายซะ!!!", TOP, style="shout", size=58)], [FX("ซู่ววว!!", (0.4, 0.8), 120, -8)], [(0, "whoosh")], "flash", [0, 0.8, 10]),
    ("17_slash", "abstract effect only: one huge bright white diagonal slash streak with radial speed lines on a black background, rain drops, no person, no character, no face",
     "slam", [N("ฟันเดียว...", pos=TOP)], [FX("ฉัวะ!!", (0.5, 0.78), 170, -6, 0.05)], [(0, "swish"), (0.1, "boom")], "flash", [0, 1.0, 18]),
    ("18_dissolve", "black smoke and ash scattering and fading into the rain over a dark empty street, no humans",
     "out", [N("...ปีศาจก็สลายเป็นควัน", pos=TOP)], [], [(0, "wind"), (0, "sparkle")], "flash", None),
    ("19_sheathe", None, "out", [N("เรนเก็บดาบเข้าฝัก", pos=TOP)], [FX("แกร๊ก", (0.65, 0.4), 90, 8, 0.6)], [(0.6, "impact")], "push", None, "11_back"),
    ("20_mom", "MEDIUM SHOT of a young mother with long hair kneeling and hugging PIM tightly, both crying with relief, rainy street",
     "in", [T("MOM", "พิม! แม่ขอโทษนะลูก แม่มาช้า", "พิม! แม่ขอโทษนะลูก\nแม่มาช้า", TOP_L)], [], [], "push", None),
    ("21_empty", "WIDE SHOT of an empty bus stop at night after the rain, wet bench, nobody there, puddles",
     "slow", [T("GIRL", "พี่เรน ขอบคุณ... เอ๊ะ หายไปแล้ว", "พี่เรน ขอบคุณ...\nเอ๊ะ หายไปแล้ว", TOP)], [], [(0, "wind")], "push", None),
    ("22_roof", "SHOT FROM BEHIND of RAIN standing on the edge of a tall rooftop looking over the city at night, coat blowing",
     "right", [N("ทุกคืนที่ฝนตก... เขาจะออกล่า", "ทุกคืนที่ฝนตก...\nเขาจะออกล่า")], [], [(0, "wind")], "push", None),
    ("23_eyes", "CLOSE-UP of a horror creature made of black smoke covered with dozens of glowing eyes, total darkness",
     "in", [T("EYES", "ตาข้างนั้น... ต้องเป็นของข้า", "ตาข้างนั้น...\nต้องเป็นของข้า", TOP, style="wobble")], [], [(0, "sting")], "flash", None),
    ("24_next", None, "slow", [N("เขาคือใคร? ติดตามตอนต่อไป", "นักล่าตาเดียว... คือใคร?", pos=MID, size=54),
                              N("กดติดตามไว้เลย!", "กดติดตาม! ตอนต่อไปมาแน่", pos=BOT, style="box_light")],
     [FX("ตอนต่อไป...", (0.5, 0.22), 100, 0, 0)], [(0, "sting")], "flash", None, "02_title"),
]


def write():
    os.makedirs(DIR, exist_ok=True)
    md = ["# นักล่าตาเดียว (ทำใหม่) — ช็อตลิสต์ (สร้างจาก make_ep03.py)\n", "## สไตล์ — ต่อท้ายทุก prompt", f"`{STYLE}`\n", "## ตัวละคร"]
    md += [f"- **{k}** = `{v}`" for k, v in CHARS.items()]
    md += ["\n## ช็อต", "| ไฟล์ | หมายเหตุ | Prompt |", "|---|---|---|"] + [f"| `{s[0]}.png` | - | {s[1]} |" for s in SHOTS if s[1]]
    open(os.path.join(DIR, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    slides = []
    for s in SHOTS:
        f, p, cam, lines, fx, sfx, trans, shake = s[:8]
        img = (s[8] if len(s) > 8 else f) + ".png"
        d = dict(name=f, image=img, clean=False, margin=30, cam=CAM[cam], trans=trans, lines=lines, fx=fx,
                 sfx=[list(x) for x in sfx], hold=HOLD)
        if shake: d["shake"] = shake
        slides.append(d)
    json.dump(dict(out="ep03_edit_1x.mp4", music_lift="17_slash", slides=slides),
              open(os.path.join(DIR, "project.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(SHOTS), "shots,", sum(1 for s in SHOTS if s[1]), "new images ->", DIR)


def render():
    import make_manga as M, neural_voice, make_from_drawings as D
    neural_voice.install()
    M.CUT = None
    M.LEAD, M.GAP, M.TAIL, M.TR = 0.35, 0.3, 0.7, 0.3
    M.VO_GAIN, M.FX_GAIN, M.MUSIC_GAIN = 1.15, 0.3, 0.32      # เสียงพากย์เด่น เอฟเฟกต์/เพลงเบา
    M.FX_PEAK, M.FX_DUCK = 0.35, 0.7
    sys.argv = [sys.argv[0], os.path.join(DIR, "project.json")]
    D.main()
    src = os.path.join(M.OUT, "ep03_edit_1x.mp4"); dst = os.path.join(M.OUT, OUT_FINAL)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src,
                    "-filter_complex", f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    os.remove(src)
    print("final ->", dst)


if __name__ == "__main__":
    {"write": write, "render": render}[sys.argv[1] if len(sys.argv) > 1 else "write"]()
