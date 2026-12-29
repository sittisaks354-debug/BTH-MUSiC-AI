"""rig14.py : one true 3D character builder. solid rounded blocks on real joints, own skinning, a face made of real pieces. nothing here bends a picture."""
import bpy,numpy as np,math,random
from mathutils import Matrix,Vector,Euler
rad=math.radians
def sm(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def hx(c):return tuple(((c>>s&255)/255)**2.2 for s in(16,8,0))+(1,)
# ------------------------------------------------------------------ materials (all patterns live on the rest pose, so they never swim)
M={}
def mat(n,c,rough=.6,coat=0,emit=0,metal=0,spec=.45,weave=0,wscale=70,blotch=0,bump=0,bscale=12,sss=0,c2=None,sheen=0):
    if n in M:return M[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;L=t.links;N=t.nodes.new;b=t.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=hx(c);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Specular IOR Level'].default_value=spec;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    if sheen:I['Sheen Weight'].default_value=sheen
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.10,.035,.02);I['Subsurface Scale'].default_value=.5
    if emit:I['Emission Color'].default_value=hx(c);I['Emission Strength'].default_value=emit
    if weave or blotch or bump:
        a=N('ShaderNodeAttribute');a.attribute_name='rest';h=None
        if blotch or bump:
            n1=N('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=bscale if bump else 4;n1.inputs['Detail'].default_value=3;L.new(a.outputs['Vector'],n1.inputs['Vector']);h=n1.outputs[0]
        if blotch:
            r=N('ShaderNodeMix');r.data_type='RGBA';q=N('ShaderNodeMapRange');q.inputs[1].default_value=.35;q.inputs[2].default_value=.72;L.new(n1.outputs[0],q.inputs[0]);L.new(q.outputs[0],r.inputs[0]);d=hx(c2) if c2 is not None else tuple(x*(1-blotch) for x in hx(c)[:3])+(1,);r.inputs[6].default_value=hx(c);r.inputs[7].default_value=d;L.new(r.outputs[2],I['Base Color'])
        if weave:
            s=N('ShaderNodeVectorMath');s.operation='SCALE';s.inputs[3].default_value=wscale;L.new(a.outputs['Vector'],s.inputs[0]);w=N('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='DIAGONAL';w.inputs['Scale'].default_value=1;w.inputs['Distortion'].default_value=1.2;w.inputs['Detail'].default_value=1;L.new(s.outputs[0],w.inputs['Vector'])
            if h is not None:
                q=N('ShaderNodeMath');q.operation='MULTIPLY_ADD';L.new(w.outputs['Fac'],q.inputs[0]);q.inputs[1].default_value=weave;L.new(h,q.inputs[2]);h=q.outputs[0]
            else:h=w.outputs['Fac']
        u=N('ShaderNodeBump');u.inputs['Strength'].default_value=max(.25,bump);u.inputs['Distance'].default_value=.02;L.new(h,u.inputs['Height']);L.new(u.outputs[0],I['Normal'])
    M[n]=m;return m
# ------------------------------------------------------------------ shapes -> (verts, quads)
def rb(size,loc=(0,0,0),r=.06,n=(6,6,6),rot=(0,0,0),taper=(1,1),bulge=0,fn=None,k=3):
    """rounded block: k rings inside each corner radius, n flat steps between"""
    a=np.float64(size)/2;r=min(r,*(a*.999));V=[];F=[]
    def ax(h,m):
        c=np.linspace(0,1,k+1)[:-1];e=h-r+r*np.sin(c*math.pi/2);e=np.r_[np.linspace(-(h-r),h-r,m+1)];p=h-r+r*np.tan(np.linspace(0,1,k+1)[1:]*math.pi/4);return np.r_[-p[::-1],e,p]
    A=[ax(a[i],n[i]) for i in range(3)]
    for d in range(3):
        u,v=(d+1)%3,(d+2)%3
        for s in(-1,1):
            U,W=np.meshgrid(A[u],A[v],indexing='ij');P=np.zeros(U.shape+(3,));P[...,u]=U;P[...,v]=W;P[...,d]=s*a[d];c=np.clip(P,-(a-r),a-r);q=P-c;q=q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9)*r;P=c+q;k0=sum(len(x) for x in V);V.append(P.reshape(-1,3));I=np.arange(U.size).reshape(U.shape)+k0;f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);F.append(f if s>0 else f[:,::-1])
    V=np.concatenate(V);F=np.concatenate(F);key=np.round(V,6);_,i0,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);V=V[i0];F=inv.reshape(-1)[F]
    z=V[:,2]/a[2]*.5+.5;V[:,0]*=1+(taper[0]-1)*z;V[:,1]*=1+(taper[1]-1)*z
    if bulge:V[:,:2]*=(1+bulge*np.sin(np.clip(z,0,1)*math.pi))[:,None]
    if fn:V=fn(V)
    R=np.array(Euler([rad(x) for x in rot]).to_matrix());return V@R.T+np.float64(loc),F
