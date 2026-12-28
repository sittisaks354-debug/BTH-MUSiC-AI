#!/usr/bin/env python3
"""ผู้กำกับเสียงพากย์ (ฟรี) — ชั้น "การแสดง" ที่ซ้อนบน neural_voice.tts (edge-tts) โดยไม่แก้ของเดิม

ปัญหาเดิม: 1 ประโยค = 1 ครั้ง TTS ด้วย pitch/rate คงที่ทั้งเรื่อง -> อ่านเหมือนผู้ประกาศข่าว ไม่มีอารมณ์
ระบบนี้:  แบ่งประโยคเป็นวลี (ใช้ "/" ในบท = จุดหยุดหายใจ, "*คำ*" = เน้นคำ)
          แต่ละวลีได้ pitch/rate/volume ตามอารมณ์ + สุ่มเล็กน้อยให้ไม่ซ้ำกัน, ท้ายคำถามเสียงขึ้น
          ใส่ช่วงหยุด/เสียงหายใจตามอารมณ์, เอฟเฟกต์กระซิบ/เสียงสั่น
ใช้:  from studio.system.voice_director import act
      wav = act("WORK", "พี่บอส... / จะเที่ยงคืนแล้วนะ / ชั้นนี้เขา*ลือ*กันว่า...", emo="fear")
ทดสอบ: python3 studio/system/voice_director.py demo
"""
import hashlib, os, re, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
import neural_voice as NV  # noqa: E402  (ใช้ tts() เดิม: proxy + retry + ไม่แก้ไฟล์เดิม)

SR = 24000
CACHE = os.path.join(ROOT, "build_voice_director"); os.makedirs(CACHE, exist_ok=True)

# เสียงประจำตัว (Voice Identity) — ตรงกับ episodes/midnight01.py
CAST = {
    "NARR": ("th-TH-NiwatNeural", -14, -8, 0),
    "WORK": ("th-TH-NiwatNeural", +10, +6, 0),
    "BOSS": ("th-TH-NiwatNeural", -18, -2, 0),
    "PLOY": ("th-TH-PremwadeeNeural", 0, 0, 0),
    "MINT": ("th-TH-PremwadeeNeural", +28, +10, 0),
    "SHADE": ("th-TH-NiwatNeural", -45, -22, 0),
}
# อารมณ์ -> (pitch Hz, rate %, volume %, หยุดระหว่างวลี s, หายใจก่อนพูด, เอฟเฟกต์)
EMO = {
    "calm":     (0,   0,   0, .22, 0,   ""),
    "happy":    (+8,  +6,  +5, .16, 0,   ""),
    "smug":     (-4,  -6,  +5, .28, 0,   ""),
    "fear":     (+6,  -8, -10, .38, .35, "tremble"),
    "panic":    (+16, +16, +12, .10, .25, "tremble"),
    "whisper":  (-2,  -12, -35, .40, .30, "whisper"),
    "angry":    (-6,  +8, +20, .14, 0,   ""),
    "sad":      (-12, -14, -10, .45, .30, ""),
    "shock":    (+18, +10, +15, .12, .20, ""),
    "suspicious": (-6, -10, -5, .35, 0,  ""),
    "relief":   (-4,  -10, -5, .40, .40, ""),
    "eerie":    (0,  -10, -5, .55, 0,   "eerie"),
}
PAUSE = {"/": 1.0, "//": 2.0}


