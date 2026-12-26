"""ไทม์ไลน์ + เสียง MV05: python3 studio/mv/make_mv05.py [dry] -> lift/out/mv05.json + mv05_mix.wav (เพลงร้อง song_mv05_A + บอสพูดตอนจบ)"""
import hashlib, importlib.util, json, os, subprocess, sys, time, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv05.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
FPS, SR, END, PH = 30, 48000, M.END, .102; DRY = "dry" in sys.argv; fr = lambda t: round(t * FPS) / FPS; n = int(END * SR)
dec = lambda f, a="": np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f] + (["-af", a] if a else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
env = np.concatenate([np.load("studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv05_A_env.npy"), np.zeros(300)])
CA = "studio/mv/audio/vo05"; os.makedirs(CA, exist_ok=True); PX = os.environ.get("HTTPS_PROXY"); path = lambda q: "%s/%s.mp3" % (CA, hashlib.md5(repr(q[2:6]).encode()).hexdigest()[:12])
def tts(q):
    f = path(q)
    for _ in range(12):
        if os.path.exists(f): return
        try:
            subprocess.run([sys.executable, "-m", "edge_tts"] + (["--proxy", PX] if PX else []) + ["--voice", q[3], "--pitch=%+dHz" % q[4], "--rate=%+d%%" % q[5], "--text", q[2], "--write-media", f + ".part"], check=True, capture_output=True, timeout=10)
            if os.path.getsize(f + ".part") > 1000: os.replace(f + ".part", f)
        except Exception: time.sleep(1)
    if q[1] != "*": raise SystemExit("พูดไม่ได้: " + q[2])
if not DRY:
    with ThreadPoolExecutor(4) as ex: list(ex.map(tts, M.VO))
    vo = np.zeros((n, 2), np.float32); env[int(131 * FPS):] = 0
    for i, q in enumerate(M.VO):
        if not os.path.exists(path(q)): continue
        y = dec(path(q), "silenceremove=start_periods=1:start_threshold=-45dB,highpass=f=90"); y = y / (np.abs(y).max() + 1e-6) * .62 * q[6]; j = int((q[0] + (i % 6) * .02 * (q[1] == "*")) * SR); m = min(len(y), n - j); vo[j:j + m] += y[:m]
        for f in range(int(q[0] * FPS), min(len(env), int((q[0] + len(y) / SR) * FPS) + 1)): s = y[max(0, int((f / FPS - q[0]) * SR)):][:1600]; env[f] = max(env[f], float(np.sqrt((s ** 2).mean())) / .2 if len(s) else 0)
at = [fr(s["at"]) for s in M.SHOTS] + [fr(END)]; assert all(b > a + .6 for a, b in zip(at, at[1:])), [a for a, b in zip(at, at[1:]) if b <= a + .6]; out = []
for i, s in enumerate(M.SHOTS):
    a, b, v = at[i], at[i + 1], s["v"]; D = round(b - a, 4)
    v["lyr"] = [[max(0, q[0] - a), min(D, q[1] - a), q[2], q[4] - a, q[3] - a] for q in M.LY + M.SUBS if q[1] > a + .12 and q[0] < b - .12]
    o = dict(name="s%d" % i, start=a, D=D, v=v)
    if a >= 131.9 and "BOSS" in v["ch"]: v["ch"]["BOSS"]["sing"] = 1
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(a * FPS); o["env"] = [round(float(q), 2) for q in env[f0:f0 + round(D * FPS) + 1]]
    out.append(o)
json.dump(dict(total=END, bar0=0, ph=PH, shots=out), open("lift/out/mv05%s.json" % ("d" if DRY else ""), "w"), ensure_ascii=False); print("%.1f วิ %d ช็อต" % (END, len(out)), "ใกล้จุดแบ่ง", [o["start"] for o in out if min(abs(o["start"] - END * q / 4) for q in (1, 2, 3)) < 1])
if DRY: raise SystemExit
x = dec("studio/mv/audio/song_mv05_A.mp3")[:n]; x = np.vstack([x, np.zeros((n - len(x), 2), np.float32)]); tt = np.arange(n) / SR
g = np.interp(tt, [0, 131.6, 132, 134.0, 134.2, 136.9, END], [1, 1, .3, .3, .6, .6, 0]); mix = x * (g * .7)[:, None].astype(np.float32) + vo * 1.0
w = wave.open("lift/out/_mv05.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv05.wav", "-af", "loudnorm=I=-14.4:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/mv05_mix.wav"], check=True); os.remove("lift/out/_mv05.wav"); print("เสียงเสร็จ")
