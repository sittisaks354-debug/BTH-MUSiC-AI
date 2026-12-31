"""no pictures: moves every shot frame by frame and lists joints whose step is far bigger than the steps around it. jumps.py shots..."""
import sys;_a=sys.argv[1:];sys.argv=['x']
from shots4 import *
import eng,perf,numpy as np;perf.KICK.clear()
from eng import *
for sid in _a:
    film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);dur=DURS[sid];film.NOW=0;f=SHOTS[sid]();n=edl5.N30(sid);P=[];NM={};_J=[]
    import gc
    for J in gc.get_objects():
        if isinstance(J,dict) and 'root' in J and 'torso' in J:
            for a,o in J.items():
                if isinstance(o,bpy.types.Object):NM[o]=f"{J['root'].name}/{a}"
    O=None
    for k in range(n):
        t=min(k/30,dur)
        def setn(q):film7.NOWT=q;film.NOW=q
        eng.perform(f,t,dur,setn);film7.NOWT=t;bpy.context.view_layer.update()
        if O is None:O=[o for o in bpy.data.objects if o.type in('EMPTY','CAMERA')]
        P.append([tuple(o.matrix_world.translation) if not o.hide_render else (0,0,-99) for o in O])
    P=np.array(P);s=np.linalg.norm(np.diff(P,axis=0),axis=2);cut=round(edl5.IN.get(sid,-9)*30);bad={}
    for i in range(s.shape[1]):
        for k in range(2,n-3):
            if k+1 in(cut,cut-1) or s[k,i]>30 or s[k,i]<.09:continue
            w=np.concatenate([s[max(0,k-4):k,i],s[k+1:k+5,i]])
            if s[k,i]>3.2*np.median(w)+.06:bad.setdefault(k+1,[]).append((round(float(s[k,i]),2),NM.get(O[i],O[i].name)))
    print(sid,n,{k:(len(v),sorted(v)[::-1][:4]) for k,v in bad.items()} or 'smooth',flush=True)
