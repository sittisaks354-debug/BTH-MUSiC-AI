"""EP.3 new voices: free Thai voices (edge-tts), shaped per character. Ren, Alden and mother stay on the recordings we already have."""
from tts import *
import subprocess,re
M,F='th-TH-NiwatNeural','th-TH-PremwadeeNeural'
# id: who, spoken text, voice, rate, pitch, size (below 1 = bigger body, lower voice)
L={31:('กอร์ก','เฮ้ย! ผู้กล้าคุกเข่า ให้ไอ้ลบศูนย์เนี่ยนะ!',M,'-6%','-8Hz',.91),
32:('กอร์ก','อยากนั่งโต๊ะนี้เหรอ ยกหม้อแกงไปให้ถึง ก่อนเทียนดับ',M,'-4%','-8Hz',.91),
33:('เซเรน่า','หกสักหยด ก็กลับบ้านไปซะ',F,'-4%','+14Hz',1.04),
34:('กอร์ก','ดูข้าเป็นตัวอย่าง!',M,'-14%','-8Hz',.91),
35:('กอร์ก','อ๊ากกก!',M,'-30%','-8Hz',.91),
36:('เซเรน่า','เป็นไปไม่ได้!',F,'-6%','+26Hz',1.04),
37:('ประตู','ขออภัยค่ะ ไม่มีใครอยู่หน้าประตู',F,'+4%','+30Hz',1.08),
38:('เซเรน่า','ประตูนี้ เปิดให้แต่คนที่มีเลขย่ะ',F,'+6%','+16Hz',1.04),
39:('กอร์ก','แกง! แกงของข้า!',M,'-8%','-8Hz',.91),
40:('ประตู','ยินดีต้อนรับค่ะ',F,'+4%','+30Hz',1.08),
41:('ลิเวีย','อย่าขอบคุณฉันเลย',F,'-14%','-12Hz',.98),
42:('กอร์ก','ให้ผ่าน',M,'-12%','-8Hz',.91),
43:('ลิเวีย','ต้องเป็นเขาจริง ๆ เหรอ',F,'-14%','-10Hz',.98),
44:('ผู้นับ','เหลืออีกกี่คืน ผู้กล้า',M,'-10%','-16Hz',.96),
45:('ลิเวีย','ระวัง!',F,'+6%','+18Hz',.99)}
FX={'ประตู':'flanger=delay=3:depth=1.2:regen=20,highpass=f=280,aecho=.7:.5:28:.22','ผู้นับ':'chorus=.8:.8:42:.22:.22:1.6,aecho=.8:.4:60:.14','ลิเวีย':'lowpass=f=9000','กอร์ก':'bass=g=2:f=160,treble=g=2:f=3500','เซเรน่า':'treble=g=1.5:f=4000'}
async def go():await asyncio.gather(*[say(t,v,f'vo/r{k}.mp3',r,p) for k,(w,t,v,r,p,s) in L.items() if not os.path.exists(f'vo/r{k}.mp3')])
def shape(k):
    w,t,v,r,p,s=L[k];os.makedirs('vf',exist_ok=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'vo/r{k}.mp3','-af',f'aresample=48000,asetrate={int(48000*s)},aresample=48000,atempo={1/s:.4f},'+FX[w]+',silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,loudnorm=I=-18:TP=-2:LRA=7,aresample=48000','-ac','1',f'vf/{k}.wav'],check=True)
if __name__=='__main__':
    asyncio.run(go());[shape(k) for k in L if os.path.exists(f'vo/r{k}.mp3')]
    import wave
    for k in L:
        try:w=wave.open(f'vf/{k}.wav');print(k,L[k][0],round(w.getnframes()/w.getframerate(),2),L[k][1])
        except Exception as e:print(k,'MISSING',e)
