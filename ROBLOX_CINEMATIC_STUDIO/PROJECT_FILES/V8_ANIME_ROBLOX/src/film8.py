"""V8 preview shots. python3 film8.py SHOT w spp [a:b[:step]|t,t,t] ; feet are planted, every pose is a function of time"""
from sets8 import *;from st8 import scene;import subprocess,time
FPS=24;FX=face8;ex=FX.expr;mx=FX.mix
def wav(k):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/claude-0/s/924393148190/scratchpad/v9/vf/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4')
class Lips:
    """mouth from the recording itself: loudness opens it, bright sounds widen it, dark sounds round it"""
    def __init__(s,k,t0):
        a=wav(k);h=160;n=len(a)//h;w=np.lib.stride_tricks.sliding_window_view(np.pad(a,(200,200)),400)[::h][:n]*np.hanning(400);F=np.abs(np.fft.rfft(w));f=np.fft.rfftfreq(400,1/16000);r=np.sqrt((w**2).mean(1));r=np.clip(r/(np.percentile(r,92)+1e-6),0,1.15);lo=F[:,(f>250)&(f<900)].sum(1);hi=F[:,(f>1500)&(f<3500)].sum(1);b=hi/(lo+hi+1e-6);k_=np.array([1,2,3,2,1])/9;s.r=np.convolve(r,k_,'same');s.b=np.convolve(b,k_,'same');s.t0=t0;s.d=n/100
    def __call__(s,t):
        i=(t-s.t0+.03)*100
        if i<0 or i>=len(s.r)-1:return 0.,0.
        return float(np.interp(i,range(len(s.r)),s.r)),float(np.interp(i,range(len(s.b)),s.b))
    def on(s,f,t,g=.85):
        r,b=s(t)
        if t<s.t0-.02 or t>s.t0+s.d:return f
        o=clamp((r-.10)*1.25)*g;f=dict(f);f['open']=max(.0,o);f['wide']=clamp(.35+1.5*(b-.28),0.05,1.);return f
def lc(ch,j,p):return ch.JM[j]@V(p) if j in ch.JM else V((0,0,2))
def rf(ch,p,q):
    """point in the actor's root frame (metres before scale)"""
    r=V(p.get('root',(0,0,0)));return r+R('Z',p.get('yaw',0))@(V(q)*ch.S)
def hand(t,g):return (cos(t*g),sin(t*g*1.3))
def umbrella(c):
    g=grp();m=mat('umb%x'%c,c,'cloth',rough=.35,coat=.4);o=tubem([(0,0,1.42),(0,0,1.40),(0,0,1.30),(0,0,1.12),(0,0,.96)],[.02,.25,.62,.92,1.04],m,8);o.parent=g;tubem([(0,0,-.1),(0,0,1.55)],.016,mat('ir',0x2a2a30,metal=.8,rough=.4),6).parent=g;return g
def held(ch,o,sd='R',up=1):g=1 if sd=='L' else -1;return ch.on('wr'+sd,o,(-g*.075,0,-.185),(PI/2*up,0,0))
def rocks(n,box,s=(.4,1.4),seed=0,t='mossy_rock',tint=None,lean=.5):
    rm=random.Random(seed);m=tex('rk'+t+str(tint),t,1.6,tint,wet=.35)
    for _ in range(n):q=rm.uniform(*s);bx((q*rm.uniform(.7,1.4),q*rm.uniform(.7,1.3),q*rm.uniform(.7,1.8)),[rm.uniform(*b) for b in box],m,r=q*.14,rot=(rm.uniform(-lean,lean),rm.uniform(-lean,lean),rm.uniform(0,3)))
def crystals(n,box,h=0x3ae8ff,e=5.,seed=0):
    rm=random.Random(seed);m=glow('cry%x'%h,h,e);m2=mat('cryb%x'%h,h,rough=.08,coat=1,emit=1.2)
    for _ in range(n):
        x,y,z=[rm.uniform(*b) for b in box]
        for _ in range(4):q=rm.uniform(.25,.85);o=tubem([(0,0,-.1),(0,0,q*.75),(0,0,q)],[q*.16,q*.19,.004],m if rm.random()<.4 else m2,6);o.location=(x+rm.uniform(-.2,.2),y+rm.uniform(-.2,.2),z);o.rotation_euler=(rm.uniform(-.6,.6),rm.uniform(-.6,.6),0)
def shaft(a,b,w,h=0xffe2a8,al=.07):
    """a sheet of light in dusty air"""
    a,b=V(a),V(b);d=(b-a);s=d.cross(V((0,1,0))).normalized()*w/2;m=bpy.data.materials.get('shf%x'%h)
    if not m:
        m=bpy.data.materials.new('shf%x'%h);m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial');e=N('ShaderNodeEmission');e.inputs[0].default_value=rgb(h);e.inputs[1].default_value=1.;tr=N('ShaderNodeBsdfTransparent');x=N('ShaderNodeMixShader');u=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(u.outputs['UV'],sp.inputs[0]);r=N('ShaderNodeValToRGB');c=r.color_ramp.elements;c[0].color=(0,0,0,1);c[1].color=(0,0,0,1);q=c.new(.5);q.color=(al,)*3+(1,);r.color_ramp.interpolation='EASE';L(sp.outputs[0],r.inputs[0]);f=N('ShaderNodeMath');f.operation='MULTIPLY';L(r.outputs[0],f.inputs[0]);L(sp.outputs[1],f.inputs[1]);L(f.outputs[0],x.inputs[0]);L(tr.outputs[0],x.inputs[1]);L(e.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0])
    o=obj('shaft',[a-s*.7,a+s*.7,b+s*1.5,b-s*1.5],[(0,1,2,3)],m,uv=[(0,1),(1,1),(1,0),(0,0)],smooth=0);o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def hall(skip=()):
    for q in(-1,1):
        for y in range(-8,32,5):area((q*3.4,y+2.5,6.5),(0,y+2.5,0),52,(1,.84,.6) if q<0 else (.68,.64,1),2.)
    fl=tex('hfl','monastery_stone_floor',2.4,0xe8e2f4,mixf=.55,wet=.8,val=1.0);bx((26,60,.4),(0,10,-.2),fl,r=0);bx((2.6,60,.03),(0,10,.012),mat('carp',0x4a1f8a,'knit'),r=.01);[bx((.12,60,.035),(q*1.22,10,.014),mat('gold',0xd8a94a,metal=.9,rough=.3),r=.01) for q in(-1,1)]
    st=tex('hst','white_plaster_02',2.6,0xe6e0f2,mixf=.6);gd=mat('gold',0xd8a94a,metal=.9,rough=.3);dk=mat('hdk',0x2a2140,rough=.4)
    for q in(-1,1):
        for y in range(-8,32,5):
            if y in skip:continue
            bx((.95,.95,9),(q*4.6,y,4.5),st,r=.12);bx((1.35,1.35,.5),(q*4.6,y,.25),st,r=.06);bx((1.15,1.15,.12),(q*4.6,y,.58),gd,r=.03);bx((1.35,1.35,.5),(q*4.6,y,8.6),st,r=.06);bx((1.05,1.05,.14),(q*4.6,y,3.4),gd,r=.03)
            bx((.8,5,12),(q*6.9,y+2.5,6),st,r=.02) if 0 else None
            for (a,b) in((-2.0,1.05),(2.0,1.05)):bx((.6,b*1.0,11),(q*6.7,y+2.5+a,5.5),st,r=.05)
            bx((.12,3,7.4),(q*6.9,y+2.5,5.2),glow('hwin',0xffdfa8 if q<0 else 0xb9c8ff,3.2 if q<0 else 1.1),r=0);[bx((.2,.1,7.4),(q*6.75,y+2.5+k,5.2),dk,r=.01) for k in(-.75,0,.75)];[bx((.2,3,.1),(q*6.75,y+2.5,z),dk,r=.01) for z in(3,5,7)];bx((.6,3.2,1.6),(q*6.7,y+2.5,.8),st,r=.05)
            s=bx((.05,1.1,3.4),(q*4.08,y,6.2),mat('hban',0x5a2aa8,'cloth'),r=.01);bx((.07,.6,.6),(q*4.05,y,6.5),gd,r=.02,rot=(PI/4,0,0));bx((.08,.34,.34),(q*4.03,y,6.5),mat('hban',0x5a2aa8,'cloth'),r=.02,rot=(PI/4,0,0))
    cl=mat('ceil',0x3a2a6a,rough=.7);bx((16,60,.4),(0,10,11.2),cl,r=0);[bx((14,.7,.8),(0,y,10.6),st,r=.05) for y in range(-8,32,5)];[bx((.5,60,.5),(q*2.2,10,10.8),gd,r=.05) for q in(-1,1)];bx((26,1,14),(0,31,7),st);[bx((7-.9*i,1.2,.3),(0,27-.0+i*.8-2,.15+.3*i),fl,r=.03) for i in range(4)];bx((1.8,.5,4.4),(0,28.6,3.2),dk,r=.1);bx((1.6,1.4,.5),(0,28.0,1.9),gd,r=.06);[bx((.3,.4,6.),(q*.95,28.7,3.8),gd,r=.05,tp=(.2,.6)) for q in(-1,1)];o=tubem([(cos(a)*1.9,0,sin(a)*1.9) for a in np.linspace(0,2*PI,33)],.13,glow('ringv',0x9a5cff,4.),8);o.location=(0,30.2,7.6);o=tubem([(cos(a)*2.3,0,sin(a)*2.3) for a in np.linspace(0,2*PI,33)],.07,gd,8);o.location=(0,30.2,7.6)
    for y in range(-6,30,5):shaft((-6.6,y+.0,8.6),(1.5+(y%3),y+.6,.05),2.4)
    animesky(0x2a2150,0x5a4a90,0xb0a0d8,amount=0,strength=.45)
