"""V8 characters: blocky anime bodies with real joints. Reads dna8 only.
World: Blender Z-up, a character at yaw 0 faces -Y, its left hand is +X."""
import bpy,math,random,numpy as np,glob,os,sys
from mathutils import Matrix as M,Vector as V,Quaternion as Q
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import face8;from dna8 import DNA
TX='/tmp/claude-0/s/924393148190/scratchpad/v8/tx/';PI=math.pi;sin,cos=math.sin,math.cos
clamp=lambda x,a=0.,b=1.:max(a,min(b,x));lerp=lambda a,b,t:a+(b-a)*t
def ss(a,b,x):x=clamp((x-a)/(b-a));return x*x*(3-2*x)
T=lambda x,y,z:M.Translation((x,y,z))
def R(ax,a):return M.Rotation(a,4,ax)
def rgb(h):f=lambda v:v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4;return tuple(f(((h>>k)&255)/255) for k in(16,8,0))+(1,)
mixc=face8.mixc
# ---------- materials ----------
FAB=dict(cloth=('caban',.45,.9,.75,.25),knit=('polar_fleece',.4,1.2,.9,.4),denim=('denim_fabric_04',.5,.9,.8,.15),linen=('rough_linen',.4,.9,.85,.2),leather=('fabric_leather_02',.4,.7,.5,0),plain=(None,1,0,.6,.1))
WET=0
def mat(n,h,kind='plain',uv=0,rough=None,metal=0,coat=0,emit=0,emc=None,alpha=1):
    n=f'{n}_{h:06x}_{kind}{uv}{metal}';m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;L=t.links.new;N=t.nodes.new;b=t.nodes['Principled BSDF'];I=b.inputs;tx,sc,nor,ro,she=FAB.get(kind,FAB['plain'])
    I['Base Color'].default_value=rgb(h);I['Roughness'].default_value=(ro if rough is None else rough)*(1-.35*WET);I['Metallic'].default_value=metal;I['Coat Weight'].default_value=max(coat,.35*WET);I['Coat Roughness'].default_value=.15;I['Sheen Weight'].default_value=she;I['Sheen Roughness'].default_value=.4;I['Alpha'].default_value=alpha
    if emit:I['Emission Color'].default_value=rgb(emc or h);I['Emission Strength'].default_value=emit
    if tx:
        tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/sc,)*3;L(tc.outputs['UV' if uv else 'Object'],mp.inputs[0])
        def im(k,data):
            i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(glob.glob(TX+tx+k+'.*')[0],check_existing=True)
            if data:i.image.colorspace_settings.name='Non-Color'
            if not uv:i.projection='BOX';i.projection_blend=.2
            L(mp.outputs[0],i.inputs[0]);return i.outputs[0]
        nm=N('ShaderNodeNormalMap');nm.inputs[0].default_value=nor;L(im('_nor_gl',1),nm.inputs[1]);L(nm.outputs[0],I['Normal'])
        bw=N('ShaderNodeRGBToBW');L(im('_diff',0),bw.inputs[0]);mr=N('ShaderNodeMapRange');lo,hi={'caban':(.2,.25),'polar_fleece':(.41,.51),'denim_fabric_04':(.1,.18),'rough_linen':(.36,.45),'fabric_leather_02':(.06,.16)}[tx];mr.inputs[1].default_value=lo;mr.inputs[2].default_value=hi;mr.inputs[3].default_value=.74;mr.inputs[4].default_value=1.1;L(bw.outputs[0],mr.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[6].default_value=rgb(h);L(mr.outputs[0],x.inputs[7]);L(x.outputs[2],I['Base Color'])
    return m
def skinmat(h,uv=0):
    m=mat('skin',h,rough=.5);i=m.node_tree.nodes['Principled BSDF'].inputs;i['Subsurface Weight'].default_value=.12;i['Subsurface Radius'].default_value=(.1,.035,.02);i['Subsurface Scale'].default_value=.25;return m
def vmat(n,rough=.42,aniso=1):
    """hair: painted root-to-tip colour plus a soft anime sheen band"""
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';t.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=.12+.4*WET;b.inputs['Coat Roughness'].default_value=.3;return m
def obj(n,vs,fs,m,col=None,uv=None,smooth=1):
    d=bpy.data.meshes.new(n);d.from_pydata([tuple(v) for v in vs],[],fs)
    for k in(m if isinstance(m,(list,tuple)) else [m]):d.materials.append(k)
    if smooth:d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    li=np.zeros(len(d.loops),'i4');d.loops.foreach_get('vertex_index',li)
    if col is not None:c=d.color_attributes.new('Col','FLOAT_COLOR','POINT');c.data.foreach_set('color',np.asarray(col,'f4').ravel())
    if uv is not None:u=d.uv_layers.new(name='UV');u.data.foreach_set('uv',np.asarray(uv,'f4')[li].ravel())
    o=bpy.data.objects.new(n,d);bpy.context.collection.objects.link(o);return o
def bevel(o,r,seg=3):
    b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.6;o.modifiers.new('w','WEIGHTED_NORMAL');return o
def boxm(sz,m,r=.03,tp=(1,1),shear=(0,0)):
    x,y,z=[a/2 for a in sz];a,b=tp;sx,sy=shear
    return bevel(obj('b',[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*a+sx,-y*b+sy,z),(x*a+sx,-y*b+sy,z),(x*a+sx,y*b+sy,z),(-x*a+sx,y*b+sy,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m),min(r,min(sz)*.48))
def tubem(pts,rad,m,n=8,flat=1.):
    p=[V(q) for q in pts];vs=[];k=len(p);rad=rad if hasattr(rad,'__len__') else [rad]*k;up=V((0,0,1))
    for i in range(k):
        t=(p[min(k-1,i+1)]-p[max(0,i-1)]).normalized();a=t.cross(up if abs(t.z)<.9 else V((0,1,0))).normalized();b=t.cross(a)
        vs+=[p[i]+a*cos(2*PI*j/n)*rad[i]+b*sin(2*PI*j/n)*rad[i]*flat for j in range(n)]
    fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))];return obj('t',vs,fs,m)
