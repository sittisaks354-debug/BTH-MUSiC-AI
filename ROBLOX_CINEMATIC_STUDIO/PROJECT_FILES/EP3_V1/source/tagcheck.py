"""tagcheck.py shot... : numbers that cover each other or are cut by the frame edge (no rendering)"""
import sys;_a=sys.argv[1:];sys.argv=['x'];from shotsall import *
import eng,numpy as np
from bpy_extras.object_utils import world_to_camera_view as wc
sc=bpy.context.scene
def rect(o):
    b=np.array([wc(bpy.context.scene,rig.CAM,o.matrix_world@V(c))[:] for c in o.bound_box]);return b[:,0].min(),b[:,1].min(),b[:,0].max(),b[:,1].max(),b[:,2].min()
for sid in _a:
    try:
        film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);bpy.context.scene.render.resolution_x=900;bpy.context.scene.render.resolution_y=1600;f=SHOTS[sid]();n=round(DURS[sid]*30);seen={}
        TG=[q.__self__ for q in LATE if type(getattr(q,'__self__',None)).__name__=='Tag']
        def geo(G):return [c for c in [G]+list(G.children_recursive) if c.type in('MESH','FONT','CURVE')]
        for k in range(0,n,9):
            t=k/30
            def setn(q):film7.NOWT=q;film.NOW=q
            perform(f,t,DURS[sid],setn);bpy.context.view_layer.update();R=[]
            for i,g in enumerate(TG):
                if g.k<=.02:R.append(None);continue
                r=[rect(o) for o in geo(g.T[g.i])];r=(min(x[0] for x in r),min(x[1] for x in r),max(x[2] for x in r),max(x[3] for x in r),min(x[4] for x in r))
                R.append(r if r[4]>0 and r[2]>0 and r[0]<1 and r[3]>0 and r[1]<1 else None)
            for i,a in enumerate(R):
                if a is None:continue
                if a[0]<-.005 or a[2]>1.005:seen.setdefault(('cut',i),[]).append(round(t,1))
                for j in range(i):
                    b=R[j]
                    if b and min(a[2],b[2])-max(a[0],b[0])>.004 and min(a[3],b[3])-max(a[1],b[1])>.004:seen.setdefault(('over',j,i),[]).append(round(t,1))
        print(sid,'tags',len(TG),'CHECK' if seen else 'clean',{k:(len(v),v[0]) for k,v in seen.items()},flush=True)
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-500:],flush=True)