def shot_city(D=3.1):
    city();animesky(0x16204e,0x34408a,0x8a5a9a,0x5a5a94,0x20264e,.75,.8,seed=2.);A=Char('CH01');v=1.55;fl=[area((0,0,0),(0,0,0),150,(.62,.80,1),2.2),area((0,0,0),(0,0,0),210,(1,.62,.36),1.4),area((0,0,0),(0,0,0),120,(.75,.55,1),2.)]
    C=[(Char('BG01'),1.75,-.6,PI,1.05,.3,0),(Char('BG08'),-1.75,1.6,.0,.62,.1,0x7a4ab0),(Char('BG02'),-1.65,-4.2,PI,1.45,.7,0xff7a8a),(Char('BG03'),1.9,6.2,0,1.35,.9,0x3a6ac0)]
    for c in C:
        if c[6]:held(c[0],umbrella(c[6]))
    rn=Rain(0,-1,6,8,950);[area((q*5,y,6),(q*8,y,3),260,c,2.5) for q,y,c in((-1,4,(.3,.9,1)),(1,6,(1,.35,.45)),(-1,14,(1,.6,.3)),(1,17,(1,.5,.2)),(-1,24,(.6,.5,1)),(1,27,(.4,.6,1)))]
    def tick(t,dt):
        p=locomote(A,v*t+.4,0,(0,3.2,0));y=p['root'][1];p['face']=mx(ex('neutral'),ex('determined'),ss(1.6,2.5,t)*.5);p['head']=add3(p['head'],(.05-.10*ss(1.2,2.,t),K(t,(.3,0),(.9,.34),(1.7,.30),(2.3,0)),0));p['face']['lx']=K(t,(.2,0),(.6,.5),(1.7,.4),(2.2,0));A.pose(p,dt)
        for i,(c,x,y0,yw,s,ph,u) in enumerate(C):
            q=locomote(c,s*t+ph,yw,(x,y0+(s*0),0));q['face']=ex(('neutral','neutral','happy','neutral')[i],.5)
            if u:q['armR']=(.12,.06,.1,1.42);q['wrR']=(.0,0,0);q['curlR']=.95
            if i==0:q['armL']=(1.25,.2,.1,1.35);q['head']=add3(q['head'],(.22,0,0))
            c.pose(q,dt)
        rn.tick(t);cy=y-4.3+.35*t/D;fl[0].location=(-2.6,y-2.6,3.6);fl[1].location=(2.4,y-1.6,3.9);fl[2].location=(.6,y+3.0,4.2)
        for l in fl:l.rotation_euler=(V((0,y,2.2))-l.location).to_track_quat('-Z','Y').to_euler()
        return (.55-.35*t/D,cy,1.25),(0,y,2.05+.05*t),33,2.2
    return D,[A]+[c[0] for c in C],tick
def shot_phone(D=3.1):
    city();animesky(0x16204e,0x34408a,0x8a5a9a,0x5a5a94,0x20264e,.75,.8,seed=2.);A=Char('CH01');held(A,phone()).rotation_euler=(0,0,0);A.J['wrR'].children[-1].location=(.10,-.02,-.27);area((-2.2,-2.2,3.6),(0,0,2.5),105,(.62,.80,1),1.6);area((2.4,-.4,3.6),(0,0,2.5),150,(1,.60,.34),1.2);area((.3,2.4,4),(0,0,2.6),130,(.8,.6,1),1.4);rn=Rain(0,1.2,5,4,700);lip=Lips(4,.35);B=Char('BG08');held(B,umbrella(0x7a4ab0))
    def tick(t,dt):
        p=idle(A,t);sad=ss(2.55,2.95,t);p.update(root=(0,0,0),yaw=.28,**feet(A,0,0,.28));p['ikR']=(lc(A,'head',(-.63,-.30,.10)) if 'head' in A.JM else rf(A,p,(-.6,-.1,2.6)),(-.6,.2,-1),1.);p['wrR']=(.0,0,.3);p['curlR']=.55
        p['armL']=(.55+.12*sin(t*2.6),.12,.4,1.35+.18*sin(t*3.1+1));p['curlL']=.30+.2*sin(t*2.1);p['head']=add3(p['head'],(K(t,(.2,.02),(.55,-.10),(1.1,.02),(1.7,-.08),(2.5,-.02),(3.0,.20)),K(t,(0,-.05),(1.0,-.22),(2.2,-.10),(2.9,-.24)),K(t,(0,.02),(.7,.10),(1.5,-.04),(2.4,.08))));p['shrug']=K(t,(.2,0),(.6,.7),(1.4,.2),(2.4,.3),(2.95,-.4))
        f=mx(ex('happy',.95),ex('sad',.55),sad);f['open']=0.;f['blush']=.35;f['lx']=K(t,(0,.3),(1.,-.2),(2.4,.1),(2.9,-.3));f['ly']=K(t,(2.5,0),(2.95,.5));p['face']=lip.on(f,t);A.pose(p,dt)
        q=locomote(B,.62*t+.2,0,(-2.0,3.6,0));q['armR']=(.12,.06,.1,1.42);q['curlR']=.95;q['face']=ex('neutral');B.pose(q,dt);rn.tick(t);u=t/D
        return (.30-.35*u,-3.9+.5*u,2.34+.04*sin(t)),(-.05,0,2.36-.02*u),50,1.6
    return D,[A,B],tick
