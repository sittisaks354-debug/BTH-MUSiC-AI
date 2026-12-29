import sys
from faster_whisper import WhisperModel
m=WhisperModel('/tmp/claude-0/s/924393148190/scratchpad/v8/wh',device='cpu',compute_type='int8',cpu_threads=2)
import subprocess,numpy as np
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=m.transcribe(a,language='th',beam_size=2,vad_filter=False,condition_on_previous_text=False,temperature=0)
for x in s:print(round(x.start,1),round(x.end,1),x.text)
