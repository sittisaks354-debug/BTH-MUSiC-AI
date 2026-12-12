#!/usr/bin/env python3
"""Stickman คอมิกออฟฟิศ "งานด่วน" — ภาพสไตล์เดียวกับภาพตัวอย่างของผู้ใช้ (AI วาด) + ตัดต่อเป็นวิดีโอ

    python3 make_office_ai.py write                    # office_ai/PROMPTS.md + project.json
    PANELS=office_ai SEED=5 python3 make_ai_panels.py  # วาดภาพ (ใช้โควต้า ~9 ภาพ)
    python3 make_office_ai.py render                   # พากย์ + ลูกโป่ง + SFX + เร่ง 1.5x -> output/office_ai_9x16.mp4
"""
import os, sys, json, subprocess
from make_episode import CAM, N, T, FX, TOP, TOP_L, TOP_R, BOT

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "office_ai")
SPEEDUP, HOLD = 1.5, 3.4

STYLE = ("funny cartoon comic panel, hand-drawn webcomic style, stickman characters with big round white heads and thick black ink outlines, "
         "very expressive faces, bold flat colors with soft shading, detailed modern office background with desks computers chairs plants, "
         "dynamic motion lines, no text, no speech bubbles, no letters, no watermark")
CHARS = {
    "WORKER": "a stickman office worker with a round white head, spiky black hair, green t-shirt and black pants",
    "BOSS": "a bald stickman boss with a round white head, blue business suit and red tie",
}

#  (ไฟล์, prompt, กล้อง, บทพูด, SFX ตัวหนังสือ, เสียง SFX, ทรานสิชัน, สั่น)
SHOTS = [
    ("01_order", "MEDIUM SHOT, angry BOSS shouting and pointing his finger at WORKER, WORKER shocked and sweating, red exclamation marks",
     "slam", [T("BOSS", "งานนี้ด่วนมาก! ต้องเสร็จวันนี้!", "งานนี้ด่วนมาก!\nต้องเสร็จวันนี้!", TOP, style="shout")],
     [], [(0, "whoosh"), (0.15, "impact")], "cut", [0, 0.6, 10]),
    ("02_yes", "CLOSE-UP of WORKER with a determined face, sweating, saluting, office background",
     "in", [T("WORK", "ครับ! ผมจะรีบทำให้เสร็จครับ!", "ครับ!\nผมจะรีบทำให้เสร็จครับ!", TOP)], [], [(0, "swish")], "push", None),
    ("03_typing", "MEDIUM SHOT, WORKER typing super fast on a computer keyboard at his desk, papers flying everywhere, two coffee cups, sweat drops, motion lines",
     "in", [N("พิมพ์รัวไม่หยุด...", pos=TOP)], [FX("แต๊กๆๆๆ", (0.72, 0.3), 80, 8)], [(0, "whoosh")], "push", [0, 3.0, 3]),
    ("04_night", "WIDE SHOT of WORKER alone working at his desk in a dark office at night, city lights through the window, many coffee cups and paper stacks",
     "slow", [N("แปดชั่วโมงต่อมา...", "8 ชั่วโมงต่อมา...", pos=TOP, style="box_light")], [], [(0, "wind")], "flash", None),
    ("05_done", "MEDIUM SHOT, WORKER smiling happily with closed eyes holding a stack of papers out to BOSS, BOSS standing calmly with closed eyes",
     "in", [T("WORK", "เสร็จแล้วครับ!", "เสร็จแล้วครับ!", TOP_L)], [], [(0, "sparkle")], "push", None),
    ("06_more", "MEDIUM SHOT, BOSS grinning and holding out a huge tall stack of papers to WORKER, WORKER shocked with open mouth and sweat, red exclamation marks",
     "slam", [T("BOSS", "ดีมาก! ต่อไปอีกสิบงานนะ เอาด่วนเหมือนเดิม!", "ดีมาก! ต่อไปอีก 10 งานนะ\nเอาด่วนเหมือนเดิม!", TOP)],
     [FX("ตึ้ง!", (0.3, 0.78), 130, -8, 1.6)], [(0, "sting2"), (1.6, "thud")], "flash", [1.6, 0.6, 12]),
    ("07_collapse", "WIDE SHOT, WORKER collapsed face down flat on the office floor with dizzy spiral eyes, papers scattered all around, empty office chair",
     "down", [T("WORK", "ชีวิตผม... เหลืออะไรบ้างเนี่ย...", "ชีวิตผม...\nเหลืออะไรบ้างเนี่ย...", TOP, style="wobble")], [], [(0, "thud")], "flash", [0, 0.4, 8]),
    ("08_resign", "WIDE SHOT, WORKER lying on his back on the office floor raising one hand weakly, BOSS standing next to him holding a document, papers on the floor",
     "in", [T("WORK", "หัวหน้าครับ... ผมขอลาไปเกิดใหม่ได้ไหมครับ?", "หัวหน้าครับ...\nผมขอลาไปเกิดใหม่\nได้ไหมครับ?", TOP_L)], [], [], "push", None),
    ("09_boss", "CLOSE-UP of BOSS with a strict deadpan face holding a document, office background",
     "slam", [T("BOSS", "ได้! แต่ส่งงานก่อนนะ!", "ได้!\nแต่ส่งงานก่อนนะ!", TOP_R, style="shout")], [], [(0, "impact"), (1.2, "sting")], "flash", None),
    ("10_end", None, "slow", [N("ใครเคยโดนแบบนี้บ้าง? คอมเมนต์บอกหน่อย!", "ใครเคยโดนแบบนี้บ้าง?\nคอมเมนต์บอกหน่อย!", pos=[0.5, 0.45], size=56)],
     [], [(0, "pop")], "flash", None, "07_collapse"),
]


