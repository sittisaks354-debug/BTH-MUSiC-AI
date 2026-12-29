"""lift.py in.wav out.wav a,b,dB [a,b,dB ...] : raises (or lowers) single quiet words, soft edges of 25 ms"""
import sys,numpy as np
from scipy.io import wavfile
r,x=wavfile.read(sys.argv[1]);d=x.dtype;x=x.astype(np.float64);g=np.zeros(len(x))
for q in sys.argv[3:]:
    a,b,db=map(float,q.split(','));t=np.arange(len(x))/r;w=np.clip((t-a)/.025+.5,0,1)*np.clip((b-t)/.025+.5,0,1);w=w*w*(3-2*w);g+=db*w
g=10**(g/20);x=x*(g[:,None] if x.ndim>1 else g);wavfile.write(sys.argv[2],r,x.astype(d) if d.kind=='f' else np.clip(x,-32767,32767).astype(d));print('ok',r,d)
