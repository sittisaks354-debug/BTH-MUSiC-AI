import sys,cv2,numpy as np
sys.path.insert(0,'../v17');sys.path.insert(0,'../ep02');from dev import dev
o,c=sys.argv[1],int(sys.argv[2]);I=[]
for a in sys.argv[3:]:
    s,ks=a.split('@')
    for k in ks.split(','):
        p=f'/dev/shm/e5/st/{s}_{int(k):03d}.exr'
        try:dev(p,1)
        except Exception:print('none',a);continue
        lo,hi=.2,4.
        for _ in range(7):
            e=(lo+hi)/2
            if dev(p,e).mean()<.43:lo=e
            else:hi=e
        x=(dev(p,e)*255).astype('u1').copy();r=x[...,2].mean()/255-x[...,0].mean()/255
        for col,t in(((0,0,0),3),((80,255,255),1)):cv2.putText(x,f'{s}@{k} e{e:.2f} rb{r:.2f}',(4,14),0,.42,col,t)
        I.append(x)
h,w=I[0].shape[:2];I=[cv2.resize(i,(w,h)) for i in I]
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88])