def write():
    os.makedirs(DIR, exist_ok=True)
    md = ["# งานด่วน — ช็อตลิสต์ (make_office_ai.py)\n", "## สไตล์ — ต่อท้ายทุก prompt", f"`{STYLE}`\n", "## ตัวละคร"]
    md += [f"- **{k}** = `{v}`" for k, v in CHARS.items()]
    md += ["\n## ช็อต", "| ไฟล์ | หมายเหตุ | Prompt |", "|---|---|---|"] + [f"| `{s[0]}.png` | - | {s[1]} |" for s in SHOTS if s[1]]
    open(os.path.join(DIR, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    slides = []
    for s in SHOTS:
        f, p, cam, lines, fx, sfx, trans, shake = s[:8]
        d = dict(name=f, image=(s[8] if len(s) > 8 else f) + ".png", clean=False, margin=30, cam=CAM[cam], trans=trans,
                 lines=lines, fx=fx, sfx=[list(x) for x in sfx], hold=HOLD)
        if shake: d["shake"] = shake
        slides.append(d)
    json.dump(dict(out="office_ai_1x.mp4", slides=slides), open(os.path.join(DIR, "project.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(len(SHOTS), "shots ->", DIR)


def render():
    import make_manga as M, neural_voice, make_from_drawings as D
    neural_voice.CAST.update({"BOSS": ("th-TH-NiwatNeural", "-14Hz", "+4%", ""), "WORK": ("th-TH-NiwatNeural", "+14Hz", "+8%", "")})
    neural_voice.install()
    M.CUT = None
    M.LEAD, M.GAP, M.TAIL, M.TR = 0.3, 0.25, 0.6, 0.25
    M.VO_GAIN, M.FX_GAIN, M.MUSIC_GAIN = 1.15, 0.3, 0.25
    M.FX_PEAK, M.FX_DUCK = 0.35, 0.7
    import make_office_comic as OC                                    # เพลงตลกเบาๆ แทนเพลงมืด
    M.music = OC.music
    sys.argv = [sys.argv[0], os.path.join(DIR, "project.json")]
    D.main()
    s, dst = os.path.join(M.OUT, "office_ai_1x.mp4"), os.path.join(M.OUT, "office_ai_9x16.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", s, "-filter_complex",
                    f"[0:v]setpts=PTS/{SPEEDUP},fps=30[v];[0:a]atempo={SPEEDUP},loudnorm=I=-15:TP=-1.5:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    os.remove(s); print("final ->", dst)


if __name__ == "__main__":
    {"write": write, "render": render}[sys.argv[1] if len(sys.argv) > 1 else "write"]()