def shot_cave(D=4.0):
    fl=tex('cvf','mossy_rock',2.,0x3a4a68,mixf=.7,wet=.8,puddle=.8,val=.7);bx((30,30,.3),(0,6,-.15),fl,r=0);rocks(60,((-9,-2.8),(-1,14),(0,4.5)),(1.,2.6),1,tint=0x3a4664);rocks(60,((2.8,9),(-1,14),(0,4.5)),(1.,2.6),2,tint=0x3a4664);rocks(40,((-7,7),(10,16),(0,7)),(1.4,3.4),3,tint=0x303c5a);bx((1.7,1.2,.62),(0,.42,.30),tex('rksit','mossy_rock',1.6,0x4a5878,wet=.3),r=.12,rot=(0,.03,.1))
    crystals(7,((-3.6,-2.0),(1.5,6),(0,.4)),seed=4);crystals(6,((2.1,3.8),(1.5,7),(0,.4)),seed=5);crystals(5,((-2,2),(8,9.5),(0,2.)),0x9a6cff,4.,seed=6);animesky(0x060a18,0x0c1830,0x122040,amount=0,strength=.6);area((-2.8,-1.6,2.6),(0,0,2),95,(.35,.85,1),1.5);area((2.6,1.2,3.4),(0,0,2),190,(.55,.62,1),1.2);area((-1.6,2.2,3.6),(0,0,2.1),230,(.3,.9,1),1.);area((1.8,-2.6,2.0),(0,0,1.9),40,(1,.66,.42),1.2);mo=motes(60,((-2.6,2.6),(-1.2,4),(.2,3.6)),0x7af0ff,5.);A=Char('CH02');lip=Lips(18,.75)
    def tick(t,dt):
        sob=.05*sin(t*7)*math.exp(-abs((t%1.9)-.35)*5);p=dict(root=(0,0,0),yaw=0.,hip=(0,.28,-.60),hipr=(.10,0,0),spine=(.34-.10*ss(2.2,3.1,t)+sob*.6,.03,.05),shrug=.5*sob*8+K(t,(2.0,.2),(2.7,.7),(3.4,.1)),br=sin(t*3.0),kneeL=.35,kneeR=.35);w=.24*A.S;p['footL']=(V((w+.05,-.40,0)),.22,0.);p['footR']=(V((-w-.05,-.34,0)),-.22,0.)
        p['armL']=(.55,.10,.5,1.05);p['armR']=(.60,.10,.5,1.10);p['ikL']=(V((.10,-.52,1.02+.02*sin(t*3))),(.9,.2,-.5),1.);p['ikR']=(V((-.08,-.60,1.0+.02*sin(t*3))),(-.9,.2,-.5),1.);p['wrL']=(.5,0,.6);p['wrR']=(.5,0,.6);p['curlL']=.7;p['curlR']=.8
        up=ss(1.9,2.9,t);p['head']=(.16-.28*up+sob,.06+.10*sin(t*.8),.05-.05*up);f=mx(ex('sad'),ex('crying',.85),ss(.4,2.0,t));f['open']=.0;f['ly']=.55-.75*up;f['lx']=.12*sin(t*1.3);f['tear']=ss(.8,2.2,t);p['face']=lip.on(f,t,.7);A.pose(p,dt);mo(t);u=t/D
        return (.95-.55*u,-3.7+.75*u,1.62+.06*u),(0,-.05,1.86+.10*u),47,1.5
    return D,[A],tick
def townlight(az=-2.25,el=.80,e=4.4):animesky(0x2f7fe0,0x7fc0f5,0xe8f4ff,strength=1.0,seed=3);sun(az,el,e,(1,.92,.78))
def shot_mila(D=2.7):
    townlight(-.6,1.05,3.6);area((-1.5,-3.4,.9),(0,0,2.),130,(1,.94,.86),2.);A=Char('CH09');lip=Lips(19,.15);tree(3.6,4.5,1.7,0x6ab84a,3);tree(-4.4,6.,2.0,0x5aa84a,5);[bx((.7,.05,.7),(q*2.2,3.0,3.8),mat('ban',c,'linen'),r=.01,rot=(0,PI/4,0)) for q,c in((-1,0xff7a3a),(1,0x3ab0a0))];h=house(1);h.location=(-3.9,9,0);h.rotation_euler=(0,0,.4);mo=motes(26,((-1.5,1.5),(-2,1),(1,3.8)),0xffe8a8,4.)
    def tick(t,dt):
        a=ss(1.0,1.5,t)*(1-ss(1.9,2.3,t));p=idle(A,t);p.update(root=(0,0,0),yaw=0.,**feet(A,0,0,0,.05));p['hip']=(0,.16,-.07-.03*sin(t*5)*a);p['hipr']=(.18,0,0);p['spine']=(K(t,(-.4,.20),(.35,.62),(1.5,.70),(2.1,.42)),.04*sin(t*3),.05);sh=.10*sin(t*15)*ss(.0,.2,t)*(1-ss(.9,1.2,t));p['ikL']=(rf(A,p,(.42,-1.05,1.40+sh)),(.8,.3,-.6),1-ss(1.3,1.8,t));p['ikR']=(rf(A,p,(-.42,-1.05,1.40-sh)),(-.8,.3,-.6),1-ss(1.4,1.9,t));p['armL']=(.35,.55,.4,1.7);p['armR']=(.35,.55,.4,1.7);p['curlL']=p['curlR']=.25
        p['head']=(-.38+.10*sin(t*4)*(t<1.6),.05*sin(t*2.6),K(t,(0,.06),(.8,-.10),(1.6,.12),(2.4,.04)));f=mx(ex('fear',.45),ex('happy',1.),ss(1.55,2.15,t));f['open']=.0 if t<1.6 else f['open'];f['sweat']=.0;f['ly']=.15;p['face']=lip.on(f,t,1.);A.pose(p,dt);mo(t)
        return (.10+.05*sin(t*1.3),-2.75,1.22+.03*sin(t*1.7)),(0,-.45,2.32),31,2.4
    return D,[A],tick
