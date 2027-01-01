"""EP.6 second part: he starts to run, and comes back for one small shoe."""
from s6a import *
from world5 import _rm
def shoe6(name='อิน',s=1.0):
    """one small red shoe with its name"""
    G=empty();m=_rm('sh6r',0xe04a3a,.45,emit=.05);wh=_rm('tgp',0xe8dcc0,.8,emit=.05);tb(.30,.18,.76,m,0,.13,0,.07,G);tb(.30,.28,.36,m,0,.27,-.20,.07,G);tb(.32,.06,.80,wh,0,.03,0,.02,G);[tb(.18,.025,.045,wh,0,.235,.02+.10*i,.005,G) for i in(0,1,2)];tb(.20,.06,.05,wh,0,.40,-.36,.01,G);tball(.06,0,.14,.39,wh,G,(1.4,1,.4));T=ntag(name,G,.62*s);pos(T,.34,.70,-.30);return G,T
def eaters(h,t,z0=-5,k0=0,n=None,creep=1,yaw=0):
    """a slow wave that comes down the hill on its hands"""
    for i in range(n or len(h.L)):r=i//6;c=(i%6-2.5)*1.45+.4*(r%2);h.set(i,c,(.0+.9*r if r<3 else 2.6)-.15,z0-2.6*r+creep*t*.7,-c*.05+yaw,t*.7+i,.55*creep+.1,1.15,.12)
# 12 --- run, it is not your business
@shot(3.4)
def flee():
    S=top6(seed=12,n=120,clear=1.4,fw=2.0);n,P=ren6(lan=1);light6(1.0,640,tz=1);h=Horde(14);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.09,6);LN=LT_(0,(0,0,0),(0,1,0),(1,.62,.28),.35);mk=mv
    def f(t,u):
        A=t<1.80;v=max(0,t-1.80);S['tick'](t);P.sway(t,.10,11);mo=1.35*mv(102,t,.58);eaters(h,t,-7.5);use(n,0,0,0,0);z0=-3.4
        if A:d=2.7*t;pose(n,torso=(0,0,.03*sin(t*9)),head=(-.05,.25*sin(t*4),.05*sin(t*9)));run(n,-.1,z0,0,d,L=.95,lean=.22);z=z0+d;both(n,.62+.06*sin(t*12),.55+.18*sin(t*12),.55);mlook(n,eye=1.35,brow=-.5,browY=1.0,smile=-.3,mouth=mo,lx=.5*sin(t*5));DS.tick(t*1.4,0,.0,z-.5,1)
        else:
            z=z0+2.7*1.8+.55*(1-math.exp(-v*4));st=ss(.0,.45,v);tb_=ss(.95,1.35,v);use(n,0,0,0,.10*tb_);pose(n,torso=(-.16*(1-st)+.06,-.10*tb_,0),head=(.02+.10*ss(.6,1.0,v),-.55*tb_,.06*tb_));fst(n,-.1,z,.05,lead=.34*(1-.5*st));both(n,.60,.30,.50);mlook(n,eye=1.05,brow=-.5,browY=.8,smile=-.25,mouth=mo,lx=-.7*tb_,ly=-.3*ss(.6,1,v));DS.tick((t-1.8)*1.8+1.5,0,.0,z,1)
        tags(1,n);cam(t,1.80,lambda:LK((.55-t*.2,2.15,z+7.0),(.0,2.05,z-.3),43,-.05+.05*t,focus=(0,2.1,z+.3),f=3.6),lambda:LK((-.38+v*.12,2.22,z+5.3-v*.22),(-.03,2.18,z-.3),38,.03-.02*v,focus=(0,2.2,z+.3),f=2.8))
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)));LN.data.energy=46
    LATE.append(tk);return f
