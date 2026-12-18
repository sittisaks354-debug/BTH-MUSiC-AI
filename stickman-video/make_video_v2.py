#!/usr/bin/env python3
"""วันจันทร์ของก้าน v2 — vertical 9:16 remake, 1.5x pace, multi-voice cast.

Team (see .claude/skills): scriptwriter, thai-voice-actor, video-director, stickman-designer, idea-generator.
Reuses the rig / props / synth from make_video.py.
"""
import hashlib, math, os, random, subprocess, sys, time, urllib.parse, urllib.request
import numpy as np
import cairo
import make_video as V
from make_video import (stickman, blend, p_stand, p_walk, p_run, p_wave, p_dance, p_guitar, P_JUMP, P_TUCK,
                        P_SHOCK, KAN, FRIENDS, INK, hexc, mix, lerp, seg, clamp, smooth, ease_in, ease_out,
                        back_out, pop, rrect, fill, stroke, cloud, tree, clock, bus, guitar, emoji_surf,
                        text_surf, blit, sfx, pluck, note, read_wav, write_wav, SR)

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_v2"); os.makedirs(BUILD, exist_ok=True)
OUT = os.path.join(HERE, "output")
OW, OH, FPS = 1080, 1920, 30          # output 9:16
SS = 1.5                               # logical -> output scale
W, H = 720, 1280                       # logical world
GROUND = 900
HIP = GROUND - 143
PREVIEW = "--preview" in sys.argv

# ---------------------------------------------------------------- cast (voice actor skill)
VOICE = {  # pitch, tempo  (tempo 1.5 = requested 1.5x speed)
    "NARR": (0.96, 1.5), "KAN": (1.22, 1.45), "FR1": (1.38, 1.45), "FR2": (0.84, 1.4), "CAT": (1.7, 1.2)}
CAP_STROKE = {"NARR": (25, 25, 32), "KAN": (200, 30, 45), "FR1": (30, 90, 170), "FR2": (30, 120, 60),
              "CAT": (200, 110, 20)}
NAME = {"KAN": "ก้าน", "FR1": "ฟ้า", "FR2": "ต้น", "CAT": "เหมียว"}

# ---------------------------------------------------------------- script (scriptwriter skill)
SCENES = [
    ("cold", [
        ("c1", "KAN", "วันอาทิตย์!? ล้อเล่นใช่มั้ยเนี่ย!"),
        ("c2", "NARR", "เดี๋ยวๆ ก่อนจะมาถึงจุดนี้ ย้อนกลับไปตอนเช้ากันก่อน"),
    ]),
    ("intro", [
        ("i1", "NARR", "สวัสดีทุกคน! นี่คือ ก้าน สติกแมนธรรมดาๆ ที่ชีวิตไม่ค่อยธรรมดา"),
        ("i2", "KAN", "หวัดดีครับ ผมก้านเอง!"),
        ("i3", "NARR", "วันนี้วันจันทร์ และมันกำลังจะเป็น วันที่วุ่นที่สุดในชีวิตเขา"),
    ]),
    ("bedroom", [
        ("b1", "NARR", "หกโมงเช้า ก้านกำลังหลับฝันดี อยู่บนเตียงเลย"),
        ("b2", "NARR", "แล้วนาฬิกาปลุก ก็ดังลั่นห้อง กริ๊งงงง!"),
        ("b3", "KAN", "อื้อ... ขออีกห้านาทีน่า"),
        ("b4", "NARR", "ก้านกดเลื่อนไปอีกห้านาที เหมือนที่เราทุกคนชอบทำ"),
        ("b5", "NARR", "แต่ห้านาทีของก้าน ดันกลายเป็น หนึ่งชั่วโมงเต็มๆ"),
        ("b6", "KAN", "ตายแล้ว! สายแล้ววว!"),
    ]),
    ("kitchen", [
        ("k1", "NARR", "ก้านรีบสุดชีวิต แปรงฟัน แต่งตัว คว้ากระเป๋า ทุกอย่างในสิบวินาที"),
        ("k2", "NARR", "ขนมปังเด้งออกจากเครื่องปิ้ง ลอยเข้าปากพอดีเป๊ะ"),
        ("k3", "KAN", "ไม่มีเวลาแล้ว! ไปละ!"),
    ]),
    ("cat", [
        ("a1", "NARR", "เปิดประตูออกมา ก็เจอเจ้าเหมียวข้างบ้าน นั่งขวางทางอยู่"),
        ("a2", "KAN", "เหมียวจ๋า ขอทางหน่อยนะ"),
        ("a3", "CAT", "เมี้ยว"),
        ("a4", "NARR", "เหมียวไม่ขยับเลยสักนิด ก้านเลยกระโดดข้ามไป แบบนินจา"),
    ]),
    ("bus", [
        ("u1", "NARR", "ป้ายรถเมล์อยู่ตรงหน้าแล้ว อีกนิดเดียว อีกนิดเดียวเท่านั้น"),
        ("u2", "NARR", "แต่รถเมล์ก็ออกไปพอดีเป๊ะ ต่อหน้าต่อตาเลย"),
        ("u3", "KAN", "เดี๋ยวววว! รอด้วยยย!"),
        ("u4", "NARR", "ไม่เป็นไร ก้านตัดสินใจวิ่งไปเอง เปิดโหมดพาร์คัวร์เต็มสูบ"),
    ]),
    ("parkour", [
        ("p1", "NARR", "กระโดดข้ามกล่อง ม้วนตัวหลบน้องหมา ตีลังกาข้ามรั้ว เท่ไม่ไหวแล้ว"),
        ("p2", "NARR", "แต่จู่ๆ เมฆฝนก้อนนึง ก็ลอยมาหยุด อยู่บนหัวก้านพอดี"),
        ("p3", "KAN", "ฝนตกตรงนี้ที่เดียว เนี่ยนะ!"),
        ("p4", "NARR", "ใช่แล้ว ที่อื่นแดดออกสวยงาม มีแค่ก้านคนเดียวที่เปียก"),
    ]),
    ("office", [
        ("o1", "NARR", "ในที่สุด ก้านก็มาถึงออฟฟิศ ทั้งเปียก ทั้งเหนื่อย แต่ใจยังสู้"),
        ("o2", "KAN", "สวัสดีครับ... มีใครอยู่มั้ยครับ"),
        ("o3", "NARR", "เงียบกริบ ได้ยินแต่เสียงจิ้งหรีด"),
        ("o3b", "NARR", "ก้านเดินหาทั่วออฟฟิศ ห้องประชุมก็ว่าง ห้องกินข้าวก็ว่าง"),
        ("o4", "NARR", "ก้านหยิบมือถือ ขึ้นมาดูปฏิทิน แล้วก็ต้องช็อก"),
        ("o5", "KAN", "วันอาทิตย์!? ล้อเล่นใช่มั้ยเนี่ย!"),
    ]),
    ("park", [
        ("r1", "NARR", "หลังจากช็อกไปสามวินาที ก้านก็คิดได้"),
        ("r2", "KAN", "เอ้า! วันหยุดนี่นา ดีกว่าเดิมอีก!"),
        ("r3", "NARR", "ก้านเลยหยิบกีตาร์ ไปนั่งเล่นที่สวนสาธารณะ ชิลสุดๆ"),
        ("r4", "FR1", "เพลงเพราะจังเลย!"),
        ("r5", "FR2", "มาเต้นด้วยกันเถอะ!"),
        ("r6", "NARR", "เพื่อนๆ มารวมตัวกัน เต้นสนุก จนพระอาทิตย์ตก"),
        ("r7", "NARR", "บางที วันที่วุ่นวายที่สุด ก็จบลงด้วยรอยยิ้ม ได้เหมือนกันนะ"),
    ]),
    ("outro", [
        ("z1", "NARR", "ชอบคลิปนี้ กดไลก์ กดติดตาม แล้วคอมเมนต์บอกหน่อย ว่าเคยตื่นผิดวันมั้ย"),
        ("z2", "KAN", "บ๊ายบาย!"),
    ]),
]
LEAD, GAP = 0.35, 0.18
TAIL = {"cold": 0.6, "bedroom": 0.5, "office": 1.3, "outro": 2.2}


# ---------------------------------------------------------------- voice (thai-voice-actor skill)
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
                 "equalizer=f=3000:t=q:w=1:g=2,bass=g=2:f=180,"
                 "acompressor=threshold=-20dB:ratio=3:attack=5:release=80")
        V.run(["ffmpeg", "-y", "-i", raw, "-af", chain, "-ac", "1", "-ar", "44100", wav])
    a = read_wav(wav)
    rms = np.sqrt(np.mean(a ** 2)) + 1e-9
    return a * (10 ** (-18 / 20) / rms)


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


