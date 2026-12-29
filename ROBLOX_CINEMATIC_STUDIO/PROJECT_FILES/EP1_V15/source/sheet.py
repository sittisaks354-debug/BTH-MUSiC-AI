"""sheet.py out dir shot... : V15 test frames in a row"""
import sys,glob,cv2,numpy as np,os
from dev import dev
W=int(os.environ.get('W','400'));e=float(os.environ.get('E','1.25'));R=[]
for s in sys.argv[3:]:
    for p in sorted(glob.glob(f'{sys.argv[2]}/{s}_???.exr')):
        a=(dev(p,e)*255).astype('u1');m=a.mean()/255;a=cv2.resize(a,(W,W*16//9));cv2.putText(a,'%s %.2f'%(os.path.basename(p)[:-4],m),(8,24),0,.6,(0,255,255),2);R.append(a)
n=int(os.environ.get('N','6'));R+=[np.zeros_like(R[0])]*(-len(R)%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]),[1,88])
