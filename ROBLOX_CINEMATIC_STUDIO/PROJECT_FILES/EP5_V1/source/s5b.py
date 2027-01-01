"""EP.5 second part: he delivers four people across the abyss, one at a time, and the bridge dies behind him."""
from s5a import *
from s5a import _rm
def side(J,dx=-.98,dy=-.12,dz=.45):
    """his own number hangs beside his head while somebody sits above it"""
    def tk(t):
        g=J['tag']
        for G in g.T:G.location=V(G.location)+V((dx,-dz,dy-g.up+.30+.35))
    LATE.append(tk)
def cross(z0=-9.5,n_=12,far=-40):
    """in the middle of the bridge: stones in front and behind, the door far back"""
    S=depth5(far=far,z1=-34);ledge(z0,wall=1);S['SL']=bridge(z0+1.3+1.62*n_,n_+1,vals=('?',),step=1.62);return S
def steps(S,t,z,k=1):
    """the stone under him looks for a number, finds nothing, goes dark"""
    for i,q in enumerate(S['SL']):
        d=abs(q.z-z);on=d<.81;f=sin(t*31+i)>-.2;q.set(sag(i,t)*.5-.05*max(0,1-d)*k,say=0 if on and f else None,k=.25 if on else 1)
# 11 --- do not tell anyone
@shot(3.4)
def gride():
    S=cross(-9.5,11);n=ren();belt(n);P=FrontPack(n);g=gork(shield=0);belt(g);AN=anvil();kk(420,-3.0,5.2,2.0,ty=2.6,fill=170,rc=(.74,.60,1));KF=LT_(150,(1.8,3.6,7.6),(0,3.2,1),(.82,.88,1),1.2);side(n)
    def f(t,u):
        S['tick'](t,0);A=t<1.75;v=max(0,t-1.75);d=.95*t;z0=-1.2;P.sway(t,.06,7);kn=.5+.5*sin(t*13);use(n,0,0,0,0);pose(n,torso=(.30+.02*kn,0,.04*sin(t*5.3)),head=(-.24+.03*kn,.05*sin(t*3),.06*sin(t*5)));run(n,0,z0,0,d,L=.50,lean=0,arms=0);n['root'].location[2]-=.02*kn;hold(n,.74,.10,-.10);mlook(n,eye=.80-.25*bump(.5,1.1,t),brow=.5,browY=.3,smile=-.10+.25*sin(t*4),mouth=.14+.10*abs(sin(t*6.6)),ly=-.1)
        carry(g,n,t,up=.10,back=-.98,w=13,jolt=.02,hands=0,eye=1,brow=-.6,smile=-.2);cv=ss(1.78,2.02,t);H=lambda x,y,z:g['head'].matrix_world@V((x,-z,y))
        pose(g,torso=(.10,.03*sin(t*6),.03*sin(t*6.5)),head=(.02+.12*cv,.20*sin(t*2.6)*(1-cv)-.06*cv,.06*sin(t*5)),legL=(-1.18+.08*sin(t*13),0,.46),knL=1.35,legR=(-1.18-.08*sin(t*13),0,-.46),knR=1.35)
        hand(g,'R',lambda:AP()+V((.40,-.05,0)),(1,-.3,-.4));hand(g,'L',lambda:n['torso'].matrix_world@V((.36,-.40,.95)) if cv<=0 else (n['torso'].matrix_world@V((.36,-.40,.95))).lerp(H(.20,.20,.74),cv),(1,-.4,-.2));mlook(g,eye=1.1-.75*bump(.7,1.3,t)-.25*cv,brow=-.9,browY=.9,smile=-.45,mouth=1.3*mv(77,t,.56),lx=.8*sin(t*3)*(1-cv),ly=-.3)
        tags(1,g);tags(1 if A else 0,n);g['tag'].up=1.28;steps(S,t,z0+d);z=z0+d
        cam(t,1.75,lambda:LK((1.5-t*.35,2.55,z+8.4-t*.15),(.02,2.50,z-.3),44,-.04+.03*t,focus=(0,2.5,z+.2),f=3.4),lambda:LK((.22-v*.18,3.25,z+6.1-v*.25),(.02,3.20,z-.6),37,.05-.04*v,focus=(0,3.2,z-.2),f=2.6))
    def AP():return g['torso'].matrix_world@V((-.56,.10,1.52))
    LATE.append(lambda t:lie(AN,Matrix.Translation(AP()+V((0,0,-.14)))@Matrix.Rotation(1.02+.04*sin(t*13),4,'Z')));return f
