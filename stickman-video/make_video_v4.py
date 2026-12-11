#!/usr/bin/env python3
"""ขีด ภารกิจโพสต์อิท (Kheed: The Post-it Mission) — v4, a brand-new 9:16 short (~2.5 min) at 1.5x pace.

A blue-pen stickman named ขีด lives on a yellow sticky note that says "Mom's birthday 6 PM".  When the note is about
to be thrown away he escapes to make sure its owner (พี่น้ำ) remembers. He changes style across the film:
  Act 1  STICKMAN  — blue ballpoint lines on a yellow post-it (line boil, hand-drawn)
  Act 2  PAPER     — cut-out paper craft on the desk, stop motion at 12 fps
  Act 3  3D        — a real 3D animated-feature look rendered in Blender (Cycles) by blender_v4.py
New cast: ขีด (hero), คลิป (paperclip sidekick), พี่น้ำ (owner, voice only), narrator.

    python3 make_video_v4.py --timeline   # voices + timeline.json + phone screens -> build_v4/
    <bpy python> blender_v4.py            # 3D frames -> build_v4/r3d/<shot>/####.png  (see README)
    python3 make_video_v4.py --preview    # stills -> build_v4/prev_*.png
    python3 make_video_v4.py              # video  -> output/kheed_postit_mission_9x16.mp4
"""
import hashlib, json, math, os, subprocess, sys, time, urllib.parse, urllib.request
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import make_video as V
from make_video import (blend, p_stand, p_walk, p_wave, p_dance, P_JUMP, P_SHOCK, BASE_POSE, hexc, mix, lerp,
                        seg, clamp, smooth, ease_out, back_out, rrect, fill, stroke, text_surf, blit,
                        pil_to_surface, sfx, read_wav, write_wav, SR, FONT_B)
import make_video_v2 as M2
import make_video_v3 as M3
from make_video_v3 import ellipse, radial, shade, tint, rig, jit, star, paper_strip, paper_shape, brad, tube, sphere

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_v4"); os.makedirs(BUILD, exist_ok=True)
R3D = os.path.join(BUILD, "r3d")
OUT = os.path.join(HERE, "output"); os.makedirs(OUT, exist_ok=True)
OW, OH, FPS = 1080, 1920, 30
SS = 1.5
W, H = 720, 1280
PREVIEW = "--preview" in sys.argv

# ---------------------------------------------------------------- cast (thai-voice-actor skill)
# speaker: (pitch, tempo, formant mode)   tempo ~1.5x = the requested 1.5x pace
VOICE = {"NARR": (0.97, 1.5, "preserved"), "KHEED": (1.22, 1.47, "preserved"),
         "KLIP": (0.80, 1.42, "shifted"), "NAM": (1.05, 1.45, "preserved")}
CAP_STROKE = {"NARR": (25, 25, 32), "KHEED": (35, 56, 166), "KLIP": (90, 98, 112), "NAM": (200, 60, 110)}
NAME = {"KHEED": "ขีด", "KLIP": "คลิป", "NAM": "พี่น้ำ"}

