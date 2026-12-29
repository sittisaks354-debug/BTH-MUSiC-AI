"""night14.py : A1..A4, the roof, rain, a last parcel with his own name on it"""
from act14 import *
def killer():
    r=cloth('ki_r',0x2c2148,blotch=.35,c2=0x1b1430);r2=cloth('ki_r2',0x1c1530);k=mat('ki_k',0x050308,1.);e=mat('ki_e',0xb45cff,.4,emit=14);br=mat('brl',0x5a2c18,.42,blotch=.4,coat=.2,bump=.3);sv=mat('sv',0xb9bcc4,.32,metal=1)
    s=base('killer',dict(skin=0x0c0a12,top=r,pants=r2,shoe=mat('ki_s',0x151018,.5),face=dict(hairc=0x050308,iris=0x3a1a5a),fat=1.10,sole=0x0d0a14));H='head'
    # everything of the face goes far behind the dark hood; two glowing slits remain
    s.add(rb((1.02,.12,1.0),(0,-.50,2.60),.02,(2,1,2)),k,H)
    for q in(-1,1):s.add(rb((.27,.03,.085),(q*.22,-.57,2.62),.012,(3,1,1),rot=(0,q*12,0)),e,H)
    P=[(q,-.50,z) for q,z in((-.56,2.06),(-.66,2.40),(-.64,2.86),(-.40,3.16),(0,3.34),(.40,3.16),(.64,2.86),(.66,2.40),(.56,2.06))];s.add(loft(curve(P,33),np.full(33,.12),np.full(33,.15),(0,-1,0),12),r,H);s.add(rb((1.30,1.16,1.10),(0,.14,2.72),.26,(6,6,6)),r,H);s.add(rb((.80,.80,.62),(0,.34,3.06),.28,(4,4,4),rot=(-30,0,0)),r,H);s.add(rb((1.36,1.0,.42),(0,.06,2.02),.18,(5,5,3)),r,'chest')
    def hem(V):z=np.clip((1.12-V[:,2])/1.02,0,1);V=V.copy();V[:,0]*=1+.18*z+.035*np.sin(V[:,0]*21)*z;V[:,1]*=1+.42*z+.05*np.sin(V[:,0]*21)*z;return V
    V,F=rb((1.12,.70,1.06),(0,0,0),.10,(14,8,10));V+=np.float64((0,0,.62));s.add((hem(V),F),r,'hips');s.add(rb((1.16,.72,.12),(0,0,1.18),.03,(5,4,1)),br,TOR);s.add(rb((.20,.05,.17),(0,-.375,1.18),.02,(1,1,1)),sv,TOR)
    s.add(rb((.14,.04,1.35),(.0,-.345,1.62),.012,(1,1,10),rot=(0,38,0)),br,TOR)
    for sd,q in(('R',-1),('L',1)):cuff(s,r,'el'+sd,(q*.60,0,1.20),(.56,.62,.26),.09);cuff(s,br,'wr'+sd,(q*.60,0,1.05),(.40,.45,.16),.04);s.add(rb((.375,.42,.30),(q*.60,-.005,.965),.09,(3,3,3)),r2,'wr'+sd)
    return s.done(1.28)
def dropm():
    m=mat('drop',0xcfe0f0,.02,coat=1.,spec=1.);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Alpha'].default_value=.22;return m
def bead(q,l,tall=1.2):
    a=rb((2,2,2),(0,0,0),.999,(1,1,1),k=3);V=a[0]/np.linalg.norm(a[0],axis=1,keepdims=True);return V*np.float64([q,q*.55,q*tall])+np.float64(l),a[1]
