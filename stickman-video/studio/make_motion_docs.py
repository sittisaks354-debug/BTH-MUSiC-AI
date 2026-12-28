"""เอกสารคลังท่าทาง (AI MOTION & ACTING DIRECTOR) จากข้อมูลจริงใน lift3d/motion.js
    node lift3d/motion_shot.js meta     -> output/motion/motion_meta.json
    python3 studio/make_motion_docs.py  -> studio/CrazyCut_AI_Video_Studio/23_MOTION/*.md
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
META = json.load(open(os.path.join(ROOT, "output", "motion", "motion_meta.json")))
OUT = os.path.join(HERE, "CrazyCut_AI_Video_Studio", "23_MOTION"); os.makedirs(OUT, exist_ok=True)
CATS = {"body": "BODY ANIMATION", "emotion": "EMOTIONAL ACTING", "interact": "INTERACTION", "cine": "CINEMATIC ACTION"}
NAME = {"WORK": "ต้น BX-01", "PLOY": "พลอย BX-02", "BOSS": "พี่บอส BX-03", "MINT": "น้องมิ้น BX-04", "SHADE": "ผู้ไร้หน้า BX-99"}
EN = {"WORK": "Ton", "PLOY": "Ploy", "BOSS": "Boss", "MINT": "Mint", "SHADE": "The Faceless"}
LOCK = {"WORK": "Ton (blocky 3D young man, spiky dark-brown anime hair, green zip hoodie, white tee with orange lightning, navy jeans)",
        "PLOY": "Ploy (blocky 3D young woman, black bob with straight bangs and pink clip, pink blouse with white collar, purple trousers)",
        "BOSS": "Boss (tall blocky 3D man, slicked side-part hair with grey temples, black square glasses, navy suit, red tie)",
        "MINT": "Mint (small blocky 3D girl, high bun with orange scrunchie, mustard cardigan, intern ID lanyard, smartphone)",
        "SHADE": "The Faceless (very tall blocky figure, black hood, blank pale face, long black suit)"}
NEG = ("inconsistent character, different face, different hairstyle, different outfit, deformed limbs, extra limbs, missing limbs, broken joints, bent the wrong way, "
       "elbow bending backward, knee bending forward, floating character, feet sinking into floor, sliding feet, stiff robotic motion, jittery animation, frame skipping, "
       "teleporting, sudden pose snap, body stretching, rubber limbs, blurry, low quality, watermark, logo, brand name, game UI, realistic gore, blood, violence contact")
FIELDS = ["Starting Pose", "Ending Pose", "Body Position", "Head Direction", "Eye Direction", "Arm Movement", "Hand Movement", "Leg Movement", "Facial Expression / Emotion", "Movement Speed", "Camera Angle", "Transition"]
def cast(c): return c["pair"] or [c["who"] or "WORK"]
def r6cap(c):
    k6, k15 = c["key"]["R6"]["A"], c["key"]["R15"]["A"]
    uses = any(abs(k15.get(j, 0)) > .35 for j in ("le", "re", "lk", "rk")) or any(abs(v) > .2 for v in k15.get("waist", [0, 0]))
    return "R6: ทำได้ครบ (ท่าเดียวกัน)" if not uses else "R6: ทำได้แบบย่อ (ไม่มีศอก/เข่า/เอว ใช้แขนขาตรง + เอนทั้งตัวแทน)"
def deg(x): return f"{x * 57.3:.0f}°"
def joints(p):
    s = [f"แขนซ้าย {deg(p['la'][0])}/{deg(p['la'][1])}", f"แขนขวา {deg(p['ra'][0])}/{deg(p['ra'][1])}", f"ขาซ้าย {deg(p['ll'][0])}", f"ขาขวา {deg(p['rl'][0])}",
         f"หัว x{deg(p['hd'][0])} y{deg(p['hd'][1])} z{deg(p['hd'][2])}"]
    if any(p.get(k) for k in ("le", "re", "lk", "rk")): s.append(f"ศอก {deg(p['le'])}/{deg(p['re'])} เข่า {deg(p['lk'])}/{deg(p['rk'])}")
    if p.get("lean"): s.append(f"เอนตัว {deg(p['lean'])}")
    if any(p.get("waist", [0, 0])): s.append(f"เอว {deg(p['waist'][0])}")
    return " · ".join(s)

# ---- 1. Motion Library (ANIMATION CONTROL ครบ 16 ช่อง) ----
lib = ["# Motion Library — คลังท่าทางและการแสดง (48 ท่า)",
       "ทุกท่าเป็นโค้ดจริงใน `lift3d/motion.js` (เล่นได้ทันทีใน `lift3d/movie.html` / `motion_sheet.html`) · ภาพอ้างอิง: `output/motion/`",
       "หน่วยมุม: pitch/roll เป็นองศา · pitch ติดลบ = ยื่นไปข้างหน้า · ตัวละครหันหน้า +z · เท้าถูกยึดกับพื้นอัตโนมัติทุกเฟรม (ไม่ลอย ไม่จม)\n"]
for cat, title in CATS.items():
    lib.append(f"\n## {title}\n")
    for c in [c for c in META if c["cat"] == cat]:
        m = c["m"]; who = ", ".join(NAME[w] for w in cast(c))
        lib.append(f"### {c['aid']} {c['en']} — {c['th']}")
        lib.append("| ช่อง | ค่า |\n|---|---|")
        rows = [("Animation ID", f"`{c['aid']}` (`{c['id']}`)"), ("Character ID", who + ("  ·  ท่าคู่ A/B" if c["pair"] else "  ·  ใช้กับทุกตัวละครได้" if not c["who"] else "")),
                ("Duration", f"{c['dur']} วิ" + (" · วนลูป" if c["loop"] else "") + (f" · สโลว์ {c['timeScale']}x" if c["timeScale"] != 1 else "")),
                ("Prop", c["prop"] or "-")]
        rows += list(zip(["Starting Pose", "Ending Pose", "Body Position", "Head Direction", "Eye Direction", "Arm Movement", "Hand Movement", "Leg Movement", "Facial Expression / Emotion", "Movement Speed", "Camera Angle", "Transition"], m))
        rows += [("Key pose (R15)", joints(c["key"]["R15"]["A"])), ("Rig", "R15: ครบทุกข้อต่อ · " + r6cap(c))]
        lib += [f"| {k} | {v} |" for k, v in rows] + [""]
open(os.path.join(OUT, "motion_library.md"), "w").write("\n".join(lib))

# ---- 2. Rig R6 vs R15 ----
open(os.path.join(OUT, "rig_R6_vs_R15.md"), "w").write("""# Rig R6 vs R15
ภาพเปรียบเทียบ: `output/motion/rig_WORK.jpg` · ตัวละคร/ชุด/หน้า ล็อกเหมือนกันทั้งสอง rig (มาจาก `avatar.js` ตัวเดียวกัน)

