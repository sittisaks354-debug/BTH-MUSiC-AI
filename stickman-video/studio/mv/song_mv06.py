"""ริงโทน Cover "Auld Lang Syne" (ทำนองพื้นบ้านสกอต ศตวรรษที่ 18 หมดลิขสิทธิ์แล้ว เรียบเรียงใหม่เองทั้งหมด) 120 BPM ห้องละ 2 วิ
python3 studio/mv/song_mv06.py -> audio/song_mv06.mp3 (144 วิ) + ringtone_pimai.mp3 / .m4r (30 วิ)
โครง: 0 ริงโทนเดี่ยว · 16 แดนซ์เข้า · 32 คาวเบลล์ · 48 ฮุก · 64 เงียบ · 72 เร็ว 2 เท่า (คีย์ D) · 88 ฮุกใหญ่ · 104 นับถอยหลัง · 108 พลุ (คีย์ E) · 124 รับสาย · 132 ริงโทนอีกที · 138 จบ"""
import os, random, subprocess, mido
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); random.seed(6)
N = {c: i for i, c in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}; n = lambda s: N[s[:-1]] + 12 * (int(s[-1]) + 1)
#        ช่อง เครื่อง ดัง แพน
CH = dict(mar=(0, 12, 118, 58), mbx=(1, 10, 104, 76), sqr=(2, 80, 62, 64), bas=(3, 38, 104, 64), brs=(4, 61, 92, 48), str=(5, 48, 78, 78), org=(6, 16, 74, 40), glk=(7, 9, 84, 84), clv=(8, 7, 70, 88), drm=(9, 0, 108, 64), saw=(10, 81, 50, 64), cel=(11, 8, 92, 60))
def score():
    ev = []
    for c, (i, pr, vol, pan) in CH.items():
        if c != "drm": ev.append((0, -1, mido.Message("program_change", channel=i, program=pr)))
        for k, v in ((7, vol), (10, pan), (91, 20 if c in ("drm", "bas") else 46)): ev.append((0, 0, mido.Message("control_change", channel=i, control=k, value=v)))
    def note(c, p, t, d, v):
        v = int(max(1, min(127, v + random.randint(-3, 3)))); i = CH[c][0]; ev.append((t, 1, mido.Message("note_on", channel=i, note=p, velocity=v))); ev.append((t + d, 0, mido.Message("note_off", channel=i, note=p, velocity=0)))
    return ev, note
V = "1.5:C5 .5:C5 1:C5 1:E5|1.5:D5 .5:C5 1:D5 1:E5|1.5:C5 .5:C5 1:E5 1:G5|3:A5 1:A5|1.5:G5 .5:E5 1:E5 1:C5|1.5:D5 .5:C5 1:D5 1:E5|1.5:C5 .5:A4 1:A4 1:G4|3:C5 1:A5".split("|")
K = "1.5:G5 .5:E5 1:E5 1:C5|1.5:D5 .5:C5 1:D5 1:A5|1.5:G5 .5:E5 1:E5 1:G5|3:A5 1:A5".split("|") + V[4:]
HV = ["C", "G", "C", "F", "C", "G", "F", "C"]; HK = HV; TRI = {"C": (0, 4, 7), "G": (7, 11, 14), "F": (5, 9, 12)}
def seq(bars, t, tr=0, sp=1.0):   # -> [(เวลา, ยาว, โน้ต)]
    o = []
    for b in bars:
        for q in b.split(): d, _, p = q.partition(":"); d = float(d) * .5 / sp; o.append((t, d, n(p) + tr)); t += d
    return o
def ring(note, s, v=100, cs=("mar", "mbx"), g=.125, oc=12):   # ลายริงโทน: ซอยโน้ตยาวเป็นตัวรัว สลับคู่แปด
    for t, d, p in s:
        m = max(1, round(d / g))
        for i in range(m): note(cs[0], p + (oc if i % 4 == 2 else 0), t + i * g, g * .9, v - (0 if i == 0 else 22 + 6 * (i % 2)))
        if len(cs) > 1: note(cs[1], p + 12, t, d, v - 16)