WIN=[0xffd27a,0xffb95a,0xffe2a8,0x9fe8ff,0xff8fd0]
def roof(S,seed=4):
    o=Obj('roof');r=random.Random(seed);w=mat('wet',0x232035,.10,coat=.6,blotch=.35,c2=0x15131f,bump=.10,bscale=3);t=w.node_tree;j=mat('joint',0x0b0a12,.5);pw=mat('par',0x4a4262,.42,blotch=.3,bump=.25,coat=.3)
    for i in range(-6,7):
        for k in range(-5,4):o.box((1.16,1.16,.10),(i*1.2+.3*(k%2)*0,k*1.2-.2,-.05),w,.025)
    o.box((18,14,.06),(0,-1,-.09),j,.001,k=1);o.box((18,.42,1.0),(0,4.4,.5),pw,.04);o.box((18.2,.60,.16),(0,4.4,1.05),pw,.04);[o.box((.5,.62,1.35),(x,4.4,.67),pw,.05) for x in(-5.2,-1.6,2.0,5.6)]
    b=[mat('bl%d'%i,c,.6,blotch=.2) for i,c in enumerate((0x2b2450,0x3a2d66,0x231f46))]
    for i in range(34):
        x=-15+i*.92+r.uniform(-.2,.2);y=r.uniform(12,24);h=r.uniform(2.2,7.2)*(1+.25*(y>18))*(.72 if abs(x-1.2)<3.4 else 1);ww=r.uniform(1.1,2.0);o.box((ww,1.6,h+3),(x,y,h/2-1.5),b[i%3],.03);o.box((ww*.5,.9,.5),(x,y,h+.2),b[(i+1)%3],.02)
        for a in range(int(ww/.30)):
            for z in range(int(h/.46)):
                if r.random()<.46:c=WIN[min(int(r.random()**2.2*5),4)];o.box((.15,.03,.22),(x-ww/2+.22+a*.30,y-.815,.2+z*.46),mat('wi%x'%c,c,.5,emit=r.choice((2.2,))),.002,k=1)
    o.done()
    # sky: painted clouds with a big moon
    n='sky';m=bpy.data.materials.new(n);m.use_nodes=True;T=m.node_tree;N=T.nodes.new;L=T.links;e=N('ShaderNodeEmission');L.new(e.outputs[0],T.nodes['Material Output'].inputs[0]);i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(sky());L.new(i.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.15;bpy.ops.mesh.primitive_plane_add(size=1,location=(0,40,16),rotation=(math.pi/2,0,0));p=bpy.context.object;p.name='skyp';p.scale=(56,56,1);p.data.materials.append(m);S.sky=p
    m2=mat('moon',0xfff6fa,1.,emit=1.5);mo=Obj('moon');a=np.arange(48)/48*2*math.pi;mo.add((np.r_[np.c_[3.35*np.cos(a),0*a,3.35*np.sin(a)],[[0,0,0]]],np.array([(i,(i+1)%48,48,48) for i in range(48)])),m2);mo.done().pos((0,39.5,21.6))
    S.area((3.2,3.6,7.6),(0,0,1.8),900,(.70,.62,1.),2.2);S.area((-5.0,-5.5,5.0),(0,0,1.7),330,(.82,.80,1.),3.6);S.area((5.6,-1.8,3.4),(.3,0,1.8),360,(1.,.42,.86),1.8);S.area((-6,2.0,3.4),(-.3,0,1.8),420,(.32,.78,1.),1.8)
def sky():
    f='/tmp/claude-0/s/924393148190/scratchpad/v14/tex/sky.png'
    import os,cv2
    if os.path.exists(f):return f
    N=1600;R=np.random.default_rng(8);yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N
    def fb(sx,sy,o=6,g=.55):
        n=0;a=1.
        for k in range(o):q=R.random((int(sy*2**k)+3,int(sx*2**k)+3)).astype(np.float32);n=n+a*cv2.resize(q,(N,N),interpolation=cv2.INTER_CUBIC);a*=g
        return (n-n.min())/(n.max()-n.min())
    c=np.clip((fb(3,7)+.45*fb(8,20)-.62)/.34,0,1);mx,my=.50,.40;d=np.hypot(xx-mx,yy-my);top=np.float32([58,14,24]);bot=np.float32([150,44,104]);u=np.clip((yy-.10)/.62,0,1)[...,None];s=top*(1-u)+bot*u;s=s+np.exp(-d/.16)[...,None]*np.float32([110,62,84]);cl=np.float32([176,74,128])*(1-u*.4)+np.exp(-d/.20)[...,None]*np.float32([90,110,110]);s=s*(1-c[...,None]*.85)+cl*(.45+.75*fb(6,14)[...,None])*c[...,None]*.85
    st=R.random((N,N));s[(st>.9994)&(c<.2)]+=150;s=cv2.GaussianBlur(s,(0,0),.7);m=np.clip((.060-d)/.0018,0,1)[...,None];cr=fb(24,24,5,.6);mo=np.float32([255,250,252])*(1.02+.0*cr[...,None]);s=s*(1-m)+mo*m;cv2.imwrite(f,np.uint8(np.clip(s,0,255)));return f
def openbox():
    """the parcel, lid open, light inside"""
    o=Obj('box');m=mat('kraftb98650',0xb98650,.82,blotch=.16,bump=.12,bscale=14);w,d,h=.90,.80,.56;t=.03;o.box((w,d,t),(0,0,t/2),m,.01)
    for q in(-1,1):o.box((w,t,h),(0,q*(d/2-t/2),h/2),m,.01);o.box((t,d,h),(q*(w/2-t/2),0,h/2),m,.01)
    o.box((w*.86,d*.86,.02),(0,0,.20),mat('glow',0x20c8f0,.4,emit=3),.004);return o.done()
def flaps():
    L=[]
    for q in(-1,1):o=Obj('lid');o.box((.90,.40,.022),(0,-.20,0),mat('kraftb98650',0xb98650,.82),.008);L.append(o.done())
    return L
def putbox(m,b,F,op,gl=None):
    b.at(m)
    for o,q,a in zip(F,(-1,1),(222,112)):o.at(m@E4((0,0,0 if q<0 else 180),(0,-.39 if q<0 else .39,.57))@E4((180+a*op,0,0)))      # front flap falls open towards us, back flap stands up behind the light
def bolt(S,l,p,c=(.26,.62,1.),r=.12):return S.point(l,p,c,r)
def A1(S):
    """the box breathes light on his face; behind him the shape rises to its full height and opens its arms"""
    roof(S);n=nathi();k=killer();b=openbox();F=flaps();N=Actor(n,(-.62,-1.1,0),24);K=Actor(k,(.86,1.7,0),-16,w=.34);g=bolt(S,(0,0,2),70)
    N.step('L',1.36,1.62,(-.78,-1.28,0),16,.14).step('R',1.62,1.86,(-.78,-1.28,0),16,.14)
    def f(t):
        op=ss(.05,.42,t);r=ss(.25,1.15,t);h=ss(1.22,1.42,t);N.go(t,sit=.04+.09*h,lean=(0,.02),spine=(6-10*h,0,2*nz(t,2)),chest=(5-6*h,0,-3),head=(12*(1-h)-8*h,3*nz(t,3),-3+20*h),hands=onbody(N,b,(.90,.80,.56),t,(0,-.90,-.44),(0,2*nz(t,5,1.5),0)),face=dict(mouth=(.80,.12+.50*op*(1-.4*h)+.30*h,-.35),brow=(13,13),browy=.6+.4*h,look=(.1+.8*h,-.7+.9*h),blink=bl(t,.08,1.26),wide=.5+.5*h))
        putbox(N.box,b,F,op);q=(N.box@np.array([0,-.05,.75,1]))[:3];g.location=Vector(q);g.data.energy=(14+70*op)*(1+.12*nz(t,1,4))
        K.go(t,at=(.86,1.7,-1.5*(1-ss(-.4,.75,t))),yaw=-16,sit=.05,spine=(14-20*r,0,2*nz(t,4)),chest=(8-12*r,0,0),head=(20-10*r,3*nz(t,6),-6),hands=lambda G:((1.80+.06*nz(t,1),1.0,1.7+1.75*r+.06*nz(t,7,2)),(-.10-.50*r,.80,1.7+1.80*r+.06*nz(t,9,2))),sw=(30,-30),wr=((0,0,0),(0,0,0)))
        z=ss(0,1,t/2.2);S.cam((-.1+.25*z,-9.8+.7*z,1.25+.15*z),(-.02,.4,2.40),51,0);S.mark=dict(box=q)
    S.live=1;return f
def A2(S):
    """his two block hands turn the parcel up into the rain; the name comes through on the label"""
    roof(S);n=nathi();b=cardbox((.86,.62,.90));g=bolt(S,(0,-1.0,2.2),14,(.45,.85,1.),.25);g2=bolt(S,(0,-1.5,.7),90);N=Actor(n,(0,.2,0),0)
    t_='/tmp/claude-0/s/924393148190/scratchpad/ep60/tx/p/';m=bpy.data.materials.new('label');m.use_nodes=True;T=m.node_tree;X=T.nodes.new;L=T.links;B=T.nodes['Principled BSDF'];B.inputs['Roughness'].default_value=.35;i1=X('ShaderNodeTexImage');i1.image=bpy.data.images.load(t_+'lab_print.png');i2=X('ShaderNodeTexImage');i2.image=bpy.data.images.load(t_+'lab_name.png')
    a=X('ShaderNodeMix');a.data_type='RGBA';a.inputs[6].default_value=(.82,.80,.75,1);L.new(i1.outputs[0],a.inputs[7]);L.new(i1.outputs[1],a.inputs[0]);uv=X('ShaderNodeTexCoord');s=X('ShaderNodeSeparateXYZ');L.new(uv.outputs['UV'],s.inputs[0]);nn=X('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=9;L.new(uv.outputs['UV'],nn.inputs['Vector']);w=X('ShaderNodeMath');w.operation='MULTIPLY_ADD';L.new(nn.outputs[0],w.inputs[0]);w.inputs[1].default_value=.25;L.new(s.outputs[0],w.inputs[2]);d=X('ShaderNodeMath');d.operation='SUBTRACT';L.new(w.outputs[0],d.inputs[1]);v=X('ShaderNodeMath');v.operation='MULTIPLY';v.use_clamp=True;v.inputs[1].default_value=14;L.new(d.outputs[0],v.inputs[0]);k=X('ShaderNodeMath');k.operation='MULTIPLY';L.new(v.outputs[0],k.inputs[0]);L.new(i2.outputs[1],k.inputs[1]);c=X('ShaderNodeMix');c.data_type='RGBA';L.new(k.outputs[0],c.inputs[0]);L.new(a.outputs[2],c.inputs[6]);L.new(i2.outputs[0],c.inputs[7]);L.new(c.outputs[2],B.inputs['Base Color']);W_=d.inputs[0]
    bpy.ops.mesh.primitive_plane_add(size=1);p=bpy.context.object;p.name='b2lab';p.data.materials.append(m);p.scale=(1,1,1)
    dr=[Obj('bag') for _ in range(1)][0];wm=dropm();R=random.Random(3)
    for i in range(80):q=R.uniform(.007,.020);dr.add(bead(q,(R.uniform(-.40,.40),-.312,R.uniform(.04,.86)),R.uniform(1.,1.5)),wm)
    dr.done()
    def f(t):
        r=ss(-.1,.50,t);j=.012*nz(t,2,3);M_=E4((-20-36*r+1.5*nz(t,1),2.5*nz(t,3,.8)+4*(1-r),180+2*nz(t,4)),(.0,-.98+j,1.20+.12*r));b.at(M_);h=lambda q:(M_@np.array([-q*.56,.02,.26,1]))[:3]
        N.go(t,sit=.05,spine=(4,0,0),head=(0,0,0,0,60,0),hands=(h(1),h(-1)),sw=(10,-10),wr=((-14,0,0),(-14,0,0)))
        m4=M_@E4((90,0,0),(0,-.317,.46));m4[:3,0]*=.66;m4[:3,1]*=.66*.72;p.matrix_world=Matrix(m4.tolist());dr.at(M_);W_.default_value=1.35*ss(.0,1.,(t-.55)/.75);g.location=(0,-.7,2.7);g2.location=(0,-1.55,.75);g2.data.energy=90*(1+.15*nz(t,6,3));S.cam((.03*nz(t,4,.6),-.42,3.78-.12*t),(0,-1.30,1.62),31,2*nz(t,1,.4))
    S.live=1;return f
def A3(S):
    """he understands. rain on the face, eyes run left and right, a breath he cannot finish"""
    roof(S);n=nathi();N=Actor(n,(0,-.4,0),0);g=bolt(S,(0,-1.7,1.5),46);wm=dropm();R=random.Random(5);dr=[]
    for i in range(12):o=Obj('bag');q=R.uniform(.012,.02);o.add(bead(q*.8,(0,0,0),2.4),wm);o.done();dr.append((o,R.choice((-.44,-.40,-.06,-.02,.04,.07,.39,.44))+R.uniform(-.015,.015),R.uniform(0,1),R.uniform(.35,.8)))
    def f(t):
        u=t/1.1;sh=.8*math.sin(t*47)+.6*math.sin(t*71);N.go(t,sit=.03+.02*math.sin(t*9),spine=(-3-3*u,0,0),chest=(-4*ss(0,.4,t)+2*math.sin(t*9),0,.5*sh),head=(4-10*ss(.05,.35,t),-6*u+.4*sh,3*math.sin(t*5)),face=dict(mouth=(.95,.30+.35*ss(.1,.4,t)+.06*math.sin(t*17),-.75),brow=(17,17),browy=.9,look=(key(t,(0,-.6),(.16,-.6),(.24,.7),(.46,.7),(.54,0.),(1,0.)),.15),wide=.9,blink=bl(t,.20)))
        H=N.G['head'];[o.at(H@E4((0,0,0),(x,-.462,.92-((p+t*v)%1)*.86))) for o,x,p,v in dr];S.cam((-.35+.25*u,-5.9+.75*u,2.05+.1*u),(0,-.4,2.38),76,-2+3*u)
    S.live=1;return f
def A4(S):
    """wide: the arm comes down, a ring of light cuts the rain, Nathi is thrown back"""
    roof(S);n=nathi();k=killer();b=openbox();F=flaps();N=Actor(n,(-.95,-1.0,0),30);K=Actor(k,(1.0,1.3,0),-22,w=.34);g=bolt(S,(0,0,2),80);rg=mat('ring',0xa030ff,.4,emit=2.4);w2=mat('ring2',0xffa8ff,.4,emit=2.6);O=Obj('ring');P=[(math.cos(a),0,math.sin(a)) for a in np.linspace(.0,2*math.pi*.93,60)];O.add(loft(P,.030*np.sin(np.linspace(.05,math.pi-.05,60))**.5,.030*np.sin(np.linspace(.05,math.pi-.05,60))**.5,(0,-1,0),8),rg);O.add(loft([(x*.965,0,z*.965) for x,y,z in P],np.full(60,.011),np.full(60,.011),(0,-1,0),6),w2);O.done();gl=S.point((1,0,3.4),1,(.75,.35,1.),.3)
    K.step('L',.02,.20,(.86,1.0,0),-28,.16);N.step('L',.30,.52,(-1.18,-1.16,0),24,.22).step('R',.56,.80,(-1.22,-1.18,0),24,.18)
    def f(t):
        h=ss(-.05,.17,t);k_=pulse(t,.17,3.2);rec=ss(.6,1.6,t);N.go(t,sit=.05+.13*k_+.05*rec,lean=(-.05*k_,.10*k_),spine=(-14*k_+5*rec,6*k_,0),chest=(-10*k_+4*rec,0,4*nz(t,2)),head=(-12*k_+6*rec,5*k_+3*nz(t,3),18),hands=onbody(N,b,(.90,.80,.56),t,(0,-.90,-.46+.16*k_),(-12*k_,5*nz(t,5),0)),face=dict(mouth=(1.05,.95-.45*rec,-.5),brow=(16,16),browy=1.,look=(.6,.5),wide=1.,blink=bl(t,1.35)))
        putbox(N.box,b,F,1.);q=(N.box@np.array([0,-.05,.75,1]))[:3];g.location=Vector(q);g.data.energy=80*(1+.2*nz(t,1,4))
        K.go(t,sit=.05+.08*k_,spine=(-12+30*h-8*rec,0,10-24*h),chest=(-6+14*h-6*rec,0,6-16*h),head=(-4+10*h,3*nz(t,6),8),hands=lambda G:((2.15,.7,3.1+.5*nz(t,2,.6)*.3),tuple(key(t,(-.05,(-.02,.6,3.75)),(.17,(-.12,.12,2.05)),(.7,(-.06,.2,1.95)),(1.5,(.0,.3,2.4))))),sw=(30,-30))
        z=ss(0,.35,t);O.pos((.35-.12*z,-.22,2.75),(0,-150*t-200*z,14+10*math.sin(t*1.3)),1.2+.85*z+.05*math.sin(t*5));gl.location=(.2,-.5,3.0);gl.data.energy=260*k_+90
        u=t/2.5;S.cam((-.25+.35*u,-13.2-.5*u,1.15+.1*u),(.05,.6,3.10),54,0);S.mark=dict(box=q)
    S.live=1;return f
CUT=dict(A1=66,A2=66,A3=33,A4=75)