# 13 --- a shoe for a very small foot
@shot(3.2)
def shoe():
    S=top6(seed=12,n=120,clear=1.7,fw=2.0);n,P=ren6(lan=1);light6(.95,620);I=Imp();SH,T=shoe6();W1=LT_(150,(.9,1.6,5.4),(.1,.4,3.0),(1,.66,.34),.3);h=Horde(10)
    def f(t,u):
        A=t<1.70;v=max(0,t-1.70);S['tick'](t);P.sway(t,.05,5);eaters(h,t,-6.0);use(n,0,0,0,0);tags(0 if A else 1,n)
        pos(SH,.14,-.13,3.15);rot(SH,0,-.55,0);rot(T,0,.55,.06*sin(t*4));r=ss(0,1.5,t)
        if A:
            pose(n,torso=(.05,0,0),head=(.2,0,0));fst(n,-1.9,-1.6,.1,lead=.2);both(n,.62,.1,.3);mlook(n);I.set(1.55-.62*r,-.12+.10*abs(sin(t*6))*(r<1),2.30,-.55,.90,sq=1+.06*sin(t*9),lean=.28,hd=(.10,0,.14*sin(t*5)),open=.7+.3*ss(.8,1.2,t),eye=.9,brow=.1,arm=(1.5+.5*sin(t*9),1.5-.5*sin(t*9)),leg=(.6*sin(t*12),-.6*sin(t*12)),ear=.2*sin(t*7),t=t);I.lick(lambda:V(W(lerp(.80,.40,ss(1.0,1.6,t)),.42+.05*sin(t*11),3.05)),ss(.95,1.25,t),w=.07,sag=.1,tt=t)
        else:
            I.lick(None);pos(I.G,0,-50,0);w_=sin(v*5.2);kneel(n,-.05,1.2,.0,.0);ga=ss(.75,1.25,v);pose(n,torso=(.06+.20*ga,0,.06*w_*(1-ga)),head=(.14+.06*ga,.38*w_*(1-ga),.04));fst(n,-.05,1.2,0,lead=.2);hand(n,'R',lambda:T_(n,-.40,.55,.70)().lerp(T_(n,-.30,.40,1.02)(),ga),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.58,.20,.4)(),(1,-.5,-.2));mlook(n,eye=1.2,brow=-.9,browY=1.0,smile=-.45,mouth=.08+.05*abs(sin(v*9)),lx=.6*w_*(1-ga),ly=-.55,wet=.5)
        cam(t,1.70,lambda:LK((.10-t*.05,.95,6.3-t*.22),(.24,.62,2.6),36,.05-.04*t,focus=(.2,.3,3.2),f=3.4),lambda:LK((.28-v*.12,2.2,6.3-v*.28),(-.02,2.10,1.0),37,-.03+.03*v,focus=(0,2.1,1.7),f=2.8))
    return f