# ---------------------------------------------------------------- script (scriptwriter skill)
SCENES = [
    ("hook", [
        ("h1", "NARR", "โพสต์อิทแผ่นนี้ เหลือเวลา แค่สามนาที ก่อนถูกทิ้ง!"),
        ("h2", "KHEED", "แต่ผมต้องทำภารกิจ ให้สำเร็จ ก่อนหกโมงเย็น!"),
    ]),
    ("note", [
        ("n1", "NARR", "ย้อนกลับไป สามนาทีก่อน ที่ขอบจอคอม ของพี่น้ำ"),
        ("n2", "NARR", "มีโพสต์อิทสีเหลือง เขียนว่า วันเกิดแม่ หกโมงเย็น"),
        ("n3", "NARR", "ข้างตัวหนังสือ มีสติกแมนปากกาน้ำเงิน ชื่อ ขีด"),
        ("n4", "KHEED", "สวัสดีครับ! ผมคือคำเตือน ที่น่ารักที่สุด ในออฟฟิศ"),
        ("n5", "KLIP", "แต่โดนแปะไว้ตั้งแต่เช้า ยังไม่มีใครมองเลยนะ"),
        ("n6", "NARR", "นั่นคือ คลิป ลวดเสียบกระดาษ เพื่อนซี้ขี้บ่น"),
        ("n7", "NAM", "เฮ้อ งานเยอะจัง เลิกงานแล้ว เคลียร์โต๊ะดีกว่า"),
        ("n8", "NARR", "มือยักษ์ ดึงโพสต์อิทแผ่นแรก ขยำ แล้วโยนทิ้ง!"),
        ("n9", "KHEED", "เดี๋ยวนะ! ถ้าเราโดนทิ้ง พี่น้ำจะลืม วันเกิดแม่!"),
        ("n10", "KLIP", "แล้วจะทำยังไง เราเป็นแค่ กระดาษแผ่นเดียวนะ"),
        ("n11", "KHEED", "งั้นผมไปบอกพี่น้ำเอง! เกาะแน่นๆ นะคลิป!"),
        ("n12", "NARR", "ขีดออกแรงดึงสุดตัว จนหลุดออกมา จากกระดาษ!"),
    ]),
    ("paper", [
        ("p1", "NARR", "ฟึ่บ! ขีดกลายเป็น ตุ๊กตากระดาษ ตัดแปะ"),
        ("p2", "KHEED", "ว้าว! ตัวผมมีสี มีความหนาด้วย!"),
        ("p3", "KLIP", "อย่าเพิ่งดีใจ ดูข้างหน้าก่อน!"),
        ("p4", "NARR", "ด่านแรก แม่น้ำกาแฟ ที่พี่น้ำทำหกไว้"),
        ("p5", "KHEED", "ไม้บรรทัด! สะพานส่วนตัว ของผม!"),
        ("p6", "NARR", "ด่านที่สอง ลมพายุ จากพัดลมตั้งโต๊ะ"),
        ("p7", "KLIP", "ขีด! เกาะผมไว้ ผมเป็นเหล็ก หนักกว่า!"),
        ("p8", "NARR", "ด่านสุดท้าย ปากฉลาม แม็กเย็บกระดาษ!"),
        ("p9", "KHEED", "หนึ่ง สอง สาม กระโดด!"),
        ("p10", "NARR", "ผ่านมาได้หมด แต่โทรศัพท์ของพี่น้ำ ตกอยู่บนพื้น"),
        ("p11", "KLIP", "ข้างล่างโน่น สูงเท่าตึกสิบชั้นเลยนะ!"),
        ("p12", "KHEED", "ไม่มีเวลาแล้ว! พับเครื่องบินกระดาษ!"),
        ("p13", "NARR", "ขีดพับตัวเอง เป็นเครื่องบิน แล้วร่อนลงสู่ โลกจริง..."),
    ]),
    ("land", [
        ("t1", "NARR", "ฟุ้บ! ขีดกลายเป็น ตัวการ์ตูนสามมิติ เต็มตัว!"),
        ("t2", "KHEED", "โอ้โห! ผมมีมือ มีเงา มีแก้มด้วย!"),
        ("t3", "KLIP", "หยุดชื่นชมตัวเอง ได้แล้ว ดูนั่น!"),
    ]),
    ("vac", [
        ("t4", "NARR", "หุ่นยนต์ดูดฝุ่น ตื่นขึ้นมา และมันชอบกิน กระดาษ!"),
        ("t4b", "KLIP", "มัน มองเราอยู่ ใช่มั้ย..."),
    ]),
    ("chase", [
        ("t5", "KHEED", "วิ่งงงง!"),
        ("t6", "NARR", "ขีดกับคลิป วิ่งหนีสุดชีวิต ผ่านป่าสายชาร์จ"),
        ("t7", "KLIP", "มันตามมาติดๆ แล้ว!"),
    ]),
    ("ride", [
        ("t8", "KHEED", "หนีไม่ได้ ก็ขี่มันซะเลย!"),
        ("t9", "NARR", "ขีดกระโดดขึ้นหลังหุ่นยนต์ แล้วบังคับมัน ไปหาโทรศัพท์"),
    ]),
    ("phone", [
        ("t10", "NARR", "ห้าโมงห้าสิบเก้า พี่น้ำก้มลงมา เก็บโทรศัพท์พอดี"),
        ("t11", "KHEED", "พี่น้ำ! ดูนี่! วันเกิดแม่!"),
        ("t12", "NAM", "เอ๊ะ! วันเกิดแม่! ตายแล้ว เกือบลืม!"),
    ]),
    ("call", [
        ("t13", "NARR", "พี่น้ำ รีบโทรหาแม่ ทันที"),
        ("t14", "NAM", "ฮัลโหลแม่ สุขสันต์วันเกิดนะคะ รักแม่นะ"),
        ("t15", "KLIP", "เราทำได้แล้ว ขีด!"),
        ("t16", "KHEED", "คำเตือนเล็กๆ ก็ช่วย หัวใจใหญ่ๆ ได้นะ"),
    ]),
    ("outro", [
        ("o1", "NARR", "และขีด ก็ได้ย้ายไปอยู่ บนตู้เย็น ตลอดไป"),
        ("o2", "KHEED", "ถ้าคุณเป็นโพสต์อิท อยากเตือนใคร เรื่องอะไร?"),
        ("o3", "NARR", "คอมเมนต์บอกหน่อย แล้วชอบขีด แบบไหน หนึ่ง สอง สาม"),
        ("o4", "KHEED", "อย่าลืมโทรหา คนที่คุณรักนะ บ๊ายบาย!"),
    ]),
]
LEAD, GAP = 0.25, 0.14
TAIL = {"hook": 0.5, "note": 0.9, "paper": 1.0, "land": 0.3, "vac": 0.5, "chase": 0.3, "ride": 0.5,
        "phone": 0.5, "call": 1.0, "outro": 1.8}
