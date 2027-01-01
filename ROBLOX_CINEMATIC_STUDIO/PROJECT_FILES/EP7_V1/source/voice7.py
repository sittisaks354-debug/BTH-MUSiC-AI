"""EP.7 voices: all free (edge-tts), the same shaping as EP.6."""
from tts import *
import subprocess,wave,sys
M,F='th-TH-NiwatNeural','th-TH-PremwadeeNeural';BR,AN,AV='en-US-BrianMultilingualNeural','en-US-AndrewMultilingualNeural','en-US-AvaMultilingualNeural'
K=(M,'-12%','-16Hz',.96)
def R(r='-8%',p='+14Hz'):return(BR,r,p,1.05)
def A(r='-16%',p='+16Hz'):return(AN,r,p,1.04)
BX=lambda r='+0%',p='+20Hz':(AV,r,p,1.06)
L={119:('เรน','มี... มีของมาส่งครับ',*R('-8%','+20Hz')),
120:('เรน','ทางออก!',*R('+0%','+28Hz')),
121:('น้องถึง','ผู้รับให้คะแนน ดาวเดียวค่ะ',*BX()),
122:('เรน','เมื่อกี้... ผมทำเหรอ',*R('-14%','+12Hz')),
123:('น้องถึง','ก่อนใช้งาน กรุณาอ่านข้อตกลง เก้าร้อยหน้าค่ะ',*BX('+10%')),
124:('เรน','มีฉบับย่อไหมครับ!',*R('+4%','+32Hz')),
125:('น้องถึง','ต้องรับก่อน ถึงจะคืนได้ค่ะ',*BX('+0%')),
126:('น้องถึง','ขออภัยค่ะ เราไม่ทำร้ายใครก่อน',*BX('+4%')),
127:('เรน','อ๋อ! ต้องรับก่อน',*R('-4%','+22Hz')),
128:('เรน','เข้าแถวครับ! รับบัตรคิวด้วย',*R('+2%','+24Hz')),
129:('เรน','คิวต่อไปครับ!',*R('+2%','+28Hz')),
130:('น้องถึง','ของค้างส่ง ยังมีอีกเยอะเลยค่ะ',*BX('-2%')),
131:('เรน','อันนี้... ไว้ก่อนนะครับ',*R('-16%','+8Hz')),
132:('เรน','ไม่ต้องดันครับ!',*R('+4%','+32Hz')),
133:('เรน','เขาโดนล่ามไว้',*R('-14%','+8Hz')),
134:('น้องถึง','หนักเกินไปค่ะ หลบเถอะลูก... ลูกค้า!',*BX('+6%','+26Hz')),
135:('เรน','ผมแบกของหนักมาทั้งชีวิต แค่นี้... ได้ครับ',*R('-10%','+8Hz')),
136:('เรน','มีของมาส่งครับ',*R('-14%','+2Hz')),
137:('เรน','เซ็นรับ... ด้วยครับ',*R('-8%','+20Hz')),
138:('เรน','เก่งขึ้นตั้งเยอะ เลขเท่าเดิมเลย',*R('-4%','+16Hz')),
139:('น้องถึง','ระบบไม่รู้ จะเขียนยังไงค่ะ',*BX('+4%')),
140:('น้องถึง','น้ำหนักเกินค่ะ',*BX('-4%','+22Hz'))}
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
