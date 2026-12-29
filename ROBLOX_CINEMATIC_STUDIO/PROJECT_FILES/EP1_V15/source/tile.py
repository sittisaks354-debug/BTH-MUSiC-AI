import sys,glob,cv2,numpy as np
from dev import dev
B='/tmp/claude-0/s/924393148190/scratchpad/v15/mo/'
for i in sys.argv[1:]:
    R=[]
    for p in sorted(glob.glob(B+i+'_???.exr')):
        a=(dev(p,1.25)*255).astype('u1');cv2.putText(a,'%.1f'%(int(p[-7:-4])/30),(3,14),0,.42,(0,255,255),1);R.append(a)
    c=14;R+=[np.zeros_like(R[0])]*(-len(R)%c);cv2.imwrite(B+i+'.jpg',np.vstack([np.hstack(R[j:j+c]) for j in range(0,len(R),c)]),[1,88])
