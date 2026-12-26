"""เพลงบรรเลงต้นฉบับ MV04 "ลุงยามคืนปีใหม่" (แต่งเอง ไม่ใช้เพลงใคร): 120 BPM ห้องละ 2 วิ 71 ห้อง -> studio/mv/audio/song_mv04.mp3
โครง: 0 ลึกลับ · 4 ชื่อเรื่อง · 8 ใจดี · 28 คนกลับบ้าน · 48 เหงา · 66 ไฟดับ · 82 เซอร์ไพรส์ · 104 นับถอยหลัง · 114 พลุ (คีย์ E) · 130 เช้าวันใหม่"""
import os, random, subprocess, mido
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); random.seed(4)
N = {c: i for i, c in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}; n = lambda s: N[s[:-1]] + 12 * (int(s[-1]) + 1)
CH = dict(pno=(0, 0, 105, 64), str=(1, 48, 92, 50), slow=(2, 49, 88, 78), cel=(3, 42, 100, 52), cho=(4, 52, 70, 64), hrn=(5, 60, 84, 74), bell=(6, 9, 74, 84), bas=(7, 43, 98, 64), tim=(8, 47, 100, 64), drm=(9, 0, 100, 64), piz=(10, 45, 92, 40), hrp=(11, 46, 84, 88), tre=(12, 44, 90, 60), flu=(13, 73, 84, 58))
ev = []
def note(c, p, t, d, v, hum=0):
    t += random.uniform(-hum, hum); v = int(max(1, min(127, v + random.randint(-4, 4)))); ch = CH[c][0]; ev.append((max(0, t), 1, mido.Message("note_on", channel=ch, note=p, velocity=v))); ev.append((max(0, t) + d, 0, mido.Message("note_off", channel=ch, note=p, velocity=0)))
def cc(c, k, v, t): ev.append((t, 0, mido.Message("control_change", channel=CH[c][0], control=k, value=int(max(0, min(127, v))))))
def swell(c, t0, t1, a, b): m = int((t1 - t0) * 12); [cc(c, 11, a + (b - a) * i / m, t0 + (t1 - t0) * i / m) for i in range(m + 1)]
Q = {"": (0, 4, 7), "m": (0, 3, 7), "s": (0, 5, 7)}
def ch(s):   # "Bm" "A/C#" "Asus" -> (เบส, [คลาสโน้ต])
    s, _, b = s.partition("/"); r = s[:2] if s[1:2] == "#" else s[:1]; q = s[len(r):]; q = "s" if q == "sus" else q; return N[b or r], [(N[r] + x) % 12 for x in Q[q]]
def near(pc, lo, hi): return [p for p in range(lo, hi) if p % 12 in pc]
def pads(c, t, pc, lo, hi, v, d=2.0, k=3): [note(c, p, t, d + .06, v) for p in near(pc, lo, hi)[:k]]
def lh(t, b, pc, v, dens=2, d=2.0):   # เปียโนมือซ้าย: เบส + กระจายคอร์ด
    r = 36 + (b - 0) % 12; r = r if r >= 38 else r + 12; tones = near(pc, r + 7, r + 26); seq = [r] + [tones[i] for i in (0, 1, 2, 3 if len(tones) > 3 else 1, 2, 1, 0)]; m = int(d / .5 * dens)
    for i in range(m): note("pno", seq[i % 8], t + i * .5 / dens, .9 if i else d, v + (8 if i == 0 else 0) - (i % 2) * 5, .008)
def mel(c, t, s, v, tr=0, leg=1.02):
    for q in s.split():
        d, _, p = q.partition(":"); d = float(d) * .5
        if p != "-": note(c, n(p) + tr, t, d * leg, v, .01 if c == "pno" else 0)
        t += d
for c, (i, prog, vol, pan) in CH.items():
    if c != "drm": ev.append((0, -1, mido.Message("program_change", channel=i, program=prog)))
    cc(c, 7, vol, 0); cc(c, 10, pan, 0); cc(c, 91, 70 if c not in ("drm", "bas") else 34, 0); cc(c, 11, 110, 0)
