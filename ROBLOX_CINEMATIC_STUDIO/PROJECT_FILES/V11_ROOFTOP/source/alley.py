"""V5 night (stone gate, lantern, moon, wet flagstones) rebuilt as a real set for the original Realistic cast"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v9')
import film9,film7
from film9 import *
_rm=film7._rm
R0=random.Random
def nodes(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();return m,t.nodes.new,t.links
def skyplane():
    m,N,L=nodes('nsky');o=N('ShaderNodeOutputMaterial');E=N('ShaderNodeEmission');L.new(E.outputs[0],o.inputs[0]);c=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.05,.05,.10);L.new(c.outputs['Object'],mp.inputs[0])
    z=N('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1;z.inputs['Detail'].default_value=7;z.inputs['Distortion'].default_value=.15;L.new(mp.outputs[0],z.inputs[0]);r=N('ShaderNodeValToRGB');L.new(z.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=.36;e[0].color=(.006,.014,.034,1);e[1].position=.72;e[1].color=(.050,.090,.150,1);L.new(r.outputs[0],E.inputs[0]);E.inputs[1].default_value=1.
    return m
def moon(x,y,z,r):
    m,N,L=nodes('moon');o=N('ShaderNodeOutputMaterial');E=N('ShaderNodeEmission');L.new(E.outputs[0],o.inputs[0]);c=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.42/r*3;n.inputs['Detail'].default_value=5;L.new(c.outputs['Object'],n.inputs[0]);q=N('ShaderNodeValToRGB');L.new(n.outputs[0],q.inputs[0]);q.color_ramp.elements[0].position=.36;q.color_ramp.elements[0].color=(.30,.40,.55,1);q.color_ramp.elements[1].position=.62;q.color_ramp.elements[1].color=(.86,.93,1,1);L.new(q.outputs[0],E.inputs[0]);E.inputs[1].default_value=2.3
    tball(r,x,y,z,m)
    h,N,L=nodes('halo');o=N('ShaderNodeOutputMaterial');A=N('ShaderNodeAddShader');T_=N('ShaderNodeBsdfTransparent');E=N('ShaderNodeEmission');E.inputs[0].default_value=(.35,.55,.9,1);c=N('ShaderNodeTexCoord');g=N('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/(r*3.4),)*3;L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],g.inputs[0]);p=N('ShaderNodeMath');p.operation='POWER';L.new(g.outputs[0],p.inputs[0]);p.inputs[1].default_value=2.4;k=N('ShaderNodeMath');k.operation='MULTIPLY';L.new(p.outputs[0],k.inputs[0]);k.inputs[1].default_value=.55;L.new(k.outputs[0],E.inputs[1]);L.new(E.outputs[0],A.inputs[0]);L.new(T_.outputs[0],A.inputs[1]);L.new(A.outputs[0],o.inputs[0])
    tb(r*7,r*7,.01,h,x,y,z+r+.5,0)
def alley(seed=3,mp_=(-9.5,17.5,-60,5.2)):
    wetness(1);env('rooftop_59f',.12,3.6,(.42,.66,1.2),cam=.03);r=R0(seed)
    sky_=tb(240,140,.1,skyplane(),0,35,-90,0);sky_.visible_diffuse=False
    moon(*mp_)
    S=[pbr('gst%d'%i,'medieval_blocks_03' if i<2 else 'mossy_rock',[2.3,1.7,2.0][i],wet=.45,val=[.95,1.15,.85][i],sat=.28,nor=1.8) for i in range(3)];F=[pbr('gfl%d'%i,['rock_wall_10','monastery_stone_floor','mossy_rock'][i],[3.2,3.0,3.4][i],wet=.9,rough=.40,val=[.50,.62,.5][i],sat=.15,nor=1.5) for i in range(3)]
    ms=pbr('gmoss','leafy_grass',.7,val=.42,tint=0x3f6a2c,nor=2);tb(40,.2,34,ms,0,-.15,0,0)
    # flagstones, each its own slab with a little tilt; low ones hold water
    w=_rm('gwat',0x05080c,.03,.6,trans=0) if 0 else _rm('gwat',0x04070b,.02,.8)
    z=6.5
    while z>-9:
        d=r.uniform(.85,1.35);x=-9-r.random()
        while x<9:
            wd=r.uniform(1.0,1.9);h=r.uniform(-.02,.03)
            tb(wd-.10,.2,d-.10,F[r.randrange(3)],x+wd/2,-.10+h,z-d/2,.045,rx=r.uniform(-.012,.012),ry=r.uniform(-.035,.035),rz=r.uniform(-.012,.012))
            x+=wd
        z-=d
    for i in range(0):tball(1,r.uniform(-5,5),-.006,r.uniform(-4.5,4.5),w,None,(r.uniform(.4,1.2),.010,r.uniform(.3,.7)))
    g=[];TF=[(r.uniform(-6,6),r.uniform(-4.4,4.6)) for _ in range(46)]
    for x,zz in TF:tball(1,x,-.01,zz,ms,None,(r.uniform(.12,.32),.055,r.uniform(.08,.2)))
    gm=_rm('gblade',0x3c6a26,.6)
    for i in range(1500):
        x,zz=r.choice(TF);x+=r.gauss(0,.13);zz+=r.gauss(0,.10)
        if r.random()<.2:x,zz=r.uniform(-7,7),-4.6+r.random()*.25
        g.append(((x,-zz,.04),(.022,.014,r.uniform(.05,.17))))
    multi(g,gm)
    # stone courses
    def wall(x0,x1,z,h0,h1,dep=.7,hole=None):
        y=h0;k=0
        while y<h1-.05:
            hh=min(r.uniform(.50,.82),h1-y);x=x0-r.random()*.5*(k%2)
            while x<x1:
                wd=r.uniform(.65,1.5);a,b=max(x,x0),min(x+wd,x1);x+=wd
                if b-a<.12:continue
                if hole and y<hole[2] and b>hole[0] and a<hole[1]:
                    if a<hole[0]-.15:b=hole[0]
                    elif b>hole[1]+.15:a=hole[1]
                    else:continue
                tb(b-a-.035,hh-.035,dep+r.uniform(-.06,.10),S[r.randrange(3)],(a+b)/2,y+hh/2,z,.055,rz=r.uniform(-.012,.012),ry=r.uniform(-.02,.02))
            y+=hh;k+=1
        dk=_rm('gmort',0x07080a,.95)
        if hole:tb(hole[0]-x0,h1-h0,dep*.8,dk,(hole[0]+x0)/2,(h0+h1)/2,z,0);tb(x1-hole[1],h1-h0,dep*.8,dk,(hole[1]+x1)/2,(h0+h1)/2,z,0);tb(hole[1]-hole[0],h1-hole[2]-.5,dep*.8,dk,(hole[1]+hole[0])/2,(h1+hole[2]+.5)/2,z,0)
        else:tb(x1-x0,h1-h0,dep*.8,dk,(x0+x1)/2,(h0+h1)/2,z,0)
    HX=(1.0,3.3);HY=3.55;Z=-5.0
    wall(-.9,6.4,Z,0,7.0,.8,(HX[0]-.35,HX[1]+.35,HY+.1));wall(-10,-.9,Z-.5,0,1.25,.6);[tb(1.1,.2,.95,S[1],-10+i*1.12,1.34,Z-.5,.05,rz=r.uniform(-.02,.02)) for i in range(9)]
    for s,x in((-1,HX[0]-.17),(1,HX[1]+.17)):
        for i in range(7):tb(.46 if i%2 else .60,.48,.95,S[1],x+s*(0 if i%2 else .05),.25+i*.5,Z+.1,.05)
    n=9;cx=(HX[0]+HX[1])/2;R1=(HX[1]-HX[0])/2+.2
    for i in range(n):a=PI*(i+.5)/n;tb(.62,.50,1.0,S[1],cx+cos(a)*(R1+.08),HY-.05+sin(a)*.95,Z+.14,.05,rz=a-PI/2) if 0 else tb(.50,.62,1.0,S[1],cx+cos(a)*(R1+.08),HY-.05+sin(a)*.95,Z+.14,.05,rz=a-PI/2)
    # passage behind the door
    pb=pbr('gpb','worn_brick_wall',2.2,val=.5,world=1);tb(.3,5,6,pb,HX[0]-.2,2.4,Z-3,0);tb(.3,5,6,pb,HX[1]+.2,2.4,Z-3,0);tb(3,5,.3,pb,cx,2.4,Z-6,0);tb(3,.3,6,pb,cx,4.6,Z-3,0);rl((cx,3.9,Z-3.0),(cx,0,Z-3.2),60,(1,.58,.26),.6)
    # iron door
    ir=pbr('gir','rusty_metal_02',2.2,wet=.35,val=.34,sat=1.0,nor=1.4);i2=pbr('gi2','green_metal_rust',1.0,wet=.4,val=.7);D_=empty();pos(D_,HX[0]+.03,0,Z+.45);W_=HX[1]-HX[0]-.06
    tb(W_,3.75,.13,ir,W_/2,1.9,0,.02,D_);[tb(W_+.02,.24,.21,i2,W_/2,y,0,.02,D_) for y in(.35,1.55,3.45)];[tb(.18,3.75,.20,i2,x,1.9,0,.02,D_) for x in(.09,W_-.09)]
    bl=_rm('giron',0x15171b,.45,metal=.8)
    for y in(.35,1.55,3.45):[tball(.05,.18+i*.31,y,.12,bl,D_) for i in range(7)];[tball(.05,.18+i*.31,y,-.12,bl,D_) for i in range(7)]
    tb(.7,.7,.18,i2,W_/2,2.6,0,.02,D_);tb(.5,.5,.22,_rm('gdk',0x020203,.9),W_/2,2.6,0,0,D_);[tb(.05,.5,.24,bl,W_/2+q,2.6,0,0,D_) for q in(-.12,.12)];ttube([(W_-.3,1.75,.12),(W_-.3,1.75,.26),(W_-.3,1.35,.26),(W_-.3,1.35,.12)],1,bl,D_,.03)
    # lantern
    lx,ly,lz=cx+.05,5.15,Z+1.05;G=empty();pos(G,lx,ly,lz);ttube([(lx,ly+.75,Z+.3),(lx,ly+.75,lz),(lx,ly+.42,lz)],1,bl,None,.035)
    tb(.5,.10,.5,bl,0,.38,0,.02,G,taper=(.35,.35));tb(.36,.06,.36,bl,0,-.32,0,.02,G);gl=_rm('glamp',0xffa040,.4,emit=9);tb(.27,.55,.27,gl,0,.02,0,.03,G);[tb(.035,.62,.035,bl,a*.17,.02,b*.17,0,G) for a in(-1,1) for b in(-1,1)]
    L1=rl((lx,ly-.5,lz+.1),(lx-.5,0,lz+1.4),330,(1,.50,.17),.5);L2=rl((lx,ly,lz+.7),(lx,ly-.5,Z),70,(1,.55,.2),.4)
    mo=rl((-9,10,-4),(0,.8,-1),2300,(.42,.62,1),2.5);rl((-3,7,9),(0,1,-2),330,(.34,.52,1),5)
    # skyline
    tw=[_rm('gt%d'%i,c,.8) for i,c in enumerate((0x070b14,0x0a101c))];wi=_rm('gw',0xffb04a,.4,emit=5);q=[]
    for i in range(26):
        x=-34+i*2.6+r.uniform(-.8,.8);h=r.uniform(3,10);zz=-46-r.random()*8;b=r.uniform(1.6,3.2);tb(b,h,2,tw[i%2],x,h/2-2,zz,.02);ttube([(x,h-2,zz),(x,h-2+b*1.1,zz)],[1,.02],tw[i%2],None,b*.6) if i%3==0 else 0
        for _ in range(5):q.append(((x+r.uniform(-.35,.35)*b,-(zz+1.03),r.uniform(0,h-2.6)),(.18,.03,.3)))
    multi(q,wi)
    def tk(t):f=1+.05*sin(t*11)+.04*sin(t*17.3);L1.data.energy=330*f;L2.data.energy=70*f
    return dict(tick=tk,door=D_)
def nbox():
    n,P,op=film9.nbox();P.location=(0,-.98,.10);P.rotation_euler=(.10,0,0);P.scale=(.92,)*3;return n,P,op
def lit(n,P,near=34):
    """cold glow that comes out of the box, onto face and chest"""
    g=rl((0,0,0),(0,1,0),0,(.13,.52,1),.42);m=_rm('gcore',0x0a4dff,.4,emit=2.2);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);c=tb(.70,.02,.60,m,0,.16,0,.01,P);h_=_rm('gheart',0x58c8ff,.4,emit=9);h_.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1);tball(.13,0,.02,0,h_,c,(1.3,.6,1.1));M=magic(.36);M.parent=P;pos(M,0,.62,0);C=blocky.Cubes(9,.30,.9,(0x7fd8ff,0x4a90ff),2.4,.022,5)
    def tk(t,q,x,z,ry):
        hide(c,q<.05);fx,fz=sin(ry),cos(ry);aim(g,(x+fx*1.05,1.45,z+fz*1.05),(x+fx*.25,2.9,z+fz*.3));g.data.energy=near*q*(1+.06*sin(t*13));s=max(.001,q);M.scale=(s,)*3;M.children[0].rotation_euler=(PI/2,0,-t*1.2) if M.children else (0,0,0);C.tick(t,x+fx*1.0 if q>.1 else 0,1.6 if q>.1 else -40,z+fz*1.0,.9)
    return tk
HB_=dict(armL=(-.92,0,-.20),armR=(-.92,0,.20))
def wide():
    S=alley();n,P,op=nbox();gl=lit(n,P);rl((-4.6,4.4,-4.4),(-.9,2.2,-1),520,(.5,.72,1),1.0)
    def f(t,u):
        S['tick'](t);rot(S['door'],0,-.02,0);o=ss(.75,1.35,t);q=ss(.85,1.6,t);x,z,ry=-.75,-1.1,.16;use(n,x,0,z,ry);br=.012*sin(t*3.2);op(o)
        pose(n,**HB_,torso=(.10-.13*bump(1.0,1.8,t)+br,.03*sin(t*1.1),0),head=(.36-.10*q+br,.06*sin(t*1.4)-.10*q,.05*ss(.2,.8,t)));fc(n,eye=lerp(.95,1.3,q),brow=-.85,browY=.7*q,smile=-.55,ly=.95,lx=0,nob=t>.8);gl(t,q,x,z,ry)
        look((-1.75+u*.5,3.55-u*.15,6.2-u*1.5),(-.12-u*.2,1.95,-1.3),41,.02,focus=(x,2.5,z+.5),f=2.4)
    return f
def gate():
    S=alley();n,P,op=nbox();op(1);K9=killer9();gl=lit(n,P,40);rl((-4,4.6,-2.6),(-1.3,2.2,1.2),420,(.5,.72,1),1.0)
    def f(t,u):
        S['tick'](t);d=ss(.35,1.25,t);rot(S['door'],0,-1.92*d,0);x,z,ry=-.62,.2,.42;h=ss(1.25,1.75,t);use(n,x,0,z,ry);pose(n,**HB_,torso=(.05-.09*h,-.10*h,0),head=(.30-.27*h,-.12+.50*bump(.45,.95,t)*.3+.42*h,.03*sin(t*19)*h));fc(n,eye=lerp(1,1.38,h),brow=-.95,browY=h,smile=-.75,ly=.8-.8*h,lx=.9*ss(.45,.8,t),nob=1);gl(t,1,x,z,ry)
        w=ss(.9,3.1,t);ph=sin(w*PI*3);hide(K9['root'],d<.02);hide(K9['smile']);pos(K9['root'],2.1,.03*abs(ph),-7.0+3.0*w);rot(K9['root'],0,-.22,.018*ph);rot(K9['armL'],ph*.16,0,.08);rot(K9['armR'],-ph*.14,0,-.08);rot(K9['head'],.20-.12*ss(2.0,2.9,t),0,0)
        look((-.35+u*.2,2.95-u*.1,7.3-u*.6),(.62+u*.1,2.42,-1.6),41,-.015,focus=lerp3((x,2.6,z+.4),(2.1,2.6,-4.2),ss(1.05,1.6,t)),f=1.7)
    return f
def kcu():
    S=alley(3,(-27.5,29.5,-60,6.2));rot(S['door'],0,-1.92,0);K9=killer9();rl((-3.6,5.2,-5.2),(0,2.7,-1.5),900,(.5,.7,1),.9);rl((3.2,3.0,-1.0),(0,2.5,-1.5),190,(1,.52,.2),.9);g=rl((-1.6,.9,1.8),(0,2.2,-1.4),16,(.15,.5,1),1.4);hide(K9['smile'])
    def f(t,u):
        S['tick'](t);z=-1.7+.55*ss(0,2.4,t);pos(K9['root'],.25,.02*abs(sin(t*2.6)),z);rot(K9['root'],0,.16,.012*sin(t*2.6));b=ss(1.2,1.9,t);rot(K9['head'],.30-.20*ss(.2,1.0,t),.10*b,.13*b);rot(K9['armR'],-.95*ss(1.0,1.9,t),0,.16*b);rot(K9['armL'],.05,0,.07)
        look((1.55-u*.3,1.15+u*.12,3.2-u*.75),(-.25,2.95,-1.7),43,.05-u*.03,focus=(.25,2.75,z+.4),f=1.9)
    return f
DUR=dict(wide=2.6,gate=3.2,kcu=2.6);ORDER=['wide','gate','kcu']
film7.DUR.update(DUR)
for k in ORDER:film7.FN[k]=globals()[k]
_o=film7.setup
if __name__=='__main__':
    w,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];film7.RATE=24;HQ=spp>=12
    def su(*a):
        s=_o(*a);c=s.cycles;s.render.use_persistent_data=True;s.render.image_settings.quality=97
        if HQ:c.adaptive_threshold=.04;c.denoising_prefilter='ACCURATE';c.denoising_quality='HIGH'
        return s
    film7.setup=su;out='/tmp/claude-0/s/924393148190/scratchpad/v12/'+out;os.makedirs(out,exist_ok=True)
    for a in sys.argv[4:]:
        i,q=a.split(':');N=round(DUR[i]*24)
        fr=[round(float(x)*24) for x in q.split(',')] if '/' not in q else list(range(int(q.split('/')[0]),N,int(q.split('/')[1])))
        try:film7.run(i,fr,w,spp,1,out+'/%s_%03d.jpg',0)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-900:],flush=True)
