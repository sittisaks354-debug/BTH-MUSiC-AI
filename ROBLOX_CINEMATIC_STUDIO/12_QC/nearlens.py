"""nearlens.py ep [shots] : things that pass closer than .8 m in front of the lens: they fill the picture as a blurred patch for a frame or two"""
import sys,os
_ep=sys.argv[1];_a=sys.argv[2:];sys.argv=['x'];_d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{_ep}';os.chdir(_d);sys.path.insert(0,_d)
exec(f'from s{_ep}all import *')
import numpy as np,perf;perf.KICK.clear();import importlib;edl=importlib.import_module(f'edl0{_ep}')
tot=0
for sid in _a or list(edl.DUR):
    try:
        film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);bpy.context.scene.render.resolution_x=900;bpy.context.scene.render.resolution_y=1600;f=SHOTS[sid]();D_=DURS[sid];H={}
        def setn(q):film7.NOWT=q;film.NOW=q
        O=[o for o in bpy.data.objects if o.type=='MESH']
        for k in range(0,edl.N30(sid)):
            perform(f,k/30,D_,setn);bpy.context.view_layer.update();C=rig.CAM.matrix_world;c=np.array(C.translation);d=-np.array(C.col[2][:3]);fr=rig.CAM.data.view_frame(scene=bpy.context.scene);hx=max(v.x/-v.z for v in fr);hy=max(v.y/-v.z for v in fr);r_=np.array(C.col[0][:3]);u_=np.array(C.col[1][:3])
            P=np.array([o.matrix_world.translation for o in O])-c;z=P@d
            for i in np.nonzero((z>.02)&(z<.8))[0]:
                o=O[i]
                if o.hide_render:continue
                s=max(o.dimensions)/2;x,y=P[i]@r_,P[i]@u_
                if s>.005 and abs(x)<z[i]*hx+s and abs(y)<z[i]*hy+s:H.setdefault(o.data.materials[0].name if o.data.materials else '-',[]).append((k,round(float(z[i]),2),round(s,2)))
        for m,v in H.items():tot+=1;print('NL',sid,m,len(v),'times',v[:4],flush=True)
        if not H:print('NL',sid,'clean',flush=True)
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-300:],flush=True)
print('NLDONE',_ep,tot,flush=True)
