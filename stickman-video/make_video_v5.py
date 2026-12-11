#!/usr/bin/env python3
"""พับ นักบินกระดาษ (Pab the Paper Pilot) — v5, a brand-new 9:16 short film (~2.5 min) at 1.5x pace.

Style: "Paper + Pixar 2D" — stickman characters built from real-looking paper (notebook ruling, punched holes,
folded corners, cut-out drop shadows) with animated-feature 2D acting: big glossy eyes, soft key/fill/rim light,
warm practical lamps, blurred depth-of-field sets, colour grading and film grain.

New cast (no ก้าน / ปั้น / ขีด):
  พับ (PAB)        a stickman torn from a notebook page who dreams of flying
  เทปใส (TAPE)     a roll of clear tape, fast-talking sidekick
  ยายกระเรียน (CRANE) an old origami crane folded by Mew's mother, wing creased
  น้องมิว (MEW)     the girl who owns the desk (drawing for tomorrow's contest)
  NARR            narrator

    python3 make_video_v5.py --preview      # stills -> build_v5/prev_*.png
    python3 make_video_v5.py                # video  -> output/pab_paper_pilot_9x16.mp4  (uses all CPU cores)
    TTS=edge python3 make_video_v5.py       # optional: Microsoft Edge neural Thai voices (free, needs network)
"""
import hashlib, math, os, subprocess, sys, time, urllib.parse, urllib.request, zlib
import multiprocessing as mp
import numpy as np
import cairo
from PIL import Image, ImageFilter
import make_video as V
from make_video import (blend, p_stand, p_walk, p_run, P_JUMP, P_SHOCK, BASE_POSE, hexc, lerp, seg, clamp, smooth,
                        ease_out, back_out, rrect, text_surf, blit, emoji, sfx, read_wav, write_wav, SR, pluck, note)
import make_video_v3 as M3
from make_video_v3 import ellipse, radial, shade, tint, rig, star, sfx3

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_v5"); os.makedirs(BUILD, exist_ok=True)
OUT = os.path.join(HERE, "output"); os.makedirs(OUT, exist_ok=True)
OW, OH, FPS = 1080, 1920, 30
SS = 1.5                      # logical 720x1280 -> 1080x1920
W, H = 720, 1280
X0, X1, Y0, Y1 = -260, 980, -420, 1700
G = 900                       # desk / shelf surface
PREVIEW = "--preview" in sys.argv
LEAD, GAP = 0.3, 0.2          # fast 1.5x pacing between lines

# ================================================================ cast + voices (thai-voice-actor skill)
# speaker: google pitch, tempo (1.5x pace), edge voice, edge pitch
VOICE = {"NARR": (0.96, 1.50, "th-TH-NiwatNeural", 0.98),
         "PAB": (1.18, 1.47, "th-TH-NiwatNeural", 1.22),
         "TAPE": (1.48, 1.52, "th-TH-PremwadeeNeural", 1.25),
         "CRANE": (0.86, 1.34, "th-TH-PremwadeeNeural", 0.88),
         "MEW": (1.30, 1.38, "th-TH-PremwadeeNeural", 1.18)}
CAP_STROKE = {"NARR": (25, 25, 32), "PAB": (40, 80, 190), "TAPE": (20, 140, 150), "CRANE": (200, 70, 100),
              "MEW": (230, 110, 30)}
NAME = {"PAB": "พับ", "TAPE": "เทปใส", "CRANE": "ยายกระเรียน", "MEW": "น้องมิว"}
M3.CAP_STROKE = CAP_STROKE; M3.NAME = NAME

# ================================================================ script (scriptwriter skill)
# (id, speaker, text[, extra pause after the line])
SCENES = [
    ("hook", [
        ("h1", "NARR", "กระดาษแผ่นเดียว กลางพายุฝน จะบินกลับบ้าน ได้มั้ย?"),
        ("h2", "PAB", "ไม่รู้เหมือนกัน แต่ต้องลองครับ!"),
        ("h3", "NARR", "ย้อนกลับไป เมื่อคืนนี้", 0.3),
    ]),
    ("room", [
        ("r1", "NARR", "บนโต๊ะเรียนของน้องมิว มีกระดาษสมุด ถูกฉีกทิ้งไว้ แผ่นหนึ่ง"),
        ("r2", "NARR", "พอไฟในห้องดับ เขาก็ตื่นขึ้นมา ชื่อว่า พับ", 0.5),
        ("r3", "PAB", "ว้าว! โลกกว้างจัง! แล้วผม ทำอะไรได้บ้างเนี่ย?"),
        ("r4", "TAPE", "ทำได้อย่างเดียว คือนอนเฉยๆ ให้คนเขียนการบ้านไง"),
        ("r5", "NARR", "นี่คือ เทปใส ม้วนเทปปากไว ที่ติดหนึบ ทุกเรื่อง"),
        ("r6", "NARR", "ข้างๆ คือภาพวาด บ้านของเรา ที่น้องมิว จะส่งประกวด พรุ่งนี้เช้า"),
        ("r7", "MEW", "อือ... ต้องได้ที่หนึ่ง... ให้แม่ดู..."),
        ("r8", "PAB", "ผมไม่อยากนอนเฉยๆ ผมอยากบิน! เหมือนเครื่องบินกระดาษ!", 0.3),
    ]),
    ("try", [
        ("t1", "TAPE", "บินเหรอ? งั้นลองกระโดด จากแก้วดินสอ ดูสิ"),
        ("t2", "PAB", "หนึ่ง สอง สาม... บิน!", 0.9),
        ("t3", "NARR", "ครั้งที่หนึ่ง ร่วงตรงๆ เหมือนใบไม้แห้ง"),
        ("t4", "PAB", "ไม่เป็นไร! กระพือแขน แรงๆ!", 0.6),
        ("t5", "NARR", "ครั้งที่สอง หน้าทิ่ม ยางลบ"),
        ("t6", "TAPE", "ครั้งที่สาม เปิดพัดลมเลย จัดเต็ม!", 0.2),
        ("t7", "NARR", "ครั้งที่สาม... ปลิวลง ถังขยะ", 0.4),
        ("t8", "TAPE", "ร่วงสามรอบ สถิติใหม่ ของโต๊ะนี้!"),
    ]),
    ("crane", [
        ("c1", "CRANE", "ฮึๆ บินด้วยแขนน่ะ ไม่มีวันขึ้นหรอก หลานเอ๊ย"),
        ("c2", "NARR", "บนชั้นหนังสือ คือ ยายกระเรียน นกกระดาษ ที่แม่ของน้องมิว พับไว้ ตอนเด็ก"),
        ("c3", "PAB", "ยายบินได้ เหรอครับ?"),
        ("c4", "CRANE", "เคยบินได้ จนปีกยับ เป็นรอยพับเก่าๆ นี่แหละ"),
        ("c5", "CRANE", "จำไว้นะ กระดาษไม่ได้บิน เพราะแรง แต่บินได้ เพราะพับ ถูกที่"),
        ("c6", "PAB", "พับถูกที่... ผมจะจำไว้ ครับ!"),
    ]),
    ("storm", [
        ("w1", "NARR", "ทันใดนั้น ลมพายุ ก็พัดหน้าต่าง เปิดออก!", 0.3),
        ("w2", "NARR", "ภาพวาดของน้องมิว ปลิวออกไป นอกหน้าต่าง!"),
        ("w3", "TAPE", "ไม่นะ! พรุ่งนี้ ต้องส่งประกวด!"),
        ("w4", "MEW", "อือ... บ้านของเรา..."),
        ("w5", "PAB", "ผมจะไป เอากลับมาเอง!"),
        ("w6", "TAPE", "บ้าเหรอ! ข้างนอกฝนตก กระดาษโดนน้ำ คือจบเห่นะ!"),
        ("w7", "PAB", "ถ้าไม่ไป น้องมิวจะเสียใจ ทั้งคืนเลยนะ"),
    ]),
    ("fold", [
        ("f1", "NARR", "พับนึกถึงคำของยาย... พับตรงนี้ พับตรงนั้น", 0.4),
        ("f2", "NARR", "จนกลายเป็น เครื่องบินกระดาษ!", 0.3),
        ("f3", "TAPE", "เอางี้! ฉันเป็น เข็มขัดนิรภัย ให้เอง!"),
        ("f4", "PAB", "สาม สอง หนึ่ง... ออกบิน!", 0.6),
    ]),
    ("flight", [
        ("l1", "NARR", "พับร่อนออกไป ในคืนที่ ฝนเริ่มโปรย"),
        ("l2", "TAPE", "ซ้าย! ขวา! ระวัง เสาอากาศ!", 0.3),
        ("l3", "PAB", "เจอแล้ว! ภาพวาดติดอยู่ ตรงสายไฟ!"),
        ("l4", "NARR", "พับคว้าภาพวาด ไว้ได้ แต่ฝน เริ่มตกหนัก", 0.2),
        ("l5", "PAB", "ปีก... ปีกผมเปียก มันหนักไปหมด!"),
        ("l6", "TAPE", "เราร่วงแล้ว! เราร่วงแล้ว!", 0.3),
    ]),
    ("rescue", [
        ("x1", "NARR", "ในวินาทีสุดท้าย มีเงาหนึ่ง ร่อนลงมา"),
        ("x2", "CRANE", "จับปีกยายไว้ หลาน!"),
        ("x3", "PAB", "ยาย! แต่ปีกยาย ยับนี่ครับ"),
        ("x4", "CRANE", "รอยยับ คือรอยพับ ที่ผ่านอะไรมาเยอะ มันยังพาบินได้ เสมอ"),
        ("x5", "NARR", "ทั้งสาม ร่อนฝ่าสายฝน กลับเข้าหน้าต่าง ได้ทันเวลา", 0.5),
    ]),
    ("morning", [
        ("m1", "NARR", "เช้าวันใหม่ แสงแดด ส่องผ่านหน้าต่าง"),
        ("m2", "MEW", "อ้าว ภาพวาดมาอยู่ตรงนี้ ได้ยังไง? แล้วเครื่องบินกระดาษนี่ ของใคร?"),
        ("m3", "NARR", "น้องมิวยิ้ม แล้ววาดเพิ่ม อีกสองตัว ลงในภาพ", 0.4),
        ("m4", "MEW", "บ้านของเรา... ต้องมีครบ ทุกคน"),
        ("m5", "TAPE", "แล้วฉันล่ะ! ฉันไม่ได้อยู่ ในรูปเหรอ!"),
        ("m6", "NARR", "เทปใส... ติดอยู่บนผม น้องมิว ไปโรงเรียน ด้วย", 0.3),
    ]),
    ("outro", [
        ("o1", "PAB", "ถ้าคุณเป็นกระดาษ อยากถูกพับ เป็นอะไร?"),
        ("o2", "NARR", "คอมเมนต์บอกกันหน่อย แล้วกดติดตาม พับ นักบินกระดาษ นะครับ"),
    ]),
]
TAIL = {"hook": 0.2, "room": 0.3, "try": 0.5, "crane": 0.4, "storm": 0.4, "fold": 0.2, "flight": 0.3,
        "rescue": 0.6, "morning": 0.6, "outro": 1.6}


# ================================================================ voice
_edge_ok = None
def _edge_tts(text, vname, out):
    global _edge_ok
    if _edge_ok is False: return False
    try:
        subprocess.run([sys.executable, "-m", "edge_tts", "--voice", vname, "--text", text, "--write-media", out],
                       check=True, capture_output=True, timeout=40)
        _edge_ok = os.path.getsize(out) > 1000
    except Exception:
        _edge_ok = False
    return _edge_ok


def _google_tts(text, out):
    q = urllib.parse.urlencode({"ie": "UTF-8", "q": text, "tl": "th", "client": "gtx"})
    req = urllib.request.Request("https://translate.googleapis.com/translate_tts?" + q, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(6):
        try:
            open(out, "wb").write(urllib.request.urlopen(req, timeout=30).read()); time.sleep(0.25); return
        except Exception:
            time.sleep(2 ** attempt)
    raise RuntimeError("TTS failed: " + text)


def voice(speaker, text):
    gp, tempo, ev, ep = VOICE[speaker]
    mode = os.environ.get("TTS", "google")
    h = hashlib.md5(text.encode()).hexdigest()[:12]
    pitch = gp
    raw = os.path.join(BUILD, f"raw_g_{h}.mp3")
    if mode == "edge":
        eraw = os.path.join(BUILD, f"raw_e_{ev}_{h}.mp3")
        if os.path.exists(eraw) or _edge_tts(text, ev, eraw): raw, pitch = eraw, ep
    if not os.path.exists(raw): _google_tts(text, raw)
    key = hashlib.md5(f"{raw}|{pitch}|{tempo}".encode()).hexdigest()[:12]
    wav = os.path.join(BUILD, f"v_{speaker}_{key}.wav")
    if not os.path.exists(wav):
        # studio chain: trim, pitch/formant (character), 1.5x tempo, de-mud, presence, comp, small room
        chain = ("highpass=f=75,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 f"aresample=44100,rubberband=pitch={pitch}:tempo={tempo}:formant=preserved,"
                 "equalizer=f=300:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,bass=g=2:f=160,"
                 "acompressor=threshold=-20dB:ratio=3.5:attack=4:release=70,"
                 "aecho=0.8:0.55:24:0.07")
        V.run(["ffmpeg", "-y", "-i", raw, "-af", chain, "-ac", "1", "-ar", "44100", wav])
    a = read_wav(wav)
    return a * (10 ** (-18 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9))


def build_timeline():
    tl, t = [], 0.0
    for name, lines in SCENES:
        S = {"name": name, "start": t, "lines": [], "A": {}, "Z": {}}
        lt = LEAD
        for row in lines:
            lid, spk, txt = row[:3]; extra = row[3] if len(row) > 3 else 0.0
            clip = voice(spk, txt); d = len(clip) / SR
            S["lines"].append(dict(id=lid, spk=spk, text=txt, a=lt, z=lt + d, clip=clip))
            S["A"][lid], S["Z"][lid] = lt, lt + d
            lt += d + GAP + extra
        S["D"] = lt - GAP + TAIL.get(name, 0.35)
        t += S["D"]; tl.append(S)
    return tl, t


# ================================================================ small helpers
def rnd(*k): return np.random.default_rng(zlib.crc32(repr(k).encode()))
def talking(S, t, spk): return any(l["spk"] == spk and l["a"] <= t < l["z"] for l in S["lines"])
def text(ctx, s, x, y, size=48, sc=1.0, rot=0.0, alpha=1.0, fill=(255, 255, 255), stroke=(25, 25, 32), sw=6):
    blit(ctx, text_surf(s, int(size * SS), fill, stroke, int(sw * SS)), x, y, sc / SS, rot, alpha)
def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()
def keys(t, ks):
    """camera keyframes [(time, z, fx, fy)], eased; two keys with the same time make a hard cut."""
    if t <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if t < b[0]:
            if b[0] - a[0] < 1e-3: return b[1:]
            u = smooth(seg(t, a[0], b[0]))
            return tuple(lerp(x, y, u) for x, y in zip(a[1:], b[1:]))
    return ks[-1][1:]
def wob(t, f=1.0, a=1.0, ph=0.0): return math.sin(t * f * 2 * math.pi + ph) * a


INK = (0.16, 0.14, 0.2)
OUTL = (0.30, 0.30, 0.40)
PAPER = (0.985, 0.975, 0.94)
PAPER_SH = (0.80, 0.80, 0.86)
RULE = (0.50, 0.68, 0.92)
MARGIN = (0.93, 0.42, 0.46)
INKBLUE = (0.20, 0.36, 0.80)
IRIS_BLUE = (0.25, 0.50, 0.90)
IRIS_BROWN = (0.50, 0.30, 0.15)


# ================================================================ Pixar-2D face kit
def eye(ctx, x, y, r, t, look=(0.3, 0.0), state="open", iris=IRIS_BLUE, seed=0.0, lid=None):
    blink = ((t + seed) % 3.9) < 0.11 and state not in ("shock",)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if state == "closed" or blink:
        ctx.move_to(x - r, y); ctx.curve_to(x - r * 0.5, y + r * 0.6, x + r * 0.5, y + r * 0.6, x + r, y)
        ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.24); ctx.stroke(); return
    if state == "happy":
        ctx.move_to(x - r, y + r * 0.35); ctx.curve_to(x - r * 0.5, y - r * 0.6, x + r * 0.5, y - r * 0.6, x + r, y + r * 0.35)
        ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.26); ctx.stroke(); return
    if state == "dizzy":
        ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.16)
        for k in range(28):
            a = k * 0.55 + t * 8; rr = r * k / 28
            (ctx.move_to if k == 0 else ctx.line_to)(x + math.cos(a) * rr, y + math.sin(a) * rr)
        ctx.stroke(); return
    ry = r * (1.32 if state == "shock" else 1.12)
    ellipse(ctx, x, y, r, ry)
    g = cairo.LinearGradient(0, y - ry, 0, y + ry); g.add_color_stop_rgb(0, 0.80, 0.80, 0.88); g.add_color_stop_rgb(0.4, 1, 1, 1)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(max(1.2, r * 0.12)); ctx.stroke()
    ctx.save(); ellipse(ctx, x, y, r * 0.96, ry * 0.96); ctx.clip()
    ir = r * (0.48 if state == "shock" else 0.68)
    ix, iy = x + look[0] * r * 0.34, y + look[1] * r * 0.34 + r * 0.06
    g = cairo.RadialGradient(ix, iy + ir * 0.35, ir * 0.1, ix, iy, ir)
    g.add_color_stop_rgb(0, *tint(iris, 0.45)); g.add_color_stop_rgb(0.7, *iris); g.add_color_stop_rgb(1, *shade(iris, 0.45))
    ctx.arc(ix, iy, ir, 0, 6.3); ctx.set_source(g); ctx.fill()
    ctx.arc(ix, iy, ir * (0.35 if state == "shock" else 0.48), 0, 6.3); ctx.set_source_rgb(0.04, 0.03, 0.05); ctx.fill()
    ctx.arc(ix - ir * 0.36, iy - ir * 0.4, ir * 0.3, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.arc(ix + ir * 0.35, iy + ir * 0.35, ir * 0.13, 0, 6.3); ctx.fill()
    if state == "half" and lid is not None:
        ctx.rectangle(x - r * 1.2, y - ry * 1.2, r * 2.4, ry * 0.95); ctx.set_source_rgb(*lid); ctx.fill()
        ctx.move_to(x - r, y - ry * 0.25); ctx.line_to(x + r, y - ry * 0.25); ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.14); ctx.stroke()
    ctx.restore()