# 12 --- gently, my dress is expensive
@shot(2.8)
def sride():
    S=cross(-14.5,13);n=ren();belt(n);P=FrontPack(n);s=serena();belt(s);staffs(s);kk(420,-3.0,5.2,2.0,ty=2.9,fill=170,rc=(.74,.60,1));KF=LT_(150,(1.8,3.9,7.6),(0,3.6,1),(.82,.88,1),1.2);side(n)
    w=pbr('crt','weathered_brown_planks',.9,val=1.25);B=empty(n['torso']);pos(B,0,.12,-.92);tb(1.16,1.50,.92,w,0,.75,0,.04,B);g_=GD();[tb(1.20,.10,.96,g_,0,y,0,.02,B) for y in(.10,1.42)];[tb(.10,1.46,.06,w,q*.50,.75,.47,.01,B) for q in(-1,1)];tb(1.10,.16,.86,_rm('csh5',0x9a3a6a,.8),0,1.56,0,.07,B);[ttube([(q*.42,1.1,.46),(q*.46,1.22,.72),(q*.44,.98,1.02)],1,_rm('pks',0x4a3020,.7),B,.05) for q in(-1,1)]
    def f(t,u):
        S['tick'](t,0);d=1.15*t;z0=-1.4;P.sway(t,.06,7);use(n,0,0,0,0);b=sin(t*7.2);pose(n,torso=(.20,0,.05*sin(t*3.6)),head=(-.14-.10*bump(1.5,2.3,t),.05*sin(t*3),.05*sin(t*3.6)));run(n,0,z0,0,d,L=.62,lean=0,arms=0);hold(n,.74,.20,-.30);z=z0+d;mlook(n,eye=.95,brow=-.1,browY=.5,smile=.55-.5*bump(.5,1.6,t),mouth=.10+.05*abs(b),ly=.85*ss(.5,.7,t)*(1-ss(1.9,2.2,t)))
        s['root'].parent=n['torso'];kk_=s['root'].scale[2];use(s,.02,1.76-.94*kk_+.02*b,-.84,.42);po=ss(.25,.45,t)*(1-ss(.85,1.1,t));pose(s,torso=(-.08,.05*sin(t*3),.03*b),head=(-.10+.16*ss(.4,.7,t),-.20*ss(.3,.7,t)+.10*sin(t*2),.05*sin(t*4)),legL=(-1.25,0,.08),knL=.95+.12*sin(t*5),legR=(-1.05,0,.12),knR=.80-.10*sin(t*5))
        hand(s,'R',lambda:T_(s,-1.02,.44,.20)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.40,.55,.60)().lerp(T_(s,.50,1.12+.03*sin(t*9),.62)(),ss(.35,.6,t)).lerp(T_(s,.24,.34,.74)(),ss(1.3,1.6,t)),(1,-.5,-.2));mlook(s,eye=.62+.3*bump(1.2,1.8,t),brow=.35,browY=.5,smile=.35+.5*ss(1.9,2.3,t),mouth=1.25*mv(78,t,.56),ly=-.55*(1-ss(2.0,2.3,t)),lx=-.2);skirtk(s,t,.02)
        tags(1,n,s);s['tag'].up=1.25;steps(S,t,z);e=ss(0,1,u)
        LK((-.60+.75*u,2.75+.1*u,z+8.5-.9*u),(.03,2.80+.05*u,z-.2),44,.03-.05*u,focus=(0,3.0,z+.1),f=3.4)
    return f
