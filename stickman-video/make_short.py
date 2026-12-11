#!/usr/bin/env python3
"""วันจันทร์ของก้าน — stickman animated short (~3 min) with Thai voice-over.

Pipeline:
  1. Narration lines -> TTS (cached mp3) -> wav
  2. Timeline built from narration lengths
  3. Frames drawn with Cairo (stickman rig, props, emoji, Thai subtitles via PIL/raqm)
  4. Music + SFX synthesised with numpy, narration mixed with ducking
  5. ffmpeg encodes 1920x1080 30fps H.264 + AAC
"""
import math, os, random, subprocess, sys, time, wave, urllib.parse, urllib.request
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_short")
OUT = os.path.join(HERE, "output")
os.makedirs(BUILD, exist_ok=True); os.makedirs(OUT, exist_ok=True)

W, H, FPS, SR = 1920, 1080, 30, 44100   # W,H = the 16:9 "stage"
OW, OH = 1080, 1920                     # vertical 9:16 output
TEMPO = 1.6                              # narration pace (~1.5x the first cut)
BPM = 120
FONT_B = os.path.join(BUILD, "ThaiLatin-Bold.ttf")   # Noto Sans Thai + Noto Sans (digits/punctuation)
if not os.path.exists(FONT_B):
    from fontTools.merge import Merger
    Merger().merge(["/usr/share/fonts/truetype/noto/NotoSansThai-Bold.ttf",
                    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"]).save(FONT_B)
FONT_EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
INK = (0.11, 0.11, 0.14)
GROUND = 935
LEAD, GAP, TAIL = 0.35, 0.2, 0.5
PREVIEW = "--preview" in sys.argv

# ---------------------------------------------------------------- script
SCENES = [
    ("intro", [
        "นี่คือวันจันทร์ที่ซวยที่สุดในชีวิตของเขา... หรือเปล่านะ?",
        "นี่คือ ก้าน สติกแมนธรรมดาๆ ที่ชีวิตไม่ค่อยธรรมดาเท่าไหร่หรอก",
    ]),
    ("bedroom", [
        "เช้าวันจันทร์ ก้านกำลังหลับฝันดีอยู่บนเตียงเลย",
        "แล้วนาฬิกาปลุกก็ดังขึ้น... กริ๊งงงง!",
        "ก้านก็ทำแบบที่เราทุกคนชอบทำ คือกดเลื่อนไปอีกห้านาที",
        "แต่ห้านาทีของก้าน ดันกลายเป็นหนึ่งชั่วโมงเต็มๆ เลยจ้า",
    ]),
    ("kitchen", [
        "ก้านตกใจสุดๆ รีบแปรงฟัน รีบแต่งตัว รีบไปหมดทุกอย่าง",
        "ขนมปังยังไม่ทันได้กิน ก็คาบไว้ในปาก แล้ววิ่งออกจากบ้านไปเลย",
    ]),
    ("busstop", [
        "ป้ายรถเมล์อยู่ตรงหน้าแล้ว อีกนิดเดียว อีกนิดเดียวเท่านั้น",
        "แต่รถเมล์ก็ออกไปพอดีเป๊ะ ต่อหน้าต่อตาเลย เจ็บปวดมาก",
        "ไม่เป็นไร! ก้านตัดสินใจวิ่งไปเอง เปิดโหมดพาร์คัวร์เต็มสูบ",
    ]),
    ("parkour", [
        "กระโดดข้ามกล่อง ม้วนตัวหลบน้องหมา ตีลังกาข้ามรั้ว เท่ไม่ไหวแล้ว",
        "แต่ฟ้าก็ไม่เป็นใจ เมฆฝนก้อนนึง ลอยมาหยุดอยู่บนหัวก้านพอดี",
        "แล้วฝนก็ตกแค่ตรงก้านคนเดียว ที่อื่นแดดออกสวยงามมาก",
    ]),
    ("office", [
        "ในที่สุด ก้านก็มาถึงออฟฟิศ ทั้งเปียก ทั้งเหนื่อย แต่ใจยังสู้",
        "ผลักประตูเข้าไป... อ้าว เงียบกริบ ไม่มีใครอยู่สักคนเลย",
        "ก้านหยิบมือถือขึ้นมาดู... เดี๋ยวนะ วันนี้มันวันอาทิตย์นี่หว่า!",
    ]),
    ("park", [
        "หลังจากช็อกไปสามวินาที ก้านก็คิดได้ว่า เอ้า วันหยุดนี่นา ดีกว่าเดิมอีก",
        "ก้านเลยหยิบกีตาร์ ไปนั่งเล่นที่สวนสาธารณะ รับลมเย็นๆ ชิลสุดๆ",
        "เพื่อนๆ สติกแมนได้ยินเสียงเพลง ก็ค่อยๆ มารวมตัว แล้วเต้นกันสนุกเลย",
        "บางที วันที่วุ่นวายที่สุด ก็จบลงด้วยรอยยิ้มได้เหมือนกันนะ",
    ]),
    ("outro", [
        "คอมเมนต์บอกหน่อย วันจันทร์ของเธอซวยแค่ไหน? กดติดตามไว้ แล้วเจอกันตอนหน้านะ!",
    ]),
]
SCENE_TAIL = {"bedroom": 1.5, "office": 1.7, "outro": 2.2, "parkour": 0.7, "kitchen": 0.9}


# ---------------------------------------------------------------- audio io
def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def read_wav(path):
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a


def write_wav(path, a):
    a = np.clip(a, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2 if a.ndim == 2 else 1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


def tts(i, text):
    mp3 = os.path.join(BUILD, f"line_{i:02d}.mp3")
    wav = os.path.join(BUILD, f"line_{i:02d}.wav")
    txtf = os.path.join(BUILD, f"line_{i:02d}.txt")
    key = f"{TEMPO}|{text}"
    if not (os.path.exists(wav) and os.path.exists(txtf) and open(txtf, encoding="utf8").read() == key):
        q = urllib.parse.urlencode({"ie": "UTF-8", "q": text, "tl": "th", "client": "gtx"})
        req = urllib.request.Request("https://translate.googleapis.com/translate_tts?" + q,
                                     headers={"User-Agent": "Mozilla/5.0"})
        for attempt in range(4):
            try:
                data = urllib.request.urlopen(req, timeout=30).read(); break
            except Exception:
                time.sleep(2 ** attempt)
        else:
            raise RuntimeError("TTS failed for line %d" % i)
        open(mp3, "wb").write(data)
        # lively pace + a touch of warmth (light EQ), trim silences
        run(["ffmpeg", "-y", "-i", mp3, "-af",
             "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
             "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
             f"atempo={TEMPO},highpass=f=90,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=4,"
             "bass=g=3:f=150,acompressor=threshold=-20dB:ratio=3.5:attack=4:release=90:makeup=3,"
             "aecho=0.8:0.6:28:0.12,aresample=44100", "-ac", "1", wav])
        open(txtf, "w", encoding="utf8").write(key)
        time.sleep(0.3)
    return read_wav(wav)


# ---------------------------------------------------------------- timeline
def build_timeline():
    timeline, t, idx = [], 0.0, 0
    for name, lines in SCENES:
        sc = {"name": name, "start": t, "L": [], "E": [], "lines": lines, "clips": []}
        lt = LEAD
        for text in lines:
            clip = tts(idx, text); idx += 1
            d = len(clip) / SR
            sc["L"].append(lt); sc["E"].append(lt + d); sc["clips"].append(clip)
            lt += d + GAP
        sc["D"] = sc["E"][-1] + SCENE_TAIL.get(name, TAIL)
        t += sc["D"]
        timeline.append(sc)
    return timeline, t


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, u): return a + (b - a) * u
def seg(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def ease_in(u): u = clamp(u); return u ** 3
def back_out(u):
    u = clamp(u); c = 1.9
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def mix(c1, c2, u): return tuple(lerp(a, b, u) for a, b in zip(c1, c2))
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


_KEEP = []
UI = []            # closures drawn in 9:16 screen space after the stage
FX = {"shake": [], "punch": []}   # per-frame director events (scene-local times)
KAN_POS = [960.0, 0.0]


def ui(fn): UI.append(fn)


def shake_at(t, t0, amp=18, dur=0.35):
    """flip-sign impact shake that decays (scene-local)."""
    if t0 <= t < t0 + dur:
        k = int((t - t0) * FPS); d = 1 - (t - t0) / dur
        return amp * d * (1 if k % 2 == 0 else -1)
    return 0.0


def punch_at(t, t0, amt=0.12, dur=0.6):
    if t0 <= t < t0 + dur:
        u = (t - t0) / dur
        return amt * (ease_out(u / 0.25) if u < 0.25 else 1 - smooth((u - 0.25) / 0.75))
    return 0.0
def pil_to_surface(im):
    arr = np.asarray(im.convert("RGBA"), dtype=np.uint16)
    a = arr[..., 3:4]
    rgb = (arr[..., :3] * a // 255).astype(np.uint8)
    h, w = rgb.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8)
    buf[:, :w, 0] = rgb[..., 2]; buf[:, :w, 1] = rgb[..., 1]; buf[:, :w, 2] = rgb[..., 0]
    buf[:, :w, 3] = arr[..., 3]
    s = cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, w, h, stride)
    _KEEP.append(buf)  # keep pixel memory alive
    return s


_tcache, _fonts = {}, {}
def font(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(FONT_B, size, layout_engine=ImageFont.Layout.RAQM)
    return _fonts[size]


def text_surf(txt, size=64, fill=(255, 255, 255), stroke=(25, 25, 32), sw=7, maxw=None):
    key = (txt, size, fill, stroke, sw, maxw)
    if key in _tcache: return _tcache[key]
    f = font(size)
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    def width(s):
        b = probe.textbbox((0, 0), s, font=f, stroke_width=sw); return b[2] - b[0]
    rows = [txt]
    if maxw and width(txt) > maxw and " " in txt:       # balanced wrap into as few rows as fit
        parts = txt.split(" ")
        for nrows in (2, 3, 4):
            best = None
            def splits(words, n):
                if n == 1: yield [" ".join(words)]; return
                for k in range(1, len(words) - n + 2):
                    for rest in splits(words[k:], n - 1): yield [" ".join(words[:k])] + rest
            for cand in splits(parts, min(nrows, len(parts))):
                sc_ = max(width(r) for r in cand)
                if best is None or sc_ < best[0]: best = (sc_, cand)
            rows = best[1]
            if best[0] <= maxw: break
    asc, desc = f.getmetrics()
    lh = asc + desc + 6
    wmax = max(width(r) for r in rows) + 2 * sw + 30
    im = Image.new("RGBA", (wmax, lh * len(rows) + 2 * sw + 30))
    d = ImageDraw.Draw(im)
    for k, r in enumerate(rows):
        d.text((wmax // 2, sw + 15 + k * lh), r, font=f, fill=fill, stroke_width=sw,
               stroke_fill=stroke, anchor="ma")
    s = pil_to_surface(im); _tcache[key] = s
    return s


_ecache = {}
def emoji_surf(e):
    if e not in _ecache:
        f = ImageFont.truetype(FONT_EMOJI, 109)
        im = Image.new("RGBA", (180, 180)); ImageDraw.Draw(im).text((10, 10), e, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        _ecache[e] = pil_to_surface(im)
    return _ecache[e]


def blit(ctx, s, cx, cy, sc=1.0, rot=0.0, alpha=1.0, flip=False):
    if alpha <= 0.003 or sc <= 0.001: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(-sc if flip else sc, sc)
    ctx.set_source_surface(s, -s.get_width() / 2, -s.get_height() / 2)
    ctx.paint_with_alpha(alpha); ctx.restore()


def emoji(ctx, e, cx, cy, size=120, rot=0.0, alpha=1.0, flip=False):
    s = emoji_surf(e); blit(ctx, s, cx, cy, size / max(s.get_width(), s.get_height()), rot, alpha, flip)


def pop(t, t0, t1=None, fade=0.25):
    """scale/alpha for a pop-in element (optionally fading out at t1)."""
    if t < t0: return 0.0, 0.0
    sc = back_out(seg(t, t0, t0 + 0.35))
    al = 1.0
    if t1 is not None:
        al = 1 - seg(t, t1, t1 + fade)
    return sc, al


def text(ctx, s, x, y, size=64, sc=1.0, rot=0.0, alpha=1.0, fill=(255, 255, 255), stroke=(25, 25, 32), sw=7):
    blit(ctx, text_surf(s, size, fill, stroke, sw), x, y, sc, rot, alpha)


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def fill(ctx, c, a=1.0): ctx.set_source_rgba(*c, a); ctx.fill()
def stroke(ctx, c, w, a=1.0):
    ctx.set_source_rgba(*c, a); ctx.set_line_width(w); ctx.stroke()


def vgrad(ctx, y0, y1, c0, c1, x0=0, x1=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()


def cloud(ctx, x, y, s=1.0, c=(1, 1, 1), a=1.0):
    for dx, dy, r in [(-70, 10, 45), (-20, -20, 60), (45, -5, 52), (90, 15, 38), (10, 20, 50)]:
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); ctx.close_path()
    fill(ctx, c, a)


def tree(ctx, x, ground, s=1.0, sway=0.0):
    ctx.rectangle(x - 16 * s, ground - 190 * s, 32 * s, 190 * s); fill(ctx, hexc("8a5a3b"))
    for dx, dy, r, col in [(-60, -230, 85, "4f9d52"), (55, -240, 90, "5aae5c"), (0, -320, 100, "67bd66")]:
        ctx.arc(x + (dx + sway * (1 if dy < -300 else 0.5)) * s, ground + dy * s, r * s, 0, 2 * math.pi)
        fill(ctx, hexc(col))


def ground(ctx, col="9bd07d", col2="86bf69", y=GROUND):
    ctx.rectangle(0, y, W, H - y); fill(ctx, hexc(col))
    ctx.rectangle(0, y, W, 10); fill(ctx, hexc(col2))


# ---------------------------------------------------------------- stickman rig
BASE_POSE = dict(torso=0.0, head=0.0, la1=0.18, la2=0.15, ra1=-0.18, ra2=0.15,
                 ll1=0.13, ll2=0.0, rl1=-0.13, rl2=0.0, dy=0.0)
TL, HR, UA, LA, TH, SH = 118, 40, 64, 58, 74, 72


def stickman(ctx, x, y, pose=None, s=1.0, face=1, expr="happy", head=(1, 1, 1), band=None,
             rot=0.0, alpha=1.0, t=0.0, lw=13, wet=False, shadow=True):
    p = dict(BASE_POSE); p.update(pose or {})
    J = {}
    if band: KAN_POS[0], KAN_POS[1] = x, y
    if shadow and abs(rot) < 0.01:
        lift = clamp((HIP - y) / 300)
        ctx.save(); ctx.translate(x, GROUND + 4); ctx.scale(1, 0.18)
        ctx.arc(0, 0, 70 * s * (1 - 0.5 * lift), 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0, 0, 0, 0.16 * alpha * (1 - 0.6 * lift)); ctx.fill()
    ctx.save(); ctx.translate(x, y + p["dy"] * s); ctx.rotate(rot); ctx.scale(face * s, s)
    d = lambda a, L: (math.sin(a) * L, math.cos(a) * L)
    tor = p["torso"]
    up = (math.sin(tor), -math.cos(tor))
    neck = (up[0] * TL, up[1] * TL)
    sh = (up[0] * TL * 0.86, up[1] * TL * 0.86)

    def limb(o, a1, a2, l1, l2):
        m = (o[0] + d(a1, l1)[0], o[1] + d(a1, l1)[1])
        e = (m[0] + d(a1 + a2, l2)[0], m[1] + d(a1 + a2, l2)[1])
        return m, e
    lk, lf = limb((0, 0), p["ll1"], p["ll2"], TH, SH)
    rk, rf = limb((0, 0), p["rl1"], p["rl2"], TH, SH)
    le, lh = limb(sh, p["la1"] + tor, p["la2"], UA, LA)
    re, rh = limb(sh, p["ra1"] + tor, p["ra2"], UA, LA)
    ha = tor + p["head"]
    hc = (neck[0] + math.sin(ha) * (HR + 5), neck[1] - math.cos(ha) * (HR + 5))

    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    def poly(pts, a):
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        ctx.set_source_rgba(*INK, a * alpha); ctx.set_line_width(lw); ctx.stroke()
    poly([(0, 0), lk, lf], 0.78); poly([sh, le, lh], 0.78)
    poly([(0, 0), rk, rf], 1); poly([(0, 0), neck], 1)
    # head
    ctx.arc(*hc, HR, 0, 2 * math.pi); ctx.set_source_rgba(*head, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(lw * 0.85); ctx.stroke()
    ctx.save(); ctx.translate(*hc); ctx.rotate(ha)
    if band:  # Kan's signature headband with fluttering tails
        ctx.arc(0, 0, HR - 2, math.pi * 1.08, math.pi * 1.92)
        ctx.set_source_rgba(*band, alpha); ctx.set_line_width(13); ctx.stroke()
        w1 = math.sin(t * 9) * 8
        ctx.move_to(-HR + 6, -HR * 0.45); ctx.curve_to(-HR - 20, -HR * 0.5 + w1, -HR - 35, -HR * 0.2 - w1, -HR - 58, -HR * 0.1 + w1)
        ctx.set_line_width(9); ctx.stroke()
        ctx.move_to(-HR + 6, -HR * 0.4); ctx.curve_to(-HR - 15, -HR * 0.1 - w1, -HR - 30, w1, -HR - 48, HR * 0.25 - w1)
        ctx.stroke()
    ctx.set_source_rgba(*INK, alpha)
    ex, ey = (HR * 0.12, -HR * 0.12), (HR * 0.55, -HR * 0.12)
    if expr in ("happy", "sad", "tired", "determined", "talk"):
        for e in (ex, ey):
            ctx.arc(e[0], e[1], 5, 0, 2 * math.pi); ctx.fill()
        ctx.set_line_width(4.5)
        if expr == "happy":
            ctx.arc(HR * 0.36, HR * 0.12, HR * 0.3, 0.25, math.pi - 0.25); ctx.stroke()
        elif expr == "talk":
            ctx.arc(HR * 0.36, HR * 0.28, HR * (0.1 + 0.12 * abs(math.sin(t * 14))), 0, 2 * math.pi); ctx.fill()
        elif expr in ("sad", "tired"):
            ctx.arc(HR * 0.36, HR * 0.55, HR * 0.22, math.pi + 0.5, 2 * math.pi - 0.5); ctx.stroke()
        else:
            ctx.move_to(HR * 0.2, HR * 0.38); ctx.line_to(HR * 0.55, HR * 0.38); ctx.stroke()
        if expr == "determined":
            ctx.move_to(ex[0] - 9, ex[1] - 16); ctx.line_to(ex[0] + 8, ex[1] - 9)
            ctx.move_to(ey[0] + 9, ey[1] - 16); ctx.line_to(ey[0] - 8, ey[1] - 9); ctx.stroke()
        if expr == "sad":
            ctx.move_to(ex[0] - 9, ex[1] - 10); ctx.line_to(ex[0] + 8, ex[1] - 15)
            ctx.move_to(ey[0] + 9, ey[1] - 10); ctx.line_to(ey[0] - 8, ey[1] - 15); ctx.stroke()
    elif expr == "shock":
        for e in (ex, ey):
            ctx.arc(e[0], e[1] - 3, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(3.5); ctx.stroke()
            ctx.arc(e[0] + 2, e[1] - 3, 3.5, 0, 2 * math.pi); ctx.fill()
        ctx.save(); ctx.translate(HR * 0.36, HR * 0.45); ctx.scale(0.75, 1)
        ctx.arc(0, 0, 11, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    elif expr == "sleep":
        ctx.set_line_width(4)
        for e in (ex, ey):
            ctx.arc(e[0], e[1] - 2, 7, 0.3, math.pi - 0.3); ctx.stroke()
        ctx.move_to(HR * 0.3, HR * 0.4); ctx.line_to(HR * 0.45, HR * 0.4); ctx.stroke()
    ctx.restore()
    if wet:  # sweat / rain drops
        for k in range(2):
            ph = (t * 1.3 + k * 0.5) % 1
            dx, dyy = hc[0] - HR - 6 + k * (2 * HR + 12), hc[1] + ph * 70
            ctx.move_to(dx, dyy - 12); ctx.curve_to(dx + 7, dyy, dx + 6, dyy + 8, dx, dyy + 8)
            ctx.curve_to(dx - 6, dyy + 8, dx - 7, dyy, dx, dyy - 12)
            ctx.set_source_rgba(0.35, 0.65, 1, alpha * (1 - ph)); ctx.fill()
    poly([sh, re, rh], 1)
    for k, v in dict(hand=rh, bhand=lh, head=hc, neck=neck, hip=(0, 0), foot=rf, shoulder=sh,
                     mouth=(hc[0] + HR * 0.55, hc[1] + HR * 0.35), top=(hc[0], hc[1] - HR)).items():
        J[k] = ctx.user_to_device(*v)
    ctx.restore()
    for k in J: J[k] = ctx.device_to_user(*J[k])
    return J


HIP = GROUND - 143          # hip height for a standing figure


def p_stand(t):
    b = math.sin(t * 2.4) * 0.05
    return dict(la1=0.2 + b, ra1=-0.2 - b, dy=math.sin(t * 2.4) * 1.5)


def p_walk(t, f=1.5):
    ph = 2 * math.pi * f * t; s = math.sin(ph)
    return dict(torso=0.06, rl1=0.45 * s, ll1=-0.45 * s,
                rl2=-0.5 * max(0, math.cos(ph)), ll2=-0.5 * max(0, -math.cos(ph)),
                ra1=-0.45 * s, la1=0.45 * s, ra2=0.35, la2=0.35, dy=-abs(math.cos(ph)) * 6)


def p_run(t, f=2.6):
    ph = 2 * math.pi * f * t; s = math.sin(ph)
    return dict(torso=0.25, rl1=0.85 * s, ll1=-0.85 * s,
                rl2=-(0.3 + 1.1 * max(0, math.cos(ph))), ll2=-(0.3 + 1.1 * max(0, -math.cos(ph))),
                ra1=-1.0 * s, la1=1.0 * s, ra2=1.5, la2=1.5, dy=-abs(math.cos(ph)) * 16)


P_JUMP = dict(torso=0.15, rl1=1.3, rl2=-1.7, ll1=0.9, ll2=-1.6, ra1=2.5, ra2=0.3, la1=2.2, la2=0.3)
P_TUCK = dict(torso=0.4, rl1=1.9, rl2=-2.4, ll1=1.7, ll2=-2.3, ra1=1.4, ra2=1.2, la1=1.2, la2=1.2)
P_SHOCK = dict(ra1=2.3, ra2=-0.5, la1=2.6, la2=0.4, rl1=-0.3, ll1=0.3)
P_SIT = dict(torso=-0.05, rl1=1.5, rl2=-1.5, ll1=1.4, ll2=-1.4)

DANCE = [
    dict(ra1=2.6, ra2=0.2, la1=2.6, la2=0.2, rl1=-0.35, ll1=0.35, torso=0.0),
    dict(ra1=1.1, ra2=-2.2, la1=1.1, la2=-2.2, rl1=0.5, rl2=-0.9, ll1=-0.2, torso=-0.12),
    dict(ra1=2.9, ra2=0.0, la1=0.4, la2=0.3, rl1=-0.5, ll1=0.25, torso=0.18),
    dict(ra1=0.9, ra2=1.6, la1=-0.9, la2=-1.6, rl1=0.1, ll1=-0.4, ll2=-1.1, torso=-0.08),
]


def blend(a, b, u):
    out = dict(BASE_POSE); out.update(a)
    for k, v in b.items():
        out[k] = lerp(out.get(k, BASE_POSE.get(k, 0)), v, u)
    return out


def p_dance(t, bpm=96, seed=0, speed=1.0):
    beat = t * bpm / 60 * speed + seed
    i = int(beat); u = smooth(seg(beat - i, 0, 0.45))
    pz = blend(DANCE[(i + seed) % 4], DANCE[(i + 1 + seed) % 4], u)
    pz["dy"] = -abs(math.sin(beat * math.pi)) * 18
    return pz


def p_wave(t):
    w = math.sin(t * 9)
    return dict(ra1=math.pi - 0.45 + 0.3 * w, ra2=-0.35 + 0.35 * w, la1=0.2, la2=0.15)


KAN = dict(band=hexc("e63946"))
FRIENDS = [dict(head=hexc("bde0fe")), dict(head=hexc("caffbf")), dict(head=hexc("ffd6a5"))]


def speech(ctx, s, x, y, sc=1.0, alpha=1.0, size=46):
    ts = text_surf(s, size, fill=(30, 30, 38), stroke=(255, 255, 255), sw=0)
    w, h = ts.get_width() * sc + 30, ts.get_height() * sc + 6
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -w / 2, -h / 2, w, h, 26 * sc)
    ctx.move_to(-20 * sc, h / 2 - 2); ctx.line_to(-40 * sc, h / 2 + 30 * sc); ctx.line_to(5 * sc, h / 2 - 2)
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill_preserve(); stroke(ctx, INK, 5, alpha)
    ctx.restore()
    blit(ctx, ts, x, y, sc, 0, alpha)


def motion_lines(ctx, x, y, dirx=-1, t=0, n=4, a=0.5):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        yy = y - 120 + k * 55 + math.sin(t * 20 + k) * 6
        ln = 70 + 40 * math.sin(t * 13 + k * 2)
        ctx.move_to(x + dirx * 70, yy); ctx.line_to(x + dirx * (70 + ln), yy)
        stroke(ctx, INK, 6, a)


# ---------------------------------------------------------------- scenes
def sc_intro(ctx, t, S):
    L, E = S["L"], S["E"]
    vgrad(ctx, 0, GROUND, hexc("8fd3ff"), hexc("fff3d6"))
    for k in range(4):
        cx = (200 + k * 520 + t * (18 + k * 6)) % (W + 400) - 200
        cloud(ctx, cx, 140 + (k % 2) * 90, 0.8 + 0.2 * (k % 3))
    tree(ctx, 220, GROUND, 1.0, math.sin(t) * 6); tree(ctx, 1720, GROUND, 1.15, math.sin(t + 1) * 6)
    ground(ctx)
    sc, al = pop(t, 0.1)
    ui(lambda c: text(c, "วันจันทร์ของก้าน", OW / 2, 430, 130, sc * (1 + 0.02 * math.sin(t * 3)), math.sin(t * 2) * 0.02, al,
                      fill=(255, 255, 255), stroke=(230, 57, 70), sw=13))
    sc2, al2 = pop(t, 0.5)
    ui(lambda c: text(c, "EP.1 · วันวุ่นๆ ของสติกแมน", OW / 2, 560, 56, sc2, 0, al2, fill=(40, 40, 50), stroke=(255, 255, 255), sw=7))
    td = L[0] + 0.3
    x = W / 2
    if t < td:
        return
    if t < td + 0.55:
        u = ease_in(seg(t, td, td + 0.55))
        stickman(ctx, x, lerp(-200, HIP, u), P_JUMP, expr="shock", t=t, **KAN)
        return
    land = seg(t, td + 0.55, td + 0.8)
    sq = 1 - 0.12 * math.sin(land * math.pi)
    ctx.save(); ctx.translate(x, GROUND); ctx.scale(1 / sq, sq); ctx.translate(-x, -GROUND)
    pose = p_wave(t) if t > td + 0.9 and t < L[1] + 0.5 else p_stand(t)
    if t > L[1] + 0.5: pose = blend(p_stand(t), dict(ra1=0.9, ra2=-2.0, la1=-0.9, la2=-2.0), 1)  # hands on hips
    J = stickman(ctx, x, HIP, pose, expr="talk" if L[1] < t < E[1] else "happy", t=t, **KAN)
    ctx.restore()
    if t > L[1] + 0.3:
        s3, a3 = pop(t, L[1] + 0.3)
        ctx.save(); ctx.translate(x + 205, J["head"][1] - 70)
        ctx.move_to(-60, 0); ctx.line_to(-150, 25); stroke(ctx, INK, 6, a3)
        ctx.restore()
        text(ctx, "ก้าน", x + 240, J["head"][1] - 95, 80, s3, 0.05, a3, fill=(230, 57, 70), stroke=(255, 255, 255), sw=8)


def clock(ctx, x, y, r, ang_m, ang_h, shake=0.0, t=0.0):
    ox = math.sin(t * 60) * shake * 8
    ctx.save(); ctx.translate(x + ox, y); ctx.rotate(math.sin(t * 50) * shake * 0.15)
    for bx in (-r * 0.7, r * 0.7):
        ctx.arc(bx, -r * 0.95, r * 0.35, math.pi, 2 * math.pi); fill(ctx, hexc("f4a261"))
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("e76f51")); ctx.fill()
    ctx.arc(0, 0, r * 0.82, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, ln, lw in ((ang_m, 0.68, 5), (ang_h, 0.45, 7)):
        ctx.move_to(0, 0); ctx.line_to(math.sin(a) * r * ln, -math.cos(a) * r * ln); stroke(ctx, INK, lw)
    ctx.move_to(-r * 0.5, r * 0.8); ctx.line_to(-r * 0.7, r * 1.15)
    ctx.move_to(r * 0.5, r * 0.8); ctx.line_to(r * 0.7, r * 1.15); stroke(ctx, INK, 6)
    ctx.restore()
    if shake > 0:
        for k in range(3):
            a = -0.6 + k * 0.6
            ctx.arc(x, y, r + 22 + k * 3, a - 0.2 - math.pi / 2, a + 0.2 - math.pi / 2)
            stroke(ctx, INK, 4, 0.6)


def sc_bedroom(ctx, t, S):
    L, E, D = S["L"], S["E"], S["D"]
    day = smooth(seg(t, L[3] + 0.3, L[3] + 2.0))
    wall = mix(hexc("3d4a75"), hexc("ffe8c2"), day)
    ctx.rectangle(0, 0, W, H); fill(ctx, wall)
    # window
    wx, wy, ww, wh = 1250, 170, 420, 330
    ctx.rectangle(wx, wy, ww, wh); fill(ctx, mix(hexc("1b2550"), hexc("87cefa"), day))
    if day < 1:
        ctx.arc(wx + 300, wy + 100 + day * 200, 40, 0, 2 * math.pi); fill(ctx, (1, 0.97, 0.8), 1 - day)
        for k in range(6):
            ctx.arc(wx + 40 + k * 65, wy + 60 + (k * 37) % 200, 3, 0, 6.3); fill(ctx, (1, 1, 1), (1 - day) * (0.5 + 0.5 * math.sin(t * 3 + k)))
    if day > 0:
        sy = lerp(wy + wh + 60, wy + 110, day)
        ctx.arc(wx + 120, sy, 55, 0, 2 * math.pi); fill(ctx, hexc("ffd23f"))
    ctx.rectangle(wx, wy, ww, wh); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh)
    ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2); stroke(ctx, hexc("f6f1e9"), 16)
    # poster
    rrect(ctx, 260, 200, 260, 190, 10); fill(ctx, mix(hexc("6c7bb0"), hexc("ffb4a2"), day))
    emoji(ctx, "🎸", 390, 295, 120)
    # floor
    ctx.rectangle(0, 900, W, 180); fill(ctx, mix(hexc("4a3b3b"), hexc("c48e65"), day))
    # nightstand + clock
    ctx.rectangle(330, 700, 200, 200); fill(ctx, hexc("8d5b3e")); ctx.rectangle(345, 760, 170, 8); fill(ctx, hexc("6d4330"))
    ring = L[1] <= t < L[1] + 1.8
    spin = seg(t, L[3] + 0.2, L[3] + 2.0)
    am = 0.2 + spin * 2 * math.pi * 12 + (0.4 if t > L[2] + 1.0 else 0)
    clock(ctx, 430, 620, 62, am, 4.6 + am / 12, 1.0 if ring else 0.0, t)
    if ring:
        s1, a1 = pop(t, L[1] + 0.05, L[1] + 1.6)
        text(ctx, "กริ๊งงงง!!", 520, 470, 90, s1 * (1 + 0.06 * math.sin(t * 40)), -0.12, a1, fill=(255, 214, 10), stroke=(30, 30, 40), sw=10)
    s2, a2 = pop(t, L[2] + 1.0, L[2] + 2.6)
    text(ctx, "+5 นาที", 430, 480, 70, s2, 0.05, a2, fill=(255, 255, 255), stroke=(42, 157, 143), sw=9)
    if L[3] + 0.3 < t < L[3] + 3.0:
        s3, a3 = pop(t, L[3] + 0.3, L[3] + 2.7)
        hrs = min(60, int(5 + 55 * spin))
        txt = f"{hrs} นาที" if hrs < 60 else "1 ชั่วโมง!!"
        ui(lambda c: text(c, txt, OW / 2, 520, 120, s3, 0, a3, fill=(255, 255, 255), stroke=(230, 57, 70), sw=12))
    bolt = D - 1.5
    # bed
    ctx.rectangle(600, 730, 640, 120); fill(ctx, hexc("8d5b3e"))
    ctx.rectangle(585, 620, 34, 260); ctx.rectangle(1225, 680, 30, 200); fill(ctx, hexc("6d4330"))
    ctx.rectangle(620, 700, 610, 50); fill(ctx, hexc("f8f9fa"))
    rrect(ctx, 630, 640, 170, 75, 30); fill(ctx, hexc("ffffff")); rrect(ctx, 630, 640, 170, 75, 30); stroke(ctx, hexc("cfd4da"), 3)
    if t < bolt:
        J = stickman(ctx, 960, 690, dict(la1=0.1, ra1=-0.1), rot=-math.pi / 2, expr="sleep", t=t, **KAN)
        # blanket
        bx = 850
        ctx.move_to(bx, 640); ctx.curve_to(900, 610, 1100, 625, 1235, 650); ctx.line_to(1235, 760); ctx.line_to(bx - 10, 760); ctx.close_path()
        fill(ctx, hexc("4f86c6"))
        for k in range(4):
            ctx.arc(860 + k * 100, 690, 14, 0, 6.3); fill(ctx, hexc("ffffff"), 0.5)
        # snooze arm
        ta = L[2] + 0.35
        if ta < t < ta + 1.2:
            u = math.sin(math.pi * seg(t, ta, ta + 1.2))
            sx, sy = 800, 660
            hx, hy = lerp(sx, 450, u), lerp(sy, 560, u)
            ctx.move_to(sx, sy); ctx.line_to((sx + hx) / 2, min(sy, hy) - 40 * u); ctx.line_to(hx, hy)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx, INK, 13)
        if not ring and t < L[3] + 2.2:
            for k in range(3):
                ph = (t * 0.45 + k / 3) % 1
                text(ctx, "Z", J["head"][0] + 30 + ph * 120, J["head"][1] - 40 - ph * 200, 40 + 30 * ph, 1, 0.2, math.sin(ph * math.pi),
                     fill=(255, 255, 255), stroke=(61, 74, 117), sw=5)
    else:
        u = seg(t, bolt, bolt + 0.35)
        y = HIP - 240 * math.sin(math.pi * u) if u < 1 else HIP
        pose = P_JUMP if u < 1 else blend(P_SHOCK, dict(dy=math.sin(t * 40) * 3), 1)
        stickman(ctx, 960 + 120 * u, y, pose, expr="shock", t=t, **KAN)
        # blanket flying away
        ctx.save(); ctx.translate(1000 + 900 * u, 700 - 500 * u); ctx.rotate(u * 2)
        rrect(ctx, -220, -60, 440, 120, 40); fill(ctx, hexc("4f86c6")); ctx.restore()
        s4, a4 = pop(t, bolt + 0.3)
        text(ctx, "!!", 1180, 420, 150, s4, 0.1, a4, fill=(255, 214, 10), stroke=(230, 57, 70), sw=10)


def sc_kitchen(ctx, t, S):
    L, E = S["L"], S["E"]
    ctx.rectangle(0, 0, W, H); fill(ctx, hexc("fdeac0"))
    for i in range(0, W, 80):  # tiles
        for j in range(380, 640, 80):
            ctx.rectangle(i + 4, j + 4, 72, 72); fill(ctx, hexc("fff6dd"))
    ctx.rectangle(0, 640, 1500, 60); fill(ctx, hexc("b07d56"))  # counter top
    ctx.rectangle(0, 700, 1500, 235); fill(ctx, hexc("d9a679"))
    for i in range(80, 1500, 260):
        rrect(ctx, i, 730, 220, 180, 12); stroke(ctx, hexc("b07d56"), 5)
    # cupboard + emoji props
    ctx.rectangle(160, 120, 520, 200); fill(ctx, hexc("d9a679"))
    emoji(ctx, "☕", 300, 600, 80); emoji(ctx, "🍳", 520, 605, 80)
    # door
    door_open = smooth(seg(t, L[1] + 1.4, L[1] + 1.7)) * (1 - smooth(seg(t, L[1] + 2.5, L[1] + 2.8)))
    ctx.rectangle(1580, 330, 260, 605); fill(ctx, hexc("2b2d42"))
    ctx.rectangle(1580, 330, 260 * (1 - 0.8 * door_open), 605); fill(ctx, hexc("8d5b3e"))
    ctx.arc(1580 + 230 * (1 - 0.8 * door_open), 650, 12, 0, 6.3); fill(ctx, hexc("ffd23f"))
    ctx.rectangle(0, GROUND, W, H - GROUND); fill(ctx, hexc("e9c46a"))
    # toaster
    tx, ty = 1180, 640
    rrect(ctx, tx - 110, ty - 120, 220, 120, 30); fill(ctx, hexc("adb5bd"))
    ctx.rectangle(tx - 60, ty - 125, 40, 10); ctx.rectangle(tx + 20, ty - 125, 40, 10); fill(ctx, INK)
    if t < L[1]:
        k = t - L[0]
        if k < 0:
            stickman(ctx, 700, HIP, P_SHOCK, expr="shock", t=t, **KAN); return
        x = 900 + 520 * math.sin(k * 3.2)
        face = 1 if math.cos(k * 3.2) > 0 else -1
        for g in (3, 2, 1):  # ghost trail
            tg = k - g * 0.05
            stickman(ctx, 900 + 520 * math.sin(tg * 3.2), HIP, p_run(tg, 4), face=face, alpha=0.18, t=t, **KAN)
        J = stickman(ctx, x, HIP, p_run(k, 4), face=face, expr="shock", t=t, **KAN)
        motion_lines(ctx, x, HIP - 40, -face, t)
        for i, (e, lab) in enumerate([("🪥", "แปรงฟัน"), ("👕", "แต่งตัว"), ("👖", "ใส่กางเกง"), ("🎒", "หยิบกระเป๋า")]):
            t0 = L[0] + 0.25 + i * (E[0] - L[0]) / 4.2
            sc, al = pop(t, t0, t0 + 0.8)
            emoji(ctx, e, J["top"][0], J["top"][1] - 110, 130 * sc, 0, al)
            text(ctx, lab, J["top"][0], J["top"][1] - 200, 46, sc, 0, al, fill=(40, 40, 50), stroke=(255, 255, 255), sw=6)
        return
    k = t - L[1]
    pop_t, catch = 0.3, 0.9
    if k < 1.4:
        J = stickman(ctx, 860, HIP, p_stand(t) if k > catch else dict(ra1=0.7, ra2=-0.8, la1=0.2),
                     expr="happy" if k > catch else "shock", t=t, **KAN)
        if k < pop_t:
            emoji(ctx, "🍞", tx, ty - 130, 90)
        elif k < catch:
            u = seg(k, pop_t, catch)
            mx, my = J["mouth"]
            emoji(ctx, "🍞", lerp(tx, mx + 20, u), lerp(ty - 130, my, u) - 380 * math.sin(math.pi * u), 90, u * 8)
        else:
            emoji(ctx, "🍞", J["mouth"][0] + 25, J["mouth"][1] + 8, 70, 0.3)
            s, a = pop(k, catch + 0.05, 1.4)
            text(ctx, "งั่บ!", J["top"][0] + 80, J["top"][1] - 60, 64, s, 0.1, a, fill=(255, 255, 255), stroke=(244, 162, 97), sw=8)
    else:
        u = seg(k, 1.4, 2.4)
        x = lerp(860, 1760, ease_in(u) * 0.6 + u * 0.4)
        if u < 1:
            J = stickman(ctx, x, HIP, p_run(k, 3.2), expr="determined", t=t, **KAN)
            emoji(ctx, "🍞", J["mouth"][0] + 25, J["mouth"][1] + 8, 70, 0.3)
            motion_lines(ctx, x, HIP - 40, -1, t)


def bus(ctx, x, yb, t, moving=0.0):
    w, h = 600, 250
    bob = math.sin(t * 30) * 2 * (0.3 + moving)
    ctx.save(); ctx.translate(x, yb + bob)
    rrect(ctx, -w / 2, -h, w, h - 30, 30); fill(ctx, hexc("f4b400"))
    ctx.rectangle(-w / 2, -95, w, 22); fill(ctx, hexc("e76f51"))
    for i in range(5):
        rrect(ctx, -w / 2 + 30 + i * 108, -h + 25, 90, 80, 10); fill(ctx, hexc("bde0fe"))
    rrect(ctx, w / 2 - 60, -h + 25, 45, 150, 8); fill(ctx, hexc("bde0fe"))
    text(ctx, "สาย 99", -80, -55, 40, 1, 0, 1, fill=(255, 255, 255), stroke=(30, 30, 40), sw=5)
    for wx in (-w / 2 + 120, w / 2 - 120):
        ctx.save(); ctx.translate(wx, -30); ctx.rotate(t * 12 * moving)
        ctx.arc(0, 0, 42, 0, 6.3); fill(ctx, INK); ctx.arc(0, 0, 18, 0, 6.3); fill(ctx, hexc("adb5bd"))
        ctx.rectangle(-4, -18, 8, 36); fill(ctx, INK); ctx.restore()
    ctx.restore()


def city(ctx, off, base, cols=("a8b5d1", "8e9cc0"), scale=1.0):
    for layer, (col, sp) in enumerate(zip(cols, (0.25, 0.5))):
        rnd = random.Random(layer)
        blocks = [(rnd.randint(140, 260), rnd.randint(180, 420)) for _ in range(14)]
        total = sum(b[0] + 30 for b in blocks)
        x = -(off * sp) % total - total
        while x < W:
            for bw, bh in blocks:
                bh = bh * scale * (0.8 if layer == 0 else 0.65)
                ctx.rectangle(x, base - bh - (60 if layer == 0 else 0), bw, bh + 60); fill(ctx, hexc(col))
                if layer == 1:
                    for wy in range(int(base - bh + 25), int(base - 20), 55):
                        for wx in range(int(x + 20), int(x + bw - 30), 50):
                            ctx.rectangle(wx, wy, 24, 30); fill(ctx, hexc("dfe7fd"), 0.8)
                x += bw + 30


def street(ctx, off=0.0, sky=("9ad1ff", "fef6e4")):
    vgrad(ctx, 0, 800, hexc(sky[0]), hexc(sky[1]))
    city(ctx, off, 780)
    ctx.rectangle(0, 760, W, 120); fill(ctx, hexc("5c636e"))
    for k in range(12):
        x = (k * 220 - off) % (W + 220) - 220
        ctx.rectangle(x, 815, 110, 10); fill(ctx, hexc("f8f9fa"))
    ctx.rectangle(0, 880, W, H - 880); fill(ctx, hexc("d8d2c8"))
    for k in range(16):
        x = (k * 160 - off) % (W + 160) - 160
        ctx.move_to(x, 880); ctx.line_to(x - 36, H - 40); stroke(ctx, hexc("c2bbb0"), 4)
    ctx.rectangle(0, 875, W, 12); fill(ctx, hexc("aaa196"))


def sc_busstop(ctx, t, S):
    L, E = S["L"], S["E"]
    street(ctx)
    # bus stop
    ctx.rectangle(1150, 520, 14, 400); fill(ctx, hexc("6c757d"))
    rrect(ctx, 1055, 440, 205, 110, 16); fill(ctx, hexc("2a9d8f"))
    text(ctx, "ป้ายรถเมล์", 1157, 495, 38, 1, 0, 1, fill=(255, 255, 255), stroke=(20, 80, 75), sw=4)
    leave = L[1] + 0.15
    bx = 1500 + (0 if t < leave else 2300 * ease_in(seg(t, leave, leave + 1.8)))
    if bx < W + 400:
        if t > leave:
            for k in range(5):
                ph = (t * 1.5 + k * 0.2) % 1
                ctx.arc(bx - 330 - ph * 160, 840 - ph * 70, 20 + ph * 45, 0, 6.3); fill(ctx, (0.6, 0.6, 0.62), 0.6 * (1 - ph))
        bus(ctx, bx, 870, t, 1.0 if t > leave else 0.0)
    if t < L[1]:
        u = seg(t, 0.0, E[0] + 0.3)
        x = lerp(-150, 1010, ease_out(u))
        J = stickman(ctx, x, HIP, p_run(t, 2.8 - 1.4 * u), expr="determined", t=t, wet=True, **KAN)
        emoji(ctx, "🍞", J["mouth"][0] + 25, J["mouth"][1] + 8, 70, 0.3)
        motion_lines(ctx, x, HIP - 40, -1, t, a=0.5 * (1 - u))
    elif t < L[2]:
        k = t - L[1]
        x = 1010 + 60 * ease_out(seg(k, 0, 1))
        J = stickman(ctx, x, HIP, dict(torso=0.25, ra1=1.6, ra2=-0.1, la1=-0.4, rl1=0.5, ll1=-0.4, ll2=-0.4),
                     expr="sad", t=t, **KAN)
        # toast falls from mouth
        u = seg(k, 1.0, 1.5)
        emoji(ctx, "🍞", J["mouth"][0] + 25, lerp(J["mouth"][1] + 8, GROUND - 20, ease_in(u)), 70, 0.3 + u * 2)
        s, a = pop(t, L[1] + 0.4, E[1])
        speech(ctx, "เดี๋ยวววว!", x + 160, J["top"][1] - 90, s, a)
    else:
        k = t - L[2]
        run_t = 1.3
        if k < run_t:
            J = stickman(ctx, 1070, HIP, blend(p_stand(t), dict(ra1=2.4, ra2=-1.6, la1=0.4, torso=-0.05), 1),
                         expr="determined", t=t, **KAN)
            s, a = pop(k, 0.3)
            ui(lambda c: text(c, "โหมดพาร์คัวร์: ON", OW / 2, 520, 100, s, -0.03, a, fill=(255, 214, 10), stroke=(30, 30, 40), sw=11))
            emoji(ctx, "⚡", 1070, J["top"][1] - 80, 110 * s, 0, a)
        else:
            u = seg(k, run_t, run_t + 0.9)
            x = lerp(1070, 2150, ease_in(u))
            stickman(ctx, x, HIP, p_run(k, 3.2), expr="determined", t=t, **KAN)
            motion_lines(ctx, x, HIP - 40, -1, t)
            ui(lambda c: text(c, "โหมดพาร์คัวร์: ON", OW / 2, 520, 100, 1, -0.03, 1 - u, fill=(255, 214, 10), stroke=(30, 30, 40), sw=11))


PK_X, PK_V = 640, 720


def parkour_events(S):
    L, E = S["L"], S["E"]
    d0 = E[0] - L[0]
    return [("box", L[0] + 0.22 * d0), ("dog", L[0] + 0.5 * d0), ("fence", L[0] + 0.8 * d0)]


def sc_parkour(ctx, t, S):
    L, E = S["L"], S["E"]
    ev = parkour_events(S)
    off = t * PK_V
    sunny = smooth(seg(t, L[1], L[1] + 1.5))
    street(ctx, off, sky=(("9ad1ff", "fef6e4")))
    # sun
    sx, sy = 1130, 170
    ctx.save(); ctx.translate(sx, sy); ctx.rotate(t * 0.4)
    for k in range(12):
        ctx.rotate(math.pi / 6); ctx.move_to(85, 0); ctx.line_to(125, 0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx, hexc("ffb703"), 10); ctx.restore()
    ctx.arc(sx, sy, 70, 0, 6.3); fill(ctx, hexc("ffd23f"))
    if sunny > 0:
        ctx.save(); ctx.translate(sx, sy + 20)
        ctx.arc(-25, -15, 7, 0, 6.3); ctx.arc(25, -15, 7, 0, 6.3); fill(ctx, INK)
        ctx.arc(0, 0, 30, 0.3, math.pi - 0.3); stroke(ctx, INK, 6); ctx.restore()
    # obstacles
    y, rot, pose = HIP, 0.0, p_run(t, 2.7)
    for kind, te in ev:
        ox = PK_X + 40 + PK_V * (te - t)
        if -300 < ox < W + 300:
            if kind == "box":
                ctx.rectangle(ox - 70, GROUND - 140, 140, 140); fill(ctx, hexc("c68b59"))
                ctx.rectangle(ox - 70, GROUND - 140, 140, 140); stroke(ctx, hexc("8d5b3e"), 6)
                ctx.rectangle(ox - 12, GROUND - 140, 24, 140); fill(ctx, hexc("e9c46a"))
            elif kind == "dog":
                emoji(ctx, "🐕", ox, GROUND - 70, 170)
                if abs(t - te) < 0.8:
                    text(ctx, "โฮ่ง!", ox + 40, GROUND - 210, 50, 1, 0.1, 1, fill=(40, 40, 50), stroke=(255, 255, 255), sw=6)
            else:
                for k in range(5):
                    px = ox - 100 + k * 50
                    ctx.move_to(px - 18, GROUND); ctx.line_to(px - 18, GROUND - 160); ctx.line_to(px, GROUND - 185)
                    ctx.line_to(px + 18, GROUND - 160); ctx.line_to(px + 18, GROUND); ctx.close_path(); fill(ctx, hexc("ffffff"))
                ctx.rectangle(ox - 130, GROUND - 130, 260, 18); ctx.rectangle(ox - 130, GROUND - 60, 260, 18); fill(ctx, hexc("e9ecef"))
        win = 0.38
        if abs(t - te) < win:
            u = (t - te + win) / (2 * win)
            hgt = {"box": 260, "dog": 230, "fence": 330}[kind]
            y = HIP - hgt * math.sin(math.pi * u)
            if kind == "box":
                pose = P_JUMP
            else:
                pose = P_TUCK; rot = 2 * math.pi * smooth(u) * (1 if kind == "fence" else 1)
                y += 50 * math.sin(math.pi * u)
    wet = t > L[1] + 1.2
    expr = "determined" if t < L[1] + 1.0 else "sad"
    stickman(ctx, PK_X, y, pose, rot=rot, expr=expr, t=t, wet=wet, **KAN)
    if t < E[0] + 0.3:
        motion_lines(ctx, PK_X, y - 40, -1, t, a=0.45)
    for kind, te in ev:
        s, a = pop(t, te - 0.1, te + 0.5)
        lab = {"box": "กระโดด!", "dog": "ม้วนตัว!", "fence": "ตีลังกา!"}[kind]
        ui(lambda c, lab=lab, s=s, a=a: text(c, lab, OW / 2, 520, 110, s, -0.05, a, fill=(255, 255, 255), stroke=(230, 57, 70), sw=12))
    # rain cloud following Kan
    if t > L[1]:
        u = ease_out(seg(t, L[1] + 0.1, L[1] + 1.4))
        cx = lerp(W + 300, PK_X + 20, u)
        cy = 380 + math.sin(t * 2) * 8
        rain = seg(t, L[1] + 1.1, L[1] + 1.4)
        if rain > 0:
            rnd = random.Random(3)
            for k in range(46):
                rx = cx - 150 + rnd.random() * 300
                ph = (t * 2.4 + rnd.random()) % 1
                ry = cy + 40 + ph * (GROUND - cy - 40)
                ctx.move_to(rx, ry); ctx.line_to(rx - 6, ry + 34)
                ctx.set_source_rgba(0.3, 0.55, 0.95, 0.75 * rain); ctx.set_line_width(4); ctx.stroke()
        flash = 0.0
        tl = E[2] - 1.0
        if tl < t < tl + 0.35:
            flash = 1 - seg(t, tl, tl + 0.35)
            ctx.move_to(cx + 10, cy + 40); ctx.line_to(cx - 30, cy + 140); ctx.line_to(cx + 10, cy + 140); ctx.line_to(cx - 40, cy + 260)
            stroke(ctx, hexc("ffd23f"), 12, flash)
        cloud(ctx, cx, cy, 1.4, mix(hexc("6c757d"), (1, 1, 1), flash * 0.6))
        if t > L[1] + 1.4:
            ctx.save(); ctx.translate(cx, cy + 10)
            ctx.move_to(-40, -5); ctx.line_to(-15, 5); ctx.move_to(40, -5); ctx.line_to(15, 5); stroke(ctx, INK, 6)
            ctx.arc(0, 40, 22, math.pi + 0.4, 2 * math.pi - 0.4); stroke(ctx, INK, 5); ctx.restore()
        if flash > 0:
            ctx.rectangle(0, 0, W, H); fill(ctx, (1, 1, 1), flash * 0.5)


def sc_office(ctx, t, S):
    L, E, D = S["L"], S["E"], S["D"]
    if t < L[1]:
        vgrad(ctx, 0, GROUND, hexc("9ad1ff"), hexc("fef6e4"))
        ctx.rectangle(560, 80, 800, GROUND - 80); fill(ctx, hexc("adb5bd"))
        for r in range(5):
            for c in range(5):
                ctx.rectangle(600 + c * 152, 200 + r * 110, 112, 74); fill(ctx, hexc("dfe7fd"))
        rrect(ctx, 650, 100, 620, 80, 12); fill(ctx, hexc("264653"))
        text(ctx, "บริษัท สติก จำกัด", 960, 140, 48, 1, 0, 1, fill=(255, 255, 255), stroke=(38, 70, 83), sw=0)
        ctx.rectangle(860, 760, 200, GROUND - 760); fill(ctx, hexc("90e0ef"))
        ctx.rectangle(860, 760, 200, GROUND - 760); stroke(ctx, hexc("495057"), 8)
        ctx.rectangle(0, GROUND, W, H - GROUND); fill(ctx, hexc("d8d2c8"))
        u = seg(t, 0.2, E[0] - 0.2)
        x = lerp(120, 900, u)
        stickman(ctx, x, HIP, p_walk(t, 1.1) if u < 1 else p_stand(t), expr="tired", t=t, wet=True, **KAN)
        for k in range(10):  # dripping trail
            dx = x - 60 - k * 90
            if dx > 80:
                ctx.save(); ctx.translate(dx, GROUND + 18); ctx.scale(1.8, 0.5); ctx.arc(0, 0, 18, 0, 6.3); ctx.restore()
                fill(ctx, hexc("90c2ff"), 0.6)
        return
    # interior
    ctx.rectangle(0, 0, W, H); fill(ctx, hexc("dde5ee"))
    ctx.rectangle(0, 600, W, 8); fill(ctx, hexc("c4ced9"))
    ctx.rectangle(0, GROUND, W, H - GROUND); fill(ctx, hexc("9aa5b1"))
    clock(ctx, 1600, 220, 55, 0.4, 2.6)
    for i, dx in enumerate((380, 980, 1500)):
        ctx.rectangle(dx - 170, 720, 340, 22); fill(ctx, hexc("8d6e57"))
        ctx.rectangle(dx - 150, 742, 18, 193); ctx.rectangle(dx + 132, 742, 18, 193); fill(ctx, hexc("6d4c3d"))
        rrect(ctx, dx - 80, 590, 160, 110, 8); fill(ctx, hexc("343a40"))
        ctx.rectangle(dx - 10, 700, 20, 20); fill(ctx, hexc("343a40"))
        ctx.rectangle(dx + 120, 800, 90, 12); ctx.rectangle(dx + 150, 812, 12, 120); fill(ctx, hexc("495057"))
    emoji(ctx, "🪴", 120, 850, 150)
    if t < L[2]:
        k = t - L[1]
        u = seg(k, 0, 1.0)
        x = lerp(250, 700, u)
        face = 1 if (k < 1.2 or k > 2.3) else -1
        if 1.8 < k < 2.3: face = 1 if int(k * 6) % 2 else -1
        J = stickman(ctx, x, HIP, p_walk(k, 1.1) if u < 1 else p_stand(t), face=face, expr="tired", t=t, **KAN)
        s, a = pop(t, L[1] + 0.8)
        ui(lambda c: text(c, "เงียบ...", OW / 2, 520, 110, s, 0, a * 0.95, fill=(255, 255, 255), stroke=(108, 117, 125), sw=10))
        if k > 1.2:
            ph = (t * 3) % 1
            emoji(ctx, "🦗", 1050, 900, 70)
            text(ctx, "จิ้บ จิ้บ", 1050, 830 - ph * 10, 36, 1, 0, 1 - ph * 0.5, fill=(40, 40, 50), stroke=(255, 255, 255), sw=5)
        return
    k = t - L[2]
    shock_t = E[2] - L[2] - 0.6
    fall = seg(k, shock_t + 0.9, shock_t + 1.2)
    if fall > 0:
        rot = -math.pi / 2 * ease_in(fall)
        stickman(ctx, 700 - 40 * fall, HIP + 90 * fall, blend(P_SHOCK, dict(rl1=0.6, ll1=0.9), fall), rot=rot,
                 expr="shock", t=t, **KAN)
        if fall >= 1:
            for k2 in range(3):
                a = t * 4 + k2 * 2.1
                emoji(ctx, "⭐", 560 + math.cos(a) * 70, 700 + math.sin(a) * 25, 45)
    else:
        sh = k > shock_t
        pose = dict(ra1=1.9, ra2=0.9, la1=0.2) if not sh else blend(P_SHOCK, dict(dy=math.sin(t * 50) * 3), 1)
        J = stickman(ctx, 700, HIP, pose, expr="shock" if sh else "tired", t=t, **KAN)
        if not sh:
            rrect(ctx, J["hand"][0] - 18, J["hand"][1] - 50, 36, 64, 6); fill(ctx, INK)
    # big phone overlay
    pz = smooth(seg(k, 0.5, 0.85)) * (1 - smooth(seg(k, shock_t + 0.6, shock_t + 0.9)))
    if pz > 0.01:
      def _phone(c, pz=pz):
        PX, PY = OW / 2 + 200, 900
        c.save(); c.translate(PX, PY); c.scale(pz, pz); c.rotate(0.06)
        rrect(c, -190, -330, 380, 660, 46); fill(c, INK)
        rrect(c, -170, -300, 340, 600, 30); fill(c, hexc("f8f9fa"))
        rrect(c, -140, -230, 280, 300, 20); fill(c, (1, 1, 1)); rrect(c, -140, -230, 280, 300, 20); stroke(c, hexc("dee2e6"), 4)
        c.rectangle(-140, -230, 280, 80); fill(c, hexc("e63946"))
        c.restore()
        text(c, "วันนี้", PX - 30, PY - 260, 40, pz, 0.06, 1, fill=(40, 40, 50), stroke=(255, 255, 255), sw=0)
        text(c, "อาทิตย์", PX - 8, PY - 175, 54, pz, 0.06, 1, fill=(255, 255, 255), stroke=(230, 57, 70), sw=0)
        text(c, "11", PX + 2, PY - 70, 150, pz, 0.06, 1, fill=(40, 40, 50), stroke=(255, 255, 255), sw=0)
        text(c, "วันหยุด 🎉" if False else "วันหยุด!", PX + 15, PY + 190, 60, pz, 0.06, 1, fill=(42, 157, 143), stroke=(255, 255, 255), sw=0)
      ui(_phone)
    if k > shock_t:
        s, a = pop(k, shock_t)
        ui(lambda c: text(c, "วันอาทิตย์!?", OW / 2, 520, 130, s * (1 + 0.04 * math.sin(t * 30)), -0.05, a,
                          fill=(255, 214, 10), stroke=(230, 57, 70), sw=13))


def park_bg(ctx, t, sunset=0.0):
    vgrad(ctx, 0, GROUND, mix(hexc("8fd3ff"), hexc("ff9e7a"), sunset), mix(hexc("fff3d6"), hexc("ffd6a5"), sunset))
    ctx.arc(1600, lerp(180, 560, sunset), 75, 0, 6.3); fill(ctx, mix(hexc("ffd23f"), hexc("ff7b54"), sunset))
    for k in range(3):
        cx = (300 + k * 700 + t * 15) % (W + 400) - 200
        cloud(ctx, cx, 150 + (k % 2) * 80, 0.9, mix((1, 1, 1), hexc("ffd1dc"), sunset))
    ctx.arc(500, GROUND + 650, 900, math.pi, 2 * math.pi); fill(ctx, mix(hexc("b5e48c"), hexc("c9a66b"), sunset * 0.4))
    for x, s in ((150, 1.1), (1780, 1.2), (1350, 0.8)):
        tree(ctx, x, GROUND, s, math.sin(t * 1.3 + x) * 8)
    ground(ctx, *(("9bd07d", "86bf69") if sunset < 0.5 else ("a9c47f", "93ad6c")))
    for k in range(9):
        fx = 90 + k * 215
        emoji(ctx, "🌼" if k % 2 else "🌷", fx, GROUND + 60 + (k % 3) * 25, 50)


def bench(ctx, x):
    ctx.rectangle(x - 200, 835, 400, 22); fill(ctx, hexc("a0522d"))
    ctx.rectangle(x - 200, 740, 400, 18); ctx.rectangle(x - 200, 775, 400, 18); fill(ctx, hexc("b5653a"))
    for lx in (x - 170, x + 160):
        ctx.rectangle(lx, 740, 14, GROUND - 740); fill(ctx, hexc("5c3d2e"))


def guitar(ctx, J, t, face=1):
    hx, hy = J["hip"]
    ctx.save(); ctx.translate(hx + 30 * face, hy - 45); ctx.scale(face, 1); ctx.rotate(-0.55)
    ctx.move_to(40, -10); ctx.line_to(230, -10); stroke(ctx, hexc("6d4c3d"), 16)
    ctx.rectangle(222, -24, 34, 28); fill(ctx, hexc("6d4c3d"))
    ctx.arc(0, -10, 58, 0, 6.3); fill(ctx, hexc("e76f51"))
    ctx.arc(55, -10, 42, 0, 6.3); fill(ctx, hexc("e76f51"))
    ctx.arc(20, -10, 17, 0, 6.3); fill(ctx, hexc("3d2b1f"))
    ctx.restore()


def p_guitar(t):
    s = math.sin(t * 2 * math.pi * 1.6)
    return dict(P_SIT, ra1=0.55 + 0.18 * s, ra2=1.0, la1=1.25, la2=0.35, head=0.12 * math.sin(t * 3.2))


def sc_park(ctx, t, S):
    L, E, D = S["L"], S["E"], S["D"]
    sunset = smooth(seg(t, L[3] - 0.5, L[3] + 2))
    park_bg(ctx, t, sunset)
    bench(ctx, 960)
    if t < L[1]:
        k = t
        jump = seg(t, L[0] + 1.7, L[0] + 2.2)
        y = HIP - 160 * math.sin(math.pi * jump)
        pose = P_JUMP if 0 < jump < 1 else (p_stand(t) if t > L[0] + 0.6 else dict(P_SHOCK))
        J = stickman(ctx, 700, y, pose, expr="happy" if t > L[0] + 0.7 else "shock", t=t, **KAN)
        s, a = pop(t, L[0] + 0.8)
        emoji(ctx, "💡", J["top"][0], J["top"][1] - 90 + math.sin(t * 4) * 6, 120 * s, 0, a)
        if a > 0:
            for r in range(8):
                ang = r * math.pi / 4 + t
                rx, ry = J["top"][0] + math.cos(ang) * 95 * s, J["top"][1] - 95 + math.sin(ang) * 95 * s
                ctx.move_to(rx, ry); ctx.line_to(rx + math.cos(ang) * 20, ry + math.sin(ang) * 20)
            stroke(ctx, hexc("ffb703"), 6, a)
        return
    # Kan on the bench with guitar
    J = stickman(ctx, 960, 760, p_guitar(t), expr="happy", t=t, **KAN)
    guitar(ctx, J, t)
    ctx.arc(J["hand"][0], J["hand"][1], 9, 0, 6.3); fill(ctx, INK)
    for k in range(4):
        ph = (t * 0.5 + k / 4) % 1
        emoji(ctx, "🎵" if k % 2 else "🎶", 1080 + ph * 260 + math.sin(ph * 9) * 30, 640 - ph * 420, 70, math.sin(ph * 6) * 0.3,
              math.sin(ph * math.pi))
    if t > L[2]:
        k = t - L[2]
        spots = [(-200, 560, 0), (W + 200, 1360, 1), (W + 300, 1560, 2)]
        for i, (sx, fx, seed) in enumerate(spots):
            u = seg(k, 0.1 + i * 0.3, 1.4 + i * 0.3)
            x = lerp(sx, fx, smooth(u))
            face = 1 if fx > sx else -1
            if u < 1:
                pose, expr = p_walk(k), "happy"
            else:
                pose, expr = p_dance(t, BPM, seed, 1.0 if sunset < 0.5 else 0.7), "happy"
                face = 1 if fx < 960 else -1
            stickman(ctx, x, HIP, pose, face=face, expr=expr, t=t, **FRIENDS[i])
        if t > L[3]:
            for h in range(5):
                ph = (t * 0.35 + h / 5) % 1
                emoji(ctx, "❤️" if h % 2 else "💛", 200 + h * 380 + math.sin(ph * 7) * 30, 820 - ph * 600, 55, 0, math.sin(ph * math.pi) * 0.9)


def sc_outro(ctx, t, S):
    L, E, D = S["L"], S["E"], S["D"]
    park_bg(ctx, t + 100, 1.0)
    xs = [560, 820, 1100, 1360]
    for i, x in enumerate(xs):
        st = dict(KAN) if i == 1 else dict(FRIENDS[[0, 0, 1, 2][i]])
        ph = t + i * 0.3
        stickman(ctx, x, HIP, p_wave(ph) if (int(t / 2.5) + i) % 2 == 0 else p_dance(t, BPM, i, 0.8),
                 face=1 if x < 960 else -1, expr="talk" if (i == 1 and L[0] < t < E[0]) else "happy", t=t, **st)
    s, a = pop(t, 0.3)
    pulse = 1 + 0.05 * math.sin(t * 6)
    s2, a2 = pop(t, L[0] + 0.4)
    s3, a3 = pop(t, L[0] + 0.9)
    def _btn(c):
        if s > 0.01:
            c.save(); c.translate(OW / 2, 520); c.scale(s * pulse, s * pulse)
            rrect(c, -330, -85, 660, 170, 85); fill(c, hexc("e63946")); c.restore()
        text(c, "กดติดตาม", OW / 2 + 45, 522, 88, s * pulse, 0, a, fill=(255, 255, 255), stroke=(200, 40, 55), sw=0)
        emoji(c, "🔔", OW / 2 - 225, 520, 95 * s * pulse, math.sin(t * 12) * 0.25, a)
        emoji(c, "👍", OW / 2 + 330, 380, 150 * s2, math.sin(t * 3) * 0.15, a2)
        emoji(c, "💬", OW / 2 - 330, 380, 130 * s2, -math.sin(t * 3) * 0.15, a2)
        text(c, "วันจันทร์ของเธอเป็นไงบ้าง?", OW / 2, 680, 62, s3, 0, a3, fill=(255, 255, 255), stroke=(40, 40, 50), sw=8)
    ui(_btn)


DRAW = dict(intro=sc_intro, bedroom=sc_bedroom, kitchen=sc_kitchen, busstop=sc_busstop,
            parkour=sc_parkour, office=sc_office, park=sc_park, outro=sc_outro)


# ---------------------------------------------------------------- audio synthesis
def tarr(d): return np.arange(int(d * SR)) / SR


def pluck(f, d=1.2, bright=1.0):
    t = tarr(d); out = np.zeros_like(t)
    for k in range(1, 7):
        out += (1 / k ** 1.3) * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.2 + k * 1.8 / bright))
    return out * np.minimum(1, t / 0.004) * 0.35


def note(n): return 440 * 2 ** ((n - 69) / 12)


def synth_music(total):
    bpm = BPM; beat = 60 / bpm; bar = 4 * beat
    chords = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]
    loop_len = 4 * bar; n = int(loop_len * SR) + SR * 2
    arp = np.zeros(n); bass = np.zeros(n); drums = np.zeros(n); lead = np.zeros(n)
    def add(buf, t0, sig):
        i = int(t0 * SR); j = min(n, i + len(sig)); buf[i:j] += sig[:j - i]
    patt = [0, 1, 2, 3, 2, 1, 2, 1]
    melody = [72, None, 76, 74, 72, None, 67, None, 71, None, 74, 72, 71, None, 67, None,
              69, None, 72, 74, 76, None, 74, 72, 69, None, 72, None, 69, 67, None, None]
    rnd = np.random.default_rng(1)
    for b, ch in enumerate(chords):
        for e in range(8):
            add(arp, b * bar + e * beat / 2, pluck(note(ch[patt[e]]), 1.0) * (0.8 if e % 2 else 1))
            m = melody[b * 8 + e]
            if m: add(lead, b * bar + e * beat / 2, pluck(note(m), 0.9, 1.8) * 0.8)
        for q in range(4):
            t = tarr(beat * 0.95)
            add(bass, b * bar + q * beat, np.sin(2 * np.pi * note(ch[0] - 24) * t) * np.exp(-t * 3) * 0.55)
            k = tarr(0.3); kick = np.sin(2 * np.pi * (45 + 90 * np.exp(-k * 25)) * k) * np.exp(-k * 9)
            if q in (0, 2): add(drums, b * bar + q * beat, kick * 0.9)
            if q in (1, 3):
                s = tarr(0.18); add(drums, b * bar + q * beat, rnd.standard_normal(len(s)) * np.exp(-s * 22) * 0.28)
            for hh in (0.5,):
                s = tarr(0.05); hat = np.diff(rnd.standard_normal(len(s) + 1)) * np.exp(-s * 70) * 0.12
                add(drums, b * bar + (q + hh) * beat, hat)
    def tile(buf):
        L = int(loop_len * SR); body = buf[:L].copy(); body[:n - L] += buf[L:n]  # wrap tails
        reps = int(total * SR / L) + 2
        return np.tile(body, reps)[:int(total * SR)]
    return tile(arp), tile(bass), tile(drums), tile(lead)


def sfx(name):
    rnd = np.random.default_rng(abs(hash(name)) % 1000)
    if name == "alarm":
        t = tarr(1.8); sq = np.sign(np.sin(2 * np.pi * 1250 * t)) * 0.18
        gate = ((t * 12) % 1 < 0.55) & ((t * 2) % 1 < 0.8)
        return sq * gate
    if name == "whoosh":
        t = tarr(0.45); nz = rnd.standard_normal(len(t))
        out = np.zeros_like(t); a = 0
        cut = 0.02 + 0.25 * np.sin(np.pi * t / 0.45)
        for i in range(len(t)): a += cut[i] * (nz[i] - a); out[i] = a
        return out * np.sin(np.pi * t / 0.45) * 0.6
    if name == "pop":
        t = tarr(0.15); return np.sin(2 * np.pi * (300 + 2500 * t) * t) * np.exp(-t * 25) * 0.6
    if name == "boing":
        t = tarr(0.6); f = 180 + 90 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 4)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) * 0.5
    if name == "jump":
        t = tarr(0.2); return np.sin(2 * np.pi * np.cumsum(350 + 1600 * t) / SR) * np.exp(-t * 10) * 0.35
    if name == "thud":
        t = tarr(0.4); return (np.sin(2 * np.pi * 70 * t) * 0.8 + rnd.standard_normal(len(t)) * 0.2) * np.exp(-t * 12) * 0.8
    if name == "tap":
        t = tarr(0.08); return rnd.standard_normal(len(t)) * np.exp(-t * 80) * 0.5
    if name == "ding":
        t = tarr(1.0); return (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2349 * t)) * np.exp(-t * 4) * 0.3
    if name == "sting":
        out = []
        for f, d in ((392, 0.22), (370, 0.22), (349, 0.22), (330, 0.9)):
            t = tarr(d); out.append((np.sign(np.sin(2 * np.pi * f * t)) * 0.12 + np.sin(2 * np.pi * f / 2 * t) * 0.25)
                                    * np.minimum(1, (d - t) / 0.05))
        return np.concatenate(out)
    if name == "engine":
        t = tarr(2.8); f = 55 + 25 * np.minimum(1, t / 1.5)
        saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return saw * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * np.minimum(1, (2.8 - t) / 1.2) * 0.3
    if name == "thunder":
        t = tarr(2.0); nz = rnd.standard_normal(len(t))
        out = np.convolve(nz, np.ones(60) / 60, "same")
        return out * np.exp(-t * 2) * (1 + np.sin(2 * np.pi * 3 * t)) * 2.2
    if name == "cricket":
        t = tarr(2.5); return np.sin(2 * np.pi * 4500 * t) * ((t * 7) % 1 < 0.15) * (np.sin(2 * np.pi * 60 * t) > 0) * 0.08
    if name == "bark":
        out = []
        for _ in range(2):
            t = tarr(0.16); out.append(np.sin(2 * np.pi * np.cumsum(500 - 1500 * t) / SR) * np.exp(-t * 15) * 0.5)
            out.append(np.zeros(int(0.08 * SR)))
        return np.concatenate(out)
    if name == "chomp":
        t = tarr(0.12); return rnd.standard_normal(len(t)) * np.exp(-t * 40) * 0.5 * np.sin(2 * np.pi * 30 * t) ** 2
    if name == "door":
        t = tarr(0.35); return (np.sin(2 * np.pi * 110 * t) * 0.6 + rnd.standard_normal(len(t)) * 0.25) * np.exp(-t * 14)
    raise KeyError(name)


