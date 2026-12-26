"""ไทม์ไลน์ + เสียง ของ MV ที่ใช้เพลงหามา (CC BY): python3 studio/mv/make_found.py mv08|mv09 [dry]
episodes/<ชื่อ>.py เขียนเวลาเป็นวินาทีของเพลงต้นฉบับ · KEEP = ช่วงบีตที่เก็บไว้ [(บีตเริ่ม, บีตจบ),..] (ตัดเฉพาะท่อนดนตรี เชื่อมบนจังหวะ) · ท่าเต้น/คัตตามบีตจริงใน BEAT_ANALYSIS/<ชื่อ>_beats.json"""
import importlib.util, json, os, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); N = sys.argv[1]; DRY = "dry" in sys.argv; FPS, SR, XF = 30, 48000, .03
sp = importlib.util.spec_from_file_location("mv", "episodes/%s.py" % N); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); BA = "studio/ROBLOX_MUSICVERSE_STUDIO/01_MUSIC/BEAT_ANALYSIS/" + N
B = json.load(open(BA + "_beats.json")); KEEP = [(B[a], B[b] if b < len(B) else M.TAIL) for a, b in M.KEEP]; KEEP[-1] = (KEEP[-1][0], M.TAIL)
def cut(t):
    o = 0
    for a, b in KEEP:
        if t < b - 1e-4 or b == M.TAIL: return o + max(0, t - a)
        o += b - a
END = round(sum(b - a for a, b in KEEP), 3); beats = [round(cut(q), 3) for a, b in KEEP for q in B if a - 1e-3 <= q < b - 1e-3]; fr = lambda t: round(t * FPS) / FPS; near = lambda t: min(beats, key=lambda q: abs(q - t))
snap = lambda t: 0 if t < .2 else fr(near(t) if abs(near(t) - t) < .4 else t)
E0 = np.load(BA + "_env.npy"); L = [(en, th, [cut(float(q)) for q in w.split()], cut(e)) for en, th, w, e in getattr(M, "LY", [])]; LT = [(t, cut(a), cut(e)) for t, a, e in getattr(M, "LYT", [])]   # LYT = เพลงร้องไทย (คำ, เริ่ม, จบ)
for en, th, w, e in L: assert len(en.split(" ")) == len(w) and w == sorted(w) and e > w[-1], (en, len(en.split(" ")), len(w), w, e)
assert all(a[3] <= b[2][0] + .06 for a, b in zip(L, L[1:])), [(a[0], b[0]) for a, b in zip(L, L[1:]) if a[3] > b[2][0] + .06]
env = np.zeros(int(END * FPS) + 400); o = 0
for a, b in KEEP: n = int((b - a) * FPS) + 1; s = E0[int(a * FPS):int(a * FPS) + n]; env[int(o * FPS):int(o * FPS) + len(s)] = s; o += b - a
mask = np.zeros(len(env)); [mask.__setitem__(slice(int(max(0, w[0] - .1) * FPS), int((e + .1) * FPS)), 1) for w, e in [(q[2], q[3]) for q in L] + [([q[1]], q[2]) for q in LT]]; env *= mask
src = [s["at"] for s in M.SHOTS]; assert src == sorted(src); at = [snap(cut(q)) for q in src] + [END]; bad = [(src[i], round(at[i], 2)) for i in range(len(src)) if at[i + 1] < at[i] + .5]; assert not bad, bad; out = []
for i, s in enumerate(M.SHOTS):
    a, b, v = at[i], at[i + 1], s["v"]; D = round(b - a, 4); v["lyr2"] = []; v["lyr"] = [[max(0, t0 - .1 - a), min(D, max(e, t0 + .6) + .15 - a if j + 1 == len(LT) or LT[j + 1][1] > e + .3 else LT[j + 1][1] - .11 - a), t, e - a, t0 - a] for j, (t, t0, e) in enumerate(LT) if e > a + .12 and t0 < b - .12]
    for j, (en, th, w, e) in enumerate(L):
        t0 = w[0] - .12; t1 = min(e + .35, L[j + 1][2][0] - .13 if j + 1 < len(L) else 999)
        if t1 > a + .1 and t0 < b - .1: v["lyr2"].append([round(max(0, t0 - a) if t0 >= a - .02 else -1, 3), round(t1 - a if t1 <= b else D + 1, 3), en, th, [round(q - a, 3) for q in w], round(e - a, 3)])
    if v.get("cams"): v["cams"] = [[round(snap(cut(c[0] + s["at"])) - a, 3), c[1]] for c in v["cams"]]; v["cams"] = [c for c in v["cams"] if .5 < c[0] < D - .5]
    q = dict(name="s%d" % i, start=a, D=D, v=v)
    if any(c.get("sing") for c in v["ch"].values()): f0 = round(a * FPS); q["env"] = [round(float(z), 2) for z in env[f0:f0 + round(D * FPS) + 1]]
    out.append(q)
json.dump(dict(total=END, bar0=0, ph=beats[0], bt=round(float(np.median(np.diff(beats))), 4), beats=beats, shots=out), open("lift/out/%s%s.json" % (N, "d" if DRY else ""), "w"), ensure_ascii=False)
print(N, END, "วิ", len(out), "ช็อต", len({s["v"]["set"] for s in M.SHOTS}), "ฉาก · แบ่ง 4:", [min((o["start"] for o in out), key=lambda x: abs(x - END * q / 4)) for q in (1, 2, 3)]); print([(src[i], round(at[i], 2)) for i in range(len(src))])
if not DRY:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "studio/mv/audio/song_%s.mp3" % getattr(M, "SONG", N), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2); n = int(XF * SR); r = np.linspace(0, np.pi / 2, n)[:, None]; y = None
    for a, b in KEEP:
        p = x[max(0, int(a * SR) - n):int(b * SR)].copy()
        if y is None: p = p[n:]; p[:n] *= np.sin(r); y = p
        else: y[-n:] = y[-n:] * np.cos(r) + p[:n] * np.sin(r); y = np.concatenate([y, p[n:]])
    y[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-af", "loudnorm=I=-14.4:TP=-1.5:LRA=11", "-ar", "48000", "lift/out/%s_mix.wav" % N], input=y.astype(np.float32).tobytes(), check=True); print("เสียงเสร็จ %.2f" % (len(y) / SR))