# 13 --- he does not turn round
@shot(2.6)
def lride():
    S=cross(-19,15);n=ren();belt(n);P=FrontPack(n);l=livia();belt(l);kk(360,-3.0,5.0,2.0,ty=2.7,fill=150,rc=(.74,.60,1));KF=LT_(120,(1.6,3.4,6.4),(0,2.9,1),(.82,.88,1),1.0);side(n,-.36,.34);l['tag'].k=0
    m=_rm('tear5',0xaedcff,.03,emit=.45,alpha=.85);from s4b import tear;TR=[tear(.050,m) for _ in range(3)];hk_=pbr('hkf','rough_linen',.5,0xf4f0e4,val=1.2,nor=.6);HK=empty();[tb(.34-.03*i,.05,.30,hk_,.02*i,.035*i,0,.02,HK,0,.25*i,0) for i in range(3)];tb(.07,.02,.07,_rm('hk2',0xd85a6a,.6),.10,.10,.08,.01,HK)
    def f(t,u):
        S['tick'](t,0);d=1.0*t;z0=-1.2;P.sway(t,.04,6);use(n,0,0,0,0);pose(n,torso=(.18,0,.03*sin(t*3.2)),head=(-.10,.04+.06*ss(.5,.8,t),-.04+.03*sin(t*3.2)));run(n,0,z0,0,d,L=.58,lean=0,arms=0);z=z0+d;of=ss(.45,.85,t);ge=ss(1.15,1.35,t);hand(n,'L',lambda:T_(n,.74,.20,-.10)(),(1,-.4,-.6));hand(n,'R',lambda:T_(n,-.74,.20,-.10)().lerp(T_(n,-.66,1.46+.02*sin(t*4),.52)(),of).lerp(T_(n,-.74,.60,.40)(),ss(1.6,2.0,t)),(1,-.4,-.3))
        mlook(n,eye=.95,brow=-.35,browY=.5,smile=.45+.25*of,lx=0,mouth=.02);sh=.02*sin(t*17)*(.5+.5*sin(t*3))
        carry(l,n,t,up=.47,back=-.74,x=.64,w=6,jolt=.02,hands=0);pose(l,torso=(.20+sh,0,-.05),head=(.14+sh*2,-.16,-.12+.03*sin(t*3)),legL=(-1.18,0,.44),knL=1.35,legR=(-1.18,0,-.44),knR=1.35);hand(l,'L',lambda:n['torso'].matrix_world@V((.34,-.38,.86)),(1,-.35,-.1));hand(l,'R',lambda:(n['torso'].matrix_world@V((-.34,-.38,.90))).lerp(n['armRH'].matrix_world.translation+V((.02,.08,.22)),ss(.95,1.15,t)).lerp(l['head'].matrix_world@V((-.42,-.60,-.18)),ss(1.5,1.9,t)),(1,-.35,-.1))
        mlook(l,eye=.55-.35*bump(.2,.9,t)+.15*ss(1.0,1.2,t)-.3*ss(1.7,2.0,t),brow=-1.0,browY=.9,smile=-.65,mouth=.06+.06*abs(sin(t*8)),lx=-.5*ss(.8,1.1,t),ly=-.45,wet=1);skirtk(l,t,.05);tags(1,n);tags(0,l);steps(S,t,z)
        LK((.62-.50*u,2.88,z+6.9-.8*u),(.22,2.72,z-.2),38,-.03+.05*u,focus=(.1,2.7,z+.1),f=2.6)
    def tk(t):
        H=l['head'].matrix_world
        for i,o in enumerate(TR):
            q=(t*.95+i*.36)%1.1;sd=(-1,1,1)[i];hide(o,q>.95);p=H@V((sd*.21,-.54,-.02-.33*min(1,q/.55)))
            if q>.55:p=p+V((0,-.03,-5*(q-.55)**2))
            lie(o,Matrix.Translation(p)@Matrix.Scale(ss(0,.18,q),4))
        a=n['armRH'].matrix_world.translation+V((0,-.06,.20));b=l['armRH'].matrix_world.translation+V((.02,-.14,.10));q=ss(1.12,1.30,t);M=a.lerp(b,q);hide(HK,t<.42);lie(HK,Matrix.Translation(M)@Matrix.Rotation(.9+.1*sin(t*5),4,'X')@Matrix.Scale(1.05,4))
    LATE.append(tk);return f
