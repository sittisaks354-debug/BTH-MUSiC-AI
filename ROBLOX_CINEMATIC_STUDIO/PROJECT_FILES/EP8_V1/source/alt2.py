"""second take of Mochi's unclear lines: lower pitch, slower -> clearer words"""
from voice8 import *
import time
T={165:('ชื่อขนม! เรียก... อีกที ซิ','-12%','+32Hz',F,'โมจิ'),171:('แค่นี้ เอง','-24%','+20Hz',F,'โมจิ'),145:('ข้าคือ... จอมมาร แห่งก้นเหว!','-20%','-6Hz',M,'จอมมาร')}
for _ in range(60):
    Q=[k for k in T if not(os.path.exists(f'vt2/r{k}.mp3') and os.path.getsize(f'vt2/r{k}.mp3')>2000)][:1]
    if not Q:break
    k=Q[0]
    try:asyncio.run(asyncio.wait_for(say(T[k][0],T[k][3],f'vt2/r{k}.mp3',T[k][1],T[k][2]),50))
    except Exception as e:print(k,repr(e)[:80],flush=True)
    time.sleep(6)
for k in T:
    if os.path.exists(f'vt2/r{k}.mp3'):subprocess.run(['ffmpeg','-y','-v','error','-i',f'vt2/r{k}.mp3','-af','aresample=48000,'+FX[T[k][4]]+',silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,loudnorm=I=-18:TP=-2:LRA=7,aresample=48000','-ac','1',f'vt2/{k}.wav'])
print('made')
