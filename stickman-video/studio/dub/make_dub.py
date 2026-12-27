"""คลิปพากย์ 3D: python3 studio/dub/make_dub.py dub01 [dry] -> lift/out/dub01.json + dub01_mix.wav (เสียงพูด edge-tts + เสียงประกอบ + ดนตรีสังเคราะห์เองทั้งหมด) · เรนเดอร์ PAGE=story_dub render_chunks.py dub01"""
import copy, hashlib, importlib.util, json, os, re, subprocess, sys, time, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); sys.path.insert(0, "studio/dub"); N = sys.argv[1]; FPS, SR = 30, 48000; NS = np.random.default_rng(5)
sp = importlib.util.spec_from_file_location("ep", "episodes/%s.py" % N); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
m_, f_ = "th-TH-NiwatNeural", "th-TH-PremwadeeNeural"
VC = dict(WORK=(m_, 14, -2), BOSS=(m_, -14, -6), GUARD=(m_, -26, -12), RIDER=(m_, 2, 2), PLOY=(f_, 6, -2), MINT=(f_, 36, 0), AUNT=(f_, -14, -6), GRAN=(f_, -26, -14), BARI=(f_, 18, -4)); VC.update(getattr(M, "VOICE", {}))
COL = dict(WORK="#ffffff", BOSS="#ffb35a", GUARD="#9fd4ff", RIDER="#a8ff9a", PLOY="#ff9ad0", MINT="#c9a8ff", AUNT="#ffe27a", GRAN="#ffd0b0", BARI="#8ff0e0", ALL="#ffe600")
CR = [(m_, 14, 10), (f_, 10, 10), (m_, -20, 8), (f_, 34, 12)]; CA = "studio/dub/vo"; PX = os.environ.get("HTTPS_PROXY")
def dec(f, a="anull"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", a, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32)
path = lambda q: "%s/%s.mp3" % (CA, hashlib.md5(repr(q).encode()).hexdigest()[:12])
async def fetch(qs):   # ยิงพร้อมกันในโปรเซสเดียว ตัวไหนค้างเกิน 6 วิ ยิงใหม่
    import asyncio, edge_tts
    sem = asyncio.Semaphore(8)
    async def g(q):
        t, v, p, r = q; f = path(q)
        async with sem:
            for n in range(25):
                try: await asyncio.wait_for(edge_tts.Communicate(t, v, pitch="%+dHz" % p, rate="%+d%%" % r, proxy=PX).save(f + ".part"), 6)
                except Exception: await asyncio.sleep(.5); continue
                if os.path.getsize(f + ".part") > 1000: os.replace(f + ".part", f); return
        raise SystemExit("พูดไม่ได้: " + t)
    await asyncio.gather(*map(g, qs))
def tts(q): y = dec(path(q), "silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,highpass=f=85,acompressor=threshold=-20dB:ratio=3:attack=4:release=80"); return q, y / (np.abs(y).max() + 1e-6) * .7
def key(w, t, o): return [(t.replace("|", " "), v, p + o.get("p", 0), r + o.get("r", 0)) for v, p, r in (CR if w == "ALL" else [VC[w]])]
Q = {k for s in M.SHOTS for w, t, o in s["L"] for k in key(w, t, o)}
import asyncio; asyncio.run(fetch([q for q in Q if not os.path.exists(path(q))]))
with ThreadPoolExecutor(4) as ex: VO = dict(ex.map(tts, Q))
# ---------- เวลา ----------
T = 0; out = []; SAY = []; FX = []; MUS = []; f3 = lambda x: round(round(x * FPS) / FPS, 4)
for i, s in enumerate(M.SHOTS):
    u = s["pre"]; ts = []
    for w, t, o in s["L"]:
        u += (o.get("gap", .2) + .18 if ts else 0); d = max(len(VO[k]) for k in key(w, t, o)) / SR; ts.append((u, u + d)); u += d
    D = f3(max(s["d"] or 0, u + s["post"] + getattr(M, "PACE", 0) if ts else s["d"])); a = T; T = f3(T + D)
    def tm(x):
        if isinstance(x, str):
            q = re.fullmatch(r"([LE])(\d+)([+-][\d.]+)?", x); return round(ts[int(q[2])][q[1] == "E"] + float(q[3] or 0), 3) if q else x
        if isinstance(x, dict): return {k: tm(q) for k, q in x.items()}
        return [tm(q) for q in x] if isinstance(x, (list, tuple)) else x
    v = tm(copy.deepcopy(s["v"])); v["lyrold"] = 1; v["lyr"] = []; envs = {}
    for (w, t, o), (b, e) in zip(s["L"], ts):
        P = o.get("sub", t).split("|"); n = sum(map(len, P)); c = 0
        for j, p in enumerate(P): t0 = b + (e - b) * c / n; c += len(p); t1 = b + (e - b) * c / n; v["lyr"].append([round(max(0, t0 - .05), 3), round(min(D, t1 + (.18 if j + 1 == len(P) else -.05)), 3), p.strip(), 1e6, 0, COL[w], o.get("z", 114)])
        for z, k in enumerate(key(w, t, o)): SAY.append((a + b + z * .02, VO[k], o.get("v", 1) * (.6 if w == "ALL" else 1), o.get("pan", 0), o.get("fx")))
        who = list(v["ch"]) if w == "ALL" else [w]; y = VO[key(w, t, o)[0]]; rms = [float(np.sqrt((y[g:g + 1600] ** 2).mean())) / .16 for g in range(0, len(y), 1600)]
        for g in who:
            ev = envs.setdefault(g, [0] * (round(D * FPS) + 1)); f0 = round(b * FPS)
            for h, r in enumerate(rms):
                if f0 + h < len(ev): ev[f0 + h] = round(min(1.5, r), 2)
    ls = v["lyr"]; [p.__setitem__(1, min(p[1], q[0])) for p, q in zip(ls, ls[1:])]
    FX += [(a + tm(q[1]), q[0], q[2] if len(q) > 2 else 1) for q in s["fx"]]; s["mus"] is not None and MUS.append((a, s["mus"])); out.append(dict(name="s%d" % i, start=a, D=D, v=v, envs=envs))
END = T; BT = 60 / getattr(M, "BPM", 108); json.dump(dict(total=END, bar0=0, ph=0, bt=round(BT, 4), shots=out), open("lift/out/%s.json" % N, "w"), ensure_ascii=False)
print("%s %.1f วิ %d ช็อต พูด %d ประโยค ฉาก %s" % (N, END, len(out), len(SAY), sorted({s["v"]["set"] for s in M.SHOTS})))
for i, o in enumerate(out): print(i, o["start"], o["D"], M.SHOTS[i]["v"]["set"], " / ".join(q[2] for q in o["v"]["lyr"])[:90])
long_ = [(i, o["D"]) for i, o in enumerate(out) if o["D"] > 5.5 and not o["v"].get("cams")]; print("ช็อตยาว >5.5:", long_)
if "dry" in sys.argv: raise SystemExit
# ---------- เสียงประกอบ (สังเคราะห์) ----------
n = int(END * SR); tt = lambda d: np.arange(int(d * SR)) / SR; TAU = 2 * np.pi
def lp(x, fc): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (f / fc) ** 2), len(x))
def bp(x, lo, hi): return lp(x, hi) - lp(x, lo)
def nz(d): return NS.standard_normal(int(d * SR))
def tone(f, d, k=6, h=(1, .4, .2)): t = tt(d); return sum(a * np.sin(TAU * f * (j + 1) * t) for j, a in enumerate(h)) * np.exp(-t * k) * np.minimum(1, t * 300)
def pluck(f, d=.9, br=.5):
    L = max(2, int(SR / f)); b = lp(NS.uniform(-1, 1, L * 2), 2600 + 3000 * br)[:L]; o_ = np.zeros(int(d * SR)); c = b.copy(); k = 0
    while k < len(o_): m = min(L, len(o_) - k); o_[k:k + m] = c[:m]; c = .5 * (c + np.roll(c, 1)) * .992; k += L
    return o_ * np.exp(-tt(d)[:len(o_)] * 3.2) * np.minimum(1, (d - tt(d)) * 20)