| หัวข้อ | R6 | R15 |
|---|---|---|
| จำนวนชิ้น | 6: Head, Torso, Left/Right Arm, Left/Right Leg | 15: Head, UpperTorso, LowerTorso, Upper/Lower Arm ×2, Hand ×2, Upper/Lower Leg ×2, Foot ×2 |
| ข้อต่อ | คอ (3 แกน), ไหล่ (2 แกน), สะโพก (2 แกน) | + ศอก, ข้อมือ, เอว (ก้ม/บิด), เข่า, ข้อเท้า |
| เดิน/วิ่ง | ขาแข็งตรง แกว่งเป็นลูกตุ้ม (เอกลักษณ์บล็อกคลาสสิก) | งอเข่าตอนยกขา งอศอกตอนแกว่ง ดูเป็นธรรมชาติ |
| ย่อ/หมอบ | กางขาไปหน้า + เอนตัว (ไม่มีเข่า) | งอเข่า 120° หลังตรง |
| นั่ง | ขายื่นตรง เท้าลอยจากพื้น | ต้นขาขนานพื้น เข่า 90° เท้าแตะพื้น |
| คลาน | ลากขาตรง (คลานแบบนอนคว่ำ) | คุกเข่าคลาน |
| ปีน | ยกขาตรงสลับ | ยกเข่าเหยียบขั้น |
| โบกมือ | โบกทั้งแขนจากไหล่ | โบกปลายแขนจากศอก |
| ร้องไห้/กลัว/ปิดหน้า | ยกแขนตรงไปที่หน้า | งอศอกเอามือปิดหน้าได้จริง |
| หยิบของ | ก้มทั้งตัว | ย่อเข่า หลังตรง |
| ต่อสู้ (ท่าคาราเต้) | หมัด/เตะแบบแขนขาตรง | การ์ดงอศอก เตะงอ-เหยียดเข่า |
| สีหน้า/ปากขยับ/กะพริบตา | เหมือนกัน (texture หน้า 14 สีหน้า) | เหมือนกัน |
| เหมาะกับ | มุกตลก ฉากเร็ว สไตล์บล็อกคลาสสิก เรนเดอร์เร็วกว่า | ฉากดราม่า/หนัง การแสดงละเอียด |
| ใช้ในโค้ด | `rig(who, {rig: 'R6'})` | `rig(who, {rig: 'R15'})` |

