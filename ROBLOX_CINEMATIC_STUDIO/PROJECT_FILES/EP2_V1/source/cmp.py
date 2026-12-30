"""cmp.py out width target frames... : developed like the film, each at the same brightness target"""
import sys,cv2,numpy as np,os
sys.path.insert(0,'../v17');from dev import dev
W=int(sys.argv[2]);T=float(sys.argv[3]);R=[]
for p in sys.argv[4:]:
    a,b=.4,1.8
    for _ in range(6):
        m=(a+b)/2
        if dev(p,m).mean()<T:a=m
        else:b=m
    i=cv2.resize((dev(p,(a+b)/2)*255).astype('u1'),(W,W*16//9));cv2.putText(i,os.path.basename(p)[:-4]+' %.2f'%a,(4,14),0,.42,(0,255,255),1);R.append(i)
n=int(os.environ.get('N','6'));R+=[np.zeros_like(R[0])]*(-len(R)%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]),[1,92])