def scene_sfx(S):
    L, E, D, n = S["L"], S["E"], S["D"], S["name"]
    if n == "intro": return [(L[0] + 0.3, "whoosh"), (L[0] + 0.85, "boing"), (0.1, "pop"), (L[1] + 0.3, "pop")]
    if n == "bedroom":
        return [(L[1], "alarm"), (L[2] + 1.0, "tap"), (L[3] + 0.3, "whoosh"), (D - 1.5, "jump"), (D - 1.2, "sting")]
    if n == "kitchen":
        ev = [(L[0] + 0.25 + i * (E[0] - L[0]) / 4.2, "whoosh") for i in range(4)]
        return ev + [(L[1] + 0.3, "pop"), (L[1] + 0.9, "chomp"), (L[1] + 1.4, "whoosh"), (L[1] + 2.5, "door")]
    if n == "busstop":
        return [(L[1] + 0.1, "engine"), (L[1] + 1.5, "thud"), (L[2] + 0.3, "ding"), (L[2] + 1.3, "whoosh")]
    if n == "parkour":
        ev = []
        for kind, te in parkour_events(S):
            ev += [(te - 0.38, "jump"), (te - 0.1, "whoosh")]
            if kind == "dog": ev.append((te - 0.6, "bark"))
        return ev + [(E[2] - 1.0, "thunder")]
    if n == "office":
        sh = E[2] - 0.6
        return [(L[1] + 0.1, "door"), (L[1] + 1.2, "cricket"), (L[2] + 0.5, "pop"), (sh, "sting"), (sh + 1.2, "thud")]
    if n == "park": return [(L[0] + 0.8, "ding"), (L[0] + 1.7, "jump")]
    if n == "outro": return [(0.3, "pop"), (L[0] + 0.4, "pop")]
    return []


