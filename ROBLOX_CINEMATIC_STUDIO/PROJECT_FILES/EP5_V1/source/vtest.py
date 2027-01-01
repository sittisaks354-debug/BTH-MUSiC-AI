from tts import *
import itertools
V={'niw':'th-TH-NiwatNeural','wil':'en-AU-WilliamMultilingualNeural','and':'en-US-AndrewMultilingualNeural','bri':'en-US-BrianMultilingualNeural','hyu':'ko-KR-HyunsuMultilingualNeural','ava':'en-US-AvaMultilingualNeural','emm':'en-US-EmmaMultilingualNeural','pre':'th-TH-PremwadeeNeural'}
R='ผมทำอะไรผิดหรือเปล่าครับ บอกผมได้นะ ผมแก้ได้';A='ถ้าฉันปล่อยมือ นายจะโกรธฉันไหม';N='สวัสดีค่ะ ต้องการส่งคืนผู้ส่งไหมคะ'
async def go():await asyncio.gather(*[say(t,V[v],f'vt/{k}_{v}.mp3') for k,t,vs in(('ren',R,['niw','wil','and','bri','hyu']),('ald',A,['niw','wil','and','bri','hyu']),('nt',N,['ava','emm','pre'])) for v in vs])
asyncio.run(go())
