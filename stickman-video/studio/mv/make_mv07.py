"""ไทม์ไลน์ + เสียง MV07: python3 studio/mv/make_mv07.py [dry] -> lift/out/mv07[d].json + mv07_mix.wav · เพลงเต็มไม่ตัด (studio/mv/audio/song_mv07.mp3)"""
import importlib.util, json, os, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT)
sp = importlib.util.spec_from_file_location("mv", "episodes/mv07.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
FPS, END, BT, DRY = 30, M.END, 60 / M.BPM, "dry" in sys.argv; fr = lambda t: round(t * FPS) / FPS; snap = lambda t: 0 if t < .2 else fr(M.PH + round((t - M.PH) / BT) * BT)
env = np.concatenate([np.load("studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/mv07_dance_env.npy"), np.zeros(300)])
L = [(en, th, [float(q) for q in w.split()], e) for en, th, w, e in M.LY]
for en, th, w, e in L: assert len(en.split(" ")) == len(w) and w == sorted(w) and e > w[-1], (en, len(en.split(" ")), len(w))
assert all(a[3] <= b[2][0] + .05 for a, b in zip(L, L[1:])), [(a[0], b[0]) for a, b in zip(L, L[1:]) if a[3] > b[2][0] + .05]
mask = np.zeros(len(env)); [mask.__setitem__(slice(int((w[0] - .1) * FPS), int((e + .1) * FPS)), 1) for _, _, w, e in L]; env = env * mask
at = [snap(s["at"]) for s in M.SHOTS] + [END]; assert all(b > a + .8 for a, b in zip(at, at[1:])), [(a, b) for a, b in zip(at, at[1:]) if b <= a + .8]; out = []; gap = 0
for i, s in enumerate(M.SHOTS):
    a, b, v = at[i], at[i + 1], s["v"]; D = round(b - a, 4); v["lyr2"] = []
    for j, (en, th, w, e) in enumerate(L):
        t0 = w[0] - .12; t1 = min(e + .35, L[j + 1][2][0] - .13 if j + 1 < len(L) else 999)
        if t1 > a + .1 and t0 < b - .1: v["lyr2"].append([round(max(0, t0 - a) if t0 >= a - .02 else -1, 3), round(t1 - a if t1 <= b else D + 1, 3), en, th, [round(q - a, 3) for q in w], round(e - a, 3)])
    if v.get("cams"): v["cams"] = [[round(snap(c[0] + s["at"]) - a, 3), c[1]] for c in v["cams"] if c[0] < D - .6]
    o = dict(name="s%d" % i, start=a, D=D, v=v)
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(a * FPS); o["env"] = [round(float(q), 2) for q in env[f0:f0 + round(D * FPS) + 1]]
    out.append(o)
json.dump(dict(total=END, bar0=0, ph=M.PH, bt=BT, shots=out), open("lift/out/mv07%s.json" % ("d" if DRY else ""), "w"), ensure_ascii=False)
print("%.1f วิ %d ช็อต ฉาก %d แบบ" % (END, len(out), len({s["v"]["set"] for s in M.SHOTS})), "แบ่ง 4:", [min((o["start"] for o in out), key=lambda x: abs(x - END * q / 4)) for q in (1, 2, 3)]); print([round(q, 2) for q in at])
if not DRY: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "studio/mv/audio/song_mv07.mp3", "-t", str(END), "-af", "loudnorm=I=-14.4:TP=-1.5:LRA=11,afade=t=out:st=%.2f:d=0.6" % (END - .6), "-ar", "48000", "-ac", "2", "lift/out/mv07_mix.wav"], check=True); print("เสียงเสร็จ")