# 14 --- somebody is waiting for it
@shot(3.4)
def mine():
    S=top6(seed=12,n=120,clear=1.7,fw=2.0);n,P=ren6(lan=1);light6(1.0,640);I=Imp();SH,T=shoe6();W1=LT_(140,(-.6,2.6,5.4),(0,1.9,1.2),(1,.66,.34),.4);h=Horde(12);SP=blocky.Cubes(30,.5,1.2,(0xffe08a,0xffffff),3,.035,6)
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);S['tick'](t);P.sway(t,.06,8);eaters(h,t,-5.5);use(n,0,0,0,0);tags(1,n);mo=1.3*mv(103,t,.58);pl=sin(t*11)*.5+.5;po=ss(1.52,1.66,t)
        if A:
            use(n,0,0,0,.45);pose(n,torso=(-.16-.10*pl-.10*po,0,.04),head=(.10+.08*pl,.10,-.06));foot(n,'L',(-.20,0,1.55),.45,-.1);foot(n,'R',(-.95,0,.55),.45,.1);pos(n['root'],-.62-.05*pl-.12*po,-.16,.95-.05*pl-.1*po);rot(n['root'],0,.45,0);both(n,.17,.52,.86);mlook(n,eye=.9,brow=.75,browY=.0,smile=-.35,mouth=max(mo,.10),lx=.5,ly=-.2)
            g=bump(1.60,2.2,t);I.set(1.35+.05*pl+.9*ss(1.58,1.75,t),-.12+.2*g,1.9,-1.05,.98,lean=-.12-.10*(1-pl)-.5*ss(1.56,1.75,t),hd=(.05,0,.1*sin(t*8)),open=1.0,eye=1.2,brow=.55,arm=(.9,1.1),leg=(.3,-.2),ear=.5,t=t);I.lick(lambda:n['armLH'].matrix_world.translation+V((.30,-.10,-.02)),1 if t<1.56 else 1-ss(1.56,1.66,t),w=.085,sag=.02,tt=t*2)
        else:
            I.lick(None);I.set(2.1,-.12,.4,-.5,1.0,lean=-1.2,eye=.3,open=.5,arm=(2,2),t=t);e=ss(0,.35,v);pose(n,torso=(.06,0,.02*sin(t*3)),head=(.10-.10*ss(.5,1.0,v),.05*sin(t*2),.05));fst(n,0,1.2,0,lead=.25);both(n,.17,.56,.76);mlook(n,eye=1.05,brow=.35,browY=.5,smile=.05+.25*ss(.9,1.5,v),mouth=mo,ly=-.2*(1-ss(.4,.9,v)),wet=.9)
        SP.tick(max(0,t-1.55)*1.8,.2,1.2 if 1.55<t<2.4 else -60,1.9,1)
        cam(t,1.75,lambda:LK((.35-t*.1,2.05,7.3-t*.32),(.24,1.85,1.0),43,-.04+.03*t,focus=(0,1.8,1.6),f=4),lambda:LK((-.34+v*.14,2.22,6.0-v*.30),(.0,2.14,1.0),37,.03-.02*v,focus=(0,2.15,1.7),f=2.8))
    def tk(t):
        c=(n['armLH'].matrix_world.translation+n['armRH'].matrix_world.translation)/2;R_=Matrix.Rotation(1.1,4,'Z') if t<1.75 else Matrix.Rotation(.35,4,'Z');lie(SH,Matrix.Translation(c+V((0,-.10,-.02) if t>=1.75 else (.10,-.10,-.08)))@R_@Matrix.Rotation(-.12,4,'X')@Matrix.Scale(.95,4));(pos(T,.02,.20,.47),rot(T,.12,-.35,.08*sin(t*6))) if t>=1.75 else (pos(T,.10,.40,-.02),rot(T,-.1,-1.1,.08*sin(t*6)))
    LATE.append(tk);return f
# 15 --- every name he can carry
def openpack():
    """his pack on the ground, lid thrown back"""
    G=empty();packbox(G);F=empty(G);pos(F,0,1.34,-.30);tb(1.18,.07,.66,pbr('pkb2','rough_linen',.8),0,0,.0,.03,F);tb(1.0,.04,.5,_rm('pkin',0x2a1a10,.9),0,1.345,0,.01,G);gl=_rm('pkgl',0xffc860,.4,emit=0);tb(.92,.03,.44,gl,0,1.365,0,.01,G);return G,F,gl