# ---------------------------------------------------------------- drawing helpers (logical space)
def text(ctx, s, x, y, size=48, sc=1.0, rot=0.0, alpha=1.0, fill=(255, 255, 255), stroke=(25, 25, 32), sw=6):
    blit(ctx, text_surf(s, int(size * SS), fill, stroke, int(sw * SS)), x, y, sc / SS, rot, alpha)


def emoji(ctx, e, cx, cy, size=80, rot=0.0, alpha=1.0, flip=False):
    s = emoji_surf(e); blit(ctx, s, cx, cy, size / max(s.get_width(), s.get_height()), rot, alpha, flip)


def vgrad(ctx, y0, y1, c0, c1):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(-200, y0, W + 400, y1 - y0); ctx.set_source(g); ctx.fill()


def rect(ctx, x, y, w, h, c, a=1.0): ctx.rectangle(x, y, w, h); fill(ctx, c, a)


def ground(ctx, col="9bd07d", col2="86bf69"):
    rect(ctx, -200, GROUND, W + 400, H - GROUND + 300, hexc(col)); rect(ctx, -200, GROUND, W + 400, 10, hexc(col2))


def motion_lines(ctx, x, y, dirx=-1, t=0, a=0.5):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        yy = y - 110 + k * 50 + math.sin(t * 20 + k) * 5
        ln = 50 + 30 * math.sin(t * 13 + k * 2)
        ctx.move_to(x + dirx * 60, yy); ctx.line_to(x + dirx * (60 + ln), yy); stroke(ctx, INK, 5, a)


def speech(ctx, s, x, y, sc=1.0, alpha=1.0, size=34):
    if sc <= 0.01: return
    ts = text_surf(s, int(size * SS), fill=(30, 30, 38), stroke=(255, 255, 255), sw=0)
    w, h = ts.get_width() / SS * sc + 26, ts.get_height() / SS * sc + 4
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -w / 2, -h / 2, w, h, 22 * sc)
    ctx.move_to(-16 * sc, h / 2 - 2); ctx.line_to(-34 * sc, h / 2 + 26 * sc); ctx.line_to(6 * sc, h / 2 - 2)
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill_preserve(); stroke(ctx, INK, 4, alpha); ctx.restore()
    blit(ctx, ts, x, y, sc / SS, 0, alpha)


def talking(S, t, lid): return S["A"][lid] <= t < S["Z"][lid]


# ---------------------------------------------------------------- shared sets
def office_interior(ctx, t):
    rect(ctx, -200, 0, W + 400, H, hexc("dde5ee"))
    rect(ctx, -200, 560, W + 400, 8, hexc("c4ced9"))
    rect(ctx, -200, GROUND, W + 400, H, hexc("9aa5b1"))
    clock(ctx, 600, 200, 42, 0.4, 2.6)
    for dx in (130, 590):
        rect(ctx, dx - 120, 700, 240, 18, hexc("8d6e57"))
        rect(ctx, dx - 105, 718, 14, GROUND - 718, hexc("6d4c3d")); rect(ctx, dx + 91, 718, 14, GROUND - 718, hexc("6d4c3d"))
        rrect(ctx, dx - 60, 590, 120, 85, 8); fill(ctx, hexc("343a40")); rect(ctx, dx - 8, 675, 16, 25, hexc("343a40"))
    emoji(ctx, "🪴", 50, 840, 110)


def phone_overlay(ctx, cx, cy, pz):
    if pz <= 0.01: return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(pz, pz); ctx.rotate(0.06)
    rrect(ctx, -150, -260, 300, 520, 40); fill(ctx, INK)
    rrect(ctx, -134, -236, 268, 472, 26); fill(ctx, hexc("f8f9fa"))
    rrect(ctx, -110, -180, 220, 240, 18); fill(ctx, (1, 1, 1))
    ctx.rectangle(-110, -180, 220, 62); fill(ctx, hexc("e63946"))
    ctx.restore()
    text(ctx, "วันนี้", cx - 20, cy - 210 * pz, 30, pz, 0.06, 1, fill=(40, 40, 50), stroke=(255, 255, 255), sw=0)
    text(ctx, "อาทิตย์", cx - 6, cy - 145 * pz, 42, pz, 0.06, 1, fill=(255, 255, 255), stroke=(230, 57, 70), sw=0)
    text(ctx, "11", cx + 2, cy - 55 * pz, 120, pz, 0.06, 1, fill=(40, 40, 50), stroke=(255, 255, 255), sw=0)
    text(ctx, "วันหยุด!", cx + 12, cy + 150 * pz, 48, pz, 0.06, 1, fill=(42, 157, 143), stroke=(255, 255, 255), sw=0)


def street(ctx, off=0.0):
    vgrad(ctx, 0, 760, hexc("8fd3ff"), hexc("fef6e4"))
    for layer, (col, sp, hscale) in enumerate((("b8c4de", 0.25, 1.0), ("97a6c8", 0.5, 0.7))):
        rnd = random.Random(layer)
        blocks = [(rnd.randint(90, 170), rnd.randint(200, 460)) for _ in range(10)]
        total = sum(b[0] + 20 for b in blocks)
        x = -(off * sp) % total - total - 200
        while x < W + 200:
            for bw, bh in blocks:
                bh *= hscale
                rect(ctx, x, 760 - bh, bw, bh + 10, hexc(col))
                if layer == 1:
                    for wy in range(int(760 - bh + 20), 740, 46):
                        for wx in range(int(x + 14), int(x + bw - 24), 38):
                            rect(ctx, wx, wy, 18, 24, hexc("e3eafc"), 0.85)
                x += bw + 20
    rect(ctx, -200, 760, W + 400, 110, hexc("5c636e"))
    for k in range(8):
        x = (k * 160 - off) % (W + 360) - 200
        rect(ctx, x, 810, 80, 8, hexc("f8f9fa"))
    rect(ctx, -200, 870, W + 400, H, hexc("d8d2c8")); rect(ctx, -200, 866, W + 400, 10, hexc("aaa196"))
    for k in range(10):
        x = (k * 120 - off) % (W + 360) - 200
        ctx.move_to(x, 876); ctx.line_to(x - 30, 1300); stroke(ctx, hexc("c2bbb0"), 4)


# ---------------------------------------------------------------- scenes
# each returns camera: (zoom, focus_x, focus_y, shake)
def sc_cold(ctx, t, S):
    A, Z = S["A"], S["Z"]
    office_interior(ctx, t)
    J = stickman(ctx, 300, HIP, blend(P_SHOCK, dict(dy=math.sin(t * 50) * 3), 1), expr="shock", t=t, **KAN)
    phone_overlay(ctx, 560, 420, 0.55 * back_out(seg(t, 0.0, 0.3)))
    s, a = pop(t, 0.05)
    text(ctx, "วันอาทิตย์!?", W / 2, 170, 88, s * (1 + 0.04 * math.sin(t * 30)), -0.05, a,
         fill=(255, 214, 10), stroke=(230, 57, 70), sw=10)
    # rewind effect
    rw = seg(t, A["c2"] + 0.2, A["c2"] + 0.5)
    if rw > 0:
        ctx.rectangle(-200, -200, W + 400, H + 400); fill(ctx, (0.1, 0.12, 0.25), 0.55 * rw)
        rnd = random.Random(int(t * 20))
        for k in range(10):
            y = rnd.random() * H
            rect(ctx, -10, y, W + 20, rnd.random() * 6 + 2, (1, 1, 1), 0.25 * rw)
        emoji(ctx, "⏪", W / 2, 560, 120 * rw, 0, rw * (0.6 + 0.4 * math.sin(t * 10)))
        text(ctx, "ย้อนกลับไป 1 ชั่วโมงก่อน...", W / 2, 690, 50, rw, 0, rw, fill=(255, 255, 255), stroke=(20, 20, 60), sw=7)
        blink = rw * (0.5 + 0.5 * (int(t * 2) % 2))
        ctx.arc(60, 110, 12, 0, 6.3); fill(ctx, (1, 0.27, 0.27), blink)
        text(ctx, "REC", 115, 110, 34, 1, 0, blink, fill=(255, 70, 70), stroke=(20, 20, 20), sw=3)
    z = 1.0 + 0.2 * smooth(seg(t, 0, 0.4)) * (1 - smooth(seg(t, A["c2"] - 0.2, A["c2"] + 0.2)))
    return z, 360, 560 if rw == 0 else 640, 1.0 if t < 0.6 else 0.0


