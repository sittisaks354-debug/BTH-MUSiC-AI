"""EP.02 v4 = ภาพ v3 เดิม + เสียงพากย์สะอาด + เพลงไม่มีโน้ตกัดกัน + ไม่บีบเสียงจนแตก
    python3 lift/make_lift.py midnight02v4 episodes/midnight02v4.py
"""
import importlib.util, os, re, sys, wave
import numpy as np


def fftconvolve(a, b, mode="full"):
    m = len(a) + len(b) - 1; k = 1 << (m - 1).bit_length(); y = np.fft.irfft(np.fft.rfft(a, k) * np.fft.rfft(b, k), k)[:m]
    return y[(len(b) - 1) // 2:][:len(a)] if mode == "same" else y


def bandpass(x, lo, hi, sr):                        # กรองช่วงความถี่ (ขอบนุ่ม 12 dB/oct)
    f = np.fft.rfftfreq(len(x), 1 / sr) + 1e-6
    return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / f) ** 4) / np.sqrt(1 + (f / hi) ** 4), len(x))


_sp = importlib.util.spec_from_file_location("m2v2", os.path.join(os.path.dirname(os.path.abspath(__file__)), "midnight02v2.py"))
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
SPEED, SHOTS = B.SPEED, B.SHOTS

# ---------- ภาพ ----------
for S in SHOTS:
    lt = S["v"]["light"]
    S["v"]["look"] = dict(rim={"office": 1.5, "night": 2.6, "alarm": 2.2}.get(lt, 1.8), glow={"office": .22, "night": .42, "alarm": .34}.get(lt, .3), con=.28)
    for a, L in zip(S["v"]["act"], S["L3"]):
        a["hl"] = re.findall(r"\*(.+?)\*", L["say"])
def ch(i, **kw):
    for k, a in kw.items(): SHOTS[i]["v"]["ch"][k] = a
def hl(i, j, *w): SHOTS[i]["v"]["act"][j]["hl"] = list(w)
hl(0, 0, "ช่วยฉันหน่อย"); hl(1, 0, "ตอบไหม?"); hl(6, 0, "สามครั้ง"); hl(12, 0, "ช่วยฉันหน่อย"); hl(18, 0, "อีกครั้ง"); hl(24, 0, "หายไปแล้ว"); hl(25, 0, "ทำโอทีต่อสิ"); hl(26, 0, "ตอบ หรือ เงียบ?")
ch(13, SHADE=B.SHD(0, -2.2))                        # เข้าใกล้ขึ้นทุกครั้งที่ตัดภาพ
ch(18, SHADE=B.SHD(-.3, -17)); SHOTS[18]["v"]["keep"] = ["SHADE"]   # ไฟติดแล้ว แต่มันยังยืนอยู่ในทางเดิน (ให้คนดูย้อนหา)
SHOTS[12]["hold"] = .5
SHOTS[22]["lead"] = 1.0; SHOTS[22]["v"]["ch"]["BOSS"]["exprs"] = [[1.85, "shock"]]   # เงียบกริบ 1 วินาที ก่อนขานรับ