SHOTS_3D = ["land", "vac", "chase", "ride", "phone", "call"]
STYLE_OF = {"hook": "3d", "note": "stick", "paper": "paper", "outro": "mix", **{s: "3d" for s in SHOTS_3D}}


# ---------------------------------------------------------------- voice (thai-voice-actor skill)
def voice(speaker, text):
    p, spd, formant = VOICE[speaker]
    key = hashlib.md5(f"v4|{speaker}|{text}|{p}|{spd}|{formant}".encode()).hexdigest()[:12]
    raw = os.path.join(BUILD, f"raw_{hashlib.md5(text.encode()).hexdigest()[:12]}.mp3")
    wav = os.path.join(BUILD, f"v_{key}.wav")
    if not os.path.exists(raw):
        q = urllib.parse.urlencode({"ie": "UTF-8", "q": text, "tl": "th", "client": "gtx"})
        req = urllib.request.Request("https://translate.googleapis.com/translate_tts?" + q,
                                     headers={"User-Agent": "Mozilla/5.0"})
        for attempt in range(6):
            try:
                open(raw, "wb").write(urllib.request.urlopen(req, timeout=30).read()); break
            except Exception:
                time.sleep(2 ** attempt)
        else:
            raise RuntimeError("TTS failed: " + text)
        time.sleep(0.3)
    if not os.path.exists(wav):
        # broadcast chain: clean -> trim -> character pitch/tempo -> presence EQ -> de-ess -> comp -> small room
        chain = ("highpass=f=75,lowpass=f=12000,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 f"aresample=44100,rubberband=pitch={p}:tempo={spd}:formant={formant}:transients=crisp,"
                 "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,bass=g=2:f=160,"
                 "deesser=i=0.4,"
                 "acompressor=threshold=-21dB:ratio=3.5:attack=4:release=90:makeup=2,"
                 "aecho=0.85:0.5:23|41:0.07|0.04")
        V.run(["ffmpeg", "-y", "-i", raw, "-af", chain, "-ac", "1", "-ar", "44100", wav])
    a = read_wav(wav)
    return a * (10 ** (-17 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9))


