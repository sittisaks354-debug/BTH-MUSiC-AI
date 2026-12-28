import json, numpy as np, subprocess, sys
sys.path.insert(0, '.')
import neural_voice as NV, make_manga as M
SR = M.SR
NV.CAST["HOST"] = ("th-TH-NiwatNeural", "-4Hz", "+8%", "")
NV.CAST["WORK"] = ("th-TH-NiwatNeural", "+30Hz", "+14%", "")
NV.CAST["PLOY"] = ("th-TH-PremwadeeNeural", "+20Hz", "+8%", "")
lines = [("HOST", 1.2, "ปัญหาเชาว์! อะไรเอ่ย ยิ่งเอาออก ยิ่งใหญ่?"),
         ("WORK", None, "หนี้ครับ! ยิ่งจ่ายยิ่งงอก!"),
         ("HOST", None, "ผิด! คำตอบคือ หลุม! ยิ่งขุดดินออก หลุมยิ่งใหญ่"),
         ("PLOY", None, "ตอบถูกกี่ข้อ คอมเมนต์มาเลย!")]
gaps = [None, 6.2, 0.5, 0.9]  # countdown 5 s after Q1
t = 0; out = []; clips = []
for (spk, st, txt), g in zip(lines, gaps):
    a = NV.voice(spk, txt)
    t = st if st is not None else t + g
    out.append(dict(spk=spk, start=round(t, 3), dur=round(len(a)/SR, 3), text=txt))
    clips.append((t, a)); t += len(a)/SR
total = t + 1.6
mix = np.zeros(int(total*SR)+SR)
for st, a in clips: i = int(st*SR); mix[i:i+len(a)] += a
def env(n, k): return np.exp(-np.linspace(0, k, n))
def put(st, s, g=0.35): i=int(st*SR); mix[i:i+len(s)] += g*s
tt = lambda d: np.linspace(0, d, int(d*SR), endpoint=False)
whoosh = lambda: np.random.randn(int(.45*SR))*np.sin(np.pi*np.linspace(0,1,int(.45*SR)))**2*0.5
pop = lambda f=600: np.sin(2*np.pi*f*tt(.12)*(1+3*tt(.12)))*env(int(.12*SR), 6)
tick = lambda: np.sin(2*np.pi*1500*tt(.05))*env(int(.05*SR), 8)
ding = lambda: sum(np.sin(2*np.pi*f*tt(1.2))*env(int(1.2*SR), 4) for f in (880, 1320, 1760))/2
buzz = lambda: np.sign(np.sin(2*np.pi*110*tt(.6)))*env(int(.6*SR), 3)*.5
put(0.05, whoosh()); put(0.6, pop(500))
q = out[0]; cd0 = q["start"] + q["dur"] + 0.2
for k in range(5): put(cd0 + k, tick(), .5)
put(out[1]["start"], pop(700)); put(out[2]["start"], buzz(), .3)
put(out[2]["start"] + 1.3, ding(), .4); put(out[3]["start"]-.3, whoosh())
# light music bed: soft plucked arpeggio
notes=[262,330,392,523,392,330]; bed=np.zeros_like(mix); step=.25
for k in range(int(total/step)):
    f=notes[k%len(notes)]*(1 if (k//24)%2==0 else 1.122); s=np.sin(2*np.pi*f*tt(.4))*env(int(.4*SR),5)*.05
    i=int(k*step*SR); bed[i:i+len(s)]+=s[:len(bed)-i]
mix += bed
mix = mix/np.max(np.abs(mix))*0.9
import wave
with wave.open('remotion-demo/public/demo_mix.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
json.dump(dict(total=round(total,2), cd0=round(cd0,3), lines=out), open('remotion-demo/src/timeline.json','w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False), total)
