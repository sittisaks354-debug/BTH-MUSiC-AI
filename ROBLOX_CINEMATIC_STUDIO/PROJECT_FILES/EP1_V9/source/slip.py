import sys;sid=sys.argv[1];sys.argv=['x'];from film11 import *;import film11 as F
F.SID,F.W_,F.SPP,F.TH=sid,64,1,1;C,f=FN[sid]();A=C[0];f(0,None,0,0);P={}
for k in range(-10,N_[sid]):
    f(max(0,k)/24,1/24,0,0)
    if k<0:continue
    r=[k]
    for s in 'LR':
        p=np.array(A.JM['ft'+s].translation);q=P.get(s,p);P[s]=p;r+=[round(float(p[2]),2),round(float(np.hypot(*(p-q)[:2])*100),1)]
    h=A.JM['hips'].translation;print(*r,'hip',round(h.x,2),round(h.y,2),end=' | ' if k%3 else '\n')
