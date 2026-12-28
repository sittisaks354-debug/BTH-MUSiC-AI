#!/usr/bin/env python3
"""ตอนเต็ม "คนผ่านทาง ตอนที่ 1: ชายผู้ไม่บอกชื่อ" (~2.5 นาที, 9:16)

บท + ช็อตลิสต์อยู่ในไฟล์นี้ไฟล์เดียว -> สร้าง ep01/PROMPTS.md + ep01/project.json
    python3 make_episode.py                                   # เขียนไฟล์บท/ช็อต
    PANELS=ep01 python3 make_ai_panels.py                     # สร้างภาพ AI (ฟรี) 38 ช่อง
    python3 make_from_drawings.py ep01/project.json           # ตัดต่อ -> output/ep01_full_9x16.mp4
"""
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "ep01")

STYLE = ("black and white manga panel, hand-drawn ink line art by a professional mangaka, bold inked outlines, dense cross-hatching "
         "and hatching lines, screentone dots, gray ink wash, seinen action manga, dramatic composition, monochrome, not a photo, not 3D, "
         "no text, no letters, no speech bubbles, no watermark")
CHARS = {
    "RAM": "a young man with messy shoulder-length black hair, a long tattered white scarf, a torn dark hooded jacket and bandaged hands",
    "NEW": "a little Thai boy with short black hair in an oversized white t-shirt",
    "YAI": "a kind elderly Thai woman with gray hair in a bun",
    "BEAST": "a giant horned cyclops monster with cracked stone skin and a mouth full of fangs",
    "HOOD": "a mysterious hooded figure in a long black coat",
}

# กล้อง (z0, z1, focus0, focus1) — focus เป็นสัดส่วนของจอ
CAM = {
    "in": [1.0, 1.1, [0.5, 0.5], [0.5, 0.45]], "out": [1.12, 1.0, [0.5, 0.45], [0.5, 0.5]],
    "up": [1.1, 1.06, [0.5, 0.68], [0.5, 0.32]], "down": [1.1, 1.06, [0.5, 0.32], [0.5, 0.68]],
    "left": [1.1, 1.1, [0.62, 0.5], [0.38, 0.5]], "right": [1.1, 1.1, [0.38, 0.5], [0.62, 0.5]],
    "slam": [1.22, 1.0, [0.5, 0.5], [0.5, 0.5]], "slow": [1.0, 1.05, [0.5, 0.5], [0.5, 0.48]],
}
TOP, TOP_L, TOP_R, BOT = [0.5, 0.13], [0.3, 0.14], [0.7, 0.14], [0.5, 0.8]


def N(say, text=None, pos=TOP, size=48, style="box_dark"):            # ผู้บรรยาย
    return dict(spk="NARR", say=say, text=text or say, style=style, pos=pos, size=size)
def T(spk, say, text=None, pos=TOP_L, tail=None, style="round", size=48):   # บทพูด
    return dict(spk=spk, say=say, text=text or say, style=style, pos=pos, size=size, **({"tail": tail} if tail else {}))
def FX(text, pos=(0.5, 0.78), size=130, rot=-8, t=0.1): return dict(t=t, text=text, pos=list(pos), size=size, rot=rot)


