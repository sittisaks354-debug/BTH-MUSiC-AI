"""tagvis.py shot... : numbers hidden behind something, tested with sight lines from the lens (no rendering)"""
import sys;_a=sys.argv[1:];sys.argv=['x'];from s5all import *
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
        for k in range(0,n,12):
            t=k/30
            def setn(q):film7.NOWT=q;film.NOW=q
            perform(f,t,DURS[sid],setn);bpy.context.view_layer.update();R=[]
            for i,g in enumerate(TG):
                if g.k<=.02:R.append(None);continue
                r=[rect(o) for o in geo(g.T[g.i])];r=(min(x[0] for x in r),min(x[1] for x in r),max(x[2] for x in r),max(x[3] for x in r),min(x[4] for x in r))
                R.append(r if r[4]>0 and r[2]>0 and r[0]<1 and r[3]>0 and r[1]<1 else None)
            dg=bpy.context.evaluated_depsgraph_get();cp=rig.CAM.matrix_world.translation
            for i,g in enumerate(TG):
                if R[i] is None or R[i][0]<0 or R[i][2]>1:continue
                own={o.name for o in geo(g.T[g.i])};h=m=0;who={}
                for o in geo(g.T[g.i]):
                    bb=[V(c) for c in o.bound_box];lo=V([min(c[q] for c in bb) for q in range(3)]);hi=V([max(c[q] for c in bb) for q in range(3)])
                    for fx in(.1,.3,.5,.7,.9):
                        for fy in(.1,.5,.9):
                            p=o.matrix_world@V((lo.x+(hi.x-lo.x)*fx,(lo.y+(hi.y-lo.y)*(fy if hi.y-lo.y>hi.z-lo.z else 0)),lo.z+(hi.z-lo.z)*(fy if hi.z-lo.z>=hi.y-lo.y else .5)));d=p-cp;m+=1;q=cp.copy();left=d.length-.06
                            for _ in range(6):   # see through light shafts, dust and glass
                                ok,loc,nr,ix,ob,mw=bpy.context.scene.ray_cast(dg,q,d.normalized(),distance=max(0,left))
                                if not ok or ob.name in own:break
                                if ob.hide_render or ob.visible_camera is False or any(w in (ob.active_material.name if ob.active_material else '').lower() for w in('ray','shaft','jel','glow','dust','mote','fog')):q=loc+d.normalized()*.01;left=d.length-.06-(q-cp).length;continue
                                h+=1;nm=(ob.active_material.name if ob.active_material else ob.name);who[nm]=who.get(nm,0)+1;break
                if h/m>.15:seen.setdefault((i,g.J['n'] if g.J and 'n' in g.J else '?'),[]).append((round(t,1),round(h/m,2),max(who,key=who.get)))
        print(sid,'tags',len(TG),'HIDDEN' if seen else 'clean',{k:(len(v),v[0],max(v,key=lambda z:z[1])) for k,v in seen.items()},flush=True)
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-500:],flush=True)
