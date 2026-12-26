"""ไทม์ไลน์ + เสียง MV06 เพลงร้อง: python3 studio/mv/make_mv06s.py [dry] -> lift/out/mv06s.json + mv06s_mix.wav (song_mv06s_A ตัดฮุกมาเปิด + บทพูดตอนจบ)"""
import hashlib, importlib.util, json, os, random, subprocess, sys, time, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv06s.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
FPS, SR, END = 30, 48000, M.END; DRY = "dry" in sys.argv; n = int(END * SR); rnd = random.Random(7); fr = lambda t: round(t * FPS) / FPS; CUT, H0, S0 = 4.0, 33.532, 5.532
dec = lambda f, a="": np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f] + (["-af", a] if a else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
ve = np.concatenate([np.load("studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv06s_A_env.npy"), np.zeros(900)]); src = lambda t: t + (H0 if t < CUT else S0 - CUT)
env = np.array([ve[int(src(f / FPS) * FPS)] if f / FPS < 141 else 0 for f in range(int(END * FPS) + 2)])
CA = "studio/mv/audio/vo06"; os.makedirs(CA, exist_ok=True); PX = os.environ.get("HTTPS_PROXY"); path = lambda q: "%s/%s.mp3" % (CA, hashlib.md5(repr(q[2:6]).encode()).hexdigest()[:12])
def tts(q):
    f = path(q)
    for _ in range(12):
        if os.path.exists(f): return
        try:
            subprocess.run([sys.executable, "-m", "edge_tts"] + (["--proxy", PX] if PX else []) + ["--voice", q[3], "--pitch=%+dHz" % q[4], "--rate=%+d%%" % q[5], "--text", q[2], "--write-media", f + ".part"], check=True, capture_output=True, timeout=10)
            if os.path.getsize(f + ".part") > 1000: os.replace(f + ".part", f)
        except Exception: time.sleep(1)
    if q[1] != "*": raise SystemExit("พูดไม่ได้: " + q[2])
vo = np.zeros((n, 2), np.float32)
if not DRY:
    with ThreadPoolExecutor(4) as ex: list(ex.map(tts, M.VO))
    for i, q in enumerate(M.VO):
        if not os.path.exists(path(q)): continue
        y = dec(path(q), "silenceremove=start_periods=1:start_threshold=-45dB,highpass=f=90"); y = y / (np.abs(y).max() + 1e-6) * .62 * q[6]; j = int((q[0] + (i % 6) * .02 * (q[1] == "*")) * SR); m = min(len(y), n - j); vo[j:j + m] += y[:m]; print(q[2], "%.2f-%.2f" % (q[0], q[0] + len(y) / SR))
        if q[1] == "MOM": continue
        for f in range(int(q[0] * FPS), min(len(env), int((q[0] + len(y) / SR) * FPS) + 1)): s = y[max(0, int((f / FPS - q[0]) * SR)):][:1600]; env[f] = max(env[f], float(np.sqrt((s ** 2).mean())) / .2 if len(s) else 0)
COL = ["#ff4f6a", "#ffd23f", "#4fd0ff", "#8dff7a", "#ff7ad9", "#b48aff", "#ffa04a"]; t, FW = 104.5, []
while t < 110.8: FW.append([round(t, 3), round(rnd.uniform(-9, 9), 2), round(rnd.uniform(15, 24), 2), -21, COL[len(FW) % 7], round(rnd.uniform(5.5, 7.5) + (len(FW) % 4 == 0) * 2.5, 2)]); t += .5
at = [fr(s["at"]) for s in M.SHOTS] + [fr(END)]; assert all(b > a + .8 for a, b in zip(at, at[1:])), [(a, b) for a, b in zip(at, at[1:]) if b <= a + .8]; out = []
for i, s in enumerate(M.SHOTS):
    a, b, v = at[i], at[i + 1], s["v"]; D = round(b - a, 4)
    v["lyr"] = [[max(0, q[0] - a), min(D, q[1] - a), q[2], q[4] - a, q[3] - a] for q in M.LY if q[1] > a + .12 and q[0] < b - .12] + [[max(0, q[0] - a), min(D, q[1] - a), q[2], 1e6, 0, q[3] if len(q) > 3 else "#ffffff", 84] for q in M.SUBS if q[1] > a + .05 and q[0] < b - .05]
    if v.pop("fwk", 0): v["fw"] = [[round(q[0] - a, 3)] + q[1:] for q in FW if q[0] > a - 2.6 and q[0] < b + .8]
    if v.get("cams"): v["cams"] = [c for c in v["cams"] if c[0] < D - .5] or v.pop("cams") and []
    o = dict(name="s%d" % i, start=a, D=D, v=v)
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(a * FPS); o["env"] = [round(float(q), 2) for q in env[f0:f0 + round(D * FPS) + 1]]
    out.append(o)
json.dump(dict(total=END, bar0=0, ph=0, shots=out), open("lift/out/mv06s%s.json" % ("d" if DRY else ""), "w"), ensure_ascii=False); print("%.1f วิ %d ช็อต" % (END, len(out)), "ใกล้จุดแบ่ง", [o["start"] for o in out if min(abs(o["start"] - END * q / 4) for q in (1, 2, 3)) < 1])
if DRY: raise SystemExit
z = dec("studio/mv/audio/song_mv06s_A.mp3"); z = np.vstack([z, np.zeros((SR * 20, 2), np.float32)]); x = np.zeros((n, 2), np.float32); xf = int(.03 * SR)
def put(t, s, d, fi=.03, fo=.03):   # วางช่วงเพลง s..s+d ที่เวลา t
    j, k, m = int(t * SR), int(s * SR), min(int(d * SR), n - int(t * SR)); g = np.ones(m, np.float32); a, b = int(fi * SR), int(fo * SR); g[:a] = np.linspace(0, 1, a) ** .5; g[-b:] = np.linspace(1, 0, b) ** .5; x[j:j + m] += z[k:k + m] * g[:, None]
put(0, H0, CUT + .03, .005); put(CUT, S0, 141.3 - CUT, .03, .5); put(141.4, 124.132, 7.1, .3, .1); put(148.5, 124.032, END - 148.5, .25, 1.6)
tt = np.arange(n) / SR; g = np.interp(tt, [0, 141.3, 141.4, 148.5, 148.9, 150.9, 151.2, END], [1, 1, .16, .16, .4, .4, .8, .8]); mix = x * (g * .7)[:, None].astype(np.float32) + vo
q = np.arange(int(.22 * SR)) / SR   # เสียงมือถือบอสดัง + กดรับ
for t0, f0 in [(145.45 + k * .13, (1175, 1568)[k % 2]) for k in range(8)] + [(146.75, 1318)]: j = int(t0 * SR); mix[j:j + len(q)] += (np.sin(2 * np.pi * f0 * q) * np.exp(-q * 14) * .22)[:, None].astype(np.float32)
w = wave.open("lift/out/_mv06s.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv06s.wav", "-af", "loudnorm=I=-14.4:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/mv06s_mix.wav"], check=True); os.remove("lift/out/_mv06s.wav"); print("เสียงเสร็จ")