# ---------- soft (bending) limb ----------
def section(n,p):
    """unit rounded-square outline"""
    a=np.linspace(0,2*PI,n,endpoint=False)+PI/n;c,s=np.cos(a),np.sin(a);return np.stack([np.sign(c)*np.abs(c)**p,np.sign(s)*np.abs(s)**p],1)
class Bend:
    """a hinge limb hanging down -Z. th>0 swings the lower part towards -Y"""
    def __init__(s,L1,L2,Z):s.L1,s.L2,s.Z=L1,L2,Z;s.th=0
    def at(s,q):
        a=s.L1-s.Z/2;th=s.th
        if q<=a:return 0.,0.,-q
        u=min(q-a,s.Z);k=th/s.Z
        if abs(th)<1e-4:y,z=0,-a-u
        else:y=-(1-cos(k*u))/k;z=-a-sin(k*u)/k
        ph=k*u;r=q-a-u;return ph,y-sin(ph)*r,z-cos(ph)*r
    def end(s,q):ph,y,z=s.at(q);return T(0,y,z)@R('X',-ph)
    def eff(s):
        t=abs(s.th);d=s.Z/2 if t<1e-3 else s.Z/t*math.tan(t/2);return s.L1-s.Z/2+d,s.L2-s.Z/2+d
