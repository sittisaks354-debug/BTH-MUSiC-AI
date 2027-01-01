"""second take of Mochi's unclear lines: lower pitch, slower -> clearer words"""
from voice8 import *
import time
T={146:('จงส่ง... ขนมมา','-14%','+30Hz'),151:('ข้า ไม่ได้หิวนะ!','-10%','+34Hz'),154:('ก็คนรับ... ยังไม่มานี่','-18%','+24Hz'),156:('สามร้อยปีเอง','-20%','+28Hz'),159:('ปล่อยข้าเถอะ... ข้าหมดอายุแล้ว','-16%','+28Hz'),171:('แค่นี้เอง','-18%','+30Hz'),172:('เก็บไว้ ทำไม','-20%','+26Hz'),152:('นี่... นายพลก้อน นั่นก็... นายพลก้อน','-12%','+34Hz'),148:('เจ้า ไม่กลัวข้าเลยรึ!','-10%','+36Hz')}
for _ in range(40):
    Q=[k for k in T if not(os.path.exists(f'vt2/r{k}.mp3') and os.path.getsize(f'vt2/r{k}.mp3')>2000)][:1]
    if not Q:break
    k=Q[0]
    try:asyncio.run(asyncio.wait_for(say(T[k][0],F,f'vt2/r{k}.mp3',T[k][1],T[k][2]),50))
    except Exception as e:print(k,repr(e)[:80],flush=True)
    time.sleep(6)
for k in T:
    if os.path.exists(f'vt2/r{k}.mp3'):subprocess.run(['ffmpeg','-y','-v','error','-i',f'vt2/r{k}.mp3','-af','aresample=48000,'+FX['โมจิ']+',silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,loudnorm=I=-18:TP=-2:LRA=7,aresample=48000','-ac','1',f'vt2/{k}.wav'])
print('made')
