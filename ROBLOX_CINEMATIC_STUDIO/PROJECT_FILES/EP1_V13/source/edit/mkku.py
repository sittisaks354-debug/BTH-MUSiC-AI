"""mkku.py id ... : first picture (576x1024) -> HD key picture 1080x1920, and link the finished clip to the edit"""
import sys,os,cv2,numpy as np,time
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path.insert(0,E+'fx');import sr
for i in sys.argv[1:]:
    t=time.time();a=cv2.imread(f'{E}v13/o/{i}.png').astype(np.float32);y=sr.up(a,pre=1.);y=cv2.resize(y,(1080,1920),interpolation=cv2.INTER_AREA) if y.shape[:2]!=(1920,1080) else y;cv2.imwrite(f'{E}e13/ku/{i}.png',np.uint8(np.clip(y,0,255)));l=f'{E}e13/v/{i}'
    if not os.path.lexists(l):os.symlink(f'{E}v13/w/{i}',l)
    print(i,y.shape,round(time.time()-t,1),'s',flush=True)