def seq(*p):
    e = max(a + len(s) / SR for a, s, g in p); y = np.zeros(int(e * SR) + 2)
    for a, s, g in p: j = int(a * SR); y[j:j + len(s)] += s * g
    return y
def SND(k):
    if k == "boom": t = tt(1.6); return (np.sin(TAU * (50 * t + 3 * (1 - np.exp(-t * 14)))) * np.exp(-t * 3.4) + lp(nz(1.6), 300) * np.exp(-t * 6) * 2.5) * .7
    if k == "dun": return seq((0, sum(tone(f, 1.3, 2.4, (1, .6, .45, .3, .2)) for f in (110, 131, 155.6)), .16), (0, SND("boom"), .6))
    if k == "dundun": return seq((0, SND("dun"), .7), (.28, SND("dun"), .7), (.62, SND("dun"), 1.1))
    if k == "pop": t = tt(.12); return np.sin(TAU * (380 * t + 2600 * t * t)) * np.exp(-t * 26) * .5
    if k == "whoosh": t = tt(.42); return bp(nz(.42), 400, 3500) * np.sin(np.pi * t / .42) ** 2 * .9
    if k == "ding": return tone(1318, 1.1, 5) * .28 + 0
    if k == "bell": return seq((0, tone(1046, .9, 6), .25), (.16, tone(1318, 1.2, 5), .25))
    if k == "buzz": t = tt(.6); return np.sign(np.sin(TAU * 118 * t)) * .14 * np.minimum(1, (.6 - t) * 20)
    if k == "scratch": t = tt(.45); return bp(nz(.45), 700, 5000) * np.abs(np.sin(TAU * (3 * t + 9 * t * t))) * np.exp(-t * 3) * 1.1
    if k == "crash": t = tt(1.0); return bp(nz(1.0), 1500, 9000) * np.exp(-t * 5) * .9 + SND("boom")[:SR] * .5
    if k == "shut": return seq((0, bp(nz(.05), 1500, 9000) * np.exp(-tt(.05) * 60), 1), (.09, bp(nz(.05), 1500, 9000) * np.exp(-tt(.05) * 60), 1))
    if k == "tick": return seq(*[(j * .5, tone(1800 if j % 2 else 1400, .06, 60), .22) for j in range(4)])
    if k == "tick3": return seq(*[(j * .9, tone((880, 988, 1175)[j], .3, 11), .34) for j in range(3)] + [(j * .45, tone(1700, .05, 70), .16) for j in range(6)])
    if k == "munch": return seq(*[(j * .24, bp(nz(.13), 500, 3200) * np.exp(-tt(.13) * 24), .8) for j in range(4)])
    if k == "ring": return seq(*[(a + j * .07, tone(1200 if j % 2 else 960, .08, 8), .2) for a in (0, .75) for j in range(7)])
    if k == "drum": return seq(*[(j * .055, bp(nz(.09), 160, 2500) * np.exp(-tt(.09) * 34), .18 + .02 * j) for j in range(24)])
    if k == "cheer": t = tt(2.4); x = nz(2.4); return sum(bp(x, f * .8, f * 1.25) * (1 + .5 * np.sin(TAU * (2 + q) * t + q)) for q, f in enumerate((500, 900, 1500, 2400))) * np.minimum(1, t * 6) * np.exp(-np.maximum(0, t - .9) * 2) * .5
    if k == "womp": return seq(*[(a, sum(np.sin(TAU * f * h * tt(d) + 1.2 * np.sin(TAU * 5.5 * tt(d))) / h for h in range(1, 7)) * np.minimum(1, tt(d) * 30) * np.minimum(1, (d - tt(d)) * 14), .1) for a, f, d in ((0, 233, .3), (.33, 220, .3), (.66, 208, .3), (.99, 196, .85))])
    if k == "wind": t = tt(3); return bp(nz(3), 200, 900) * (.6 + .4 * np.sin(TAU * .5 * t)) * np.sin(np.pi * t / 3) * .5
    if k == "thunder": t = tt(2.6); return lp(nz(2.6), 130) * np.exp(-t * 1.6) * 6 * (1 + .6 * np.sin(TAU * 7 * t))
    if k == "knock": return seq(*[(j * .22, (lp(nz(.15), 420) * 6 + tone(140, .15, 30)) * np.exp(-tt(.15) * 34), .8) for j in range(3)])
    if k == "snore": t = tt(1.5); return bp(nz(1.5), 90, 700) * np.sin(np.pi * t / 1.5) ** 2 * (1 + np.sign(np.sin(TAU * 26 * t))) * .55
    raise SystemExit("ไม่มีเสียง " + k)
