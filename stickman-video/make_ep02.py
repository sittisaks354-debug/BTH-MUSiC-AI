#!/usr/bin/env python3
"""มังงะขาวดำแบบสไลด์ 9:16 — "นักล่าตาเดียว ตอนที่ 1: คืนฝนตก"

    python3 make_ep02.py write      # เขียน ep02/PROMPTS.md + project.json
    PANELS=ep02 python3 make_ai_panels.py            # สร้างภาพ AI (ตรวจภาพแล้วสร้างใหม่เฉพาะช่องที่ไม่ตรง: SEED=7 ... 05 09)
    python3 make_ep02.py render     # พากย์เสียง AI ธรรมชาติ + ตัดต่อ + เร่งทั้งคลิป 1.5x -> output/ep02_final_9x16.mp4
"""
import os, sys, json, subprocess
from make_episode import CAM, N, T, FX, TOP, TOP_L, TOP_R, BOT

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "ep02")
SPEEDUP = 1.5          # ความเร็ววิดีโอทั้งคลิป
HOLD = 4.0             # ความยาวขั้นต่ำต่อช็อต (ก่อนเร่ง) -> หลังเร่ง ~2.7 วิ

STYLE = ("black and white manga panel, professional ink line art, bold outlines, cross-hatching, screentone, gray ink wash, "
         "dramatic shonen manga, rainy night, monochrome, no text, no speech bubbles, no watermark")
# ตัวละครออกแบบให้มีจุดเด่นชัด (ผมขาว + ผ้าปิดตา, เปียคู่ + ตุ๊กตาหมี) เพื่อให้ AI วาดออกมาเหมือนกันทุกช่อง
CHARS = {
    "RAIN": "a young man with spiky white hair and a black eyepatch over his left eye, wearing a long black coat",
    "PIM": "a little girl with twin pigtails in a raincoat hugging a teddy bear",
    "CROW": "a giant demon crow monster with a bird skull face, huge black feathered wings and long sharp talons",
    "MOM": "a young Thai mother with long hair in an office suit",
    "EYES": "a dark shadowy figure covered with dozens of glowing eyes",
}