@shot(3.0)
def sweep():
    S=top6(seed=12,n=120,clear=1.9,fw=2.0);n=ren();belt(n);straps(n);light6(1.0,640);G,F,gl=openpack();h=Horde(14);OR=LT_(0,(0,1.4,2.3),(0,2.6,1.0),(1,.72,.34),.4);R=random.Random(3);N_=26;TG=[];NN=NMS+('อิน','ฝน','โชค','นุ่น','เมฆ','พลอย')
    for i in range(N_):g=ntag(NN[i%len(NN)],None,.60,0);a=(-1)**i;TG.append((g,V(W(a*R.uniform(1.7,3.3),R.uniform(.1,2.6),R.uniform(1.2,3.0))),R.uniform(.05,2.1),R.uniform(-1,1)))
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](t,1.5);eaters(h,t,-5.5+.4*t,creep=1.2);use(n,0,0,0,0);tags(1,n);sw=sin(t*7.4);hu=ss(2.30,2.55,t);pose(n,torso=(.22+.05*abs(sw)-.10*hu,.30*sw*(1-hu),.05*sw),head=(.02-.05*hu,-.25*sw*(1-hu)+.45*bump(2.35,2.9,t),0));fst(n,0,.95,0,lead=.25);hand(n,'L',lambda:T_(n,.95,.75,.45)().lerp(T_(n,.30,.35,1.0)(),.5+.5*sw).lerp(T_(n,.38,.30,.98)(),hu),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-.95,.75,.45)().lerp(T_(n,-.30,.35,1.0)(),.5-.5*sw).lerp(T_(n,-.38,.30,.98)(),hu),(1,-.3,-.2));mlook(n,eye=1.15,brow=.35,browY=.4,smile=-.15+.4*hu,mouth=.12+.08*abs(sw),lx=.6*sw*(1-hu),ly=-.5)
        fl=ss(0,1.5,t)*(1-hu);OR.data.energy=170*fl;gl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3.0*fl;k=1+.10*ss(0,2.2,t)+.03*abs(sin(t*9))*(1-hu);pos(G,0,-.12,2.05);rot(G,0,0,.02*sin(t*14)*(1-hu));G.scale=(.80*k,)*3;rot(F,-2.1+2.1*ss(2.28,2.48,t),0,0)
        mth=V(W(0,1.10*k,2.05))
        for g,p,t0,w in TG:
            q=(t-t0+.25)/.75
            if q<0:q=0;lie(g,Matrix.Translation(p+V((0,0,.05*sin(t*5+w*9))))@Matrix.Rotation(w*.5,4,'Y'));continue
            if q>=1:lie(g,Matrix.Translation(V((0,0,-50))));continue
            e=q*q*(3-2*q);c_=p.lerp(mth,e)+V((0,-.75*math.sin(PI*e),(.35+.15*w)*math.sin(PI*e)));lie(g,Matrix.Translation(c_)@Matrix.Rotation(w*.5+w*9*e,4,'Y')@Matrix.Rotation(3*e*w,4,'Z')@Matrix.Scale(1-.45*max(0,e-.7)/.3,4))
        cam(t,1.50,lambda:LK((.60-t*.2,2.55,8.2-t*.25),(.0,1.72,1.0),43,-.05+.04*t,focus=(0,1.7,1.6),f=5),lambda:LK((-.55+v*.16,2.75,7.3-v*.22),(.0,1.72,1.2),41,.05-.04*v,focus=(0,1.6,1.7),f=4.5))
    return f