def crowd():return [Char(i) for i in('CH09','BG07','BG02','BG01','BG06','BG09')]
def shot_iris(D=3.4):
    town();townlight();I=Char('CH07');v=1.45;s1=stall(0xd84a3a,0xfff4e0);s1.location=(-3.0,3.6,0);s1.rotation_euler=(0,0,.9);s2=stall(0x3a8a9a,0xfff4e0,1);s2.location=(3.1,5.4,0);s2.rotation_euler=(0,0,-1.0);C=crowd();fl=area((0,0,0),(0,0,0),110,(1,.95,.88),2.4);mo=motes(30,((-3,3),(-4,5),(.5,4)),0xffe8a8,4.);pos=[(-2.35,4.35,.55),(2.4,6.1,-.7),(-1.5,7.5,0),(1.7,-3.4,PI),(-2.0,-4.2,PI),(2.2,1.6,-.95)]
    def tick(t,dt):
        p=locomote(I,v*t+.3,0,(0,3.4,0));y=p['root'][1];p['face']=mx(ex('neutral'),ex('suspicious',.5),ss(1.4,2.2,t));p['head']=add3(p['head'],(-.04,K(t,(.5,0),(1.1,.42),(1.9,.38),(2.5,-.05)),K(t,(.5,0),(1.1,.05),(2.4,0))));p['face']['lx']=K(t,(.3,0),(.7,.7),(1.8,.5),(2.2,-.2));p['wag']=.55;p['armL'],p['armR']=[(a[0],a[1]+.05,a[2],a[3]) for a in(p['armL'],p['armR'])];I.pose(p,dt)
        for i,(c,(x,y0,yw)) in enumerate(zip(C,pos)):
            if i in(2,3,4):q=locomote(c,(1.25,1.1,1.0)[i-2]*t+.4*i,yw,(x,y0,0));q['face']=ex(('happy','neutral','neutral')[i-2],.7)
            else:
                q=idle(c,t+i,1.3);q.update(root=(x,y0,0),yaw=yw,**feet(c,x,y0,yw));q['face']=ex('happy',.9);w=.5+.5*sin(t*6+i)
                if i==0:q['armR']=(2.5+.1*sin(t*8),.35,.1,.45+.35*w);q['curlR']=.05;q['face']['open']=.45*(sin(t*9)>.1)
                if i==1:q['armL']=(.75,.05,.75,1.5+.15*sin(t*7));q['armR']=(.75,.05,.75,1.5-.15*sin(t*7));q['wrL']=q['wrR']=(0,0,.4);q['spine']=(.18,.03*sin(t*3),0)
                if i==5:q['armL']=(1.0,.5,.7,1.4+.1*sin(t*11));q['armR']=(.85,.12,.9,1.3+.35*sin(t*11));q['spine']=(.05,.09*sin(t*5.5),.08*sin(t*2.7));q['head']=(-.05+.08*sin(t*5.5),0,.12*sin(t*2.7))
            c.pose(q,dt)
        fl.location=(1.8,y-3.4,3.2);fl.rotation_euler=(V((0,y,2.2))-fl.location).to_track_quat('-Z','Y').to_euler();mo(t);u=t/D
        return (-.75+.65*u,y-4.5+.75*u,1.55+.25*u),(.04,y,2.0+.12*u),35,2.8
    return D,[I]+C,tick
def pair(offer=1):
    town();townlight();R_=Char('CH02');I=Char('CH07');s1=stall(0xd84a3a,0xfff4e0);s1.location=(-3.2,4.2,0);s1.rotation_euler=(0,0,.7);C=[Char('BG02'),Char('BG03'),Char('CH09')];fl=area((0,-4.5,3.4),(0,0,2.2),150,(1,.95,.88),2.6);return R_,I,C,fl
def shot_offer(D=4.6):
    R_,I,C,fl=pair();b=bread(1);bread_l=[b];ry,iy=PI/2-.42,-PI/2+.42;rx,ix=-.86,.86;mo=motes(24,((-2,2),(-2,3),(.5,3.8)),0xffe8a8,4.)
    def tick(t,dt):
        T_=2.75
        p=idle(R_,t);rt=(rx+K(t,(.2,-.18),(.9,0)),0,0);p.update(root=(rx,0,0),yaw=ry,**feet(R_,rx,0,ry));p['hip']=add3(p['hip'],(0,K(t,(.2,.05),(1.0,-.05)),0));reach=K(t,(.15,0),(.35,-.06),(1.0,1.),(3.0,1.),(3.6,0));mid=V((-.05,-.42,1.78));p['armR']=(.15,.12,.2,.5);p['ikR']=(mid+V((-.19,-.05,.0+.012*sin(t*3))),(-.5,.6,-1),clamp(reach));p['wrR']=(0,0,-1.1*clamp(reach));p['curlR']=.55-.3*ss(2.8,3.0,t);p['spine']=(.05+.10*clamp(reach),0,-.10*clamp(reach));p['head']=(K(t,(.3,.05),(1.,.0),(3.4,-.03)),K(t,(.2,-.1),(.8,.08),(3.8,.02)),K(t,(1.0,0),(1.7,.13),(3.0,.08),(3.8,-.04)));p['armL']=K(t,(3.2,(.05,.12,.15,.3)),(3.95,(2.35,.55,.2,1.75)));f=mx(ex('neutral'),ex('happy',.75),ss(.7,1.3,t));f['open']=0;f=mx(f,ex('laughing',.6),ss(3.5,3.9,t));p['face']=f;R_.pose(p,dt)
        q=idle(I,t);q.update(root=(ix,0,0),yaw=iy,**feet(I,ix,0,iy));cr=1-ss(1.9,2.35,t);tk=K(t,(1.95,0),(2.3,.55),(2.5,.45),(T_,1.),(3.05,1.),(3.7,.0));ch=I.JM.get('chest')
        q['armL']=(.72,.02,1.05,1.95) if cr>.5 else (.35,.10,.4,1.0);q['armR']=(.60,.02,1.05,2.05) if cr>.5 else (.2,.10,.2,.5);q['wrL']=(0,0,.9*tk);hold=ss(3.05,3.7,t)
        tg=mid+V((.18,.03,.03));
        if ch:q['ikL']=(tg.lerp(ch@V((.16,-.50,-.42)),hold),(.6,.5,-1),max(clamp(tk),hold))
        q['curlL']=K(t,(1.9,.6),(2.3,.15),(T_,.15),(T_+.15,.62));q['curlR']=.6;q['spine']=(K(t,(0,-.05),(1.9,-.05),(2.6,.10),(3.6,.06)),0,K(t,(1.9,0),(2.6,.12),(3.6,0)));q['head']=(K(t,(.0,-.10),(.7,-.13),(1.3,.22),(1.9,.04),(2.4,.24),(3.2,.20),(3.9,.12)),K(t,(.3,-.02),(.8,.20),(1.3,.02),(1.75,.03),(3.3,.0),(3.9,.50)),K(t,(.9,0),(1.4,-.09),(2.4,.04)));q['shrug']=K(t,(1.7,0),(2.1,.5),(2.8,.0))
        f=mx(ex('suspicious'),ex('confused',.7),ss(1.2,1.6,t));f=mx(f,ex('embarrassed',.9),ss(2.5,3.4,t));f['open']=min(f.get('open',0),.12);f['ly']=K(t,(.6,0),(1.2,.75),(1.55,.7),(1.8,-.1),(2.2,.6),(3.3,.5),(3.9,.1));f['lx']=K(t,(.2,-.2),(1.2,-.1),(3.3,0),(3.8,.75));q['face']=f;q['wag']=K(t,(2.4,.25),(3.2,1.3));I.pose(q,dt)
        # the bread changes hands at T_
        hr=R_.JM['wrR']@V((.10,0,-.21));hl=I.JM['wrL']@V((-.10,0,-.21));w=ss(T_-.02,T_+.10,t);b.location=hr.lerp(hl,w)+V((0,0,.03));b.rotation_euler=(.1,0,.2+.3*w)
        for i,(c,x,y0,yw,s) in enumerate(((C[0],-1.6,9.0,.05,1.2),(C[1],-2.4,9.4,.05,1.2))):r=locomote(c,s*t+i*.5,yw,(x,y0,0));r['face']=ex('happy',.8);r['head']=add3(r['head'],(0,.4*(1-2*i),0));c.pose(r,dt)
        r=idle(C[2],t);r.update(root=(-2.6,5.1,0),yaw=.5,**feet(C[2],-2.6,5.1,.5));r['armL']=(.2,.6,.5,1.75);r['armR']=(.2,.6,.5,1.75);r['face']=ex('happy');r['head']=(0,-.25,.1);C[2].pose(r,dt);mo(t);u=t/D
        return (K(t,(0,-.35),(D,.35)),-6.3+.75*ss(0,D,t),1.95),(-.02,0,2.0),40,3.2
    return D,[R_,I]+C,tick
