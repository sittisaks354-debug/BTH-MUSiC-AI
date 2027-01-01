import os,subprocess,voice8 as v
from tts import *
KS=[148,151,154,159,165]
C=dict(p=('th-TH-PremwadeeNeural',0,'+30Hz',1.10),q=('th-TH-PremwadeeNeural',-4,'+50Hz',1.0),n=('th-TH-NiwatNeural',-6,'+60Hz',1.0))
J=[(k,c) for c in C for k in KS];ok=lambda f:os.path.exists(f) and os.path.getsize(f)>3000
async def go():
    for _ in range(5):
        L=[(k,c) for k,c in J if not ok(f'vt/{c}{k}.mp3')][:5]
        if not L:break
        await asyncio.gather(*[say(v.L[k][1],C[c][0],f'vt/{c}{k}.mp3','%+d%%'%C[c][1],C[c][2]) for k,c in L])
asyncio.run(go())
for k,c in J:
    s=C[c][3]
    if ok(f'vt/{c}{k}.mp3'):subprocess.run(['ffmpeg','-y','-v','error','-i',f'vt/{c}{k}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f},highpass=f=150,treble=g=2:f=4200,loudnorm=I=-18:TP=-2,aresample=48000','-ac','1',f'vt/{c}{k}.wav'],check=True)
    else:print('none',c,k)
print('ok')