#  (ไฟล์, ช็อต/prompt, กล้อง, บทพูด, ตัวหนังสือเอฟเฟกต์, เสียงเอฟเฟกต์, ทรานสิชัน, สั่น, ค้างอย่างน้อย(วิ))
SHOTS = [
    # ---------------- องก์ 1: เมืองที่สงบ
    ("01_open", "EXTREME CLOSE-UP of a bandaged fist hanging at the side of a man, dust falling from it, dark background, dramatic rim light",
     "in", [N("ว่ากันว่า... มีชายคนหนึ่ง เดินผ่านทุกสนามรบ", "ว่ากันว่า... มีชายคนหนึ่ง\nเดินผ่านทุกสนามรบ"),
            N("โดยไม่เคยบอกชื่อใครเลย", pos=BOT, style="box_light")], [], [(0, "wind"), (0, "sting")], "cut", None, 0),
    ("02_title", "WIDE SHOT of a lone figure with a long scarf standing on top of a ruined skyscraper at dawn, huge sky with dramatic clouds, empty space in the middle",
     "up", [N("คนผ่านทาง ตอนที่หนึ่ง... ชายผู้ไม่บอกชื่อ", "ตอนที่ 1 : ชายผู้ไม่บอกชื่อ", pos=[0.5, 0.62], size=46)],
     [FX("คนผ่านทาง", (0.5, 0.45), 150, 0, 0.05)], [(0.05, "impact"), (0.05, "sting2")], "flash", None, 3.2),
    ("03_market", "WIDE SHOT of a busy peaceful Thai street market in the morning, food stalls, people shopping, motorbikes, sunlight, tall buildings behind",
     "right", [N("เช้าวันนั้น... เมืองยังคงสงบสุข", "เช้าวันนั้น...\nเมืองยังคงสงบสุข")], [], [(0, "swish")], "push", None, 0),
    ("04_bread", "MEDIUM SHOT, NEW happily buying a loaf of bread from YAI at a small street food stall, warm smiles",
     "in", [T("KID", "ยายครับ! ขนมปังหนึ่งก้อนครับ", "ยายครับ!\nขนมปังหนึ่งก้อนครับ", TOP_L),
            T("YAI", "เอาไปเลยหลาน วันนี้ยายแถมให้", "เอาไปเลยหลาน\nวันนี้ยายแถมให้", TOP_R)], [], [(0, "swish")], "push", None, 0),
    ("05_cups", "CLOSE-UP of glasses of water and cups shaking and spilling on a wooden table, ripples in the water, tension",
     "slam", [N("แต่แล้ว...", pos=TOP)], [FX("ครืน...", (0.5, 0.8), 110, 6)], [(0, "rumble")], "flash", [0, 2.5, 6], 2.2),
    ("06_lookup", "LOW ANGLE SHOT of a crowd of frightened people looking up at the sky in shock, a huge shadow falling over them",
     "up", [T("YAI", "นั่น... นั่นมันอะไรกัน!?", "นั่น... นั่นมันอะไรกัน!?", TOP, style="wobble")], [], [(0, "wind")], "push", None, 0),
    ("07_emerge", "EPIC WIDE SHOT of BEAST rising between skyscrapers, towering over the city, smoke and falling debris, tiny people below",
     "out", [N("อสูรหิน... ปรากฏขึ้นกลางเมือง", "อสูรหิน...\nปรากฏขึ้นกลางเมือง")], [], [(0, "roar"), (0, "impact")], "flash", [0, 2.0, 8], 0),
    ("08_roar", "EXTREME CLOSE-UP of the face of BEAST roaring at the camera, its single giant eye glaring, fangs, flying debris, radial speed lines",
     "slam", [T("MON", "มนุษย์ทั้งหลาย... จงคุกเข่าต่อหน้าข้า!", "มนุษย์ทั้งหลาย...\nจงคุกเข่าต่อหน้าข้า!!", TOP, style="shout", size=50)],
     [FX("กร๊าววว!!", (0.3, 0.8), 130, 14)], [(0, "roar")], "flash", [0, 2.5, 9], 0),
    ("09_panic", "DYNAMIC WIDE SHOT of panicked people running away in a street, overturned cars, smoke, chaos, motion lines",
     "left", [N("ผู้คนแตกตื่นหนีตาย", pos=TOP)], [FX("กรี๊ดดด!", (0.7, 0.8), 100, 8)], [(0, "whoosh")], "push", None, 2.4),
    ("10_separated", "MEDIUM SHOT, NEW falling down in the running crowd, dropping his bread, reaching out with tears, YAI being pushed away in the background",
     "in", [T("KID", "ยาย!! ยายอยู่ไหน!", "ยาย!!\nยายอยู่ไหน!", TOP_R, style="shout")], [], [(0, "thud")], "push", None, 0),
    # ---------------- องก์ 2: เขามาถึง
    ("11_rooftop", "WIDE SHOT, RAM sitting calmly on the edge of a quiet rooftop eating a rice ball, scarf blowing in the wind, distant smoke on the horizon",
     "right", [N("ในขณะเดียวกัน... บนดาดฟ้าตึกแห่งหนึ่ง", "ในขณะเดียวกัน...\nบนดาดฟ้าตึกแห่งหนึ่ง")], [], [(0, "wind")], "push", None, 0),
    ("12_chew", "CLOSE-UP of RAM chewing a rice ball with bored half-lidded eyes, wind in his hair",
     "in", [T("RAM", "เสียงดังจริงๆ เลยนะ", "...เสียงดังจริงๆ เลยนะ", TOP_R)], [], [], "push", None, 0),
    ("13_wrap", "CLOSE-UP of hands tightening a white cloth bandage around a fist, determined, dramatic shadows",
     "slow", [N("เขาพันผ้าที่มือ... แน่นขึ้นอีกครั้ง", "เขาพันผ้าที่มือ...\nแน่นขึ้นอีกครั้ง", pos=BOT, style="box_light")], [FX("แกรบ", (0.75, 0.3), 80, 10)], [(0, "swish")], "push", None, 0),
    ("14_jump", "SILHOUETTE of RAM leaping off a tall rooftop against a bright sky, long scarf trailing behind, city below, dynamic",
     "down", [], [FX("ฟิ้ววว!!", (0.5, 0.78), 140, -10)], [(0, "whoosh")], "flash", None, 2.2),
    ("15_army", "ACTION SHOT of soldiers and tanks firing at a giant monster in a city street, explosions, muzzle flashes, smoke",
     "left", [T("SOLDIER", "ยิง! ยิงเข้าไปอีก!", "ยิง!!\nยิงเข้าไปอีก!", TOP_L, style="shout")], [FX("ปัง! ปัง!", (0.7, 0.75), 110, 6)], [(0, "impact"), (0.6, "impact")], "flash", [0, 1.5, 6], 0),
    ("16_swat", "WIDE ACTION SHOT, BEAST swatting tanks away with its giant arm, tanks flying through the air, debris and dust",
     "slam", [T("MON", "ไร้ประโยชน์!", "ไร้ประโยชน์!!", TOP_R, style="shout", size=56)], [FX("ตูม!!", (0.35, 0.8), 140, -6)], [(0, "boom")], "flash", [0, 1.2, 14], 0),
    ("17_trapped", "HIGH ANGLE SHOT, NEW crouching in rubble covering his head and crying, a huge monster claw reaching down at him from the top of the frame, heavy shadow",
     "down", [T("KID", "ช่วยด้วย... ใครก็ได้ช่วยด้วย!", "ช่วยด้วย...\nใครก็ได้ช่วยด้วย!", [0.7, 0.2], style="wobble")], [], [(0, "roar")], "push", None, 0),
    ("18_arrival", "WIDE SHOT, a tiny black silhouette of a lone man with a scarf walking toward the camera through thick dust and smoke, bright light rays behind him",
     "out", [N("แล้ว... เขาก็มา", pos=TOP)], [FX("ตึก...", (0.25, 0.78), 70, -8, 0.3), FX("ตึก...", (0.78, 0.7), 70, 8, 0.9)],
     [(0, "wind"), (0.3, "step"), (0.9, "step"), (1.5, "step")], "flash", None, 2.4),
    ("19_catch", "DRAMATIC SHOT, RAM stopping a gigantic monster claw with just one bandaged hand, shockwave and cracks in the ground around his feet",
     "slam", [], [FX("ปึก!!", (0.5, 0.8), 160, -6)], [(0, "impact"), (0, "thud")], "flash", [0, 0.8, 18], 2.2),
    ("20_shock", "EXTREME CLOSE-UP of the single giant eye of BEAST widening in shock, sweat drops, cracked stone skin",
     "in", [T("MON", "อะไรกัน!? มนุษย์ตัวจ้อย... หยุดข้าได้งั้นรึ!", "อะไรกัน!?\nมนุษย์ตัวจ้อย... หยุดข้าได้งั้นรึ!", TOP, style="shout", size=44)], [], [(0, "sting2")], "push", None, 0),
    ("21_cold", "CLOSE-UP face of RAM looking up with a calm cold stare, wind blowing his hair and scarf, half of the face in deep shadow",
     "in", [T("RAM", "อย่าแตะต้องเด็ก", "อย่าแตะต้องเด็ก", TOP_R)], [], [], "push", None, 0),
    ("22_throw", "ACTION SHOT, RAM throwing the giant monster over his shoulder, the monster flipping upside down in the air above the city, massive dust",
     "slam", [], [FX("ฮึบ!!", (0.3, 0.2), 110, -8), FX("ตูมมม!!", (0.6, 0.8), 150, 6, 0.6)], [(0, "whoosh"), (0.6, "boom")], "flash", [0.5, 1.6, 16], 2.6),
    # ---------------- องก์ 3: ปะทะ
    ("23_rage", "LOW ANGLE SHOT, BEAST rising from rubble in rage, glowing energy charging inside its open mouth, rocks floating around it",
     "up", [T("MON", "ข้าจะบดขยี้เมืองนี้ให้ราบเป็นหน้ากลอง!", "ข้าจะบดขยี้เมืองนี้\nให้ราบเป็นหน้ากลอง!!", TOP, style="shout", size=46)], [FX("ครืนนน", (0.2, 0.6), 100, 80)], [(0, "rumble"), (0, "roar")], "flash", [0, 3, 7], 0),
    ("24_beam", "WIDE SHOT of a huge destructive energy beam blasting from the mouth of BEAST across the city toward a small figure, explosion",
     "right", [], [FX("ซู่มมม!!", (0.5, 0.78), 150, -8)], [(0, "boom")], "flash", [0, 1.5, 15], 2.2),
    ("25_dash", "ACTION SHOT, RAM dashing at full speed through smoke and fire, scarf trailing, intense speed lines",
     "left", [], [FX("ฟึ่บ!", (0.7, 0.8), 130, 10)], [(0, "whoosh")], "push", None, 2.0),
    ("26_awe", "CLOSE-UP of NEW watching in awe with wide sparkling eyes, dust on his face, light reflecting in his eyes",
     "in", [T("KID", "เขา... เป็นใครกันนะ", "เขา...\nเป็นใครกันนะ", TOP_R)], [], [(0, "sparkle")], "push", None, 0),
    ("27_leap", "LOW ANGLE SHOT, RAM leaping high into the sky toward the monster, fist pulled back, scarf flying, sun behind him",
     "up", [T("RAM", "จบแค่นี้แหละ", "จบแค่นี้แหละ", TOP_L)], [], [(0, "whoosh")], "flash", None, 0),
    ("28_punch", "IMPACT SHOT, a bandaged fist punching straight at the camera with extreme foreshortening, huge shockwave burst and radial focus lines behind the fist, debris exploding",
     "slam", [], [FX("ตูม!!!", (0.5, 0.78), 190, -6, 0.05)], [(0, "boom")], "flash", [0, 1.2, 24], 2.0),
    ("29_wave", "EPIC WIDE SHOT of a gigantic shockwave ring spreading across the sky above a city, clouds blasting apart, light breaking through",
     "out", [], [], [(0, "wind"), (0, "sparkle")], "flash", None, 2.4),
    ("30_fall", "WIDE SHOT, the defeated giant BEAST collapsing face down into the rubble, huge dust cloud rising",
     "down", [N("อสูรหิน... ล้มลงในหมัดเดียว", "อสูรหิน...\nล้มลงไม่ลุกขึ้นอีก")], [FX("ปึ้ง...", (0.5, 0.8), 120, 4)], [(0, "thud"), (0.1, "rumble")], "push", [0, 1.0, 8], 0),
    # ---------------- องก์ 4: คนผ่านทาง
    ("31_stand", "LOW ANGLE FULL BODY SHOT, RAM standing silently in settling dust, the giant defeated monster lying in the rubble behind him, epic aftermath",
     "up", [], [], [(0, "wind")], "flash", None, 2.8),
    ("32_hug", "MEDIUM SHOT, YAI hugging NEW tightly with tears of joy amid the rubble",
     "in", [T("YAI", "หลานยาย! ปลอดภัยแล้วนะ", "หลานยาย!\nปลอดภัยแล้วนะ", TOP_L)], [], [(0, "swish")], "push", None, 0),
    ("33_ask", "MEDIUM SHOT, NEW running toward RAM and calling out to him, RAM seen from behind",
     "right", [T("KID", "พี่ครับ! พี่ชื่ออะไรครับ!?", "พี่ครับ!\nพี่ชื่ออะไรครับ!?", TOP_R, style="shout")], [], [(0, "step")], "push", None, 0),
    ("34_smile", "MEDIUM SHOT, RAM looking back over his shoulder with a faint gentle smile, sunset light",
     "slow", [T("RAM", "แค่คนผ่านทางน่ะ", "แค่...\nคนผ่านทางน่ะ", TOP_L)], [], [(0, "sting2")], "push", None, 2.6),
    ("35_bread", "CLOSE-UP of a bandaged hand giving a slightly dusty loaf of bread to a little boy's small hands, warm light",
     "in", [T("RAM", "ของหล่นนะ", "ของหล่นนะ", TOP_R), T("KID", "ขอบคุณครับ!", "ขอบคุณครับ!!", [0.32, 0.8])], [], [(0, "sparkle")], "push", None, 0),
    ("36_walk", "VERY WIDE SHOT, a tiny silhouette of a lone man walking away along a ruined road toward the sunset horizon, huge empty sky",
     "slow", [N("เขาจากไป... โดยไม่ทิ้งชื่อไว้", "เขาจากไป...\nโดยไม่ทิ้งชื่อไว้"), N("เหมือนทุกครั้ง", pos=BOT, style="box_light")], [], [(0, "wind")], "push", None, 0),
    ("37_watcher", "LOW ANGLE SHOT, HOOD standing on top of a dark tower at night watching the city below, coat blowing, ominous moon behind",
     "up", [T("HOOD", "เจอตัวแล้ว... ราม", "เจอตัวแล้ว...\nราม", TOP_R, style="wobble")], [], [(0, "sting")], "flash", None, 2.6),
    ("38_next", "VERY WIDE SHOT of a dark ruined city skyline at night under a huge full moon, smoke drifting, mysterious mood, empty space in the middle",
     "slow", [N("ราม... คือใครกันแน่? ติดตามตอนต่อไป", "ราม... คือใครกันแน่?", pos=[0.5, 0.42], size=56),
              N("กดติดตามไว้เลย!", "กดติดตาม! ตอนต่อไปมาแน่", pos=BOT, style="box_light")], [FX("ตอนต่อไป...", (0.5, 0.22), 100, 0, 0)], [(0, "sting")], "flash", None, 0),
]


