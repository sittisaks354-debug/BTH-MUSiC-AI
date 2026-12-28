"""ไทม์ไลน์ + เสียง MV06: python3 studio/mv/make_mv06.py -> lift/out/mv06.json + mv06_mix.wav (เพลง song_mv06 + พูด + เสียงประกอบสังเคราะห์)"""
import hashlib, importlib.util, json, os, random, subprocess, sys, time, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv06.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
NAME, FPS, SR, END = M.NAME, 30, 48000, M.END; rnd = random.Random(7); NS = np.random.default_rng(7)
dec = lambda f, a="": np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f] + (["-af", a] if a else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
# ---------- พลุ (เวลาจริงทั้งเรื่อง) ----------
COL = ["#ff4f6a", "#ffd23f", "#4fd0ff", "#8dff7a", "#ff7ad9", "#b48aff", "#ffa04a"]; FW = []
def fw(t, big=0): FW.append([round(t, 3), round(rnd.uniform(-9, 9), 2), round(rnd.uniform(15, 24), 2), -21, COL[len(FW) % 7], round(rnd.uniform(5.5, 7.5) + big * 2.5, 2)])
t = 108.0
while t < 120: fw(t, t % 4 == 0); t += .5
# ---------- พูด ----------
CA = "studio/mv/audio/vo06"; os.makedirs(CA, exist_ok=True); PX = os.environ.get("HTTPS_PROXY"); path = lambda q: "%s/%s.mp3" % (CA, hashlib.md5(repr(q[2:6]).encode()).hexdigest()[:12])
def tts(q):
    f = path(q)
    for n in range(12):
        if os.path.exists(f): return
        try:
            subprocess.run([sys.executable, "-m", "edge_tts"] + (["--proxy", PX] if PX else []) + ["--voice", q[3], "--pitch=%+dHz" % q[4], "--rate=%+d%%" % q[5], "--text", q[2], "--write-media", f + ".part"], check=True, capture_output=True, timeout=10)
            if os.path.getsize(f + ".part") > 1000: os.replace(f + ".part", f)
        except Exception: time.sleep(1)
    if q[1] != "*": raise SystemExit("พูดไม่ได้: " + q[2])   # เสียงหมู่ขาดได้บางเสียง
DRY = 'dry' in sys.argv   # dry = เอาแค่ไทม์ไลน์ไว้ดูภาพนิ่ง ไม่ทำเสียง
if DRY: M.VO = []
with ThreadPoolExecutor(4) as ex: list(ex.map(tts, {path(q): q for q in M.VO}.values()))
M.VO = [q for q in M.VO if os.path.exists(path(q))]; n = int(END * SR); vo = np.zeros((n, 2), np.float32); envs = {}
for i, q in enumerate(M.VO):
    y = dec(path(q), "silenceremove=start_periods=1:start_threshold=-45dB,highpass=f=90"); y = y / (np.abs(y).max() + 1e-6) * .62 * q[6]; crowd = q[1] == "*"
    if crowd: p = (i % 6 - 2.5) / 3.2; y = y * np.array([1 - max(0, p), 1 + min(0, p)], np.float32)
    j = int((q[0] + (i % 6) * .022 * crowd) * SR); m = min(len(y), n - j); vo[j:j + m] += y[:m]
    if q[2].startswith("พ่อคะ") or "ติดเวร" in q[2]: pass
    e = envs.setdefault(q[1], np.zeros(int(END * FPS) + 2)); 
    for f in range(int(q[0] * FPS), min(len(e), int((q[0] + len(y) / SR) * FPS) + 1)): a = int((f / FPS - q[0]) * SR); s = y[max(0, a):max(0, a) + 1600]; e[f] = max(e[f], float(np.sqrt((s ** 2).mean())) / .2 if len(s) else 0)
# ---------- เสียงหมู่ร้องรับ ----------
cq = {(w, c): (0, "*", w, c[0], c[1], c[2] + 12, 1) for _, p in M.CHANT for _, _, w in p for c in M.CR}
with ThreadPoolExecutor(4) as ex: list(ex.map(tts, cq.values()))
chv = np.zeros((n, 2), np.float32); clip = {}; miss = 0
for (w, c), q in cq.items():
    if not os.path.exists(path(q)): miss += 1; continue
    y = dec(path(q), "silenceremove=start_periods=1:start_threshold=-38dB,areverse,silenceremove=start_periods=1:start_threshold=-38dB,areverse,highpass=f=120"); clip[w, c] = (y, len(y) / SR)
fit = {}
for t0, p in M.CHANT:
    for b, wd, w in p:
        for k, c in enumerate(M.CR):
            if (w, c) not in clip: continue
            room = wd * .5 * .92
            if (w, c, wd) not in fit:   # บีบให้จบก่อนคำถัดไป
                y, d = clip[w, c]; y = dec(path(cq[w, c]), "silenceremove=start_periods=1:start_threshold=-38dB,areverse,silenceremove=start_periods=1:start_threshold=-38dB,areverse,highpass=f=120,atempo=%.3f" % max(.7, min(1.9, d / (room * .85))))
                fit[w, c, wd] = y / (np.abs(y).max() + 1e-6) * .32
            y = fit[w, c, wd]; pan = (k - 2.5) / 3; j = int((t0 + b * .5 + k * .006) * SR); m = min(len(y), n - j); chv[j:j + m] += y[:m] * np.array([1 - max(0, pan), 1 + min(0, pan)], np.float32)
for dl, g in ((.11, .22), (.19, .14)): z = int(dl * SR); chv[z:] += chv[:-z][:, ::-1] * g   # ก้องแบบห้อง
print("ร้องรับ %d ชุด ขาดเสียง %d/%d" % (len(M.CHANT), miss, len(cq)), "ยาวหลังบีบ", sorted({(w, round(len(y) / SR, 2)) for (w, c, _), y in fit.items() if c == M.CR[0]}))
# ---------- ไทม์ไลน์ ----------
at = [s["at"] for s in M.SHOTS] + [END]; assert all(b > a + .8 for a, b in zip(at, at[1:])), at; out = []
for i, s in enumerate(M.SHOTS):
    a, b, v = at[i], at[i + 1], s["v"]; D = round(b - a, 4); v["lyr"] = [[max(0, q[0] - a), min(D, q[1] - a), q[2], 1e6, 0, q[3] if len(q) > 3 else "#ffffff", 84] for q in M.SUBS if q[1] > a + .02 and q[0] < b - .02]
    if v.pop("fwk", 0): v["fw"] = [[round(q[0] - a, 3)] + q[1:] for q in FW if q[0] > a - 2.6 and q[0] < b + .8]
    o = dict(name="s%d" % i, start=a, D=D, v=v); who = [w for w, c in v["ch"].items() if c.get("sing")]
    if who: f0, nf = round(a * FPS), round(D * FPS) + 1; o["env"] = [round(float(max(envs.get(w, np.zeros(9999))[f0 + k] for w in who + ["*"])), 2) for k in range(nf)]
    out.append(o)
"chantonly" in sys.argv or json.dump(dict(total=END, bar0=0, ph=0, shots=out), open("lift/out/%s.json" % (NAME + ("d" if DRY else "")), "w"), ensure_ascii=False)
if DRY: print('dry', len(out), 'ช็อต'); raise SystemExit
# ---------- เสียงประกอบ ----------
fx = np.zeros((n, 2), np.float32); T = lambda d: np.arange(int(d * SR)) / SR
def lp(x, fc): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (f / fc) ** 2), len(x))
def bp(x, lo, hi): return lp(x, hi) - lp(x, lo)
def add(t, s, g=1, p=0): j = int(t * SR); s = s[-j:] if j < 0 else s; j = max(0, j); m = min(len(s), n - j); m > 0 and fx.__setitem__(slice(j, j + m), fx[j:j + m] + (s[:m, None] * g * np.array([1 - max(0, p), 1 + min(0, p)])).astype(np.float32))
def boom(sz): t = T(2.2); x = NS.standard_normal(len(t)); return lp(x, 170) * np.exp(-t * 3.2) * 9 + np.sin(2 * np.pi * (46 * t + 2.2 * (1 - np.exp(-t * 18)))) * np.exp(-t * 5) * .8 + bp(x, 2500, 8000) * np.exp(-t * 2.2) * (NS.random(len(t)) > .996) * 26 * np.minimum(1, np.maximum(0, t - .35) * 4)
def whistle(): t = T(.8); return np.sin(2 * np.pi * (700 * t + 900 * t * t)) * np.sin(np.pi * t / .8) ** 2 * .05
for i, q in enumerate(FW): add(q[0] + .06, boom(q[5]), .10 if i % 2 else .16, q[1] / 14)
def cheer(d): t = T(d); x = NS.standard_normal(len(t)); y = sum(bp(x, f * .8, f * 1.25) * (1 + .5 * np.sin(2 * np.pi * (2 + k) * t + k)) for k, f in enumerate((500, 900, 1500, 2400))); return y * np.minimum(1, t * 5) * np.exp(-np.maximum(0, t - d * .35) * 2.0) * .13
def clap(d): x = np.zeros(int(d * SR)); [x.__setitem__(slice(j, j + 900), x[j:j + 900] + NS.standard_normal(900) * np.exp(-np.arange(900) / 130) * NS.uniform(.2, 1)) for j in NS.integers(0, len(x) - 1000, int(d * 70))]; t = T(d); return bp(x, 900, 5000) * np.minimum(1, t * 3) * np.minimum(1, (d - t) * .8) * .16
add(108.1, cheer(5), 1.0); add(136.6, cheer(3.4), .9); add(136.8, clap(3), .8, .2); add(88, cheer(2.5), .4)
t = T(.5); buzz = np.sign(np.sin(2 * np.pi * 150 * t)) * (np.sin(2 * np.pi * 27 * t) > 0) * np.minimum(1, (.5 - t) * 12) * .05; [add(x, lp(buzz, 900), 1) for x in (0, 1, 2, 3, 68, 69, 132, 133)]   # มือถือสั่น
t = T(.16); [add(x, np.sin(2 * np.pi * f * t) * np.exp(-t * 16) * .3) for x, f in ((124.1, 1318), (134.0, 1318))]   # กดรับ
t = T(1.2); add(129.15, bp(NS.standard_normal(len(t)), 80, 900) * np.exp(-t * 5) * 1.6, .5)   # ตกใจ
# ---------- รวม ----------
x = dec("studio/mv/audio/song_mv06.mp3")[:n]; x = np.vstack([x, np.zeros((n - len(x), 2), np.float32)])
va = vo + chv; k = np.convolve(np.abs(va).max(1)[::48], np.ones(260) / 260, "same"); duck = 1 - .42 * np.clip(np.interp(np.arange(n) / SR, np.arange(len(k)) / 1000, k) / .06, 0, 1)
mix = x * (duck * .62)[:, None].astype(np.float32) + vo * 1.05 + chv * 1.0 + fx * .85; r = int(1.2 * SR); mix[-r:] *= np.linspace(1, 0, r)[:, None]; mix = np.tanh(mix * .8) / .8 * .9
w = wave.open("lift/out/_mv06.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
rm = lambda z, a, b: round(20 * np.log10(np.sqrt((z[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9), 1); print("ร้องรับ/ดนตรี dB", [(t, rm(chv, t, t + 3.5), rm(x * (duck * .62)[:, None], t, t + 3.5)) for t, _ in M.CHANT])
lufs = lambda f: float(subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
out_ = "lift/out/%s_mix.wav" % NAME; gain = -14.4 - lufs("lift/out/_mv06.wav")   # เกนคงที่ + ลิมิต (ไม่ใช้ loudnorm: จะบี้ช่วงเงียบ/ช่วงพลุให้ดังเท่ากัน)
for _ in range(2): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv06.wav", "-af", "volume=%.2fdB,alimiter=limit=.8:attack=4:release=90:level=0" % gain, "-ar", "48000", out_], check=True); L_ = lufs(out_); gain += -14.4 - L_
print("ความดัง %.1f LUFS" % L_); os.remove("lift/out/_mv06.wav")
print("%.1f วิ %d ช็อต พลุ %d" % (END, len(out), len(FW)), "ใกล้จุดแบ่ง", [o["start"] for o in out if min(abs(o["start"] - END * q / 4) for q in (1, 2, 3)) < 1])
