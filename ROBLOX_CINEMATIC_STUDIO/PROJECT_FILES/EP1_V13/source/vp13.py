"""vp13.py name=take[@speed[,longest pause]] ... : chosen V13 takes -> use13/<name>.wav (same cleaning and loudness as vp.py) + use13/seg.json"""
import sys,json,os,vp
from scipy.io import wavfile
J=json.load(open('use13/seg.json')) if os.path.exists('use13/seg.json') else {}
w=wavfile.write
for a in sys.argv[1:]:
    n,_,f=a.partition('=');f,_,sp=f.partition('@');sp,_,gap=sp.partition(',');vp.GAP.pop(n,None);vp.GAP.update({n:float(gap)} if gap else {})
    vp.wavfile.write=lambda p,sr,x,n=n:w(f'{vp.R}use13/{n}.wav',sr,x)
    J[n]=vp.run(n,f if f.startswith('/') else f'{vp.R}{f}.wav',sp=float(sp or 1.));print(n,f,J[n])
vp.wavfile.write=w;json.dump(J,open('use13/seg.json','w'))