#  (ไฟล์, ช็อต, กล้อง, บทพูด, ตัวหนังสือเอฟเฟกต์, เสียงเอฟเฟกต์, ทรานสิชัน, สั่น)
SHOTS = [
    ("01_eye", "EXTREME CLOSE-UP of the face of RAIN in heavy rain, one sharp eye and the eyepatch, raindrops on his face",
     "in", [N("คืนที่ฝนตกหนักที่สุดของปี...", pos=TOP)], [], [(0, "wind"), (0, "sting")], "cut", None),
    ("02_title", "WIDE SHOT of a city skyline at night in pouring rain, lightning in the sky, empty space in the middle",
     "up", [N("นักล่าตาเดียว ตอนที่หนึ่ง คืนฝนตก", "ตอนที่ 1 : คืนฝนตก", pos=[0.5, 0.6], size=48)],
     [FX("นักล่าตาเดียว", (0.5, 0.44), 140, 0, 0.05)], [(0.05, "impact"), (0.05, "sting2")], "flash", None),
    ("03_busstop", "WIDE SHOT of PIM sitting alone at an empty bus stop at night in the rain, a single street lamp",
     "in", [N("เด็กหญิงคนหนึ่ง นั่งรอแม่อยู่ที่ป้ายรถเมล์", "เด็กหญิงคนหนึ่ง\nนั่งรอแม่อยู่ที่ป้ายรถเมล์")], [], [(0, "wind")], "push", None),
    ("04_lamp", "CLOSE-UP of a flickering street lamp in the rain, sparks, dark sky behind",
     "slam", [N("แล้ว... ไฟถนนก็เริ่มกะพริบ", pos=BOT, style="box_light")], [FX("แปะ... แปะ...", (0.7, 0.3), 80, 8)], [(0, "creak")], "push", None),
    ("05_wings", "WIDE SHOT of a giant black crow silhouette with spread wings flying over city rooftops at night, heavy rain, full moon behind",
     "up", [T("GIRL", "แม่... แม่อยู่ไหนคะ", "แม่...\nแม่อยู่ไหนคะ", TOP_L, style="wobble")], [], [(0, "whoosh")], "push", None),
    ("06_land", "WIDE SHOT, CROW landing on a wet city street, cracking the asphalt, splashing water, cars around",
     "slam", [T("MON", "กลิ่นเด็กน้อย... หอมเหลือเกิน", "กลิ่นเด็กน้อย...\nหอมเหลือเกิน", TOP, style="shout")],
     [FX("ตูม!!", (0.5, 0.8), 150, -6)], [(0, "boom"), (0.1, "roar")], "flash", [0, 1.4, 14]),
    ("07_scared", "CLOSE-UP of PIM terrified with tears, teddy bear falling from her hands, rain",
     "in", [T("GIRL", "อย่า... อย่าเข้ามานะ!", "อย่า...\nอย่าเข้ามานะ!", TOP_R, style="wobble")], [], [(0, "sting2")], "push", None),
    ("08_talon", "CLOSE-UP of a giant black bird claw with long sharp talons reaching toward the camera, rain, dark night",
     "down", [], [FX("ฟุ่บ!", (0.3, 0.75), 120, -10)], [(0, "whoosh")], "flash", None),
    ("09_block", "CLOSE-UP of a katana sword clashing against a huge black bird claw, bright sparks flying, rain, no people",
     "slam", [], [FX("เคร้ง!!", (0.5, 0.78), 170, -6)], [(0, "impact")], "flash", [0, 0.8, 18]),
    ("10_back", "SHOT FROM BEHIND, RAIN standing in front of a small girl, holding a katana, long coat flowing in the rain, monster ahead",
     "out", [T("RAIN", "หลับตาไว้นะ หนู", "หลับตาไว้นะ หนู", TOP_R)], [], [(0, "wind")], "push", None),
    ("11_lookup", "CLOSE-UP of PIM looking up in wonder, raindrops, light on her face",
     "in", [T("GIRL", "พี่... เป็นใครคะ", "พี่...\nเป็นใครคะ", TOP_L)], [], [], "push", None),
    ("12_roar", "EXTREME CLOSE-UP of CROW screeching at the camera, skull beak open, glowing eyes, rain",
     "slam", [T("MON", "นักล่า!? ข้าจะฉีกเจ้าเป็นชิ้นๆ!", "นักล่า!?\nข้าจะฉีกเจ้าเป็นชิ้นๆ!!", TOP, style="shout")],
     [FX("กร๊าาา!!", (0.3, 0.8), 130, 12)], [(0, "roar")], "flash", [0, 2.0, 9]),
    ("13_patch", "CLOSE-UP, RAIN pulling off his black eyepatch revealing a glowing left eye with a strange pattern, rain",
     "in", [T("RAIN", "ตาข้างนี้... มองเห็นปีศาจ", "ตาข้างนี้...\nมองเห็นปีศาจ", TOP_L)], [], [(0, "sting")], "push", None),
    ("14_feathers", "WIDE SHOT, CROW flapping its wings and shooting hundreds of sharp black feathers like knives through the rain",
     "out", [T("MON", "ตายซะ!!", "ตายซะ!!!", TOP_R, style="shout", size=58)], [FX("ซู่ววว!!", (0.4, 0.8), 130, -8)], [(0, "whoosh")], "flash", None),
    ("15_dodge", "ACTION SHOT, RAIN dashing sideways through falling rain and flying feathers, coat flaring, speed lines",
     "left", [], [FX("ฟึ่บ!", (0.7, 0.78), 130, 10)], [(0, "whoosh")], "push", None),
    ("16_slash", "ACTION SHOT, RAIN slashing his katana in a wide arc cutting flying feathers in half, sparks, rain",
     "slam", [], [FX("ฉัวะ!!", (0.5, 0.78), 150, -8)], [(0, "impact"), (0.3, "swish")], "flash", [0, 0.6, 12]),
    ("17_car", "WIDE SHOT, CROW grabbing a car with its talons and throwing it, rain, sparks",
     "right", [], [FX("ครืน!!", (0.3, 0.78), 130, 6)], [(0, "rumble")], "flash", None),
    ("18_cut", "ACTION SHOT, RAIN cutting a flying car in half with one sword strike in midair, two halves flying past him",
     "slam", [], [FX("ฉึบ!!", (0.5, 0.2), 140, -8), FX("ตูม!!", (0.5, 0.8), 150, 6, 0.5)], [(0, "swish"), (0.5, "boom")], "flash", [0.4, 1.4, 16]),
    ("19_hide", "MEDIUM SHOT of PIM hiding behind a bench hugging her teddy bear, peeking out in amazement",
     "in", [T("GIRL", "สุดยอดเลย...", "สุดยอดเลย...", TOP_R)], [], [(0, "sparkle")], "push", None),
    ("20_leap", "LOW ANGLE SHOT, RAIN leaping high into the air above the giant monster, katana raised, rain",
     "up", [], [FX("ฮึบ!", (0.3, 0.75), 110, -8)], [(0, "whoosh")], "flash", None),
    ("21_flail", "WIDE SHOT, RAIN standing on the back of the giant CROW, the monster thrashing and screeching in the rain",
     "slam", [T("MON", "ลงไปจากหลังข้านะ!!", "ลงไปจากหลังข้านะ!!", TOP, style="shout")], [], [(0, "roar")], "flash", [0, 2.0, 10]),
    ("22_moon", "LOW ANGLE SHOT, RAIN raising his katana high, the clouds breaking open behind him revealing a bright full moon",
     "up", [T("RAIN", "จบแล้ว", "...จบแล้ว", TOP_L)], [], [(0, "sting2")], "push", None),
    ("23_final", "IMPACT SHOT of a giant glowing sword slash cutting across the whole monster, blinding white light, rain exploding outward",
     "slam", [], [FX("ฉัวะ!!!", (0.5, 0.78), 190, -6, 0.05)], [(0, "boom")], "flash", [0, 1.2, 24]),
    ("24_dissolve", "WIDE SHOT, the giant monster crow dissolving into thousands of black feathers floating in the rain, city street",
     "out", [N("ปีศาจอีกาสลายเป็นขนนกสีดำ", "ปีศาจอีกา...\nสลายเป็นขนนกสีดำ")], [], [(0, "wind"), (0, "sparkle")], "flash", None),
    ("25_repatch", "CLOSE-UP, RAIN tying the black eyepatch back over his left eye, calm face, rain stopping",
     "in", [], [], [(0, "swish")], "push", None),
    ("26_mom", "MEDIUM SHOT of a mother with long hair kneeling and hugging her little daughter with twin pigtails, both crying, rainy street",
     "in", [T("MOM", "พิม! แม่ขอโทษนะลูก แม่มาช้า", "พิม! แม่ขอโทษนะลูก\nแม่มาช้า", TOP_L)], [], [(0, "swish")], "push", None),
    ("27_gone", "MEDIUM SHOT of an empty wet bench at a bus stop with a single black feather lying on it, nobody there",
     "slow", [T("GIRL", "พี่คะ ขอบคุณ... เอ๊ะ หายไปแล้ว", "พี่คะ ขอบคุณ...\nเอ๊ะ หายไปแล้ว", TOP)], [], [(0, "wind")], "push", None),
    ("28_rooftop", "WIDE SHOT, RAIN standing on the edge of a tall rooftop looking over the city at night, coat blowing, light rain",
     "right", [N("ทุกคืนที่ฝนตก... เขาจะออกล่า", "ทุกคืนที่ฝนตก...\nเขาจะออกล่า")], [], [(0, "wind")], "push", None),
    ("29_eyes", "CLOSE-UP of a shadow monster made of black smoke with dozens of glowing eyes all over its body, horror, total darkness",
     "in", [T("EYES", "ตาข้างนั้น... ต้องเป็นของข้า", "ตาข้างนั้น...\nต้องเป็นของข้า", TOP, style="wobble")], [], [(0, "sting")], "flash", None),
    ("30_next", "VERY WIDE SHOT of a dark rainy city skyline at night with a huge full moon, empty space in the middle",
     "slow", [N("เขาคือใคร? ติดตามตอนต่อไป", "นักล่าตาเดียว... คือใคร?", pos=[0.5, 0.42], size=54),
              N("กดติดตามไว้เลย!", "กดติดตาม! ตอนต่อไปมาแน่", pos=BOT, style="box_light")],
     [FX("ตอนต่อไป...", (0.5, 0.22), 100, 0, 0)], [(0, "sting")], "flash", None),
]