def shot_iriscu(D=2.6):
    town();townlight();I=Char('CH07');b=bread(1);R_=Char('CH02');area((1.6,-3.2,3.0),(0,0,2.4),75,(1,.95,.9),1.8);mo=motes(20,((-1.5,1.5),(-1.5,2),(1,3.8)),0xffe8a8,4.);iy=-.35
    def tick(t,dt):
        p=idle(I,t);p.update(root=(0,0,0),yaw=iy,**feet(I,0,0,iy));up=K(t,(.1,0),(.7,1.),(1.05,1.),(1.6,.25));hd=I.JM.get('head')
        if hd:mo_=hd@V((.02,-.66,.17));lo=I.JM['chest']@V((.10,-.50,-.40));tg=lo.lerp(mo_,clamp(up));p['ikL']=(tg+V((.14,0,-.10)),(.7,.3,-1),1.);p['ikR']=(tg+V((-.14,.0,-.10)),(-.7,.3,-1),1.)
        p['wrL']=(-.25,.0,1.1);p['wrR']=(-.25,.0,1.1);p['curlL']=p['curlR']=.42;chew=ss(.8,.95,t)*(1-ss(1.5,1.7,t));f=mx(ex('suspicious',.6),ex('neutral'),ss(.3,.6,t));f=mx(f,ex('shock',.35),ss(.95,1.1,t)*(1-ss(1.35,1.55,t)));f=mx(f,ex('happy',.5),ss(1.55,2.0,t));f['open']=.55*ss(.45,.68,t)*(1-ss(.72,.84,t))+.10*chew*(.5+.5*sin(t*17));f['blush']=ss(1.4,2.0,t)*.9;f['tear']=0;f['ly']=K(t,(0,.65),(.7,.4),(1.05,-.1),(1.7,.3),(2.2,.0));f['lx']=K(t,(1.6,0),(2.1,.55));p['face']=f;p['head']=(K(t,(0,.22),(.65,.16),(1.05,-.03),(1.8,.10)),K(t,(0,.05),(1.6,.05),(2.2,-.18)),K(t,(1.4,0),(2.0,.10)));p['wag']=.4+ss(1.5,2,t);I.pose(p,dt)
        hl=I.JM['wrL']@V((-.10,0,-.19));hr=I.JM['wrR']@V((.10,0,-.19));b.location=(hl+hr)/2+V((0,-.02,.04));b.rotation_euler=(.25,0,iy+PI/2);b.scale=(.95,1,1);q=idle(R_,t);q.update(root=(-1.7,2.6,0),yaw=.6,**feet(R_,-1.7,2.6,.6));q['face']=ex('happy',.9);R_.pose(q,dt);mo(t);u=t/D
        return (.55-.35*u,-3.9+.45*u,2.25),(.0,-.05,2.30),50,1.6
    return D,[I,R_],tick
def shot_alden(D=3.6):
    hall();A=Char('CH08');held(A,sword('ald'));v=1.75;fl=[area((0,0,0),(0,0,0),260,(1,.84,.60),2.6),area((0,0,0),(0,0,0),120,(.62,.55,1),2.4)];mo=motes(70,((-3.5,3.5),(-4,8),(.2,6)),0xffe2a0,5.);G=[Char('BG04'),Char('CH12')]
    def tick(t,dt):
        p=locomote(A,v*t+.2,0,(0,6.4,0));y=p['root'][1];p['armR']=(p['armR'][0]*.5-.10,.20,.3,.30);p['curlR']=.95;p['wrR']=(-.95,0,0);p['face']=mx(ex('neutral'),ex('happy',.5),ss(1.6,2.6,t));p['face']['open']=0;p['face']['smirk']=0;p['head']=add3(p['head'],(-.04,0,K(t,(2.0,0),(3.0,.12))));A.pose(p,dt);A.wind=np.array((1.2*sin(t*1.3),2.2,0.))
        for i,c in enumerate(G):
            x=(-2.9,2.9)[i];q=idle(c,t+i);yw=(PI/2-.5,-PI/2+.5)[i];yw=(PI/2,-PI/2)[i]*.8;q.update(root=(x,1.6,0),yaw=yw,**feet(c,x,1.6,yw));dn=K(t,(1.0,0),(1.9,1.));q['spine']=(.05+.45*dn,0,0);q['head']=(.05+.30*dn,0,0);q['armR']=(.5*dn,.1,1.0,1.7*dn+.2);q['face']=ex('neutral');c.pose(q,dt)
        fl[0].location=(-3.2,y-3.,4.4);fl[1].location=(3.0,y+2.4,4.4)
        for l in fl:l.rotation_euler=(V((0,y,2.0))-l.location).to_track_quat('-Z','Y').to_euler()
        mo(t);u=t/D;return (.95-.55*u,y-4.7+.95*u,.62+.45*u),(0,y,2.0+.15*u),30,3.2
    return D,[A]+G,tick
def shot_aldencu(D=3.5):
    hall();A=Char('CH08');area((-2.4,-2.2,3.8),(0,0,2.6),95,(1,.86,.62),1.6);ky=area((2.4,-1.,2.6),(0,0,2.6),60,(.6,.5,1),1.4);area((0,2.4,4),(0,0,2.7),130,(.85,.75,1),1.4);lip=Lips(15,.3);mo=motes(40,((-1.6,1.6),(-1.5,3),(1,4)),0xffe2a0,5.)
    def tick(t,dt):
        c=ss(1.75,2.25,t);p=idle(A,t,.6);p.update(root=(0,0,0),yaw=.12,**feet(A,0,0,.12));p['head']=(K(t,(0,-.03),(1.5,.02),(2.2,.13),(3.1,.10)),K(t,(0,-.14),(1.4,.02),(3,.0)),K(t,(.2,0),(.9,.13),(1.7,.13),(2.3,.0)));p['armR']=(1.05,.18,.35,.9+.05*sin(t*2));p['curlR']=.15+.5*c;p['wrR']=(-.3,0,.4);f=mx(ex('happy',.50),ex('angry',.32),c);f['open']=0;f['smile']=lerp(.75,-.05,c);f['blush']=0;f['glow']=.9*c;f['pupil']=lerp(1.,.55,c);f['noblink']=1 if t>1.6 else 0;f['squint']=.30*c;f['lx']=0;f['ly']=0;p['face']=lip.on(f,t,.72-.27*c);A.pose(p,dt);ky.data.energy=60+150*c;mo(t);u=t/D
        return (.22-.18*u,-3.5+K(t,(0,0),(1.7,.35),(3.5,1.15)),2.60+.02*u),(0.0,0,2.78),52,1.4
    return D,[A],tick
def fightset():hall((-3,-8));area((-4,-5,5),(0,0,1.8),560,(1,.86,.64),3.2);area((4,3,5),(0,0,1.8),420,(.62,.55,1),2.4);return motes(60,((-4,4),(-3,6),(.2,5)),0xffe2a0,5.)
class Sparks:
    def __init__(s,n=46,h=0xffb040,seed=1):r=random.Random(seed);m=glow('spk%x'%h,h,18.);s.L=[(boxm((1,1,1),m,0),V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.2,1.2)))*r.uniform(2.,7.),r.uniform(.2,.6)) for _ in range(n)]
    def tick(s,t,c):
        for o,v,l in s.L:
            q=t/l;o.hide_render=not 0<=q<1
            if not o.hide_render:o.location=V(c)+v*t+V((0,0,-5*t*t));w=v+V((0,0,-10*t));o.rotation_euler=w.to_track_quat('Z','Y').to_euler();k=(1-q);o.scale=(.014*k,.014*k,.05+.035*w.length*k)
