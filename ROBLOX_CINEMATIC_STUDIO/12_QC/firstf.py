"""firstf.py ep [shots]: is the first picture of a shot, of a camera and of a render process the odd one out?"""
import sys,os,cv2,numpy as np,math
e=int(sys.argv[1]);sys.path.insert(0,f'/tmp/claude-0/s/924393148190/scratchpad/ep0{e}');m=__import__('edl4' if e==4 else f'edl0{e}')
Q={}
for l in open(f'/tmp/claude-0/s/924393148190/scratchpad/ep0{e}/queue{e}.txt'):
    q=l.split();Q[q[0]]=int(q[2])
def rd(s,k):
    p=f'/dev/shm/fr{e}/{s}_{k:03d}.webp';return cv2.resize(cv2.imread(p),(90,160),interpolation=3).astype('f4') if os.path.exists(p) else None
for s in sys.argv[2:] or m.DUR:
    n=m.N30(s);C=sorted({0}|{math.ceil(c*30-1e-6) for c in m.INS.get(s,[])}|{next((k for k in range(n) if k*Q[s]//n==p),0) for p in range(Q[s])})
    for c in C:
        a=[rd(s,k) for k in range(c,min(c+4,n))]
        if len(a)<4 or any(x is None for x in a):continue
        d=[float(np.abs(a[i]-a[i+1]).mean()) for i in range(3)];mx=np.abs(a[0]-a[1]).max(2);mx2=np.abs(a[1]-a[2]).max(2)
        if d[0]>1.7*max(d[1],d[2])+.25 or (mx>40).sum()>3*(mx2>40).sum()+25:print(s,c,[round(x,2) for x in d],int((mx>40).sum()),int((mx2>40).sum()))
print('checked')
