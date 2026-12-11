#!/usr/bin/env python3
"""ปั้น ข้ามมิติ (Pun Across Dimensions) — a brand-new 9:16 short at 1.5x pace.

A new hero, ปั้น, travels through three art styles in one clip:
  1) Stickman  — pencil sketch on a notebook page (line boil)
  2) Paper     — cut-out paper craft, stop-motion at 12 fps, drop shadows
  3) 3D toon   — soft "animated-feature" look: sphere shading, big eyes, rim light, depth of field
Team skills: .claude/skills (scriptwriter, thai-voice-actor, video-director, stickman-designer,
style-multiverse, idea-generator).

    python3 make_video_v3.py --preview   # stills -> build_v3/
    python3 make_video_v3.py             # video  -> output/pun_multiverse_9x16.mp4
"""
import hashlib, math, os, subprocess, sys, time, urllib.parse, urllib.request
import numpy as np
import cairo
from PIL import Image, ImageFilter
import make_video as V
from make_video import (blend, p_stand, p_walk, p_wave, p_dance, P_JUMP, P_SHOCK, BASE_POSE, hexc, mix, lerp,
                        seg, clamp, smooth, ease_out, back_out, rrect, fill, stroke, text_surf, blit,
                        pil_to_surface, sfx, read_wav, write_wav, SR)
import make_video_v2 as M2

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_v3"); os.makedirs(BUILD, exist_ok=True)
OUT = os.path.join(HERE, "output"); os.makedirs(OUT, exist_ok=True)
OW, OH, FPS = 1080, 1920, 30
SS = 1.5
W, H = 720, 1280
GROUND = 900
PREVIEW = "--preview" in sys.argv

# ---------------------------------------------------------------- cast (thai-voice-actor skill)
VOICE = {"NARR": (0.95, 1.5), "PUN": (1.24, 1.45), "PEN": (1.55, 1.45)}   # pitch, tempo (1.5x pace)
CAP_STROKE = {"NARR": (25, 25, 32), "PUN": (214, 96, 20), "PEN": (150, 40, 150)}
NAME = {"PUN": "ปั้น", "PEN": "ดินสอวิเศษ"}

# ---------------------------------------------------------------- script (scriptwriter skill)
SCENES = [
    ("hook", [
        ("h1", "NARR", "สติกแมนเส้นเดียว จะกลายเป็น การ์ตูนสามมิติ ได้มั้ย?"),
        ("h2", "PUN", "ดูให้จบ แล้วช่วยเลือกให้หน่อยนะ!"),
    ]),
    ("stick", [
        ("s1", "NARR", "นี่คือ ปั้น สติกแมน ที่อาศัยอยู่ในสมุดการบ้าน"),
        ("s2", "PUN", "เบื่อแล้ว! ตัวผม ผอมเป็นเส้นเดียวเอง"),
        ("s3", "PEN", "อยากเปลี่ยนลุคเหรอ? ดินสอวิเศษ จัดให้!"),
        ("s4", "NARR", "ดินสอขีดเขียน ยุกยิก ยุกยิก แล้วก็..."),
    ]),
    ("paper", [
        ("p1", "NARR", "ฟึ่บ! ปั้นกลายเป็น ตุ๊กตากระดาษ ตัดแปะ"),
        ("p2", "PUN", "ว้าว! มีสีแล้ว มีผ้าพันคอด้วย!"),
        ("p3", "NARR", "แต่แค่พัดลม เป่ามานิดเดียว..."),
        ("p4", "PUN", "เฮ้ย! ผมบาง เกินไปปป!"),
        ("p5", "PEN", "งั้นเอาแบบ หนาๆ เต็มๆ ไปเลย!"),
    ]),
    ("toon", [
        ("t1", "NARR", "ปิ๊ง! ปั้นกลายเป็น การ์ตูนสามมิติ ตัวกลม ตาโต แก้มใส"),
        ("t2", "PUN", "โอ้โห! ผมมีจมูก! ผมมีเงาด้วย!"),
        ("t3", "NARR", "ปั้นดีใจ กระโดดสุดแรง แต่ว่า..."),
        ("t4", "NARR", "ตัวหนัก จนพื้นยุบ ตึง!"),
        ("t5", "PUN", "อ้าว... หนักไปมั้ยเนี่ย"),
    ]),
    ("final", [
        ("f1", "PEN", "สรุป จะเอาแบบไหนดี?"),
        ("f2", "PUN", "เอาทุกแบบ เลย!"),
        ("f3", "NARR", "คอมเมนต์เลย ชอบปั้นแบบไหน หนึ่ง สอง สาม"),
        ("f4", "PUN", "บ๊ายบาย!"),
    ]),
]
LEAD, GAP = 0.3, 0.16
TAIL = {"hook": 0.25, "stick": 0.7, "paper": 0.55, "toon": 0.4, "final": 1.6}


# ---------------------------------------------------------------- voice
def voice(speaker, text):
    p, spd = VOICE[speaker]
    key = hashlib.md5(f"{speaker}|{text}|{p}|{spd}".encode()).hexdigest()[:12]
    raw = os.path.join(BUILD, f"raw_{hashlib.md5(text.encode()).hexdigest()[:12]}.mp3")
    wav = os.path.join(BUILD, f"v_{key}.wav")
    if not os.path.exists(raw):
        q = urllib.parse.urlencode({"ie": "UTF-8", "q": text, "tl": "th", "client": "gtx"})
        req = urllib.request.Request("https://translate.googleapis.com/translate_tts?" + q,
                                     headers={"User-Agent": "Mozilla/5.0"})
        for attempt in range(5):
            try:
                open(raw, "wb").write(urllib.request.urlopen(req, timeout=30).read()); break
            except Exception:
                time.sleep(2 ** attempt)
        else:
            raise RuntimeError("TTS failed: " + text)
        time.sleep(0.3)
    if not os.path.exists(wav):
        chain = ("highpass=f=70,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                 f"aresample=44100,rubberband=pitch={p}:tempo={spd}:formant=preserved,"
                 "equalizer=f=3000:t=q:w=1:g=2.5,bass=g=2:f=170,"
                 "acompressor=threshold=-20dB:ratio=3.5:attack=5:release=80,"
                 "aecho=0.8:0.6:28:0.08")
        V.run(["ffmpeg", "-y", "-i", raw, "-af", chain, "-ac", "1", "-ar", "44100", wav])
    a = read_wav(wav)
    return a * (10 ** (-18 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9))


def build_timeline():
    tl, t = [], 0.0
    for name, lines in SCENES:
        S = {"name": name, "start": t, "lines": [], "A": {}, "Z": {}}
        lt = LEAD
        for lid, spk, txt in lines:
            clip = voice(spk, txt); d = len(clip) / SR
            S["lines"].append(dict(id=lid, spk=spk, text=txt, a=lt, z=lt + d, clip=clip))
            S["A"][lid], S["Z"][lid] = lt, lt + d
            lt += d + GAP
        S["D"] = lt - GAP + TAIL.get(name, 0.35)
        t += S["D"]; tl.append(S)
    return tl, t


# ---------------------------------------------------------------- helpers
def shade(c, k): return tuple(clamp(v * k) for v in c)
def tint(c, k): return tuple(v + (1 - v) * k for v in c)
def text(ctx, s, x, y, size=48, sc=1.0, rot=0.0, alpha=1.0, fill=(255, 255, 255), stroke=(25, 25, 32), sw=6):
    blit(ctx, text_surf(s, int(size * SS), fill, stroke, int(sw * SS)), x, y, sc / SS, rot, alpha)
def talking(S, t, lid): return S["A"][lid] <= t < S["Z"][lid]
def rnd_at(*k): return np.random.default_rng(abs(hash(k)) % (2 ** 32))


def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def radial(ctx, x, y, r, stops):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, c, a in stops: g.add_color_stop_rgba(o, *c, a)
    return g


# palette (designer skill)
SKIN, SHIRT, SCARF, PANTS, SHOE, HAIR = (hexc(h) for h in ("f6c49c", "2a9d8f", "ff8c42", "2b4c7e", "33303a", "4a2f24"))
GRAPHITE = (0.17, 0.17, 0.22)

# ---------------------------------------------------------------- rig (shared by all 3 styles)
PROP = {"stick": dict(TL=118, HR=40, UA=64, LA=58, TH=74, SH=72),
        "paper": dict(TL=100, HR=50, UA=54, LA=50, TH=62, SH=60),
        "toon": dict(TL=78, HR=64, UA=44, LA=40, TH=50, SH=46)}
def hip_h(style): P = PROP[style]; return (P["TH"] + P["SH"]) * math.cos(0.13) - 1


