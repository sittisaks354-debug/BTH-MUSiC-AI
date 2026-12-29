"""t_word.py file word1 word2 ... : which spelling fits the sound better (mean log-probability of the forced beginning)"""
import sys,numpy as np
from faster_whisper import WhisperModel
import subprocess
from faster_whisper.tokenizer import Tokenizer
m=WhisperModel('/tmp/claude-0/s/924393148190/scratchpad/v8/wh',compute_type='int8',cpu_threads=2);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);f=m.feature_extractor(x)[:, :3000];f=np.pad(f,((0,0),(0,max(0,3000-f.shape[1]))),constant_values=f.min());enc=m.encode(f)
tk=Tokenizer(m.hf_tokenizer,m.model.is_multilingual,task='transcribe',language='th');sot=tk.sot_sequence+[tk.no_timestamps]
for w in sys.argv[2:]:
    t=tk.encode(w);r=m.model.align(enc,sot,[t],num_frames=3000//2,median_filter_width=7)[0];p=np.log(np.maximum(r.text_token_probs,1e-9));print(w,round(float(np.sum(p)),2),round(float(np.mean(p)),3),len(t))
