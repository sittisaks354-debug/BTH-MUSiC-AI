"""EP.8 voices: all free (edge-tts), the same shaping as EP.7."""
from tts import *
import subprocess,wave,sys
M,F='th-TH-NiwatNeural','th-TH-PremwadeeNeural';BR,AN,AV='en-US-BrianMultilingualNeural','en-US-AndrewMultilingualNeural','en-US-AvaMultilingualNeural'
K=(M,'-12%','-16Hz',.96)
def R(r='-8%',p='+14Hz'):return(BR,r,p,1.05)
def A(r='-16%',p='+16Hz'):return(AN,r,p,1.04)
BX=lambda r='+0%',p='+20Hz':(AV,r,p,1.06)
MO=lambda r='-4%',p='+50Hz':(F,r,p,1.0)
KG=(M,'-14%','-14Hz',.97)
RB=(M,'-6%','-14Hz',.92)
L={141:('น้องถึง','ประตูจะเปิด อีกรอบเดียวค่ะ',*BX('+4%')),
142:('เรน','มีที่ฝากของด้วย!',*R('-2%','+24Hz')),
143:('เรน','รบกวนหน่อยนะครับ',*R('-8%','+12Hz')),
144:('เรนใน','ข้างในกว้างจังเลยครับ',*R('-6%','+18Hz')),
145:('จอมมาร','ข้าคือ... จอมมารแห่งก้นเหว!',*KG),
146:('โมจิ','จงส่ง... ขนมมา',*MO('-10%','+60Hz')),
147:('เรน','ฟันหลุดครับ',*R('-8%','+12Hz')),
148:('โมจิ','เจ้าไม่กลัวข้าเลยรึ!',*MO('-2%','+62Hz')),
149:('เรน','เมื่อกี้เจอหมาป่าเท่าบ้าน คุณน่ารักกว่าเยอะครับ',*R('+6%','+14Hz')),
150:('เรน','ครึ่งคนครับ',*R('-10%','+12Hz')),
151:('โมจิ','ข้าไม่ได้หิวนะ!',*MO('-2%','+60Hz')),
152:('โมจิ','นี่ นายพลก้อน นั่นก็ นายพลก้อน',*MO('-2%','+52Hz')),
153:('เรน','คุณเป็นพัสดุนี่นา',*R('-10%','+14Hz')),
154:('โมจิ','ก็คนรับ... ยังไม่มานี่',*MO('-16%','+42Hz')),
155:('เรน','รอมานานแค่ไหนครับ',*R('-10%','+10Hz')),
156:('โมจิ','สามร้อยปีเอง',*MO('-12%','+50Hz')),
157:('โมจิ','เขาบอกว่า... เดี๋ยวมา',*MO('-16%','+40Hz')),
158:('น้องถึง','พัสดุนี้ หมดอายุวันนี้ค่ะ',*BX('+2%')),
159:('โมจิ','ปล่อยข้าเถอะ ข้าหมดอายุแล้ว',*MO('-10%','+48Hz')),
160:('เรน','ผมไม่ปล่อยครับ!',*R('-2%','+26Hz')),
161:('เรน','หยุดครับ!',*R('+0%','+32Hz')),
162:('เรน','งานนี้ ผมรับเองครับ!',*R('+2%','+26Hz')),
163:('น้องถึง','กรุณาใส่ชื่อพัสดุค่ะ',*BX('+8%')),
164:('เรน','โมจิ!',*R('-4%','+34Hz')),
165:('โมจิ','ชื่อขนม! เรียก... อีกทีซิ',*MO('-6%','+58Hz')),
166:('เรน','ผมส่งของมาสี่พันเที่ยว ไม่เคยพลาดเลยสักชิ้น',*R('-4%','+6Hz')),
167:('เรน','เดี๋ยวผมส่งคุณ ให้ถึงมือเอง',*R('-10%','+6Hz')),
168:('โมจิ','พูดแล้ว ห้ามคืนคำนะ',*MO('-16%','+42Hz')),
169:('น้องถึง','ขอบคุณนะคะ ขอบคุณจริง ๆ ค่ะ',*BX('-14%','+8Hz')),
170:('เรน','ระบบร้องไห้ได้ด้วยเหรอครับ',*R('-2%','+18Hz')),
171:('โมจิ','แค่นี้เอง',*MO('-8%','+52Hz')),
172:('โมจิ','เก็บไว้ทำไม',*MO('-14%','+46Hz')),
173:('โมจิ','คนพวกนี้ ไม่มีใครจำได้แล้วนะ',*MO('-16%','+38Hz')),
174:('โมจิ','แม้แต่แม่ของเขา',*MO('-16%','+32Hz')),
175:('เครื่อง','ไม่พบสิ่งกีดขวาง',*RB)}
FX={'เรนใน':'lowpass=f=5200,aecho=.8:.7:95|190:.35|.22','จอมมาร':'bass=g=4:f=140,aecho=.8:.5:150|300:.16|.09','โมจิ':'highpass=f=170,treble=g=1.5:f=4200','เครื่อง':'highpass=f=200,lowpass=f=3600,tremolo=f=46:d=.55,chorus=.8:.8:20:.3:.3:2','ผู้นับ':'chorus=.8:.8:42:.22:.22:1.6,aecho=.8:.4:60:.14','ลิเวีย':'lowpass=f=9000','กอร์ก':'bass=g=2:f=160,treble=g=2:f=3500','เซเรน่า':'treble=g=1.5:f=4000','เรน':'treble=g=1:f=5000','อัลเดน':'bass=g=1:f=200','น้องถึง':'highpass=f=180,treble=g=2:f=4500'}
async def go(KS):
    ok=lambda k:os.path.exists(f'vo/r{k}.mp3') and os.path.getsize(f'vo/r{k}.mp3')>2000
    for k in KS:
        if os.path.exists(f'vo/r{k}.mp3') and '-f' in sys.argv:os.remove(f'vo/r{k}.mp3')
    for _ in range(12):
        Q=[k for k in KS if not ok(k)][:3]
        if not Q:break
        await asyncio.gather(*[say(L[k][1],L[k][2],f'vo/r{k}.mp3',L[k][3],L[k][4]) for k in Q])
def shape(k):
    w,t,v,r,p,s=L[k]
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'vo/r{k}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f},'+FX[w]+',silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,loudnorm=I=-18:TP=-2:LRA=7,aresample=48000','-ac','1',f'vf/{k}.wav'],check=True)
if __name__=='__main__':
    KS=[int(a) for a in sys.argv[1:] if a!='-f'] or [k for k in L if not os.path.exists(f'vf/{k}.wav')]
    asyncio.run(go(KS))
    for k in KS:
        try:shape(k);w=wave.open(f'vf/{k}.wav');print(k,L[k][0],round(w.getnframes()/w.getframerate(),2),L[k][1])
        except Exception as e:print(k,'MISSING',str(e)[:80])
