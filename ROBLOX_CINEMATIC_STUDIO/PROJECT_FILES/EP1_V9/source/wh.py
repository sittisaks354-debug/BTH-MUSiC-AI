import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','out/EP1_V9.mp4','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4')
m=WhisperModel('../v8/wh',device='cpu',compute_type='int8',cpu_threads=4)
for s in m.transcribe(a[:16000*97],language='th',beam_size=1)[0]:print(round(s.start,1),s.text,flush=True)