def _run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def _read(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def _trim(a, thr=.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(0, idx[0] - 240):idx[-1] + 480] if len(idx) else a


def _tts(text, voice, pitch, rate, vol):
    h = hashlib.md5(f"{voice}|{pitch}|{rate}|{vol}|{text}".encode()).hexdigest()[:16]
    mp3 = os.path.join(CACHE, h + ".mp3")
    if not os.path.exists(mp3):
        # neural_voice.tts ไม่รับ volume -> ปรับ volume ทีหลังด้วยการคูณ (เหมือนกันทางเสียง)
        NV.tts(text, voice, f"{pitch:+d}Hz", f"{rate:+d}%", mp3)
    return _trim(_read(mp3)) * (10 ** (vol / 20 * .5))


def _breath(sec, rng):
    n = int(sec * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    x = np.convolve(x, np.hanning(60) / 30, "same")              # ลมหายใจ = noise กรองต่ำ
    env = np.sin(np.pi * np.clip(t / sec, 0, 1)) ** 1.5
    return .035 * x * env


def _fx(a, kind, rng):
    if kind == "tremble":                                       # เสียงสั่น: amplitude wobble 6-7 Hz
        t = np.arange(len(a)) / SR
        return a * (1 + .18 * np.sin(2 * np.pi * (6.3 + rng.random()) * t))
    if kind == "whisper":                                       # กระซิบ: ตัดเสียงก้อง เติมลมหายใจตามจังหวะพูด
        k = int(.02 * SR); env = np.convolve(np.abs(a), np.ones(k) / k, "same")
        noise = np.convolve(rng.standard_normal(len(a)), [1, -.9], "same") * env * 2.2
        return .45 * a + noise
    if kind == "eerie":
        d = int(.09 * SR); out = a.copy(); out[d:] += .4 * a[:-d]; return out
    return a


def act(spk, text, emo="calm", seed=None, stress_db=3.0):
    """คืนค่า numpy float32 (SR=24000) ของประโยคที่ 'แสดง' แล้ว"""
    voice, p0, r0, v0 = CAST.get(spk, CAST["PLOY"])
    dp, dr, dv, gap, breath, fx = EMO.get(emo, EMO["calm"])
    rng = np.random.default_rng(seed if seed is not None else int(hashlib.md5(text.encode()).hexdigest()[:6], 16))
    plain = re.sub(r"[\s/*.!?…]", "", text)
    if len(plain) <= 14:                                        # ประโยคสั้น ("อย่าขยับ", "เจอแล้ว"): พูดรวดเดียว ไม่ตัดคำจนสะดุด
        text = re.sub(r"\s*//\s*", "... ", text); text = re.sub(r"\s*/\s*", " ", text)
    tokens = re.split(r"\s*(//|/)\s*", text.strip())
    phrases, pauses = [], []
    for tok in tokens:
        if tok in PAUSE: pauses[-1:] = [PAUSE[tok]]; continue
        if not tok: continue
        if phrases and len(re.sub(r"[\s*.!?…]", "", tok)) < 5:  # วลีสั้นมาก (< 5 ตัวอักษร) ต่อท้ายวลีก่อนหน้า
            phrases[-1] += " " + tok; continue
        phrases.append(tok); pauses.append(0.0)
    out = [np.zeros(int(.05 * SR), np.float32)]
    if breath: out.append(_breath(breath, rng))
    n = len(phrases)
    for i, ph in enumerate(phrases):
        q = ph.rstrip().endswith("?") or ph.rstrip().endswith("ไหม") or ph.rstrip().endswith("เหรอ")
        stressed = "*" in ph; clean = ph.replace("*", "")
        jitter_p = int(rng.integers(-3, 4)); jitter_r = int(rng.integers(-3, 4))
        p = p0 + dp + jitter_p + (10 if q and i == n - 1 else 0) + (4 if stressed else 0)
        r = r0 + dr + jitter_r - (6 if stressed else 0) - (6 if i == n - 1 and emo in ("fear", "sad", "whisper") else 0)
        a = _tts(clean, voice, p, r, v0 + dv)
        if stressed: a = a * 10 ** (stress_db / 20)
        out.append(a)
        if i < n - 1:
            g = gap * (pauses[i] or 1.0) * (.85 + .3 * rng.random())
            out.append(_breath(g, rng) if g > .3 and breath else np.zeros(int(g * SR), np.float32))
    a = np.concatenate(out).astype(np.float32)
    a = _fx(a, fx, rng)
    return _limit(a * (10 ** (-17 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9)))


def _limit(a, knee=.7):
    """soft limiter: เสียงไม่แตกเมื่อเน้นคำ/ตะโกน (ส่วนที่เกิน knee ถูกบีบด้วย tanh)"""
    m = np.abs(a) > knee
    a = a.copy(); a[m] = np.sign(a[m]) * (knee + (1 - knee) * np.tanh((np.abs(a[m]) - knee) / (1 - knee)))
    return a.astype(np.float32)


def flat(spk, text):
    """แบบเดิม: ทั้งประโยคครั้งเดียว pitch/rate คงที่ (ใช้เทียบ)"""
    voice, p0, r0, v0 = CAST.get(spk, CAST["PLOY"])
    a = _tts(text.replace("/", " ").replace("*", ""), voice, p0, r0, 0)
    return _limit(a * (10 ** (-17 / 20) / (np.sqrt(np.mean(a ** 2)) + 1e-9)))


def write(path, a):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                          "-c:a", "libmp3lame", "-b:a", "128k", path], stdin=subprocess.PIPE)
    a = a * min(1.0, .89 / (np.abs(a).max() + 1e-9))        # เผื่อ mp3 overshoot
    p.communicate(a.astype(np.float32).tobytes())


DEMO = [
    ("WORK", "พี่บอส... / จะเที่ยงคืนแล้วนะ // ชั้นนี้เขา*ลือ*กันว่า...", "fear"),
    ("BOSS", "งานต้องเสร็จ*คืนนี้* / ใครกลับก่อนเที่ยงคืน / ไม่ได้โบนัส", "smug"),
    ("PLOY", "อย่า... // ขยับ", "whisper"),
    ("BOSS", "พี่ไม่ไหวแล้ว / พี่จะ*วิ่ง*!", "panic"),
    ("MINT", "พี่ๆ... / ในไลฟ์ // ข้างหลังหนู / มีคน*ยืน*อยู่", "fear"),
    ("SHADE", "เจอ... // แล้ว", "eerie"),
]

if __name__ == "__main__" and sys.argv[1:2] == ["demo"]:
    os.chdir(ROOT)
    outdir = os.path.join(ROOT, "output", "v3_tests"); os.makedirs(outdir, exist_ok=True)
    tick = np.sin(2 * np.pi * 1200 * np.arange(int(.06 * SR)) / SR) * .15
    seq = []
    for spk, txt, emo in DEMO:
        old, new = flat(spk, txt), act(spk, txt, emo)
        sil = np.zeros(int(.6 * SR))
        seq += [tick, sil[:3000], old, sil, tick, tick, sil[:3000], new, sil, sil]
    write(os.path.join(outdir, "voice_ab_demo.mp3"), np.concatenate(seq))
    print("output/v3_tests/voice_ab_demo.mp3  (ติ๊ก 1 ครั้ง = แบบเดิม, ติ๊ก 2 ครั้ง = แบบใหม่)")