# 14 --- so light
@shot(3.8)
def aride():
    S=cross(-22,16);n=ren();belt(n);P=FrontPack(n);a=alden3();kk(420,-3.0,5.2,2.0,ty=2.7,fill=160,rc=(1,.78,.48));KF=LT_(140,(1.8,3.6,6.8),(0,3.0,1),(.86,.90,1),1.1);side(n,1.02);SQ=(2.45,2.85,3.25);SP=blocky.Cubes(18,.4,.5,(0xffe2a0,0xffffff),5,.028,6);LG=LT_(0,(-.9,3.2,3.5),(-.4,2.6,.6),(1,.80,.45),.3)
    def f(t,u):
        S['tick'](t,0);A=t<2.0;v=max(0,t-2.0);d=1.35*t;z0=-2.6;P.sway(t,.06,7);use(n,0,0,0,0);b=sin(t*8);pose(n,torso=(.10,0,.05*sin(t*4)),head=(-.05-.12*bump(.3,1.5,t),.22*bump(.25,1.7,t)-.30*ss(2.7,3.0,t),.07*sin(t*4)));run(n,0,z0,0,d,L=.70,lean=0,arms=0);z=z0+d;hold(n,.74,.20,-.14);sq=sum(bump(x-.13,x+.17,t) for x in SQ)
        mlook(n,eye=1.05+.15*ss(2.6,2.9,t),brow=-.2,browY=.6,smile=.95-.45*ss(2.7,3.1,t),mouth=max(1.35*mv(79,t,.58),.04),lx=.55*bump(.3,1.7,t)-.75*ss(2.55,2.8,t),ly=.35*bump(.3,1.7,t)+.2*ss(2.6,2.8,t))
        carry(a,n,t,up=.44,back=-.90,w=8,jolt=.015,hands=0);pose(a,torso=(.10,0,.03*sin(t*4)),head=(.06+.06*ss(2.0,2.4,t),-.22*bump(.4,1.8,t)+.16*ss(2.2,2.6,t),-.06+.04*sin(t*3)),legL=(-1.18,0,.44),knL=1.35,legR=(-1.18,0,-.44),knR=1.35)
        hand(a,'L',lambda:n['torso'].matrix_world@V((.36,-.38,.88)),(1,-.35,-.1));hand(a,'R',lambda:n['torso'].matrix_world@V((-.66,-.36,1.34-.05*sq)),(1,-.1,-.3));g=a.get('armRH');g.scale=(1+.16*sq,1+.16*sq,1-.20*sq);mlook(a,eye=.95-.35*ss(2.2,2.6,t),brow=-.25*ss(1.8,2.3,t),browY=.5,smile=.75-.65*ss(1.5,2.2,t),ly=-.55*ss(1.9,2.3,t),lx=-.2)
        SP.tick((t*1.4)%1.2,*[(n['torso'].matrix_world@V((-.46,-.42,1.42)))[i] for i in(0,2)],-(n['torso'].matrix_world@V((-.46,-.34,1.3)))[1],1) if sq>.02 else SP.tick(t,0,-60,0,1);LG.data.energy=34*sq;tags(1 if A else 0,n);tags(1 if A else 0,a);a['tag'].up=1.28;steps(S,t,z)
        cam(t,2.0,lambda:LK((-.75+t*.35,2.62,z+8.0-t*.25),(.03,2.62,z-.2),44,.04-.04*t,focus=(0,2.7,z+.1),f=3.2),lambda:LK((-.95+v*.16,2.95,z+5.9-v*.35),(-.10,2.72,z-.1),38,-.05+.03*v,focus=(-.35,2.6,z+.35),f=2.4))
    return f
def chase(S,t,z,lag=1.5,g=17):
    """the bridge dies behind him, stone by stone"""
    for i,q in enumerate(S['SL']):
        t0=S['tf'](q.z);r=ss(t0-.42,t0-.05,t);fl=max(0,t-t0);q.set((sag(i,t)*.4+.035*sin(t*61+i)*r) if fl<=0 else drops(t,t0,g),red=r,crack=t>t0-.20,rx=(.9 if i%2 else -.7)*fl,rz=(.6 if i%3 else -.8)*fl,hid=fl>1.5)