## ข้อจำกัดที่ต้องรู้ (บอกตามจริง)
- ทิศทาง "ตา" ตอนนี้กำหนดผ่านการหันหัว + สีหน้า (ลูกตาวาดอยู่ใน texture หน้า ยังเลื่อนแยกไม่ได้) — ถ้าต้องการลูกตาขยับแยกต้องแก้ `avatar.js` (ขออนุญาตก่อน)
- ลำตัว R15 แบ่งเป็น 2 ช่วงที่จุดเอวในโครงกระดูก แต่ภาพลำตัวยังเป็นชิ้นเดียว (เพื่อรักษาลายเสื้อที่ล็อกไว้) → ก้มเอวได้ แต่ไม่เห็นรอยต่อ
- ท่าคู่ (จับมือ/กอด) จัดตำแหน่งให้มือชนกันพอดีสำหรับตัวละครสเกลใกล้กัน; ถ้าคู่สูงต่างกันมาก (พี่บอส 1.07 vs มิ้น 0.94) ให้ปรับ pitch แขน ±0.1
""")

# ---- 3. Continuity ----
open(os.path.join(OUT, "motion_continuity.md"), "w").write("""# Motion Continuity — กฎความต่อเนื่องของท่าทาง (บังคับในโค้ด)
| กฎ | ทำอย่างไรในระบบ |
|---|---|
| รักษารูปร่างตัวละคร | ทุกท่าใช้โมเดล `avatar.js` เดียวกัน สเกลล็อกต่อตัว (0.94–1.22) ไม่มีการยืด/บีบชิ้นส่วน |
| แขนขาไม่ผิดรูป | ข้อศอกงอได้ทางเดียว (ไปหน้า) เข่างอได้ทางเดียว (ไปหลัง) มีชิ้นข้อต่อกันช่องโหว่ตอนงอ |
| ไม่ลอย | `apply()` คำนวณกล่องรอบตัวทุกเฟรมแล้ววางจุดต่ำสุดที่ y=0 อัตโนมัติ (ยกเว้นท่าที่ตั้งใจลอย: กระโดด ตก นั่ง ปีน ใช้ค่า air / y) |
| ไม่แข็งทื่อ | ทุกท่ามีการขยับรอง: หายใจ โยกหัว ถ่ายน้ำหนัก กะพริบตา ปากขยับตามเสียง |
| ไม่กระตุก | คีย์เฟรมเชื่อมด้วย ease-in-out (smoothstep) และใช้ `mix()` ผสมท่าเก่า→ใหม่ 0.2–0.6 วิ ทุกครั้งที่เปลี่ยนท่า |
| ท่าต้น–ท่าจบต่อกัน | ท่าส่วนใหญ่เริ่มและจบที่ "ยืนตรง" (BASE) → ต่อกันได้ทุกคู่; ท่าที่จบไม่ใช่ยืน (นั่ง หมอบ ฮีโร่) มีท่าคู่สำหรับกลับ เช่น sit → standup |
| ทิศหน้า | ตัวละครหันหน้า +z เสมอ ใช้ `ry` หมุนทั้งตัว ห้ามหมุนเกิน 180° ภายในช็อตเดียว (กันกระโดดข้ามแกนกล้อง) |
| ความเร็วเท้าตรงพื้น | เดิน 2.4 · วิ่ง 6 · วิ่งสุด 10 หน่วย/วิ ผูกกับรอบก้าวของท่า เพื่อไม่ให้เท้าไถลกับพื้น |