def build_audio(timeline, total):
    N = int(total * SR) + SR
    narr = np.zeros(N); fx = np.zeros(N); mask = np.zeros(N)
    for S in timeline:
        for lt, clip in zip(S["L"], S["clips"]):
            i = int((S["start"] + lt) * SR); narr[i:i + len(clip)] += clip; mask[i:i + len(clip)] = 1
        for tt, name in scene_sfx(S):
            s = sfx(name); i = int((S["start"] + tt) * SR); j = min(N, i + len(s)); fx[i:j] += s[:j - i]
        if S["name"] == "parkour":   # rain bed under the cloud
            a, b = int((S["start"] + S["L"][1] + 1.1) * SR), int((S["start"] + S["D"]) * SR)
            nz = np.random.default_rng(5).standard_normal(b - a)
            rain = np.convolve(nz, np.ones(8) / 8, "same") * 0.12
            ramp = np.minimum(1, np.arange(b - a) / SR / 0.5) * np.minimum(1, (b - a - np.arange(b - a)) / SR / 0.4)
            fx[a:b] += rain * ramp
    arp, bass, drums, lead = synth_music(N / SR)
    tt = np.arange(N) / SR
    park = next(S for S in timeline if S["name"] == "park")
    p1, p2 = park["start"] + park["L"][1], park["start"] + park["L"][2]
    lvl = np.where(tt < p1, 1.0, 1.35)
    drum_g = np.clip((tt - p2) / 1.0, 0, 1) + np.where(tt < 8, 0, 0) * 0
    lead_g = np.clip((tt - p1) / 1.5, 0, 1)
    # quiet the music during the rain gag / office silence for comedic contrast
    off = next(S for S in timeline if S["name"] == "office")
    silent_a, silent_b = off["start"] + off["L"][1], off["start"] + off["D"]
    lvl = lvl * np.where((tt > silent_a) & (tt < silent_b), 0.15, 1.0)
    # duck under narration (smoothed)
    k = int(0.25 * SR); m = np.convolve(mask, np.ones(k) / k, "same")
    duck = 1 - 0.55 * m
    music = (arp * 0.55 + bass * 0.5 + drums * 0.45 * drum_g + lead * 0.5 * lead_g) * lvl * duck * 0.55
    fade = np.minimum(1, tt / 1.5) * np.minimum(1, (total - tt) / 2.5).clip(0, 1)
    mixd = (narr * 1.0 + fx * 0.7 + music) * fade
    mixd = np.tanh(mixd * 1.1) / np.tanh(1.1)
    mixd = mixd / max(1e-6, np.abs(mixd).max()) * 0.92
    stereo = np.stack([mixd, mixd], 1)
    return stereo[:int(total * SR)]