def sc_intro(ctx, t, S):
    A, Z = S["A"], S["Z"]
    vgrad(ctx, -100, GROUND, hexc("8fd3ff"), hexc("fff3d6"))
    for k in range(3):
        cloud(ctx, (100 + k * 300 + t * 20) % (W + 300) - 150, 330 + (k % 2) * 90, 0.6)
    tree(ctx, 40, GROUND, 0.8, math.sin(t) * 6); tree(ctx, 690, GROUND, 0.9, math.sin(t + 1) * 6)
    ground(ctx)
    sc, al = pop(t, 0.1)
    text(ctx, "วันจันทร์", W / 2, 160, 110, sc, -0.04, al, fill=(255, 255, 255), stroke=(230, 57, 70), sw=11)
    sc2, al2 = pop(t, 0.3)
    text(ctx, "ของก้าน", W / 2, 285, 110, sc2, 0.03, al2, fill=(255, 214, 10), stroke=(40, 40, 50), sw=11)
    td = 0.5
    x = W / 2
    if t < td + 0.45:
        u = ease_in(seg(t, td, td + 0.45))
        if t > td: stickman(ctx, x, lerp(-250, HIP, u), P_JUMP, expr="shock", t=t, **KAN)
        return 1.0, 360, 640, 0
    pose = p_wave(t) if talking(S, t, "i2") or t < A["i2"] else p_stand(t)
    if t > Z["i2"]: pose = blend(p_stand(t), dict(ra1=0.9, ra2=-2.0, la1=-0.9, la2=-2.0), 1)
    J = stickman(ctx, x, HIP, pose, expr="talk" if talking(S, t, "i2") else "happy", t=t, **KAN)
    s3, a3 = pop(t, A["i1"] + 1.2)
    ctx.move_to(x + 70, J["head"][1] - 10); ctx.line_to(x + 140, J["head"][1] - 60); stroke(ctx, INK, 5, a3)
    text(ctx, "ก้าน", x + 190, J["head"][1] - 80, 64, s3, 0.06, a3, fill=(230, 57, 70), stroke=(255, 255, 255), sw=7)
    if t > A["i3"]:
        s4, a4 = pop(t, A["i3"] + 0.4)
        emoji(ctx, "⏰", 140, 470, 110 * s4, -0.1, a4)
        text(ctx, "จันทร์", 140, 560, 40, s4, -0.1, a4, fill=(255, 255, 255), stroke=(40, 40, 50), sw=6)
    landing = seg(t, td + 0.45, td + 0.75)
    z = 1.0 + 0.25 * smooth(seg(t, A["i2"] - 0.2, A["i2"] + 0.2)) * (1 - smooth(seg(t, Z["i2"], Z["i2"] + 0.4)))
    return z, x, J["head"][1] + 60 if z > 1.01 else 640, (1 - landing) * 0.8 if landing > 0 else 0


def sc_bedroom(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    day = smooth(seg(t, A["b5"] + 0.2, A["b5"] + 2.0))
    rect(ctx, -200, -200, W + 400, H + 400, mix(hexc("3d4a75"), hexc("ffe8c2"), day))
    wx, wy, ww, wh = 400, 250, 260, 220
    rect(ctx, wx, wy, ww, wh, mix(hexc("1b2550"), hexc("87cefa"), day))
    if day < 1:
        ctx.arc(wx + 190, wy + 70 + day * 160, 30, 0, 6.3); fill(ctx, (1, 0.97, 0.8), 1 - day)
    if day > 0:
        ctx.arc(wx + 80, lerp(wy + wh + 40, wy + 80, day), 40, 0, 6.3); fill(ctx, hexc("ffd23f"))
    ctx.rectangle(wx, wy, ww, wh); ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh)
    ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2); stroke(ctx, hexc("f6f1e9"), 12)
    rrect(ctx, 70, 280, 180, 140, 10); fill(ctx, mix(hexc("6c7bb0"), hexc("ffb4a2"), day)); emoji(ctx, "🎸", 160, 350, 90)
    rect(ctx, -200, 880, W + 400, H, mix(hexc("4a3b3b"), hexc("c48e65"), day))
    rect(ctx, 0, 700, 130, 200, hexc("8d5b3e"))
    ring = A["b2"] <= t < A["b2"] + 2.0
    spin = seg(t, A["b5"] + 0.1, A["b5"] + 2.2)
    am = 0.2 + spin * 2 * math.pi * 12 + (0.4 if t > A["b4"] else 0)
    clock(ctx, 65, 640, 46, am, 4.6 + am / 12, 1.0 if ring else 0.0, t)
    bolt = A["b6"] - 0.1
    rect(ctx, 150, 740, 560, 100, hexc("8d5b3e")); rect(ctx, 138, 640, 28, 240, hexc("6d4330"))
    rect(ctx, 165, 712, 545, 40, hexc("f8f9fa"))
    rrect(ctx, 175, 660, 130, 64, 26); fill(ctx, (1, 1, 1))
    if t < bolt:
        J = stickman(ctx, 420, 705, dict(la1=0.1, ra1=-0.1), rot=-math.pi / 2, expr="talk" if talking(S, t, "b3") else "sleep", t=t, **KAN)
        bx = 305
        ctx.move_to(bx, 660); ctx.curve_to(400, 635, 560, 645, 712, 665); ctx.line_to(712, 770); ctx.line_to(bx - 10, 770); ctx.close_path()
        fill(ctx, hexc("4f86c6"))
        for k in range(4): ctx.arc(360 + k * 90, 705, 11, 0, 6.3); fill(ctx, (1, 1, 1), 0.5)
        ta = A["b4"]
        if ta < t < ta + 1.2:
            u = math.sin(math.pi * seg(t, ta, ta + 1.2))
            sx, sy = 300, 680; hx, hy = lerp(sx, 90, u), lerp(sy, 590, u)
            ctx.move_to(sx, sy); ctx.line_to((sx + hx) / 2, min(sy, hy) - 40 * u); ctx.line_to(hx, hy)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx, INK, 13)
        if not ring and t < A["b5"] + 2:
            for k in range(3):
                ph = (t * 0.5 + k / 3) % 1
                text(ctx, "Z", J["head"][0] + 20 + ph * 90, J["head"][1] - 40 - ph * 170, 30 + 26 * ph, 1, 0.2,
                     math.sin(ph * math.pi), fill=(255, 255, 255), stroke=(61, 74, 117), sw=4)
        if talking(S, t, "b3"):
            s, a = pop(t, A["b3"])
            speech(ctx, "อีก 5 นาที...", J["head"][0] + 90, J["head"][1] - 110, s, a)
    else:
        u = seg(t, bolt, bolt + 0.35)
        y = HIP - 200 * math.sin(math.pi * u) if u < 1 else HIP
        J = stickman(ctx, 420 + 40 * u, y, P_JUMP if u < 1 else blend(P_SHOCK, dict(dy=math.sin(t * 40) * 3), 1),
                     expr="shock", t=t, **KAN)
        ctx.save(); ctx.translate(450 + 600 * u, 700 - 500 * u); ctx.rotate(u * 2)
        rrect(ctx, -170, -50, 340, 100, 36); fill(ctx, hexc("4f86c6")); ctx.restore()
        s4, a4 = pop(t, bolt + 0.25)
        text(ctx, "สายแล้ว!!", W / 2, 260, 96, s4, -0.06, a4, fill=(255, 214, 10), stroke=(230, 57, 70), sw=10)
    if ring:
        s1, a1 = pop(t, A["b2"], A["b2"] + 1.8)
        text(ctx, "กริ๊งงงง!!", 230, 500, 74, s1 * (1 + 0.06 * math.sin(t * 40)), -0.12, a1, fill=(255, 214, 10), stroke=(30, 30, 40), sw=9)
    s2, a2 = pop(t, A["b4"] + 0.6, Z["b4"])
    text(ctx, "+5 นาที", 120, 520, 52, s2, 0.05, a2, fill=(255, 255, 255), stroke=(42, 157, 143), sw=7)
    if A["b5"] + 0.3 < t < A["b6"]:
        s3, a3 = pop(t, A["b5"] + 0.3)
        mins = min(60, int(5 + 55 * spin))
        text(ctx, f"{mins} นาที" if mins < 60 else "1 ชั่วโมง!!", W / 2, 150, 84, s3, 0, a3, fill=(255, 255, 255), stroke=(230, 57, 70), sw=10)
    # camera
    if ring: return 1.25, 200, 640, 0.6
    if talking(S, t, "b3") or (A["b4"] < t < A["b4"] + 1.2): return 1.3, 280, 640, 0
    if t > bolt: return 1.15, 400, 600, 1.0 if t < bolt + 0.6 else 0.2
    return 1.0 + 0.04 * seg(t, 0, A["b2"]), 360, 640, 0