def lead(note, s, c, v, tr=0, gate=.92): [note(c, p + tr, t, d * gate, v) for t, d, p in s]
def drums(note, t0, bars, lv=2, cow=0, fill=1):
    for b in range(bars):
        t = t0 + 2 * b
        for i in range(4):
            note("drm", 36, t + i * .5, .1, 116)
            if lv > 0 and i % 2: note("drm", 39, t + i * .5, .1, 96); lv > 1 and note("drm", 38, t + i * .5, .1, 92)
            if lv > 0: note("drm", 46, t + i * .5 + .25, .1, 74)
            if lv > 1: [note("drm", 42, t + i * .5 + x, .05, 52) for x in (0, .125, .375)]
        if cow: [note("drm", 56, t + x, .1, 74) for x in (0, .25, .75, 1.0, 1.25, 1.75)]
        if fill and b % 8 == 7: [note("drm", 38, t + 1.5 + x * .125, .1, 74 + 10 * x) for x in range(4)]
def bass(note, t0, H, tr=0, v=100, off=1):
    for b, h in enumerate(H):
        r = 36 + TRI[h][0] % 12 + tr; r = r - 12 if r > 45 else r
        for i in range(4): note("bas", r, t0 + 2 * b + i * .5 + (.25 if off else 0), .2, v); off and i == 3 and note("bas", r + 7, t0 + 2 * b + 1.5, .2, v - 18)