# ---------------------------------------------------------------- render
CAM = {"scene": None, "cx": 960.0, "z": 1.2}
TOTAL = [1.0]


def camera_target(S, t):
    """director's shot plan: (zoom, centre-x or None = follow Kan)."""
    n, L, E, D = S["name"], S["L"], S["E"], S["D"]
    if n == "intro": return 1.5, 990
    if n == "bedroom": return (1.45, 760) if t < D - 1.5 else (1.6, None)
    if n == "kitchen":
        if t < L[1]: return 1.4, None
        return 1.5, None
    if n == "busstop":
        if t < L[1]: return 1.45, None
        if t < L[2]: return 1.05, 1250
        return 1.6, None
    if n == "parkour": return 1.35, PK_X + 160
    if n == "office":
        if t < L[2]: return 1.45, None
        return 1.3, 860
    if n == "park":
        if t < L[1]: return 1.5, None
        if t < L[2]: return 1.5, 960
        return 0.95, 1000
    return 1.1, 960


def director_fx(S, t):
    """punch-ins and impact shakes, keyed to the story beats."""
    n, L, E, D = S["name"], S["L"], S["E"], S["D"]
    p = 0.0; sx = sy = 0.0
    if n == "intro":
        sy += shake_at(t, L[0] + 0.85, 16); p += punch_at(t, L[1] + 0.2, 0.1)
    elif n == "bedroom":
        if L[1] <= t < L[1] + 1.8: sx += math.sin(t * 90) * 5
        p += punch_at(t, L[1], 0.12, 1.8) + punch_at(t, L[3] + 0.3, 0.1, 1.5) + punch_at(t, D - 1.2, 0.12)
        sy += shake_at(t, D - 1.15, 16)
    elif n == "kitchen":
        p += punch_at(t, L[1] + 0.85, 0.1)
    elif n == "busstop":
        p += punch_at(t, L[1] + 0.3, 0.08, 1.0) + punch_at(t, L[2] + 0.3, 0.15, 0.8)
        sx += shake_at(t, L[2] + 0.3, 10)
    elif n == "parkour":
        for kind, te in parkour_events(S): sy += shake_at(t, te + 0.38, 12, 0.25)
        sx += shake_at(t, E[2] - 1.0, 24, 0.45); p += punch_at(t, L[1] + 1.2, 0.1, 1.2)
    elif n == "office":
        sh = E[2] - 0.6
        p += punch_at(t, L[1] + 0.8, 0.06, 1.2) + punch_at(t, sh, 0.22, 0.9)
        sx += shake_at(t, sh, 14); sy += shake_at(t, sh + 1.2, 24)
    elif n == "park":
        p += punch_at(t, L[0] + 0.8, 0.1)
    return p, sx, sy