def rig(p, P):
    d = lambda a, L: (math.sin(a) * L, math.cos(a) * L)
    tor = p["torso"]; up = (math.sin(tor), -math.cos(tor))
    neck = (up[0] * P["TL"], up[1] * P["TL"]); sh = (up[0] * P["TL"] * 0.86, up[1] * P["TL"] * 0.86)
    def limb(o, a1, a2, l1, l2):
        m = (o[0] + d(a1, l1)[0], o[1] + d(a1, l1)[1]); e = (m[0] + d(a1 + a2, l2)[0], m[1] + d(a1 + a2, l2)[1])
        return m, e
    J = dict(neck=neck, sh=sh, hip=(0, 0))
    J["lk"], J["lf"] = limb((0, 0), p["ll1"], p["ll2"], P["TH"], P["SH"])
    J["rk"], J["rf"] = limb((0, 0), p["rl1"], p["rl2"], P["TH"], P["SH"])
    J["le"], J["lh"] = limb(sh, p["la1"] + tor, p["la2"], P["UA"], P["LA"])
    J["re"], J["rh"] = limb(sh, p["ra1"] + tor, p["ra2"], P["UA"], P["LA"])
    J["ha"] = tor + p["head"]
    J["hc"] = (neck[0] + math.sin(J["ha"]) * (P["HR"] * 0.85), neck[1] - math.cos(J["ha"]) * (P["HR"] * 0.85))
    return J


def pun(ctx, style, x, ground, pose=None, s=1.0, face=1, expr="happy", t=0.0, rot=0.0, alpha=1.0, lift=0.0):
    """Draw ปั้น standing on `ground` in the given style. Returns hand/head positions in device space."""
    p = dict(BASE_POSE); p.update(pose or {})
    if style == "paper":                              # stop-motion: 12 fps + jitter
        tq = math.floor(t * 12) / 12; r = rnd_at("pj", int(t * 12))
        rot += (r.random() - 0.5) * 0.03; t = tq
    P = PROP[style]; J = rig(p, P)
    ctx.save(); ctx.translate(x, ground - hip_h(style) * s - lift + p["dy"] * s); ctx.rotate(rot); ctx.scale(face * s, s)
    ctx.push_group()
    {"stick": draw_stick, "paper": draw_paper, "toon": draw_toon}[style](ctx, J, P, expr, t)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    out = {k: ctx.user_to_device(*J[k]) for k in ("rh", "lh", "hc", "neck")}
    ctx.restore()
    return out


# ---- style 1: pencil stickman --------------------------------------------------------------
def jit(pt, t, k, amp=1.6):
    r = rnd_at("boil", int(t * 8), k)
    return (pt[0] + (r.random() - 0.5) * 2 * amp, pt[1] + (r.random() - 0.5) * 2 * amp)


