import cv2,numpy as np
from edl11 import *
from concurrent.futures import ThreadPoolExecutor
def job(s):
    g=[cv2.cvtColor(cv2.resize(cv2.imread(f'fr/{s}_{k:03d}.jpg'),(216,384),interpolation=3),6).astype('f4') for k in range(N_[s])];w=cv2.createHanningWindow((216,384),cv2.CV_32F);c={round(x*24) for e in E if e[0]==s for x in e[3]}
    v=np.array([(0,0) if k in c else cv2.phaseCorrelate(g[k-1],g[k],w)[0] for k in range(1,len(g))])*5
    a=np.linalg.norm(np.diff(v,axis=0),axis=1);return round(float(np.percentile(a,80)),1),s
print(sorted(ThreadPoolExecutor(4).map(job,ORDER))[::-1])
