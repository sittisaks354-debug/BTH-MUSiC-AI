"""lows.py out cols shots... : sheet of the small frames, each shot at its own exposure"""
import sys,glob,cv2,numpy as np,os
sys.path.insert(0,'../v17');sys.path.insert(0,'../ep02');from dev import dev
o,c=sys.argv[1],int(sys.argv[2]);I=[]
for s in sys.argv[3:]:
    F=sorted(glob.glob(f'/dev/shm/e4/low/{s}_???.exr'));a,b=.35,3.
    if not F:print('none',s);continue
    for _ in range(7):
        e=(a+b)/2;v=np.mean([dev(p,e).mean() for p in F[::max(1,len(F)//3)]])
        if v<.43:a=e
        else:b=e
    for p in F:
        x=(dev(p,e)*255).astype('u1').copy();k=os.path.basename(p)[:-4]
        for col,t in(((0,0,0),3),((80,255,255),1)):cv2.putText(x,k,(4,14),0,.42,col,t)
        I.append(x)
h,w=I[0].shape[:2];I=[cv2.resize(i,(w,h)) for i in I]
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88]);print(len(I))
