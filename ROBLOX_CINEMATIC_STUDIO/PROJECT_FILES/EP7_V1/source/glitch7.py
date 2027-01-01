"""glitch.py : single frames that do not fit between their two neighbours (all rendered frames)"""
import cv2,numpy as np,os
from concurrent.futures import ThreadPoolExecutor as P
import sys,edl07 as edl
O=sys.argv[1:] or [e[0] for e in edl.E ]
def rd(p):return cv2.resize(cv2.imread(p),(90,160),interpolation=3).astype('f4')
for s in O:
    n=edl.N30(s);f=[f'/dev/shm/fr7/{s}_{k:03d}.webp' for k in range(n)]
    with P(4) as x:a=list(x.map(rd,f))
    d=lambda i,j:float(np.abs(a[i]-a[j]).mean());cut=[int(np.ceil(c*30-1e-6)) for c in edl.INS.get(s,[])]
    out=[(k,round(min(d(k-1,k),d(k,k+1)),1),round(d(k-1,k+1),1)) for k in range(1,n-1) if k not in cut and k+1 not in cut and min(d(k-1,k),d(k,k+1))>1.25*d(k-1,k+1)+.8]
    # also a jump that stays: much bigger step than the steps around it
    st=[d(k-1,k) for k in range(1,n)];j=[(k+1,round(st[k],1)) for k in range(2,len(st)-2) if st[k]>3*np.median(st[max(0,k-5):k+6])+2 and k+1 not in cut]
    if out or j:print(s,n,'single',out,'jump',j,flush=True)
print('done')