# 16 --- your parcel is almost here
@shot(3.6)
def near():
    S=top6(seed=12,n=120,clear=1.7,fw=2.0);n,P=ren6(lan=1);light6(1.0,640);T=Tueng();h=Horde(14);OR=LT_(0,(0,0,0),(0,1,0),(1,.60,.24),.3);NF=[ntag(x,P.R,.50) for x in('อิน','ฟ้า','ฝน')];[(pos(g,x,1.36,.10*q),rot(g,0,0,r_)) for g,x,q,r_ in zip(NF,(-.36,.30,.62),(1,1,-1),(.5,-.5,-.9))];k0=[0]
    def f(t,u):
        A=t<1.85;v=max(0,t-1.85);S['tick'](t);P.sway(t,.05,6);eaters(h,t,-5.0,creep=.6);use(n,0,0,0,0);tags(1,n);m1=mv(104,t,.55);m2=1.35*mv(105,t,.60);lk=ss(.30,.55,t);sh=ss(1.95,2.1,t);pose(n,torso=(.04-.05*sh,-.12*lk*(1-sh),.02*sin(t*5)),head=(.0+.04*sin(t*3)-.10*sh,.55*lk*(1-sh)+.10*sh+.16*sin(t*13)*ss(2.1,2.3,t)*(1-ss(2.9,3.2,t)),.06*lk));fst(n,-.28,1.2,0,lead=.2);both(n,.52+.14*sh,.28+.50*sh,.72);mlook(n,eye=1.1+.45*sh,brow=-.6,browY=.9+.4*sh,smile=-.15-.35*sh,mouth=m2,lx=.75*lk*(1-sh)+.2*sh);po=ss(.02,.26,t)
        x,y,z=.98,2.55+.06*sin(t*3)-1.2*(1-po),1.45;T.set(x,y,z,-.38+.12*sin(t*2),.98*po,m1,1-.9*bump(1.3,1.44,t)-.9*bump(2.6,2.74,t),.25*sin(t*6),.10*sin(t*3),0,(.9+.7*sin(t*9)*(t<1.9),.9+.7*sin(t*9)*(t<1.9)),1+.06*sin(t*10)*(m1>0)+.25*bump(.1,.4,t));put(OR,(x+.1,y+.2,z+1.3),(x-1.0,y-.2,z-.6));OR.data.energy=30*po
        cam(t,1.85,lambda:LK((.45-t*.12,2.30,7.5-t*.28),(.34,2.24,1.0),41,-.03+.02*t,focus=(.2,2.3,1.6),f=3.4),lambda:LK((.06+v*.12,2.25,6.9-v*.22),(.34,2.22,1.0),40,.03-.02*v,focus=(0,2.2,1.6),f=2.8))
    return f
# 17 --- no
@shot(2.2)
def nope():
    S=top6(seed=12,n=120,clear=1.7,fw=2.0);n,P=ren6(lan=1);K=light6(1.0,640);T=Tueng();OR=LT_(60,(.5,2.9,4.2),(0,2.2,1.4),(1,.60,.24),.4);w=Wolf();RD=LT_(0,(0,8,-8),(0,2.4,1.4),(1,.22,.14),2.5)
    def f(t,u):
        S['tick'](t);P.sway(t,.04,6);m1=mv(106,t,.60);gl=ss(1.05,1.45,t);use(n,0,0,0,0);tags(1,n);pose(n,torso=(-.02,0,.01*sin(t*25)*gl),head=(-.02-.06*gl,.30-.22*gl,.05));fst(n,-.62,.95,.1,lead=.1);both(n,.56,.60,.72);mlook(n,eye=1.25+.3*gl,brow=-.7,browY=1.2,smile=-.45,mouth=.06+.10*gl,lx=.7-1.3*gl,ly=.3*gl);sk=sin(t*15)*ss(.25,.35,t)*(1-ss(.95,1.1,t))
        T.set(.52,2.22+.05*sin(t*3),2.45,-.10+.35*sk,1.12,m1,1-.9*bump(1.2,1.34,t),.22*sin(t*6),.04*sin(t*3),0,(.5,.5),1+.05*sin(t*9)*(m1>0))
        K[0].data.energy=640*(1-.55*gl);RD.data.energy=900*gl;w.set(-.5,-9.5+6.9*ss(.95,1.85,t),-11.5,.04,2.0,neck=(.20,0),hd=(.22,0,.03*sin(t*9)),jaw=.15+.15*ss(1.5,2,t),eye=ss(1.25,1.5,t),brow=.2,t=t,smoke=0)
        LK((.10-.05*u,2.05-.35*ss(.9,1.7,t),7.5-.4*u),(.02,2.42+.85*ss(.9,1.7,t),.5),42+7*ss(.9,1.7,t),-.03+.04*u,focus=(.1,2.2,2.0),f=4)
    return f
