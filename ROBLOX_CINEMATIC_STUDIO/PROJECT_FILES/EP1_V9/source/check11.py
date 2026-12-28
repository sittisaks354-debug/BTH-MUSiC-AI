"""no rendering: weapons inside heads/bodies, feet sliding or sinking, per frame"""
import sys;L=sys.argv[1:];sys.argv=['x'];import film11 as F;from film11 import *
W=[];g0=G8.grab;h0=F.held
def g(c,w):
    a={o for o in bpy.data.objects};u=g0(c,w);W.append((c,[o for o in bpy.data.objects if o not in a and o.type=='MESH'],w));return u
G8.grab=g
for sid in L:
    W.clear();F.SID,F.W_,F.SPP,F.TH=sid,64,1,1;C,f=FN[sid]();n=N_[sid];f(0,None,0,0);bad={};slip={};low={};P={};jump={}
    if sid==L[0]:pass
    for k in range(-10,n):
        t=max(0,k)/24;f(t,1/24,t/(n/24),0);bpy.context.view_layer.update()
        if k<0:continue
        for c,ob,w in W:
            pts=np.array([o.matrix_world@v.co for o in ob for v in o.data.vertices][::3])
            for A in C:
                for nm,j,lo,hi in(('head','head',(-.46,-.40,.08),(.46,.40,.95)),('body','chest',(-.30,-.17,-.45),(.30,.17,-.02))):
                    q=np.c_[pts,np.ones(len(pts))]@np.array(A.JM[j].inverted()).T;m=((q[:,:3]>lo)&(q[:,:3]<hi)).all(1).sum()
                    if m>2:bad.setdefault((c.id,w,A.id,nm),[]).append((k,int(m)))
        for A in C:
            for s in 'LR':
                p=np.array(A.JM['ft'+s].translation);q=P.get((A.id,s));P[A.id,s]=p
                if q is not None and k>1:
                    d=np.hypot(*(p-q)[:2]);
                    if p[2]<.135 and q[2]<.135 and d>.006:slip.setdefault((A.id,s),[]).append(round(d*100,1))
                    if np.linalg.norm(p-q)>.55:jump.setdefault((A.id,s),[]).append(k)
                if p[2]<.05:low.setdefault((A.id,s),[]).append((k,round(float(p[2]),2)))
    print('##',sid,n,'| weapon',{a:(len(b),b[0],b[-1]) for a,b in bad.items()} or 'clear','| slip cm/f',{a:(len(b),max(b)) for a,b in slip.items()} or 0,'| low',{a:(len(b),b[0]) for a,b in low.items()} or 0,'| jump',jump or 0,flush=True)
