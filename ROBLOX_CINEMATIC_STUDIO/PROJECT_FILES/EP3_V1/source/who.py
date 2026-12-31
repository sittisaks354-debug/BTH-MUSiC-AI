"""who.py shot t x y (0-1 from top left): which object is under this pixel"""
import sys;_a=sys.argv[1:];sys.argv=['x']
from shotsall import *
import eng,film,film7,perf,rig;perf.KICK.clear()
sid,t=_a[0],float(_a[1]);film7.SID=sid;film.SH={};LATE.clear();film7.setup(90,1,1);film.NOW=0;f=SHOTS[sid]()
def setn(q):film7.NOWT=q;film.NOW=q
eng.perform(f,t,DURS[sid],setn);c=rig.CAM;s=bpy.context.scene;bpy.context.view_layer.update()
for q in _a[2:]:
    x,y=map(float,q.split(','));fr=c.data.view_frame(scene=s);xs=[v.x for v in fr];ys=[v.y for v in fr];d=V((min(xs)+(max(xs)-min(xs))*x,max(ys)-(max(ys)-min(ys))*y,fr[0].z));o=c.matrix_world.translation;w=(c.matrix_world.to_3x3()@d).normalized();h=s.ray_cast(bpy.context.evaluated_depsgraph_get(),o,w)
    print(q,h[0],[round(v,2) for v in h[1]],h[4] and h[4].name,h[4] and [m.name for m in h[4].data.materials],h[4] and [round(v,2) for v in h[4].dimensions])
