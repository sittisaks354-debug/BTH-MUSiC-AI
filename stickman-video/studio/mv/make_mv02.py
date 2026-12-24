"""ไทม์ไลน์ + เสียง MV02: python3 studio/mv/make_mv02.py -> lift/out/mv02.json + mv02_mix.wav (เพลงแบบ B ตัดดนตรี 6-14 วิ)"""
import importlib.util, json, os, subprocess, wave
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv02.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
FPS, SR, C0, C1 = 30, 48000, 6.0, 14.0; cv = lambda t: t if t <= C0 else t - (C1 - C0); fr = lambda t: round(cv(t) * FPS) / FPS
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "studio/mv/audio/song_mv02_B.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, 2); env = np.load("studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv02_B_env.npy")
at = [s["at"] for s in M.SHOTS] + [M.END]; assert all(b > a + .8 for a, b in zip(at, at[1:])); out = []; pops = []
for i, s in enumerate(M.SHOTS):
    a, b, v = fr(at[i]), fr(at[i + 1]), s["v"]; D = b - a
    if s["lyr"]: e = min(cv(s["until"]) - a, D); v["lyr"] = [[0, D if D - e < .9 else e + .3, s["lyr"], e]]
    o = dict(name="s%d" % i, start=a, D=D, v=v)
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(at[i] * FPS); o["env"] = [round(float(q), 2) for q in env[f0:f0 + round(D * FPS)]]
    pops += [(a + it["t"], it["k"]) for it in v["items"] if it.get("t", 0) > .1 and it["k"] in ("bubble", "bear", "heart", "label")]; out.append(o)
total = fr(M.END); json.dump(dict(total=total, bar0=0, shots=out), open("lift/out/mv02.json", "w"), ensure_ascii=False)
f = int(.03 * SR); a, b = int(C0 * SR), int(C1 * SR); k = np.linspace(0, 1, f)[:, None]
mix = np.concatenate([x[:a], x[a:a + f] * (1 - k) + x[b:b + f] * k, x[b + f:]])[:int(total * SR)].copy() * .7
def tone(fs, d, g, dec): t = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * q * t) for q in fs) / len(fs) * np.exp(-t * dec) * np.minimum(1, t * 300) * g
def add(t, s): j = int(t * SR); m = min(len(s), len(mix) - j); mix[j:j + m] += s[:m, None].astype(np.float32)
for t, kind in pops: add(t, tone([880, 1320], .16, .07, 28))                    # เสียงข้อความเด้งเบาๆ
last = [o for o in out if any(it.get("text") == "พรุ่งนี้เข้าพบด้วย" and it.get("t") for it in o["v"]["items"])][0]["start"]
add(last, tone([1046, 1568], .5, .3, 7)); t = np.arange(int(.6 * SR)) / SR; add(last + .27, np.sin(2 * np.pi * (48 + 60 * np.exp(-t * 20)) * t) * np.exp(-t * 6) * .55)
n = int(1.6 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]
w = wave.open("lift/out/_mv02.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_mv02.wav", "-af", "loudnorm=I=-14.6:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/mv02_mix.wav"], check=True); os.remove("lift/out/_mv02.wav")
print("%.2f วิ %d ช็อต" % (total, len(out)))
