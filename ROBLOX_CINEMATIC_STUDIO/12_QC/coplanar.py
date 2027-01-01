"""coplanar.py ep [shot ...] : two faces of different parts in ONE plane, looking the same way, seen by the camera. they render as black patches"""
import sys,os,math,json
ep=sys.argv[1];want=sys.argv[2:];S0='/tmp/claude-0/s/924393148190/scratchpad/';sys.argv=['x'];os.chdir(S0+f'ep0{ep}');sys.path.insert(0,S0+f'ep0{ep}')
exec(f'from s{ep}all import *');edl=__import__(f'edl0{ep}')
import eng,film,film7,perf,rig,numpy as np;perf.KICK.clear()
from collections import defaultdict
def clip(P,Q):
    """area shared by two convex polygons"""
    def ar(p):return .5*sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
    if ar(P)<0:P=P[::-1]
    if ar(Q)<0:Q=Q[::-1]
    o=P
    for i in range(len(Q)):
        a,b=Q[i],Q[(i+1)%len(Q)];n=[];side=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
        for j in range(len(o)):
            p,q=o[j],o[(j+1)%len(o)];s,t=side(p),side(q)
            if s>=0:n.append(p)
            if s*t<0:k=s/(s-t);n.append((p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k))
        o=n
        if len(o)<3:return 0
    return abs(ar(o))
def check(sid,t):
    sc=bpy.context.scene;cam=rig.CAM;dg=bpy.context.evaluated_depsgraph_get();C=cam.matrix_world.translation;B=defaultdict(list);Mi=cam.matrix_world.inverted();fr=cam.data.view_frame(scene=sc);hx=max(v.x/-v.z for v in fr);hy=max(v.y/-v.z for v in fr)
    for o in bpy.data.objects:
        if o.type!='MESH' or o.hide_render or len(o.data.polygons)>60000 or not o.visible_shadow or any(m and m.name[:4] in('sfrg','sfra') for m in o.data.materials):continue
        M=np.array(o.matrix_world);me=o.data;n=len(me.polygons)
        if not n:continue
        ar=np.empty(n,'f4');me.polygons.foreach_get('area',ar);sc3=abs(np.linalg.det(M[:3,:3]))**(2/3);ids=np.nonzero(ar*sc3>.03)[0]
        if not len(ids):continue
        N=np.linalg.inv(M[:3,:3]+np.eye(3)*1e-9).T
        for i in ids:
            p=me.polygons[i];nn=N@np.array(p.normal);l=np.linalg.norm(nn)
            if l<1e-6:continue
            nn/=l;W_=[M[:3,:3]@np.array(me.vertices[v].co)+M[:3,3] for v in p.vertices];c=sum(W_)/len(W_)
            if nn@(np.array(C)-c)<=0:continue
            d=float(nn@c);key=tuple(np.round(nn,2)+0.);
            for dd in(0,1):B[key+(int(math.floor(d/.004+dd*.5)),dd)].append((o,i,W_,nn,d))
    out={}
    for k,L in B.items():
        if len(L)<2 or len(L)>400:continue
        nn=L[0][3];u=np.cross(nn,[0,0,1.] if abs(nn[2])<.9 else [1.,0,0]);u/=np.linalg.norm(u);w=np.cross(nn,u);Q=[[(float(u@p),float(w@p)) for p in q[2]] for q in L];bb=[(min(a for a,_ in q),max(a for a,_ in q),min(b for _,b in q),max(b for _,b in q)) for q in Q]
        for i in range(len(L)):
            for j in range(i):
                if L[i][0] is L[j][0] or abs(L[i][4]-L[j][4])>.0006 or float(L[i][3]@L[j][3])<.9999:continue
                a,b=bb[i],bb[j]
                if min(a[1],b[1])-max(a[0],b[0])<.03 or min(a[3],b[3])-max(a[2],b[2])<.03:continue
                A=clip(Q[i],Q[j])
                if A<.012:continue
                P=(u*(max(a[0],b[0])+min(a[1],b[1]))/2+w*(max(a[2],b[2])+min(a[3],b[3]))/2)+nn*L[i][4];q=Mi@V(P)
                if q.z>-.1:continue
                x,y=q.x/-q.z/hx,q.y/-q.z/hy
                if abs(x)>1.05 or abs(y)>1.05:continue
                # first thing the lens meets there
                dr=(V(P)-C);h=sc.ray_cast(dg,C,dr.normalized());vis=h[0] and (h[1]-C).length>dr.length-.05
                if not vis:continue
                px=A*(450/hx/-q.z)**2   # size in pixels at 900 wide
                kk=tuple(sorted((L[i][0].data.materials[0].name if L[i][0].data.materials else '-',L[j][0].data.materials[0].name if L[j][0].data.materials else '-')))
                if px>60 and (kk not in out or out[kk][0]<px):out[kk]=(round(px),round((x+1)/2,3),round((1-y)/2,3),[round(float(v),2) for v in (P[0],P[2],-P[1])],L[i][0].name,L[j][0].name)
    return out
for sid in (want or list(edl.DUR)):
    try:
        film7.SID=sid;film.SH={};LATE.clear();film7.setup(90,1,1);film.NOW=0;f=SHOTS[sid]()
        def setn(q):film7.NOWT=q;film.NOW=q
        D_=edl.DUR[sid];cs=[0,*edl.INS.get(sid,[]),D_];T=sorted({round(a+(b-a)*k,2) for a,b in zip(cs,cs[1:]) for k in(.25,.8)});A_={}
        for t in T:
            eng.perform(f,t,D_,setn);bpy.context.view_layer.update()
            for k,v in check(sid,t).items():
                if k not in A_ or A_[k][1][0]<v[0]:A_[k]=(t,v)
        print('CP',sid,'clean' if not A_ else '',flush=True)
        for k,(t,v) in sorted(A_.items(),key=lambda q:-q[1][1][0])[:8]:print('   ',t,'px2',v[0],'at',v[1:3],'world',v[3],k,flush=True)
    except Exception:import traceback;print('CPERR',sid,traceback.format_exc()[-400:],flush=True)
print('CPDONE')