def sc_kitchen(ctx, t, S):
    A, Z = S["A"], S["Z"]
    rect(ctx, -200, -200, W + 400, H + 400, hexc("fdeac0"))
    for i in range(-200, W + 200, 70):
        for j in range(380, 620, 70): rect(ctx, i + 4, j + 4, 62, 62, hexc("fff6dd"))
    rect(ctx, -200, 620, 760, 50, hexc("b07d56")); rect(ctx, -200, 670, 760, 230, hexc("d9a679"))
    for i in range(-150, 560, 200):
        rrect(ctx, i, 700, 170, 170, 12); stroke(ctx, hexc("b07d56"), 5)
    rect(ctx, 40, 150, 420, 170, hexc("d9a679")); emoji(ctx, "☕", 90, 590, 60)
    door_open = smooth(seg(t, A["k3"] + 0.4, A["k3"] + 0.7))
    rect(ctx, 580, 340, 160, 560, hexc("2b2d42")); rect(ctx, 580, 340, 160 * (1 - 0.8 * door_open), 560, hexc("8d5b3e"))
    rect(ctx, -200, GROUND, W + 400, H, hexc("e9c46a"))
    tx, ty = 410, 620
    rrect(ctx, tx - 80, ty - 95, 160, 95, 26); fill(ctx, hexc("adb5bd"))
    rect(ctx, tx - 45, ty - 100, 30, 8, INK); rect(ctx, tx + 15, ty - 100, 30, 8, INK)
    if t < A["k2"]:
        k = t
        x = 300 + 230 * math.sin(k * 4.5)
        face = 1 if math.cos(k * 4.5) > 0 else -1
        for g in (3, 2, 1):
            tg = k - g * 0.045
            stickman(ctx, 300 + 230 * math.sin(tg * 4.5), HIP, p_run(tg, 4.5), face=face, alpha=0.18, t=t, **KAN)
        J = stickman(ctx, x, HIP, p_run(k, 4.5), face=face, expr="shock", t=t, **KAN)
        items = [("🪥", "แปรงฟัน"), ("👕", "แต่งตัว"), ("🎒", "คว้ากระเป๋า"), ("⏱️", "10 วินาที!")]
        for i, (e, lab) in enumerate(items):
            t0 = A["k1"] + 0.1 + i * (Z["k1"] - A["k1"]) / 4.1
            sc, al = pop(t, t0, t0 + 0.8)
            emoji(ctx, e, W / 2, 240, 140 * sc, 0, al)
            text(ctx, lab, W / 2, 360, 56, sc, -0.04, al, fill=(255, 255, 255), stroke=(230, 57, 70), sw=8)
        return 1.0 + 0.05 * math.sin(t * 6), 360, 640, 0.25
    k = t - A["k2"]
    pop_t, catch = 0.35, 1.05
    if t < A["k3"] + 0.4:
        J = stickman(ctx, 250, HIP, p_stand(t) if k > catch else dict(ra1=0.7, ra2=-0.8, la1=0.2),
                     expr=("talk" if talking(S, t, "k3") else "happy") if k > catch else "shock", t=t, **KAN)
        if k < pop_t: emoji(ctx, "🍞", tx, ty - 110, 70)
        elif k < catch:
            u = seg(k, pop_t, catch); mx, my = J["mouth"]
            emoji(ctx, "🍞", lerp(tx, mx + 15, u), lerp(ty - 110, my, u) - 300 * math.sin(math.pi * u), 70, u * 8)
        else:
            emoji(ctx, "🍞", J["mouth"][0] + 20, J["mouth"][1] + 6, 54, 0.3)
            s, a = pop(k, catch + 0.05, catch + 0.9)
            text(ctx, "งั่บ!", J["top"][0] + 80, J["top"][1] - 40, 56, s, 0.1, a, fill=(255, 255, 255), stroke=(244, 162, 97), sw=7)
        z = 1.35 if catch - 0.1 < k < catch + 0.8 else 1.0
        return z, J["head"][0] if z > 1 else 360, J["head"][1] + 40 if z > 1 else 640, 0
    u = seg(t, A["k3"] + 0.4, A["k3"] + 1.2)
    x = lerp(250, 760, ease_in(u))
    if u < 1:
        J = stickman(ctx, x, HIP, p_run(t, 3.4), expr="determined", t=t, **KAN)
        emoji(ctx, "🍞", J["mouth"][0] + 20, J["mouth"][1] + 6, 54, 0.3); motion_lines(ctx, x, HIP - 40, -1, t)
    return 1.0, 360, 640, 0


def sc_cat(ctx, t, S):
    A, Z = S["A"], S["Z"]
    street(ctx, 0)
    rect(ctx, -200, 300, 260, 600, hexc("f4a261")); rect(ctx, 20, 640, 30, 230, hexc("8d5b3e"))  # house edge + door
    cx = 430
    jump = (A["a4"] + 0.9, A["a4"] + 1.7)
    if t < jump[0]:
        u = seg(t, 0, A["a1"] + 1.2)
        x = lerp(-80, 220, ease_out(u))
        pose = p_run(t, 3.0 * (1 - u) + 0.01) if u < 1 else p_stand(t)
        if talking(S, t, "a2"): pose = blend(p_stand(t), dict(ra1=1.5, ra2=-0.3), 1)
        J = stickman(ctx, x, HIP, pose, expr="talk" if talking(S, t, "a2") else ("sad" if t > Z["a3"] else "happy"), t=t, **KAN)
        emoji(ctx, "🍞", J["mouth"][0] + 20, J["mouth"][1] + 6, 54, 0.3)
    else:
        u = seg(t, *jump)
        x = lerp(220, 700, u); y = HIP - 300 * math.sin(math.pi * u)
        if u < 1:
            J = stickman(ctx, x, y + 50 * math.sin(math.pi * u), P_TUCK, rot=2 * math.pi * smooth(u), expr="determined", t=t, **KAN)
        s, a = pop(t, jump[0] + 0.1)
        text(ctx, "นินจา!", W / 2, 260, 96, s, -0.08, a, fill=(255, 255, 255), stroke=(40, 40, 50), sw=10)
        emoji(ctx, "🥷", W / 2, 400, 130 * s, 0, a)
    emoji(ctx, "🐈", cx, GROUND - 60, 150, 0, 1, flip=True)
    if talking(S, t, "a3") or (Z["a3"] < t < A["a4"] + 0.6):
        s, a = pop(t, A["a3"])
        speech(ctx, "เมี้ยว", cx + 40, GROUND - 200, s, a)
    if A["a4"] < t < jump[0]:
        text(ctx, "...", cx, GROUND - 200, 60, 1, 0, 1, fill=(40, 40, 50), stroke=(255, 255, 255), sw=6)
    if talking(S, t, "a2"): return 1.25, 300, 700, 0
    if talking(S, t, "a3"): return 1.55, cx, GROUND - 90, 0
    if jump[0] < t < jump[1] + 0.3: return 1.0, 400, 600, 0
    return 1.0 + 0.03 * math.sin(t), 360, 640, 0