def envelope(clip):
    """per-frame mouth openness 0..1 from the voice (lip sync for 2D and 3D)."""
    hop = SR // FPS; n = len(clip) // hop + 1
    e = np.array([np.sqrt(np.mean(clip[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    e = np.clip(e / (np.percentile(e, 90) + 1e-9), 0, 1.2)
    e = np.convolve(e, [0.25, 0.5, 0.25], "same")
    return np.clip((e - 0.12) / 0.8, 0, 1)


def build_timeline():
    tl, t = [], 0.0
    for name, lines in SCENES:
        S = {"name": name, "start": t, "lines": [], "A": {}, "Z": {}}
        lt = LEAD
        for lid, spk, txt in lines:
            clip = voice(spk, txt); d = len(clip) / SR
            S["lines"].append(dict(id=lid, spk=spk, text=txt, a=lt, z=lt + d, clip=clip, env=envelope(clip)))
            S["A"][lid], S["Z"][lid] = lt, lt + d
            lt += d + GAP
        S["D"] = lt - GAP + TAIL.get(name, 0.35)
        t += S["D"]; tl.append(S)
    return tl, t


def mouth(S, t, who):
    """0..1 mouth openness of speaker `who` at scene time t."""
    for ln in S["lines"]:
        if ln["spk"] == who and ln["a"] <= t < ln["z"]:
            i = int((t - ln["a"]) * FPS); e = ln["env"]
            return float(e[min(i, len(e) - 1)])
    return 0.0


def speaking(S, t, who):
    return any(ln["spk"] == who and ln["a"] <= t < ln["z"] + 0.05 for ln in S["lines"])


# ---------------------------------------------------------------- phone screens (used as textures by Blender)
def phone_screens():
    f = lambda s: ImageFont.truetype(FONT_B, s, layout_engine=ImageFont.Layout.RAQM)
    fe = ImageFont.truetype(V.FONT_EMOJI, 109)
    def base(top, bot):
        im = Image.new("RGB", (540, 1100)); d = ImageDraw.Draw(im)
        for y in range(1100):
            u = y / 1100; d.line([(0, y), (540, y)], tuple(int(a + (b - a) * u) for a, b in zip(top, bot)))
        return im, d
    def ctext(d, y, s, size, col=(255, 255, 255)):
        w = d.textlength(s, font=f(size)); d.text(((540 - w) / 2, y), s, font=f(size), fill=col)
    def emoji(im, ch, x, y, size):
        e = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), ch, font=fe, embedded_color=True)
        e = e.crop(e.getbbox()).resize((size, size), Image.LANCZOS); im.paste(e, (int(x - size / 2), int(y - size / 2)), e)
    im, d = base((40, 52, 110), (230, 120, 90)); ctext(d, 160, "17:59", 150); ctext(d, 340, "วันพฤหัสบดี 11 ธันวาคม", 34)
    im.save(os.path.join(BUILD, "phone_lock.png"))
    im, d = base((40, 52, 110), (230, 120, 90)); ctext(d, 160, "17:59", 150); ctext(d, 340, "วันพฤหัสบดี 11 ธันวาคม", 34)
    d.rounded_rectangle((40, 440, 500, 620), 36, fill=(255, 255, 255)); ctext(d, 470, "แจ้งเตือน", 30, (120, 120, 130))
    d.text((130, 515), "วันเกิดแม่ 18:00 น.", font=f(42), fill=(210, 40, 70)); emoji(im, "🎂", 85, 545, 60)
    im.save(os.path.join(BUILD, "phone_notify.png"))
    im, d = base((30, 140, 90), (20, 70, 60)); ctext(d, 170, "กำลังโทรหา...", 40, (220, 255, 230))
    emoji(im, "👩", 270, 420, 200); ctext(d, 560, "แม่", 110); emoji(im, "❤", 270, 760, 90)
    d.ellipse((215, 900, 325, 1010), fill=(235, 60, 60)); emoji(im, "📞", 270, 955, 60)
    im.save(os.path.join(BUILD, "phone_call.png"))
    im, d = base((30, 140, 90), (20, 70, 60)); ctext(d, 170, "แม่  00:12", 44, (220, 255, 230))
    emoji(im, "👩", 270, 420, 200); emoji(im, "🎂", 150, 700, 110); emoji(im, "❤", 390, 700, 110)
    ctext(d, 820, "สุขสันต์วันเกิด", 60)
    im.save(os.path.join(BUILD, "phone_talk.png"))


def export_timeline(tl, total):
    data = {"fps": FPS, "total": total, "scenes": []}
    for S in tl:
        data["scenes"].append({"name": S["name"], "start": S["start"], "D": S["D"], "A": S["A"], "Z": S["Z"],
                               "lines": [{"id": l["id"], "spk": l["spk"], "a": l["a"], "z": l["z"],
                                          "env": [round(float(x), 3) for x in l["env"]]} for l in S["lines"]]})
    json.dump(data, open(os.path.join(BUILD, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    phone_screens()


if __name__ == "__main__" and "--timeline" in sys.argv:
    tl, total = build_timeline(); export_timeline(tl, total)
    print(f"total {total:.1f}s")
    for S in tl: print(f"  {S['name']:6s} {S['start']:6.1f}s  +{S['D']:.1f}s")
    sys.exit(0)
