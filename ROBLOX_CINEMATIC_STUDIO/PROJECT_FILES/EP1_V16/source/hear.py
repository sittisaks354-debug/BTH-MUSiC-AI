"""hear.py file : what a speech recogniser hears in the finished mix, with times"""
import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('/tmp/claude-0/s/924393148190/scratchpad/v8/wh',device='cpu',compute_type='int8',cpu_threads=2)
for s in m.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32),language='th',beam_size=5,condition_on_previous_text=False)[0]:print(f'{s.start:5.1f}-{s.end:5.1f} {s.text}',flush=True)
print('END')