def mouth(ctx, mx, my, expr, t, k=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); dark = (0.42, 0.08, 0.12); tongue = (1, 0.5, 0.55)
    if expr in ("talk", "laugh"):
        o = (4 + 9 * abs(math.sin(t * 15.5)) + 3 * abs(math.sin(t * 7.1))) * k if expr == "talk" else 13 * k
        wv = (11 if expr == "talk" else 17) * k
        ctx.move_to(mx - wv, my - 2 * k); ctx.curve_to(mx - wv * 0.6, my + o * 1.5, mx + wv * 0.6, my + o * 1.5, mx + wv, my - 2 * k); ctx.close_path()
        ctx.set_source_rgb(*dark); ctx.fill_preserve(); ctx.save(); ctx.clip()
        ellipse(ctx, mx, my + o * 1.05, wv * 0.6, o * 0.5); ctx.set_source_rgb(*tongue); ctx.fill()
        ctx.rectangle(mx - wv, my - 4 * k, wv * 2, 4.5 * k); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()
    elif expr == "happy":
        ctx.move_to(mx - 12 * k, my - 2 * k); ctx.curve_to(mx - 7 * k, my + 11 * k, mx + 7 * k, my + 11 * k, mx + 12 * k, my - 2 * k); ctx.close_path()
        ctx.set_source_rgb(*dark); ctx.fill_preserve(); ctx.save(); ctx.clip(); ellipse(ctx, mx, my + 8 * k, 7 * k, 4 * k)
        ctx.set_source_rgb(*tongue); ctx.fill(); ctx.restore()
    elif expr == "shock":
        ellipse(ctx, mx, my + 3 * k, 7 * k, 11 * k); ctx.set_source_rgb(*dark); ctx.fill()
    elif expr in ("sad", "wet"):
        ctx.arc(mx, my + 12 * k, 10 * k, math.pi + 0.6, 2 * math.pi - 0.6); ctx.set_source_rgb(*dark); ctx.set_line_width(3.6 * k); ctx.stroke()
    elif expr == "determined":
        ctx.move_to(mx - 10 * k, my + 2 * k); ctx.curve_to(mx - 3 * k, my + 5 * k, mx + 4 * k, my + 4 * k, mx + 11 * k, my - 2 * k)
        ctx.set_source_rgb(*dark); ctx.set_line_width(4 * k); ctx.stroke()
    elif expr == "sleep":
        ellipse(ctx, mx, my + 2 * k, 4 * k, 3.5 * k); ctx.set_source_rgb(*dark); ctx.fill()
    elif expr == "dizzy":
        for i in range(5):
            (ctx.move_to if i == 0 else ctx.line_to)(mx - 12 * k + i * 6 * k, my + (3 if i % 2 else -3) * k)
        ctx.set_source_rgb(*dark); ctx.set_line_width(3.2 * k); ctx.stroke()


def eye_state(expr):
    return {"shock": "shock", "sleep": "closed", "laugh": "happy", "dizzy": "dizzy", "determined": "half"}.get(expr, "open")


def brows(ctx, xs, y, w, expr, col, lw):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*col); ctx.set_line_width(lw)
    for i, x in enumerate(xs):
        sgn = -1 if i == 0 else 1
        if expr in ("sad", "wet"): a, b = (0, -w * 0.25 * sgn), (0, w * 0.25 * sgn)
        elif expr == "determined": a, b = (0, -w * 0.3 * sgn * -1), (0, w * 0.3 * sgn * -1)
        else: a, b = (0, 0), (0, 0)
        lift = -w * 0.3 if expr == "shock" else 0
        ctx.move_to(x - w / 2, y + lift + a[1]); ctx.curve_to(x - w / 4, y + lift - w * 0.18, x + w / 4, y + lift - w * 0.18, x + w / 2, y + lift + b[1])
        ctx.stroke()


def blush(ctx, x, y, r, a=0.5):
    ctx.set_source(radial(ctx, x, y, r, [(0, (1, 0.42, 0.45), a), (1, (1, 0.42, 0.45), 0)])); ctx.arc(x, y, r, 0, 6.3); ctx.fill()


def lit_group(ctx, light=(-0.5, -1.0), wet=0.0, key=0.20, dark=0.24, rim=None):
    """Pixar-style volume on a flat paper group: key gradient + core shadow + optional rim, ATOP painted pixels."""
    ctx.set_operator(cairo.OPERATOR_ATOP)
    g = cairo.LinearGradient(light[0] * 160, light[1] * 160, -light[0] * 160, -light[1] * 160)
    g.add_color_stop_rgba(0, 1, 0.97, 0.9, key); g.add_color_stop_rgba(0.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0.12, 0.1, 0.32, dark)
    ctx.set_source(g); ctx.paint()
    if rim:
        g = cairo.LinearGradient(-light[0] * 160, -light[1] * 160, light[0] * 40, light[1] * 40)
        g.add_color_stop_rgba(0, *rim, 0.45); g.add_color_stop_rgba(0.35, *rim, 0)
        ctx.set_source(g); ctx.paint()
    if wet > 0:
        ctx.set_source_rgba(0.30, 0.40, 0.60, 0.5 * wet); ctx.paint()
    ctx.set_operator(cairo.OPERATOR_OVER)


def drop(ctx, pat, alpha, off=(6, 9), a=0.24):
    ctx.save(); ctx.translate(*off); ctx.set_source_rgba(0.05, 0.03, 0.1, a * alpha); ctx.mask(pat); ctx.restore()
    ctx.set_source(pat); ctx.paint_with_alpha(alpha)


def contact(ctx, x, y, rx, a=0.32):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.18)
    ctx.set_source(radial(ctx, 0, 0, rx, [(0, (0.05, 0.03, 0.1), a), (1, (0.05, 0.03, 0.1), 0)])); ctx.arc(0, 0, rx, 0, 6.3); ctx.fill(); ctx.restore()


# ================================================================ พับ (Pab) — notebook-paper stickman
PP = dict(TL=92, HR=50, UA=50, LA=46, TH=58, SH=56)
def hip_h(P): return (P["TH"] + P["SH"]) * math.cos(0.13) - 1


def pstrip(ctx, pts, w, col):
    def path():
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    path(); ctx.set_source_rgb(*OUTL); ctx.set_line_width(w + 5); ctx.stroke()
    path(); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()
    ctx.save(); ctx.translate(-w * 0.18, -w * 0.12); path(); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(w * 0.25); ctx.stroke(); ctx.restore()


def pfoot(ctx, f, col):
    poly(ctx, [(f[0] - 8, f[1] - 7), (f[0] + 22, f[1] + 3), (f[0] + 18, f[1] + 8), (f[0] - 9, f[1] + 7)])
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*shade(col, 0.6)); ctx.set_line_width(2.5); ctx.stroke()
    ctx.move_to(f[0] + 2, f[1] - 3); ctx.line_to(f[0] + 6, f[1] + 7); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(2); ctx.stroke()


def _pab_body(ctx, J, P, expr, t, look, wet):
    HR = P["HR"]
    pstrip(ctx, [J["hip"], J["lk"], J["lf"]], 14, PAPER_SH); pfoot(ctx, J["lf"], shade(INKBLUE, 0.8))
    pstrip(ctx, [J["sh"], J["le"], J["lh"]], 12, PAPER_SH)
    ctx.arc(*J["lh"], 9, 0, 6.3); ctx.set_source_rgb(*PAPER_SH); ctx.fill_preserve(); ctx.set_source_rgb(*OUTL); ctx.set_line_width(2.5); ctx.stroke()
    pstrip(ctx, [J["hip"], J["rk"], J["rf"]], 14, PAPER); pfoot(ctx, J["rf"], INKBLUE)
    # torso: a folded strip of ruled paper
    n = J["neck"]; tor = math.atan2(n[0], -n[1]); L = math.hypot(*n)
    ctx.save(); ctx.rotate(tor)
    shape = [(-17, 6), (19, 6), (23, -L - 4), (-21, -L - 4)]
    poly(ctx, shape); ctx.set_source_rgb(*PAPER); ctx.fill()
    ctx.save(); poly(ctx, shape); ctx.clip()
    for yy in range(4, int(-L - 8), -13):
        ctx.move_to(-30, yy); ctx.line_to(30, yy); ctx.set_source_rgba(*RULE, 0.6); ctx.set_line_width(1.6); ctx.stroke()
    ctx.move_to(-10, 8); ctx.line_to(-10, -L - 8); ctx.set_source_rgba(*MARGIN, 0.75); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(2, -L - 10, 30, L + 20); ctx.set_source_rgba(0.2, 0.2, 0.4, 0.10); ctx.fill()     # crease shade
    ctx.restore()
    ctx.move_to(2, 6); ctx.line_to(2, -L - 4); ctx.set_source_rgba(0.4, 0.4, 0.55, 0.45); ctx.set_line_width(1.4); ctx.stroke()
    star(ctx, 2, -L * 0.6, 11, INKBLUE, 0.9, 0.2)                                                    # ink doodle
    poly(ctx, shape); ctx.set_source_rgb(*OUTL); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    # head
    hc = J["hc"]
    ctx.save(); ctx.translate(*hc); ctx.rotate(J["ha"])
    ctx.arc(0, 0, HR, 0, 6.3); ctx.set_source_rgb(*PAPER); ctx.fill()
    ctx.save(); ctx.arc(0, 0, HR, 0, 6.3); ctx.clip()
    for yy in range(-HR, HR, 13):
        ctx.move_to(-HR, yy + 4); ctx.line_to(HR, yy + 4); ctx.set_source_rgba(*RULE, 0.5); ctx.set_line_width(1.5); ctx.stroke()
    ctx.move_to(-HR * 0.62, -HR); ctx.line_to(-HR * 0.62, HR); ctx.set_source_rgba(*MARGIN, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()
    for a in (-2.55, -2.15, -1.75):                                                             # punched holes
        hx, hy = math.cos(a) * (HR - 11), math.sin(a) * (HR - 11)
        ctx.arc(hx, hy, 5, 0, 6.3); ctx.set_source_rgba(0.22, 0.22, 0.34, 0.85); ctx.fill()
        ctx.arc(hx + 1, hy + 1.2, 3.2, 0, 6.3); ctx.set_source_rgba(0.5, 0.5, 0.65, 0.6); ctx.fill()
    a1, a2 = -1.25, -0.15                                                                        # dog-ear cowlick
    p1 = (math.cos(a1) * HR, math.sin(a1) * HR); p2 = (math.cos(a2) * HR, math.sin(a2) * HR)
    am = (a1 + a2) / 2; M = (math.cos(am) * HR, math.sin(am) * HR); C = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
    tip = (2 * C[0] - M[0], 2 * C[1] - M[1])
    ctx.new_path(); ctx.move_to(*p1); ctx.arc(0, 0, HR + 2, a1, a2); ctx.close_path()
    ctx.save(); ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.fill(); ctx.restore()
    poly(ctx, [p1, p2, tip]); ctx.set_source_rgb(*PAPER_SH); ctx.fill_preserve(); ctx.set_source_rgb(*OUTL); ctx.set_line_width(2.5); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, HR, a2, a1 + 2 * math.pi); ctx.line_to(*p2)
    ctx.set_source_rgb(*OUTL); ctx.set_line_width(3.5); ctx.stroke()
    st = eye_state(expr)
    for i, ex in enumerate((HR * 0.0, HR * 0.5)):
        eye(ctx, ex, -HR * 0.06, HR * 0.23, t, look, st, IRIS_BLUE, i * 0.01, PAPER)
    brows(ctx, (HR * 0.0, HR * 0.5), -HR * 0.42, HR * 0.3, expr, INK, 4)
    blush(ctx, -HR * 0.28, HR * 0.3, 12, 0.45); blush(ctx, HR * 0.8, HR * 0.3, 12, 0.45)
    mouth(ctx, HR * 0.27, HR * 0.42, {"open": "happy"}.get(expr, expr), t, 0.95)
    ctx.restore()
    pstrip(ctx, [J["sh"], J["re"], J["rh"]], 12, PAPER)
    ctx.arc(*J["rh"], 9.5, 0, 6.3); ctx.set_source_rgb(*PAPER); ctx.fill_preserve(); ctx.set_source_rgb(*OUTL); ctx.set_line_width(2.5); ctx.stroke()
    if wet > 0.05:
        for k in range(4):
            r = rnd("drip", k); ph = (t * 1.3 + r.random()) % 1
            dx, dy = (r.random() - 0.5) * 60, -40 - r.random() * 160 + ph * 60
            ctx.arc(dx, dy, 3.5, 0, 6.3); ctx.set_source_rgba(0.6, 0.8, 1, 0.8 * wet * (1 - ph)); ctx.fill()


def pab(ctx, x, ground, pose=None, s=0.85, face=1, expr="happy", t=0.0, look=(0.4, 0), rot=0.0, alpha=1.0, lift=0.0,
        wet=0.0, squash=1.0, shadow=True, rim=None, light=(-0.5, -1.0)):
    p = dict(BASE_POSE); p.update(pose or {})
    P = PP; J = rig(p, P)
    if shadow: contact(ctx, x, ground, 70 * s / (1 + lift / 150), 0.35 / (1 + lift / 100))
    ctx.save(); ctx.translate(x, ground - lift); ctx.rotate(rot); ctx.scale(face * s, s * squash)
    ctx.translate(0, -hip_h(P) + p["dy"])
    ctx.push_group(); _pab_body(ctx, J, P, expr, t, look, wet); lit_group(ctx, (light[0] * face, light[1]), wet, rim=rim)
    pat = ctx.pop_group(); drop(ctx, pat, alpha)
    out = {k: ctx.user_to_device(*J[k]) for k in ("rh", "lh", "hc", "neck")}
    ctx.restore()
    return out


# ================================================================ เทปใส (Tape)
def tape(ctx, x, ground, s=0.9, t=0.0, expr="happy", face=1, roll=0.0, lift=0.0, alpha=1.0, look=(0.3, 0), squash=1.0,
         arms=0.0, shadow=True, legs=True):
    R, r = 46, 22
    if shadow: contact(ctx, x, ground, 55 * s / (1 + lift / 150), 0.3)
    ctx.save(); ctx.translate(x, ground - lift); ctx.scale(face * s, s * squash)
    cy = -R - (16 if legs else 0)
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if legs:
        for k, lx in enumerate((-14, 14)):
            st = wob(t, 3, 5, k * 3) if abs(roll) > 0.01 else 0
            ctx.move_to(lx, cy + R - 6); ctx.line_to(lx + st, -2); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ellipse(ctx, lx + st + 5, -3, 9, 4.5); ctx.fill()
    for k, sx in enumerate((-1, 1)):                                                     # stick arms
        a = (0.4 + arms * 1.6 + wob(t, 2.2, 0.15, k)) * sx
        ctx.move_to(sx * (R - 4), cy + 4); ctx.line_to(sx * (R - 4) + math.sin(a) * 30, cy + 4 - math.cos(a) * 30 * (1 if arms > 0.3 else -1))
        ctx.set_source_rgb(*INK); ctx.set_line_width(4.5); ctx.stroke()
    # tape tail
    sw = wob(t, 1.7, 7)
    ctx.move_to(R * 0.7, cy + R * 0.7); ctx.curve_to(R + 10, cy + R + 10, R + 18 + sw, cy + R + 22, R + 26 + sw, cy + R + 30)
    ctx.set_source_rgba(0.78, 0.9, 1, 0.7); ctx.set_line_width(16); ctx.stroke()
    # ring
    ctx.new_path(); ctx.arc(0, cy, R, 0, 6.3); ctx.arc_negative(0, cy, r, 6.3, 0)
    g = cairo.RadialGradient(-14, cy - 18, 6, 0, cy, R)
    g.add_color_stop_rgba(0, 0.96, 0.99, 1, 0.95); g.add_color_stop_rgba(0.7, 0.72, 0.86, 0.98, 0.9); g.add_color_stop_rgba(1, 0.48, 0.66, 0.86, 0.95)
    ctx.set_source(g); ctx.fill()
    for rr in range(r + 6, R, 5):
        ctx.arc(0, cy, rr, 0, 6.3); ctx.set_source_rgba(0.45, 0.62, 0.85, 0.22); ctx.set_line_width(1.2); ctx.stroke()
    ctx.arc(0, cy, R, 0, 6.3); ctx.set_source_rgb(*shade((0.48, 0.66, 0.86), 0.6)); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, cy, R - 6, math.pi * 1.05, math.pi * 1.55); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(5); ctx.stroke()
    # cardboard core = mouth
    ctx.new_path(); ctx.arc(0, cy, r, 0, 6.3); ctx.arc_negative(0, cy, r - 6, 6.3, 0); ctx.set_source_rgb(0.80, 0.62, 0.40); ctx.fill()
    talk = expr in ("talk", "laugh", "shock")
    o = (0.45 + 0.55 * abs(math.sin(t * 15))) if expr == "talk" else (1.0 if expr in ("laugh", "shock") else 0.35)
    ellipse(ctx, 0, cy + 2, r - 6, (r - 6) * o); ctx.set_source_rgb(0.42, 0.08, 0.12); ctx.fill()
    if talk:
        ctx.save(); ellipse(ctx, 0, cy + 2, r - 6, (r - 6) * o); ctx.clip(); ellipse(ctx, 0, cy + 2 + (r - 6) * o, 10, 7)
        ctx.set_source_rgb(1, 0.5, 0.55); ctx.fill(); ctx.restore()
    # eyes on the ring
    st = eye_state(expr)
    for i, ex in enumerate((-16, 16)):
        eye(ctx, ex, cy - 32, 11, t, look, st, (0.15, 0.6, 0.6), i * 0.02 + 1.3)
    brows(ctx, (-16, 16), cy - 48, 16, expr, INK, 3.5)
    lit_group(ctx, (-0.5, -1), 0, 0.12, 0.16)
    pat = ctx.pop_group(); drop(ctx, pat, alpha, (5, 7), 0.18)
    ctx.restore()