def render(ctx, timeline, T):
    S = next((s for s in timeline if s["start"] <= T < s["start"] + s["D"]), timeline[-1])
    t = T - S["start"]
    UI.clear()
    zt, cxt = camera_target(S, t)
    if cxt is None: cxt = KAN_POS[0]
    if CAM["scene"] != S["name"]:
        CAM.update(scene=S["name"], cx=float(cxt), z=float(zt))
    else:
        CAM["cx"] += (cxt - CAM["cx"]) * 0.16
        CAM["z"] += (zt - CAM["z"]) * 0.12
    p, sx, sy = director_fx(S, t)
    z = CAM["z"] * (1 + p)
    vw = OW / z
    cx = clamp(CAM["cx"], vw / 2, W - vw / 2)
    stage = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, int(math.ceil(H * z)))
    sc = cairo.Context(stage)
    sc.set_source_rgb(1, 1, 1); sc.paint()
    sc.scale(z, z); sc.translate(-(cx - vw / 2), 0)
    DRAW[S["name"]](sc, t, S)
    stage.flush()
    oy = 1400 - GROUND * z + sy
    pat = cairo.SurfacePattern(stage); pat.set_extend(cairo.EXTEND_PAD)
    pat.set_matrix(cairo.Matrix(x0=-sx, y0=-oy))
    ctx.save(); ctx.set_operator(cairo.OPERATOR_SOURCE); ctx.set_source(pat); ctx.paint(); ctx.restore()
    # soft vignette
    g = cairo.RadialGradient(OW / 2, OH * 0.5, OH * 0.35, OW / 2, OH * 0.5, OH * 0.8)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.28)
    ctx.rectangle(0, 0, OW, OH); ctx.set_source(g); ctx.fill()
    # series header
    idx = timeline.index(S)
    if idx > 0:
        hs = text_surf("วันจันทร์ของก้าน · EP.1", 40, fill=(255, 255, 255), stroke=(0, 0, 0), sw=0)
        w = hs.get_width() + 20
        rrect(ctx, OW / 2 - w / 2, 225, w, 64, 32); fill(ctx, hexc("e63946"), 0.92)
        blit(ctx, hs, OW / 2, 257)
    for fn in UI: fn(ctx)
    # captions (Shorts style, inside the safe zone)
    for i, (lt, et) in enumerate(zip(S["L"], S["E"])):
        if lt - 0.05 <= t < et + 0.2:
            a = seg(t, lt - 0.05, lt + 0.08) * (1 - seg(t, et + 0.1, et + 0.2))
            ts = text_surf(S["lines"][i], 60, fill=(255, 255, 255), stroke=(15, 15, 20), sw=9, maxw=960)
            blit(ctx, ts, OW / 2, 1610, 0.96 + 0.04 * ease_out(seg(t, lt, lt + 0.15)), 0, a)
    # progress bar
    ctx.rectangle(0, OH - 10, OW, 10); fill(ctx, (1, 1, 1), 0.25)
    ctx.rectangle(0, OH - 10, OW * T / TOTAL[0], 10); fill(ctx, hexc("e63946"))
    # quick dips between scenes
    fade = 0.0
    if idx > 0: fade = max(fade, 1 - seg(t, 0, 0.2))
    if idx < len(timeline) - 1: fade = max(fade, seg(t, S["D"] - 0.15, S["D"]))
    else: fade = max(fade, seg(t, S["D"] - 0.9, S["D"] - 0.1))
    if fade > 0:
        ctx.rectangle(0, 0, OW, OH); ctx.set_source_rgba(0.08, 0.08, 0.1, fade); ctx.fill()