class Arc:
    """light left by a blade: a ribbon between where the blade was and is"""
    def __init__(s,h,e=6.,n=5):
        s.n=n;s.H=[];m=bpy.data.materials.new('arc');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial');em=N('ShaderNodeEmission');em.inputs[0].default_value=rgb(h);em.inputs[1].default_value=e;tr=N('ShaderNodeBsdfTransparent');x=N('ShaderNodeMixShader');u=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(u.outputs['UV'],sp.inputs[0]);f=N('ShaderNodeMath');f.operation='MULTIPLY';L(sp.outputs[0],f.inputs[0]);L(sp.outputs[1],f.inputs[1]);L(f.outputs[0],x.inputs[0]);L(tr.outputs[0],x.inputs[1]);L(em.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0]);k=n*3+1;s.k=k;uv=[(q,(i/(k-1))**1.5) for i in range(k) for q in(0,.34)];s.o=obj('arc',[(0,0,-9)]*(2*k),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(k-1)],m,uv=uv,smooth=0);s.o.visible_shadow=False
    def tick(s,sw,L0,L1,on):
        mw=sw;s.H.append((mw@V((0,0,L0)),mw@V((0,0,L1))));s.H=s.H[-s.n-1:] if on else s.H[-1:];h=[s.H[0]]*(s.n+1-len(s.H))+s.H;P=[]
        for i in range(s.k):
            a=i/3;j=min(int(a),s.n-1);f=a-j;g=lambda k:h[max(0,min(s.n,k))]
            for q in(0,1):p0,p1,p2,p3=[g(j+d)[q] for d in(-1,0,1,2)];P.append(p1*(1)+(p2-p0)*.5*f+(p0*2-p1*5+p2*4-p3)*.5*f*f+(p1*3-p0-p2*3+p3)*.5*f**3)
        s.o.data.vertices.foreach_set('co',np.array(P,'f4').ravel());s.o.data.update();s.o.hide_render=not on
def swm(ch,o):return ch.JM['wrR']@T(*o.location)@o.rotation_euler.to_matrix().to_4x4()
def guard(ch,x,yw,t,low=0):
    f=feet(ch,x,0,yw,.05,.30);p=idle(ch,t,.5);p.update(root=(x,0,0),yaw=yw,**f);p['hip']=(0,.0,-.12-.16*low);p['spine']=(.12+.16*low,0,.25);p['armR']=(.55,.25,.3,1.35);p['curlR']=1.;p['curlL']=.7;return p
def shot_run(D=1.7):
    mo=fightset();A=Char('CH02');sw=held(A,sword());v=5.2;fl=area((0,0,0),(0,0,0),420,(1,.84,.62),2.4)
    def tick(t,dt):
        p=locomote(A,v*t,PI/2,(-5.2,0,0),1.);x=p['root'][0];p['armR']=(-.75+.12*sin(t*20),.42,.3,.35);p['curlR']=1.;p['wrR']=(-.35,0,0);p['face']=ex('angry',.75);p['face']['open']=.0+.45*ss(.9,1.2,t);p['head']=add3(p['head'],(-.10,-.30,0));A.wind=np.array((-3.,0,0));A.pose(p,dt);mo(t);fl.location=(x+1.5,-4,3.4);fl.rotation_euler=(V((x,0,2))-fl.location).to_track_quat('-Z','Y').to_euler();u=t/D
        return (x+1.9-.9*u,-4.6+.4*u,1.05),(x+.15,0,1.85),33,4.
    return D,[A],tick
def shot_ready(D=2.3):
    mo=fightset();A=Char('CH02');B=Char('CH08');sa=held(A,sword());sb=held(B,sword('ald'));ya,yb=PI/2-.45,-PI/2+.45;xa,xb=-1.30,1.15
    def tick(t,dt):
        w=ss(1.25,1.9,t);p=guard(A,xa,ya,t,.5*ss(.7,1.2,t)+.6*w);pull=K(t,(.05,0),(.45,1.),(.85,1.),(1.15,0));hd=A.JM.get('head')
        if hd:p['ikL']=(hd@V((.13,-.62,-.06+.10*pull)),(.8,.2,-1),clamp(pull))
        p['armL']=(.5,.35,.3,1.1);p['armR']=tuple(lerp(a,b,w) for a,b in zip((.45,.25,.3,1.25),(-.55,.55,.2,1.15)));p['wrR']=(-.2*w,0,0);p['spine']=add3(p['spine'],(.10*w,0,-.55*w));p['head']=(-.10-.08*w,.25+.30*w,.0);p['face']=mx(ex('determined'),ex('angry',.8),w);A.pose(p,dt)
        q=idle(B,t,.7);q.update(root=(xb,0,0),yaw=yb,**feet(B,xb,0,yb));q['armR']=K(t,(1.2,(.05,.22,.2,.25)),(1.9,(.35,.20,.3,.85)));q['wrR']=(K(t,(1.2,-.9),(1.9,-.1)),0,0);q['curlR']=1.;q['head']=(-.04,.28,K(t,(.5,0),(1.2,.17)));q['face']=ex('happy',.45);q['face']['open']=0;q['armL']=(-.1,.22,.6,1.0);B.pose(q,dt);mo(t);A.wind=np.array((-1.5,0,0));u=t/D
        return (2.9-.5*u,-5.9+.6*u,1.0+.1*w),(-.02,0,1.80),35,4.
    return D,[A,B],tick