def sc_bus(ctx, t, S):
    A, Z = S["A"], S["Z"]
    street(ctx, 0)
    rect(ctx, 150, 560, 12, 330, hexc("6c757d"))
    rrect(ctx, 70, 480, 172, 90, 14); fill(ctx, hexc("2a9d8f"))
    text(ctx, "ป้ายรถเมล์", 156, 525, 30, 1, 0, 1, fill=(255, 255, 255), stroke=(20, 80, 75), sw=3)
    leave = A["u2"] + 0.15
    bx = 470 + (0 if t < leave else 1300 * ease_in(seg(t, leave, leave + 1.8)))
    if t > leave:
        for k in range(5):
            ph = (t * 1.6 + k * 0.2) % 1
            ctx.arc(bx - 330 - ph * 120, 830 - ph * 60, 16 + ph * 40, 0, 6.3); fill(ctx, (0.6, 0.6, 0.62), 0.6 * (1 - ph))
    if bx < W + 500:
        ctx.save(); ctx.translate(bx, 862); ctx.scale(0.75, 0.75); bus(ctx, 0, 0, t, 1.0 if t > leave else 0.0); ctx.restore()
    if t < A["u2"]:
        u = seg(t, 0, Z["u1"])
        x = lerp(-120, 330, ease_out(u))
        J = stickman(ctx, x, HIP, p_run(t, 3.0 - 1.4 * u), expr="determined", t=t, **KAN)
        emoji(ctx, "🍞", J["mouth"][0] + 20, J["mouth"][1] + 6, 54, 0.3); motion_lines(ctx, x, HIP - 40, -1, t, 0.5 * (1 - u))
        return 1.0 + 0.08 * u, 360, 640, 0
    if t < A["u4"]:
        k = t - A["u2"]
        J = stickman(ctx, 340 + 30 * ease_out(seg(k, 0, 1)), HIP,
                     dict(torso=0.25, ra1=1.6, ra2=-0.1, la1=-0.4, rl1=0.5, ll1=-0.4, ll2=-0.4),
                     expr="talk" if talking(S, t, "u3") else "sad", t=t, **KAN)
        u = seg(k, 1.0, 1.5)
        emoji(ctx, "🍞", J["mouth"][0] + 20, lerp(J["mouth"][1] + 6, GROUND - 15, ease_in(u)), 54, 0.3 + u * 2)
        if talking(S, t, "u3"):
            s, a = pop(t, A["u3"]); speech(ctx, "รอด้วยยย!", J["head"][0] + 120, J["head"][1] - 120, s, a, 40)
            return 1.4, J["head"][0] + 40, J["head"][1] + 30, 0.3
        return 1.05, 360, 640, 0
    k = t - A["u4"]
    run_t = 1.6
    if k < run_t:
        J = stickman(ctx, 370, HIP, blend(p_stand(t), dict(ra1=2.4, ra2=-1.6, la1=0.4, torso=-0.05), 1), expr="determined", t=t, **KAN)
        s, a = pop(k, 0.4)
        text(ctx, "โหมดพาร์คัวร์", W / 2, 200, 84, s, -0.03, a, fill=(255, 214, 10), stroke=(30, 30, 40), sw=9)
        text(ctx, "ON!", W / 2, 310, 110, s, 0.05, a, fill=(255, 255, 255), stroke=(230, 57, 70), sw=10)
        emoji(ctx, "⚡", 370, J["top"][1] - 70, 90 * s, 0, a)
        return 1.0 + 0.2 * smooth(seg(k, 0.3, 0.8)), 370, 560, 0.3 if 0.4 < k < 0.7 else 0
    u = seg(k, run_t, run_t + 0.9)
    x = lerp(370, 900, ease_in(u))
    stickman(ctx, x, HIP, p_run(k, 3.4), expr="determined", t=t, **KAN); motion_lines(ctx, x, HIP - 40, -1, t)
    return 1.0, 360, 640, 0


PK_X, PK_V = 220, 520


def pk_events(S):
    A, Z = S["A"], S["Z"]; d = Z["p1"] - A["p1"]
    return [("box", A["p1"] + 0.22 * d), ("dog", A["p1"] + 0.52 * d), ("fence", A["p1"] + 0.84 * d)]


