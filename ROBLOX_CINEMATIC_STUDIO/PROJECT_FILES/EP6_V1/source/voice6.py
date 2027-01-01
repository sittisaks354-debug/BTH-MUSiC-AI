"""EP.6 voices: all free (edge-tts), the same shaping as EP.5."""
from tts import *
import subprocess,wave,sys
M,F='th-TH-NiwatNeural','th-TH-PremwadeeNeural';BR,AN,AV='en-US-BrianMultilingualNeural','en-US-AndrewMultilingualNeural','en-US-AvaMultilingualNeural'
K=(M,'-12%','-16Hz',.96)
def R(r='-8%',p='+14Hz'):return(BR,r,p,1.05)
def A(r='-16%',p='+16Hz'):return(AN,r,p,1.04)
BX=lambda r='+0%',p='+20Hz':(AV,r,p,1.06)
L={97:('น้องถึง','พัดสะดุใหม่ กำลังเดินทางมาค่ะ',*BX()),
98:('เรน','ใครส่งมาครับ',*R('-10%','+10Hz')),
99:('เรน','มีชื่อ ทุกชิ้นเลย',*R('-12%','+12Hz')),
100:('เรน','มันกินชื่อ',*R('-14%','+6Hz')),
101:('เรน','อันนี้ไม่ได้ครับ!',*R('+4%','+30Hz')),
102:('เรน','หนีสิ! ไม่ใช่ของนายสักหน่อย',*R('-4%','+14Hz')),
103:('เรน','ของมีชื่อ ก็ต้องมีคนรออยู่สิ',*R('-10%','+14Hz')),
104:('น้องถึง','พัดสะดุใกล้ถึงแล้วค่ะ',*BX()),
105:('เรน','ไม่รับได้ไหมครับ!',*R('+4%','+30Hz')),
106:('น้องถึง','ไม่ได้ค่ะ',*BX('-4%','+24Hz')),
107:('เรน','ขอทางหน่อยครับ!',*R('+2%','+28Hz')),
108:('เรน','ชิดซ้าย! ชิดขวา!',*R('+0%','+28Hz')),
109:('เรน','ถนนหมด!',*R('+4%','+34Hz')),
110:('เรน','ข้ามได้ด้วย!',*R('+0%','+30Hz')),
111:('เรน','อีกนิดเดียวนะ ลูกพี่',*R('-4%','+18Hz')),
112:('เรน','ของอยู่ทางโน้นครับ!',*R('+2%','+26Hz')),
113:('เรน','ซอยตัน',*R('-16%','+8Hz')),
114:('น้องถึง','พัดสะดุ มาถึงแล้วค่ะ',*BX()),
115:('เรน','ของพวกนี้ มีคนรออยู่นะ',*R('-12%','+10Hz')),
116:('น้องถึง','ต้องการส่งคืนผู้ส่งไหมคะ',*BX('-4%')),
117:('เรน','ส่งคืน... ได้ด้วยเหรอครับ',*R('-14%','+14Hz')),
118:('น้องถึง','ได้มาตลอดค่ะ แค่คุณไม่เคยกดเลย',*BX('-8%','+14Hz'))}
FX={'ผู้นับ':'chorus=.8:.8:42:.22:.22:1.6,aecho=.8:.4:60:.14','ลิเวีย':'lowpass=f=9000','กอร์ก':'bass=g=2:f=160,treble=g=2:f=3500','เซเรน่า':'treble=g=1.5:f=4000','เรน':'treble=g=1:f=5000','อัลเดน':'bass=g=1:f=200','น้องถึง':'highpass=f=180,treble=g=2:f=4500'}
async def go(KS):await asyncio.gather(*[say(L[k][1],L[k][2],f'vo/r{k}.mp3',L[k][3],L[k][4]) for k in KS])
def shape(k):
    w,t,v,r,p,s=L[k]
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'vo/r{k}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f},'+FX[w]+',silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,loudnorm=I=-18:TP=-2:LRA=7,aresample=48000','-ac','1',f'vf/{k}.wav'],check=True)
if __name__=='__main__':
    KS=[int(a) for a in sys.argv[1:]] or [k for k in L if not os.path.exists(f'vf/{k}.wav')]
    asyncio.run(go(KS))
    for k in KS:
        try:shape(k);w=wave.open(f'vf/{k}.wav');print(k,L[k][0],round(w.getnframes()/w.getframerate(),2),L[k][1])
        except Exception as e:print(k,'MISSING',str(e)[:80])