# 15 --- out of time
@shot(3.2)
def dash():
    S=depth5(far=-46,z1=-38);ledge(-16,wall=1);SL=S['SL']=bridge(14.5,18,vals=('?',),step=1.62);n=ren();belt(n);P=FrontPack(n);a=alden3();kk(430,-3.0,5.2,2.0,ty=2.7,fill=170,rc=(.74,.60,1));KF=LT_(150,(1.8,3.6,7.4),(0,3.0,1),(.86,.90,1),1.2);SKL=KEY(300,(-7,6,4),(0,2,2));side(n);V0=3.9;z0=-7.2;S['tf']=lambda z:(z-z0+1.9)/(V0*1.02)+.05;DB=[DUST(26,8+i,(0xc8bcd8,0xe8e0f0,0xa898c8),.11,5) for i in range(3)];SL2=sides(99)
    def f(t,u):
        S['tick'](t,2,2.5);A=t<1.60;v=max(0,t-1.60);d=V0*t;z=z0+d;P.sway(t,.16,13);chase(S,t,z);[hide(q.G) for q in SL2];use(n,0,0,0,0);pose(n,torso=(.16,0,0),head=(-.05,-.55*bump(.15,.75,t),.06*sin(t*9)));run(n,0,z0,0,d,L=1.05,lean=.16,arms=0);hold(n,.74,.20,-.14);mlook(n,eye=1.3,brow=-.5 if t<.8 else .7,browY=.9 if t<.8 else .3,smile=-.2 if t<.8 else .1,mouth=.34+.14*abs(sin(t*9)),lx=-.9*bump(.1,.8,t))
        carry(a,n,t,up=.44,back=-.90,w=13,jolt=.05);pose(a,torso=(.16,0,.05*sin(t*6.5)),head=(.02,.70*bump(.0,.9,t)+.55*bump(1.8,2.6,t),.05*sin(t*7)),legL=(-1.18+.15*sin(t*13),0,.46),knL=1.35,legR=(-1.18-.15*sin(t*13),0,-.46),knR=1.35);mlook(a,eye=1.2,brow=-.3,browY=.8,smile=-.2,mouth=.18,lx=.5*bump(0,.9,t));tags(1,n,a);a['tag'].up=1.28;n['tag'].k=a['tag'].k=1
        fa=sorted([q for q in SL if t>S['tf'](q.z)],key=lambda q:-q.z)[:3]
        for i,Q in enumerate(DB):
            if i<len(fa):q=fa[i];Q.tick((t-S['tf'](q.z))*1.5,q.x,-.8,q.z,1.5)
            else:Q.tick(0,0,-60,0,1)
        sk=.03*sin(t*53);cam(t,1.60,lambda:LK((.55-t*.35+sk,1.75+.25*t+sk*.6,z+8.6-t*.1),(.02,1.95,z-2.2),48,.06-.07*t,focus=(0,2.2,z+.2),f=4.5),lambda:LK((6.6-v*.9,3.3-.1*v+sk,z+5.6-v*.3),(-.05,1.55,z-.9),46,-.05+.02*v,focus=(0,2.2,z),f=5))
    return f
