"""lowsheet.py out shot... : the small motion frames in time order, one shot per block, developed like the real film"""
import sys,glob,cv2,numpy as np,os
sys.path.insert(0,'../v17');from dev import dev
W=int(os.environ.get('W','104'));n=int(os.environ.get('N','18'));st=int(os.environ.get('ST','1'));R=[]
for s in sys.argv[2:]:
    q=[]
    for p in sorted(glob.glob(f'/dev/shm/e2/low/{s}_???.exr'))[::st]:
        a=cv2.resize((dev(p,1.1)*255).astype('u1'),(W,W*16//9));cv2.putText(a,os.path.basename(p)[:-4],(2,10),0,.32,(0,255,255),1);q.append(a)
    q+=[np.zeros((W*16//9,W,3),'u1')]*(-len(q)%n);R+=q
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]),[1,90])
