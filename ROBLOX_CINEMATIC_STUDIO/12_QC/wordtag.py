"""wordtag.py ep [shots] : sound words, titles and panels (2D) that lie on a head number (3D). no rendering"""
import sys,os
_ep=sys.argv[1];_a=sys.argv[2:];sys.argv=['x'];os.chdir(f'/tmp/claude-0/s/924393148190/scratchpad/ep0{_ep}');sys.path.insert(0,'.')
exec(f'from s{_ep}all import *')
import eng,cv2,numpy as np
os.chdir(f'/tmp/claude-0/s/924393148190/scratchpad/ep0{_ep}')
from bpy_extras.object_utils import world_to_camera_view as wc
src=open(f'post{_ep}.py').read();i=src.index('SIGN=dict(');j=src.index('for s_ in SIGN.get');SIGN=eval(src[i+5:j].strip())
def box(g):
    P=cv2.imread(f'ui{_ep}/{g[1 if g[0]=="L" else 0]}.png',-1);h,w=P.shape[:2];al=P[...,3]>60;ys,xs=al.any(1).nonzero()[0],al.any(0).nonzero()[0]
    if g[0]=='L':nm,a,b=g[1:4];cx,cy=40+w/2,110
    else:nm,a,b,cx,cy=g[:5]
    return nm,a,b,(cx-w/2+xs[0],cy-h/2+ys[0],cx-w/2+xs[-1],cy-h/2+ys[-1])
def rect(o):
    b=np.array([wc(bpy.context.scene,rig.CAM,o.matrix_world@V(c))[:] for c in o.bound_box]);return b[:,0].min()*1080,(1-b[:,1].max())*1920,b[:,0].max()*1080,(1-b[:,1].min())*1920,b[:,2].min()
geo=lambda G:[c for c in [G]+list(G.children_recursive) if c.type in('MESH','FONT','CURVE')]
tot=0
for sid in _a or [s for s in DURS if SIGN.get(s)]:
    try:
        film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);bpy.context.scene.render.resolution_x=900;bpy.context.scene.render.resolution_y=1600;f=SHOTS[sid]()
        TG=[q.__self__ for q in LATE if type(getattr(q,'__self__',None)).__name__=='Tag'];D_=DURS[sid];seen={}
        def setn(q):film7.NOWT=q;film.NOW=q
        for g in SIGN[sid]:
            nm,a,b,B=box(g)
            for t in np.arange(max(a,0)+.06,min(b,D_),.16):
                perform(f,float(t),D_,setn);bpy.context.view_layer.update()
                for i_,T in enumerate(TG):
                    if T.k<=.02:continue
                    r=[rect(o) for o in geo(T.T[T.i])]
                    if not r or min(x[4] for x in r)<=0:continue
                    R=(min(x[0] for x in r),min(x[1] for x in r),max(x[2] for x in r),max(x[3] for x in r));ox=min(R[2],B[2])-max(R[0],B[0]);oy=min(R[3],B[3])-max(R[1],B[1])
                    if ox>12 and oy>12:seen.setdefault((nm,i_),[]).append((round(float(t),2),round(ox),round(oy),[round(z) for z in R],[round(z) for z in B]))
        for k,v in seen.items():tot+=1;w=max(v,key=lambda q:q[1]*q[2]);print('WT',sid,k,len(v),'samples, worst',w,flush=True)
        if not seen:print('WT',sid,'clean',flush=True)
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-400:],flush=True)
print('WTDONE',_ep,tot,flush=True)