# 16 --- one long step
@shot(2.8)
def leap():
    S=depth5(far=-44,z1=-38,x0=11,fl=0);I=isle(0,ring=0,hole=0,pil=lambda x,z:x<0);st=pbr('gs2','medieval_blocks_03',1.9,0xd4cbd0,val=1.20,world=1,mix=.40);SL=S['SL']=bridge(-9.6-1.3,7,vals=('?',),step=1.62);n=ren();belt(n);P=FrontPack(n);a=alden3();kk(430,-3.0,5.2,3.5,ty=2.6,fill=170,rc=(.74,.60,1));KF=LT_(160,(1.8,3.6,9),(0,2.6,2),(1,.86,.62),1.2);SK=KEY(520,(6,7,2),(0,2,-7));GL=LT_(260,(-3,5,3),(0,1.5,-7),(1,.80,.46),2.5);side(n);T0,T1=.62,1.50;ZA,ZB=-11.0,-6.0;S['tf']=lambda z:.10+(z+20.6)*.050 if z<-11.5 else T0+.02;D1=DUST(40,9,(0xc8bcd8,0xe8e0f0,0xffe0a8),.11,6);D2=DUST(50,6,(0xe8dcc8,0xffe8b8,0xd8c8b8),.10,5)
    def f(t,u):
        S['tick'](t,-4,2);A=t<T1;v=max(0,t-T1);q=(t-T0)/(T1-T0);chase(S,t,0);use(n,0,0,0,0)
        if t<T0:d=4.0*t;z=ZA-4.0*T0+d;y=0;pose(n,torso=(.20,0,0),head=(-.08,0,0));run(n,0,ZA-4.0*T0,0,d,L=1.05,lean=.16,arms=0);hold(n,.74,.20,-.14)
        elif t<T1:
            qs=q;y=2.35*4*qs*(1-qs)*.62;z=lerp(ZA,ZB,qs);pose(n,torso=(.05-.25*bump(0,1,q)+.22*ss(.6,1,q),0,0),head=(-.15+.1*q,0,0),legL=(-.95+.3*q,0,.06),knL=.5+.3*q,legR=(.65-.9*ss(.4,1,q),0,-.06),knR=1.0-.4*q);pos(n['root'],0,y,z);hold(n,.90,.55,.1)
        else:
            k=1-math.exp(-v*3.2);z=ZB+8.6*k;y=0;up=ss(.75,1.2,v);pose(n,torso=(.05-.34*(1-up),.10*sin(t*5),.06*sin(t*11)*(1-up)),head=(.10*(1-up)-.05,0,.05*sin(t*8)));fst(n,0,z-.42*(1-up),0,lead=.1);pos(n['root'],0,-.05-.42*(1-up),z-.55*(1-up));[foot(n,sd,(w*.38,0,z+.55*(1-up)+.12*w),0,-.25*(1-up)) for sd,w in(('R',-1),('L',1))];hold(n,.95,.40+.1*sin(t*13),.25)
        P.sway(t,.18,13);mlook(n,eye=1.35-.95*ss(T1,T1+.1,t)*(1-ss(T1+.7,T1+.9,t)),brow=.5,browY=.5,smile=-.3+1.1*ss(T1+.7,T1+1.0,t),mouth=.48 if t<T1+.6 else .30)
        carry(a,n,t,up=.42+.06*bump(0,1,q),back=-.90,w=11,jolt=.03);pose(a,torso=(.10,0,.04*sin(t*6.5)),head=(-.04,.1*sin(t*3),.05*sin(t*7)),legL=(-1.1+.5*bump(0,1,q),0,.46),knL=1.25,legR=(-1.1+.3*bump(0,1,q),0,-.46),knR=1.25);mlook(a,eye=1.35-.6*ss(1.9,2.3,t),brow=-.4,browY=.9,smile=-.2+.7*ss(2.1,2.5,t),mouth=.30*(1-ss(2.0,2.4,t)));tags(1,n,a);a['tag'].up=1.28
        D1.tick(max(0,t-T0)*1.4,0,-.5 if T0<t else -60,ZA+.6,1.5);D2.tick(v*1.8,0,.05 if v>0 else -60,min(z+.5,ZB+5.5),1.3+v)
        # where the bridge met the island
        cam(t,T1,lambda:LK((8.9-t*.35,2.6+.35*t,1.1+.2*t),(-.3,1.75+.45*max(0,min(1,q))-.25*ss(.8,1,q),-10.6+2.3*ss(.3,1.4,t)),43,-.07+.06*t,focus=(0,2.5,-8),f=7),lambda:LK((.75-v*.35,1.85+.25*v,z+8.1-v*.6),(.02,1.95+.45*ss(.5,1.1,v),z-.3),44,.06-.05*v,focus=(0,2.3,z+.2),f=3.4))
    return f
