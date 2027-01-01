"""EP.4 new voices: free Thai voices (edge-tts), same shaping per character as EP.3. Ren and Alden stay on recordings we already own."""
from tts import *
import subprocess,re,shutil,wave
M,F='th-TH-NiwatNeural','th-TH-PremwadeeNeural'
G=(M,'-6%','-8Hz',.91);S_=(F,'-2%','+14Hz',1.04);V_=(F,'-4%','-6Hz',.98);K=(M,'-12%','-16Hz',.96)
L={51:('กอร์ก','ของหนัก ให้ไอ้ลบศูนย์แบก!',*G),
52:('เซเรน่า','ถึงประตูหินก่อนเห็ดดับ จะขอพรอะไรก็ได้',*S_),
53:('ลิเวีย','ระวังหัว! มันกินเลข!',F,'+2%','+6Hz',.99),
54:('กอร์ก','เลขข้า! เอาเลขข้าคืนมา!',M,'+2%','-4Hz',.91),
55:('ลิเวีย','ถ้าเลขหมด เขาจะหายไป!',F,'+4%','+6Hz',.99),
56:('เซเรน่า','ก็แค่วุ้น! ดูฉันนี่!',F,'+2%','+18Hz',1.04),
57:('เซเรน่า','นั่นเลขของฉันย่ะ!',F,'+6%','+22Hz',1.04),
58:('กอร์ก','ข้าไม่ได้ขอให้ช่วยนะ',M,'-14%','-10Hz',.91),
59:('ลิเวีย','ถึงประตูแล้ว คุณจะขออะไรคะ',F,'-8%','-8Hz',.98),
60:('กอร์ก','ขากลับ ของมันเบาลงไง',M,'-16%','-12Hz',.91),
61:('เซเรน่า','ก็ ยี่สิบไง ถามทำไม',F,'-10%','+4Hz',1.04),
62:('ผู้นับ','ผู้แบก รับแล้ว',*K),
63:('กอร์ก','ข้ารู้ทาง!',M,'-4%','-6Hz',.91)}
FX={'ผู้นับ':'chorus=.8:.8:42:.22:.22:1.6,aecho=.8:.4:60:.14','ลิเวีย':'lowpass=f=9000','กอร์ก':'bass=g=2:f=160,treble=g=2:f=3500','เซเรน่า':'treble=g=1.5:f=4000'}
async def go():await asyncio.gather(*[say(t,v,f'vo/r{k}.mp3',r,p) for k,(w,t,v,r,p,s) in L.items() if not os.path.exists(f'vo/r{k}.mp3')])
def shape(k):
    w,t,v,r,p,s=L[k]
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'vo/r{k}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f},'+FX[w]+',silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,loudnorm=I=-18:TP=-2:LRA=7,aresample=48000','-ac','1',f'vf/{k}.wav'],check=True)
OLD={13:'../ep02/vf/13.wav',18:'../v9/vf/18.wav',22:'../ep02/vf/22.wav',24:'../ep02/vf/24.wav',25:'../ep02/vf/25.wav',27:'../ep03/vf/27.wav'}   # Ren and Alden, already recorded
if __name__=='__main__':
    asyncio.run(go());[shape(k) for k in L if os.path.exists(f'vo/r{k}.mp3') and os.path.getsize(f'vo/r{k}.mp3')>2000];[shutil.copy(p,f'vf/{k}.wav') for k,p in OLD.items()]
    for k in [*L,*OLD]:
        try:w=wave.open(f'vf/{k}.wav');print(k,round(w.getnframes()/w.getframerate(),2),L.get(k,('',''))[1])
        except Exception as e:print(k,'MISSING',e)