def stab(note, t0, H, c, v, tr=0, pat=(.25, .75, 1.25, 1.75), d=.14, oc=60): [note(c, oc + x % 12 + (12 if x > 11 else 0) + tr, t0 + 2 * b + p, d, v) for b, h in enumerate(H) for p in pat for x in TRI[h]]
def pad(note, t0, H, v, tr=0): stab(note, t0, H, "str", v, tr, (0,), 2.02, 60)
ev, note = score()
def roll(t, d, a=40, b=110): m = int(d / .125); [note("drm", 38, t + i * .125, .06, a + (b - a) * i / m) for i in range(m)]
# 0-16 ริงโทนเดี่ยว แล้วจังหวะค่อยเข้า
ring(note, seq(V, 0), 104); [note("drm", 39, 8 + i * .5, .1, 66 + i * 2) for i in range(1, 16, 2)]; [note("drm", 42, 4 + i * .25, .05, 34 + i) for i in range(48)]; bass(note, 8, HV[4:], 0, 84, 0); roll(15, 1)
# 16-32 แดนซ์เข้า
s = seq(K, 16); ring(note, s, 98); lead(note, s, "sqr", 74); drums(note, 16, 8, 2); bass(note, 16, HK); stab(note, 16, HK, "brs", 70); note("drm", 49, 16, 1, 108)
# 32-48 ลูกทุ่งดิสโก้: ออร์แกน + คาวเบลล์
s = seq(V, 32); ring(note, s, 90, ("mar",)); lead(note, s, "org", 92); drums(note, 32, 8, 1, 1); bass(note, 32, HV); stab(note, 32, HV, "clv", 66, 0, (0, .25, .75, 1.25, 1.5), .1)
# 48-64 ฮุก
s = seq(K, 48); ring(note, s, 98); lead(note, s, "sqr", 80); lead(note, s, "brs", 82, -12); drums(note, 48, 8, 2); bass(note, 48, HK); pad(note, 48, HK, 58); stab(note, 48, HK, "org", 62); note("drm", 49, 48, 1, 112)
# 64-72 เงียบ... แล้วดังอีก
note("drm", 49, 64, 1.5, 104); [note("drm", 37, 65 + i, .05, 50) for i in range(3)]; ring(note, seq(V[:2], 68), 100); roll(70, 2, 30, 118)
# 72-88 เร็ว 2 เท่า คีย์ D
s = seq(V + K, 72, 2, 2); ring(note, s, 98, ("mar", "mbx"), .125); lead(note, s, "saw", 74); H2 = [x for i in range(0, 8, 2) for x in (HV[i],)] * 2; drums(note, 72, 8, 2, 1); bass(note, 72, H2, 2); stab(note, 72, H2, "brs", 76, 2, (0, .25, .75, 1.0, 1.5)); note("drm", 49, 72, 1, 114); note("drm", 49, 80, 1, 100)
# 88-104 ฮุกใหญ่
s = seq(K, 88, 2); ring(note, s, 100); lead(note, s, "sqr", 82); lead(note, s, "brs", 90, -12); lead(note, s, "glk", 78, 12); drums(note, 88, 8, 2, 1); bass(note, 88, HK, 2); pad(note, 88, HK, 66, 2); stab(note, 88, HK, "org", 66, 2); note("drm", 49, 88, 1, 114)
# 104-108 นับถอยหลัง
for i in range(4): note("drm", 36, 104 + i, .2, 118); [note("brs", x + 1 + i, 104 + i, .5, 88 + 6 * i) for x in (59, 63, 66)]; note("glk", 87, 104 + i, .4, 96)
roll(104, 4, 26, 122)
# 108-124 พลุ คีย์ E
s = seq(K, 108, 4); ring(note, s, 102); lead(note, s, "sqr", 86); lead(note, s, "brs", 98, -12); lead(note, s, "glk", 86, 12); lead(note, s, "saw", 62, 0); drums(note, 108, 8, 2, 1); bass(note, 108, HK, 4); pad(note, 108, HK, 78, 4); stab(note, 108, HK, "org", 70, 4)
[note("drm", 49, 108 + 4 * i, 1, 116) for i in range(4)]; [note("cel", 76 + (0, 4, 7, 12)[j % 4], 108 + j * .25, .2, 64) for j in range(64)]
note("drm", 49, 124, 1.2, 100)
# 132-138 ริงโทนอีกที (มือถือบอส) แล้วจบด้วยกล่องดนตรี
ring(note, seq(V[:1], 132), 104); lead(note, seq(["1.5:C5 .5:A4 1:A4 1:G4", "4:C5"], 138.5), "mbx", 92, 12); lead(note, seq(["1.5:C5 .5:A4 1:A4 1:G4", "4:C5"], 138.5), "cel", 84); [note("str", p, 138.5, 4.6, 50) for p in (60, 64, 67)]; note("bas", 36, 140.5, 2, 70)
FF = "highpass=f=34,equalizer=f=280:t=q:w=1:g=-1.5,equalizer=f=4500:t=q:w=.8:g=1.5,acompressor=threshold=-14dB:ratio=2.2:attack=12:release=150:makeup=2,alimiter=limit=.85"
def out(ev, name, dur, extra=""):
    mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=500000)); last = 0
    for t, _, m in sorted(ev, key=lambda e: (e[0], e[1])): k = round(t * 960); tr.append(m.copy(time=k - last)); last = k
    mf.save("lift/out/_r.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-r", "48000", "-g", "0.5", "-o", "synth.reverb.room-size=0.45", "-o", "synth.reverb.level=0.35", "-o", "synth.chorus.active=0", "-F", "lift/out/_r.wav", "/usr/share/sounds/sf2/FluidR3_GM.sf2", "lift/out/_r.mid"], check=True)
    for f, a in name: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "lift/out/_r.wav", "-t", str(dur), "-af", FF + extra] + a + [f], check=True)
A = "studio/mv/audio/"; out(ev, [(A + "song_mv06.mp3", ["-b:a", "256k"])], 144)
# ไฟล์ริงโทน 30 วิ (คีย์เดิม ท่อนแรก + ฮุก วนต่อกันได้)
ev, note = score(); ring(note, seq(V[:4], 0), 110); s = seq(K, 8); ring(note, s, 104); lead(note, s, "sqr", 76); drums(note, 8, 8, 2); bass(note, 8, HK); stab(note, 8, HK, "brs", 70); s = seq(V[4:], 24); ring(note, s[:-2], 104); drums(note, 24, 3, 2); bass(note, 24, HV[4:7])
out(ev, [(A + "ringtone_pimai.mp3", ["-b:a", "192k"]), (A + "ringtone_pimai.m4r", ["-c:a", "aac", "-b:a", "192k", "-f", "ipod"])], 30, ",loudnorm=I=-12:TP=-1.5,aresample=44100,afade=t=out:st=29.6:d=0.4")
[os.remove("lift/out/_r." + x) for x in ("mid", "wav")]