def main():
    os.makedirs(DIR, exist_ok=True)
    md = ["# คนผ่านทาง ตอนที่ 1 — ช็อตลิสต์ (สร้างอัตโนมัติจาก make_episode.py)\n",
          "## สไตล์ — ต่อท้ายทุก prompt", f"`{STYLE}`\n", "## ตัวละคร"]
    md += [f"- **{k}** = `{v}`" for k, v in CHARS.items()]
    md += ["\n## ช็อต", "| ไฟล์ | หมายเหตุ | Prompt |", "|---|---|---|"]
    md += [f"| `{f}.png` | - | {p} |" for f, p, *_ in SHOTS]
    open(os.path.join(DIR, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    slides = []
    for f, p, cam, lines, fx, sfx, trans, shake, hold in SHOTS:
        s = dict(name=f, image=f + ".png", clean=False, margin=30, cam=CAM[cam], trans=trans, lines=lines, fx=fx, sfx=[list(x) for x in sfx])
        if shake: s["shake"] = shake
        if hold: s["hold"] = hold
        slides.append(s)
    pj = dict(out="ep01_full_9x16.mp4", music_lift="28_punch", slides=slides)
    json.dump(pj, open(os.path.join(DIR, "project.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(SHOTS), "shots ->", DIR)


if __name__ == "__main__":
    main()