class Soft:
    def __init__(s,bend,prof,m,n=28,p=.36,step=.028,fold=.012,off=(0,0),seed=0,cap=(1,1)):
        s.b=bend;q0,q1=prof[0][0],prof[-1][0];k=max(6,int((q1-q0)/step));s.q=np.linspace(q0,q1,k);x=[a[0] for a in prof];s.w=np.interp(s.q,x,[a[1] for a in prof]);s.d=np.interp(s.q,x,[a[2] for a in prof]);s.sec=section(n,p);s.n=n;s.k=k;s.fold=fold;s.off=off;s.seed=seed
        # rounded ends
        s.rq=list(s.q);s.sc=[1.]*k;r=.035
        if cap[0]:s.rq=[q0-.075,q0-.066,q0-.045,q0-.02]+s.rq;s.sc=[.45,.66,.85,.95]+s.sc;s.w=np.r_[[s.w[0]]*4,s.w];s.d=np.r_[[s.d[0]]*4,s.d]
        if cap[1]:s.rq=s.rq+[q1+r*.4*.6,q1+r*.7*.6];s.sc=s.sc+[.93,.80];s.w=np.r_[s.w,[s.w[-1]]*2];s.d=np.r_[s.d,[s.d[-1]]*2]
        s.rq=np.array(s.rq);s.sc=np.array(s.sc);K=len(s.rq);fs=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(K-1) for j in range(n)]+[tuple(range(n)),tuple(range((K-1)*n,K*n))[::-1]]
        uv=np.stack([np.tile(np.arange(n)/n*(s.w.mean()+s.d.mean())*2,K),np.repeat(s.rq,n)],1);s.o=obj('soft',s.verts(),fs,m,uv=uv);s.last=None
    def verts(s):
        th=s.b.th;V_=[];A=np.arange(s.n)/s.n*2*PI
        for i,q in enumerate(s.rq):
            ph,y,z=s.b.at(q);c=math.exp(-((q-s.b.L1)/(s.b.Z*.75))**2);amt=s.fold*(.09+1.5*min(1,abs(th)/1.2)*c)
            wr=amt*(np.sin(q*47+s.seed+1.3*np.sin(A*2+s.seed)+np.cos(A)*1.6)*.7+np.sin(q*71+2*s.seed+1.7*np.sin(A+s.seed))*.45);bul=1+.10*c*min(1,abs(th)/1.4)
            X=s.sec[:,0]*(s.w[i]/2+wr)*s.sc[i]*bul+s.off[0];Yv=s.sec[:,1]*(s.d[i]/2+wr)*s.sc[i]+s.off[1]
            # keep the inner side of a deep bend from folding through itself
            if abs(th)>.2 and c>.05:
                rad=s.b.Z/abs(th)*.92;sg=-1 if th>0 else 1;lim=sg*rad;Yv=np.where(Yv*sg>rad,lim+(Yv-lim)*.12,Yv)
            V_.append(np.stack([X,y+Yv*cos(ph),z-Yv*sin(ph)*1.0],1))
        return np.concatenate(V_)
    def update(s):
        if s.last==s.b.th:return
        s.last=s.b.th;d=s.o.data;d.vertices.foreach_set('co',s.verts().astype('f4').ravel());d.update()
class Spine:
    """hips->chest: bend (forward), side, twist spread over the length"""
    def __init__(s,L):s.L=L;s.v=(0,0,0);s.br=0
    def at(s,q):
        k=q/s.L;n=5;m=M.Identity(4);b,sd,tw=s.v
        for i in range(n):
            u=k/n
            m=m@R('X',b*u)@R('Y',sd*u)@R('Z',tw*u)@T(0,0,q/n)
        return m
class Torso:
    def __init__(s,sp,prof,m,n=36,p=.34,k=22,fold=.007,seed=0,cap=(1,1)):
        s.sp=sp;q0,q1=prof[0][0],prof[-1][0];q=np.linspace(q0,q1,k);x=[a[0] for a in prof];I=lambda c:np.interp(q,x,[a[c] for a in prof]);s.w,s.d,s.y=I(1),I(2),(I(3) if len(prof[0])>3 else 0*q);s.sc=np.ones(k);s.q=q;r=.04
        if cap[1]:s.q=np.r_[s.q,q1+r*.45,q1+r*.8];s.sc=np.r_[s.sc,.94,.82]
        if cap[0]:s.q=np.r_[q0-r*.8,q0-r*.45,s.q];s.sc=np.r_[.82,.94,s.sc]
        a,b=(2 if cap[0] else 0),(2 if cap[1] else 0);s.w,s.d,s.y=[np.pad(v,(a,b),'edge') for v in(s.w,s.d,s.y)]
        s.sec=section(n,p);s.n=n;s.fold=fold;s.seed=seed;K=len(s.q);fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((K-1)*n,K*n))]
        uv=np.stack([np.tile(np.arange(n)/n*(s.w.mean()+s.d.mean())*2,K),np.repeat(s.q,n)],1);s.o=obj('torso',s.verts(),fs,m,uv=uv)
    def verts(s):
        A=np.arange(s.n)/s.n*2*PI;out=[];b,sd,tw=s.sp.v
        for i,q in enumerate(s.q):
            h=s.sp.at(q);u=q/s.sp.L;br=1+s.sp.br*.022*math.exp(-((u-.72)/.3)**2);wr=s.fold*np.sin(q*52+s.seed+2*np.sin(A+tw*2)+np.cos(2*A))*(.45+abs(b)+abs(tw)*1.2+abs(sd))*math.exp(-((u-.25)/.4)**2)
            X=s.sec[:,0]*(s.w[i]/2+wr)*s.sc[i];Yv=s.sec[:,1]*(s.d[i]/2+wr)*s.sc[i]*br+s.y[i];P=np.stack([X,Yv,0*X],1);H=np.array(h);out.append(P@H[:3,:3].T+H[:3,3])
        return np.concatenate(out)
    def update(s):s.o.data.vertices.foreach_set('co',s.verts().astype('f4').ravel());s.o.data.update()