IMP=.72
def shot_clash(D=1.55):
    mo=fightset();A=Char('CH02');B=Char('CH08');sa=held(A,sword());sb=held(B,sword('ald'));sp=Sparks();sp2=Sparks(26,0xb080ff,2);arc=Arc(0xffa040,5.);yb=-PI/2+.30;xb=1.42;fsh=point((0,-.4,2.6),0,(1,.75,.45),.3);ya=PI/2-.25;S0=.36;x0=-3.4;vv=5.4
    s_=lambda t:vv*t;sE=s_(S0);pE=locomote(A,sE,ya,(x0,.35,0),1.);xe=pE['root'][0];xl=-.72;tl=feet(A,xl,0.,ya,.06,.42)
    def tick(t,dt):
        # hit-stop: time nearly freezes for a few frames at contact
        T_=t if t<IMP else IMP+max(0,t-IMP-.17)+min(t-IMP,.17)*.12
        if T_<S0:p=locomote(A,s_(T_),ya,(x0,.35,0),1.);p['armR']=(-.6+1.0*T_,.45,.2,1.1);p['wrR']=(-.2,0,0)
        else:
            k=ss(S0,IMP-.02,T_);p=dict(yaw=ya,root=(lerp(xe,xl,1-(1-k)**1.6),lerp(pE['root'][1],0,k),0));p['footL']=step(pE['footL'],tl['footL'],T_,S0,S0+.16,.20);p['footR']=step(pE['footR'],tl['footR'],T_,S0+.12,IMP-.04,.16);p['hip']=(0,-.06,lerp(-.16,-.24,k)+.10*sin(PI*k))
            wd=K(T_,(S0,0),(S0+.17,1.),(IMP,2.),(IMP+.35,2.0),(IMP+.7,2.0));a0,a1,a2=(-.6+1.*S0,.45,.2,1.1),(2.7,.55,.0,.45),(1.95,.10,.25,.10);q=tuple(lerp(x,y,wd) for x,y in zip(a0,a1)) if wd<1 else tuple(lerp(x,y,wd-1) for x,y in zip(a1,a2));p['armR']=q;p['wrR']=(lerp(-1.8,-.02,clamp(wd-1)) if wd>1 else -1.8*clamp(wd*2.2),0,0);p['spine']=(lerp(-.16,.34,clamp(wd-1)) if wd>1 else lerp(.2,-.16,wd),0,lerp(-.45,.35,clamp(wd/2)));p['head']=(-.30,-.30,0);p['armL']=(-.5+.4*k,.5,.2,.8)
        p['curlR']=1.;p['face']=mx(ex('angry'),ex('shock',.5),ss(IMP+.18,IMP+.5,t));p['face']['open']=.75*(1-ss(IMP+.2,IMP+.5,t));A.wind=np.array((-2.,0,0));A.pose(p,dt)
        g=K(T_,(IMP-.34,0),(IMP-.05,1.));imp=math.exp(-max(0,T_-IMP)*7)*(T_>=IMP);q=idle(B,t,.5);q.update(root=(xb,0,0),yaw=yb,**feet(B,xb,0,yb,.04,-.22));q['armR']=tuple(lerp(a,b,g) for a,b in zip((.35,.20,.3,.85),(1.12-.16*imp,.12,.60,1.05+.25*imp)));q['wrR']=(lerp(-.1,.10,g),0,lerp(0,.95,g));q['curlR']=1.;q['spine']=(-.04-.12*imp,0,.18*g);q['hip']=(0,.04*imp,-.05*g-.05*imp);q['armL']=(-.15,.25,.7,1.1);q['head']=(.02,.26,.10*(1-g));q['face']=ex('happy',.4);q['face'].update(open=0,noblink=1);B.pose(q,dt)
        M1=swm(A,sa);c=M1@V((0,0,.95));M2=swm(B,sb);c=c.lerp(M2@V((0,0,.9)),.5);tick.c=c if T_<=IMP or not hasattr(tick,'c') else tick.c;ti=T_-IMP;sp.tick(ti if ti>0 else -1,tick.c);sp2.tick(ti-.02 if ti>.02 else -1,tick.c);arc.tick(M1,.75,1.35,S0+.21<T_<IMP+.015);fsh.location=V(tick.c)+V((0,-.3,.1));fsh.data.energy=900*math.exp(-max(0,t-IMP)*9)*(t>=IMP);mo(t);k=math.exp(-max(0,t-IMP)*6)*(t>=IMP)*.07;u=t/D
        return (.9+.9*ss(0,D,t)+k*sin(t*97),-5.9+1.0*ss(.2,IMP,t)+k*sin(t*71),1.35+k*sin(t*113)),(lerp(-1.7,.05,ss(0,IMP,t)),0,1.95),32,4.
    return D,[A,B],tick
def shot_after(D=3.0):
    mo=fightset();A=Char('CH02');B=Char('CH08');sa=held(A,sword());sb=held(B,sword('ald'));ya=PI/2-.55;yb=-PI/2+.55;xb=1.05;m=glow('dst',0xcfc2e6,.25);rm=random.Random(3);D_=[(boxm((1,1,1),mat('dust',0xd8d0ea,alpha=.22),.3),rm.uniform(0,.55),rm.uniform(-.25,.25),rm.uniform(.12,.3)) for _ in range(26)];X=lambda t:lerp(-.70,-1.85,1-(1-clamp(t/.85))**2.6)
    def tick(t,dt):
        x=X(t);kn=ss(.9,1.45,t);rs=ss(2.2,2.9,t)*.35;f=feet(A,x,0,ya,.10,.36);p=idle(A,t,.6);p.update(root=(x,0,0),yaw=ya,**f);bk=V(f['footR'][0])-V((sin(ya),-cos(ya),0))*.22*kn;p['footR']=(bk,f['footR'][1],.95*kn);p['hip']=(0,.10*kn,lerp(-.24,-.60,kn)+rs*.25);p['hipr']=(.12,0,0);p['kneeR']=-.05;h=sin(t*6.5)*ss(1.,1.5,t);p['spine']=(lerp(.42,.30,kn)+.05*h,0,.12);p['shrug']=.7*h+.3;p['br']=h;p['armR']=K(t,(.0,(.9,.45,.2,.5)),(.9,(.35,.55,.2,.7)),(1.4,(.55,.42,.2,.55)));p['wrR']=(K(t,(0,-1.15),(1.4,-1.35)),0,0);p['curlR']=1.;p['armL']=(.75,.2,.4,.9);p['head']=(K(t,(0,.05),(1.1,.36),(1.9,.30),(2.5,-.20)),.30,0);fc=mx(ex('shock',.6),ex('angry',.55),ss(.5,1.,t));fc=mx(fc,ex('determined'),ss(2.1,2.6,t));fc['open']=.30+.22*h if t<2.3 else .12;fc['sweat']=1.;p['face']=fc;A.wind=np.array((3.*(t<.8),0,0));A.pose(p,dt)
        q=idle(B,t,.7);q.update(root=(xb,0,0),yaw=yb,**feet(B,xb,0,yb,.04,-.12));q['armR']=K(t,(.08,(1.12,.12,.60,1.05)),(.34,(1.05,.35,.40,.80)),(.62,(.45,.45,.3,.70)),(1.0,(.05,.24,.2,.22)));q['wrR']=(K(t,(.08,.10),(.34,.0),(.62,-.75),(1.0,-.95)),0,K(t,(.08,.95),(.34,.85),(.62,.7),(1.0,0)));q['curlR']=1.;q['head']=(K(t,(.8,-.02),(1.6,.12)),.34,K(t,(1.1,0),(1.9,.16)));q['spine']=(.0,0,K(t,(0,.3),(.9,0)));q['armL']=K(t,(1.3,(-.1,.2,.6,.9)),(2.1,(.85,.20,.3,.75)));q['curlL']=K(t,(1.3,.6),(2.1,.05));q['wrL']=(-.3*ss(1.3,2.1,t),0,-1.1*ss(1.3,2.1,t));q['face']=ex('happy',.5);q['face'].update(open=0);B.pose(q,dt);mo(t)
        for o,a,y,s in D_:
            u=(t-a)/.9;o.hide_render=not 0<u<1
            if not o.hide_render:o.location=(X(a)+.35-.2*u,y-.15,.08+.30*u);k=s*(.4+1.5*u)*(1-u)**.5;o.scale=(k,k,k*.8);o.rotation_euler=(u,u*2,a*9)
        u=t/D;return (2.8-.5*u,-6.2+.95*ss(.8,D,t),.85+.15*u),(-.38,0,1.62),34,4.
    return D,[A,B],tick