## ลำดับท่าแนะนำ (เชื่อมกันโดยไม่สะดุด)
`idle → walk → run → sprint → jump → fall → crouch → standup` · `idle → turn → surprise → scared → crying` · `walk → door → look → suspicious` · `hero → defend → dodge → fight → determined`
""")

# ---- 4. Storyboard (ฉากตัวอย่างที่ใช้ท่าจากคลัง) ----
SB = [("MO-SB01", "walk", "WORK", "เดินเข้าทางเดินชั้น 13 คนเดียว", "Front tracking ถอยหลัง", "ไฟเพดานกะพริบ"),
      ("MO-SB02", "look", "WORK", "ได้ยินเสียง หยุดมองรอบตัว", "Close up", "เสียงเท้าไกล"),
      ("MO-SB03", "villain", "SHADE", "ผู้ไร้หน้าเดินออกจากหมอกสุดทางเดิน", "Front low + fog", "drone ต่ำ"),
      ("MO-SB04", "surprise", "WORK", "ต้นหันขวับเห็น", "Snap zoom", "hit"),
      ("MO-SB05", "sprint", "WORK", "วิ่งหนีสุดแรง", "Low tracking", "หัวใจเต้น"),
      ("MO-SB06", "chase", "MINT", "มิ้นวิ่งสวนมา ผู้ไร้หน้าเดินตามช้าๆ", "Front dolly", "ฝีเท้า"),
      ("MO-SB07", "door", "WORK", "ผลักประตูห้องประชุมหลบ", "Behind", "ประตูเอี๊ยด"),
      ("MO-SB08", "crouch", "WORK", "หมอบหลังโต๊ะ", "Eye level ต่ำ", "เงียบ"),
      ("MO-SB09", "helping", "WORK", "ต้นดึงมิ้นที่ล้มให้ลุก", "Two shot side", "หายใจหอบ"),
      ("MO-SB10", "hug", "PLOY", "พลอยเจอมิ้น กอดกันโล่งอก", "Orbit", "เปียโนเบา"),
      ("MO-SB11", "hero", "BOSS", "พี่บอสเดินมาถึงพร้อมไฟฉาย", "Low angle + backlight", "music hit"),
      ("MO-SB12", "reveal", "BOSS", "พี่บอสหันมา ยิ้ม 'ฉันรู้ทางออกแล้ว'", "Slow push in", "sting")]
byid = {c["id"]: c for c in META}
sb = ["# Motion Storyboard — ตัวอย่างฉากต่อเนื่องจากคลังท่า (ใช้เป็นแม่แบบ EP02+)\n| SB | ท่า (ID) | ตัวละคร | Action | ยาว | Start → End | กล้อง | เสียง |\n|---|---|---|---|---|---|---|---|"]
for sid, cid, who, act, cam, snd in SB:
    c = byid[cid]; sb.append(f"| {sid} | {c['aid']} {c['en']} | {NAME[who]} | {act} | {max(5, c['dur'] * 2 if c['loop'] else c['dur'] + 3.5):.1f} วิ | {c['m'][0]} → {c['m'][1]} | {cam} | {snd} |")
sb.append("\nกฎ: ทุกช็อต 5–10 วิ · ช็อตที่ท่าสั้นกว่า 5 วิ ให้ต่อท่า idle/acting ก่อน-หลัง · ท่าวนลูปเล่น 2 รอบขึ้นไป")
open(os.path.join(OUT, "motion_storyboard.md"), "w").write("\n".join(sb))

# ---- 5/6/7. Prompts ----
ip, vp = ["# Image Prompt — ภาพท่าหลัก (Key Pose) ทุกท่า\nใช้ร่วมกับ Negative Prompt ใน `negative_prompt.md` · ภาพอ้างอิงจริงจากโมเดล: `output/motion/pose_<cat>_<rig>.jpg`\n"], ["# Video Prompt — แอนิเมชันทุกท่า\n"]
for c in META:
    m = c["m"]; chars = "; ".join(LOCK[w] for w in cast(c))
    ip.append(f"### {c['aid']} {c['en']}\n```\n[Character Lock] {chars}\n[Pose] {c['en']} key pose: {m[5]}; legs: {m[7]}; body: {m[2]}\n[Head/Eyes] {m[3]}; {m[4]}\n[Expression] {m[8]}\n"
              f"[Camera] {m[10]}\n[Style] blocky 3D characters with anime hair and eyes, R15 rig, clean studio lighting, soft shadow on floor, feet planted on ground, 9:16 vertical\n```")
    vp.append(f"### {c['aid']} {c['en']} ({c['dur']} วิ{' loop' if c['loop'] else ''})\n```\n[Character Lock] {chars}\n[Start Pose] {m[0]}\n[Motion] {m[5]}; {m[6]}; {m[7]}; body: {m[2]}\n"
              f"[Head/Eyes] {m[3]}; {m[4]}\n[Face] {m[8]}, natural blinking, lip sync if talking\n[Speed] {m[9]}\n[End Pose] {m[1]}\n[Camera] {m[10]}\n[Transition] {m[11]}\n"
              f"[Physics] feet stay on the ground (no floating/sliding), elbows bend forward only, knees bend backward only, smooth ease-in-out, no jitter\n[Aspect Ratio] 9:16\n```")
open(os.path.join(OUT, "motion_image_prompts.md"), "w").write("\n".join(ip))
open(os.path.join(OUT, "motion_video_prompts.md"), "w").write("\n".join(vp))
open(os.path.join(OUT, "negative_prompt.md"), "w").write(f"# Negative Prompt — Motion\n```\n{NEG}\n```\n")
print("motion docs ok:", len(META), "clips ->", os.path.relpath(OUT, ROOT))
