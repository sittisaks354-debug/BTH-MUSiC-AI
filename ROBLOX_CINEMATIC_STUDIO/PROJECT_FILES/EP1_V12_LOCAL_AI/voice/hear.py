# hear.py files... : what does the voice actually say? + loudness, pitch, length
import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('/tmp/claude-0/s/924393148190/scratchpad/v8/wh',compute_type='int8',cpu_threads=2)
def ld(f,sr=16000):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def f0(x,sr=16000):
    R=[]
    for i in range(0,len(x)-1024,512):
        w=x[i:i+1024]*np.hanning(1024)
        if np.sqrt((w*w).mean())<.01:continue
        c=np.correlate(w,w,'full')[1023:];a,b=sr//450,sr//60;k=a+int(np.argmax(c[a:b]))
        if c[k]>.35*c[0]:R.append(sr/k)
    return (round(np.median(R)),round(np.std(R))) if R else (0,0)
for f in sys.argv[1:]:
    x=ld(f);s,_=m.transcribe(x,language='th',beam_size=3);t=' '.join(a.text.strip() for a in s);print(f.split('/')[-1],round(len(x)/16000,2),'s f0',f0(x),'rms',round(20*np.log10(np.sqrt((x*x).mean())+1e-9),1),'|',t,flush=True)