# 18 --- as big as a house
@shot(2.8)
def wolf():
    S=top6(seed=12,n=120,clear=1.7,fw=2.0);n,P=ren6(lan=1);light6(1.0,600);w=Wolf();RD=LT_(0,(0,5,-3),(0,3,1.4),(1,.24,.16),2.5);MF=LT_(700,(-5,9,2),(0,8,-7),(.74,.70,1),2.5);L=S['L'];FL=[inst(L[i%len(L)],s=.9) for i in range(16)];R=random.Random(8);FV=[(R.uniform(-3.4,3.4),R.uniform(1,7),R.uniform(-5,-2),R.uniform(-1,1)) for _ in FL];DS=[DUST(40,5+i,(0xb8b0e8,0x8a80c8,0xe0d8ff),.13,6) for i in range(2)];h=Horde(10)
    def f(t,u):
        A=t<1.40;v=max(0,t-1.40);S['tick'](t,2);P.sway(t,.12,12);r=ss(.0,.75,t);ro=ss(.10,.35,v)*(1-ss(1.15,1.4,v));RD.data.energy=420*r;sh=.05*sin(t*61)*ro;use(n,0,0,0,0);tags(1 if A else 0,n);[h.set(i,(-1)**i*(2.3+.55*(i//2)),-.2,-2.2-.8*(i%3)-.0,(-1)**i*(.5+1.6*ss(.6,1.0,t)),t+i,.3+.7*ss(.7,1,t),1.0) for i in range(10)]
        if A:pose(n,torso=(.02-.10*ss(.5,.9,t),0,sh),head=(-.05-.25*ss(.55,.95,t),.95*ss(.20,.50,t),0));fst(n,-.05,2.3,0,lead=.2);both(n,.60,.45,.6);mlook(n,eye=1.5,brow=-.8,browY=1.3,smile=-.5,mouth=.12+.3*ss(.6,.9,t),lx=.9*ss(.1,.3,t))
        else:pose(n,torso=(.20,0,sh),head=(-.35,0,0));use(n,0,0,0,PI);fst(n,-.55,2.5,PI,lead=.3);both(n,.55,1.35,.45);mlook(n)
        L0=((.55,.5,-.1),(.25,.35,0),(-.1,.5,0),(.1,.3,0));w.set(.35,-7.0+6.6*r,-8.2+1.0*r+.5*ss(0,1,v),-.04,1.72,bob=-.10+.05*sin(t*4),pitch=.10*(1-r)-.05*ro,neck=(.30-.15*ro,0),hd=(.28-.22*ro+.04*sin(t*3),-.04,.05*sin(t*2.2)+sh),jaw=.10+.75*ro,eye=1.0+.15*ro,brow=.25,legs=L0,tail=(.1,.0),ear=.9*ro,t=t)
        for i,(o,(x,y,z,q)) in enumerate(zip(FL,FV)):k=ss(.45,.8,t)*(1-ss(1.3,1.4,t)) if A else ro;a=max(0,t-.45) if A else v;o.scale=(max(.001,.9*min(1,k*3)),)*3;pos(o,x+q*a*2,(y*.6+3.2*a-3.5*a*a if A else y+.4*sin(a*5+i)),z+(a*2.0 if A else a*4.5));rot(o,a*3*q,a*4,a*5*q)
        for i,Q in enumerate(DS):Q.tick(max(0,t-.3)*1.2,(-1)**i*1.8,.2 if t>.3 else -60,-4.5,2.0)
        cam(t,1.40,lambda:LK((1.15-t*.4,1.05+.1*t,9.8-t*.5),(.05,4.25+.55*r,-3),55,-.07+.05*t,focus=(0,2.2,2.6),f=9),lambda:LK((-.35+v*.2,2.05,8.6-v*.5),(.20,6.55,-4),50,.05-.05*v+.01*sin(t*70)*ro,focus=(0,7,-4),f=7))
    return f
