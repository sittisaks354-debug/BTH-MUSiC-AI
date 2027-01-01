from tts import *;import subprocess,numpy as np
from feat import feat
V={'wil':'en-AU-WilliamMultilingualNeural','and':'en-US-AndrewMultilingualNeural','bri':'en-US-BrianMultilingualNeural','hyu':'ko-KR-HyunsuMultilingualNeural'}
A='ถ้าฉันปล่อยมือ นายจะโกรธฉันไหม';R='ขอบคุณสำหรับแกงนะครับ อร่อยมากเลย';S='เจ็บนะเว้ย!'
J=[('a_and',A,'and','-14%','+10Hz',1.03),('r_thx',R,'bri','-10%','+14Hz',1.05),('r_cry',S,'bri','+0%','+40Hz',1.05)]
async def go():
    await asyncio.gather(*[say(j[1],V[j[2]],f'vt/{j[0]}.mp3',j[3],j[4]) for j in J])
asyncio.run(go())
bw=np.mean([feat(f'../ep02/vf/{k}.wav')[2] for k in(3,7,13,17)],0);bc=np.mean([feat(f'../ep02/vf/{k}.wav')[2] for k in(19,21)],0)
for n,*_,s in J:
    if not os.path.exists(f'vt/{n}.mp3') or os.path.getsize(f'vt/{n}.mp3')<2000:print(n,'none');continue
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'vt/{n}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f}',f'vt/{n}.wav'])
    q=feat(f'vt/{n}.wav');print(n,'f0',round(q[0]),'to ren',round(float(np.sqrt(((q[2]-bw)**2).mean())),2),'to alden',round(float(np.sqrt(((q[2]-bc)**2).mean())),2),round(q[3],2),'s')
