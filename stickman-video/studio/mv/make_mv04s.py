"""ไทม์ไลน์ + เสียง MV04 เพลงร้อง: python3 studio/mv/make_mv04s.py [dry] -> lift/out/mv04s.json + mv04s_mix.wav (ตัดดนตรีเปล่า 9.49-13.49 = 2 ห้อง)"""
import importlib.util, json, os, random, subprocess, sys, wave
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv04s.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
FPS, SR, C0, C1, PH = 30, 48000, 9.49, 13.49, .085; cv = lambda t: t if t <= C0 else max(C0, t - (C1 - C0)); fr = lambda t: round(cv(t) * FPS) / FPS
env = np.load("studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv04_B_env.npy"); env = np.concatenate([env[:round(C0 * FPS)], env[round(C1 * FPS):], np.zeros(300)])
rnd = random.Random(11); COL = ["#ff4f6a", "#ffd23f", "#4fd0ff", "#8dff7a", "#ff7ad9", "#b48aff", "#ffa04a"]; FW = []
def fw(t, big=0): FW.append([round(t, 3), round(rnd.uniform(-9, 9), 2), round(rnd.uniform(15, 24), 2), -21, COL[len(FW) % 7], round(rnd.uniform(5.5, 7.5) + big * 2.5, 2)])
for t in (7.085, 8.085, 9.085, 9.585, 10.085): fw(t)
t = cv(116.085)
while t < cv(134): fw(t, round((t - PH) * 2) % 8 == 0); t += .5
at = [fr(s["at"]) for s in M.SHOTS] + [fr(M.END)]; assert all(b > a + .6 for a, b in zip(at, at[1:])), [a for a, b in zip(at, at[1:]) if b <= a + .6]; out = []; TOT = at[-1]
for i, s in enumerate(M.SHOTS):
    a, b, v = at[i], at[i + 1], s["v"]; D = round(b - a, 4); v["cams"] = [c for c in v.get("cams", []) if c[0] < D - .5]
    v["lyr"] = [[max(0, cv(q[0]) - a), min(D, cv(q[1]) - a), q[2], cv(q[4]) - a, cv(q[3]) - a] for q in M.LY if cv(q[1]) > a + .05 and cv(q[0]) < b - .05]
    if v.pop("fwk", 0): v["fw"] = [[round(q[0] - a, 3)] + q[1:] for q in FW if a - 2.6 < q[0] < b + .8 and (q[0] < 50) == (a < 50)]
    o = dict(name="s%d" % i, start=a, D=D, v=v)
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(a * FPS); o["env"] = [round(float(q), 2) for q in env[f0:f0 + round(D * FPS) + 1]]
    out.append(o)
json.dump(dict(total=TOT, bar0=0, ph=PH, shots=out), open("lift/out/mv04s.json", "w"), ensure_ascii=False); print("%.2f วิ %d ช็อต" % (TOT, len(out)), "ใกล้จุดแบ่ง", [o["start"] for o in out if min(abs(o["start"] - TOT * q / 4) for q in (1, 2, 3)) < 1])
if "dry" in sys.argv: raise SystemExit
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "studio/mv/audio/song_mv04_B.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
f = int(.04 * SR); a, b = int(C0 * SR), int(C1 * SR); k = np.linspace(0, 1, f)[:, None]; mix = np.concatenate([x[:a], x[a:a + f] * np.sqrt(1 - k) + x[b:b + f] * np.sqrt(k), x[b + f:]])[:int(TOT * SR)].copy() * .7
n = int(TOT * SR); mix = np.vstack([mix, np.zeros((n - len(mix), 2), np.float32)]); NS = np.random.default_rng(3); T = lambda d: np.arange(int(d * SR)) / SR
def lp(x, fc): X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (q / fc) ** 2), len(x))
def add(t, s, g=1): j = int(t * SR); m = min(len(s), n - j); mix[j:j + m] += (s[:m, None] * g).astype(np.float32)
def boom(): t = T(1.8); z = NS.standard_normal(len(t)); return lp(z, 170) * np.exp(-t * 3.4) * 6 + (lp(z, 8000) - lp(z, 2500)) * np.exp(-t * 2.4) * (NS.random(len(t)) > .996) * 22 * np.clip((t - .35) * 4, 0, 1)
[add(q[0] + .05, boom(), .13 if i % 2 == 0 else .07) for i, q in enumerate(FW)]                          # พลุเบาๆ ใต้เพลง
t = T(.6); add(cv(75.95), np.sin(2 * np.pi * (52 * t + 4 * (1 - np.exp(-t * 14)))) * np.exp(-t * 7) * .45)   # ไฟดับ
z = NS.standard_normal(int(4.4 * SR)); t = T(4.4); rain = (lp(z, 7000) - lp(z, 900)) * np.clip(t * 3, 0, 1) * np.clip((4.4 - t) * 3, 0, 1); add(cv(18.55), rain, .035)
r = int(1.5 * SR); mix[-r:] *= np.linspace(1, 0, r)[:, None]
w = wave.open("lift/out/_mv04s.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv04s.wav", "-af", "loudnorm=I=-14.6:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/mv04s_mix.wav"], check=True); os.remove("lift/out/_mv04s.wav"); print("เสียงเสร็จ")