def sc_parkour(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    street(ctx, t * PK_V)
    sx, sy = 600, 140
    ctx.save(); ctx.translate(sx, sy); ctx.rotate(t * 0.5)
    for k in range(12): ctx.rotate(math.pi / 6); ctx.move_to(62, 0); ctx.line_to(92, 0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); stroke(ctx, hexc("ffb703"), 8); ctx.restore()
    ctx.arc(sx, sy, 52, 0, 6.3); fill(ctx, hexc("ffd23f"))
    if t > A["p2"]:
        ctx.save(); ctx.translate(sx, sy + 14)
        ctx.arc(-18, -12, 5, 0, 6.3); ctx.arc(18, -12, 5, 0, 6.3); fill(ctx, INK)
        ctx.arc(0, 0, 22, 0.3, math.pi - 0.3); stroke(ctx, INK, 5); ctx.restore()
    y, rot, pose = HIP, 0.0, p_run(t, 2.8)
    for kind, te in pk_events(S):
        ox = PK_X + 30 + PK_V * (te - t)
        if -200 < ox < W + 200:
            if kind == "box":
                rect(ctx, ox - 55, GROUND - 110, 110, 110, hexc("c68b59")); ctx.rectangle(ox - 55, GROUND - 110, 110, 110); stroke(ctx, hexc("8d5b3e"), 5)
                rect(ctx, ox - 10, GROUND - 110, 20, 110, hexc("e9c46a"))
            elif kind == "dog":
                emoji(ctx, "🐕", ox, GROUND - 55, 130)
            else:
                for k in range(4):
                    px = ox - 75 + k * 50
                    ctx.move_to(px - 15, GROUND); ctx.line_to(px - 15, GROUND - 130); ctx.line_to(px, GROUND - 150)
                    ctx.line_to(px + 15, GROUND - 130); ctx.line_to(px + 15, GROUND); ctx.close_path(); fill(ctx, (1, 1, 1))
                rect(ctx, ox - 100, GROUND - 105, 200, 14, hexc("e9ecef")); rect(ctx, ox - 100, GROUND - 50, 200, 14, hexc("e9ecef"))
        win = 0.45
        if abs(t - te) < win:
            u = (t - te + win) / (2 * win)
            y = HIP - {"box": 220, "dog": 200, "fence": 280}[kind] * math.sin(math.pi * u)
            if kind == "box": pose = P_JUMP
            else: pose = P_TUCK; rot = 2 * math.pi * smooth(u); y += 50 * math.sin(math.pi * u)
    wet = t > A["p2"] + 1.0
    J = stickman(ctx, PK_X, y, pose, rot=rot, t=t, wet=wet, **KAN,
                 expr="talk" if talking(S, t, "p3") else ("determined" if t < A["p2"] + 0.9 else "sad"))
    if t < Z["p1"]: motion_lines(ctx, PK_X, y - 40, -1, t, 0.45)
    for kind, te in pk_events(S):
        s, a = pop(t, te - 0.1, te + 0.6)
        text(ctx, {"box": "กระโดด!", "dog": "ม้วนตัว!", "fence": "ตีลังกา!"}[kind], W / 2 + 60, 330, 76, s, -0.05, a,
             fill=(255, 255, 255), stroke=(230, 57, 70), sw=9)
    if t > A["p2"]:
        u = ease_out(seg(t, A["p2"] + 0.1, A["p2"] + 1.0))
        cx, cy = lerp(W + 250, PK_X + 20, u), 400 + math.sin(t * 2) * 6
        rain = seg(t, A["p2"] + 0.8, A["p2"] + 1.1)
        if rain > 0:
            rnd = random.Random(3)
            for k in range(36):
                rx = cx - 120 + rnd.random() * 240; ph = (t * 2.6 + rnd.random()) % 1
                ry = cy + 35 + ph * (GROUND - cy - 35)
                ctx.move_to(rx, ry); ctx.line_to(rx - 5, ry + 28)
                ctx.set_source_rgba(0.3, 0.55, 0.95, 0.75 * rain); ctx.set_line_width(4); ctx.stroke()
        tl = A["p4"] + 0.8; flash = (1 - seg(t, tl, tl + 0.35)) if tl < t < tl + 0.35 else 0.0
        if flash:
            ctx.move_to(cx + 8, cy + 30); ctx.line_to(cx - 25, cy + 110); ctx.line_to(cx + 8, cy + 110); ctx.line_to(cx - 30, cy + 210)
            stroke(ctx, hexc("ffd23f"), 10, flash)
        cloud(ctx, cx, cy, 1.1, mix(hexc("6c757d"), (1, 1, 1), flash * 0.6))
        if t > A["p2"] + 1.0:
            ctx.save(); ctx.translate(cx, cy + 8)
            ctx.move_to(-32, -4); ctx.line_to(-12, 4); ctx.move_to(32, -4); ctx.line_to(12, 4); stroke(ctx, INK, 5)
            ctx.arc(0, 32, 18, math.pi + 0.4, 2 * math.pi - 0.4); stroke(ctx, INK, 4); ctx.restore()
        if talking(S, t, "p3"):
            s, a = pop(t, A["p3"]); speech(ctx, "ทำไมต้องฉัน!", PK_X + 200, 560, s, a, 34)
        if t > A["p4"]:
            s, a = pop(t, A["p4"] + 0.3)
            text(ctx, "ที่อื่นแดดออก", 470, 260, 40, s, 0.05, a, fill=(255, 255, 255), stroke=(244, 140, 6), sw=6)
        if flash: ctx.rectangle(-200, -200, W + 400, H + 400); fill(ctx, (1, 1, 1), flash * 0.5)
        if talking(S, t, "p3"): return 1.4, PK_X + 30, 560, 0
        return 1.05, 330, 620, 0.8 * flash
    return 1.0, 360, 640, 0.15 if any(abs(t - te) < 0.1 for _, te in pk_events(S)) else 0


def sc_office(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    if t < A["o2"]:
        vgrad(ctx, -100, GROUND, hexc("8fd3ff"), hexc("fef6e4"))
        rect(ctx, 110, 120, 500, GROUND - 120, hexc("adb5bd"))
        for r in range(6):
            for c in range(4): rect(ctx, 140 + c * 118, 230 + r * 90, 86, 60, hexc("dfe7fd"))
        rrect(ctx, 130, 130, 460, 70, 10); fill(ctx, hexc("264653"))
        text(ctx, "บริษัท สติก จำกัด", 360, 165, 38, 1, 0, 1, fill=(255, 255, 255), sw=0)
        rect(ctx, 290, 770, 140, GROUND - 770, hexc("90e0ef")); ctx.rectangle(290, 770, 140, GROUND - 770); stroke(ctx, hexc("495057"), 6)
        rect(ctx, -200, GROUND, W + 400, H, hexc("d8d2c8"))
        u = seg(t, 0.1, Z["o1"] - 0.1); x = lerp(-60, 360, u)
        stickman(ctx, x, HIP, p_walk(t, 1.3) if u < 1 else p_stand(t), expr="tired", t=t, wet=True, **KAN)
        for k in range(6):
            dx = x - 50 - k * 70
            if dx > -40:
                ctx.save(); ctx.translate(dx, GROUND + 15); ctx.scale(1.8, 0.5); ctx.arc(0, 0, 14, 0, 6.3); ctx.restore(); fill(ctx, hexc("90c2ff"), 0.6)
        return 1.0 + 0.06 * u, 360, 640, 0
    office_interior(ctx, t)
    if t < A["o4"]:
        k = t - A["o2"]
        face = 1 if int(k * 2.5) % 2 == 0 or k < 1.2 else -1
        J = stickman(ctx, 340, HIP, p_stand(t), face=face, expr="talk" if talking(S, t, "o2") else "tired", t=t, **KAN)
        if talking(S, t, "o2"):
            s, a = pop(t, A["o2"]); speech(ctx, "มีใครอยู่มั้ย?", 470, J["head"][1] - 110, s, a)
        if t > A["o3"]:
            s, a = pop(t, A["o3"])
            text(ctx, "เงียบ...", W / 2, 260, 80, s, 0, a, fill=(255, 255, 255), stroke=(108, 117, 125), sw=8)
            ph = (t * 3) % 1
            emoji(ctx, "🦗", 560, 860, 60)
            text(ctx, "จิ้บ จิ้บ", 560, 790 - ph * 8, 30, 1, 0, 1 - ph * 0.5, fill=(40, 40, 50), stroke=(255, 255, 255), sw=4)
            return 1.6 if t < A["o3"] + 1.0 and t > A["o3"] + 0.3 else 1.0, 560, 840, 0
        return 1.0 + 0.04 * k, 360, 640, 0
    k = t - A["o4"]
    shock = A["o5"]
    fall = seg(t, Z["o5"] + 0.1, Z["o5"] + 0.45)
    if fall > 0:
        stickman(ctx, 320 - 30 * fall, HIP + 90 * fall, blend(P_SHOCK, dict(rl1=0.6, ll1=0.9), fall),
                 rot=-math.pi / 2 * ease_in(fall), expr="shock", t=t, **KAN)
        if fall >= 1:
            for k2 in range(3):
                a = t * 4 + k2 * 2.1; emoji(ctx, "⭐", 180 + math.cos(a) * 60, 720 + math.sin(a) * 20, 36)
        return 1.0, 360, 640, 1.0 if fall < 1 and fall > 0.8 else 0
    sh = t > shock
    J = stickman(ctx, 320, HIP, blend(P_SHOCK, dict(dy=math.sin(t * 50) * 3), 1) if sh else dict(ra1=1.9, ra2=0.9, la1=0.2),
                 expr="shock" if sh else "tired", t=t, **KAN)
    if not sh: rrect(ctx, J["hand"][0] - 14, J["hand"][1] - 40, 28, 50, 5); fill(ctx, INK)
    phone_overlay(ctx, 540, 440, 0.6 * smooth(seg(k, 0.6, 1.0)))
    if sh:
        s, a = pop(t, shock)
        text(ctx, "วันอาทิตย์!?", W / 2, 140, 88, s * (1 + 0.04 * math.sin(t * 30)), -0.05, a, fill=(255, 214, 10), stroke=(230, 57, 70), sw=10)
        return 1.4, 330, J["head"][1] + 40, 1.0 if t < shock + 0.5 else 0.3
    return 1.0 + 0.15 * smooth(seg(k, 0.5, 1.2)), 420, 560, 0


def park_bg(ctx, t, sunset):
    vgrad(ctx, -200, GROUND, mix(hexc("8fd3ff"), hexc("ff9e7a"), sunset), mix(hexc("fff3d6"), hexc("ffd6a5"), sunset))
    ctx.arc(560, lerp(200, 600, sunset), 60, 0, 6.3); fill(ctx, mix(hexc("ffd23f"), hexc("ff7b54"), sunset))
    for k in range(3):
        cloud(ctx, (100 + k * 320 + t * 15) % (W + 300) - 150, 330 + (k % 2) * 80, 0.65, mix((1, 1, 1), hexc("ffd1dc"), sunset))
    ctx.arc(200, GROUND + 520, 700, math.pi, 2 * math.pi); fill(ctx, mix(hexc("b5e48c"), hexc("c9a66b"), sunset * 0.4))
    tree(ctx, 30, GROUND, 0.85, math.sin(t * 1.3) * 8); tree(ctx, 700, GROUND, 0.9, math.sin(t * 1.3 + 1) * 8)
    ground(ctx)
    for k in range(6): emoji(ctx, "🌼" if k % 2 else "🌷", 40 + k * 130, GROUND + 50 + (k % 3) * 22, 40)


def bench(ctx, x):
    rect(ctx, x - 150, 825, 300, 18, hexc("a0522d")); rect(ctx, x - 150, 740, 300, 15, hexc("b5653a")); rect(ctx, x - 150, 770, 300, 15, hexc("b5653a"))
    rect(ctx, x - 130, 740, 12, GROUND - 740, hexc("5c3d2e")); rect(ctx, x + 118, 740, 12, GROUND - 740, hexc("5c3d2e"))


def sc_park(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    sunset = smooth(seg(t, A["r6"], A["r7"] + 1.5))
    park_bg(ctx, t, sunset); bench(ctx, 360)
    if t < A["r3"]:
        jump = seg(t, A["r2"], A["r2"] + 0.5)
        y = HIP - 160 * math.sin(math.pi * jump)
        pose = P_JUMP if 0 < jump < 1 else (p_stand(t) if t > A["r1"] + 0.8 else P_SHOCK)
        J = stickman(ctx, 260, y, pose, expr="talk" if talking(S, t, "r2") else ("happy" if t > A["r1"] + 0.9 else "shock"), t=t, **KAN)
        s, a = pop(t, A["r1"] + 1.0)
        emoji(ctx, "💡", J["top"][0], J["top"][1] - 80 + math.sin(t * 4) * 5, 100 * s, 0, a)
        if talking(S, t, "r2"):
            s2, a2 = pop(t, A["r2"]); text(ctx, "เย้! วันหยุด!", W / 2 + 60, 260, 80, s2, -0.05, a2, fill=(255, 214, 10), stroke=(42, 157, 143), sw=9)
        return 1.25 if t > A["r1"] + 0.9 else 1.0, 280, 600, 0
    J = stickman(ctx, 360, 760, p_guitar(t), expr="happy", t=t, **KAN)
    guitar(ctx, J, t)
    ctx.arc(J["hand"][0], J["hand"][1], 8, 0, 6.3); fill(ctx, INK)
    for k in range(4):
        ph = (t * 0.55 + k / 4) % 1
        emoji(ctx, "🎵" if k % 2 else "🎶", 470 + ph * 160 + math.sin(ph * 9) * 25, 650 - ph * 380, 56, math.sin(ph * 6) * 0.3, math.sin(ph * math.pi))
    if t > A["r4"] - 0.6:
        k = t - (A["r4"] - 0.6)
        spots = [(-150, 110, 0, "FR1", "r4"), (W + 150, 610, 1, "FR2", "r5")]
        for i, (sx, fx, seed, spk, lid) in enumerate(spots):
            u = seg(k, i * 0.6, 0.9 + i * 0.6)
            x = lerp(sx, fx, smooth(u)); face = 1 if fx > sx else -1
            if u < 1: pose = p_walk(k)
            elif t < A["r5"] + 0.3 and not talking(S, t, lid): pose = p_stand(t)
            else: pose = p_dance(t, 110, seed, 1.0 if sunset < 0.5 else 0.7)
            Jf = stickman(ctx, x, HIP, pose, face=face, expr="talk" if talking(S, t, lid) else "happy", t=t, **FRIENDS[i])
            if talking(S, t, lid):
                s, a = pop(t, S["A"][lid]); speech(ctx, "เพลงเพราะจัง!" if lid == "r4" else "มาเต้นกัน!", lerp(Jf["head"][0], 360, 0.35), Jf["head"][1] - 110, s, a, 32)
        if t > A["r6"]:
            for h in range(5):
                ph = (t * 0.4 + h / 5) % 1
                emoji(ctx, "❤️" if h % 2 else "💛", 60 + h * 150 + math.sin(ph * 7) * 25, 860 - ph * 550, 44, 0, math.sin(ph * math.pi) * 0.9)
        if talking(S, t, "r4"): return 1.3, 200, 640, 0
        if talking(S, t, "r5"): return 1.3, 520, 640, 0
    return 1.0 + 0.05 * math.sin(t * 0.8), 360, 640, 0


def sc_outro(ctx, t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    park_bg(ctx, t + 50, 1.0)
    xs = [110, 280, 450, 620]
    styles = [FRIENDS[0], KAN, FRIENDS[1], FRIENDS[2]]
    for i, x in enumerate(xs):
        st = dict(styles[i])
        pose = p_wave(t + i * 0.3) if (int(t / 2) + i) % 2 == 0 else p_dance(t, 110, i, 0.8)
        stickman(ctx, x, HIP + 95, pose, s=0.85, face=1 if x < 360 else -1, t=t, **st,
                 expr="talk" if (i == 1 and talking(S, t, "z2")) else "happy")
    s, a = pop(t, 0.2); pulse = 1 + 0.05 * math.sin(t * 6)
    if s > 0.01:
        ctx.save(); ctx.translate(W / 2, 250); ctx.scale(s * pulse, s * pulse)
        rrect(ctx, -250, -65, 500, 130, 65); fill(ctx, hexc("e63946")); ctx.restore()
    text(ctx, "กดติดตาม", W / 2 + 35, 252, 66, s * pulse, 0, a, fill=(255, 255, 255), sw=0)
    emoji(ctx, "🔔", W / 2 - 175, 250, 70 * s * pulse, math.sin(t * 12) * 0.25, a)
    s2, a2 = pop(t, 0.8); emoji(ctx, "👍", 160, 420, 100 * s2, math.sin(t * 3) * 0.15, a2)
    s3, a3 = pop(t, 1.2); emoji(ctx, "💬", 560, 420, 100 * s3, 0, a3)
    s4, a4 = pop(t, 1.6)
    text(ctx, "เคยตื่นผิดวันมั้ย?", W / 2, 520, 54, s4, -0.03, a4, fill=(255, 255, 255), stroke=(40, 40, 50), sw=7)
    s5, a5 = pop(t, Z["z1"])
    text(ctx, "ตอนหน้า: ก้านไปฟิตเนส", W / 2 - 30, 640, 40, s5, 0, a5, fill=(255, 214, 10), stroke=(40, 40, 50), sw=6)
    emoji(ctx, "💪", W / 2 + 230, 640, 56 * s5, 0, a5)
    return 1.0, 360, 640, 0


DRAW = dict(cold=sc_cold, intro=sc_intro, bedroom=sc_bedroom, kitchen=sc_kitchen, cat=sc_cat, bus=sc_bus,
            parkour=sc_parkour, office=sc_office, park=sc_park, outro=sc_outro)


# ---------------------------------------------------------------- captions (designer skill)
_cap = {}
def caption_layout(line):
    key = line["text"] + line["spk"]
    if key in _cap: return _cap[key]
    chunks = line["text"].split(" ")
    strokec = CAP_STROKE[line["spk"]]
    white = [text_surf(c, 70, (255, 255, 255), strokec, 9) for c in chunks]
    yellow = [text_surf(c, 70, (255, 214, 10), strokec, 9) for c in chunks]
    rows, cur, cw = [], [], 0
    for i, s in enumerate(white):
        w = s.get_width() - 14
        if cur and cw + w > 960: rows.append(cur); cur, cw = [], 0
        cur.append(i); cw += w
    rows.append(cur)
    weights = np.array([max(1, len(c)) for c in chunks], float); cum = np.concatenate([[0], np.cumsum(weights)]) / weights.sum()
    _cap[key] = (chunks, white, yellow, rows, cum)
    return _cap[key]


def draw_caption(ctx, line, t):
    chunks, white, yellow, rows, cum = caption_layout(line)
    d = line["z"] - line["a"]; u = clamp((t - line["a"]) / d)
    cur = int(np.searchsorted(cum, u, side="right") - 1); cur = min(cur, len(chunks) - 1)
    alpha = seg(t, line["a"] - 0.05, line["a"] + 0.06) * (1 - seg(t, line["z"] + 0.12, line["z"] + 0.2))
    rh = white[0].get_height() - 34
    y0 = 1570 - (len(rows) - 1) * rh
    if line["spk"] != "NARR":
        tag = text_surf(NAME[line["spk"]], 40, (255, 255, 255), CAP_STROKE[line["spk"]], 0)
        tw, th = tag.get_width() + 20, tag.get_height() - 6
        ctx.save(); rrect(ctx, OW / 2 - tw / 2, y0 - rh / 2 - th - 18, tw, th, 18); fill(ctx, tuple(c / 255 for c in CAP_STROKE[line["spk"]]), alpha); ctx.restore()
        blit(ctx, tag, OW / 2, y0 - rh / 2 - th / 2 - 18, 1, 0, alpha)
    for r, idxs in enumerate(rows):
        widths = [white[i].get_width() - 14 for i in idxs]
        x = OW / 2 - sum(widths) / 2
        for i, w in zip(idxs, widths):
            active = i == cur
            sc = 1.0 + (0.1 * (1 - seg(t, line["a"] + cum[i] * d, line["a"] + cum[i] * d + 0.12)) if active else 0)
            blit(ctx, (yellow if active else white)[i], x + w / 2, y0 + r * rh, sc, 0, alpha)
            x += w


# ---------------------------------------------------------------- audio
def scene_sfx(S):
    A, Z, D, n = S["A"], S["Z"], S["D"], S["name"]
    if n == "cold": return [(0.0, "sting"), (A["c2"] + 0.2, "whoosh"), (A["c2"] + 0.25, "tape")]
    if n == "intro": return [(0.1, "pop"), (0.3, "pop"), (0.5, "whoosh"), (0.95, "boing"), (A["i1"] + 1.2, "pop")]
    if n == "bedroom": return [(A["b2"], "alarm"), (A["b4"] + 0.6, "tap"), (A["b5"] + 0.1, "whoosh"), (A["b6"] - 0.1, "jump"), (A["b6"] + 0.2, "sting")]
    if n == "kitchen":
        ev = [(A["k1"] + 0.1 + i * (Z["k1"] - A["k1"]) / 4.1, "whoosh") for i in range(4)]
        return ev + [(A["k2"] + 0.35, "pop"), (A["k2"] + 1.05, "chomp"), (A["k3"] + 0.4, "whoosh"), (A["k3"] + 1.1, "door")]
    if n == "cat": return [(A["a4"] + 0.9, "jump"), (A["a4"] + 1.0, "whoosh"), (A["a4"] + 1.7, "thud")]
    if n == "bus": return [(A["u2"] + 0.05, "engine"), (A["u4"] + 0.4, "ding"), (A["u4"] + 1.6, "whoosh")]
    if n == "parkour":
        ev = []
        for kind, te in pk_events(S):
            ev += [(te - 0.45, "jump"), (te - 0.1, "whoosh")]
            if kind == "dog": ev.append((te - 0.6, "bark"))
        return ev + [(A["p4"] + 0.8, "thunder")]
    if n == "office": return [(A["o2"] - 0.1, "door"), (A["o3"], "cricket"), (A["o4"] + 0.6, "pop"), (A["o5"], "sting"), (Z["o5"] + 0.45, "thud")]
    if n == "park": return [(A["r1"] + 1.0, "ding"), (A["r2"], "jump")]
    if n == "outro": return [(0.2, "pop"), (0.8, "pop"), (1.2, "pop"), (1.6, "pop")]
    return []


def sfx2(name):
    if name == "tape":   # rewind warble
        t = np.arange(int(0.9 * SR)) / SR
        f = 900 - 700 * t / 0.9 + 120 * np.sin(2 * np.pi * 18 * t)
        return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.08 * np.minimum(1, (0.9 - t) / 0.2)
    return sfx(name)


def synth_music2(total, bpm=110):
    beat = 60 / bpm; bar = 4 * beat
    chords = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]
    loop = 4 * bar; n = int(loop * SR) + 2 * SR
    arp, bass, drums, lead = (np.zeros(n) for _ in range(4))
    def add(buf, t0, sig):
        i = int(t0 * SR); j = min(n, i + len(sig)); buf[i:j] += sig[:j - i]
    patt = [0, 1, 2, 3, 2, 1, 2, 1]
    melody = [72, None, 76, 74, 72, None, 67, None, 71, None, 74, 72, 71, None, 67, None,
              69, None, 72, 74, 76, None, 74, 72, 69, None, 72, None, 69, 67, None, None]
    rnd = np.random.default_rng(1); tt = lambda d: np.arange(int(d * SR)) / SR
    for b, ch in enumerate(chords):
        for e in range(8):
            add(arp, b * bar + e * beat / 2, pluck(note(ch[patt[e]]), 0.9) * (0.8 if e % 2 else 1))
            if melody[b * 8 + e]: add(lead, b * bar + e * beat / 2, pluck(note(melody[b * 8 + e]), 0.8, 1.8) * 0.8)
        for q in range(4):
            s = tt(beat * 0.9); add(bass, b * bar + q * beat, np.sin(2 * np.pi * note(ch[0] - 24) * s) * np.exp(-s * 3) * 0.6)
            k = tt(0.3); add(drums, b * bar + q * beat, np.sin(2 * np.pi * (45 + 90 * np.exp(-k * 25)) * k) * np.exp(-k * 9) * 0.9)
            if q in (1, 3): s = tt(0.18); add(drums, b * bar + q * beat, rnd.standard_normal(len(s)) * np.exp(-s * 22) * 0.3)
            s = tt(0.05); add(drums, b * bar + (q + 0.5) * beat, np.diff(rnd.standard_normal(len(s) + 1)) * np.exp(-s * 70) * 0.12)
    def tile(buf):
        L = int(loop * SR); body = buf[:L].copy(); body[:n - L] += buf[L:n]
        return np.tile(body, int(total * SR / L) + 2)[:int(total * SR)]
    return [tile(x) for x in (arp, bass, drums, lead)]


def build_audio(tl, total):
    N = int(total * SR) + SR
    narr, fx, mask = np.zeros(N), np.zeros(N), np.zeros(N)
    for S in tl:
        for ln in S["lines"]:
            i = int((S["start"] + ln["a"]) * SR); c = ln["clip"]; narr[i:i + len(c)] += c; mask[i:i + len(c)] = 1
        for tt, name in scene_sfx(S):
            s = sfx2(name); i = int((S["start"] + tt) * SR); j = min(N, i + len(s)); fx[i:j] += s[:j - i]
        if S["name"] == "parkour":
            a, b = int((S["start"] + S["A"]["p2"] + 0.8) * SR), int((S["start"] + S["D"]) * SR)
            nz = np.convolve(np.random.default_rng(5).standard_normal(b - a), np.ones(8) / 8, "same") * 0.12
            r = np.arange(b - a) / SR; fx[a:b] += nz * np.minimum(1, r / 0.4) * np.minimum(1, (r[-1] - r) / 0.3)
    arp, bass, drums, lead = synth_music2(N / SR)
    tt = np.arange(N) / SR
    def at(name, lid=None, key="start"):
        S = next(s for s in tl if s["name"] == name); return S["start"] + (S["A"][lid] if lid else 0)
    cold_end = at("intro")
    lvl = np.ones(N)
    lvl *= np.where(tt < cold_end, 0.0, 1.0)                             # cold open: no music, just sting
    lvl *= np.where((tt > at("office", "o2")) & (tt < at("park")), 0.12, 1.0)  # silent office gag
    lvl *= np.where(tt > at("park", "r3"), 1.3, 1.0)
    drum_g = np.clip((tt - cold_end) / 0.5, 0, 1) * np.where((tt > at("bedroom")) & (tt < at("bedroom", "b6")), 0.0, 1.0)
    lead_g = np.where(tt > at("park", "r3"), 1.0, 0.35)
    k = int(0.2 * SR); m = np.convolve(mask, np.ones(k) / k, "same")
    music = (arp * 0.55 + bass * 0.5 + drums * 0.45 * drum_g + lead * 0.5 * lead_g) * lvl * (1 - 0.6 * m) * 0.5
    fade = np.minimum(1, tt / 0.3) * np.clip((total - tt) / 2.0, 0, 1)
    mixd = np.tanh((narr * 1.05 + fx * 0.7 + music) * fade * 1.1) / np.tanh(1.1)
    mixd = mixd / max(1e-6, np.abs(mixd).max()) * 0.92
    return np.stack([mixd, mixd], 1)[:int(total * SR)]


# ---------------------------------------------------------------- render
def render(ctx, tl, total, T):
    S = next((s for s in tl if s["start"] <= T < s["start"] + s["D"]), tl[-1])
    t = T - S["start"]; idx = tl.index(S)
    # draw world in a recording surface first to get the camera from the scene, then replay transformed
    rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
    rctx = cairo.Context(rec)
    cam = DRAW[S["name"]](rctx, t, S) or (1.0, 360, 640, 0)
    z, fx, fy, shake = cam
    z, fx, fy = smooth_cam(S["name"], T, z, fx, fy)
    ctx.save(); ctx.set_source_rgb(1, 1, 1); ctx.paint()
    sx = math.sin(T * 63) * 10 * shake; sy = math.cos(T * 71) * 10 * shake
    # transition whip-zoom
    tin = 1 - seg(t, 0, 0.22) if idx > 0 else 0
    zz = z * (1 + 0.12 * tin)
    fx = clamp(fx, W / 2 / zz, W - W / 2 / zz) if zz >= 1 else W / 2
    fy = clamp(fy, H / 2 / zz, H - H / 2 / zz) if zz >= 1 else H / 2
    ctx.translate(OW / 2 + sx, OH / 2 + sy); ctx.scale(SS * zz, SS * zz); ctx.translate(-fx, -fy)
    ctx.set_source_surface(rec, 0, 0); ctx.paint(); ctx.restore()
    # captions
    for ln in S["lines"]:
        if ln["a"] - 0.05 <= t < ln["z"] + 0.2: draw_caption(ctx, ln, t)
    # progress bar
    rect(ctx, 0, 0, OW, 12, (0, 0, 0), 0.25); rect(ctx, 0, 0, OW * T / total, 12, hexc("e63946"))
    # flash transitions
    if idx > 0 and t < 0.15: rect(ctx, 0, 0, OW, OH, (1, 1, 1), 0.85 * (1 - t / 0.15))
    if idx == len(tl) - 1: rect(ctx, 0, 0, OW, OH, (0.05, 0.05, 0.07), seg(t, S["D"] - 1.0, S["D"] - 0.1))


_cam = {}
def smooth_cam(name, T, z, fx, fy):
    """critically-damped follow so punch-ins ease instead of snapping (director skill)."""
    prev = _cam.get("v")
    if prev is None or prev[0] != name or T - prev[1] > 0.5 or T < prev[1]:
        _cam["v"] = (name, T, z, fx, fy); return z, fx, fy
    _, T0, z0, x0, y0 = prev
    k = 1 - math.exp(-(T - T0) * 9)
    z1, x1, y1 = lerp(z0, z, k), lerp(x0, fx, k), lerp(y0, fy, k)
    _cam["v"] = (name, T, z1, x1, y1)
    return z1, x1, y1


def main():
    tl, total = build_timeline()
    print(f"total {total:.1f}s")
    for S in tl: print(f"  {S['name']:8s} {S['start']:6.1f}s  +{S['D']:.1f}s")
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(surf)
    if PREVIEW:
        for S in tl:
            for i, ln in enumerate(S["lines"]):
                T = S["start"] + (ln["a"] + ln["z"]) / 2
                _cam.clear(); render(ctx, tl, total, T)
                surf.write_to_png(os.path.join(BUILD, f"prev_{S['name']}_{i}.png"))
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
    final = os.path.join(OUT, "kan_monday_vertical_9x16.mp4")
    V.run(["ffmpeg", "-y", "-i", vid, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
           "-movflags", "+faststart", final])
    print("done ->", final)


if __name__ == "__main__":
    main()
