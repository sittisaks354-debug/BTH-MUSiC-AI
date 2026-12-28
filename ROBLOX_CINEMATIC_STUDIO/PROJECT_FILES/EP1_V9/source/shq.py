import sys;L=sys.argv[1:];sys.argv=['x'];from film11 import *;import film11 as F
for sid in L:
    F.SID,F.W_,F.SPP,F.TH=sid,64,1,1;M=[];o=perf.look
    try:
        C,f=FN[sid]();q=perf.shake
        def rec(now):r=q(now);M.append(max(map(abs,r)));return r
        perf.shake=rec
        for k in range(0,N_[sid],2):F.ST_.tick(k/24,k/N_[sid]);M.append(0);n=len(M);f(k/24,1/24 if k else None,k/N_[sid],0)
        perf.shake=q;print('S',sid,round(max(M),4),sum(m>.002 for m in M),flush=True)
    except Exception as e:print('ERR',sid,e,flush=True)