# ---------- hair ----------
class Hair:
    """locks: tapered ridged blades. every vertex knows how loose it is, so hair follows the head late"""
    def __init__(s,c,tip,rm):s.v=[];s.f=[];s.c=[];s.w=[];s.A=np.array(rgb(c)[:3]);s.B=np.array(rgb(tip)[:3]);s.r=rm
    def lock(s,pts,w,th=.05,flex=0,cA=None,cB=None,tipw=.04,belly=.35,out=None,n=11,hi=.0):
        """pts: root->tip. out: outward hint; default away from the head centre"""
        A=s.A if cA is None else np.array(rgb(cA)[:3]);B=s.B if cB is None else np.array(rgb(cB)[:3]);q=np.array(pts,float);t=np.linspace(0,1,n);x=np.linspace(0,1,len(q))
        # smooth interpolation through the control points
        c=np.stack([np.interp(t,x,q[:,k]) for k in range(3)],1)
        for _ in range(2):c[1:-1]=(c[:-2]+2*c[1:-1]+c[2:])/4
        k0=len(s.v);j=s.r.uniform(.93,1.07)
        for i in range(n):
            tg=c[min(n-1,i+1)]-c[max(0,i-1)];tg/=np.linalg.norm(tg)+1e-9;o=np.array(out,float) if out is not None else c[i]-np.array((0,.02,.40));o=o-tg*o.dot(tg);o/=np.linalg.norm(o)+1e-9;sd=np.cross(tg,o);u=t[i]
            ww=w*(max(tipw,(1-u)**.62)*(1-belly)+belly*sin(PI*min(1,u*1.15+.12))*(1-u**5)) if u<1 else w*tipw*.3;tt=th*(max(.12,(1-u)**.5));P=c[i]
            for a,b in((-.5,0),(-.30,.62),(0,1.),(.30,.62),(.5,0),(0,-.45)):
                s.v.append(P+sd*a*ww+o*b*tt);s.w.append(flex*u**1.6);g=clamp((u-.25)/.75)**1.3;col=(A*(1-g)+B*g)*j*(.72 if b<=0 else .9 if a else 1.12);band=math.exp(-((u-.34)/.09)**2)*hi;s.c.append(np.r_[np.clip(col+band*(.35*B+.12),0,1),1])
        for i in range(n-1):
            for a in range(6):b=(a+1)%6;s.f.append((k0+i*6+a,k0+(i+1)*6+a,k0+(i+1)*6+b,k0+i*6+b))
        s.f.append(tuple(k0+a for a in range(6)));s.f.append(tuple(k0+(n-1)*6+a for a in range(6))[::-1])
    def build(s,n='hair'):
        s.base=np.array(s.v);s.w=np.array(s.w)[:,None];s.o=obj(n,s.v,s.f,vmat('hairV'),col=s.c);s.dyn=s.w.max()>0;return s
    def update(s,sway):
        if s.dyn:s.o.data.vertices.foreach_set('co',(s.base+s.w*np.array(sway)[None]).astype('f4').ravel());s.o.data.update()
HW,HD,HH=.45,.42,.84   # half width, half depth, height of a head
def rim(a,g=1.):
    """point on the head outline seen from above, evenly spread along the walls"""
    c,s=cos(a),sin(a);k=1/(abs(c)**7+abs(s)**7)**(1/7);return HW*g*c*k,HD*g*s*k