def place(buf, t, s, g=1, pan=0): j = int(t * SR); m = min(len(s), n - j); m > 0 and j >= 0 and buf.__setitem__(slice(j, j + m), buf[j:j + m] + (s[:m, None] * g * np.array([1 - max(0, pan), 1 + min(0, pan)])).astype(np.float32))
fx = np.zeros((n, 2), np.float32); [place(fx, t, SND(k), g) for t, k, g in FX]
for a, b in zip(M.SHOTS, out): b["v"].get("tr") and place(fx, b["start"] - .16, SND("whoosh"), .35)
# ---------- ดนตรี ----------
mt = lambda k: 440 * 2 ** ((k - 69) / 12); PLK = {}
def pk(k, d=.9, br=.5):
    if (k, d, br) not in PLK: PLK[k, d, br] = pluck(mt(k), d, br)
    return PLK[k, d, br]
STY = dict(   # คอร์ดต่อห้อง (เบส, โน้ตคอร์ด), แพตเทิร์นทำนอง (จังหวะ, ขั้นคอร์ด)
    sneak=dict(ch=[(45, (0, 3, 7)), (45, (0, 3, 7)), (41, (0, 4, 7)), (40, (0, 4, 7))], bs=(0, 1, 2, 3), wk=(0, 7, 12, 7), mel=((.5, 0), (1, 1), (1.5, 2), (2.5, 1), (3, 0)), snap=1, g=.75),
    funny=dict(ch=[(48, (0, 4, 7)), (45, (0, 3, 7)), (41, (0, 4, 7)), (43, (0, 4, 7))], bs=(0, 1, 2, 3), wk=(0, 12, 7, 12), mel=((0, 2), (.5, 1), (1.5, 0), (2, 1), (2.5, 2), (3.5, 1)), snap=1, g=.7),
    tense=dict(ch=[(38, (0, 3, 7)), (38, (0, 3, 8)), (38, (0, 3, 7)), (37, (0, 3, 6))], bs=(0, .5, 1, 1.5, 2, 2.5, 3, 3.5), wk=(0,) * 8, mel=((0, 0), (2, 2)), snap=0, pad=1, g=.7),
    warm=dict(ch=[(48, (0, 4, 7)), (43, (0, 4, 7)), (45, (0, 3, 7)), (41, (0, 4, 7))], bs=(0, 2), wk=(0, 7), mel=((0, 0), (.5, 1), (1, 2), (1.5, 1), (2, 0), (2.5, 1), (3, 2), (3.5, 1)), snap=0, pad=1, g=.7),
    party=dict(ch=[(48, (0, 4, 7)), (53, (0, 4, 7)), (45, (0, 3, 7)), (43, (0, 4, 7))], bs=(0, .75, 1.5, 2, 2.75, 3.5), wk=(0, 0, 7, 12, 7, 0), mel=((0, 2), (.75, 1), (1.5, 2), (2.5, 0), (3, 1)), snap=1, kick=1, g=.8))
