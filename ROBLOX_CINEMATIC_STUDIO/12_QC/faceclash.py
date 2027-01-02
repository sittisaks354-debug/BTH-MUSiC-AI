"""faceclash.py ep [shots] : captions and panels (2D) that lie on a face (eyes to mouth) of anybody in the picture, the app and Mochi included. no rendering"""
import sys,os,re
_ep=sys.argv[1];_a=sys.argv[2:];sys.argv=['x'];_d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{_ep}';os.chdir(_d);sys.path.insert(0,_d)
exec(f'from s{_ep}all import *')
import eng,cv2,numpy as np,importlib;os.chdir(_d)
from PIL import ImageFont
from bpy_extras.object_utils import world_to_camera_view as wc
INS=[]
for mn,cn in(('world6','Tueng'),('world8','Mochi')):
    if mn not in sys.modules:continue
    C_=getattr(sys.modules[mn],cn)
    def w_(C_,cn,i0=None):
        i0=C_.__init__
        def i(s,*a,**k):i0(s,*a,**k);INS.append((cn,s))
        C_.__init__=i
    w_(C_,cn)
m=importlib.import_module(f'edl0{_ep}');src=open(f'post{_ep}.py').read();i=src.index('SIGN=dict(');j=src.index('for s_ in SIGN.get');SIGN=eval(src[i+5:j].strip())
def box(g):
    P=cv2.imread(f'ui{_ep}/{g[1 if g[0]=="L" else 0]}.png',-1);h,w=P.shape[:2];al=P[...,3]>60;ys,xs=al.any(1).nonzero()[0],al.any(0).nonzero()[0]
    if g[0]=='L':nm,a,b=g[1:4];cx,cy,sc=40+w/2,110,1
    else:nm,a,b,cx,cy=g[:5];sc=.8 if g[5]=='q' else 1
    return nm,a,b,(cx+sc*(xs[0]-w/2),cy+sc*(ys[0]-h/2),cx+sc*(xs[-1]-w/2),cy+sc*(ys[-1]-h/2))
F_=sorted(f for f in __import__('glob').glob('../ai/fonts/*') if 'anit' in f)[-1];sec=lambda q:sum(float(a)*b for a,b in zip(q.split(':'),(3600,60,1)));CP=[]
for x in open(f'cap{_ep}.ass'):
    if not x.startswith('Dialogue'):continue
    p=x.rstrip('\n').split(',',9);t=re.sub(r'\{.*?\}','',p[9]).split('\\N');sz,mv=(116,350) if p[3]=='a' else (96,130);mv=int(p[7]) or mv
    w=max(ImageFont.truetype(F_,int(sz*.66)).getlength(q) for q in t);h=sz*.62*len(t);q=re.search(r'pos\((\d+),(\d+)\)',p[9]);cy=int(q[2]) if q else 1920-mv-h/2;cx=int(q[1]) if q else 540;CP.append((sec(p[1]),sec(p[2]),' '.join(t),(cx-w/2,cy-h/2,cx+w/2,cy+h/2)))
def pr(M,P):
    b=np.array([wc(bpy.context.scene,rig.CAM,M@V(c))[:] for c in P])
    return None if b[:,2].min()<=.05 else (b[:,0].min()*1080,(1-b[:,1].max())*1920,b[:,0].max()*1080,(1-b[:,1].min())*1920)
def faces():
    for i,J in enumerate(eng.perf.CH):
        if 'head' not in J:continue
        H={o.name for o in J.get('_hair',[])};best=None
        for o in J['head'].children:
            if o.type=='MESH' and o.name not in H and not o.hide_render:
                b=np.array(o.bound_box);v=np.prod(b.max(0)-b.min(0)+1e-6)
                if best is None or v>best[0]:best=(v,o,b.min(0),b.max(0))
        if not best:continue
        _,o,lo,hi=best;M=o.matrix_world;y=lo[1];z0,z1=lo[2]+.06*(hi[2]-lo[2]),lo[2]+.66*(hi[2]-lo[2]);x0,x1=lo[0]+.12*(hi[0]-lo[0]),hi[0]-.12*(hi[0]-lo[0]);N_=(M.to_3x3()@V((0,-1,0))).normalized();c=M@V(((lo[0]+hi[0])/2,y,(z0+z1)/2))
        if N_.dot((rig.CAM.matrix_world.translation-c).normalized())<.25:continue
        yield 'person%d'%i,pr(M,[(a,y,b) for a in(x0,x1) for b in(z0,z1)])
    for cn,s in INS:
        M=s.B.matrix_world
        if cn=='Tueng':P=[(a,-.24,b) for a in(-.24,.24) for b in(-.19,.12)]
        else:P=[(a,-sys.modules['world8'].MD/2,b) for a in(-.45,.45) for b in(s.y0+.25,s.y0+sys.modules['world8'].MH+.15)]
        N_=(M.to_3x3()@V((0,-1,0))).normalized();c=M.translation
        if N_.dot((rig.CAM.matrix_world.translation-c).normalized())<.25:continue
        yield cn,pr(M,P)
tot=0
for sid in _a or list(m.DUR):
    try:
        INS.clear();film7.SID=sid;film.SH={};LATE.clear();film7.setup(64,1,1);bpy.context.scene.render.resolution_x=900;bpy.context.scene.render.resolution_y=1600;f=SHOTS[sid]();D_=DURS[sid];S0=m.ST[sid];seen={}
        def setn(q):film7.NOWT=q;film.NOW=q
        L=[(nm,max(a,0),min(b,D_),B) for nm,a,b,B in map(box,SIGN.get(sid,[]))]+[(c[2],max(0,c[0]-S0),min(D_,c[1]-S0),c[3]) for c in CP if c[1]>S0+.05 and c[0]<S0+D_-.05]
        for t in np.arange(.06,D_,.16):
            A=[x for x in L if x[1]<=t<=x[2]]
            if not A:continue
            perform(f,float(t),D_,setn);bpy.context.view_layer.update()
            for who,R in faces():
                if R is None or R[2]-R[0]<60 or R[2]<0 or R[0]>1080 or R[1]>1920:continue
                for nm,_,_,B in A:
                    ox=min(R[2],B[2])-max(R[0],B[0]);oy=min(R[3],B[3])-max(R[1],B[1])
                    if ox>0 and oy>0 and ox*oy>.07*(R[2]-R[0])*(R[3]-R[1]):seen.setdefault((nm,who),[]).append((round(float(t),2),round(ox*oy/((R[2]-R[0])*(R[3]-R[1])),2),[round(z) for z in R],[round(z) for z in B]))
        for k,v in seen.items():tot+=1;w=max(v,key=lambda q:q[1]);print('FC',sid,k,len(v),'samples, worst',w,flush=True)
        if not seen:print('FC',sid,'clean',flush=True)
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-400:],flush=True)
print('FCDONE',_ep,tot,flush=True)