def ped(t0, t1): [(cc("pno", 64, 0, t0 + 2 * i), cc("pno", 64, 127, t0 + 2 * i + .05)) for i in range(int((t1 - t0) / 2))]; cc("pno", 64, 0, t1)
ped(4, 82); ped(82, 142)
A = ["D", "A/C#", "Bm", "G", "D/F#", "G", "Em", "A", "G", "A"]; MA = ["2:F#4 1:A4 1:D5", "2:C#5 2:A4", "1.5:B4 .5:C#5 1:D5 1:F#5", "3:D5 1:B4", "2:A4 1:F#4 1:A4", "2:B4 2:D5", "1.5:G5 .5:F#5 2:E5", "3:E5 1:C#5", "2:D5 1:B4 1:D5", "4:C#5"]
# 0-4 ลึกลับ (ภาพล่วงหน้า)
[note("tre", p, 0, 3.7, 76) for p in (n("D3"), n("A3"), n("F4"))]; [note("tre", p, 2, 1.7, 92) for p in (n("A#3"), n("E5"))]; swell("tre", 0, 3.6, 50, 120); [note("tim", n("D2"), t, .5, v) for t, v in ((0, 92), (.25, 60), (2, 98), (2.25, 64), (3, 104))]
# 4-8 ชื่อเรื่อง
for t, c in ((4, "G"), (6, "Asus")): b, pc = ch(c); lh(t, b, pc, 58, 1); pads("slow", t, pc, 55, 76, 58)
mel("bell", 4, "1:D6 1:B5 2:G5 1:E6 1:D6 2:A5", 72); mel("hrp", 4, ".5:G3 .5:B3 .5:D4 .5:G4 .5:B4 .5:D5 .5:G5 .5:B5", 62)
# 8-28 ใจดี
for i, c in enumerate(A):
    t = 8 + 2 * i; b, pc = ch(c); lh(t, b, pc, 54, 1 if i < 2 else 2); mel("pno", t, MA[i], 82)
    if i >= 2: pads("slow", t, pc, 55, 74, 46 + i * 2)
    if i >= 4: [note("piz", near(pc, 50, 70)[j % 3], t + j * .5, .3, 62) for j in range(4)]; note("bas", 36 + b if b > 1 else 48 + b, t, 1.9, 58)
    if i >= 6: mel("flu", t, MA[i], 50, 12 if i in (8, 9) else 0)
# 28-48 คนกลับบ้าน + โทรหาลูก
B = ["Bm", "G", "D", "A", "G", "A", "F#m", "Bm", "Em", "A"]; MB = ["1:D5 1:C#5 2:B4", "1:B4 1:A4 2:G4", "1:F#4 1:A4 2:D5", "3:C#5 1:E5", "1.5:D5 .5:E5 2:D5", "2:C#5 2:E5", "3:C#5 1:A4", "4:B4", "2:G4 2:B4", "4:A4"]
for i, c in enumerate(B):
    t = 28 + 2 * i; b, pc = ch(c); lh(t, b, pc, 52, 2 if i < 4 else 1); mel("pno", t, MB[i], 78 - (i > 3) * 8)
    pads("slow", t, pc, 52, 72, 54 - (i > 3) * 10)
    if i < 4: [note("piz", near(pc, 50, 70)[j % 3], t + j * .5, .3, 60) for j in range(4)]; note("bas", 36 + b if b > 1 else 48 + b, t, 1.9, 56)
    if i >= 6: mel("cel", t, MB[i], 62, -12)
# 48-66 เหงา: เชลโล + เปียโนห่างๆ
C_ = ["Bm", "F#m", "G", "D", "Em", "Bm", "G", "A", "Bm"]; MC = ["3:F#4 1:E4", "4:C#4", "2:D4 2:G4", "4:F#4", "2:G4 1:F#4 1:E4", "4:D4", "2:B3 2:D4", "2:C#4 2:E4", "4:D4"]
for i, c in enumerate(C_):
    t = 48 + 2 * i; b, pc = ch(c); mel("cel", t, MC[i], 92); pads("slow", t, pc, 50, 66, 40); tn = near(pc, 62, 86); [note("pno", tn[j % len(tn)], t + j * .5, 1.2, 50 - j * 3, .01) for j in (0, 2, 3)]; note("pno", 47 if b == 11 else 36 + b, t, 2, 50)
mel("bell", 60, "2:B5 2:F#5 2:C#6 2:A5 4:B5", 40)
# 66-82 ไฟดับ: ตึงขึ้นเรื่อยๆ แล้วเงียบ
note("tim", n("B1"), 66, 1, 112); note("bas", n("B1"), 66, 8.2, 74); [note("tre", p, 68, 6.1, 62) for p in (n("B2"), n("F#3"))]; [note("tre", p, 74, 6.3, 74) for p in (n("C3"), n("F#3"), n("B3"))]; note("tre", n("G4"), 76, 4.3, 78); note("tre", n("C5"), 78, 2.3, 84); swell("tre", 68, 80.3, 46, 124); note("bas", n("C2"), 74, 6.3, 82)
t = 68.0
while t < 80.2: note("tim", n("B1") if t < 74 else n("C2"), t, .3, 62 + (t - 68) * 3.6); note("tim", n("B1") if t < 74 else n("C2"), t + .22, .3, 42 + (t - 68) * 3.2); t += 1.0 if t < 76 else .5
mel("pno", 70, "1:F#6 1:- 1:F6 1:- 1:F#6 1:- 1:F6 1:-", 40)
# 82-104 เซอร์ไพรส์ + ลูกสาว
def big(t, b, pc, m, v, tr=0, drums=1, choir=0):
    lh(t, b, pc, v - 24, 2); mel("str", t, m, v, 12 + tr); mel("hrn", t, m, v - 14, tr); pads("slow", t, pc, 55, 76, v - 26, k=4); note("bas", 36 + b if b > 1 else 48 + b, t, 1.95, v - 12)
    if choir: pads("cho", t, pc, 60, 80, v - 20, k=4)
    if drums: [note("drm", 36, t + x, .1, v - 4) for x in (0, 1.0, 1.25)]; [note("drm", 38, t + x, .1, v - 14) for x in (.5, 1.5)]; [note("drm", 42, t + x * .25, .1, 50 + 12 * (x % 2 == 0)) for x in range(8)]