mus = np.zeros((n, 2), np.float32); MUS.append((END, "off"))
for (a, k), (b, _) in zip(MUS, MUS[1:]):
    if k == "off": continue
    q = STY[k]; bar = 0; t0 = a
    while t0 < b - .05:
        bs, cd = q["ch"][bar % 4]
        for e, w in zip(q["bs"], q["wk"]): t0 + e * BT < b and place(mus, t0 + e * BT, pk(bs + w - (12 if bs + w > 57 else 0), 1.0, .2), .55)
        for e, w in q["mel"]: t0 + e * BT < b and (bar % 2 == 0 or e != 3) and place(mus, t0 + e * BT, pk(bs + 24 + cd[w], .7, .9), .3, .35) or None
        for e in (1, 3) if q["snap"] else (): t0 + e * BT < b and place(mus, t0 + e * BT, bp(nz(.09), 1400, 5200) * np.exp(-tt(.09) * 55), .5, -.3)
        for e in (0, 1, 2, 3) if q.get("kick") else (): t0 + e * BT < b and place(mus, t0 + e * BT, np.sin(TAU * (48 * tt(.3) + 2.6 * (1 - np.exp(-tt(.3) * 30)))) * np.exp(-tt(.3) * 12), .5)
        if q.get("pad"): d = min(4 * BT, b - t0) + .02; z = tt(d); place(mus, t0, sum(np.sin(TAU * mt(bs + 12 + c) * z * h) / h ** 2 for c in cd for h in (1, 2, 3)) * np.minimum(1, z * 2.5) * np.minimum(1, (d - z) * 6), .05)
        t0 += 4 * BT; bar += 1
    r = int(.12 * SR); j = int(b * SR); mus[max(0, j - r):j] *= np.linspace(1, 0, min(r, j))[:, None]; mus[j:min(n, j + 2 * SR)] = 0; mus[int(a * SR):j] *= q["g"]
