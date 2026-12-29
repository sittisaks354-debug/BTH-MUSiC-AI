cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e13   # frames of finished cuts: sheet28.sh cut step
for c in "$@"; do python3 - $c <<'P'
import cv2,sys,numpy as np
c=sys.argv[1];v=cv2.VideoCapture(f'seg/{c}.mp4');F=[]
while 1:
    r,f=v.read()
    if not r:break
    F.append(cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA))
g=[cv2.cvtColor(cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA),6).astype(np.float32)/255 for f in F];m=[np.abs(b-a).mean()*30 for a,b in zip(g,g[1:])];K=np.linspace(0,len(F)-1,9).astype(int);cv2.imwrite(f'qc/s_{c}.jpg',np.hstack([F[k] for k in K]));print(c,len(F),'motion/s',round(float(np.mean(m)),3),'still frames',sum(x<.012 for x in m),'bright',round(float(np.mean([x.mean() for x in g])),3))
P
done