def main():
    timeline, total = build_timeline()
    TOTAL[0] = total
    print(f"total length: {total:.1f}s")
    for S in timeline:
        print(f"  {S['name']:8s} start {S['start']:6.1f}s  dur {S['D']:5.1f}s")
    wav = os.path.join(BUILD, "mix.wav")
    write_wav(wav, build_audio(timeline, total))
    print("audio done")
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(surf)
    if PREVIEW:
        for S in timeline:
            for frac in (0.15, 0.4, 0.65, 0.9):
                T = S["start"] + S["D"] * frac
                for k in range(20, -1, -1):          # warm up the camera smoothing
                    render(ctx, timeline, max(S["start"], T - k / FPS))
                surf.write_to_png(os.path.join(BUILD, f"prev_{S['name']}_{int(frac*100)}.png"))
        print("previews written"); return
    frames = int(total * FPS)
    vid = os.path.join(BUILD, "video.mp4")
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{OW}x{OH}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", vid],
                            stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    t0 = time.time()
    for f in range(frames):
        render(ctx, timeline, f / FPS)
        surf.flush(); proc.stdin.write(bytes(surf.get_data()))
        if f % 300 == 0: print(f"frame {f}/{frames}  {time.time() - t0:.0f}s", flush=True)
    proc.stdin.close(); proc.wait()
    final = os.path.join(OUT, "kan_monday_shorts_9x16.mp4")
    run(["ffmpeg", "-y", "-i", vid, "-i", wav, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-shortest", "-movflags", "+faststart", final])
    print("done ->", final)


if __name__ == "__main__":
    main()