def hairdo(d,rm):
    st=d['style'];h=Hair(d['c'],d['tip'],rm);u=rm.uniform;Z=HH;cap=[];extra=[]
    F=-HD-.02   # plane of the fringe
    def ringlocks(a0,a1,n,z1,w,flex=0,z0=Z+.03,out=1.06,fl=0,cr=(0,.05),jz=.04,up=.05,**k):
        for i in range(n):
            a=lerp(a0,a1,(i+.5)/n)+u(-.04,.04);x,y=rim(a);e=u(-jz,jz);zz=(z1(a) if callable(z1) else z1)+e;h.lock([(cr[0]+x*.15,cr[1]+y*.15,z0+up+.03),(x*.78,y*.78,z0+up+.02),(x*1.10,y*1.10,Z-.07),(x*(out+.05),y*(out+.05),lerp(Z-.13,zz,.55)),(x*(out+fl),y*(out+fl),zz)],w*u(.88,1.12),.055,flex,hi=.5,**k)
    def bangs(L,w=.17,cr=(0,-.05),**k):
        """L: (x at root, x at tip, z tip)"""
        for x0,x1,z in L:h.lock([(cr[0]+x0*.35,cr[1]-.02,Z+.085),(x0*.8,-HD*.72,Z+.075),(x0,F-.045,Z-.06),(lerp(x0,x1,.55),F-.065,lerp(Z-.06,z,.55)),(x1,F-.03,z)],w*u(.92,1.08),.06,.05,hi=.6,out=(0,-1,.12),**k)
    if st in('hero','feather','topknot','curly') :
        pass
    if st=='hero':
        W=d.get('wide',0);ringlocks(.12*PI,.88*PI,9,.10,.27,.10,fl=.10);ringlocks(.15*PI,.85*PI,8,.30,.26,.06,fl=.16,up=.09)
        for sg in(0,1):ringlocks((-.12 if sg==0 else .9)*PI,(.12 if sg==0 else 1.12)*PI,4,.26,.20,.08,fl=.05)
        bangs([(-.40,-.44,.36),(-.27,-.37,.50),(-.12,-.24,.57),(.02,-.06,.545),(.13,.10,.60)],.21);bangs([(.40,.45,.33)],.19);bangs([(.27,.34,.47)]+([(.18,.24,.56)] if W else []),.19,cA=d['streak'],cB=0xc8d8ff)
        # crown: swept layers that grow out of the parting and end in points, never a separate tuft
        for i in range(26):
            a=2*PI*i/26+u(-.1,.1);c_,s_=cos(a),sin(a);k=u(.55,1.0);x,y=rim(a,k);l=u(.12,.24)*(1.15 if s_>-.3 else .7);sw=.10 if c_>0 else -.10
            h.lock([(c_*.05,.04+s_*.05,Z+.05),(x*.45,y*.45+.02,Z+.15),(x*.85+sw*.3,y*.85+.02,Z+.13+l*.55),(x*1.12+sw,y*1.12+.05,Z+.02+l*.95)],.27,.10,.05,out=(c_*.25,s_*.25,1),hi=.45,belly=.5)
        for x,y,l in((-.10,-.12,.25),(.12,-.05,.28),(-.02,.12,.24),(.20,.16,.20),(-.24,.10,.20)):h.lock([(x*.5,y*.5,Z+.04),(x*.9,y*.9,Z+.18),(x*1.3+.03,y*1.2,Z+.16+l*.6),(x*1.9+.10,y*1.5+.05,Z+.10+l)],.28,.11,.06,out=(x*-1,y*-1-.3,.8),hi=.45,belly=.55)
        h.lock([(0,-.02,Z+.10),(.02,-.05,Z+.30),(.12,-.12,Z+.42),(.25,-.17,Z+.36)],.06,.035,.25,out=(0,0,1))
    if st=='iris':
        ringlocks(.10*PI,.90*PI,11,.22,.25,.04,fl=-.02,up=.05)
        bangs([(-.36,-.38,.50),(-.24,-.27,.56),(-.11,-.13,.555),(.01,.02,.60),(.13,.13,.545),(.25,.27,.555),(.36,.38,.50)],.155)
        for q in(-1,1):h.lock([(q*.30,-.15,Z+.06),(q*.46,F+.03,Z-.12),(q*.50,F+.0,.42),(q*.49,F-.01,.05),(q*.47,F+.03,-.26)],.17,.08,.35,out=(q,-.6,0),hi=.7);h.lock([(q*.36,-.05,Z+.04),(q*.50,-.18,Z-.14),(q*.53,-.18,.4),(q*.51,-.16,.05)],.18,.07,.2,out=(q,0,0),hi=.6)
        # high ponytail, waist length
        extra.append(('ball',(0,.30,Z+.12),.13,d['c']));extra.append(('ring',(0,.36,Z+.10),.115,d['tie']))
        for i in range(17):
            a=u(-1,1);b=u(0,1);r=.10+.22*b;h.lock([(a*.06,.36,Z+.13),(a*.17,.56+.10*b,Z+.24-.05*b),(a*.30,.74+.06*b,Z-.20),(a*.36,.72+.05*b,.10),(a*.30,.64+.08*u(-1,1),-.52),(a*.17+u(-.05,.05),.60+u(-.05,.1),-1.0+u(-.12,.22))],.21,.085,1.15,out=(a*.8,.9,.1),n=16,hi=.6)
    if st=='prince':
        ringlocks(.08*PI,.92*PI,12,-.16,.26,.30,fl=.09,up=.10,cr=(.05,-.05));ringlocks(.2*PI,.8*PI,8,.05,.27,.2,fl=.12,up=.13,cr=(.05,-.05))
        for q in(-1,1):
            h.lock([(q*.05+.05,-.18,Z+.13),(q*.22,F+.02,Z+.10),(q*.40,F-.07,Z-.18),(q*.42,F-.05,.36),(q*.36,F-.05,.14)],.17,.07,.12,out=(q*.4,-1,.1),hi=.8)
            h.lock([(q*.05+.05,-.15,Z+.12),(q*.34,F+.08,Z+.07),(q*.50,-.30,Z-.22),(q*.53,-.27,.22),(q*.50,-.24,-.12)],.22,.08,.22,out=(q,-.4,0),hi=.8);h.lock([(q*.10,-.05,Z+.12),(q*.42,-.05,Z+.06),(q*.54,-.05,.45),(q*.56,.0,.02)],.26,.08,.2,out=(q,0,0),hi=.7)
        h.lock([(.05,-.18,Z+.12),(.10,F-.05,Z+.16),(.02,F-.11,Z-.10),(-.07,F-.07,.56)],.085,.05,.1,out=(0,-1,0),hi=.7)
    if st in('buns','bob','witch','lowbun','pigtail','braid','ponytail','cap','turban'):
        len_={'buns':.30,'bob':.12,'witch':.0,'lowbun':.34,'pigtail':.40,'braid':.30,'ponytail':.36,'cap':.42,'turban':.40}[st];ringlocks(.06*PI,.94*PI,12,len_,.25,.05,fl={'bob':-.05,'witch':.12}.get(st,0),up=.045)
        for q in(0,1):ringlocks((-.10 if q==0 else .94)*PI,(.06 if q==0 else 1.10)*PI,3,len_ if st!='cap' else .5,.2,.05)
    if st=='buns':
        bangs([(-.38,-.42,.38),(-.26,-.35,.50),(-.13,-.24,.56),(.0,-.10,.585),(.12,.05,.60),(.24,.22,.545),(.35,.37,.47),(.42,.45,.34)],.18)
        for q in(-1,1):
            c=np.array((q*.36,.08,Z+.13));extra.append(('ring2',tuple(c-np.array((q*.05,0,.09))),.14,d['tie'],q))
            for k in range(13):a=2*PI*k/13;h.lock([c+np.array((cos(a)*.05,sin(a)*.05,.19)),c+np.array((cos(a)*.17,sin(a)*.17,.13)),c+np.array((cos(a+.5)*.19,sin(a+.5)*.19,.0)),c+np.array((cos(a+1)*.10,sin(a+1)*.10,-.10))],.13,.05,.03,out=(cos(a),sin(a),.3),hi=.6)
            h.lock([c+np.array((0,0,-.05)),c+np.array((q*.17,-.05,-.12)),c+np.array((q*.19,-.08,-.42)),c+np.array((q*.14,-.10,-.62))],.12,.06,.3,out=(q,0,0),hi=.5)
        h.lock([(0,-.05,Z+.05),(-.05,-.12,Z+.24),(-.18,-.2,Z+.30)],.07,.04,.2,out=(0,0,1))
    if st=='bob':bangs([(-.37,-.38,.52),(-.22,-.23,.555),(-.07,-.07,.56),(.08,.08,.56),(.23,.23,.555),(.37,.38,.52)],.18);[h.lock([(q*.35,-.1,Z+.05),(q*.5,F+.05,Z-.15),(q*.53,F+.05,.35),(q*.42,F-.02,.10)],.22,.08,.06,out=(q,-.4,0),hi=.7) for q in(-1,1)]
    if st=='witch':
        for q in(-1,1):
            for i in range(4):h.lock([(q*.3,-.1+i*.1,Z+.05),(q*.50,F+.05+i*.14,Z-.15),(q*(.55+.02*i),F+.05+i*.15,.2),(q*(.60+.02*i),F+.02+i*.15,-.25),(q*(.52),F+.0+i*.15,-.50)],.21,.08,.35,out=(q,-.3,0),hi=.7)
        bangs([(-.40,-.46,.30),(-.28,-.42,.42),(-.12,-.33,.50),(.04,-.20,.565),(.20,-.02,.62),(.36,.42,.45),(.42,.47,.28)],.2)
    if st=='lowbun':
        for q in(-1,1):h.lock([(q*.03,-.2,Z+.09),(q*.2,F-.03,Z+.05),(q*.39,F-.05,Z-.22),(q*.47,F+.03,.42)],.24,.07,.03,out=(q*.3,-1,.2),hi=.6);h.lock([(q*.40,F,Z-.2),(q*.47,F-.02,.4),(q*.45,F-.03,.18)],.06,.03,.15,out=(q,-1,0))
        extra+=[('ball',(0,.50,.30),.19,d['c']),('ring',(0,.42,.31),.15,d['tie'])]
        for k in range(12):a=2*PI*k/12;h.lock([(cos(a)*.03,.70,.30+sin(a)*.03),(cos(a)*.15,.63,.30+sin(a)*.15),(cos(a+.6)*.18,.51,.30+sin(a+.6)*.18),(cos(a+1.1)*.12,.42,.30+sin(a+1.1)*.12)],.11,.05,0,out=(cos(a),.4,sin(a)),hi=.4)
    if st=='pigtail':
        bangs([(-.37,-.38,.50),(-.22,-.23,.555),(-.07,-.07,.565),(.08,.08,.565),(.23,.23,.555),(.37,.38,.50)],.18)
        for q in(-1,1):
            extra.append(('ring2',(q*.50,.10,.62),.09,d['tie'],q))
            for i in range(6):a=2*PI*i/6;h.lock([(q*.46,.10,.62),(q*.66+cos(a)*.05,.10+sin(a)*.08,.60),(q*.72+cos(a)*.07,.10+sin(a)*.1,.25),(q*.64+cos(a)*.03,.08+sin(a)*.05,-.12)],.15,.07,.6,out=(cos(a),sin(a),0),hi=.5)
    if st=='braid':
        for q in(-1,1):h.lock([(q*.03,-.2,Z+.09),(q*.22,F-.03,Z+.05),(q*.42,F-.05,Z-.24),(q*.50,F+.02,.34),(q*.47,F-.02,.05)],.21,.07,.10,out=(q*.4,-1,.1),hi=.6)
        bangs([(-.12,-.20,.60),(.04,.0,.63),(.16,.2,.60)],.13)
        P=[(.38,.10,.12),(.44,-.20,-.05),(.42,-.36,-.28),(.38,-.40,-.52),(.36,-.38,-.78)]
        for i in range(11):
            t=i/10;x,y,z=[np.interp(t*4,range(5),[p[k] for p in P]) for k in range(3)];w=.13*(1-.45*t)
            for q in(-1,1):h.lock([(x-q*w*.2,y-.02,z+.09),(x+q*w*.75,y-.06,z+.02),(x+q*w*.1,y-.07,z-.08)],w*1.25,.06,.02+.18*t,out=(0,-1,0),n=7,hi=.4)
        extra.append(('ring',(.36,-.38,-.80),.07,d['tie']));h.lock([(.36,-.38,-.8),(.36,-.40,-.92),(.35,-.38,-1.02)],.12,.06,.22,out=(0,-1,0))
    if st=='ponytail':
        bangs([(-.40,-.43,.40),(-.25,-.34,.53),(-.08,-.20,.59),(.10,-.02,.62),(.28,.33,.50),(.40,.44,.38)],.19);extra+=[('ring',(0,.44,.62),.11,d['tie'])]
        for i in range(8):a=u(-1,1);h.lock([(0,.42,.62),(a*.14,.62,.60),(a*.2,.68,.25),(a*.12,.60+u(-.05,.05),-.18)],.19,.08,.6,out=(a,.9,0),hi=.5)
    if st=='sidepart':
        ringlocks(.06*PI,.94*PI,12,.30,.25,.02,up=.09,cr=(.2,0));
        for q in(0,1):ringlocks((-.10 if q==0 else .94)*PI,(.06 if q==0 else 1.10)*PI,3,.42,.2,.02,cr=(.2,0))
        for x0,x1,z,l in((.20,-.02,.66,.16),(.18,-.17,.60,.18),(.14,-.31,.54,.17),(.08,-.43,.45,.13)):h.lock([(.24,-.05,Z+.05),(x0,-HD*.8,Z+l),(lerp(x0,x1,.45),F-.10,Z+.02),(x1,F-.04,z)],.25,.085,.03,out=(0,-1,.35),hi=.8)
        for x0,x1,z in((.30,.40,.60),(.36,.46,.44)):h.lock([(.24,-.05,Z+.06),(x0,-HD*.85,Z+.08),(x0+.06,F-.05,Z-.1),(x1,F-.0,z)],.18,.06,.02,out=(0,-1,.3),hi=.6)
        for i in range(9):y=lerp(-.25,.3,i/8);h.lock([(.25,y,Z+.05),(.05,y,Z+.17),(-.25,y+.03,Z+.12),(-.47,y+.05,Z-.12),(-.49,y+.05,.5)],.18,.07,.02,out=(-.3,0,1),hi=.4)
    if st=='mohawk':
        for i in range(11):
            t=i/10;a=lerp(-.55,2.1,t);y=-cos(a+.35)*.0;yy=lerp(-.40,.42,t);zz=Z+.02-(max(0,t-.72)*1.5)
            for q in(-.5,.5):h.lock([(q*.16,yy,zz-.06),(q*.20,yy-.02+.05*t,zz+.14),(q*.10,yy+.04+.12*t,zz+.27),(q*.02,yy+.12+.2*t,zz+.36-.12*t)],.2,.08,.05,out=(q,0,.2),hi=.4)
        extra.append(('fuzz',mixc(d['c'],0x000000,.35)))
    if st=='curly':
        for i in range(120):
            a=u(0,2*PI);z=u(.45 if sin(a)<-.4 else .25,Z+.1);x,y=rim(a,1.03);k=1 if z<Z else u(0,.95)
            if sin(a)<-.45 and z<.66:continue
            x,y=x*k,y*k;r=u(.08,.12);b=u(0,6);h.lock([(x+cos(b)*r,y+sin(b)*r,z+.04),(x*1.12,y*1.12,z+.08),(x+cos(b+2)*r,y+sin(b+2)*r,z),(x*1.05+cos(b+4)*r,y*1.05+sin(b+4)*r,z-.05)],.12,.07,.02,n=8,hi=.3)
    if st=='topknot':
        extra+=[('fuzz',mixc(d['c'],0x000000,.1)),('ring',(0,.12,Z+.12),.09,d['tie'])]
        for i in range(12):a=2*PI*i/12;x,y=rim(a,.98);h.lock([(x,y,Z-.12),(x*.8,y*.8,Z+.05),(x*.25,y*.25+.1,Z+.10)],.26,.05,0,hi=.4)
        for i in range(8):a=2*PI*i/8;h.lock([(0,.12,Z+.10),(cos(a)*.12,.12+sin(a)*.12,Z+.25),(cos(a)*.14,.2+sin(a)*.12,Z+.36),(cos(a)*.05,.32+sin(a)*.05,Z+.40)],.13,.06,.1,out=(cos(a),sin(a),0),hi=.4)
    if st=='feather':
        ringlocks(.06*PI,.94*PI,11,.16,.24,.10,fl=.10);[ringlocks((-.10 if q==0 else .94)*PI,(.06 if q==0 else 1.10)*PI,3,.3,.2,.05,fl=.08) for q in(0,1)];bangs([(-.40,-.45,.40),(-.25,-.30,.60),(.25,.30,.60),(.40,.45,.40)],.18)
    if st=='cap':extra.append(('capH',d['cap']))
    if st=='turban':extra.append(('turbH',d['cap'],d['tie']))
    if st=='feather':extra.append(('bardH',d['cap'],d['tie']))
    if st=='cap0':bangs([(-.33,-.36,.62),(-.12,-.14,.64),(.1,.12,.64),(.32,.35,.62)],.2)
    # temples: every style covers the corner between fringe and side hair
    if st not in('mohawk','topknot','curly'):
        L_=dict(hero=.30,iris=.42,prince=.1,buns=.40,bob=.2,witch=.1,lowbun=.44,pigtail=.45,braid=.3,ponytail=.42,sidepart=.42,cap=.52,turban=.52,feather=.34)[st]
        for q in(-1,1):
            for i in range(3):a=-(.10+.075*i)*PI;x,y=rim(a);x*=q;zz=L_+u(-.04,.04)+.05*i;h.lock([(x*.4,y*.4,Z+.07),(x*.86,y*.86,Z+.07),(x*1.10,y*1.10,Z-.08),(x*1.10,y*1.10,lerp(Z-.13,zz,.55)),(x*1.07,y*1.07,zz)],.17,.055,.04,hi=.5)
    return h.build(),extra
