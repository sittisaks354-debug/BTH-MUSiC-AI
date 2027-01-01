from tts import *
import os
import subprocess
T='ข้าคือจอมมารแห่งก้นเหว! ปล่อยข้าเถอะ ข้าหมดอายุแล้ว'
V=dict(hy=('ko-KR-HyunsuMultilingualNeural','+6%','+30Hz',1.12),pr=('th-TH-PremwadeeNeural','+4%','+30Hz',1.14),em=('en-US-EmmaMultilingualNeural','+4%','+20Hz',1.12),fl=('de-DE-FlorianMultilingualNeural','+8%','+40Hz',1.14),th=('pt-BR-ThalitaMultilingualNeural','+4%','+20Hz',1.1),ni=('th-TH-NiwatNeural','+8%','+40Hz',1.2))
async def go():
    for k,(v,r,p,s) in V.items():
        try:await say(T,v,f'vt/{k}.mp3',r,p)
        except Exception as e:print(k,str(e)[:90])
if not all(os.path.exists(f'vt/{k}.mp3') for k in V):asyncio.run(go())
import os
for k,(v,r,p,s) in V.items():
    if os.path.exists(f'vt/{k}.mp3') and os.path.getsize(f'vt/{k}.mp3')>2000:subprocess.run(['ffmpeg','-y','-v','error','-i',f'vt/{k}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f},loudnorm=I=-18:TP=-2,aresample=48000','-ac','1',f'vt/{k}.wav'],check=True);print(k,'ok')