# บรรยายเสริมให้ดูแล้วเข้าใจเรื่อง (ช็อตแอ็กชันที่เดิมไม่มีคำพูด) — ใช้ภาพเดิม ไม่ต้องสร้างภาพใหม่
CLARITY = {
    "08_talon": [N("กรงเล็บยักษ์พุ่งลงมาหาเด็กน้อย", pos=TOP)],
    "09_block": [N("แต่ดาบเล่มหนึ่ง... รับไว้ได้ทัน!", "แต่ดาบเล่มหนึ่ง...\nรับไว้ได้ทัน!", pos=TOP)],
    "11_lookup": [T("RAIN", "พี่ชื่อเรน... นักล่าปีศาจ", "พี่ชื่อเรน...\nนักล่าปีศาจ", BOT)],
    "15_dodge": [N("เรนหลบขนนกได้ทุกเส้น", pos=TOP)],
    "16_slash": [N("แล้วฟันมันขาดกลางอากาศ!", pos=TOP)],
    "17_car": [T("MON", "งั้นรับนี่ไป!!", "งั้นรับนี่ไป!!", TOP, style="shout")],
    "18_cut": [N("รถทั้งคัน... ถูกผ่าเป็นสองท่อน!", "รถทั้งคัน...\nถูกผ่าเป็นสองท่อน!", pos=[0.5, 0.42])],
    "20_leap": [N("เรนกระโดดขึ้นไปบนหลังปีศาจ", pos=[0.5, 0.42])],
    "23_final": [T("RAIN", "ฟันจันทรา!!", "ฟันจันทรา!!", TOP, style="shout", size=60)],
    "25_repatch": [N("เขาปิดตาข้างนั้นไว้ดังเดิม", pos=TOP)],
}