def loft(P,W,T,out=(0,0,1),m=8,flat=1.):
    """solid lock / tube: centre points P, half widths W, half thicknesses T"""
    P=np.float64(P);n=len(P);D=np.gradient(P,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-9;O=np.broadcast_to(np.float64(out),P.shape).copy();O-=D*(O*D).sum(1,keepdims=True);O/=np.linalg.norm(O,axis=1,keepdims=True)+1e-9;S=np.cross(D,O);a=np.arange(m)/m*2*math.pi
    ca=np.sign(np.cos(a))*abs(np.cos(a))**flat;sa=np.sign(np.sin(a))*abs(np.sin(a))**flat;V=(P[:,None]+S[:,None]*(ca[None,:,None]*np.float64(W)[:,None,None])+O[:,None]*(sa[None,:,None]*np.float64(T)[:,None,None])).reshape(-1,3);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)];k=len(V);V=np.r_[V,P[:1],P[-1:]];F+=[(k,(j+1)%m,j,j) for j in range(m)]+[(k+1,(n-1)*m+j,(n-1)*m+(j+1)%m,(n-1)*m+(j+1)%m) for j in range(m)];return V,np.array(F)
def curve(pts,n=9):
    P=np.float64(pts);k=len(P)-1;o=[]
    for i in range(n):
        u=i/(n-1)*k;j=min(k-1,int(u));u-=j;a,b,c,d=P[max(0,j-1)],P[j],P[j+1],P[min(k,j+2)];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o)
# ------------------------------------------------------------------ skeleton (rest frames are never turned, so every angle reads: x nod, y lean, z turn)
B0=dict(root=(None,(0,0,0)),hips=('root',(0,0,1.02)),spine=('hips',(0,0,1.08)),chest=('spine',(0,0,1.45)),head=('chest',(0,0,2.10)),
 shL=('chest',(.555,0,1.93)),elL=('shL',(.60,0,1.50)),wrL=('elL',(.60,0,1.14)),shR=('chest',(-.555,0,1.93)),elR=('shR',(-.60,0,1.50)),wrR=('elR',(-.60,0,1.14)),
 hpL=('hips',(.245,0,1.00)),knL=('hpL',(.245,0,.62)),anL=('knL',(.245,0,.24)),hpR=('hips',(-.245,0,1.00)),knR=('hpR',(-.245,0,.62)),anR=('knR',(-.245,0,.24)))