# ---------- เสียง ----------
def setup(O):
    B.setup(O)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import clean_voice; clean_voice.install(O)
    SR = O.SR; rng = np.random.default_rng(21)
    bp = lambda x, lo, hi: bandpass(x, lo, hi, SR)
    rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-9)

    def mix(tl, total):
        n = int((total + .5) * SR); t = np.arange(n) / SR
        vo, send, fx = (np.zeros((n, 2)) for _ in range(3)); bed_g = {k: np.zeros(n) for k in ("office", "night", "alarm")}; hush = np.ones(n)

        def put(dst, x, s, pan=0., g=1.):
            s0 = max(0, int(s * SR)); x = x[:n - s0]; a = (pan + 1) * np.pi / 4
            dst[s0:s0 + len(x), 0] += x * g * np.cos(a) * 1.414; dst[s0:s0 + len(x), 1] += x * g * np.sin(a) * 1.414
        for i, S in enumerate(tl):
            lt = S["v"]["light"]; bed_g[lt if lt in bed_g else "night"][int(S["start"] * SR):int((S["start"] + S["D"]) * SR)] = 1
            for L, A in zip(S["L"], S["L3"]):
                c = np.asarray(L["clip"], float); act = c[np.abs(c) > .02]; ghost = L["spk"] == "SHADE"
                c = c * (.158 if A["emo"] != "whisper" else .138) / rms(act)          # ทุกประโยคดังพอฟังในมือถือ
                pan = {0: .45, 12: -.45, 14: .5, 16: -.3, 21: .5, 25: .4}.get(i, 0) if ghost else 0
                put(vo, c, S["start"] + L["a"], pan * .5)
                put(send, c, S["start"] + L["a"], -pan, .16 if ghost else .03)
            for ft, name in S["sfx"]:
                x = O.M.SFX(name); x = x * min(1., .35 / (np.abs(x).max() + 1e-9)); pan = .6 if name == "knock" else 0
                put(fx, x, S["start"] + ft, pan, {"knock": 1.4, "hit": .7, "heart": .9, "ghost": .22, "whoosh": .35, "glitch": .35, "ding": .45, "buzz": .5}.get(name, .75)); put(send, x, S["start"] + ft, pan, .06)

        def riser(end, d=1.4):                                                        # เสียงไต่ก่อนจังหวะตกใจ
            m = int(d * SR); u = np.arange(m) / m; ph = 2 * np.pi * np.cumsum(180 + 620 * u ** 2) / SR
            x = (bp(rng.standard_normal(m), 400, 2200) * .6 + .12 * np.sin(ph)) * u ** 2.5
            put(fx, x * .09, end - d)
        T = lambda i, u=0: tl[i]["start"] + u
        for e in (T(2), T(4, 2.8), T(9, 6.6), T(12), T(20, 1.6), T(21)): riser(e)
        a, b = int(T(22) * SR), int(T(23) * SR); hush[a:b] = 0                          # ตัดเพลงทั้งหมดก่อนขานรับ
        sm = np.hanning(int(.3 * SR)); sm /= sm.sum(); hush = fftconvolve(hush, sm, "same")

        # เพลงพื้น 3 ชั้น (เน้น 150-900 Hz ที่ลำโพงมือถือออกเสียงได้)
        def cluster(fs, trem, det):
            return np.stack([sum(np.sin(2 * np.pi * f * (1 + det * s * (k + 1)) * t + 1.3 * k + s) * (.7 + .3 * np.sin(2 * np.pi * trem * (1 + .13 * k) * t + k)) for k, f in enumerate(fs)) for s in (-1, 1)], 1)
        wind = np.stack([bp(rng.standard_normal(n), 300, 900) * (.6 + .4 * np.sin(2 * np.pi * .11 * t + p)) for p in (0, 1.6)], 1)
        piano = np.asarray(O.music(total + .5), float)[:n]; piano = np.pad(piano, (0, n - len(piano)))[:, None]
        pulse = (np.clip(np.sin(2 * np.pi * 1.1 * t), 0, 1) ** 3)[:, None]
        beds = dict(office=cluster([164.8, 246.9], .07, .0004) * .25 + wind * .2 + piano * 2.2,
                    night=cluster([164.8, 246.9, 329.6], .09, .0004) * .5 + wind * .6 + piano * 1.4,
                    alarm=cluster([164.8, 246.9, 392.0], .2, .0004) * .4 + cluster([164.8, 329.6], .1, .0004) * pulse * .9 + wind * .3)
        bed = np.zeros((n, 2))
        for k, x in beds.items():
            g = fftconvolve(bed_g[k], sm, "same")[:, None]; bed += x * g * ({"office": .022, "night": .032, "alarm": .036}[k] / rms(x))
        env = fftconvolve((np.abs(vo).max(1) > .01).astype(float), sm, "same").clip(0, 1)[:, None]
        bed *= hush[:, None] * (1 - .45 * env)
        m = int(1.8 * SR); ir = np.stack([rng.standard_normal(m) for _ in (0, 1)], 1) * np.exp(-np.arange(m) / SR / .42)[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
        wet = np.stack([bp(fftconvolve(send[:, c], ir[:, c])[:n], 200, 5000) for c in (0, 1)], 1)
        fade = np.minimum(1, (n - np.arange(n)) / (.8 * SR))[:, None]
        y = (vo + wet * .8 + fx * .65 * (1 - .4 * env) + bed) * fade
        pk = np.abs(y).max(1); w = int(.012 * SR); g = np.minimum(1, .9 / np.maximum(pk, 1e-6)); g = np.lib.stride_tricks.sliding_window_view(np.pad(g, (w, w), mode="edge"), 2 * w + 1).min(1)
        g = np.convolve(np.pad(g, (w // 2, w - w // 2 - 1), mode="edge"), np.ones(w) / w, "valid"); y = y * g[:, None]   # ลดเฉพาะยอดที่ล้น ไม่บีบรูปคลื่น
        p = os.path.join(O.BUILD, "mix.wav")
        with wave.open(p, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
        db = lambda x: 20 * np.log10(rms(x)); q = env[:, 0] < .05
        print("dB เสียงพูด %.1f | เพลงระหว่างพูด %.1f | เพลงช่วงว่าง %.1f | พีค %.2f" % (db(vo[env[:, 0] > .9]), db(bed[env[:, 0] > .9]), db(bed[q & (hush > .9)]), np.abs(y).max()))
        return p
    O.mix_audio = mix