# ================================================================ ยายกระเรียน (origami crane)
CR = (0.93, 0.55, 0.58)
def crane(ctx, x, y, s=1.5, t=0.0, flap=0.0, expr="happy", face=1, alpha=1.0, glow=0.0, rim=None, shadow_y=None, look=(0.4, 0)):
    """y = bottom of the body. flap -1..1 (wing tips up = 1)."""
    if shadow_y is not None: contact(ctx, x, shadow_y, 80 * s, 0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(face * s, s)
    ctx.push_group()
    edge = (0.48, 0.20, 0.26)
    def facet(pts, col):
        poly(ctx, pts); ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*edge); ctx.set_line_width(2); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    wy = -26 - 92 * flap; wx = -6 + 20 * flap
    facet([(-10, -26), (22, -26), (wx + 18, wy - 4)], shade(CR, 0.72))                     # far wing
    facet([(-46, -10), (-10, -30), (-96, -96)], tint(CR, 0.08))                            # tail
    facet([(-46, -10), (-10, -6), (-96, -96)], shade(CR, 0.85))
    facet([(-46, -6), (0, -34), (52, -6), (0, 0)], CR)                                     # body
    facet([(-46, -6), (0, 0), (52, -6), (0, 12)], shade(CR, 0.78))
    facet([(30, -12), (46, -8), (74, -104)], tint(CR, 0.12))                               # neck
    facet([(36, -10), (46, -8), (74, -104)], shade(CR, 0.88))
    facet([(64, -112), (82, -116), (104, -94), (76, -96)], CR)                             # head + beak
    bo = 6 * abs(math.sin(t * 15)) if expr == "talk" else 0
    facet([(76, -96), (104, -94), (100, -86 + bo)], shade(CR, 0.7))
    # washi dots
    for (dx, dy) in ((-60, -60), (-40, -40), (-74, -78), (10, -18), (-20, -16), (30, -20)):
        ctx.arc(dx, dy, 2.2, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    # near wing with the old crease
    nw = [(-30, -20), (26, -22), (wx + 6, wy - 10)]
    facet(nw, tint(CR, 0.22))
    mid = ((nw[0][0] + nw[1][0]) / 2, (nw[0][1] + nw[1][1]) / 2)
    crease = [mid, (lerp(mid[0], nw[2][0], 0.35) + 7, lerp(mid[1], nw[2][1], 0.35)), (lerp(mid[0], nw[2][0], 0.6) - 6, lerp(mid[1], nw[2][1], 0.6)),
              (lerp(mid[0], nw[2][0], 0.85) + 4, lerp(mid[1], nw[2][1], 0.85))]
    ctx.move_to(*crease[0])
    for q in crease[1:]: ctx.line_to(*q)
    ctx.set_source_rgba(0.45, 0.15, 0.2, 0.8); ctx.set_line_width(2.5); ctx.stroke_preserve()
    if glow > 0:
        ctx.set_source_rgba(1, 0.85, 0.35, glow); ctx.set_line_width(5 + 5 * glow); ctx.stroke()
    ctx.new_path()
    # face: big eye + granny glasses
    st = eye_state(expr)
    eye(ctx, 80, -104, 7.5, t, look, st, IRIS_BROWN, 0.7)
    ctx.arc(80, -104, 11, 0, 6.3); ctx.set_source_rgb(0.55, 0.42, 0.2); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(69, -104); ctx.line_to(62, -108); ctx.stroke()
    blush(ctx, 74, -95, 6, 0.5)
    lit_group(ctx, (-0.5, -1), 0, 0.16, 0.2, rim)
    pat = ctx.pop_group(); drop(ctx, pat, alpha, (5, 8), 0.2)
    if glow > 0:
        ctx.set_source(radial(ctx, wx, wy * 0.6, 110, [(0, (1, 0.85, 0.4), 0.35 * glow), (1, (1, 0.85, 0.4), 0)]))
        ctx.arc(wx, wy * 0.6, 110, 0, 6.3); ctx.fill()
    ctx.restore()


# ================================================================ Pab as a paper airplane
def plane(ctx, x, y, rot=0.0, s=1.0, t=0.0, expr="happy", wet=0.0, alpha=1.0, rider=None, belt=False, rim=None, carry=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if carry:
        ctx.move_to(-20, 10); ctx.line_to(-30, 70); ctx.move_to(40, 10); ctx.line_to(30, 70)
        ctx.set_source_rgba(0.75, 0.9, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
        art(ctx, 0, 120, 0.26, 0.06 + wob(t, 1.5, 0.08), t, flutter=0.6)
    ctx.push_group()
    sag = 14 * wet
    far = [(120, -2), (-80, -6), (-62, -66 + sag)]
    near = [(120, 0), (-96, -40 + sag * 1.6), (-78, -4)]
    keel = [(120, 0), (-78, -4), (-66, 30)]
    def face_paper(pts, col):
        poly(ctx, pts); ctx.set_source_rgb(*col); ctx.fill()
        ctx.save(); poly(ctx, pts); ctx.clip()
        for yy in range(-80, 40, 12):
            ctx.move_to(-110, yy); ctx.line_to(130, yy + 8); ctx.set_source_rgba(*RULE, 0.5); ctx.set_line_width(1.4); ctx.stroke()
        ctx.move_to(-40, -80); ctx.line_to(-52, 40); ctx.set_source_rgba(*MARGIN, 0.6); ctx.set_line_width(1.8); ctx.stroke()
        ctx.restore()
        poly(ctx, pts); ctx.set_source_rgb(*OUTL); ctx.set_line_width(3); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    face_paper(far, PAPER_SH); face_paper(keel, shade(PAPER, 0.9)); face_paper(near, PAPER)
    ctx.move_to(120, 0); ctx.line_to(-80, -4); ctx.set_source_rgba(0.3, 0.3, 0.45, 0.6); ctx.set_line_width(1.6); ctx.stroke()
    star(ctx, -30, -22 + sag * 0.6, 9, INKBLUE, 0.9, 0.3)
    if belt:
        poly(ctx, [(-14, -40 + sag), (4, -38 + sag), (10, 28), (-8, 26)]); ctx.set_source_rgba(0.75, 0.9, 1, 0.65); ctx.fill()
    st = eye_state(expr)
    for i, ex in enumerate((62, 86)):
        eye(ctx, ex, 8, 8.5, t, (0.6, 0.1), st, IRIS_BLUE, i * 0.01, PAPER)
    brows(ctx, (62, 86), -4, 10, expr, INK, 2.6)
    mouth(ctx, 82, 20, {"open": "happy"}.get(expr, expr), t, 0.55)
    blush(ctx, 98, 16, 6, 0.5)
    lit_group(ctx, (-0.4, -1), wet, 0.18, 0.22, rim)
    pat = ctx.pop_group(); drop(ctx, pat, alpha, (6, 12), 0.22)
    if rider: rider(ctx)
    ctx.restore()


# ================================================================ น้องมิว (Mew) — big, in the background
HAIR = (0.17, 0.12, 0.13)
SKIN = (1.0, 0.83, 0.70)
def mew(ctx, x, y, s=1.0, state="sleep", t=0.0, expr="happy", look=(-0.4, 0.1), light=(0.6, -0.8), tape_hair=None):
    """y = centre of the head. state: sleep (head on folded arms) | awake."""
    R = 170
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    breathe = 1 + 0.012 * math.sin(t * 1.6) if state == "sleep" else 1
    ctx.push_group()
    # pyjama arms / body
    pj, pj2 = (0.62, 0.78, 0.98), (0.98, 0.85, 0.35)
    if state == "sleep":
        rrect(ctx, -330, R * 0.55, 560, 150, 75); ctx.set_source_rgb(*pj); ctx.fill()
        for k in range(9):
            star(ctx, -300 + k * 62, R * 0.55 + 40 + (k % 2) * 50, 9, pj2, 0.9, k)
        ellipse(ctx, 230, R * 0.95, 80, 60); ctx.set_source_rgb(*SKIN); ctx.fill()                      # hand
        ctx.scale(1, breathe)
    else:
        rrect(ctx, -230, R * 0.75, 460, 600, 160); ctx.set_source_rgb(*pj); ctx.fill()
        for k in range(10):
            star(ctx, -190 + (k % 5) * 90, R + 60 + (k // 5) * 110, 10, pj2, 0.9, k)
        ellipse(ctx, 0, R * 0.95, 60, 28); ctx.set_source_rgb(*shade(SKIN, 0.85)); ctx.fill()             # neck
    tilt = 0.32 if state == "sleep" else wob(t, 0.3, 0.04)
    ctx.rotate(tilt)
    # back hair
    ellipse(ctx, 0, -10, R * 1.12, R * 1.05); ctx.set_source_rgb(*HAIR); ctx.fill()
    rrect(ctx, -R * 1.12, -10, R * 2.24, R * 0.95, 60); ctx.fill()
    # face
    g = cairo.RadialGradient(light[0] * R * 0.5, light[1] * R * 0.5, R * 0.1, 0, 0, R * 1.05)
    g.add_color_stop_rgb(0, *tint(SKIN, 0.25)); g.add_color_stop_rgb(0.7, *SKIN); g.add_color_stop_rgb(1, *shade(SKIN, 0.78))
    ellipse(ctx, 0, 10, R * 0.95, R * 0.9); ctx.set_source(g); ctx.fill()
    ellipse(ctx, -R * 0.93, 20, 28, 38); ctx.set_source_rgb(*shade(SKIN, 0.9)); ctx.fill()                    # ear
    # bangs
    ctx.move_to(-R * 1.05, 10)
    ctx.curve_to(-R * 1.1, -R * 1.25, R * 1.1, -R * 1.25, R * 1.05, 10)
    for i in range(7):
        x0 = R * 1.0 - i * R * 0.29
        ctx.curve_to(x0 - 10, -R * 0.35, x0 - R * 0.2, -R * 0.42, x0 - R * 0.29, -R * 0.28 - (i % 2) * 18)
    ctx.close_path()
    g = cairo.LinearGradient(-R, -R, R * 0.5, 0); g.add_color_stop_rgb(0, *tint(HAIR, 0.18)); g.add_color_stop_rgb(1, *HAIR)
    ctx.set_source(g); ctx.fill()
    ctx.arc(-R * 0.25, -R * 0.62, R * 0.6, math.pi * 1.15, math.pi * 1.55); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(16); ctx.stroke()
    star(ctx, R * 0.62, -R * 0.62, 26, (1, 0.82, 0.25), 1.0, 0.2)                                       # hair clip
    if tape_hair: tape_hair(ctx)
    # face features
    ey = R * 0.05
    if state == "sleep":
        for ex in (-R * 0.36, R * 0.36):
            eye(ctx, ex, ey, 30, t, look, "closed")
            for k in range(3):
                ctx.move_to(ex - 22 + k * 10, ey + 12); ctx.line_to(ex - 26 + k * 10, ey + 24); ctx.set_source_rgb(*INK); ctx.set_line_width(3.5); ctx.stroke()
        mouth(ctx, 0, R * 0.45, "talk" if expr == "talk" else "sleep", t, 1.4)
    else:
        st = eye_state(expr)
        for i, ex in enumerate((-R * 0.36, R * 0.36)):
            eye(ctx, ex, ey, 36, t, look, st, IRIS_BROWN, i * 0.02 + 0.5, SKIN)
        brows(ctx, (-R * 0.36, R * 0.36), ey - 58, 50, expr, HAIR, 7)
        mouth(ctx, 0, R * 0.45, {"open": "happy"}.get(expr, expr), t, 1.7)
    ellipse(ctx, 0, R * 0.25, 10, 7); ctx.set_source_rgb(*shade(SKIN, 0.82)); ctx.fill()
    blush(ctx, -R * 0.55, R * 0.32, 38, 0.5); blush(ctx, R * 0.55, R * 0.32, 38, 0.5)
    ctx.set_operator(cairo.OPERATOR_ATOP)
    g = cairo.LinearGradient(light[0] * R * 1.6, light[1] * R * 1.6, -light[0] * R * 1.6, -light[1] * R * 1.6)
    g.add_color_stop_rgba(0, 1, 0.9, 0.7, 0.18); g.add_color_stop_rgba(0.55, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0.1, 0.1, 0.35, 0.3)
    ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
    pat = ctx.pop_group(); ctx.set_source(pat); ctx.paint()
    ctx.restore()


# ================================================================ the contest drawing "บ้านของเรา"
_art = {}
def art_surf(extra):
    k = round(extra, 2)
    if k in _art: return _art[k]
    Wd, Hd = 520, 400
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd); c = cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    rrect(c, 4, 4, Wd - 8, Hd - 8, 6); c.set_source_rgb(0.995, 0.99, 0.97); c.fill()
    def cray(pts, col, w=9, a=0.85):
        for k2, (dx, dy) in enumerate(((0, 0), (1.5, -1.2), (-1, 1.3))):
            c.move_to(pts[0][0] + dx, pts[0][1] + dy)
            for q in pts[1:]: c.line_to(q[0] + dx, q[1] + dy)
            c.set_source_rgba(*col, a * (1 - k2 * 0.3)); c.set_line_width(w - k2 * 2); c.stroke()
    def blob(path, col, a=0.75):
        path(); c.set_source_rgba(*col, a); c.fill()
    blob(lambda: c.rectangle(10, 10, Wd - 20, 130), (0.55, 0.78, 1.0), 0.45)
    blob(lambda: (c.new_path(), c.arc(70, 70, 40, 0, 6.3)), (1, 0.8, 0.15), 0.9)
    for k2 in range(8):
        a = k2 * math.pi / 4; cray([(70 + math.cos(a) * 52, 70 + math.sin(a) * 52), (70 + math.cos(a) * 72, 70 + math.sin(a) * 72)], (1, 0.7, 0.1), 6)
    blob(lambda: c.rectangle(10, 300, Wd - 20, 90), (0.45, 0.8, 0.4), 0.6)
    blob(lambda: c.rectangle(170, 170, 180, 140), (1, 0.85, 0.6), 0.9)
    cray([(170, 170), (350, 170), (350, 310), (170, 310), (170, 170)], (0.55, 0.3, 0.15), 6)
    blob(lambda: poly(c, [(150, 175), (260, 95), (370, 175)]), (0.9, 0.25, 0.25), 0.9)
    blob(lambda: c.rectangle(240, 240, 40, 70), (0.55, 0.3, 0.15), 0.9)
    blob(lambda: c.rectangle(190, 200, 40, 36), (0.5, 0.75, 1), 0.9)
    blob(lambda: c.rectangle(295, 200, 40, 36), (0.5, 0.75, 1), 0.9)
    for fx, fh, col in ((400, 1.0, (0.85, 0.3, 0.55)), (450, 0.7, (0.95, 0.5, 0.1))):    # mom + Mew
        cray([(fx, 240 - 60 * fh)], col)
        c.arc(fx, 230 - 70 * fh, 16 * (0.7 + fh * 0.3), 0, 6.3); c.set_source_rgba(*col, 0.85); c.set_line_width(6); c.stroke()
        cray([(fx, 246 - 70 * fh + 16), (fx, 300 - 10 * (1 - fh))], col, 6)
        cray([(fx - 18, 300), (fx, 300 - 10 * (1 - fh) - 2), (fx + 18, 300)], col, 6)
        cray([(fx - 22, 260 - 40 * fh), (fx + 22, 260 - 40 * fh)], col, 6)
    c.arc(425, 150, 12, 0, 6.3); c.set_source_rgba(1, 0.3, 0.4, 0.9); c.fill()
    if extra > 0:                                                    # Mew adds Pab (plane) and the crane in the sky
        c.save(); c.rectangle(0, 0, Wd * extra, Hd); c.clip()
        cray([(300, 60), (400, 40), (340, 80), (300, 60)], (0.2, 0.36, 0.8), 6)
        cray([(330, 52), (350, 70)], (0.2, 0.36, 0.8), 4)
        c.arc(385, 48, 4, 0, 6.3); c.set_source_rgb(0.1, 0.1, 0.2); c.fill()
        cray([(140, 110), (170, 70), (200, 100), (240, 60), (230, 105), (190, 115), (140, 110)], (0.93, 0.45, 0.5), 6)
        c.arc(236, 66, 3.5, 0, 6.3); c.set_source_rgb(0.1, 0.1, 0.2); c.fill()
        cray([(470, 100), (490, 140)], (0.75, 0.88, 1), 14, 0.6)                     # a little strip of tape
        c.restore()
    t_s = text_surf("บ้านของเรา", 46, (230, 90, 40), (255, 255, 255), 0)
    c.set_source_surface(t_s, Wd / 2 - t_s.get_width() / 2 + 60, 318); c.paint_with_alpha(0.9)
    rrect(c, 4, 4, Wd - 8, Hd - 8, 6); c.set_source_rgba(0.6, 0.55, 0.5, 0.6); c.set_line_width(3); c.stroke()
    _art[k] = s
    return s


def art(ctx, x, y, sc, rot, t, flutter=0.0, extra=0.0, flat=0.0, alpha=1.0):
    s = art_surf(extra)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    sy = 1 - flat * 0.72
    if flutter: sy *= 1 - 0.25 * abs(math.sin(t * 9)) * flutter; ctx.transform(cairo.Matrix(1, 0, 0.25 * math.sin(t * 7) * flutter, 1, 0, 0))
    ctx.scale(sc, sc * sy)
    ctx.save(); ctx.translate(8, 12); ctx.rectangle(-260, -200, 520, 400); ctx.set_source_rgba(0.05, 0.03, 0.1, 0.25 * alpha); ctx.fill(); ctx.restore()
    ctx.set_source_surface(s, -260, -200); ctx.paint_with_alpha(alpha)
    ctx.restore()


# ================================================================ props
def pencil_cup(ctx, x, top, w=110):
    for k, (dx, hgt, col) in enumerate(((-26, 100, (0.98, 0.75, 0.2)), (0, 130, (0.3, 0.6, 0.95)), (24, 90, (0.95, 0.4, 0.45)))):
        ctx.save(); ctx.translate(x + dx, top + 10); ctx.rotate((k - 1) * 0.12)
        ctx.rectangle(-8, -hgt, 16, hgt); ctx.set_source_rgb(*col); ctx.fill()
        poly(ctx, [(-8, -hgt), (8, -hgt), (0, -hgt - 18)]); ctx.set_source_rgb(0.95, 0.82, 0.62); ctx.fill()
        poly(ctx, [(-3, -hgt - 11), (3, -hgt - 11), (0, -hgt - 18)]); ctx.set_source_rgb(0.2, 0.2, 0.25); ctx.fill()
        ctx.restore()
    hgt = G - top
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0)
    g.add_color_stop_rgb(0, 0.45, 0.32, 0.55); g.add_color_stop_rgb(0.3, 0.72, 0.55, 0.85); g.add_color_stop_rgb(1, 0.35, 0.25, 0.45)
    ctx.rectangle(x - w / 2, top, w, hgt); ctx.set_source(g); ctx.fill()
    ellipse(ctx, x, G, w / 2, 10); ctx.set_source(g); ctx.fill()
    ellipse(ctx, x, top, w / 2, 11); ctx.set_source_rgb(0.3, 0.2, 0.36); ctx.fill_preserve(); ctx.set_source_rgb(0.85, 0.72, 0.95); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(x - w / 2 + 12, top + 20, 10, hgt - 30); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()


def eraser(ctx, x, w=130, h=58):
    contact(ctx, x, G, w * 0.7, 0.3)
    rrect(ctx, x - w / 2, G - h, w, h, 10)
    g = cairo.LinearGradient(0, G - h, 0, G); g.add_color_stop_rgb(0, 1, 0.72, 0.78); g.add_color_stop_rgb(1, 0.85, 0.48, 0.58)
    ctx.set_source(g); ctx.fill()
    rrect(ctx, x - w / 2 + 34, G - h - 1, w - 34, h + 2, 4); ctx.set_source_rgb(0.25, 0.45, 0.85); ctx.fill()
    text(ctx, "ERASE", x + 16, G - h / 2, 20, 1, 0, 1, (255, 255, 255), (40, 70, 160), 0)


def fan(ctx, x, t, spin=0.0):
    contact(ctx, x, G, 70, 0.3)
    rrect(ctx, x - 50, G - 22, 100, 22, 8); ctx.set_source_rgb(0.92, 0.92, 0.95); ctx.fill()
    ctx.rectangle(x - 7, G - 120, 14, 100); ctx.set_source_rgb(0.85, 0.85, 0.9); ctx.fill()
    cx, cy = x, G - 160
    ctx.arc(cx, cy, 72, 0, 6.3); ctx.set_source_rgba(0.55, 0.8, 0.9, 0.35); ctx.fill()
    ang = t * 30 * spin
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(a); ellipse(ctx, 34, 0, 34, 15)
        ctx.set_source_rgba(0.3, 0.7, 0.85, 0.9 - 0.6 * min(1, spin)); ctx.fill(); ctx.restore()
    if spin > 0.3:
        ctx.arc(cx, cy, 60, 0, 6.3); ctx.set_source_rgba(0.3, 0.7, 0.85, 0.3 * spin); ctx.fill()
    for r in range(20, 76, 11):
        ctx.arc(cx, cy, r, 0, 6.3); ctx.set_source_rgba(0.95, 0.95, 1, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.arc(cx, cy, 12, 0, 6.3); ctx.set_source_rgb(0.95, 0.4, 0.4); ctx.fill()


def bin_(ctx, x, top, wob_a=0.0, front=False):
    w0, w1 = 150, 120
    ctx.save(); ctx.translate(x, G); ctx.rotate(wob_a); ctx.translate(-x, -G)
    if not front:
        contact(ctx, x, G, 95, 0.3)
        poly(ctx, [(x - w0 / 2, top), (x + w0 / 2, top), (x + w1 / 2, G), (x - w1 / 2, G)]); ctx.set_source_rgb(0.25, 0.3, 0.38); ctx.fill()
        ellipse(ctx, x, top, w0 / 2, 14); ctx.set_source_rgb(0.12, 0.14, 0.2); ctx.fill()
        for k, (dx, dy, col) in enumerate(((-30, 6, (0.95, 0.93, 0.85)), (20, 4, (0.9, 0.85, 0.6)))):
            ctx.arc(x + dx, top + dy, 22, math.pi, 0); ctx.set_source_rgb(*col); ctx.fill()
    else:
        pts = [(x - w0 / 2, top), (x + w0 / 2, top), (x + w1 / 2, G), (x - w1 / 2, G)]
        ctx.save(); poly(ctx, pts); ctx.clip()
        g = cairo.LinearGradient(x - w0 / 2, 0, x + w0 / 2, 0); g.add_color_stop_rgb(0, 0.3, 0.55, 0.62); g.add_color_stop_rgb(0.35, 0.5, 0.78, 0.85); g.add_color_stop_rgb(1, 0.22, 0.42, 0.5)
        ctx.rectangle(x - w0, top, 2 * w0, G - top + 14); ctx.set_source(g); ctx.fill()
        for k in range(-8, 9):
            ctx.move_to(x + k * 14 - 60, top); ctx.line_to(x + k * 14 + 60, G); ctx.move_to(x + k * 14 + 60, top); ctx.line_to(x + k * 14 - 60, G)
        ctx.set_source_rgba(0.12, 0.25, 0.3, 0.6); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()
        ctx.new_path(); ctx.save(); ctx.translate(x, top); ctx.scale(w0 / 2, 14); ctx.arc(0, 0, 1, 0, math.pi); ctx.restore()
        ctx.set_source_rgb(0.65, 0.88, 0.92); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def name_card(ctx, x, y, name, role, u, col):
    if u <= 0.01: return
    sc = back_out(clamp(u))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate(-0.04)
    rrect(ctx, -150, -46, 300, 92, 18); ctx.set_source_rgba(1, 0.99, 0.95, 0.96); ctx.fill_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    text(ctx, name, x, y - 14, 34, sc, -0.04, 1, tuple(int(c * 255) for c in col), (255, 255, 255), 0)
    text(ctx, role, x, y + 22, 20, sc, -0.04, 1, (90, 90, 110), (255, 255, 255), 0)


def sparkles(ctx, x, y, t, n=8, r=90, col=(1, 0.9, 0.4), seed=0):
    for k in range(n):
        rr = rnd("sp", seed, k); ph = (t * (0.8 + rr.random()) + rr.random()) % 1
        a = rr.random() * 6.3; d = r * (0.4 + 0.6 * ph)
        star(ctx, x + math.cos(a) * d, y + math.sin(a) * d - ph * 30, 9 * math.sin(ph * math.pi) + 1, col, 0.95, ph * 3)


def rain(ctx, t, dens=1.0, area=(X0, Y0, X1, Y1), speed=1500, slant=0.25, a=0.35):
    n = int(140 * dens)
    x0, y0, x1, y1 = area
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(2.2)
    for i in range(n):
        r = rnd("rain", i); L = 30 + r.random() * 40
        x = x0 + ((r.random() * (x1 - x0) + t * speed * slant) % (x1 - x0))
        y = y0 + ((r.random() * (y1 - y0) + t * speed * (0.8 + r.random() * 0.4)) % (y1 - y0))
        ctx.move_to(x, y); ctx.line_to(x - L * slant, y - L)
        ctx.set_source_rgba(0.75, 0.85, 1, a * (0.5 + r.random() * 0.5)); ctx.stroke()


def bolt(ctx, x, y, t, seed):
    r = rnd("bolt", seed); pts = [(x, y)]
    for k in range(9): pts.append((pts[-1][0] + (r.random() - 0.5) * 70, pts[-1][1] + 40 + r.random() * 30))
    for w, a in ((14, 0.25), (5, 0.9)):
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        ctx.set_source_rgba(0.9, 0.95, 1, a); ctx.set_line_width(w); ctx.stroke()


def flash(ctx, t, times, col=(0.85, 0.9, 1), a=0.6):
    v = max([math.exp(-(t - tt) * 9) for tt in times if t >= tt] + [0])
    if v > 0.01:
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(*col, a * v); ctx.fill()
    return v


def speed_lines(ctx, t, cx, cy, n=18, a=0.5, horiz=True):
    for k in range(n):
        r = rnd("spd", k); y = cy + (r.random() - 0.5) * 1100
        x = X1 - ((t * 2600 + r.random() * 2000) % (X1 - X0 + 600))
        L = 120 + r.random() * 200
        ctx.move_to(x, y); ctx.line_to(x + L, y); ctx.set_source_rgba(1, 1, 1, a * r.random()); ctx.set_line_width(3); ctx.stroke()


def wind_lines(ctx, t, x0, y0, x1, y1, n=10, a=0.6):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        r = rnd("wind", k); ph = (t * 1.6 + r.random()) % 1
        x = lerp(x0, x1, ph); y = lerp(y0, y1, r.random())
        ctx.move_to(x, y); ctx.curve_to(x + 40, y - 14, x + 80, y + 14, x + 130, y)
        ctx.set_source_rgba(1, 1, 1, a * math.sin(ph * math.pi)); ctx.set_line_width(4); ctx.stroke()


# ================================================================ baked, depth-of-field backgrounds (designer skill)
BS = 1.5
_bake = {}
def bake(key, fn, blur=0.0):
    if key not in _bake:
        w, h = X1 - X0, Y1 - Y0
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * BS), int(h * BS)); c = cairo.Context(s)
        c.scale(BS, BS); c.translate(-X0, -Y0); fn(c)
        if blur:
            s.flush(); st = s.get_stride(); a = np.ndarray((s.get_height(), st // 4, 4), np.uint8, s.get_data()).copy()
            im = Image.fromarray(a, "RGBA").filter(ImageFilter.GaussianBlur(blur * BS))
            arr = np.array(im, dtype=np.uint8, copy=True)
            s = cairo.ImageSurface.create_for_data(memoryview(arr), cairo.FORMAT_ARGB32, arr.shape[1], arr.shape[0], st)
            V._KEEP.append(arr)
        _bake[key] = s
    return _bake[key]


def paint(ctx, key, fn, blur=0.0, dx=0.0, dy=0.0, alpha=1.0):
    s = bake(key, fn, blur)
    ctx.save(); ctx.translate(X0 + dx, Y0 + dy); ctx.scale(1 / BS, 1 / BS); ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint_with_alpha(alpha); ctx.restore()


def fill_all(c, col):
    if isinstance(col, tuple): c.set_source_rgb(*col)
    else: c.set_source(col)
    c.rectangle(X0, Y0, X1 - X0, Y1 - Y0); c.fill()


def vgrad(c, y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, col in stops: g.add_color_stop_rgb(o, *col)
    return g


def books(c, x0, x1, base, hmin, hmax, seed, sat=1.0):
    r = rnd("books", seed); x = x0
    cols = [hexc(h) for h in ("e76f51", "2a9d8f", "e9c46a", "264653", "f4a261", "8ab17d", "b5838d", "6d597a", "457b9d")]
    while x < x1:
        w = 22 + r.random() * 26; h = hmin + r.random() * (hmax - hmin); col = cols[int(r.random() * len(cols))]
        lean = 0.0 if r.random() > 0.12 else 0.12
        c.save(); c.translate(x, base); c.rotate(lean)
        g = cairo.LinearGradient(0, 0, w, 0); g.add_color_stop_rgb(0, *shade(col, 0.75)); g.add_color_stop_rgb(0.4, *tint(col, 0.1)); g.add_color_stop_rgb(1, *shade(col, 0.6))
        c.rectangle(0, -h, w, h); c.set_source(g); c.fill()
        for yy in (h * 0.15, h * 0.8):
            c.rectangle(0, -yy, w, 4); c.set_source_rgba(1, 0.9, 0.6, 0.6); c.fill()
        c.restore(); x += w + 2 + lean * 30


def room_far(morning):
    def fn(c):
        if morning: fill_all(c, vgrad(c, Y0, 900, [(0, hexc("ffe9c9")), (1, hexc("f6c9a3"))]))
        else: fill_all(c, vgrad(c, Y0, 900, [(0, hexc("1c2142")), (1, hexc("2d2d52"))]))
        # window (left)
        wx0, wy0, wx1, wy1 = -40, 90, 300, 600
        if morning:
            g = vgrad(c, wy0, wy1, [(0, hexc("7ec8ff")), (1, hexc("fff1c4"))])
        else:
            g = vgrad(c, wy0, wy1, [(0, hexc("0b1030")), (1, hexc("2a3566"))])
        c.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); c.set_source(g); c.fill()
        if morning:
            c.set_source(radial(c, 60, 200, 240, [(0, (1, 1, 0.9), 0.95), (1, (1, 1, 0.9), 0)])); c.arc(60, 200, 240, 0, 6.3); c.fill()
            for k in range(6):
                ellipse(c, -20 + k * 70, wy1 - 40 + (k % 2) * 20, 60, 40); c.set_source_rgba(0.45, 0.72, 0.4, 0.9); c.fill()
        else:
            c.set_source(radial(c, 210, 200, 120, [(0, (1, 1, 0.85), 0.5), (1, (1, 1, 0.85), 0)])); c.arc(210, 200, 120, 0, 6.3); c.fill()
            c.arc(210, 200, 34, 0, 6.3); c.set_source_rgb(1, 0.97, 0.85); c.fill()
            for k in range(14):
                r = rnd("city", k); bx = wx0 + r.random() * (wx1 - wx0); by = wy1 - 30 - r.random() * 160
                c.set_source(radial(c, bx, by, 14, [(0, (1, 0.85, 0.5), 0.7), (1, (1, 0.85, 0.5), 0)])); c.arc(bx, by, 14, 0, 6.3); c.fill()
        wood = hexc("c08552") if morning else hexc("6b4a3a")
        for (x, y, w, h) in ((wx0 - 16, wy0 - 16, wx1 - wx0 + 32, 20), (wx0 - 16, wy1 - 4, wx1 - wx0 + 32, 22),
                             (wx0 - 16, wy0 - 16, 20, wy1 - wy0 + 30), (wx1 - 4, wy0 - 16, 20, wy1 - wy0 + 30), ((wx0 + wx1) / 2 - 7, wy0, 14, wy1 - wy0)):
            c.rectangle(x, y, w, h); c.set_source_rgb(*wood); c.fill()
        # curtain
        cur = hexc("f4a6a6") if morning else hexc("7a4d6e")
        for k in range(5):
            c.rectangle(wx1 + 16 + k * 22, wy0 - 40, 24, wy1 - wy0 + 120); c.set_source_rgb(*(shade(cur, 0.85) if k % 2 else cur)); c.fill()
        # hanging paper-plane mobile (foreshadowing)
        for k, (mx, my) in enumerate(((330, 190), (420, 250), (380, 320))):
            c.move_to(mx, Y0); c.line_to(mx, my - 10); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(2); c.stroke()
            poly(c, [(mx - 40, my), (mx + 40, my - 8), (mx - 30, my + 16)]); c.set_source_rgb(*(tint(hexc("ffd6a5"), 0.2) if k % 2 else (0.95, 0.95, 0.98))); c.fill()
        # bookshelf (right)
        sx0, sx1 = 470, 960
        c.rectangle(sx0, 120, sx1 - sx0, 700); c.set_source_rgb(*(hexc("a86f4c") if morning else hexc("3e2c2a"))); c.fill()
        for k, by in enumerate((300, 480, 660)):
            books(c, sx0 + 18, sx1 - 18, by, 100, 160, k + (10 if morning else 0))
            c.rectangle(sx0, by, sx1 - sx0, 18); c.set_source_rgb(*(hexc("c8895f") if morning else hexc("5a3f37"))); c.fill()
        # cork board with Mew's drawings
        c.rectangle(-200, 650, 230, 190); c.set_source_rgb(*hexc("c89f6d")); c.fill()
        for k, col in enumerate(("ffadad", "caffbf", "a0c4ff")):
            c.save(); c.translate(-170 + k * 70, 690 + (k % 2) * 40); c.rotate((k - 1) * 0.1)
            c.rectangle(0, 0, 60, 70); c.set_source_rgb(*hexc(col)); c.fill(); c.restore()
        # desk lamp
        lx, ly = 600, 560
        c.move_to(700, 880); c.line_to(660, 700); c.line_to(lx + 20, ly + 20); c.set_source_rgb(0.25, 0.55, 0.55); c.set_line_width(14); c.stroke()
        poly(c, [(lx - 60, ly + 40), (lx + 50, ly - 20), (lx + 80, ly + 10), (lx - 20, ly + 80)]); c.set_source_rgb(0.3, 0.65, 0.62); c.fill()
        if not morning:
            c.set_source(radial(c, lx, ly + 70, 260, [(0, (1, 0.85, 0.5), 0.55), (1, (1, 0.85, 0.5), 0)])); c.arc(lx, ly + 70, 260, 0, 6.3); c.fill()
    return fn


def desk(morning, dark=False):
    def fn(c):
        top = 830
        base = hexc("d9a46c") if morning else hexc("8a5a3c")
        c.rectangle(X0, top, X1 - X0, Y1 - top)
        c.set_source(vgrad(c, top, 1400, [(0, tint(base, 0.15)), (0.08, base), (1, shade(base, 0.55))])); c.fill()
        c.rectangle(X0, top, X1 - X0, 6); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
        for k in range(26):
            r = rnd("grain", k); y = top + 20 + r.random() * 560; amp = 3 + r.random() * 8
            c.move_to(X0, y)
            for x in range(X0, X1 + 1, 40): c.line_to(x, y + math.sin(x * 0.01 + k) * amp)
            c.set_source_rgba(*shade(base, 0.7), 0.35); c.set_line_width(1.5 + r.random() * 2); c.stroke()
        if morning:
            for k in range(3):
                poly(c, [(-200 + k * 160, top - 300), (-80 + k * 160, top - 300), (300 + k * 200, 1500), (120 + k * 200, 1500)])
                c.set_source_rgba(1, 0.95, 0.75, 0.13); c.fill()
        else:
            c.set_source(radial(c, 380, 930, 520, [(0, (1, 0.8, 0.5), 0.35), (1, (1, 0.8, 0.5), 0)])); c.arc(380, 930, 520, 0, 6.3); c.fill()
    return fn


def shelf_far(c):
    fill_all(c, vgrad(c, Y0, 900, [(0, hexc("2a1f2e")), (1, hexc("4a3238"))]))
    books(c, X0, X1, 880, 260, 420, 77)
    c.set_source(radial(c, 560, 300, 400, [(0, (0.7, 0.8, 1), 0.35), (1, (0.7, 0.8, 1), 0)])); c.arc(560, 300, 400, 0, 6.3); c.fill()
    for k in range(10):
        r = rnd("bok", k); bx, by = X0 + r.random() * (X1 - X0), 100 + r.random() * 600
        c.set_source(radial(c, bx, by, 30, [(0, (1, 0.85, 0.6), 0.4), (1, (1, 0.85, 0.6), 0)])); c.arc(bx, by, 30, 0, 6.3); c.fill()


def shelf_near(c):
    c.rectangle(X0, G, X1 - X0, 40); c.set_source(vgrad(c, G, G + 40, [(0, hexc("b07a52")), (1, hexc("8a5a3c"))])); c.fill()
    c.rectangle(X0, G + 40, X1 - X0, 60); c.set_source_rgb(*hexc("5e3b28")); c.fill()
    c.rectangle(X0, G + 100, X1 - X0, Y1); c.set_source(vgrad(c, G + 100, 1500, [(0, hexc("1d1420")), (1, hexc("0d0a10"))])); c.fill()
    c.set_source(radial(c, 400, G + 10, 460, [(0, (1, 0.85, 0.55), 0.25), (1, (1, 0.85, 0.55), 0)])); c.rectangle(X0, G, X1 - X0, 40); c.fill()


WIN = (130, 170, 590, 800)
def storm_far(c):
    fill_all(c, vgrad(c, Y0, 900, [(0, hexc("1a1d3a")), (1, hexc("2b2a4d"))]))
    x0, y0, x1, y1 = WIN
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(vgrad(c, y0, y1, [(0, hexc("070a1c")), (1, hexc("232c55"))])); c.fill()
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    for k in range(5):
        ellipse(c, x0 + k * 120, y0 + 80 + (k % 2) * 40, 160, 60); c.set_source_rgba(0.2, 0.22, 0.38, 0.9); c.fill()
    for k in range(18):
        r = rnd("bld", k); bx = x0 - 20 + k * 30; bh = 80 + r.random() * 200
        c.rectangle(bx, y1 - bh, 28, bh); c.set_source_rgb(0.07, 0.08, 0.16); c.fill()
        for j in range(int(bh // 26)):
            if r.random() > 0.55:
                c.rectangle(bx + 6 + (j % 2) * 10, y1 - bh + 10 + j * 26, 7, 9); c.set_source_rgba(1, 0.82, 0.45, 0.85); c.fill()
    c.restore()
    c.rectangle(x1 + 30, y0 - 60, 360, 900); c.set_source_rgb(*hexc("3e2c2a")); c.fill()
    books(c, x1 + 40, X1, 500, 120, 170, 31); books(c, x1 + 40, X1, 760, 120, 170, 32)


def sky_far(c):
    fill_all(c, vgrad(c, Y0, Y1, [(0, hexc("05071a")), (0.5, hexc("1b2350")), (1, hexc("3a3466"))]))
    c.set_source(radial(c, 520, 220, 300, [(0, (0.9, 0.92, 1), 0.45), (1, (0.9, 0.92, 1), 0)])); c.arc(520, 220, 300, 0, 6.3); c.fill()
    c.arc(520, 220, 70, 0, 6.3); c.set_source_rgb(0.97, 0.96, 0.9); c.fill()
    for k in range(40):
        r = rnd("star", k); c.arc(X0 + r.random() * (X1 - X0), Y0 + r.random() * 700, 1.2 + r.random() * 1.6, 0, 6.3)
        c.set_source_rgba(1, 1, 1, 0.5 + r.random() * 0.5); c.fill()


CITY_W = 1440
def city_strip(c):
    for k in range(48):
        r = rnd("sky_bld", k); bx = X0 + k * 30; bh = 160 + r.random() * 380
        top = 1500 - bh
        c.rectangle(bx, top, 31, Y1 - top); c.set_source_rgb(0.05, 0.06, 0.13); c.fill()
        for j in range(int(bh // 30)):
            for i in range(2):
                if r.random() > 0.5:
                    c.rectangle(bx + 5 + i * 12, top + 10 + j * 30, 7, 10); c.set_source_rgba(1, 0.8, 0.45, 0.8); c.fill()
        if r.random() > 0.7:
            c.move_to(bx + 15, top); c.line_to(bx + 15, top - 60); c.set_source_rgb(0.05, 0.06, 0.13); c.set_line_width(4); c.stroke()


def clouds(seed, col, a):
    def fn(c):
        for k in range(14):
            r = rnd("cl", seed, k); cx = X0 + r.random() * (X1 - X0); cy = Y0 + 200 + r.random() * 1200
            for j in range(5):
                ellipse(c, cx + (j - 2) * 70, cy + math.sin(j) * 20, 110 + r.random() * 40, 50 + r.random() * 30)
                c.set_source_rgba(*col, a); c.fill()
    return fn


def sky_bg(ctx, t, scroll, moon=0.0):
    paint(ctx, "sky", sky_far)
    if moon > 0:
        ctx.set_source(radial(ctx, 520, 220, 520, [(0, (1, 0.9, 0.7), 0.5 * moon), (1, (1, 0.9, 0.7), 0)])); ctx.arc(520, 220, 520, 0, 6.3); ctx.fill()
    for key, seed, col, a, k, bl in (("cl1", 1, (0.25, 0.27, 0.45), 0.55, 0.25, 6), ("cl2", 2, (0.16, 0.17, 0.32), 0.7, 0.6, 3)):
        off = -(scroll * k) % (X1 - X0)
        paint(ctx, key, clouds(seed, col, a), bl, off); paint(ctx, key, clouds(seed, col, a), bl, off - (X1 - X0))
    off = -(scroll * 0.4) % CITY_W
    for d in (off - CITY_W, off, off + CITY_W):
        paint(ctx, "city", city_strip, 2.5, d)


# ================================================================ post (grade, vignette, grain)
_grain = []
def grain():
    if not _grain:
        for k in range(4):
            n = np.random.default_rng(k).standard_normal((OH // 2, OW // 2))
            a = np.zeros((OH // 2, OW // 2, 4), np.uint8)
            v = (np.abs(n) * 26).clip(0, 70).astype(np.uint8)
            a[..., 3] = v; a[..., :3] = np.where((n > 0)[..., None], v[..., None], 0)
            s = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, OW // 2, OH // 2); V._KEEP.append(a)
            _grain.append(s)
    return _grain


GRADE = {"hook": ((0.30, 0.38, 0.75), 0.30), "room": ((0.45, 0.45, 0.85), 0.22), "try": ((0.55, 0.5, 0.85), 0.18),
         "crane": ((0.6, 0.5, 0.8), 0.22), "storm": ((0.3, 0.4, 0.8), 0.3), "fold": ((0.5, 0.45, 0.9), 0.2),
         "flight": ((0.3, 0.4, 0.85), 0.3), "rescue": ((0.4, 0.45, 0.85), 0.25), "morning": ((1.0, 0.82, 0.55), 0.25),
         "outro": ((1.0, 0.85, 0.6), 0.22)}


def post(ctx, name, T):
    col, a = GRADE[name]
    ctx.save(); ctx.set_operator(cairo.OPERATOR_SOFT_LIGHT); ctx.set_source_rgba(*col, a); ctx.paint(); ctx.restore()
    ctx.set_source(radial(ctx, OW / 2, OH * 0.45, OH * 0.72, [(0.5, (0, 0, 0), 0), (1, (0.02, 0, 0.06), 0.5)])); ctx.paint()
    g = grain()[int(T * 24) % 4]
    ctx.save(); ctx.scale(2, 2); ctx.set_source_surface(g, 0, 0); ctx.paint_with_alpha(0.35); ctx.restore()


# ================================================================ notebook-page fold transition (director skill)
_nb = None
def notebook_page():
    global _nb
    if _nb is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); c = cairo.Context(s)
        c.set_source_rgb(*PAPER); c.paint()
        for y in range(160, OH, 54):
            c.move_to(0, y); c.line_to(OW, y); c.set_source_rgba(*RULE, 0.7); c.set_line_width(3); c.stroke()
        c.move_to(150, 0); c.line_to(150, OH); c.set_source_rgba(*MARGIN, 0.8); c.set_line_width(4); c.stroke()
        for y in range(120, OH, 260):
            c.arc(60, y, 22, 0, 6.3); c.set_source_rgb(0.3, 0.3, 0.4); c.fill()
        _nb = s
    return _nb


def page_fold(ctx, u):
    """u 0..1: a notebook page folds in from the bottom-left corner to cover the frame."""
    if u <= 0.001: return
    L = (OW + OH) * 1.08 * ease_out(clamp(u))
    def clip_poly(Lv):
        pts = [(0, 0), (OW, 0), (OW, OH), (0, OH)]
        f = lambda p: p[0] + (OH - p[1]) - Lv
        out = []
        for i in range(4):
            a, b = pts[i], pts[(i + 1) % 4]; fa, fb = f(a), f(b)
            if fa <= 0: out.append(a)
            if (fa < 0) != (fb < 0):
                k = fa / (fa - fb); out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
        return out
    P = clip_poly(L)
    if len(P) < 3: return
    ctx.save(); poly(ctx, P); ctx.clip(); ctx.set_source_surface(notebook_page(), 0, 0); ctx.paint(); ctx.restore()
    # curled flap along the crease
    Q = clip_poly(L + 110)
    ctx.save(); poly(ctx, Q); ctx.clip()
    g = cairo.LinearGradient(L / 2, OH - L / 2, (L + 110) / 2, OH - (L + 110) / 2)
    g.add_color_stop_rgba(0, 0.75, 0.75, 0.82, 1); g.add_color_stop_rgba(0.6, 1, 1, 0.97, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g); ctx.paint(); ctx.restore()


# ================================================================ scenes (director skill)
def sc_hook(ctx, t, S):
    A, Z = S["A"], S["Z"]
    rw = seg(t, A["h3"], A["h3"] + 0.25)                    # rewind
    tt = t if rw <= 0 else A["h3"] - (t - A["h3"]) * 2.5
    sky_bg(ctx, tt, tt * 300)
    rain(ctx, tt, 1.3)
    px, py = 380 + wob(tt, 0.6, 30), 520 + tt * 40
    rot = 0.55 + wob(tt, 1.3, 0.25)
    rider = lambda c: tape(c, -30, -34, 0.45, tt, "shock", 1, 0, 0, 1, (0.3, -0.3), legs=False, arms=1, shadow=False)
    plane(ctx, px, py, rot, 1.25, tt, "talk" if talking(S, t, "PAB") else "shock", 0.85, rider=rider, carry=True, rim=(0.7, 0.8, 1))
    v = flash(ctx, tt, [0.1, A["h2"] - 0.1, A["h2"] + 0.5])
    if v > 0.3: bolt(ctx, 150, -100, tt, int(tt))
    u = back_out(seg(t, 0.2, 0.55))
    if u > 0:
        text(ctx, "พับ", 360, 150, 110, u, -0.05, 1, (255, 255, 255), (40, 80, 190), 12)
        text(ctx, "นักบินกระดาษ", 360, 245, 64, u, -0.05, 1, (255, 214, 10), (40, 40, 80), 9)
    if rw > 0:
        ctx.save(); ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.set_source_rgba(0.5, 0.5, 0.5, 0.85 * rw)
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill(); ctx.restore()
        for y in range(Y0, Y1, 8):
            ctx.rectangle(X0, y, X1 - X0, 3); ctx.set_source_rgba(0, 0, 0, 0.18 * rw); ctx.fill()
        off = (t * 900) % 1400
        ctx.rectangle(X0, Y0 + off, X1 - X0, 30); ctx.set_source_rgba(1, 1, 1, 0.25 * rw); ctx.fill()
        text(ctx, "ย้อนกลับ", 400, 330, 56, 1, 0, rw, (255, 255, 255), (20, 20, 30), 8)
        for k in range(2):
            poly(ctx, [(250 - k * 34, 330), (284 - k * 34, 308), (284 - k * 34, 352)]); ctx.set_source_rgba(1, 1, 1, rw); ctx.fill()
    return 1.12, px - 30, py - 40, v * 0.5


def room_base(ctx, t, morning=False, dark=0.0, lights_on=0.0, mew_state=None, mew_expr="happy", mew_pos=(690, 610), mew_s=1.0,
              tape_hair=None, look=(-0.4, 0.1)):
    paint(ctx, "far_m" if morning else "far_n", room_far(morning), 5)
    if mew_state:
        mew(ctx, mew_pos[0], mew_pos[1], mew_s, mew_state, t, mew_expr, look, (-0.7, -0.6) if morning else (0.6, -0.8), tape_hair)
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(*((1, 0.95, 0.85) if morning else (0.2, 0.22, 0.45)), 0.12); ctx.fill()  # haze
    paint(ctx, "desk_m" if morning else "desk_n", desk(morning))
    if lights_on > 0:
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(1, 0.95, 0.8, 0.22 * lights_on); ctx.fill()
    if dark > 0:
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(0.02, 0.02, 0.06, dark); ctx.fill()


def sc_room(ctx, t, S):
    A, Z = S["A"], S["Z"]
    lights = 1 - seg(t, A["r2"] + 0.2, A["r2"] + 0.35)
    room_base(ctx, t, lights_on=lights, mew_state="sleep", mew_expr="talk" if talking(S, t, "MEW") else "sleep")
    pencil_cup(ctx, 70, 700)
    art(ctx, 545, 925, 0.42, -0.04, t, flat=1.0)
    # Pab: flat sheet -> stands up
    born = seg(t, A["r2"] + 0.8, A["r2"] + 1.3)
    if born < 1:
        ctx.save(); ctx.translate(300, 915); ctx.scale(1, 0.28 + 0.1 * born)
        rrect(ctx, -90, -60, 180, 120, 4); ctx.set_source_rgb(*PAPER); ctx.fill_preserve(); ctx.set_source_rgb(*OUTL); ctx.set_line_width(3); ctx.stroke()
        for y in range(-50, 60, 14):
            ctx.move_to(-90, y); ctx.line_to(90, y); ctx.set_source_rgba(*RULE, 0.6); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()
    if born > 0:
        expr = "talk" if talking(S, t, "PAB") else ("shock" if t < A["r3"] else "happy")
        pose = p_stand(t)
        if A["r3"] <= t < Z["r3"]: pose = blend(pose, dict(ra1=1.75, ra2=0.9, la1=-1.9, la2=-0.6), smooth(seg(t, A["r3"], A["r3"] + 0.3)))
        if t >= A["r8"]: pose = blend(pose, dict(ra1=1.8, ra2=1.1, torso=-0.08, head=-0.25), smooth(seg(t, A["r8"] + 0.3, A["r8"] + 0.7)))
        look = (0.3, -0.8) if t >= A["r8"] + 0.3 else ((math.sin(t * 2), -0.2) if t < A["r4"] else (0.8, 0))
        pab(ctx, 300, G, pose, 0.85, 1, expr, t, look, alpha=min(1, born * 3), squash=max(0.05, back_out(born)))
        if born < 1: sparkles(ctx, 300, 800, t, 10, 110)
    # Tape rolls in
    tx = lerp(860, 470, ease_out(seg(t, A["r4"] - 0.6, A["r4"] + 0.2)))
    roll = 1 if t < A["r4"] + 0.2 else 0
    tape(ctx, tx, G + 10, 0.85, t, "talk" if talking(S, t, "TAPE") else ("laugh" if t > Z["r4"] and t < Z["r5"] else "happy"), -1, roll,
         look=(-0.6, 0), arms=0.2 if talking(S, t, "TAPE") else 0)
    name_card(ctx, 300, 560, "พับ", "กระดาษสมุดฉีก", seg(t, A["r2"] + 1.4, A["r2"] + 1.7) * (1 - seg(t, A["r3"] + 0.6, A["r3"] + 0.8)), INKBLUE)
    name_card(ctx, 480, 700, "เทปใส", "ม้วนเทปปากไว", seg(t, A["r5"] + 0.2, A["r5"] + 0.5) * (1 - seg(t, Z["r5"], Z["r5"] + 0.2)), (0.1, 0.55, 0.6))
    if A["r6"] < t < Z["r6"] + 0.2:
        name_card(ctx, 545, 780, "บ้านของเรา", "ส่งประกวดพรุ่งนี้!", seg(t, A["r6"] + 0.5, A["r6"] + 0.8), (0.9, 0.35, 0.15))
    if A["r7"] - 0.3 < t:
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            text(ctx, "Z", 560 + ph * 60 + k * 10, 470 - ph * 120, 30 + 16 * k, 1, 0.2, math.sin(ph * math.pi), (200, 220, 255), (40, 40, 90), 4)
    shake = 0.3 * math.exp(-max(0, t - A["r2"] - 0.25) * 10) * (t > A["r2"] + 0.25)
    ks = [(0, 1.0, 360, 640), (A["r2"], 1.05, 330, 700), (A["r2"] + 1.2, 1.5, 300, 760), (A["r4"] - 0.6, 1.5, 300, 760),
          (A["r4"] - 0.6 + 1e-4, 1.25, 400, 760), (A["r5"], 1.6, 470, 780), (A["r6"], 1.6, 470, 780), (A["r6"] + 0.8, 1.35, 560, 760),
          (A["r7"], 1.35, 560, 760), (A["r7"] + 1e-4, 1.8, 650, 560), (A["r8"], 1.8, 650, 560), (A["r8"] + 1e-4, 1.55, 300, 780),
          (S["D"], 1.35, 340, 520)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, shake


def sc_try(ctx, t, S):
    A, Z = S["A"], S["Z"]
    room_base(ctx, t, dark=0.05)
    CUP, CUPTOP = 170, 660
    jump = Z["t2"] - 0.1; land = jump + 0.45
    # fan spins from t6
    spin = smooth(seg(t, A["t6"] + 0.8, A["t6"] + 1.4))
    fan(ctx, -40, t, spin)
    pencil_cup(ctx, CUP, CUPTOP)
    eraser(ctx, 520)
    bob = math.sin(seg(t, A["t7"] + 1.3, A["t7"] + 2.0) * math.pi * 3) * 0.08 * (1 - seg(t, A["t7"] + 1.3, A["t7"] + 2.0))
    bin_(ctx, 660, 700, bob)
    talk = talking(S, t, "PAB")
    # ---- Pab choreography
    x, gnd, rot, sq, expr, pose, lift, look = CUP, CUPTOP, 0.0, 1.0, "happy", p_stand(t), 0.0, (0.5, 0.3)
    hidden = False
    if t < jump:
        expr = "talk" if talk else "determined"
        if A["t2"] < t: pose = dict(ra1=1.6 + wob(t, 2, 0.4), la1=1.6 - wob(t, 2, 0.4), ra2=0.2, la2=0.2)
    elif t < land:
        u = seg(t, jump, land); x = lerp(CUP, 240, u); gnd = lerp(CUPTOP, G, u * u); pose = dict(P_JUMP); expr = "shock"
        pose.update(ra1=2.6 + wob(t, 6, 0.5), la1=2.4 - wob(t, 6, 0.5))
    elif t < A["t4"]:
        x, gnd = 240, G; peel = seg(t, Z["t3"] - 0.4, Z["t3"]); sq = 0.12 + 0.88 * back_out(peel); expr = "dizzy" if peel < 1 else "happy"
    elif t < Z["t4"] + 0.6:
        run_a = A["t4"] + 0.7; hit = Z["t4"] + 0.25
        u = seg(t, run_a, hit); x = lerp(240, 448, u); gnd = G; expr = "talk" if talk else "determined"
        if t > run_a:
            pose = p_run(t, 3.0); pose.update(ra1=2.0 + wob(t, 5, 0.9), la1=2.0 - wob(t, 5, 0.9), ra2=0.1, la2=0.1)
        if t > hit: rot = ease_out(seg(t, hit, hit + 0.12)) * 1.35; expr = "shock"; pose = dict(rl1=-0.3, ll1=0.3)
    elif t < A["t6"] + 0.2:
        x, gnd, rot = 448, G, 1.35; expr = "shock"
        pose = dict(rl1=-0.2 + wob(t, 3, 0.5), ll1=0.2 - wob(t, 3, 0.5), ra1=1.2, la1=-1.0)
    else:
        blow = A["t7"] + 0.1
        x, gnd = 300, G; pose = dict(ra1=1.6, la1=1.6, ra2=0, la2=0); expr = "happy"
        if t > A["t6"] + 0.2 and t < blow: rot = -0.15 * spin; pose = dict(ra1=1.7 + wob(t, 7, 0.2), la1=1.7, torso=-0.2 * spin)
        if t >= blow:
            u = seg(t, blow, blow + 1.1)
            x = lerp(300, 660, u); lift = math.sin(u * math.pi) * 260 + (1 - u) * 0; gnd = lerp(G, 700, u * u)
            rot = u * 9; expr = "shock"; pose = dict(P_SHOCK)
            if u >= 1: hidden = True
    if not hidden:
        pab(ctx, x, gnd, pose, 0.8, 1, expr, t, look, rot, squash=sq, lift=lift, shadow=lift < 200)
    bin_(ctx, 660, 700, bob, front=True)
    if hidden and t > A["t8"] - 0.3:                 # head pops out wearing a paper ball
        u = back_out(seg(t, A["t8"] - 0.3, A["t8"] + 0.1))
        ctx.save(); poly(ctx, [(560, Y0), (760, Y0), (760, 702), (560, 702)]); ctx.clip()
        pab(ctx, 660, 700 + 170 - 120 * u, dict(ra1=0.6, la1=-0.6), 0.8, -1, "dizzy", t, shadow=False)
        ctx.restore()
        for k in range(3):
            a = t * 4 + k * 2.1; star(ctx, 655 + math.cos(a) * 50, 560 + 170 - 120 * u - 150 + math.sin(a) * 14, 10, (1, 0.85, 0.3), 1, a)
    # Tape
    tx = 360 if t < A["t6"] - 0.3 else lerp(360, 40, seg(t, A["t6"] - 0.3, A["t6"] + 0.6))
    if t > A["t8"] - 0.2: tx = lerp(40, 380, seg(t, A["t8"] - 0.2, A["t8"] + 0.3))
    texp = "talk" if talking(S, t, "TAPE") else ("laugh" if (Z["t3"] - 1 < t < A["t4"]) or (Z["t5"] - 1 < t < A["t6"]) or t > Z["t8"] else "happy")
    tape(ctx, tx, G + 6, 0.8, t, texp, 1 if tx < 300 else -1, 1 if A["t6"] - 0.3 < t < A["t6"] + 0.6 else 0,
         arms=0.6 if texp in ("talk", "laugh") else 0, squash=1 + (0.08 * math.sin(t * 20) if texp == "laugh" else 0))
    if A["t7"] + 0.1 < t < A["t7"] + 1.4: wind_lines(ctx, t, 0, 600, 640, 900, 12)
    # stamp counters ✗1 ✗2 ✗3
    for k, (lid, sx) in enumerate((("t3", 240), ("t5", 448), ("t7", 660))):
        u = seg(t, A[lid] + 0.15, A[lid] + 0.4) * (1 - seg(t, Z[lid] + 0.3, Z[lid] + 0.5))
        if u > 0:
            text(ctx, f"พลาด {k + 1}", sx, 520, 80, 1 + 1.5 * (1 - ease_out(u)), -0.2, min(1, u * 2), (235, 60, 70), (255, 255, 255), 9)
    shake = 0.6 * math.exp(-(t - land) * 12) * (t >= land) + 0.4 * math.exp(-max(0, t - Z["t4"] - 0.25) * 12) * (t >= Z["t4"] + 0.25)
    px = x if not hidden else 660
    ks = [(0, 1.05, 330, 700), (A["t2"], 1.5, CUP, 650), (jump, 1.5, CUP, 650), (land, 1.6, 240, 800), (A["t4"], 1.6, 240, 800),
          (A["t4"] + 0.7, 1.4, 260, 780), (Z["t4"] + 0.2, 1.4, 448, 780), (A["t5"], 1.75, 470, 800), (A["t6"] - 0.3, 1.75, 470, 800),
          (A["t6"] - 0.3 + 1e-4, 1.25, 200, 760), (A["t7"], 1.25, 200, 760), (A["t7"] + 0.6, 1.0, 400, 700), (A["t8"], 1.0, 400, 700),
          (A["t8"] + 0.4, 1.45, 530, 740), (S["D"], 1.5, 530, 740)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, shake


def sc_crane(ctx, t, S):
    A, Z = S["A"], S["Z"]
    paint(ctx, "shelf_far", shelf_far, 7)
    paint(ctx, "shelf_near", shelf_near)
    ctx.set_source(radial(ctx, 560, 300, 700, [(0, (0.75, 0.85, 1), 0.25), (1, (0.75, 0.85, 1), 0)])); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    cexpr = "talk" if talking(S, t, "CRANE") else "happy"
    lift_w = 0.85 if A["c4"] + 0.3 < t < Z["c4"] + 0.4 else 0.05 + 0.05 * math.sin(t * 1.5)
    glow = seg(t, A["c4"] + 0.8, A["c4"] + 1.3) * (1 - seg(t, Z["c4"] + 0.2, Z["c4"] + 0.5))
    crane(ctx, 510, G - 2, 1.8, t, lift_w, cexpr, -1, glow=glow, rim=(0.75, 0.85, 1), shadow_y=G + 4, look=(-0.6, 0.2))
    pexpr = "talk" if talking(S, t, "PAB") else ("determined" if t > A["c6"] else "happy")
    pose = p_stand(t)
    if t > A["c6"]: pose = blend(pose, dict(ra1=1.7, ra2=1.3, torso=-0.05), smooth(seg(t, A["c6"], A["c6"] + 0.3)))
    pab(ctx, 230, G, pose, 0.8, 1, pexpr, t, (0.8, -0.2), rim=(0.75, 0.85, 1))
    tape(ctx, 90, G + 4, 0.7, t, "happy", 1, look=(0.8, -0.3))
    name_card(ctx, 500, 520, "ยายกระเรียน", "นกกระดาษพับ", seg(t, A["c2"] + 0.2, A["c2"] + 0.5) * (1 - seg(t, A["c3"] - 0.2, A["c3"])), (0.85, 0.35, 0.45))
    # memory bubble (sepia flashback)
    mb = seg(t, A["c2"] + 1.2, A["c2"] + 1.5) * (1 - seg(t, Z["c2"], Z["c2"] + 0.3))
    if mb > 0:
        cx, cy, R = 360, 330, 210 * back_out(mb)
        ctx.save(); ctx.arc(cx, cy, R, 0, 6.3); ctx.clip()
        ctx.set_source(vgrad(ctx, cy - R, cy + R, [(0, hexc("f3d9a4")), (1, hexc("d9a86c"))])); ctx.paint()
        ctx.arc(cx + 110, cy - 90, 40, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.75, 0.9); ctx.fill()
        for k in range(3): ellipse(ctx, cx - 120 + k * 120, cy + 140, 100, 40); ctx.set_source_rgba(0.75, 0.55, 0.3, 0.6); ctx.fill()
        u = seg(t, A["c2"] + 1.4, Z["c2"])
        crane(ctx, cx - 200 + u * 400, cy + 40 - math.sin(u * math.pi) * 90, 0.9, t, math.sin(t * 9), "happy", 1)
        ctx.set_source_rgba(0.6, 0.4, 0.2, 0.25); ctx.paint(); ctx.restore()
        ctx.arc(cx, cy, R, 0, 6.3); ctx.set_source_rgb(1, 0.97, 0.9); ctx.set_line_width(8); ctx.stroke()
        for k, (bx, by, br) in enumerate(((470, 560, 18), (490, 610, 11))):
            ctx.arc(bx, by, br * mb, 0, 6.3); ctx.set_source_rgb(1, 0.97, 0.9); ctx.fill()
        text(ctx, "หลายปีก่อน...", cx, cy - R + 40, 30, mb, 0, 1, (120, 70, 30), (255, 245, 220), 4)
    # c5: folding diagram floating
    dg = seg(t, A["c5"] + 0.3, A["c5"] + 0.7) * (1 - seg(t, Z["c5"] + 0.2, Z["c5"] + 0.5))
    if dg > 0:
        ctx.save(); ctx.translate(365, 560); ctx.rotate(wob(t, 0.3, 0.1)); ctx.scale(dg, dg)
        rrect(ctx, -90, -90, 180, 180, 4); ctx.set_source_rgba(1, 1, 0.97, 0.95); ctx.fill()
        ctx.set_dash([10, 8]); ctx.set_source_rgb(*INKBLUE); ctx.set_line_width(3)
        for a, b in (((-90, -90), (90, 90)), ((90, -90), (-90, 90)), ((0, -90), (0, 90))):
            ctx.move_to(*a); ctx.line_to(*b); ctx.stroke()
        ctx.set_dash([])
        u = (t * 0.8) % 1
        poly(ctx, [(0, -90), (90, -90 + 180 * u), (0, -90 + 90 * u)]); ctx.set_source_rgba(0.6, 0.7, 0.95, 0.8); ctx.fill()
        ctx.restore()
        sparkles(ctx, 365, 560, t, 8, 130, seed=5)
    ks = [(0, 1.5, 480, 700), (A["c2"], 1.5, 480, 700), (A["c2"] + 1.1, 1.0, 360, 620), (A["c3"], 1.0, 360, 620),
          (A["c3"] + 1e-4, 1.65, 240, 760), (A["c4"], 1.65, 240, 760), (A["c4"] + 1e-4, 1.6, 500, 680), (A["c5"], 1.6, 500, 680),
          (A["c5"] + 1e-4, 1.15, 370, 680), (A["c6"], 1.35, 370, 700), (A["c6"] + 1e-4, 1.75, 235, 760), (S["D"], 1.85, 235, 750)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, 0


def sc_storm(ctx, t, S):
    A, Z = S["A"], S["Z"]
    paint(ctx, "storm_far", storm_far, 3)
    x0, y0, x1, y1 = WIN; wc = (x0 + x1) / 2
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip(); rain(ctx, t, 0.8, (x0 - 100, y0 - 100, x1 + 100, y1)); ctx.restore()
    open_u = back_out(seg(t, A["w1"] + 0.6, A["w1"] + 1.0))
    fl = flash(ctx, t, [A["w1"] + 0.6, A["w5"] + 0.1, A["w6"] + 0.4])
    if fl > 0.4:
        ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip(); bolt(ctx, x0 + 160, y0 - 20, t, 3); ctx.restore()
    # art outside (after crossing the window)
    u = seg(t, A["w2"] + 0.2, Z["w2"] + 0.4)
    ax, ay = (lerp(420, wc, ease_out(u)), lerp(905, 420, ease_out(u)) - math.sin(u * math.pi) * 150)
    out = u > 0.55
    if out:
        ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
        art(ctx, ax - (u - 0.55) * 500, ay - (u - 0.55) * 400, 0.42 * (1 - (u - 0.55) * 1.6), u * 8, t, flutter=1); ctx.restore()
    # window frame + panes
    wood = hexc("6b4a3a")
    for (x, y, w, h) in ((x0 - 18, y0 - 18, x1 - x0 + 36, 22), (x0 - 18, y1 - 4, x1 - x0 + 36, 24),
                         (x0 - 18, y0 - 18, 22, y1 - y0 + 40), (x1 - 4, y0 - 18, 22, y1 - y0 + 40)):
        ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*wood); ctx.fill()
    pw = (x1 - x0) / 2
    for side in (-1, 1):
        hinge = x0 if side < 0 else x1; ang = open_u * 1.25
        wdt = pw * math.cos(ang); skew = pw * math.sin(ang) * 0.25
        xa = hinge; xb = hinge - side * wdt if side > 0 else hinge + wdt
        pts = [(xa, y0), (xb, y0 - skew), (xb, y1 + skew), (xa, y1)]
        poly(ctx, pts); ctx.set_source_rgba(0.6, 0.75, 0.95, 0.12 + 0.1 * open_u); ctx.fill_preserve()
        ctx.set_source_rgb(*shade(wood, 1.15)); ctx.set_line_width(12); ctx.stroke()
    # curtains blowing in
    blowc = open_u * (0.7 + 0.3 * math.sin(t * 6))
    for side, cx in ((-1, x0 - 30), (1, x1 + 30)):
        ctx.move_to(cx, y0 - 40)
        for k in range(12):
            yy = y0 - 40 + k * 70; xx = cx - side * (blowc * k * 14 + math.sin(t * 7 + k) * 10 * blowc)
            ctx.line_to(xx, yy)
        ctx.line_to(cx + side * 70, y0 + 800); ctx.line_to(cx + side * 70, y0 - 40); ctx.close_path()
        ctx.set_source_rgb(*hexc("7a4d6e")); ctx.fill()
    paint(ctx, "desk_n", desk(False))
    ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); ctx.fill()
    if open_u > 0 and A["w2"] < t: rain(ctx, t, 0.3 * open_u, (x0 - 100, y0, x1 + 300, 1000), slant=-0.6, a=0.25)
    if not out:
        flut = 1 if u > 0 else 0
        art(ctx, ax, ay, 0.42, u * 3, t, flutter=flut, flat=1 - min(1, u * 4))
    wind_lines(ctx, t, x0, 300, 760, 1000, int(10 * open_u), 0.5 * open_u)
    # characters
    pexpr = "talk" if talking(S, t, "PAB") else ("shock" if t < A["w5"] else "determined")
    pose = p_stand(t) if t < A["w5"] else dict(ra1=0.6, ra2=-1.8, la1=-0.6, la2=-1.4, torso=-0.05)   # fists
    if A["w1"] + 0.6 < t < A["w3"]: pose = dict(P_SHOCK)
    pab(ctx, 210, G, pose, 0.82, 1, pexpr, t, (0.8, -0.3) if t < A["w3"] else (0.8, 0), rot=-0.06 * open_u * (t < A["w5"]),
        rim=(0.7, 0.8, 1) if fl > 0.2 else None)
    texp = "talk" if talking(S, t, "TAPE") else "shock"
    tape(ctx, 560 + wob(t, 7, 3) * (texp == "shock"), G + 6, 0.82, t, texp, -1, arms=1 if talking(S, t, "TAPE") else 0.5, look=(-0.8, -0.2))
    if A["w4"] - 0.1 < t < Z["w4"] + 0.3:
        mew(ctx, 360, 640, 1.25, "sleep", t, "talk" if talking(S, t, "MEW") else "sleep", light=(0.3, -0.8))
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(0.1, 0.12, 0.3, 0.2); ctx.fill()
    shake = 0.8 * math.exp(-max(0, t - A["w1"] - 0.6) * 6) * (t > A["w1"] + 0.6) + 0.2 * fl
    ks = [(0, 1.0, 360, 620), (A["w1"] + 0.5, 1.1, 360, 560), (A["w2"], 1.1, 360, 560), (Z["w2"], 1.25, 360, 520),
          (A["w3"], 1.25, 360, 520), (A["w3"] + 1e-4, 1.7, 560, 790), (A["w4"], 1.7, 560, 790), (A["w4"] + 1e-4, 1.0, 360, 640),
          (A["w5"], 1.05, 360, 640), (A["w5"] + 1e-4, 1.85, 215, 720), (A["w6"], 1.85, 215, 720), (A["w6"] + 1e-4, 1.25, 390, 760),
          (S["D"], 1.35, 300, 740)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, shake


def sc_fold(ctx, t, S):
    A, Z = S["A"], S["Z"]
    room_base(ctx, t, dark=0.55)
    ctx.set_source(radial(ctx, 360, 760, 420, [(0, (1, 0.92, 0.7), 0.45), (1, (1, 0.92, 0.7), 0)])); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    morph = seg(t, A["f2"] - 0.15, A["f2"] + 0.25)
    if morph < 1:
        u = seg(t, A["f1"] + 0.6, Z["f1"])
        steps = int(u * 5); su = u * 5 - steps
        sx = 1 - 0.14 * steps - 0.14 * smooth(su); rot = (steps + smooth(su)) * 0.35 * (1 if steps % 2 else -1) * 0.4
        pab(ctx, 360, G, dict(ra1=1.4 + steps * 0.3, la1=1.4 + steps * 0.3, ra2=1.2, la2=1.2, rl1=0.2, ll1=-0.2),
            0.85, 1, "determined" if u < 1 else "happy", t, (0.5, -0.2), rot * 0.3, 1 - morph, lift=40 * u, squash=sx)
        if u > 0:
            ctx.save(); ctx.set_dash([12, 9]); ctx.set_line_width(4); ctx.set_source_rgba(0.3, 0.5, 1, 0.9 * (1 - morph))
            for k in range(steps + 1):
                a = k * 1.1; ctx.move_to(360 + math.cos(a) * 160, 700 + math.sin(a) * 160); ctx.line_to(360 - math.cos(a) * 160, 700 - math.sin(a) * 160); ctx.stroke()
            ctx.restore()
            sparkles(ctx, 360, 700, t, 12, 170, seed=2)
    if morph > 0:
        launch = Z["f4"] - 0.15
        lx = 360 + (ease_out(seg(t, launch, launch + 0.5)) * 900 if t > launch else 0)
        ly = 700 - 40 * math.sin(t * 2) - (seg(t, launch, launch + 0.5) * 300)
        rider = None
        if t > A["f3"] + 0.4:
            hop = seg(t, A["f3"], A["f3"] + 0.5)
            rider = lambda c: tape(c, lerp(-300, -20, hop), lerp(260, -34, hop) - math.sin(hop * math.pi) * 120, 0.5, t,
                                   "talk" if talking(S, t, "TAPE") else "happy", 1, legs=False, arms=1, shadow=False)
        plane(ctx, lx, ly, -0.12 - 0.15 * seg(t, launch, launch + 0.3), 1.3 * back_out(morph), t,
              "talk" if talking(S, t, "PAB") else "happy", rider=rider, belt=t > A["f3"] + 0.9, rim=(1, 0.9, 0.7))
        if t < A["f3"] + 0.4 and t > A["f3"]:
            hop = seg(t, A["f3"], A["f3"] + 0.5)
            tape(ctx, lerp(60, 340, hop), lerp(G, 670, hop) - math.sin(hop * math.pi) * 150, 0.65, t, "talk", 1, arms=1)
        elif t <= A["f3"]:
            tape(ctx, 70, G + 4, 0.7, t, "shock" if t < A["f2"] + 0.6 else "laugh", 1, arms=1)
        if t > launch: speed_lines(ctx, t, 360, 700, 20, 0.6)
    burst_u = seg(t, A["f2"] - 0.05, A["f2"] + 0.5)
    if 0 < burst_u < 1:
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(1, 1, 0.95, (1 - burst_u) ** 2 * 0.9); ctx.fill()
        for k in range(14):
            a = k * math.pi / 7; d = 80 + ease_out(burst_u) * 420
            star(ctx, 360 + math.cos(a) * d, 700 + math.sin(a) * d, 22 * (1 - burst_u) + 4, (1, 0.85, 0.3), 1 - burst_u, burst_u * 4)
    # countdown
    d4 = Z["f4"] - A["f4"]
    for k, num in enumerate(("3", "2", "1")):
        a0 = A["f4"] + d4 * (k * 0.22); u = seg(t, a0, a0 + 0.22)
        if 0 < u < 1:
            text(ctx, num, 360, 380, 200, 1.6 - 0.6 * ease_out(u), 0, 1 - seg(u, 0.7, 1), (255, 214, 10), (40, 40, 80), 14)
    if t > Z["f4"] - 0.5:
        u = seg(t, Z["f4"] - 0.5, Z["f4"])
        text(ctx, "ออกบิน!", 360, 380, 110, back_out(u), -0.06, 1, (255, 255, 255), (40, 80, 190), 12)
    ks = [(0, 1.35, 360, 690), (A["f2"] - 0.1, 1.5, 360, 680), (A["f2"] + 0.4, 1.15, 360, 640), (A["f4"], 1.3, 360, 620),
          (Z["f4"] - 0.2, 1.55, 380, 640), (S["D"], 1.2, 520, 560)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, 0.3 * max(0, 1 - burst_u * 2) * (burst_u > 0)


def sc_flight(ctx, t, S):
    A, Z = S["A"], S["Z"]
    sky_bg(ctx, t, t * 420)
    dens = 0.6 + 1.2 * seg(t, A["l4"], A["l5"] + 0.5)
    wet = seg(t, A["l5"], Z["l5"])
    fall = seg(t, A["l6"] - 0.2, S["D"])
    py = 600 + wob(t, 0.5, 30)
    dodge = 0
    if A["l2"] < t < Z["l2"] + 0.3:                      # antennas pass; plane dodges
        for k, (at, ay, up) in enumerate(((A["l2"] + 0.2, 900, -1), (A["l2"] + 0.9, 380, 1))):
            u = seg(t, at, at + 0.9)
            if 0 < u < 1:
                axx = lerp(980, -260, u)
                ctx.set_source_rgb(0.04, 0.05, 0.1); ctx.set_line_width(10)
                if up < 0:
                    ctx.move_to(axx, Y1); ctx.line_to(axx, ay); ctx.stroke()
                    for j in range(4): ctx.move_to(axx - 60 + j * 8, ay + 30 + j * 40); ctx.line_to(axx + 60 - j * 8, ay + 30 + j * 40); ctx.stroke()
                else:
                    ctx.move_to(axx, Y0); ctx.line_to(axx, ay); ctx.stroke()
                    ctx.arc(axx, ay, 20, 0, 6.3); ctx.fill()
                dodge += math.sin(u * math.pi) * up * -170
    py += dodge
    grab = A["l4"] + 0.3
    # power line + stuck drawing
    lu = seg(t, A["l3"] - 0.3, grab)
    if A["l3"] - 0.3 < t < grab + 0.8:
        lx = lerp(1000, 380, ease_out(lu)) - (seg(t, grab, grab + 0.8) * 900)
        ctx.move_to(X0, 760); ctx.curve_to(lx - 300, 800, lx, 830, X1, 780); ctx.set_source_rgb(0.05, 0.05, 0.1); ctx.set_line_width(5); ctx.stroke()
        if t < grab: art(ctx, lx + 40, 810, 0.42, 0.3, t, flutter=1)
        py = lerp(py, 720, seg(t, A["l3"] + 0.8, grab))
    sag = wet * 120
    py += sag + fall * 900
    px = 330 + fall * 80
    rot = -0.05 + wob(t, 0.7, 0.06) + dodge * -0.0012 + wet * 0.2 + fall * (1.2 + wob(t, 3, 0.4))
    rider = lambda c: tape(c, -20, -34 + 14 * wet, 0.5, t, "talk" if talking(S, t, "TAPE") else ("shock" if t > A["l5"] else "happy"),
                           1, legs=False, arms=1, shadow=False)
    expr = "talk" if talking(S, t, "PAB") else ("wet" if wet > 0.2 else ("shock" if fall > 0 else "happy"))
    plane(ctx, px, py, rot, 1.2, t, expr, wet, rider=rider, belt=True, carry=t > grab, rim=(0.7, 0.8, 1))
    rain(ctx, t, dens)
    speed_lines(ctx, t, 360, py, 14, 0.25 * (1 - wet))
    fl = flash(ctx, t, [A["l4"] + 0.6, A["l6"]])
    if fl > 0.4: bolt(ctx, 600, -200, t, 7)
    ks = [(0, 1.15, 360, 640)]
    z = 1.2 + 0.2 * wet
    return z, px + 40, py - 40, 0.2 * wet + 0.6 * fall + 0.3 * fl


def sc_rescue(ctx, t, S):
    A, Z = S["A"], S["Z"]
    moon = seg(t, A["x4"], Z["x4"])
    sky_bg(ctx, t, 200 + t * 260, moon)
    catch = A["x2"] + 0.3
    pre = seg(t, 0, catch)
    # crane swoops in
    cu = seg(t, A["x1"] + 0.6, catch)
    if t < catch:
        cx, cy = lerp(-200, 330, ease_out(cu)), lerp(200, 760, ease_out(cu))
        px, py, prot = 360, lerp(260, 640, pre), 1.1 + wob(t, 3, 0.4)
    else:
        rise = seg(t, catch, catch + 1.2)
        cx, cy = 330, 760 - 120 * ease_out(rise) + wob(t, 0.6, 18)
        px, py, prot = cx + 10, cy - 95, lerp(1.1, -0.08, ease_out(seg(t, catch, catch + 0.5)))
    win = seg(t, A["x5"] + 0.3, S["D"] - 0.3)
    if win > 0:
        wx = lerp(1100, 400, ease_out(win)); ws = lerp(0.3, 2.2, win ** 2)
        ctx.save(); ctx.translate(wx, 600); ctx.scale(ws, ws)
        ctx.rectangle(-120, -150, 240, 300); ctx.set_source(radial(ctx, 0, 0, 220, [(0, (1, 0.9, 0.6), 1), (1, (1, 0.7, 0.4), 1)])); ctx.fill()
        ctx.rectangle(-120, -150, 240, 300); ctx.set_source_rgb(0.25, 0.18, 0.15); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(0, -150); ctx.line_to(0, 150); ctx.stroke()
        ctx.restore()
        ctx.set_source(radial(ctx, wx, 600, 400 * ws, [(0, (1, 0.85, 0.55), 0.4), (1, (1, 0.85, 0.55), 0)])); ctx.arc(wx, 600, 400 * ws, 0, 6.3); ctx.fill()
        cx += win * 120; px += win * 120
    glow = seg(t, A["x4"] + 0.6, A["x4"] + 1.2)
    cexpr = "talk" if talking(S, t, "CRANE") else "determined"
    crane(ctx, cx, cy, 2.1, t, math.sin(t * (9 if t < catch else 5)), cexpr, 1, glow=glow, rim=(0.8, 0.85, 1), look=(0.6, -0.4))
    wet = 1 - seg(t, A["x4"], S["D"]) * 0.7
    rider = lambda c: tape(c, -20, -30, 0.5, t, "talk" if talking(S, t, "TAPE") else ("happy" if t > A["x3"] else "shock"), 1, legs=False, arms=1, shadow=False)
    pexpr = "talk" if talking(S, t, "PAB") else ("shock" if t < catch else "happy")
    plane(ctx, px, py, prot, 0.85, t, pexpr, wet, rider=rider, belt=True, carry=True, rim=(0.8, 0.85, 1))
    rain(ctx, t, 1.2 * (1 - 0.6 * moon))
    if A["x1"] < t < A["x1"] + 0.8:
        text(ctx, "!", 200, 250, 140, back_out(seg(t, A["x1"] + 0.4, A["x1"] + 0.7)), 0.1, 1, (255, 214, 10), (40, 40, 80), 12)
    end = seg(t, S["D"] - 0.5, S["D"])
    if end > 0:
        ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(1, 0.95, 0.8, end); ctx.fill()
    z = 1.15 + 0.2 * glow
    return z, (cx + px) / 2 + 20, (cy + py) / 2 - 20, 0.3 * (catch <= t < catch + 0.3)


def sc_morning(ctx, t, S):
    A, Z = S["A"], S["Z"]
    tape_on = t > A["m6"]
    mx = 580 + (seg(t, A["m6"] + 0.4, S["D"]) * 700 if tape_on else 0)
    def tape_hair(c):
        tape(c, -60, -150, 0.75, t, "talk" if talking(S, t, "TAPE") else "shock", 1, legs=False, arms=1, shadow=False)
    mexpr = "talk" if talking(S, t, "MEW") else "happy"
    room_base(ctx, t, morning=True, mew_state="awake", mew_expr=mexpr, mew_pos=(mx, 500), mew_s=0.95,
              tape_hair=tape_hair if tape_on else None, look=(-0.6, 0.4))
    ctx.set_source(radial(ctx, 0, 200, 900, [(0, (1, 0.95, 0.7), 0.35), (1, (1, 0.95, 0.7), 0)])); ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.fill()
    for k in range(18):                                          # dust motes in sunbeams
        r = rnd("dust", k); dx = (r.random() * 700 + t * 12) % 800 - 40; dy = 300 + r.random() * 600 + math.sin(t + k) * 12
        ctx.arc(dx, dy, 2 + r.random() * 2, 0, 6.3); ctx.set_source_rgba(1, 1, 0.9, 0.5); ctx.fill()
    extra = seg(t, A["m3"] + 0.5, Z["m3"] + 0.2)
    art(ctx, 360, 935, 0.5, 0.02, t, extra=extra, flat=0.0 if A["m3"] < t < A["m4"] else 0.6)
    if A["m3"] + 0.4 < t < Z["m3"] + 0.3:                         # crayon drawing in
        cxp = 360 + (lerp(-130, 130, extra) * 0.5) + wob(t, 4, 8); cyp = 935 - 70 + wob(t, 5, 6)
        ctx.save(); ctx.translate(cxp, cyp); ctx.rotate(0.6)
        rrect(ctx, -10, -120, 20, 120, 6); ctx.set_source_rgb(0.95, 0.5, 0.2); ctx.fill()
        poly(ctx, [(-10, 0), (10, 0), (0, 22)]); ctx.fill(); ctx.restore()
    plane(ctx, 235, 860, -0.05, 0.7, t, "sleep" if t < A["m4"] else "happy", 0.25)
    crane(ctx, 560, G - 4, 1.0, t, 0.05, "happy" if t > A["m3"] else "sleep", -1, shadow_y=G + 2)
    if not tape_on:
        tx = 70 + wob(t, 6, 4) * talking(S, t, "TAPE")
        tape(ctx, tx, G + 8, 0.75, t, "talk" if talking(S, t, "TAPE") else "happy", 1, arms=1 if talking(S, t, "TAPE") else 0,
             lift=abs(math.sin(t * 8)) * 30 * talking(S, t, "TAPE"))
    ks = [(0, 1.0, 360, 640), (A["m2"], 1.15, 420, 640), (A["m2"] + 1e-4, 1.35, 520, 620), (A["m3"], 1.35, 520, 620),
          (A["m3"] + 1e-4, 2.1, 360, 900), (A["m4"], 2.1, 360, 900), (A["m4"] + 1e-4, 1.4, 540, 600), (A["m5"], 1.4, 540, 600),
          (A["m5"] + 1e-4, 1.8, 90, 800), (A["m6"], 1.8, 90, 800), (A["m6"] + 1e-4, 1.5, 560, 480), (S["D"], 1.3, 700, 520)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, 0


def sc_outro(ctx, t, S):
    A, Z = S["A"], S["Z"]
    room_base(ctx, t, morning=True)
    ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0); ctx.set_source_rgba(1, 0.95, 0.85, 0.15); ctx.fill()
    pexpr = "talk" if talking(S, t, "PAB") else "happy"
    pab(ctx, 250, G, p_wave_soft(t), 0.85, 1, pexpr, t, (0.4, -0.2))
    crane(ctx, 500, G - 2, 1.1, t, 0.3 + 0.3 * math.sin(t * 3), "happy", -1, shadow_y=G + 2)
    tape(ctx, 380, G + 8, 0.7, t, "laugh", 1, arms=1, lift=abs(math.sin(t * 5)) * 26)
    u = back_out(seg(t, 0.1, 0.45))
    text(ctx, "พับ", 360, 140, 100, u, -0.05, 1, (255, 255, 255), (40, 80, 190), 12)
    text(ctx, "นักบินกระดาษ", 360, 230, 60, u, -0.05, 1, (255, 214, 10), (40, 40, 80), 9)
    qa = seg(t, A["o1"] + 0.2, A["o1"] + 0.5)
    if qa > 0:
        ctx.save(); ctx.translate(360, 410); ctx.scale(back_out(qa), back_out(qa))
        rrect(ctx, -300, -70, 600, 140, 30); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
        poly(ctx, [(-40, 66), (0, 66), (-60, 110)]); ctx.fill(); ctx.restore()
        text(ctx, "อยากถูกพับเป็นอะไร?", 360, 395, 46, back_out(qa), 0, 1, (40, 80, 190), (255, 255, 255), 0)
        text(ctx, "คอมเมนต์เลย", 360, 445, 30, back_out(qa), 0, 1, (120, 120, 140), (255, 255, 255), 0)
    for k, e in enumerate(("✈️", "🦢", "🐸", "⭐", "🌸")):
        ue = back_out(seg(t, A["o1"] + 0.8 + k * 0.15, A["o1"] + 1.1 + k * 0.15))
        if ue > 0: emoji(ctx, e, 120 + k * 120, 560 + math.sin(t * 3 + k) * 8, 70 * ue)
    if t > A["o2"]:
        b = back_out(seg(t, A["o2"] + 0.4, A["o2"] + 0.7))
        ctx.save(); ctx.translate(360, 1300); ctx.scale(b, b); rrect(ctx, -170, -40, 340, 80, 40)
        ctx.set_source_rgb(0.92, 0.2, 0.25); ctx.fill(); ctx.restore()
        text(ctx, "กดติดตาม", 340, 1300, 40, b, 0, 1, (255, 255, 255), (150, 20, 30), 0)
        if b > 0.05: emoji(ctx, "🔔", 450, 1300, 44 * b)
    ks = [(0, 0.9, 360, 690), (S["D"], 0.95, 360, 690)]
    z, fx, fy = keys(t, ks)
    return z, fx, fy, 0


def p_wave_soft(t):
    w = math.sin(t * 8)
    return dict(ra1=1.75, ra2=0.9 + 0.35 * w, la1=0.25, la2=0.15, dy=math.sin(t * 2.4) * 1.5)


DRAW = dict(hook=sc_hook, room=sc_room, try_=sc_try, crane=sc_crane, storm=sc_storm, fold=sc_fold, flight=sc_flight,
            rescue=sc_rescue, morning=sc_morning, outro=sc_outro)
DRAW["try"] = sc_try


# ================================================================ audio: score + SFX (composer)
def tarr(d): return np.arange(int(d * SR)) / SR


def tone(f, d, kind):
    t = tarr(d)
    if kind == "glock":
        return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8)) * np.exp(-t * 3.2) * 0.35
    if kind == "pad":
        out = sum(np.sin(2 * np.pi * f * k * (1 + 0.002 * (k % 3)) * t + k) / k ** 1.6 for k in range(1, 7))
        env = np.minimum(1, t / 0.35) * np.minimum(1, (d - t) / 0.4)
        return out * env * 0.16
    if kind == "bass":
        return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 2.5) * 0.5
    if kind == "string":
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)
        out = sum(np.sin(2 * np.pi * f * k * vib * t) / k ** 1.2 for k in range(1, 8))
        return out * np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.15) * 0.08
    return pluck(f, d)


MOOD = {  # chords (midi roots + triads), bpm, layers
    "hook": ([[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], 128, {"string": 1, "drums": 1, "bass": 1}),
    "room": ([[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]], 92, {"pluck": 1, "pad": 1, "glock": 0.6}),
    "try": ([[60, 64, 67], [65, 69, 72], [55, 59, 62], [60, 64, 67]], 124, {"pluck": 1, "bass": 1, "drums": 0.8, "glock": 0.7}),
    "crane": ([[53, 57, 60], [57, 60, 64], [50, 53, 57], [55, 58, 62]], 84, {"pad": 1, "glock": 0.8, "string": 0.6}),
    "storm": ([[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]], 136, {"string": 1, "bass": 1, "drums": 0.7}),
    "fold": ([[60, 64, 67], [62, 65, 69], [64, 67, 71], [65, 69, 72]], 120, {"pluck": 1, "pad": 1, "glock": 1}),
    "flight": ([[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]], 132, {"pluck": 1, "bass": 1, "drums": 1, "string": 0.8}),
    "rescue": ([[53, 57, 60], [55, 59, 62], [52, 55, 59], [57, 60, 64]], 96, {"pad": 1, "string": 1, "bass": 0.8, "glock": 0.6}),
    "morning": ([[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]], 100, {"pluck": 1, "glock": 1, "pad": 0.7}),
    "outro": ([[60, 64, 67], [65, 69, 72], [55, 59, 62], [60, 64, 67]], 120, {"pluck": 1, "bass": 1, "drums": 0.8, "glock": 1}),
}


def score_segment(name, dur):
    chords, bpm, L = MOOD[name]
    beat = 60 / bpm; bar = 4 * beat; n = int((dur + 2) * SR)
    out = np.zeros(n); rng = np.random.default_rng(len(name))
    def add(t0, sig, g):
        i = int(t0 * SR); j = min(n, i + len(sig))
        if i < n: out[i:j] += sig[:j - i] * g
    b = 0
    while b * bar < dur + bar:
        ch = chords[b % 4]; t0 = b * bar
        if "pad" in L: [add(t0, tone(note(m), bar + 0.3, "pad"), L["pad"]) for m in ch]
        if "string" in L:
            for e in range(8 if name in ("storm", "hook") else 2):
                d = bar / (8 if name in ("storm", "hook") else 2)
                [add(t0 + e * d, tone(note(m), d, "string"), L["string"]) for m in ch]
        if "pluck" in L:
            for e, k in enumerate([0, 1, 2, 1, 0, 2, 1, 2]):
                add(t0 + e * beat / 2, pluck(note(ch[k] + 12), 0.8) * (0.8 if e % 2 else 1), L["pluck"] * 0.8)
        if "glock" in L:
            mel = [ch[2] + 12, None, ch[1] + 12, ch[0] + 24, None, ch[2] + 12, ch[1] + 12, None]
            for e, m in enumerate(mel):
                if m and rng.random() > 0.2: add(t0 + e * beat / 2, tone(note(m), 1.0, "glock"), L["glock"] * 0.7)
        if "bass" in L:
            for q in range(4): add(t0 + q * beat, tone(note(ch[0] - 24), beat * 0.9, "bass"), L["bass"])
        if "drums" in L:
            for q in range(4):
                k = tarr(0.3); add(t0 + q * beat, np.sin(2 * np.pi * (45 + 90 * np.exp(-k * 25)) * k) * np.exp(-k * 9) * 0.9, L["drums"])
                if q in (1, 3): s = tarr(0.18); add(t0 + q * beat, rng.standard_normal(len(s)) * np.exp(-s * 22) * 0.3, L["drums"])
                s = tarr(0.05); add(t0 + (q + 0.5) * beat, np.diff(rng.standard_normal(len(s) + 1)) * np.exp(-s * 70) * 0.12, L["drums"])
        b += 1
    return out


def rain_bed(n):
    nz = np.random.default_rng(9).standard_normal(n)
    k = 6; lp = np.convolve(nz, np.ones(k) / k, "same")
    return (nz - lp) * 0.08 + lp * 0.12


def SFX(name):
    if name == "thunder": return sfx("thunder")
    if name == "click":
        t = tarr(0.06); return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 90) * 0.5
    if name == "crumple":
        t = tarr(0.5); r = np.random.default_rng(4).standard_normal(len(t))
        return r * (np.random.default_rng(5).random(len(t)) > 0.93) * np.exp(-t * 4) * 0.6
    if name == "splat":
        t = tarr(0.25); return (np.random.default_rng(6).standard_normal(len(t)) * 0.4 + np.sin(2 * np.pi * 120 * t)) * np.exp(-t * 18) * 0.6
    if name == "fanwhirr":
        t = tarr(2.5); return np.convolve(np.random.default_rng(7).standard_normal(len(t)), np.ones(20) / 20, "same") * (1 + 0.5 * np.sin(2 * np.pi * 40 * t)) * 1.2 * np.minimum(1, t / 0.6) * np.minimum(1, (2.5 - t) / 0.3)
    if name == "squeak":
        t = tarr(0.3); return np.sin(2 * np.pi * (900 + 600 * t / 0.3) * t) * np.exp(-t * 6) * 0.25
    return sfx3(name)


def scene_sfx(S):
    A, Z, D, n = S["A"], S["Z"], S["D"], S["name"]
    if n == "hook": return [(0.05, "thunder"), (0.2, "whoosh"), (A["h2"] - 0.1, "thunder"), (A["h3"], "whoosh"), (A["h3"] + 0.05, "rustle")]
    if n == "room":
        return [(A["r2"] + 0.25, "click"), (A["r2"] + 0.8, "rustle"), (A["r2"] + 0.9, "sparkle"), (A["r2"] + 1.3, "boing"),
                (A["r4"] - 0.6, "rustle"), (A["r6"] + 0.5, "ding"), (A["r8"] + 0.3, "sparkle")]
    if n == "try":
        land = Z["t2"] + 0.35
        return [(Z["t2"] - 0.1, "jump"), (Z["t2"] + 0.1, "whoosh"), (land, "splat"), (land, "thud"), (A["t3"] + 0.15, "slam"),
                (Z["t3"] - 0.4, "boing"), (A["t4"] + 0.7, "whoosh"), (Z["t4"] + 0.25, "squeak"), (Z["t4"] + 0.25, "thud"),
                (A["t5"] + 0.15, "slam"), (A["t6"] + 0.8, "click"), (A["t6"] + 0.8, "fanwhirr"), (A["t7"] + 0.1, "wind"),
                (A["t7"] + 1.2, "crumple"), (A["t7"] + 1.2, "thud"), (A["t7"] + 0.15, "slam"), (A["t8"] - 0.3, "pop")]
    if n == "crane":
        return [(A["c2"] + 1.2, "sparkle"), (A["c4"] + 0.3, "rustle"), (A["c4"] + 0.8, "ding"), (A["c5"] + 0.3, "sparkle"), (A["c6"] + 0.1, "sting")]
    if n == "storm":
        return [(A["w1"] + 0.6, "thunder"), (A["w1"] + 0.6, "slam"), (A["w1"] + 0.7, "wind"), (A["w2"] + 0.2, "rustle"), (A["w2"] + 0.6, "wind"),
                (A["w5"] + 0.1, "thunder"), (A["w6"] + 0.4, "thunder")]
    if n == "fold":
        u0 = A["f1"] + 0.6; d = Z["f1"] - u0
        return [(u0 + d * k / 5, "rustle") for k in range(5)] + [(A["f2"] - 0.05, "sparkle"), (A["f2"], "slam"), (A["f3"], "jump"),
                (A["f3"] + 0.5, "pop"), (Z["f4"] - 0.15, "whoosh")]
    if n == "flight":
        return [(0.0, "whoosh"), (A["l2"] + 0.4, "whoosh"), (A["l2"] + 1.1, "whoosh"), (A["l4"] + 0.3, "rustle"), (A["l4"] + 0.6, "thunder"),
                (A["l6"], "thunder"), (A["l6"] + 0.1, "whoosh")]
    if n == "rescue":
        return [(A["x1"] + 0.4, "sting"), (A["x2"] + 0.3, "thud"), (A["x2"] + 0.3, "whoosh"), (A["x4"] + 0.6, "sparkle"), (A["x5"] + 0.3, "whoosh")]
    if n == "morning":
        return [(0.1, "ding"), (A["m3"] + 0.4, "scribble"), (A["m6"] + 0.1, "boing")]
    if n == "outro":
        return [(0.15, "pop"), (A["o1"] + 0.2, "pop")] + [(A["o1"] + 0.8 + k * 0.15, "pop") for k in range(5)] + [(A["o2"] + 0.4, "ding")]
    return []


def build_audio(tl, total):
    N = int(total * SR) + SR
    narr, fx, mask, rainb = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N)
    music = np.zeros(N)
    rb = rain_bed(N)
    RAIN = {"hook": 1.0, "storm": 0.8, "flight": 1.0, "rescue": 0.8}
    for S in tl:
        i0 = int(S["start"] * SR)
        for ln in S["lines"]:
            i = int((S["start"] + ln["a"]) * SR); c = ln["clip"]; narr[i:i + len(c)] += c; mask[i:i + len(c)] = 1
        for tt, name in scene_sfx(S):
            s = SFX(name); i = int((S["start"] + tt) * SR); j = min(N, i + len(s)); fx[i:j] += s[:j - i]
        seg_ = score_segment(S["name"], S["D"])
        L = min(len(seg_), N - i0); xf = int(0.35 * SR)
        env = np.ones(L); env[:xf] = np.linspace(0, 1, xf)[:L]
        tail_end = min(L, int(S["D"] * SR) + xf)
        if tail_end < L: env[tail_end:] = 0
        env[int(S["D"] * SR):tail_end] *= np.linspace(1, 0, tail_end - int(S["D"] * SR))
        music[i0:i0 + L] += seg_[:L] * env
        if S["name"] in RAIN:
            j = min(N, i0 + int(S["D"] * SR)); rainb[i0:j] += rb[i0:j] * RAIN[S["name"]]
    k = int(0.2 * SR); m = np.convolve(mask, np.ones(k) / k, "same")
    tt = np.arange(N) / SR
    music = music * (1 - 0.62 * m) * 0.42
    fade = np.minimum(1, tt / 0.15) * np.clip((total - tt) / 1.5, 0, 1)
    mixd = np.tanh((narr * 1.05 + fx * 0.65 + music + rainb * 0.5) * fade * 1.1) / np.tanh(1.1)
    mixd = mixd / max(1e-6, np.abs(mixd).max()) * 0.92
    return np.stack([mixd, mixd], 1)[:int(total * SR)]


# ================================================================ render
CAP_Y = 1585
def render(ctx, tl, total, T):
    S = next((s for s in tl if s["start"] <= T < s["start"] + s["D"]), tl[-1])
    t = T - S["start"]; idx = tl.index(S)
    rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None); rctx = cairo.Context(rec)
    z, fx, fy, shake = DRAW[S["name"]](rctx, t, S)
    ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint()
    hx = wob(T, 0.23, 3) + wob(T, 0.41, 2); hy = wob(T, 0.19, 3, 1)                         # handheld drift
    sx = math.sin(T * 63) * 14 * shake; sy = math.cos(T * 71) * 14 * shake
    zz = z * (1 + 0.06 * (1 - seg(t, 0, 0.3)) * (idx > 0))
    fy += 45                                     # keep feet above the caption safe zone
    ctx.translate(OW / 2 + sx + hx, OH / 2 + sy + hy); ctx.scale(SS * zz, SS * zz); ctx.translate(-fx, -fy)
    ctx.set_source_surface(rec, 0, 0); ctx.paint(); ctx.restore()
    post(ctx, S["name"], T)
    for ln in S["lines"]:
        if ln["a"] - 0.05 <= t < ln["z"] + 0.2: M3.draw_caption(ctx, ln, t)
    # transitions: notebook page folds over between scenes (not after the hook's rewind)
    if idx < len(tl) - 1 and tl[idx + 1]["name"] not in ("room",):
        page_fold(ctx, seg(t, S["D"] - 0.28, S["D"]))
    if idx > 1:
        page_fold(ctx, 1 - seg(t, 0, 0.28))
    ctx.rectangle(0, 0, OW, 10); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(0, 0, OW * T / total, 10); ctx.set_source_rgb(*INKBLUE); ctx.fill()
    if idx == len(tl) - 1:
        ctx.rectangle(0, 0, OW, OH); ctx.set_source_rgba(0.02, 0.02, 0.05, seg(t, S["D"] - 0.8, S["D"] - 0.05)); ctx.fill()


def _worker(args):
    k, f0, f1, tl, total = args
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(surf)
    out = os.path.join(BUILD, f"part_{k:02d}.mp4")
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{OW}x{OH}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out],
                            stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    t0 = time.time()
    for f in range(f0, f1):
        render(ctx, tl, total, f / FPS); surf.flush(); proc.stdin.write(bytes(surf.get_data()))
        if (f - f0) % 300 == 0: print(f"[w{k}] {f - f0}/{f1 - f0} {time.time() - t0:.0f}s", flush=True)
    proc.stdin.close(); proc.wait()
    return out


def main():
    tl, total = build_timeline()
    print(f"total {total:.1f}s")
    for S in tl: print(f"  {S['name']:8s} {S['start']:6.1f}s  +{S['D']:.1f}s")
    for S in tl: S["lines"] = [dict(l) for l in S["lines"]]
    if PREVIEW:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(surf)
        only = [a.split("=")[1] for a in sys.argv if a.startswith("--scene=")]
        for S in tl:
            if only and S["name"] not in only: continue
            for i, ln in enumerate(S["lines"]):
                T = S["start"] + (ln["a"] + ln["z"]) / 2
                render(ctx, tl, total, T); surf.write_to_png(os.path.join(BUILD, f"prev_{S['name']}_{i}.png"))
        print("previews written"); return
    wav = os.path.join(BUILD, "mix.wav"); write_wav(wav, build_audio(tl, total)); print("audio done")
    frames = int(total * FPS); nproc = max(1, os.cpu_count() or 1)
    # lighter payload for workers: no audio clips
    tl_light = [{**S, "lines": [{k: v for k, v in l.items() if k != "clip"} for l in S["lines"]]} for S in tl]
    bounds = np.linspace(0, frames, nproc + 1).astype(int)
    jobs = [(k, bounds[k], bounds[k + 1], tl_light, total) for k in range(nproc)]
    with mp.get_context("fork").Pool(nproc) as pool:
        parts = pool.map(_worker, jobs)
    lst = os.path.join(BUILD, "parts.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    vid = os.path.join(BUILD, "video.mp4")
    V.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid])
    final = os.path.join(OUT, "pab_paper_pilot_9x16.mp4")
    V.run(["ffmpeg", "-y", "-i", vid, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
           "-movflags", "+faststart", final])
    print("done ->", final)


if __name__ == "__main__":
    main()