LINE=[('CH02',-.62,0,.10),('CH07',.62,0,-.10),('CH08',0.,2.6,0),('CH01',-1.95,1.2,.18),('CH09',1.95,1.05,-.2),('CH11',-2.75,3.3,.2),('CH10',-1.35,2.5,.1),('CH12',1.45,2.6,-.1),('CH04',2.85,3.2,-.2),('CH05',0.,5.2,0),('CH03',-3.4,4.9,.2),('BG01',3.6,5.0,-.2),('BG02',-2.1,4.7,.1),('BG03',2.0,4.8,-.1),('BG04',-1.0,4.2,0),('BG05',1.0,4.3,0),('BG06',-4.2,6.2,.2),('BG07',4.2,6.4,-.2),('BG08',-2.6,6.2,.1),('BG09',2.7,6.3,-.1)]
def shot_cast(D=4.4):
    bx((60,60,.4),(0,10,-.2),tex('cob','cobblestone_floor_04',2.2,(0xb8a0b0),mixf=.4,wet=.5),r=0);[bx((40,1.0,.28),(0,i*1.2+1.9,.0+.0),mat('x',0),r=0) for i in range(0)];st=tex('stb','medieval_blocks_03',2.2);H=[2.0,3.7,5.6];[bx((16,1.0+8,1.05),(0,y+4.3,1.05*i+.525),st,r=.04) for i,y in enumerate(H)];animesky(0x3a3f9a,0xff8a6a,0xffd9a0,0xffc8a0,0x9a5a9a,.6,1.1,seed=1.3);sun(1.15,.22,5.,(1,.62,.36));area((-3,-6,4.5),(0,1,2),620,(1,.86,.74),3.6);area((4,-5,3),(0,1,2),240,(.70,.74,1),3);C=[];tm=[]
    for i,(id,x,y,yw) in enumerate(LINE):c=Char(id);z=sum(1.05 for h in H if y>h-.2);C.append((c,x,y,yw,z))
    held(C[0][0],sword());held(C[2][0],sword('ald'));mo=motes(110,((-4.5,4.5),(-3,8),(.3,7)),0xffc070,6.);[tubem([(q*5.2,8,0),(q*5.2,8,8)],.1,mat('ir',0x2a2a30,metal=.8,rough=.4),6) for q in(-1,1)]
    def tick(t,dt):
        for i,(c,x,y,yw,z) in enumerate(C):
            e=c.id;p=idle(c,t+i*.7,1.);f=feet(c,x,y,yw);f={k:(V(v[0])+V((0,0,z)),v[1],v[2]) for k,v in f.items()};p.update(root=(x,y,z),yaw=yw,**f);fc=ex('neutral');w=ss(.3+i*.05,1.0+i*.05,t)
            if e=='CH02':p['armR']=(.10,.30,.2,.25);p['wrR']=(-.95,0,0);p['curlR']=1.;hd=c.JM.get('head');p['ikL']=(hd@V((.12,-.62,-.02)),(.8,.2,-1),w*(1-ss(2.6,3.2,t))) if hd else None;fc=mx(ex('neutral'),ex('determined'),w);p['head']=add3(p['head'],(-.03,-.12*w,0))
            if e=='CH07':p['armL']=(.72,.02,1.05,1.95);p['armR']=(.60,.02,1.05,2.05);p['curlL']=p['curlR']=.6;p['head']=add3(p['head'],(-.09,.22*w,.03));fc=mx(ex('suspicious',.5),ex('embarrassed',.4),ss(2.,2.8,t));fc['lx']=.5*w;p['wag']=.9
            if e=='CH08':p['armR']=(.08,.24,.2,.22);p['wrR']=(-.95,0,0);p['curlR']=1.;p['head']=(-.03,0,.12*w);fc=ex('happy',.45);fc.update(open=0,glow=.8*w);p['armL']=(-.15,.2,.7,1.1);c.wind=np.array((2.5,1.,0))
            if e=='CH01':p['armR']=(1.2,.05,.9,2.0);p['curlR']=.95;fc=ex('happy',.8);fc['open']=.15
            if e=='CH09':p['armL']=(.15,.75,.6,1.65);p['armR']=(.15,.75,.6,1.65);p['curlL']=p['curlR']=.7;fc=ex('happy')
            if e=='CH11':p['armR']=(.95,.12,1.0,2.0+.12*sin(t*8)*w);p['curlR']=1.;fc=ex('laughing',.8)
            if e=='CH10':p['armL']=(.75,.02,.95,1.9);p['armR']=(.75,.02,.95,1.9);p['curlL']=p['curlR']=.5;p['head']=add3(p['head'],(.16,.1,.06));fc=ex('fear',.35)
            if e=='CH12':p['armR']=(1.1,.12,.5,1.9);p['wrR']=(0,0,.8);p['curlR']=.2;p['head']=add3(p['head'],(-.10,-.2,.06));fc=ex('suspicious',.6);fc['smirk']=.8
            if e=='CH04':p['armL']=(2.4+.1*sin(t*7),.4,.1,.7);p['curlL']=.1;fc=ex('happy')
            if e=='CH05':p['head']=(.16-.16*w,0,0)
            if e=='CH03':p['armL']=(.75,.02,.95,1.7);p['armR']=(.75,.02,.95,1.7);fc=ex('happy',.7)
            if e in('BG02','BG03','BG09'):p['armR']=(2.6+.12*sin(t*8+i),.35,.1,.4);p['curlR']=.1;fc=ex('happy')
            if e=='BG05':p['armL']=(.8,.05,.95,1.75);p['armR']=(.8,.05,.95,1.75);p['curlL']=p['curlR']=1.;fc=ex('angry',.5);fc['open']=0
            p['face']=fc;c.pose(p,dt)
        mo(t);u=ss(0,D,t);return (lerp(-1.3,.0,u),lerp(-6.0,-9.3,u),lerp(1.8,3.3,u)),(0,1.5,lerp(2.0,3.35,u)),lerp(38,36,u),5.6
    return D,[c[0] for c in C],tick
ORDER=['city','phone','cave','mila','iris','offer','iriscu','alden','aldencu','run','ready','clash','after','cast']
def main():
    sh,w,spp,fr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4] if len(sys.argv)>4 else '0:';out=sys.argv[5] if len(sys.argv)>5 else 'fr';th=int(sys.argv[6]) if len(sys.argv)>6 else 4
    s=scene(w,w*16//9//2*2,spp,th,exposure=.45 if sh not in('cast',) else .3);s.render.image_settings.quality=96;r=random.Random(1);D,A,tick=globals()['shot_'+sh]();N=round(D*FPS);dt=1/FPS
    if ',' in fr or ':' not in fr:F=sorted({min(N-1,round(float(x)*FPS)) for x in fr.split(',')})
    else:q=[int(x) if x else None for x in fr.split(':')];F=list(range(N))[slice(*q)]
    d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);s.camera=o;d.sensor_fit='AUTO';os.makedirs(out,exist_ok=True);d.dof.use_dof=True;T0=time.time();Q={}
    tick(0,None);tick(0,None)
    for k in range(-14,max(F)+1):
        t=k*dt;L,to,lens,fst=tick(t if k>0 else k*dt*.35 if sh not in('run','clash') else 0.,dt)
        if k in F:
            f=f'{out}/{sh}_{k:03d}.jpg'
            if os.path.exists(f) and len(sys.argv)<=7:continue
            for c in A:c.apply(t+1.)
            h=.010*lens/40;L=V(L)+V((h*sin(t*1.9+1),0,h*sin(t*2.7)));to=V(to)+V((h*sin(t*2.3),0,h*sin(t*1.7+2)));o.location=L;o.rotation_euler=(to-L).to_track_quat('-Z','Y').to_euler();d.lens=lens;hd=A[0].JM['head'].translation;d.dof.focus_distance=max(.5,(V(hd)-L).length-.35);d.dof.aperture_fstop=fst*.42;s.cycles.seed=k;s.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)
    print('DONE',sh,N,len(F),'sec/frame',round((time.time()-T0)/len(F),2),flush=True)
if __name__=='__main__':main()
