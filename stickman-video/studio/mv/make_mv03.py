"""ไทม์ไลน์ + เสียง MV03: python3 studio/mv/make_mv03.py [mv03v2] -> lift/out/mv03.json + mv03_mix.wav (เพลงแบบ B ตัดดนตรี 8.31-14.31 = 3 ห้อง)"""
import importlib.util, json, os, subprocess, sys, wave
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/%s.py" % (sys.argv[1] if len(sys.argv) > 1 else "mv03")); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
NAME = getattr(M, "NAME", "mv03"); FPS, SR, C0, C1, PH = 30, 48000, 8.309, 14.309, .309; cv = lambda t: t if t <= C0 else max(C0, t - (C1 - C0)); fr = lambda t: round(cv(t) * FPS) / FPS
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "studio/mv/audio/song_mv03_B.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, 2); env = np.load("studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv03_B_env.npy")
at = [s["at"] for s in M.SHOTS] + [M.END]; assert all(b > a + .8 for a, b in zip(at, at[1:])), [a for a, b in zip(at, at[1:]) if b <= a + .8]; out = []; pops = []; hits = []
for i, s in enumerate(M.SHOTS):
    a, b, v = fr(at[i]), fr(at[i + 1]), s["v"]; D = b - a
    if s["lyr"]: q0, q1 = s["voice"]; v["lyr"] = [[0, D, s["lyr"], min(q1 - at[i], D), max(0, q0 - at[i])]]
    o = dict(name="s%d" % i, start=a, D=D, v=v)
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(at[i] * FPS); o["env"] = [round(float(q), 2) for q in env[f0:f0 + round(D * FPS)]]
    pops += [(a + it["t"], it["k"]) for it in v["items"] if it.get("t", 0) > .03 and it["k"] != "label"]; hits += [a + v["stop"]] if "stop" in v else []; hits += [a + v["st"]] if v.get("shake", 0) >= .3 else []; out.append(o)
total = fr(M.END); json.dump(dict(total=total, bar0=0, ph=PH, shots=out), open("lift/out/%s.json" % NAME, "w"), ensure_ascii=False)
f = int(.03 * SR); a, b = int(C0 * SR), int(C1 * SR); k = np.linspace(0, 1, f)[:, None]
mix = np.concatenate([x[:a], x[a:a + f] * (1 - k) + x[b:b + f] * k, x[b + f:]])[:int(total * SR)].copy() * .7; mix = np.vstack([mix, np.zeros((max(0, int(total * SR) - len(mix)), 2), np.float32)])
def tone(fs, d, g, dec): t = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * q * t) for q in fs) / len(fs) * np.exp(-t * dec) * np.minimum(1, t * 300) * g
def add(t, s): j = int(t * SR); m = min(len(s), len(mix) - j); mix[j:j + m] += s[:m, None].astype(np.float32)
for t, kind in pops: add(t, tone([1976, 2637] if kind in ("coin", "tag") else [740, 1110], .35 if kind in ("coin", "tag") else .14, .13 if kind in ("coin", "tag") else .06, 9 if kind in ("coin", "tag") else 28))   # เหรียญ = กริ๊ง · ของอื่น = ป๊อปเบา
t = np.arange(int(.5 * SR)) / SR; thud = np.sin(2 * np.pi * (48 * t + 3 * (1 - np.exp(-t * 20)))) * np.exp(-t * 7) * .4
for h in hits: add(h, thud)
n = int(1.6 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]
w = wave.open("lift/out/_mv03.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv03.wav", "-af", "loudnorm=I=-14.6:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/%s_mix.wav" % NAME], check=True); os.remove("lift/out/_mv03.wav")
print("%.2f วิ %d ช็อต" % (total, len(out)), "cuts", [o["start"] for o in out if min(abs(o["start"] - total * q / 4) for q in (1, 2, 3)) < 1.6])