def write():
    os.makedirs(DIR, exist_ok=True)
    md = ["# นักล่าตาเดียว ตอนที่ 1 — ช็อตลิสต์ (สร้างจาก make_ep02.py)\n", "## สไตล์ — ต่อท้ายทุก prompt", f"`{STYLE}`\n", "## ตัวละคร"]
    md += [f"- **{k}** = `{v}`" for k, v in CHARS.items()]
    md += ["\n## ช็อต", "| ไฟล์ | หมายเหตุ | Prompt |", "|---|---|---|"] + [f"| `{f}.png` | - | {p} |" for f, p, *_ in SHOTS]
    open(os.path.join(DIR, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    slides = []
    for f, p, cam, lines, fx, sfx, trans, shake in SHOTS:
        lines = lines + CLARITY.get(f, [])
        s = dict(name=f, image=f + ".png", clean=False, margin=30, cam=CAM[cam], trans=trans, lines=lines, fx=fx,
                 sfx=[list(x) for x in sfx], hold=HOLD)
        if shake: s["shake"] = shake
        slides.append(s)
    json.dump(dict(out="ep02_edit_1x.mp4", music_lift="23_final", slides=slides),
              open(os.path.join(DIR, "project.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(SHOTS), "shots ->", DIR)


def render():
    import make_manga as M, neural_voice, make_from_drawings as D
    neural_voice.install()
    M.CUT = None
    M.LEAD, M.GAP, M.TAIL, M.TR = 0.35, 0.3, 0.7, 0.3
    # มิกซ์เสียง: เสียงพากย์เด่นสุด, เอฟเฟกต์เบาลง (เดิม 0.9 -> 0.3, เพดาน 0.35) + เพดาน + หลบตอนมีคนพูด
    M.VO_GAIN, M.FX_GAIN, M.MUSIC_GAIN = 1.15, 0.3, 0.32
    M.FX_PEAK, M.FX_DUCK = 0.35, 0.7
    sys.argv = [sys.argv[0], os.path.join(DIR, "project.json")]
    D.main()
    src = os.path.join(M.OUT, "ep02_edit_1x.mp4"); dst = os.path.join(M.OUT, "ep02_final_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src,
                    "-filter_complex", f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]", "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", dst], check=True)
    os.remove(src)
    print("final ->", dst)


if __name__ == "__main__":
    {"write": write, "render": render}[sys.argv[1] if len(sys.argv) > 1 else "write"]()
