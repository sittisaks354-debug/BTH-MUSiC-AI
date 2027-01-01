from tts import *;import subprocess,numpy as np
from feat import feat
V={'niw':'th-TH-NiwatNeural','and':'en-US-AndrewMultilingualNeural','bri':'en-US-BrianMultilingualNeural','pre':'th-TH-PremwadeeNeural','ava':'en-US-AvaMultilingualNeural','emm':'en-US-EmmaMultilingualNeural'}
A='ถ้าฉันปล่อยมือ';B='นายจะโกรธฉันไหม';C='สอง... สาม'
J=[('x_and1',A,'and','-18%','+6Hz',1.0),('x_and2',B,'and','-16%','+6Hz',1.0),('x_niw1',A,'niw','-16%','+6Hz',1.05),('x_niw2',B,'niw','-14%','+4Hz',1.05),('x_and3',C,'and','-20%','+0Hz',1.0),('x_niw3',C,'niw','-20%','+0Hz',1.05),
('n_pre','ติ๊ง! คุณมีพัสดุใหม่ค่ะ','pre','+4%','+30Hz',1.12),('n_ava','ติ๊ง! คุณมีพัสดุใหม่ค่ะ','ava','+0%','+20Hz',1.06),('n_emm','ติ๊ง! คุณมีพัสดุใหม่ค่ะ','emm','+0%','+20Hz',1.06)]
async def go():await asyncio.gather(*[say(j[1],V[j[2]],f'vt/{j[0]}.mp3',j[3],j[4]) for j in J])
asyncio.run(go())
bc=np.mean([feat(f'../ep02/vf/{k}.wav')[2] for k in(19,21)],0)
for n,*_,s in J:
    if not os.path.exists(f'vt/{n}.mp3') or os.path.getsize(f'vt/{n}.mp3')<2000:print(n,'none');continue
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'vt/{n}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f}',f'vt/{n}.wav'])
    q=feat(f'vt/{n}.wav');print(n,'f0',round(q[0]),'to alden',round(float(np.sqrt(((q[2]-bc)**2).mean())),2),round(q[3],2),'s')