BN=list(B0)
def E4(r,l=(0,0,0),order='XYZ'):m=np.eye(4);m[:3,:3]=np.array(Euler([rad(x) for x in r],order).to_matrix());m[:3,3]=l;return m
class Ch:
    def __init__(s,name):s.name=name;s.P=[];s.mats=[];s.tag={};s.n=0;s.B={k:[v[0],np.float64(v[1])] for k,v in B0.items()};s.f=dict(blink=0,look=(0,0),brow=(0,0),browy=0,mouth=(1,0,0),wide=0)
    def add(s,vf,m,bone,tag=None):
        V,F=vf;w=np.zeros(len(V));a=b=0
        if callable(bone):a,b,w=bone(V)
        else:a=b=BN.index(bone)
        if m not in s.mats:s.mats.append(m)
        s.P.append((V,F+s.n,np.full(len(F),s.mats.index(m)),np.full(len(V),a),np.full(len(V),b),w))
        if tag:s.tag[tag]=slice(s.n,s.n+len(V))
        s.n+=len(V);return s
    def done(s,scale=1.):
        V,F,mi,a,b,w=[np.concatenate([p[i] for p in s.P]) for i in range(6)];s.V=V;s.R=V.copy();s.a,s.b,s.w=a,b,w[:,None];s.scale=scale
        d=bpy.data.meshes.new(s.name);d.from_pydata(V.tolist(),[],[tuple(dict.fromkeys(f)) for f in F.tolist()]);[d.materials.append(m) for m in s.mats];d.polygons.foreach_set('material_index',mi.astype(np.int32));d.polygons.foreach_set('use_smooth',np.ones(len(F),bool));t=d.attributes.new('rest','FLOAT_VECTOR','POINT');t.data.foreach_set('vector',V.astype(np.float32).ravel());s.o=bpy.data.objects.new(s.name,d);bpy.context.scene.collection.objects.link(s.o);s.d=d;s.props=[];return s
    def mats4(s,p):
        G={}
        for n in BN:
            par,h=s.B[n];q=p.get(n,(0,0,0));loc=h-(s.B[par][1] if par else 0)
            if n=='root':m=E4(q,p.get('at',(0,0,0)));m[:3,:3]*=s.scale
            elif n=='hips':m=E4(q,loc+np.float64(p.get('sit',(0,0,0))))
            else:m=E4(q[:3],loc+np.float64(q[3:6] if len(q)>3 else (0,0,0)),'ZYX' if n[:2] in('sh','hp') else 'XYZ')
            G[n]=m if par is None else G[par]@m
        return G
    def leg(s,G,sd,foot,yaw=0,pitch=0,p=None):
        """sets the ankle exactly at world point foot (sole angle pitch): real two-bone solution, so feet never slide"""
        H=G['hips'];hp=s.B['hp'+sd][1]-s.B['hips'][1];S=s.scale;root=G['root'];ri=np.linalg.inv(H);t=(ri@np.r_[np.float64(foot),1])[:3]-hp;L1=s.B['hp'+sd][1][2]-s.B['kn'+sd][1][2];L2=s.B['kn'+sd][1][2]-s.B['an'+sd][1][2];d=min(np.linalg.norm(t),(L1+L2)*.9995);u=t/np.linalg.norm(t);A=math.acos(np.clip((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1));K=math.pi-math.acos(np.clip((L1*L1+L2*L2-d*d)/(2*L1*L2),-1,1))
        ax=math.atan2(-u[1],-u[2]);az=math.asin(np.clip(u[0],-1,1));X=lambda v:np.array(Matrix.Rotation(v,3,'X'));Y=lambda v:np.array(Matrix.Rotation(v,3,'Y'));Zr=lambda v:np.array(Matrix.Rotation(v,3,'Z'))
        R=X(ax*-1)@Y(-az) if 0 else Y(-math.atan2(u[0],-u[2]))@X(math.atan2(u[1],math.hypot(u[0],u[2])));R=R@X(-A);m=np.eye(4);m[:3,:3]=R;m[:3,3]=hp;G['hp'+sd]=H@m;m=np.eye(4);m[:3,:3]=X(K);m[:3,3]=(0,0,-L1);G['kn'+sd]=G['hp'+sd]@m
        W=np.eye(4);W[:3,:3]=G['root'][:3,:3]@Zr(rad(yaw))@X(rad(pitch));W[:3,3]=(G['kn'+sd]@np.array([0,0,-L2,1]))[:3];G['an'+sd]=W
    def grab(s,G,sd,grip,swivel=0,wr=(0,0,0),tip=(0,0,-.155)):
        """the middle of the hand (not the wrist) lands on the grip"""
        g=np.float64(grip);w=g.copy()
        for _ in range(7):s.arm(G,sd,w,swivel,wr);w=w+(g-(G['wr'+sd]@np.r_[np.float64(tip),1])[:3])*.9
        s.arm(G,sd,w,swivel,wr)
    def arm(s,G,sd,hand,swivel=0,wr=(0,0,0)):
        """puts the wrist at a world point; swivel turns the elbow round the line shoulder-wrist"""
        C=G['chest'];sh=s.B['sh'+sd][1]-s.B['chest'][1];t=(np.linalg.inv(C)@np.r_[np.float64(hand),1])[:3]-sh;L1=np.linalg.norm(s.B['sh'+sd][1]-s.B['el'+sd][1]);L2=np.linalg.norm(s.B['el'+sd][1]-s.B['wr'+sd][1]);d=float(np.clip(np.linalg.norm(t),.18,(L1+L2)*.998));u=t/np.linalg.norm(t);A=math.acos(np.clip((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1));K=math.pi-math.acos(np.clip((L1*L1+L2*L2-d*d)/(2*L1*L2),-1,1))
        q=np.array(Vector((0,0,-1)).rotation_difference(Vector(u)).to_matrix());sw=np.array(Matrix.Rotation(rad(swivel),3,Vector(u)));X=lambda v:np.array(Matrix.Rotation(v,3,'X'));m=np.eye(4);m[:3,:3]=sw@q@X(A);m[:3,3]=sh;e0=s.B['el'+sd][1]-s.B['sh'+sd][1];fix=np.array(Vector(e0).rotation_difference(Vector((0,0,-1))).to_matrix());m[:3,:3]=m[:3,:3]@fix;G['sh'+sd]=C@m;m2=np.eye(4);m2[:3,:3]=np.linalg.inv(fix)@X(-K);m2[:3,3]=e0;G['el'+sd]=G['sh'+sd]@m2;G['wr'+sd]=G['el'+sd]@E4(wr,(0,0,-L2))
    def put(s,G):
        s.face();T=np.stack([G[n]@np.block([[np.eye(3),-s.B[n][1][:,None]],[np.zeros((1,3)),np.ones((1,1))]]) for n in BN]);H=np.c_[s.R,np.ones(len(s.R))];A=np.einsum('nij,nj->ni',T[s.a][:,:3],H);B=np.einsum('nij,nj->ni',T[s.b][:,:3],H);X=A*(1-s.w)+B*s.w;s.d.vertices.foreach_set('co',X.astype(np.float32).ravel());s.d.update();s.G=G;return s
    # -------------------------------------------------------------- face: moves real pieces on the flat front of the head
    def face(s):
        f=s.f;V=s.V;R=s.R;c=s.fc
        for i,sd in enumerate('RL'):
            q=-1 if sd=='R' else 1;ex=q*c['ex'];ez=c['ez'];h=c['eh'];b=f['blink'];b=b[i] if hasattr(b,'__len__') else b;lx,ly=f['look'];w=f['wide']
            for t in('iris','iris2','pup','hl','hl2'):
                sl=s.tag[t+sd];P=V[sl].copy();k=1-.22*max(0,w);P[:,0]=ex+(P[:,0]-ex)*k+lx*.045;P[:,2]=ez+(P[:,2]-ez)*k+ly*.03;R[sl]=P
            top=ez+h/2+.012+max(0,w)*.02;lo=ez-h/2;z=top-(top-lo-.02)*float(np.clip(b,0,1));low=float(np.clip(f.get('squint',0),0,1))
            sl=s.tag['lid'+sd];P=V[sl].copy();P[:,2]=np.where(P[:,2]>ez,top+.02,z);P[:,1]+=0 if b>.02 else .05;R[sl]=P
            sl=s.tag['lash'+sd];P=V[sl].copy();P[:,2]+=z-(ez+h/2+.012);R[sl]=P
            sl=s.tag['low'+sd];P=V[sl].copy();P[:,2]=np.where(P[:,2]>lo,lo+.10*low,P[:,2]);P[:,1]+=0 if low>.02 else .05;R[sl]=P
            br=f['brow'];an=br[i] if hasattr(br,'__len__') else br;by=f['browy'];by=by[i] if hasattr(by,'__len__') else by;sl=s.tag['brow'+sd];P=V[sl].copy();cx,cz=ex,c['bz'];x,z0=P[:,0]-cx,P[:,2]-cz;a=-rad(an)*q;P[:,0]=cx+x*math.cos(a)-z0*math.sin(a);P[:,2]=cz+x*math.sin(a)+z0*math.cos(a)+by*.05;R[sl]=P
        w,op,smi=f['mouth'][:3];sk=f['mouth'][3] if len(f['mouth'])>3 else 0;R[s.tag['mouth']]=s._mouth(w,op,smi,sk,0);R[s.tag['teeth']]=s._mouth(w,op,smi,sk,1);R[s.tag['tongue']]=s._mouth(w,op,smi,sk,2);R[s.tag['lip']]=s._mouth(w,op,smi,sk,3)
    MN=17
    def _mouth(s,w,op,smi,sk,kind):
        """one curve for the upper lip, one for the lower lip; teeth and tongue are cut from the same two curves, so they can never leave the mouth"""
        n=s.MN;c=s.fc;x=np.linspace(-1,1,n);hw=c['mw']*w;mid=1-x*x;sk*=.05;up=smi*(-.055*mid+.02)+op*.030*mid**.55+sk*x;dn=smi*(-.055*mid+.02)-op*.150*mid**.55+sk*x;g=op>.04
        X=x*hw;z=c['mz']+.02;y=c['y'];t=.0085
        if kind==0:a,b,yy=(dn,up,y-.004) if g else (dn*0-9,dn*0-9,y+.2)
        elif kind==1:h=min(.035,op*.07);b=up-.001;a=np.maximum(up-h*mid**.3,dn);yy=y-.0075;(a,b,yy)=(a,b,yy) if op>.18 else (a*0-9,a*0-9,y+.2)
        elif kind==2:h=op*.055;a=dn+.001;b=np.minimum(dn+h*np.clip(1-(x/.62)**2,0,1)**.6,up);yy=y-.007;(a,b,yy)=(a,b,yy) if op>.3 else (a*0-9,a*0-9,y+.2)
        if kind<3:return np.r_[np.c_[X,np.full(n,yy),z+a],np.c_[X,np.full(n,yy),z+b]]
        ring=np.r_[np.c_[X,up],np.c_[X[::-1],dn[::-1]]] if g else np.r_[np.c_[X,up+t*.35],np.c_[X[::-1],up[::-1]-t*.35]]
        nx=np.gradient(np.r_[ring[-1:],ring,ring[:1]],axis=0)[1:-1];nx/=np.linalg.norm(nx,axis=1,keepdims=True)+1e-9;nn=np.c_[nx[:,1],-nx[:,0]]*-1;o=ring+nn*t;i=ring-nn*t*.6;m=len(ring);Y=np.full(m,y-.010)
        return np.r_[np.c_[o[:,0],np.full(m,y+.004),z+o[:,1]],np.c_[o[:,0],Y,z+o[:,1]],np.c_[i[:,0],Y,z+i[:,1]],np.c_[i[:,0],np.full(m,y+.004),z+i[:,1]]]
    def build_face(s,skin,hairc=0x15131a,iris=0x6b3618,y=-.452,ex=.235,ez=2.54,eh=.27,ew=.235,bz=2.765,mz=2.265,mw=.105,nose=0xe8935c,brow=(.27,.07),lash=.045):
        s.fc=dict(y=y,ex=ex,ez=ez,eh=eh,bz=bz,mz=mz,mw=mw);W=mat('eyew',0xf6f4f2,.6,spec=.1,emit=.05);k=mat('lash',0x0d0a0c,.45);H='head';ir=mat('ir%x'%iris,iris,.7,spec=.08);i2=mat('ir2%x'%iris,min(0xffffff,iris+0x241408),.7,spec=.08);pu=mat('pup',0x080506,.7,spec=.05);hl=mat('hl',0xffffff,.3,emit=1.2);bm=mat('br%x'%hairc,hairc,.5);n2=(3,1,3)
        for sd in'RL':
            q=-1 if sd=='R' else 1;x=q*ex
            s.add(rb((ew,.03,eh),(x,y+.008,ez),.022,n2),W,H);s.add(rb((.135,.008,eh*.93),(x-q*.022,y-.007,ez-.004),.012,n2),ir,H,'iris'+sd);s.add(rb((.115,.008,.085),(x-q*.022,y-.009,ez-.07),.010,n2),i2,H,'iris2'+sd);s.add(rb((.072,.008,.135),(x-q*.022,y-.011,ez+.006),.008,n2),pu,H,'pup'+sd);s.add(rb((.052,.008,.062),(x-q*.022+.036,y-.014,ez+.062),.008,n2),hl,H,'hl'+sd);s.add(rb((.024,.008,.026),(x-q*.022-.032,y-.0135,ez-.075),.006,n2),hl,H,'hl2'+sd)
            s.add(rb((ew+.012,.014,.2),(x,y-.015,ez+.05),.010,(4,1,3)),skin,H,'lid'+sd);s.add(rb((ew+.012,.014,.05),(x,y-.015,ez-eh/2),.006,(4,1,2)),skin,H,'low'+sd)
            V,F=rb((ew+.05,.036,lash),(x+q*.006,y-.030,ez+eh/2+.012),.014,(5,1,2));V2,F2=rb((.045,.034,.085),(x+q*(ew/2+.016),y-.028,ez+eh/2-.020),.014,(2,1,3),rot=(0,q*-14,0));s.add((np.r_[V,V2],np.r_[F,F2+len(V)]),k,H,'lash'+sd)
            s.add(rb((brow[0],.05,brow[1]),(x,y-.018,bz),.022,(5,1,2)),bm,H,'brow'+sd)
        nm=mat('nose%x'%nose,nose,0.45);V,F=rb((.085,.085,.095),(0,0,0),.03,(2,2,2));t=np.clip((V[:,2]+.0475)/.095,0,1);V[:,0]*=1-.72*t;V[:,1]=np.where(V[:,1]<0,V[:,1]*(1-.55*t),V[:,1]);s.add((V+np.float64((0,y-.02,2.40)),F),nm,H)
        n=s.MN;F=np.array([(i,i+1,n+i+1,n+i) for i in range(n-1)]);Z=np.zeros((2*n,3));dk=mat('mouthin',0x33080a,.6);te=mat('teeth',0xfbf8f2,.25,coat=.4,emit=.18);tn=mat('tongue',0xd8545a,.4,coat=.4)
        s.add((Z.copy(),F),dk,H,'mouth');s.add((Z.copy(),F),te,H,'teeth');s.add((Z.copy(),F),tn,H,'tongue');m=2*n;s.add((np.zeros((4*m,3)),np.array([(r*m+i,r*m+(i+1)%m,(r+1)*m+(i+1)%m,(r+1)*m+i) for r in range(3) for i in range(m)])),k,H,'lip')
# weights
def bend(a,b,z,h):ia,ib=BN.index(a),BN.index(b);return lambda V:(ia,ib,sm((z+h-V[:,2])/(2*h)))
TOR=lambda V:(BN.index('hips'),BN.index('chest'),sm((V[:,2]-1.05)/.55))
def stitch(s,a,b,n,m,bone,w=.012,d=.012):
    a,b=np.float64(a),np.float64(b);D=(b-a)/n;L=abs(D)*.55;[s.add(rb(tuple(np.maximum(L,(w,d,w))),tuple(a+D*(i+.5)),.004,(1,1,1),k=1),m,bone) for i in range(n)]
