"""numclip.py shot... : free-standing numbers (Num) cut by the edge of the picture"""
import sys;_a=sys.argv[1:];sys.argv=['x'];from s8all import *
from bpy_extras.object_utils import world_to_camera_view as wc
import numpy as np
for sid in _a:
    film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);bpy.context.scene.render.resolution_x=900;bpy.context.scene.render.resolution_y=1600;f=SHOTS[sid]();n=round(DURS[sid]*30)
    NS=[q.__self__ for q in LATE if type(getattr(q,'__self__',None)).__name__ in('Num','Tag')];out=[]
    for k in range(0,n,6):
        def setn(q):film7.NOWT=q;film.NOW=q
        perform(f,k/30,DURS[sid],setn);bpy.context.view_layer.update()
        for a,N in enumerate(NS):
            for i,G in enumerate(N.T):
                for o in [G]+list(G.children_recursive):
                    if o.type not in('MESH','FONT','CURVE') or o.hide_render:continue
                    if type(N).__name__=='Num' and not(N.on and N.on[0]==i and N.on[4]>.02):continue
                    if type(N).__name__=='Tag' and (N.k<=.02 or i!=N.i):continue
                    b=np.array([wc(bpy.context.scene,rig.CAM,o.matrix_world@V(c))[:] for c in o.bound_box]);x0,y0,x1,y1=b[:,0].min(),b[:,1].min(),b[:,0].max(),b[:,1].max()
                    out.append((k,type(N).__name__,i,round(x0,2),round(x1,2),round(1-y1,2),round(1-y0,2)))
    print(sid);[print('  ',*o) for o in out if o[3]<.01 or o[4]>.99 or o[5]<.01 or '-v' in _a]