for dl, g in ((.09, .16), (.17, .1)): z = int(dl * SR); mus[z:] += mus[:-z][:, ::-1] * g
# ---------- รวม ----------
vo = np.zeros((n, 2), np.float32)
for t, y, g, pan, e in SAY:
    if e == "tel": y = bp(y, 420, 3000) * 1.8
    if e == "echo": y = np.concatenate([y, np.zeros(SR)]); y = y + sum(np.concatenate([np.zeros(int(d * SR)), y[:-int(d * SR)]]) * k for d, k in ((.17, .4), (.34, .22), (.51, .1)))
    place(vo, t, y, g, pan)
k = np.convolve(np.abs(vo).max(1)[::48], np.ones(240) / 240, "same"); duck = 1 - .5 * np.clip(np.interp(np.arange(n) / SR, np.arange(len(k)) / 1000, k) / .05, 0, 1)
mix = vo + fx * .8 + mus * (duck * getattr(M, "MGAIN", 1.6))[:, None].astype(np.float32); r = int(.6 * SR); mix[-r:] *= np.linspace(1, 0, r)[:, None]
rm = lambda z: round(20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9), 1); print("พูด/ดนตรี/ประกอบ dB", rm(vo), rm(mus * duck[:, None] * getattr(M, "MGAIN", 1.6)), rm(fx * .8))
x = np.tanh(mix * .9).astype(np.float32); f = "lift/out/%s_mix.wav" % N; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-af", "loudnorm=I=-14.4:TP=-1.5:LRA=11", "-ar", "48000", f], input=x.tobytes(), check=True); print("เสียงเสร็จ", f)