def sketch_line(ctx, pts, t, k, lw=11, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for pas, (w, al) in enumerate(((lw, a), (2.2, a * 0.45))):
        q = [jit(pp, t, (k, pas, i), 1.4 + pas * 2) for i, pp in enumerate(pts)]
        ctx.move_to(*q[0])
        for i in range(1, len(q)):
            m = ((q[i - 1][0] + q[i][0]) / 2, (q[i - 1][1] + q[i][1]) / 2)
            ctx.curve_to(m[0] + (pas * 2), m[1] - pas, m[0], m[1], *q[i])
        ctx.set_source_rgba(*GRAPHITE, al); ctx.set_line_width(w); ctx.stroke()


def draw_stick(ctx, J, P, expr, t):
    HR = P["HR"]
    sketch_line(ctx, [J["hip"], J["lk"], J["lf"]], t, 1, a=0.75)
    sketch_line(ctx, [J["sh"], J["le"], J["lh"]], t, 2, a=0.75)
    sketch_line(ctx, [J["hip"], J["rk"], J["rf"]], t, 3)
    sketch_line(ctx, [J["hip"], J["neck"]], t, 4)
    hc = jit(J["hc"], t, 5, 1.0)
    ctx.arc(*hc, HR, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 0.97); ctx.fill_preserve()
    ctx.set_source_rgba(*GRAPHITE, 1); ctx.set_line_width(9.5); ctx.stroke()
    ctx.arc(hc[0] + 2, hc[1] - 1, HR + 2, 0.3, 5.5); ctx.set_line_width(2); ctx.set_source_rgba(*GRAPHITE, 0.4); ctx.stroke()
    ctx.save(); ctx.translate(*hc); ctx.rotate(J["ha"])
    # signature cowlick curl
    ctx.move_to(-4, -HR + 2); ctx.curve_to(-2, -HR - 26, 22, -HR - 30, 20, -HR - 14); ctx.curve_to(18, -HR - 4, 6, -HR - 8, 8, -HR - 16)
    ctx.set_source_rgba(*GRAPHITE, 1); ctx.set_line_width(6); ctx.stroke()
    flat_face(ctx, HR, expr, t, GRAPHITE)
    ctx.restore()
    # scarf outline (only a pencil outline in the stick world)
    n = J["neck"]
    ctx.move_to(n[0] - 22, n[1] - 4); ctx.curve_to(n[0] - 8, n[1] + 10, n[0] + 12, n[1] + 10, n[0] + 22, n[1] - 4)
    ctx.move_to(n[0] - 14, n[1] + 4); ctx.line_to(n[0] - 30 + math.sin(t * 8) * 4, n[1] + 34)
    ctx.set_line_width(4); ctx.set_source_rgba(*GRAPHITE, 0.85); ctx.stroke()
    sketch_line(ctx, [J["sh"], J["re"], J["rh"]], t, 6)


def flat_face(ctx, HR, expr, t, ink, eye=5.5):
    ctx.set_source_rgba(*ink, 1)
    ex, ey = (HR * 0.1, -HR * 0.1), (HR * 0.55, -HR * 0.1)
    blink = (t % 3.1) < 0.1
    if expr == "shock":
        for e in (ex, ey):
            ctx.arc(e[0], e[1] - 2, eye * 1.9, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgba(*ink, 1); ctx.set_line_width(3); ctx.stroke(); ctx.arc(e[0] + 2, e[1] - 2, eye * 0.7, 0, 6.3); ctx.fill()
        ellipse(ctx, HR * 0.34, HR * 0.45, eye * 1.4, eye * 2); ctx.fill(); return
    for e in (ex, ey):
        if blink: ctx.move_to(e[0] - eye, e[1]); ctx.line_to(e[0] + eye, e[1]); ctx.set_line_width(3); ctx.stroke()
        else: ctx.arc(e[0], e[1], eye, 0, 2 * math.pi); ctx.fill()
    ctx.set_line_width(4.5)
    if expr == "happy":
        ctx.arc(HR * 0.33, HR * 0.14, HR * 0.3, 0.25, math.pi - 0.25); ctx.stroke()
    elif expr == "talk":
        ellipse(ctx, HR * 0.33, HR * 0.33, HR * 0.14, HR * (0.06 + 0.13 * abs(math.sin(t * 15)))); ctx.fill()
    elif expr == "sad":
        ctx.arc(HR * 0.33, HR * 0.55, HR * 0.22, math.pi + 0.5, 2 * math.pi - 0.5); ctx.stroke()
        for e, s in ((ex, 1), (ey, -1)):
            ctx.move_to(e[0] - 9 * s, e[1] - 10); ctx.line_to(e[0] + 8 * s, e[1] - 16); ctx.stroke()


# ---- style 2: paper cut-out ----------------------------------------------------------------
def paper_strip(ctx, pts, w, col):
    def path():
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.save(); ctx.translate(5, 7); path(); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(w + 8); ctx.stroke(); ctx.restore()
    path(); ctx.set_source_rgb(1, 1, 0.98); ctx.set_line_width(w + 8); ctx.stroke()
    path(); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()


def paper_shape(ctx, build, col, border=4.5, shadow=True):
    if shadow:
        ctx.save(); ctx.translate(5, 7); build(); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill(); ctx.restore()
    build(); ctx.set_source_rgb(1, 1, 0.98); ctx.set_line_width(border * 2); ctx.stroke_preserve(); ctx.set_source_rgb(*col); ctx.fill()


def brad(ctx, x, y):
    ctx.arc(x, y, 4.5, 0, 6.3); ctx.set_source_rgb(0.86, 0.68, 0.25); ctx.fill()
    ctx.arc(x - 1.2, y - 1.2, 1.6, 0, 6.3); ctx.set_source_rgb(1, 0.95, 0.7); ctx.fill()


def draw_paper(ctx, J, P, expr, t):
    HR = P["HR"]
    paper_strip(ctx, [J["hip"], J["lk"], J["lf"]], 22, shade(PANTS, 0.8))
    paper_strip(ctx, [J["sh"], J["le"], J["lh"]], 19, shade(SHIRT, 0.8))
    paper_strip(ctx, [J["hip"], J["rk"], J["rf"]], 22, PANTS)
    for f in ("lf", "rf"):
        paper_shape(ctx, lambda f=f: ellipse(ctx, J[f][0] + 8, J[f][1] + 2, 17, 9), SHOE)
    n, hp = J["neck"], J["hip"]
    dx, dy = n[0] - hp[0], n[1] - hp[1]; L = math.hypot(dx, dy); px, py = -dy / L, dx / L
    def torso():
        ctx.move_to(hp[0] + px * 26, hp[1] + py * 26 + 8); ctx.line_to(n[0] + px * 32, n[1] + py * 32)
        ctx.line_to(n[0] - px * 32, n[1] - py * 32); ctx.line_to(hp[0] - px * 26, hp[1] - py * 26 + 8); ctx.close_path()
    paper_shape(ctx, torso, SHIRT)
    paper_shape(ctx, lambda: (ctx.move_to(hp[0] - 26, hp[1] - 4), ctx.line_to(hp[0] + 26, hp[1] - 4),
                              ctx.line_to(hp[0] + 26, hp[1] + 12), ctx.line_to(hp[0] - 26, hp[1] + 12), ctx.close_path()), PANTS, 3, False)
    hc = J["hc"]
    paper_shape(ctx, lambda: (ctx.new_path(), ctx.arc(hc[0], hc[1], HR, 0, 2 * math.pi)), SKIN)
    ctx.save(); ctx.translate(*hc); ctx.rotate(J["ha"])
    def hair():
        ctx.move_to(-HR - 2, -4); ctx.curve_to(-HR, -HR * 1.2, HR, -HR * 1.25, HR + 2, -10)
        for i in range(5): ctx.line_to(HR - i * HR * 0.45, -HR * 0.55 + (8 if i % 2 else -4))
        ctx.close_path()
        ctx.move_to(-4, -HR - 2); ctx.curve_to(-6, -HR - 30, 26, -HR - 34, 22, -HR - 12); ctx.line_to(8, -HR + 4); ctx.close_path()
    paper_shape(ctx, hair, HAIR, 3.5, False)
    flat_face(ctx, HR, expr, t, (0.12, 0.1, 0.12), 6.5)
    for cx in (HR * -0.15, HR * 0.78):
        ctx.arc(cx, HR * 0.3, 8, 0, 6.3); ctx.set_source_rgba(1, 0.45, 0.45, 0.45); ctx.fill()
    ctx.restore()
    flap = math.sin(t * 9) * 6
    def scarf():
        ctx.move_to(n[0] - 34, n[1] - 8); ctx.line_to(n[0] + 34, n[1] - 8); ctx.line_to(n[0] + 30, n[1] + 10)
        ctx.line_to(n[0] - 10, n[1] + 12); ctx.line_to(n[0] - 40 + flap, n[1] + 48); ctx.line_to(n[0] - 56 + flap, n[1] + 40)
        ctx.line_to(n[0] - 34, n[1] + 10); ctx.close_path()
    paper_shape(ctx, scarf, SCARF, 3.5)
    paper_strip(ctx, [J["sh"], J["re"], J["rh"]], 19, SHIRT)
    for h in ("lh", "rh"): paper_shape(ctx, lambda h=h: (ctx.new_path(), ctx.arc(J[h][0], J[h][1], 11, 0, 6.3)), SKIN, 3, False)
    for k in ("sh", "hip"): brad(ctx, *J[k])


# ---- style 3: 3D toon ----------------------------------------------------------------------
LIGHT = (-0.55, -0.8)


def tube(ctx, pts, w, col):
    """Fake cylinder: dark core, lit body offset toward the key light, soft highlight."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, (ww, c, a, off) in enumerate(((w, shade(col, 0.62), 1, 0), (w * 0.8, col, 1, 0.1),
                                         (w * 0.42, tint(col, 0.25), 0.9, 0.2), (w * 0.14, tint(col, 0.7), 0.7, 0.28))):
        ox, oy = LIGHT[0] * w * off, LIGHT[1] * w * off
        ctx.move_to(pts[0][0] + ox, pts[0][1] + oy)
        for q in pts[1:]: ctx.line_to(q[0] + ox, q[1] + oy)
        ctx.set_source_rgba(*c, a); ctx.set_line_width(ww); ctx.stroke()


def sphere(ctx, x, y, r, col, spec=0.55, rim=True):
    g = cairo.RadialGradient(x + LIGHT[0] * r * 0.45, y + LIGHT[1] * r * 0.45, r * 0.05, x, y, r * 1.02)
    g.add_color_stop_rgb(0, *tint(col, 0.35)); g.add_color_stop_rgb(0.55, *col); g.add_color_stop_rgb(1, *shade(col, 0.6))
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    if rim:
        ctx.arc(x, y, r - 1.5, -0.9, 1.1); ctx.set_source_rgba(0.75, 0.9, 1, 0.55); ctx.set_line_width(3); ctx.stroke()
    if spec:
        ctx.set_source(radial(ctx, x - r * 0.38, y - r * 0.45, r * 0.28, [(0, (1, 1, 1), spec), (1, (1, 1, 1), 0)]))
        ctx.arc(x - r * 0.38, y - r * 0.45, r * 0.28, 0, 6.3); ctx.fill()


def toon_eye(ctx, x, y, s, t, look=(2, 0), expr="happy"):
    blink = (t % 3.3) < 0.11 or expr == "sad" and (t % 1.7) < 0.08
    ry = 3 if blink else (24 if expr == "shock" else 20) * s
    ellipse(ctx, x, y, 16 * s, ry)
    g = cairo.LinearGradient(0, y - ry, 0, y + ry); g.add_color_stop_rgb(0, 0.78, 0.78, 0.84); g.add_color_stop_rgb(0.35, 1, 1, 1)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.25, 0.15, 0.12, 0.8); ctx.set_line_width(2); ctx.stroke()
    if blink: return
    ix, iy = x + look[0], y + look[1] + 2
    ctx.save(); ellipse(ctx, x, y, 16 * s, ry); ctx.clip()
    g = cairo.RadialGradient(ix, iy + 4, 1, ix, iy, 12 * s)
    g.add_color_stop_rgb(0, 0.62, 0.38, 0.16); g.add_color_stop_rgb(0.75, 0.38, 0.2, 0.08); g.add_color_stop_rgb(1, 0.15, 0.07, 0.03)
    ctx.arc(ix, iy, 12 * s, 0, 6.3); ctx.set_source(g); ctx.fill()
    ctx.arc(ix, iy, 6 * s, 0, 6.3); ctx.set_source_rgb(0.05, 0.03, 0.03); ctx.fill()
    ctx.arc(ix - 4 * s, iy - 5 * s, 3.6 * s, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(ix + 4 * s, iy + 4 * s, 1.7 * s, 0, 6.3); ctx.fill()
    ctx.restore()


def draw_toon(ctx, J, P, expr, t):
    HR = P["HR"]
    tube(ctx, [J["hip"], J["lk"], J["lf"]], 26, shade(PANTS, 0.85))
    tube(ctx, [J["sh"], J["le"], J["lh"]], 22, shade(SHIRT, 0.85))
    sphere(ctx, *J["lh"], 12, shade(SKIN, 0.9), 0.3, False)
    tube(ctx, [J["hip"], J["rk"], J["rf"]], 26, PANTS)
    for f in ("lf", "rf"):
        x, y = J[f][0] + 9, J[f][1] + 4
        ellipse(ctx, x, y, 20, 12)
        g = cairo.LinearGradient(0, y - 12, 0, y + 12); g.add_color_stop_rgb(0, *tint(SHOE, 0.3)); g.add_color_stop_rgb(1, *shade(SHOE, 0.6))
        ctx.set_source(g); ctx.fill()
        ellipse(ctx, x - 6, y - 6, 7, 3); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    tube(ctx, [J["hip"], ((J["hip"][0] + J["neck"][0]) / 2, (J["hip"][1] + J["neck"][1]) / 2 - 4), J["neck"]], 70, SHIRT)
    tube(ctx, [(J["hip"][0] - 1, J["hip"][1] - 6), (J["hip"][0] + 1, J["hip"][1] + 4)], 62, PANTS)
    n = J["neck"]; flap = math.sin(t * 7) * 5
    tube(ctx, [(n[0] - 26, n[1] + 2), (n[0], n[1] + 9), (n[0] + 26, n[1] + 2)], 22, SCARF)
    tube(ctx, [(n[0] - 18, n[1] + 8), (n[0] - 30 + flap, n[1] + 30), (n[0] - 36 + flap * 1.5, n[1] + 52)], 16, shade(SCARF, 0.9))
    hc = J["hc"]
    ellipse(ctx, hc[0] + 4, hc[1] + HR * 0.85, HR * 0.6, HR * 0.18); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()  # AO under chin
    sphere(ctx, hc[0] - HR * 0.78, hc[1] + 4, 13, shade(SKIN, 0.95), 0.2, False)          # ear
    sphere(ctx, *hc, HR, SKIN, 0.35)
    ctx.save(); ctx.translate(*hc); ctx.rotate(J["ha"])
    # hair cap + curl
    ctx.save(); ctx.arc(0, 0, HR + 0.5, 0, 6.3); ctx.clip()
    ctx.move_to(-HR - 5, 4); ctx.curve_to(-HR, -HR * 1.3, HR * 1.1, -HR * 1.35, HR + 5, -HR * 0.25)
    for i in range(6): ctx.curve_to(HR - i * 18 + 6, -HR * 0.32 - 10, HR - i * 18 - 6, -HR * 0.38 + 6, HR - (i + 1) * 18, -HR * 0.35 - (i % 2) * 8)
    ctx.close_path()
    g = cairo.LinearGradient(-HR * 0.6, -HR, HR * 0.5, -HR * 0.1); g.add_color_stop_rgb(0, *tint(HAIR, 0.3)); g.add_color_stop_rgb(1, *shade(HAIR, 0.7))
    ctx.set_source(g); ctx.fill(); ctx.restore()
    tube(ctx, [(-2, -HR + 6), (-6, -HR - 22), (16, -HR - 32), (24, -HR - 18), (12, -HR - 12)], 13, HAIR)
    # eyes / brows / nose / cheeks / mouth
    look = (3, 0) if expr != "sad" else (0, 4)
    for ex in (-HR * 0.02, HR * 0.5): toon_eye(ctx, ex, -HR * 0.08, 1.0, t, look, expr)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*shade(HAIR, 0.7)); ctx.set_line_width(6)
    by = -HR * 0.48 - (6 if expr == "shock" else 0)
    for ex, sgn in ((-HR * 0.02, 1), (HR * 0.5, -1)):
        tilt = 5 * sgn if expr == "sad" else 0
        ctx.move_to(ex - 13, by + tilt); ctx.curve_to(ex - 4, by - 6, ex + 4, by - 6, ex + 13, by - tilt); ctx.stroke()
    for cx in (-HR * 0.3, HR * 0.8):
        ctx.set_source(radial(ctx, cx, HR * 0.3, 16, [(0, (1, 0.4, 0.4), 0.55), (1, (1, 0.4, 0.4), 0)]))
        ctx.arc(cx, HR * 0.3, 16, 0, 6.3); ctx.fill()
    sphere(ctx, HR * 0.3, HR * 0.17, 8.5, shade(SKIN, 0.95), 0.6, False)
    mx, my = HR * 0.24, HR * 0.47
    if expr == "talk":
        o = 4 + 10 * abs(math.sin(t * 15))
        ellipse(ctx, mx, my, 13, o); ctx.set_source_rgb(0.42, 0.08, 0.1); ctx.fill()
        ctx.save(); ellipse(ctx, mx, my, 13, o); ctx.clip(); ellipse(ctx, mx, my + o * 0.7, 9, o * 0.5); ctx.set_source_rgb(1, 0.5, 0.55); ctx.fill(); ctx.restore()
    elif expr == "happy":
        ctx.move_to(mx - 16, my - 4); ctx.curve_to(mx - 10, my + 14, mx + 10, my + 14, mx + 16, my - 4); ctx.close_path()
        ctx.set_source_rgb(0.42, 0.08, 0.1); ctx.fill_preserve(); ctx.save(); ctx.clip()
        ellipse(ctx, mx, my + 9, 9, 5); ctx.set_source_rgb(1, 0.5, 0.55); ctx.fill(); ctx.rectangle(mx - 16, my - 6, 32, 5); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()
    elif expr == "shock":
        ellipse(ctx, mx, my + 2, 9, 13); ctx.set_source_rgb(0.42, 0.08, 0.1); ctx.fill()
    else:
        ctx.arc(mx, my + 12, 12, math.pi + 0.6, 2 * math.pi - 0.6); ctx.set_source_rgb(0.42, 0.08, 0.1); ctx.set_line_width(4.5); ctx.stroke()
    ctx.restore()
    tube(ctx, [J["sh"], J["re"], J["rh"]], 22, SHIRT)
    sphere(ctx, *J["rh"], 12.5, SKIN, 0.4, False)


# ---------------------------------------------------------------- magic pencil (sidekick)
def pencil(ctx, style, x, y, rot=0.0, s=1.0, t=0.0, expr="happy", alpha=1.0):
    if style == "paper": t = math.floor(t * 12) / 12
    ctx.save(); ctx.translate(x, y + math.sin(t * 3) * 6); ctx.rotate(rot + math.sin(t * 2.2) * 0.06); ctx.scale(s, s)
    ctx.push_group()
    L, w = 150, 34
    parts = [("eraser", -L / 2 - 26, -L / 2, hexc("ff8fab")), ("band", -L / 2, -L / 2 + 14, (0.75, 0.75, 0.8)),
             ("body", -L / 2 + 14, L / 2, hexc("ffc93c"))]
    def tip_path():
        ctx.move_to(L / 2, -w / 2); ctx.line_to(L / 2 + 40, 0); ctx.line_to(L / 2, w / 2); ctx.close_path()
    if style == "paper":
        ctx.save(); ctx.translate(5, 7); ctx.rectangle(-L / 2 - 26, -w / 2, L + 26, w); tip_path(); ctx.set_source_rgba(0, 0, 0, .22); ctx.fill(); ctx.restore()
    for name, a, b, c in parts:
        rrect(ctx, a, -w / 2, b - a, w, 8 if name == "eraser" else 1)
        if style == "toon":
            g = cairo.LinearGradient(0, -w / 2, 0, w / 2); g.add_color_stop_rgb(0, *tint(c, 0.4)); g.add_color_stop_rgb(0.45, *c); g.add_color_stop_rgb(1, *shade(c, 0.6)); ctx.set_source(g)
        else:
            ctx.set_source_rgb(*c)
        ctx.fill_preserve()
        if style == "paper": ctx.set_source_rgb(1, 1, .98); ctx.set_line_width(6); ctx.stroke()
        elif style == "stick": ctx.set_source_rgba(*GRAPHITE, 1); ctx.set_line_width(4); ctx.stroke()
        else: ctx.new_path()
    tip_path(); ctx.set_source_rgb(*hexc("f1d3a8")); ctx.fill()
    ctx.move_to(L / 2 + 26, -6); ctx.line_to(L / 2 + 40, 0); ctx.line_to(L / 2 + 26, 6); ctx.close_path(); ctx.set_source_rgb(*GRAPHITE); ctx.fill()
    if style != "toon":
        tip_path(); ctx.set_source_rgba(*GRAPHITE, 0.9 if style == "stick" else 0); ctx.set_line_width(3); ctx.stroke()
    if style == "toon":
        ctx.rectangle(-L / 2 + 14, -w / 2 + 4, L - 14, 4); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    # face
    for ex in (8, 34):
        ellipse(ctx, ex, -2, 7, 9); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(ex + 2, -1, 4, 0, 6.3); ctx.set_source_rgb(0.1, 0.08, 0.1); ctx.fill()
        ctx.arc(ex + 0.5, -3, 1.5, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.set_source_rgb(0.35, 0.1, 0.1)
    if expr == "talk": ellipse(ctx, 21, 10, 6, 2 + 4 * abs(math.sin(t * 15))); ctx.fill()
    else: ctx.arc(21, 6, 6, 0.3, math.pi - 0.3); ctx.set_line_width(3); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    tipdev = ctx.user_to_device(L / 2 + 40, 0)
    ctx.restore()
    # magic sparkles
    for k in range(5):
        ph = (t * 1.4 + k / 5) % 1
        sx = x - math.cos(rot) * (90 + ph * 60) + math.sin(k * 7) * 30; sy = y - math.sin(rot) * (90 + ph * 60) + math.cos(k * 5) * 30 - ph * 30
        star(ctx, sx, sy, 7 * (1 - ph) + 2, (1, 0.9, 0.4), alpha * (1 - ph))
    return tipdev


def star(ctx, x, y, r, col, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.move_to(0, -r)
    for i in range(1, 8):
        rr = r if i % 2 == 0 else r * 0.38; ang = -math.pi / 2 + i * math.pi / 4
        ctx.line_to(math.cos(ang) * rr, math.sin(ang) * rr)
    ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()


# ---------------------------------------------------------------- backgrounds
X0, X1 = -420, W + 420


def bg_stick(ctx, t):
    ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.set_source_rgb(0.985, 0.975, 0.93); ctx.fill()
    ctx.set_line_width(2)
    for y in range(-380, H + 400, 44):
        ctx.move_to(X0, y); ctx.line_to(X1, y); ctx.set_source_rgba(0.45, 0.62, 0.85, 0.45); ctx.stroke()
    ctx.move_to(96, -400); ctx.line_to(96, H + 400); ctx.set_source_rgba(0.9, 0.3, 0.35, 0.6); ctx.set_line_width(3); ctx.stroke()
    for y in (260, 640, 1020):
        ctx.arc(42, y, 15, 0, 6.3); ctx.set_source_rgb(0.86, 0.85, 0.82); ctx.fill()
    # doodles
    sun = jit((585, 215), t, "sun", 1)
    ctx.arc(*sun, 46, 0, 6.3); ctx.set_source_rgba(*GRAPHITE, 1); ctx.set_line_width(5); ctx.stroke()
    for i in range(10):
        a = i * math.pi / 5 + t * 0.3
        ctx.move_to(sun[0] + math.cos(a) * 62, sun[1] + math.sin(a) * 62); ctx.line_to(sun[0] + math.cos(a) * 84, sun[1] + math.sin(a) * 84)
    ctx.stroke()
    ctx.arc(sun[0] - 14, sun[1] - 8, 4, 0, 6.3); ctx.arc(sun[0] + 14, sun[1] - 8, 4, 0, 6.3); ctx.fill()
    ctx.arc(sun[0], sun[1] + 6, 18, 0.3, 2.84); ctx.stroke()
    for cx, cy in ((210, 330), (470, 430)):
        c = jit((cx, cy), t, ("cl", cx), 1)
        for dx, r in ((-38, 26), (0, 38), (40, 28)):
            ctx.new_sub_path(); ctx.arc(c[0] + dx, c[1], r, math.pi, 2 * math.pi)
        ctx.move_to(c[0] - 64, c[1]); ctx.line_to(c[0] + 68, c[1]); ctx.set_line_width(4); ctx.stroke()
    # ground: sketched line + hatching
    sketch_line(ctx, [(X0, GROUND + 4), (W / 2, GROUND), (X1, GROUND + 3)], t, "g", 6)
    ctx.set_line_width(2.5)
    for i in range(-10, 40):
        x = i * 34 + 10; ctx.move_to(x, GROUND + 14); ctx.line_to(x - 18, GROUND + 34)
    ctx.set_source_rgba(*GRAPHITE, 0.35); ctx.stroke()
    text(ctx, "การบ้าน วิชาศิลปะ", 400, 120, 34, 1, -0.03, 0.55, (70, 90, 150), (255, 255, 255), 0)


_paper_tex = None
def paper_texture():
    global _paper_tex
    if _paper_tex is None:
        rng = np.random.default_rng(3)
        n = rng.standard_normal((400, 300)); im = Image.fromarray(((n * 18 + 128).clip(0, 255)).astype(np.uint8))
        im = im.resize((1560, 2080), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.2))
        a = np.array(im, np.float32)
        rgba = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
        rgba[..., 3] = (np.abs(a - 128) * 1.1).clip(0, 60).astype(np.uint8)
        rgba[..., :3] = np.where((a > 128)[..., None], 255, 60).astype(np.uint8)
        _paper_tex = pil_to_surface(Image.fromarray(rgba, "RGBA"))
    return _paper_tex


def bg_paper(ctx, t, wind=0.0):
    tq = math.floor(t * 12) / 12
    ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.set_source_rgb(*hexc("a8dadc")); ctx.fill()
    sun = (560, 230)
    for i in range(12):
        a = i * math.pi / 6 + math.floor(t * 4) * 0.08
        paper_shape(ctx, lambda a=a: (ctx.move_to(sun[0] + math.cos(a - 0.12) * 80, sun[1] + math.sin(a - 0.12) * 80),
                                      ctx.line_to(sun[0] + math.cos(a) * 125, sun[1] + math.sin(a) * 125),
                                      ctx.line_to(sun[0] + math.cos(a + 0.12) * 80, sun[1] + math.sin(a + 0.12) * 80), ctx.close_path()), hexc("ffd166"), 3)
    paper_shape(ctx, lambda: (ctx.new_path(), ctx.arc(*sun, 78, 0, 6.3)), hexc("ffb703"))
    for k, (cx, cy) in enumerate(((180, 300), (430, 430), (720, 360))):
        bx = cx + math.sin(tq * 0.8 + k) * 14 + wind * 260
        paper_shape(ctx, lambda bx=bx, cy=cy: (ctx.new_path(), [ctx.arc(bx + dx, cy, r, math.pi, 2 * math.pi) for dx, r in ((-46, 32), (0, 48), (48, 34))],
                                               ctx.close_path()), (1, 1, 1), 2)
    hills = [("8ecae6", 690, 0.006, 70, 0), ("74c69d", 760, 0.009, 60, 1.3), ("52b788", 830, 0.012, 45, 2.1)]
    for col, base, f, amp, ph in hills:
        def hill(base=base, f=f, amp=amp, ph=ph):
            ctx.move_to(X0, H + 400)
            for x in range(X0, X1 + 1, 20): ctx.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * f + ph)))
            ctx.line_to(X1, H + 400); ctx.close_path()
        paper_shape(ctx, hill, hexc(col), 3)
    for x in (-60, 120, 610, 790):
        paper_shape(ctx, lambda x=x: ctx.rectangle(x - 9, GROUND - 120, 18, 120), hexc("9c6644"), 3)
        paper_shape(ctx, lambda x=x: (ctx.move_to(x, GROUND - 250), ctx.line_to(x + 62, GROUND - 100), ctx.line_to(x - 62, GROUND - 100), ctx.close_path()), hexc("2d6a4f"), 3)
    paper_shape(ctx, lambda: (ctx.move_to(X0, GROUND), [ctx.line_to(x, GROUND + (5 if (x // 30) % 2 else -3)) for x in range(X0, X1, 30)],
                              ctx.line_to(X1, H + 400), ctx.line_to(X0, H + 400), ctx.close_path()), hexc("b7e4c7"), 3)
    for x in range(-100, 860, 95):
        star(ctx, x + 20, GROUND + 70 + (x % 3) * 30, 11, hexc("f4a261"), 0.9)
    ctx.set_source_surface(paper_texture(), X0 - 200, -500); ctx.paint_with_alpha(0.55)


_toon_bg = None
def toon_backdrop():
    """Pre-rendered background, blurred once for a shallow depth-of-field look."""
    global _toon_bg
    if _toon_bg is None:
        Wb, Hb = X1 - X0, H + 800
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wb, Hb); c = cairo.Context(s); c.translate(-X0, 400)
        g = cairo.LinearGradient(0, -400, 0, GROUND); g.add_color_stop_rgb(0, *hexc("5fa8ff")); g.add_color_stop_rgb(0.7, *hexc("bfe3ff")); g.add_color_stop_rgb(1, *hexc("ffe8c7"))
        c.rectangle(X0, -400, Wb, Hb); c.set_source(g); c.fill()
        for k, (col, base, amp, f) in enumerate((("8fc7a0", 720, 90, 0.005), ("6db37f", 800, 60, 0.008))):
            g = cairo.LinearGradient(0, base - amp, 0, GROUND); g.add_color_stop_rgb(0, *tint(hexc(col), 0.2)); g.add_color_stop_rgb(1, *shade(hexc(col), 0.8))
            c.move_to(X0, GROUND + 50)
            for x in range(X0, X1 + 1, 10): c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * f + k * 2)))
            c.line_to(X1, GROUND + 50); c.close_path(); c.set_source(g); c.fill()
        rng = np.random.default_rng(7)
        for x in range(X0 + 40, X1, 115):
            y = 760 + rng.random() * 50; r = 40 + rng.random() * 25
            c.rectangle(x - 7, y, 14, 90); c.set_source_rgb(*hexc("7a5230")); c.fill()
            sphere(c, x, y - 10, r, hexc("3f9e5a"), 0.15, False)
        hx = 520
        c.rectangle(hx, 640, 130, 140); c.set_source_rgb(*hexc("f4e1c1")); c.fill()
        c.move_to(hx - 20, 645); c.line_to(hx + 65, 570); c.line_to(hx + 150, 645); c.close_path(); c.set_source_rgb(*hexc("e76f51")); c.fill()
        c.rectangle(hx + 50, 700, 34, 80); c.set_source_rgb(*hexc("8d5a3b")); c.fill()
        s.flush()
        im = Image.frombuffer("RGBA", (Wb, Hb), bytes(s.get_data()), "raw", "BGRA", 0, 1).filter(ImageFilter.GaussianBlur(7))
        _toon_bg = pil_to_surface(im)
    return _toon_bg


def bg_toon(ctx, t, dent=0.0, shadow_x=360, shadow_lift=0.0):
    ctx.set_source_surface(toon_backdrop(), X0, -400); ctx.paint()
    # god rays
    for i in range(4):
        ctx.move_to(-100 + i * 90, -100); ctx.line_to(60 + i * 140, -100); ctx.line_to(520 + i * 160, 1000); ctx.line_to(380 + i * 120, 1000); ctx.close_path()
        ctx.set_source_rgba(1, 0.97, 0.85, 0.06 + 0.02 * math.sin(t + i)); ctx.fill()
    g = cairo.LinearGradient(0, GROUND - 40, 0, H + 200)
    g.add_color_stop_rgb(0, *hexc("8bd17c")); g.add_color_stop_rgb(0.25, *hexc("6cbf5f")); g.add_color_stop_rgb(1, *hexc("3e8e3e"))
    ctx.move_to(X0, GROUND - 30); ctx.curve_to(100, GROUND - 46, 600, GROUND - 46, X1, GROUND - 30); ctx.line_to(X1, H + 400); ctx.line_to(X0, H + 400); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    rng = np.random.default_rng(11)
    for i in range(70):
        x = X0 + rng.random() * (X1 - X0); y = GROUND + 10 + rng.random() * 380
        ctx.move_to(x, y); ctx.curve_to(x + 2, y - 10, x + 5 + math.sin(t * 2 + i) * 3, y - 16, x + 6 + math.sin(t * 2 + i) * 4, y - 22)
        ctx.set_source_rgba(*tint(hexc("4caf50"), rng.random() * 0.4), 0.9); ctx.set_line_width(3); ctx.stroke()
    if dent > 0:
        ellipse(ctx, shadow_x, GROUND + 8, 120 * dent, 26 * dent); ctx.set_source_rgba(0.2, 0.3, 0.15, 0.55); ctx.fill()
        ctx.set_line_width(4); ctx.set_source_rgba(0.18, 0.22, 0.12, 0.8)
        for k in range(7):
            a = k * math.pi / 3.5 + 0.2; r1, r2 = 110 * dent, (170 + 40 * (k % 2)) * dent
            ctx.move_to(shadow_x + math.cos(a) * r1, GROUND + 8 + math.sin(a) * r1 * 0.22)
            ctx.line_to(shadow_x + math.cos(a + 0.15) * (r1 + r2) / 2, GROUND + 8 + math.sin(a + 0.15) * (r1 + r2) / 2 * 0.22)
            ctx.line_to(shadow_x + math.cos(a) * r2, GROUND + 8 + math.sin(a) * r2 * 0.22); ctx.stroke()
    k = 1 / (1 + shadow_lift / 120)
    ctx.set_source(radial(ctx, shadow_x, GROUND + 6, 90 * k, [(0, (0.05, 0.15, 0.05), 0.55 * k), (1, (0.05, 0.15, 0.05), 0)]))
    ctx.save(); ctx.translate(shadow_x, GROUND + 6); ctx.scale(1, 0.22); ctx.translate(-shadow_x, -(GROUND + 6))
    ctx.arc(shadow_x, GROUND + 6, 90 * k, 0, 6.3); ctx.fill(); ctx.restore()
    for i in range(9):   # bokeh
        bx = (i * 97 + t * 12) % 900 - 90; by = 180 + (i * 211) % 520 + math.sin(t + i) * 10
        ctx.set_source(radial(ctx, bx, by, 26, [(0, (1, 1, 0.9), 0.22), (0.8, (1, 1, 0.9), 0.12), (1, (1, 1, 0.9), 0)]))
        ctx.arc(bx, by, 26, 0, 6.3); ctx.fill()


def vignette(ctx, a=0.35):
    ctx.set_source(radial(ctx, W / 2, H * 0.45, H * 0.75, [(0.55, (0, 0, 0), 0), (1, (0, 0, 0), a)]))
    ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.fill()


BG = {"stick": bg_stick, "paper": bg_paper, "toon": bg_toon}
STYLE_LABEL = {"stick": "STICKMAN", "paper": "PAPER", "toon": "3D TOON"}
STYLES = ["stick", "paper", "toon"]


# ---------------------------------------------------------------- transitions
SCRIB_COLS = [hexc(h) for h in ("ff8c42", "2a9d8f", "ffd166", "ef476f", "118ab2", "06d6a0")]
def scribble_cover(ctx, u):
    """Pencil scribble that fills the frame stroke by stroke (u: 0 -> 1)."""
    if u <= 0: return
    N = 14; ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for i in range(N):
        v = clamp(u * N - i)
        if v <= 0: break
        r = rnd_at("scr", i); y = -120 + i * 110
        pts = [(X0 + 200 + k * 80, y + (60 if k % 2 else -60) + r.random() * 30) for k in range(int(4 + v * 10))]
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        ctx.set_source_rgb(*SCRIB_COLS[i % len(SCRIB_COLS)]); ctx.set_line_width(170); ctx.stroke()


def burst(ctx, t, x=W / 2, y=700, dur=0.6):
    u = seg(t, 0, dur)
    if u >= 1: return
    ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.set_source_rgba(1, 1, 1, (1 - u) ** 2); ctx.fill()
    for k in range(14):
        a = k * math.pi / 7 + 0.2; d = 60 + ease_out(u) * 420
        star(ctx, x + math.cos(a) * d, y + math.sin(a) * d * 1.2, 20 * (1 - u) + 4, (1, 0.85, 0.3), 1 - u, u * 4)


# ---------------------------------------------------------------- scenes (director skill)
def sc_hook(ctx, t, S):
    A, Z = S["A"], S["Z"]
    ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.set_source_rgb(*hexc("1d1b2f")); ctx.fill()
    panels(ctx, t, [A["h1"] + 0.1, A["h1"] + 0.55, A["h1"] + 1.0], talk=("toon" if talking(S, t, "h2") else None),
           qmark=True)
    tt = back_out(seg(t, 0.0, 0.35))
    text(ctx, "ปั้น ข้ามมิติ", W / 2, 66, 66, tt, -0.04, 1, (255, 214, 10), (40, 20, 80), 9)
    return 1.0, W / 2, H / 2, 0.6 * (1 - seg(t, A["h1"] + 1.0, A["h1"] + 1.25)) * (t > A["h1"] + 1.0)


def panels(ctx, t, appear, talk=None, qmark=False, nums_at=None, wave=False):
    PH, PW, top = 238, 640, 128
    for i, st in enumerate(STYLES):
        u = back_out(seg(t, appear[i], appear[i] + 0.3))
        if u <= 0.001: continue
        y0 = top + i * (PH + 12); cx, cy = W / 2, y0 + PH / 2
        ctx.save(); ctx.translate(cx, cy); ctx.scale(max(u, 0.01), max(u, 0.01)); ctx.rotate((1 - u) * (0.2 if i % 2 else -0.2)); ctx.translate(-cx, -cy)
        rrect(ctx, 40 - 6, y0 - 6, PW + 12, PH + 12, 30); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.save(); rrect(ctx, 40, y0, PW, PH, 24); ctx.clip()
        k = PH / 430; ctx.translate(cx, cy); ctx.scale(k, k); ctx.translate(-360, -712)
        if st == "toon": BG[st](ctx, t, shadow_x=430)
        else: BG[st](ctx, t)
        expr = "talk" if talk == st else "happy"
        pose = p_wave(t + i) if wave else p_dance(t, 120, i, 0.5) if nums_at and t > nums_at[i] else p_stand(t + i)
        pun(ctx, st, 430, GROUND, pose, 1.0 if st != "toon" else 1.15, 1, expr, t + i)
        ctx.restore()
        lbl = STYLE_LABEL[st]
        text(ctx, lbl, 40 + 118, y0 + 34, 30, 1, 0, 1, (255, 255, 255), (30, 30, 40), 6)
        n_u = back_out(seg(t, nums_at[i], nums_at[i] + 0.25)) if nums_at else (1.0 if not qmark else 0)
        if n_u > 0:
            ctx.arc(110, cy + 20, 52 * n_u, 0, 6.3); ctx.set_source_rgb(*hexc("ffd60a")); ctx.fill_preserve()
            ctx.set_source_rgb(0.1, 0.1, 0.15); ctx.set_line_width(6); ctx.stroke()
            text(ctx, str(i + 1), 110, cy + 16, 66, n_u, 0, 1, (30, 30, 40), (255, 255, 255), 0)
        ctx.restore()
    if qmark:
        u = back_out(seg(t, appear[2] + 0.35, appear[2] + 0.6))
        text(ctx, "?", 645, 400, 130, u, 0.2 + math.sin(t * 6) * 0.1, 1, (255, 214, 10), (40, 20, 80), 10)


def sc_stick(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    bg_stick(ctx, t)
    walk_end = A["s1"] + 1.3
    if t < walk_end:
        x = lerp(-80, 330, ease_out(seg(t, 0, walk_end))); pose = p_walk(t, 1.8)
    else:
        x = 330; pose = p_wave(t) if talking(S, t, "s1") else p_stand(t)
    expr = "happy"
    if talking(S, t, "s2"):
        expr = "talk"; pose = dict(ra1=0.6, ra2=-2.2, la1=-0.6, la2=2.2, head=0.12 * math.sin(t * 6))
    elif A["s2"] <= t < A["s3"]: expr = "sad"
    elif t >= A["s3"]: expr = "shock" if t > A["s4"] else "happy"
    pun(ctx, "stick", x, GROUND, pose, 1.0, 1, expr, t)
    if t > A["s3"] - 0.2:
        u = back_out(seg(t, A["s3"] - 0.2, A["s3"] + 0.25))
        if t < A["s4"]:
            pencil(ctx, "stick", 560, lerp(-200, 470, u), -0.5, 1.0, t, "talk" if talking(S, t, "s3") else "happy")
        else:   # scribbling frenzy
            v = t - A["s4"]; px = 360 + math.sin(v * 13) * 230; py = 560 + math.sin(v * 7.3) * 230
            pencil(ctx, "stick", px, py, 0.9 + math.sin(v * 13) * 0.3, 1.0, t)
    if t > A["s4"] + 0.4:
        scribble_cover(ctx, seg(t, A["s4"] + 0.4, D))
    if t < A["s2"]: return 1.0, W / 2, 640, 0
    if t < A["s3"]: return 1.45, 330, 690, 0                       # punch-in on the complaint
    return 1.0 + 0.1 * seg(t, A["s4"], D), W / 2, 640, 0.25 * (t > A["s4"])


def sc_paper(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    fan_on = seg(t, A["p3"] + 0.6, A["p3"] + 0.9)
    bg_paper(ctx, t, wind=fan_on * seg(t, A["p3"] + 0.6, D))
    blow = seg(t, A["p4"] - 0.15, D)
    lift = ease_out(blow) * 520; x = 360 + blow * 150 + math.sin(t * 7) * 25 * blow
    rot = blow * (0.6 + math.sin(t * 9) * 0.5)
    expr = "talk" if talking(S, t, "p2") or talking(S, t, "p4") else ("shock" if t > A["p3"] + 0.8 else "happy")
    pose = (p_dance(t, 120, 0, 0.5) if talking(S, t, "p2") else
            dict(P_SHOCK) if blow > 0 else p_stand(t))
    pop_u = back_out(seg(t, A["p1"] + 0.1, A["p1"] + 0.45))
    if pop_u > 0:
        pun(ctx, "paper", x, GROUND, pose, pop_u, 1, expr, t, rot, 1, lift)
    if fan_on > 0:   # paper fan on the left
        fx, fy = 70, GROUND - 160
        paper_shape(ctx, lambda: ctx.rectangle(fx - 10, fy, 20, 160), hexc("6c757d"), 3)
        tq = math.floor(t * 12) / 12
        for b in range(4):
            a = tq * 14 + b * math.pi / 2
            paper_shape(ctx, lambda a=a: (ctx.save(), ctx.translate(fx, fy), ctx.rotate(a), ctx.scale(1, 0.4),
                                          ctx.arc(55, 0, 48, 0, 6.3), ctx.restore()), hexc("e63946"), 3)
        paper_shape(ctx, lambda: (ctx.new_path(), ctx.arc(fx, fy, 14, 0, 6.3)), hexc("ffd166"), 3)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(5):
            ph = (t * 1.8 + k * 0.23) % 1; yy = fy - 80 + k * 45
            ctx.move_to(fx + 80 + ph * 500, yy); ctx.line_to(fx + 160 + ph * 500, yy + math.sin(ph * 6) * 10)
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph) * fan_on); ctx.set_line_width(7); ctx.stroke()
    if t > A["p5"] - 0.2:
        u = back_out(seg(t, A["p5"] - 0.2, A["p5"] + 0.2))
        pencil(ctx, "paper", lerp(900, 480, u), 330, 2.6, 1.0, t, "talk" if talking(S, t, "p5") else "happy")
    if t < 0.5: scribble_cover(ctx, 1 - seg(t, 0, 0.45))
    if t > D - 0.2:
        ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.set_source_rgba(1, 1, 1, seg(t, D - 0.2, D)); ctx.fill()
    if t < A["p3"]: return 1.0 + 0.25 * seg(t, A["p2"], A["p3"]), W / 2, 700, 0
    if blow > 0: return 1.0, W / 2, 600 - lift * 0.3, 0.15
    return 1.0, W / 2, 640, 0


def sc_toon(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    tj = A["t3"] + 0.9; land = A["t4"] + 0.15
    if t < tj - 0.35:
        lift, pose = 0, (p_stand(t) if not talking(S, t, "t2") else dict(ra1=1.5, ra2=-0.4 + 0.2 * math.sin(t * 9), la1=-0.3, la2=0.3, head=0.12 * math.sin(t * 5)))
    elif t < tj:
        lift, pose = 0, dict(torso=0.3, rl1=0.9, rl2=-1.6, ll1=0.7, ll2=-1.5, ra1=-0.6, la1=-0.4, dy=22)
    elif t < land:
        u = seg(t, tj, land); lift = math.sin(u * math.pi) * 60 if u < 0.6 else max(0, (1 - u) / 0.4) * 50
        pose = P_JUMP
    else:
        lift = -14 * ease_out(seg(t, land, land + 0.1)); pose = dict(torso=0.15, rl1=0.6, rl2=-1.0, ll1=0.4, ll2=-0.9, ra1=-0.8, la1=0.8, dy=10)
        if t > A["t5"]: pose = dict(ra1=0.3, ra2=-2.4, la1=0.2, head=0.2, dy=12)
    dent = ease_out(seg(t, land, land + 0.15))
    bg_toon(ctx, t, dent, 360, max(0, lift))
    expr = "talk" if talking(S, t, "t1") and False or talking(S, t, "t2") or talking(S, t, "t5") else "happy"
    if land <= t < A["t5"]: expr = "shock"
    if t > Z["t5"]: expr = "sad"
    pun(ctx, "toon", 360, GROUND, pose, 1.25, 1, expr, t, 0, 1, lift)
    if land <= t < land + 0.7:   # dust puffs
        u = seg(t, land, land + 0.7)
        for k in range(8):
            a = math.pi + k * math.pi / 7; d = 40 + u * 170
            sphere(ctx, 360 + math.cos(a) * d * 1.3, GROUND - 10 + math.sin(a) * d * 0.3, 28 * (1 - u) + 4, (0.92, 0.88, 0.8), 0.2, False)
    if talking(S, t, "t2") and t > A["t2"] + 0.9:
        ctx.set_line_width(5); ctx.set_source_rgba(1, 0.85, 0.2, 0.9)
        ctx.move_to(500, GROUND - 40); ctx.curve_to(520, GROUND - 10, 500, GROUND + 10, 450, GROUND + 14); ctx.stroke()
        star(ctx, 510, GROUND - 56, 14, (1, 0.85, 0.2), 1, t * 3)
    vignette(ctx, 0.28)
    burst(ctx, t)
    shake = 1.0 if land <= t < land + 0.35 else 0
    if t < A["t2"]: return 1.0 + 0.18 * smooth(seg(t, 0.2, A["t2"])), W / 2, 560, 0
    if t < A["t3"]: return 1.5, 370, 650, 0                        # close-up: "I have a nose!"
    if t < land: return 1.0, W / 2, 600, 0
    return 1.15, W / 2, 700, shake


def sc_final(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    if t < A["f3"]:
        flick = A["f2"] <= t < Z["f2"] + 0.25
        st = STYLES[int(t * 7) % 3] if flick else "toon"
        if st == "toon": bg_toon(ctx, t)
        else: BG[st](ctx, t)
        pose = p_dance(t, 140, 0) if flick else p_stand(t)
        expr = "talk" if talking(S, t, "f2") else "happy"
        pun(ctx, st, 330, GROUND, pose, 1.25 if st == "toon" else 1.0, 1, expr, t)
        pencil(ctx, st, 560, 420, 2.5, 0.9, t, "talk" if talking(S, t, "f1") else "happy")
        if flick and int(t * 7) != int((t - 1 / 30) * 7): burst(ctx, 0.25)
        return (1.1, W / 2, 640, 0.3 if flick else 0)
    ctx.rectangle(X0, -400, X1 - X0, H + 800); ctx.set_source_rgb(*hexc("1d1b2f")); ctx.fill()
    d = Z["f3"] - A["f3"]
    nums = [A["f3"] + d * f for f in (0.68, 0.8, 0.9)]
    panels(ctx, t, [A["f3"]] * 3, talk=None, nums_at=nums, wave=t > A["f4"])
    text(ctx, "ชอบแบบไหน? คอมเมนต์ 1 2 3", W / 2, 70, 40, back_out(seg(t, A["f3"], A["f3"] + 0.3)), -0.03, 1, (255, 214, 10), (40, 20, 80), 8)
    return 1.0, W / 2, H / 2, 0


DRAW = dict(hook=sc_hook, stick=sc_stick, paper=sc_paper, toon=sc_toon, final=sc_final)


# ---------------------------------------------------------------- captions (designer skill)
_cap = {}
def caption_layout(line):
    key = line["text"] + line["spk"]
    if key in _cap: return _cap[key]
    chunks = line["text"].split(" ")
    sc = CAP_STROKE[line["spk"]]
    white = [text_surf(c, 70, (255, 255, 255), sc, 9) for c in chunks]
    yellow = [text_surf(c, 70, (255, 214, 10), sc, 9) for c in chunks]
    rows, cur, cw = [], [], 0
    for i, s in enumerate(white):
        w = s.get_width() - 14
        if cur and cw + w > 960: rows.append(cur); cur, cw = [], 0
        cur.append(i); cw += w
    rows.append(cur)
    wts = np.array([max(1, len(c)) for c in chunks], float); cum = np.concatenate([[0], np.cumsum(wts)]) / wts.sum()
    _cap[key] = (chunks, white, yellow, rows, cum)
    return _cap[key]


def draw_caption(ctx, line, t):
    chunks, white, yellow, rows, cum = caption_layout(line)
    d = line["z"] - line["a"]; u = clamp((t - line["a"]) / d)
    cur = min(int(np.searchsorted(cum, u, side="right") - 1), len(chunks) - 1)
    alpha = seg(t, line["a"] - 0.05, line["a"] + 0.06) * (1 - seg(t, line["z"] + 0.12, line["z"] + 0.2))
    rh = white[0].get_height() - 34
    y0 = 1585 - (len(rows) - 1) * rh
    if line["spk"] != "NARR":
        tag = text_surf(NAME[line["spk"]], 40, (255, 255, 255), CAP_STROKE[line["spk"]], 0)
        tw, th = tag.get_width() + 20, tag.get_height() - 6
        ctx.save(); rrect(ctx, OW / 2 - tw / 2, y0 - rh / 2 - th - 18, tw, th, 18)
        fill(ctx, tuple(c / 255 for c in CAP_STROKE[line["spk"]]), alpha); ctx.restore()
        blit(ctx, tag, OW / 2, y0 - rh / 2 - th / 2 - 18, 1, 0, alpha)
    for r, idxs in enumerate(rows):
        widths = [white[i].get_width() - 14 for i in idxs]; x = OW / 2 - sum(widths) / 2
        for i, w in zip(idxs, widths):
            active = i == cur
            sc = 1.0 + (0.1 * (1 - seg(t, line["a"] + cum[i] * d, line["a"] + cum[i] * d + 0.12)) if active else 0)
            blit(ctx, (yellow if active else white)[i], x + w / 2, y0 + r * rh, sc, 0, alpha)
            x += w


# ---------------------------------------------------------------- audio
def tarr(d): return np.arange(int(d * SR)) / SR


def sfx3(name):
    rnd = np.random.default_rng(abs(hash(name)) % 1000)
    if name == "scribble":
        t = tarr(1.4); nz = np.convolve(rnd.standard_normal(len(t)), [1, -0.9], "same")
        return nz * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 7 * t))) * 0.12 * np.minimum(1, (1.4 - t) / 0.2)
    if name == "rustle":
        t = tarr(0.5); nz = np.convolve(rnd.standard_normal(len(t)), np.ones(4) / 4, "same")
        return nz * np.abs(np.sin(2 * np.pi * 11 * t)) * np.exp(-t * 3) * 0.35
    if name == "sparkle":
        out = np.zeros(int(1.0 * SR))
        for k, f in enumerate((1568, 1976, 2349, 3136, 3951)):
            t = tarr(0.5); s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) * 0.18; i = int(k * 0.07 * SR); out[i:i + len(s)] += s
        return out
    if name == "wind":
        t = tarr(2.2); nz = np.convolve(rnd.standard_normal(len(t)), np.ones(30) / 30, "same")
        return nz * np.sin(np.pi * t / 2.2) * (1 + 0.5 * np.sin(2 * np.pi * 1.5 * t)) * 1.4
    if name == "slam":
        t = tarr(0.3); return (np.sin(2 * np.pi * (90 + 200 * np.exp(-t * 30)) * t) * 0.7 + rnd.standard_normal(len(t)) * 0.15) * np.exp(-t * 14)
    return sfx(name)


def scene_sfx(S):
    A, Z, D, n = S["A"], S["Z"], S["D"], S["name"]
    if n == "hook": return [(A["h1"] + 0.1 + i * 0.45, "slam") for i in range(3)] + [(A["h1"] + 1.4, "boing")]
    if n == "stick": return [(0.2, "whoosh"), (A["s2"] + 0.1, "tap"), (A["s3"] - 0.2, "sparkle"), (A["s4"], "scribble"), (A["s4"] + 1.0, "scribble")]
    if n == "paper": return [(0.05, "rustle"), (A["p1"] + 0.15, "pop"), (A["p2"] + 0.3, "rustle"), (A["p3"] + 0.6, "wind"),
                             (A["p4"] - 0.1, "rustle"), (A["p4"] + 0.4, "whoosh"), (A["p5"] - 0.2, "sparkle"), (D - 0.25, "whoosh")]
    if n == "toon":
        land = A["t4"] + 0.15
        return [(0.0, "sparkle"), (0.05, "ding"), (A["t2"] + 0.7, "boing"), (A["t3"] + 0.9, "jump"), (land, "thud"), (land + 0.02, "slam"), (A["t5"], "sting")]
    if n == "final":
        d = Z["f3"] - A["f3"]
        ev = [(A["f1"], "sparkle")] + [(A["f2"] + k * (1 / 7), "pop") for k in range(int((Z["f2"] - A["f2"]) * 7))]
        ev += [(A["f3"] + 0.05, "slam")] + [(A["f3"] + d * f, "ding") for f in (0.68, 0.8, 0.9)]
        return ev + [(A["f4"], "boing")]
    return []


def build_audio(tl, total):
    N = int(total * SR) + SR
    narr, fx, mask = np.zeros(N), np.zeros(N), np.zeros(N)
    for S in tl:
        for ln in S["lines"]:
            i = int((S["start"] + ln["a"]) * SR); c = ln["clip"]; narr[i:i + len(c)] += c; mask[i:i + len(c)] = 1
        for tt, name in scene_sfx(S):
            s = sfx3(name); i = int((S["start"] + tt) * SR); j = min(N, i + len(s)); fx[i:j] += s[:j - i]
    arp, bass, drums, lead = M2.synth_music2(N / SR, bpm=120)
    tt = np.arange(N) / SR
    st = {S["name"]: S["start"] for S in tl}
    in_world = lambda name: (tt >= st[name]) & (tt < st[name] + next(S["D"] for S in tl if S["name"] == name))
    # music arrangement follows the art style: sketch = pluck only, paper = + bass/drums, 3D = full band + lead
    arp_g = np.ones(N)
    bass_g = np.where(in_world("stick"), 0.0, 1.0)
    drum_g = np.where(in_world("stick") | in_world("hook"), 0.0, 1.0)
    lead_g = np.where(in_world("toon") | in_world("final"), 1.0, 0.0)
    k = int(0.2 * SR); m = np.convolve(mask, np.ones(k) / k, "same")
    music = (arp * 0.55 * arp_g + bass * 0.5 * bass_g + drums * 0.45 * drum_g + lead * 0.45 * lead_g) * (1 - 0.6 * m) * 0.5
    fade = np.minimum(1, tt / 0.2) * np.clip((total - tt) / 1.5, 0, 1)
    mixd = np.tanh((narr * 1.05 + fx * 0.7 + music) * fade * 1.1) / np.tanh(1.1)
    mixd = mixd / max(1e-6, np.abs(mixd).max()) * 0.92
    return np.stack([mixd, mixd], 1)[:int(total * SR)]


# ---------------------------------------------------------------- render
def render(ctx, tl, total, T):
    S = next((s for s in tl if s["start"] <= T < s["start"] + s["D"]), tl[-1])
    t = T - S["start"]; idx = tl.index(S)
    rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None); rctx = cairo.Context(rec)
    z, fx, fy, shake = DRAW[S["name"]](rctx, t, S) or (1.0, W / 2, H / 2, 0)
    z, fx, fy = M2.smooth_cam(S["name"], T, z, fx, fy)
    ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint()
    sx = math.sin(T * 63) * 12 * shake; sy = math.cos(T * 71) * 12 * shake
    zz = z * (1 + 0.1 * (1 - seg(t, 0, 0.2)) * (idx > 0))
    fx = clamp(fx, W / 2 / zz, W - W / 2 / zz); fy = clamp(fy, H / 2 / zz, H - H / 2 / zz)
    ctx.translate(OW / 2 + sx, OH / 2 + sy); ctx.scale(SS * zz, SS * zz); ctx.translate(-fx, -fy)
    ctx.set_source_surface(rec, 0, 0); ctx.paint(); ctx.restore()
    for ln in S["lines"]:
        if ln["a"] - 0.05 <= t < ln["z"] + 0.2: draw_caption(ctx, ln, t)
    # style badge (top-left, outside the app UI zones)
    badge = {"stick": "stick", "paper": "paper", "toon": "toon"}.get(S["name"])
    u = back_out(seg(t, 0.15, 0.45))
    if badge and u > 0.01:
        ctx.save(); ctx.translate(60, 110); ctx.scale(u, u); rrect(ctx, 0, -32, 300, 64, 32)
        ctx.set_source_rgba(0.08, 0.08, 0.12, 0.75); ctx.fill(); ctx.restore()
        blit(ctx, text_surf(f"มิติที่ {STYLES.index(badge) + 1}: {STYLE_LABEL[badge]}", 34, (255, 255, 255), (0, 0, 0), 0), 60 + 150 * u, 110, u)
    ctx.rectangle(0, 0, OW, 12); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(0, 0, OW * T / total, 12); ctx.set_source_rgb(*hexc("ff8c42")); ctx.fill()
    if idx == len(tl) - 1:
        ctx.rectangle(0, 0, OW, OH); ctx.set_source_rgba(0.05, 0.05, 0.07, seg(t, S["D"] - 0.8, S["D"] - 0.05)); ctx.fill()


def main():
    tl, total = build_timeline()
    print(f"total {total:.1f}s")
    for S in tl: print(f"  {S['name']:6s} {S['start']:6.1f}s  +{S['D']:.1f}s")
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(surf)
    if PREVIEW:
        for S in tl:
            for i, ln in enumerate(S["lines"]):
                for tag, T in (("a", S["start"] + (ln["a"] + ln["z"]) / 2), ("b", S["start"] + ln["z"] + 0.1)):
                    M2._cam.clear(); render(ctx, tl, total, T)
                    surf.write_to_png(os.path.join(BUILD, f"prev_{S['name']}_{i}{tag}.png"))
        print("previews written"); return
    wav = os.path.join(BUILD, "mix.wav"); write_wav(wav, build_audio(tl, total)); print("audio done")
    vid = os.path.join(BUILD, "video.mp4")
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{OW}x{OH}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", vid],
                            stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    t0 = time.time(); frames = int(total * FPS)
    for f in range(frames):
        render(ctx, tl, total, f / FPS); surf.flush(); proc.stdin.write(bytes(surf.get_data()))
        if f % 300 == 0: print(f"frame {f}/{frames} {time.time() - t0:.0f}s", flush=True)
    proc.stdin.close(); proc.wait()
    final = os.path.join(OUT, "pun_multiverse_9x16.mp4")
    V.run(["ffmpeg", "-y", "-i", vid, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
           "-movflags", "+faststart", final])
    print("done ->", final)


if __name__ == "__main__":
    main()
