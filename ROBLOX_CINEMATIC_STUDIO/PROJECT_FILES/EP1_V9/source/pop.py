import cv2,numpy as np
from edl11 import *
from concurrent.futures import ThreadPoolExecutor
def job(s):
    g=[cv2.GaussianBlur(cv2.resize(cv2.imread(f'fr/{s}_{k:03d}.jpg'),(108,192),interpolation=3),(0,0),1.5).astype('f4').mean(2) for k in range(N_[s])];c={round(x*24) for e in E if e[0]==s for x in e[3]};o=[]
    for k in range(1,len(g)-1):
        if {k,k+1}&c:continue
        d=np.abs(g[k]-(g[k-1]+g[k+1])/2);b=np.abs(g[k+1]-g[k-1]);m=np.clip(d-b*.75-6,0,None);o.append((round(float(m.mean()),2),s,k))
    return sorted(o)[-2:]
R=[x for r in ThreadPoolExecutor(4).map(job,ORDER) for x in r]
for x in sorted(R)[::-1][:14]:print(*x)
