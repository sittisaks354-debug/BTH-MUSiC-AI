#!/usr/bin/env python3
"""คอมิกสติกแมนออฟฟิศ "งานด่วน" — สไตล์ภาพ AI ลงสีแบบเว็บคอมิก (ตามภาพตัวอย่างของผู้ใช้) -> วิดีโอ 9:16

    python3 make_office_ai.py write                          # office_ai/PROMPTS.md
    PANELS=office_ai COLOR=1 SEED=5 python3 make_ai_panels.py # สร้างภาพสี (Pollinations ฟรี)
    python3 make_office_ai.py render                         # ตัดต่อ + เสียงพากย์ + เร่ง 1.5x -> output/office_ai_9x16.mp4
"""
import os, sys, math, subprocess
import numpy as np
import cairo
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "office_ai")

STYLE = ("funny webcomic panel, cartoon comic illustration, thick hand-drawn black ink outlines, stickman characters with big round "
         "white heads and thin black stick limbs, expressive cartoon faces, flat bright colors with soft shading, detailed colorful "
         "modern office background with desks, computers, windows and plants, motion lines, sweat drops, no text, no speech bubbles, no letters")
CHARS = {
    "WORKER": "a stickman office worker with a big round white head, spiky black hair, green t-shirt, black pants",
    "BOSS": "a bald stickman boss with a big round white head, navy blue business suit, white shirt and red tie",
}
# (ไฟล์, prompt)
PANELS = [
    ("01_order", "MEDIUM SHOT, BOSS angrily pointing his finger and shouting at WORKER, WORKER shocked and sweating, red exclamation marks"),
    ("02_type", "CLOSE-UP, WORKER typing very fast on a keyboard at his computer desk with a determined angry face, sweating, papers flying around, coffee cups on the desk"),
    ("03_night", "WIDE SHOT of an office at night, dark windows with city lights, WORKER alone still typing at his desk under a lamp, tall stacks of papers and many coffee cups"),
    ("04_done", "MEDIUM SHOT, WORKER happily holding out a stack of papers with a big smile and closed happy eyes, BOSS standing calmly with closed eyes"),
    ("05_more", "MEDIUM SHOT, BOSS with an evil grin dropping a huge tall stack of papers onto WORKER who looks terrified with sweat and red exclamation marks"),
    ("06_collapse", "WIDE SHOT, WORKER collapsed face down on the office floor with spiral dizzy eyes, a black dizzy swirl above his head, papers scattered all over the floor"),
    ("07_resign", "MEDIUM SHOT, WORKER lying on his back on the office floor weakly raising one hand, BOSS standing next to him holding documents with an annoyed face"),
    ("08_end", "MEDIUM SHOT, exhausted WORKER with tired eyes standing next to smiling BOSS who gives a thumbs up, office background"),
]


def write():
    os.makedirs(DIR, exist_ok=True)
    md = ["# งานด่วน — คอมิกสติกแมนสี (สร้างจาก make_office_ai.py)\n", "## สไตล์ — ต่อท้ายทุก prompt", f"`{STYLE}`\n", "## ตัวละคร"]
    md += [f"- **{k}** = `{v}`" for k, v in CHARS.items()]
    md += ["\n## ช็อต", "| ไฟล์ | หมายเหตุ | Prompt |", "|---|---|---|"] + [f"| `{f}.png` | - | {p} |" for f, p in PANELS]
    open(os.path.join(DIR, "PROMPTS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(len(PANELS), "panels ->", DIR)


if __name__ == "__main__":
    {"write": write}[sys.argv[1] if len(sys.argv) > 1 else "write"]()
