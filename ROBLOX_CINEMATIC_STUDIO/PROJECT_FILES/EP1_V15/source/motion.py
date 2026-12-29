"""tiny motion check: 10 frames a second of whole shots, tiled per shot"""
import sys,cv2,numpy as np,os
from shots import *
import eng;from dev import dev
for i in sys.argv[1:]:
    n=int(DURS[i]*30);fr=list(range(0,n,3))
    try:render(i,fr,'/tmp/claude-0/s/924393148190/scratchpad/v15/mo/%s_%03d.exr',180,2,1,1)
    except Exception:import traceback;print('ERR',i,traceback.format_exc()[-500:],flush=True);continue
    R=[]
    for k in fr:
        a=(dev(D+f'v15/mo/{i}_{k:03d}.exr',1.25)*255).astype('u1');cv2.putText(a,'%.1f'%(k/30),(3,14),0,.42,(0,255,255),1);R.append(a)
    c=14;R+=[np.zeros_like(R[0])]*(-len(R)%c);cv2.imwrite(D+f'v15/mo/{i}.jpg',np.vstack([np.hstack(R[j:j+c]) for j in range(0,len(R),c)]),[1,88])
