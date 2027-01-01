"""motion of every shot, measured the way quality_gate.py does it"""
import subprocess as sp,numpy as np,sys
from edl08 import *
f=sys.argv[1];w,h=90,160
v=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=30,scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,h,w).astype('f4')/255
d=np.abs(np.diff(v[::3],axis=0)).mean((1,2));print('all',round(float(np.median(d)),4))
print(*[f"{e[0]} {np.median(d[round(ST[e[0]]*10):round((ST[e[0]]+DUR[e[0]])*10)]):.4f}" for e in E],sep='  ')
