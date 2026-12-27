import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('wh',device='cpu',compute_type='int8',cpu_threads=4)
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
if __name__=="__main__":
  for f in sys.argv[1:]:
      s,_=m.transcribe(pcm(f),language='th',beam_size=3); print(f,'|',''.join(x.text for x in s),flush=True)
