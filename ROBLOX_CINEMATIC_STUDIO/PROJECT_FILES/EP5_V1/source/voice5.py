"""EP.5 voices: all free (edge-tts). Gork, Serena, Livia, the gate keep the shaping of EP.3 and EP.4. Ren and Alden get the free voices closest to their old recordings (measured with feat.py)."""
from tts import *
import subprocess,wave,sys
M,F='th-TH-NiwatNeural','th-TH-PremwadeeNeural';BR,AN,AV='en-US-BrianMultilingualNeural','en-US-AndrewMultilingualNeural','en-US-AvaMultilingualNeural'
K=(M,'-12%','-16Hz',.96)
def R(r='-8%',p='+14Hz'):return(BR,r,p,1.05)
def A(r='-16%',p='+16Hz'):return(AN,r,p,1.04)
L={71:('เรน','จับมืออาจหลุดครับ ผูกเชือกดีกว่า',*R('-4%')),
72:('เซเรน่า','ถึงวงพรก่อนหินร่วงหมด พรเป็นของเรา',F,'-2%','+14Hz',1.04),
73:('เซเรน่า','ฉันตั้งใจกระโดดย่ะ!',F,'+4%','+22Hz',1.04),
74:('ลิเวีย','มันอ่านเลขค่ะ! เลขยิ่งสูง ยิ่งร่วงเร็ว!',F,'+4%','+6Hz',.99),
75:('เรน','อ้าว ไม่ร่วงครับ',*R('-6%','+20Hz')),
76:('เรน','งั้น ผมส่งให้เองครับ',*R('-6%','+18Hz')),
77:('กอร์ก','อย่าบอกใครนะ',M,'-10%','-12Hz',.91),
78:('เซเรน่า','เบา ๆ สิ ชุดฉันแพงนะ',F,'-2%','+14Hz',1.04),
79:('เรน','คุณอัลเดน เบาจังครับ',*R('-10%')),
80:('เรน','ถึงมือครบสี่ชิ้นครับ ไม่มีแตก!',*R('-2%','+22Hz')),
81:('ผู้นับ','ราคาของพร คือผู้แบก',*K),
82:('เรน','อ๋อ ค่าแบกเหรอครับ ผมไม่คิดเงินครับ',*R('-4%','+18Hz')),
83:('กอร์ก','ของหนักก็ต้องทิ้ง เป็นธรรมดา',M,'-16%','-12Hz',.91),
84:('เซเรน่า','อย่าร้องล่ะ ฉันเกลียดเสียงดัง',F,'-12%','+4Hz',1.04),
85:('เรน','ผมทำอะไรผิดหรือเปล่าครับ',*R('-14%','+12Hz')),
86:('เรน','บอกผมได้นะ ผมแก้ได้',*R('-16%','+10Hz')),
87:('ผู้นับ','หินมองไม่เห็นเขา ต้องมีคนปล่อยมือเอง',*K),
88:('อัลเดน','ถ้าฉันปล่อยมือ',*A('-20%')),
89:('อัลเดน','นายจะโกรธฉันไหม',*A('-18%')),
90:('เรน','ขอบคุณสำหรับแกงนะครับ',*R('-16%','+10Hz')),
91:('เรน','อร่อยมากเลย',*R('-20%','+8Hz')),
92:('อัลเดน','สอง... สาม',*A('-20%','+8Hz')),
93:('เรน','ได้ครับ',*R('-6%','+12Hz')),
94:('เรน','ทำไม ผมต้องเกรงใจคนที่ปล่อยมือผมด้วย',*R('-16%','+4Hz')),
95:('เรน','เจ็บนะเว้ย!',*R('+0%','+40Hz')),
96:('น้องถึง','ติ๊ง! คุณมีพัดสะดุใหม่ค่ะ',AV,'+0%','+20Hz',1.06)}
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
