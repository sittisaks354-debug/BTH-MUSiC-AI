"""clash.py shot... : finds people whose bodies run through each other (no rendering)"""
import sys;import sys as _s;_a=_s.argv[1:];_s.argv=['x'];from shotsall import *;_s.argv=['x']+_a;from mathutils import Matrix
import eng,numpy as np
def boxes(J):
    B={}
    for k in('torso','head','armLH','armRH','armL','armR','legL','legR'):
        if k not in J:continue
        r=J[k];best=None
        for o in [r]+list(r.children):
            if o.type=='MESH' and o.name not in HAIR.get(id(J),()):
                b=np.array(o.bound_box);v=np.prod(b.max(0)-b.min(0)+1e-6)
                if best is None or v>best[0]:best=(v,o,b.min(0),b.max(0))
        if best:B[k]=best[1:]
    return B
HAIR={}
for sid in sys.argv[1:]:
    try:
        film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);f=SHOTS[sid]();P=eng.perf.CH;n=round(DURS[sid]*30);seen={}
        for J in P:HAIR[id(J)]={o.name for o in J.get('_hair',[])}
        BX=[boxes(J) for J in P]
        for k in range(0,n,6):
            t=k/30
            def setn(q):film7.NOWT=q;film.NOW=q
            perform(f,t,DURS[sid],setn);bpy.context.view_layer.update()
            for i in range(len(P)):
                for part in('torso','head'):
                    if part not in BX[i]:continue
                    o,lo,hi=BX[i][part];M=o.matrix_world.inverted()
                    for j in range(len(P)):
                        if i==j:continue
                        for p2,(o2,l2,h2) in BX[j].items():
                            g=np.stack(np.meshgrid(*[np.linspace(l2[a],h2[a],5) for a in range(3)]),-1).reshape(-1,3);X=np.array(M@o2.matrix_world);q=g@X[:3,:3].T+X[:3,3];m=.06*(hi-lo);ins=((q>lo+m)&(q<hi-m)).all(1).sum()
                            if ins>2:seen.setdefault((i,part,j,p2),[]).append((round(t,1),int(ins)))
        print(sid,'people',len(P),[len(b) for b in BX],'CLASH' if seen else 'clean',{k:v[:4] for k,v in seen.items()},flush=True)
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-400:],flush=True)