E_ = ["D", "A/C#", "Bm", "G", "D/F#", "G", "A"]; ME = MA[:4] + MA[4:6] + ["2:C#5 2:E5"]
note("drm", 49, 82, 1, 116); note("tim", n("D2"), 82, 1, 118); mel("hrp", 82, " ".join(".25:" + x for x in "D4 F#4 A4 D5 F#5 A5 D6 F#6".split()), 84)
for i, c in enumerate(E_): b, pc = ch(c); big(82 + 2 * i, b, pc, ME[i], 92 if i < 4 else 84, drums=i < 6)
for i, (c, m) in enumerate((("G", "2:B4 2:D5"), ("D/F#", "3:F#5 1:E5"), ("G", "2:D5 2:G5"), ("A", "2:F#5 2:E5"))):   # 96-104
    t = 96 + 2 * i; b, pc = ch(c); lh(t, b, pc, 48 + i * 6, 1 if i < 2 else 2); mel("pno", t, m, 78 + i * 3)
    if i >= 1: pads("slow", t, pc, 55, 76, 46 + i * 12, k=4)
    if i >= 2: mel("cel", t, m, 84, -12); mel("str", t, m, 74 + i * 4); note("bas", 36 + b if b > 1 else 48 + b, t, 1.95, 70)
# 104-114 นับถอยหลัง (เลื่อนไปคีย์ E)
for i, c in enumerate(["A", "B", "A", "F#m", "B"]):
    t = 104 + 2 * i; b, pc = ch(c); pads("tre", t, pc, 57, 80, 70 + i * 9, k=5); pads("cho", t, pc, 60, 76, 40 + i * 12); note("bas", 36 + b if b > 1 else 48 + b, t, 1.95, 70 + i * 8); [note("piz", near(pc, 52, 74)[j % 4], t + j * .25, .2, 62 + i * 8) for j in range(8)]
mel("hrn", 104, "2:C#5 2:E5 2:F#5 2:D#5 4:E5 2:F#5 2:A5 4:B5", 80); swell("tre", 104, 113.9, 70, 127)
[note("tim", n("B1"), 108 + i, .5, 88 + i * 5) for i in range(6)]; [note("drm", 38, 108 + i * .125, .06, 24 + i * 2) for i in range(47)]
# 114-130 พลุ
G_ = ["E", "B/D#", "C#m", "A", "E/G#", "A", "F#m", "B"]
for i, c in enumerate(G_):
    t = 114 + 2 * i; b, pc = ch(c); big(t, b, pc, MA[i], 104, 2, 1, 1)
    if i % 2 == 0: note("drm", 49, t, 1, 112 if i % 4 == 0 else 92); note("tim", 36 + b if b > 1 else 48 + b, t, 1, 104)
    tn = near(pc, 76, 100); [note("bell", tn[j % len(tn)], t + j * .25, .3, 58) for j in range(8)]
[note("drm", x, 128 + i * .125, .1, 70 + i * 3) for i, x in enumerate([48, 48, 47, 47, 45, 45, 43, 43, 41, 41, 38, 38, 38, 38, 38, 38])]
# 130-142 เช้าวันใหม่
note("drm", 49, 130, 1, 90)
for i, (c, m) in enumerate((("A", "2:C#5 1:E5 1:A5"), ("E/G#", "2:G#5 2:E5"), ("F#m", "1.5:F#5 .5:E5 2:C#5"), ("B", "2:D#5 2:F#5"), ("E", "4:E5"), ("E", "4:-"))):
    t = 130 + 2 * i; b, pc = ch(c); pads("slow", t, pc, 56, 76, 62 - i * 6, 2.0 if i < 5 else 1.8)
    if i < 5: lh(t, b, pc, 56 - i * 3, 2 if i < 3 else 1); mel("pno", t, m, 80 - i * 3)
mel("bell", 138, "1:B5 1:E6 1:G#6 1:B6", 48)
mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=500000)); last = 0
for t, _, m in sorted(ev, key=lambda e: (e[0], e[1])): k = round(t * 960); tr.append(m.copy(time=k - last)); last = k
mf.save("lift/out/_mv04.mid"); W = "lift/out/_mv04_song.wav"
subprocess.run(["fluidsynth", "-ni", "-q", "-r", "48000", "-g", "0.55", "-o", "synth.reverb.room-size=0.7", "-o", "synth.reverb.level=0.5", "-o", "synth.chorus.active=0", "-F", W, "/usr/share/sounds/sf2/FluidR3_GM.sf2", "lift/out/_mv04.mid"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", W, "-t", "142", "-af", "highpass=f=32,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=5000:t=q:w=.8:g=1.5,acompressor=threshold=-16dB:ratio=2.2:attack=15:release=180:makeup=2,alimiter=limit=.85", "-b:a", "256k", "studio/mv/audio/song_mv04.mp3"], check=True)
