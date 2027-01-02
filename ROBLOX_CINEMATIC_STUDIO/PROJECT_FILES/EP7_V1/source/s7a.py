"""EP.7 first part: the claw goes home, the way out appears, and the small print."""
from h7 import *
from world5 import _rm
def spike(m,p,a,h=.55,r=.10):
    """one point of a four pointed twinkle"""
    o=prism(4,r,.004,0,h,m,0,0,p,0);o.rotation_mode='XYZ';o.rotation_euler=(0,a,0);return o
def shk(t,t0,k=.10,d=7):
    q=t-t0;return k*math.exp(-d*q)*sin(q*62) if q>0 else 0
def flung(w,x,y,z,q,sc=1.05,yaw=-.1,**k):
    """thrown backwards, belly and paws toward the lens"""
    L=[(1.25+.45*sin(q*19+i*1.7),.45+.3*sin(q*15+i),-.3,(-.35,.35,-.25,.25)[i]) for i in range(4)];k.setdefault('hd',(.35+.15*sin(q*17),0,.2*sin(q*11)));w.set(x,y,z,yaw,sc,bob=0,pitch=-1.0,neck=(.75,0),jaw=.75+.1*sin(q*23),eye=1.5,brow=-.5,legs=L,tail=(.9,.3*sin(q*13)),ear=1.0,t=q*2,smoke=0,**k)
def pack_on(G,x=-.95,z=2.0,yaw=.35):pos(G,x,-.02,z);rot(G,-.05,yaw,0)
# 1 --- return to sender
@shot(3.0)
def back():
    S=lane();n=ren();belt(n);straps(n);L=LR(rev=0);w=Wolf();G,TG=frontpack();B=LBox();OR=orange(120);R=Ring7(3);R2=Ring7(2,0xfff0d0,3);CL=Claws7();FB=LT_(0,(0,2.2,.2),(.6,2.6,-5),(1,.62,.26),.6);HT=1.72
    def f(t,u):
        A=t<1.40;S['tick'](1.0 if t<1.4 else t);S['smash'](t,[2.62,9e9,9e9,9e9,9e9]);use(n,0,0,0,0);tags(1,n);pack_on(G);mo=1.3*mv(119,t,.58);ap=ss(.02,.34,t);op=ss(1.44,1.58,t);rc=bump(1.44,2.2,t)
        pose(n,torso=(-.06-.20*rc,0,.012*sin(t*37)),head=(-.02+.06*rc,.04*sin(t*2),.05));fst(n,-.05,1.5,0,lead=.16);both(n,.66,.36+.05*rc+.02*sin(t*3),.98-.10*rc);mlook(n,eye=.06+1.25*ss(.40,.54,t)-.9*bump(1.44,1.72,t),brow=-.6,browY=1.1,smile=-.2+.25*ss(.6,.9,t),mouth=max(mo,.04),ly=-.25*(1-ss(1,1.3,t)),lx=.1,wet=.4);OR.data.energy=34+46*ap;FB.data.energy=1500*op*(1-.6*ss(2.1,2.8,t))
        if t<HT:
            frozen(w)
            if A:w.G.location.z+=.62;w.G.location.x+=.30
        else:q=t-HT;flung(w,.95-.3*q,.35+3.1*q-2.0*q*q,-4.3-9.5*q,q)
        v=t-1.50;k=ss(0,.20,v);CL.set(.05+.9*k,1.75+1.3*k,2.3-6.2*k,.35+1.0*k,.5,0,0<v<.30);R2.set(.9,3.0,-3.8,t,HT,.5,4.6)
        f.q=max(0,t-1.44);f.op=op;f.ap=ap*(1-ss(2.3,2.6,t))
        cam(t,1.40,lambda:LK((.34-t*.14,2.62,7.3-t*.40),(.10,2.22,.6),44,-.03+.02*t,focus=(0,1.9,1.7),f=5.5),lambda:LK((-2.35+.25*v,1.45+shk(t,HT,.13),7.4+.25*v),(.55+shk(t,HT,.16),2.55+.5*ss(.2,1.2,v),-3.5),51,.07-.05*v,focus=(0,2.2,0),f=10))
        R.set(.0,1.55,2.7,t,1.47,.55,3.4)
    def tk(t):p=T_(n,0,.46,1.28)();B.set(p.x,p.z,-p.y,0,.02+.80*f.ap,f.op,t,-.0,.03*sin(t*9),f.q)
    LATE.append(tk);return f
# 2 --- five walls
@shot(2.6)
def fly():
    S=lane(back=1);n=ren();belt(n);straps(n);L=LR();w=Wolf();H=[.14,.40,.66,.92,1.18];DS=DUST(46,6,(0xd8d0f0,0xffe2b0,0xffffff),.12,7);ty=inst(S['L'][5],s=.80);cl=S['L'];R=random.Random(3);FL=[inst(cl[i%len(cl)],s=R.uniform(.4,.7)) for i in range(8)];PF=Ring7(2,0xffe0b0,1.4,.02);MK=LT_(0,(0,5,0),(0,2,-9),(.86,.88,1),2.4)
    def f(t,u):
        A=t<1.40;v=max(0,t-1.40);L.on(A);S['tick'](t,-4 if A else 1);z=-10.5-18.5*min(t,1.45);S['smash'](t,H)
        if A:
            use(n,0,-60,0,0);pos(n['root'],0,-60,0);tags(0,n);flung(w,.25*sin(t*5),-.95+.35*sin(t*9),z,t,1.0,0);MK.data.energy=1900;put(MK,(-2.6,5.6,z+9),(0,2.4,z));i=min(4,int(max(0,t-.14)/.26));zb=(-13,-18,-23,-28,-33)[i];DS.tick(max(0,(t-.14)%.26)*3.2,0,1.2,zb+1,1.2)
            for o in FL:pos(o,0,-60,0)
            pos(ty,0,-60,0);PF.set(0,2.4,zb+.6,t,H[i],.34,4.5);sh=sum(shk(t,h,.16,9) for h in H)
            LK((.9-.5*t+sh*.6,3.0+sh,z+12.5),(.1+sh,2.35,z),52,.06-.07*t+sh*.2,focus=(0,2,z),f=10)
        else:
            MK.data.energy=0;pos(w.G,0,-80,0);use(n,0,0,0,PI);tags(v<.50,n);DS.tick(0,0,-60,0,1);PF.set(0,-60,0,0,9);c=ss(.58,.68,v);d=bump(.66,.95,v);pose(n,torso=(-.10+.14*d,0,.01*sin(t*40)*(1-c)),head=(-.05+.20*d,.06*sin(t*3),.10*c));fst(n,0,1.2,PI,lead=.16);both(n,.62,.45,.55);mlook(n,eye=1.45-.9*bump(.60,.80,v)-.5*bump(1.0,1.12,v),brow=-.7,browY=1.3,smile=-.15,mouth=.42-.2*c+.05*sin(t*5),ly=.5*ss(.8,1.0,v),lx=.1*sin(t*3))
            for i,o in enumerate(FL):q=v*1.1+i*.13;q%=1.25;pos(o,-2.6+.75*i+.2*sin(i),5.6-5.0*q*q,2.1+.5*(i%3));rot(o,4*q+i,3*q,2*q)
            f.v=v
            LK((.42-v*.20,2.25,-5.4+v*.25),(.0,2.30,1.2),40,.03-.03*v,focus=(0,2.2,1.0),f=4.5)
        f.A=A
    def tk(t):
        if f.A:return
        v=f.v;bpy.context.view_layer.update();h=n['head'].matrix_world;top=h@V((0,0,1.02));y=max(0,3.4*(.66-v)) if v<.66 else .22*abs(sin(min(PI,(v-.66)*9)))*(v<1.02);lie(ty,Matrix.Translation(top+V((0,0,y)))@Matrix.Rotation(PI-.15+.1*sin(v*9),4,'Z')@Matrix.Rotation(.2*(1-min(1,v/.66)),4,'X')@Matrix.Scale(.80,4))
    LATE.append(tk);return f
# 3 --- a door made of light, and it is closing
@shot(3.0)
def gate():
    S=lane(back=1);S['clear']();n,P=ren6();L=LR();DS=DUST(60,5,(0xd8d0f0,0xffe2b0,0xffffff),.10,8);GL=LT_(0,(0,3.4,-7),(0,1.8,1),(1,.70,.36),2.0);w_=_rm('fog7',0xcfc4ff,1,emit=.25,alpha=.5)
    def f(t,u):
        A=t<1.70;v=max(0,t-1.70);L.on(A,1,1.6);S['tick'](t,-3 if A else 1);S['gate'].op(1-.05*t);P.sway(t,.03,4);use(n,0,0,0,PI);tags(1,n);DS.tick(.3+t*.9,0,.2 if A else -60,-6,1.6);op=ss(.3,1.1,t);mo=1.35*mv(120,t,.6)
        if A:pose(n,torso=(-.03,0,0),head=(-.06,.10*sin(t*1.5),0));fst(n,-.35,1.2,PI,lead=.22);both(n,.62,.10+.5*ss(.9,1.4,t),.30);mlook(n);GL.data.energy=0
        else:up=ss(.12,.34,v);pose(n,torso=(.06*up,0,0),head=(-.04-.05*up,.02,.05*sin(t*3)));fst(n,0,1.2,PI,lead=.2);hand(n,'R',lambda:T_(n,-.55,.3,.5)().lerp(T_(n,-.72,1.02,1.15)(),up),(1,-.3,-.2));hand(n,'L',lambda:T_(n,.62,.30,.50)(),(1,-.4,-.2));mlook(n,eye=1.3,brow=.1,browY=1.2,smile=.45+.2*up,mouth=max(mo,.10),ly=.1);GL.data.energy=420
        cam(t,1.70,lambda:LK((1.15-t*.30,1.75+.15*t,7.6-t*.45),(.10,2.15+.25*t,-9),45,-.04+.03*t,focus=(0,2.5,-14),f=14),lambda:LK((.55-v*.22,2.10,-5.0+v*.30),(.02,2.16,1.1),39,.04-.03*v,focus=(0,2.2,1.0),f=4))
    return f
# 4 --- one star
@shot(3.0)
def star():
    S=lane(back=1);S['clear']();n,P=ren6();L=LR();w=Wolf();T=Tueng();SC=starcard(1,None,1.42);MK=LT_(0,(0,5,0),(0,2,-9),(.86,.88,1),2.4);ty=inst(S['L'][2],s=.95);Q=[Num(['?'],1.2,0xb060ff) for _ in range(2)];DS=DUST(40,5,(0xd8d0f0,0xffe2b0),.11,6);Z0=-15.0;J=[inst(S['L'][i%len(S['L'])],-3+.75*i,.0,Z0+2.1+.35*(i%2),.1,.5*i,.1,1.25) for i in range(9)]
    def f(t,u):
        A=t<1.15;v=max(0,t-1.15);L.on(A,1 if A else 1.45);S['tick'](t,-4 if A else 1);S['gate'].op(.85);up=ss(.05,.28,t);se=ss(.50,.62,t);lp=ss(.78,1.15,t);cr=bump(.64,.84,t);f.A=A
        if A:
            use(n,0,0,0,PI);tags(1,n);P.sway(t,.02,4);pose(n,head=(-.05,-.1,0));fst(n,-1.15,-4.2,PI,lead=.2);both(n,.6,.4,.4);mlook(n);pos(T.G,0,-60,0);pos(SC,0,-60,0);MK.data.energy=1900;put(MK,(-2.6,6.0,Z0+9.5),(.2,3.0,Z0))
            w.set(.35+1.7*lp,-2.3+2.1*up+8*lp*lp-.5*cr,Z0-1.0*lp,.02+.9*lp,1.20,bob=-.3-.5*cr,pitch=-.15-.6*lp,neck=(.35+.15*se,.10*sin(t*9)*(1-se)),hd=(.10+.15*se,.05,.28*sin(t*11)*(1-se)),jaw=.28,eye=.55+.9*se,brow=-.9,lx=.35*sin(t*14)*(1-se),legs=((.3+lp,.5,0),(.4+lp,.6,0),(-.2-.6*lp,.5,0),(-.1-.6*lp,.5,0)),ear=.2+1.2*se,t=t,smoke=0);DS.tick(t*1.5,0,.6,Z0+1,1.5)
            for i,q in enumerate(Q):a=t*6+i*PI;q.at(0,.35+1.5*math.cos(a),7.3+.25*sin(a),Z0+1.2+.9*sin(a),.9*(1-se)*up) if se<.95 else q.off()
        else:
            MK.data.energy=0;[q.off() for q in Q];pos(w.G,0,-80,0);DS.tick(0,0,-60,0,1);pos(ty,0,-60,0);use(n,0,0,0,PI);tags(1,n);P.sway(t,.03,4);m1=mv(121,t,.58);lk=ss(.1,.3,v);pose(n,torso=(.02,.10*lk,0),head=(.02,.34*lk,-.10*ss(.8,1.1,v)));fst(n,.78,1.2,PI,lead=.15);both(n,.60,.20,.40);mlook(n,eye=1.15-.35*ss(.9,1.2,v),brow=-.2,browY=.9,smile=-.35*ss(.5,.9,v)+.1,mouth=.06,lx=-.8*lk,ly=-.1)
            T.set(-.60,2.35+.06*sin(t*3),.15,PI+.18,.95,m1,1-.9*bump(1.1,1.24,v),.22*sin(t*6),.06*sin(t*3),0,(.5+.15*sin(t*6),.5+.15*sin(t*6)),1+.05*sin(t*9)*(m1>0));ps=ss(.05,.25,v);pos(SC,-.56,1.66+.05*sin(t*3),-.25);rot(SC,.05,PI+.12,.04*sin(t*3));SC.scale=(max(.01,ps),)*3
        cam(t,1.15,lambda:LK((1.3-t*.5,2.3,Z0+13.8-t*.6),(.05,3.2+1.4*lp,Z0),49,.04-.05*t,focus=(0,3,Z0+1),f=12),lambda:LK((-.25+v*.16,2.15,-5.6+v*.28),(-.15,2.12,1.0),44,-.03+.02*v,focus=(0,2.1,.6),f=5))
    def tk(t):
        if f.A:bpy.context.view_layer.update();m=w.H.matrix_world;lie(ty,m@Matrix.Translation(V((.1,-.1,.80)))@Matrix.Rotation(.25,4,'Y'))
    LATE.append(tk);return f
# 5 --- did i do that
@shot(2.6)
def me():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);T=Tueng();SP=blocky.Cubes(34,.35,1.1,(0xff9a2a,0xffe0a0,0xffffff),3,.030,6);OR=LT_(0,(.0,1.5,3.1),(0,1.9,1.2),(1,.56,.20),.5)
    def f(t,u):
        S['tick'](t);S['gate'].op(.84-.02*t);P.sway(t,.03,4);use(n,0,0,0,0);tags(1,n);mo=1.35*mv(122,t,.56);lk=ss(1.85,2.15,t);pose(n,torso=(.05,0,.01*sin(t*2)),head=(.13-.14*lk,.10*sin(t*1.7)*(1-lk)+.34*lk,.05*sin(t*2.3)));fst(n,-.12,1.2,0,lead=.14);r=.10*sin(t*3.1);hand(n,'L',lambda:T_(n,.34+.04*r,.66+.3*r,.92)(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.34-.04*r,.66-.3*r,.92)(),(1,-.5,-.2));mlook(n,eye=1.25-.9*bump(1.55,1.68,t),brow=-.45,browY=1.1,smile=.05,mouth=max(mo,.04),ly=-.75*(1-lk),lx=.8*lk+.35*sin(t*3.1)*(1-lk));OR.data.energy=46+16*sin(t*7)
        T.set(1.0,2.55+.07*sin(t*3)-.10*abs(sin(t*7))*lk,.1,-.30,.85,0,1-.9*bump(.9,1.04,t),.22*sin(t*6),.05*sin(t*3),.28*abs(sin(t*6.5))*lk,(.7+.3*sin(t*5),.7+.3*sin(t*5)));f.t=t
        LK((.34-.24*u,2.02,6.2-.75*u),(.12,2.04,.9),40,-.03+.04*u,focus=(0,2.0,1.5),f=4)
    def tk(t):p=T_(n,0,.72,.98)();SP.tick(t*1.2,p.x,p.z,-p.y,1)
    LATE.append(tk);return f
# 6 --- nine hundred pages
@shot(3.2)
def terms():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);T=Tueng();SC=Scroll7(1.9);I=[Imp() for _ in range(3)];hd=film.card(1.5,1.9,ptx7('th2',512,648,lambda dr:(termpic(dr)),emit=.34),0,-60,0);DS=DUST(30,3,(0xffe2b0,0xffffff),.08,4);Hh=.0
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t,0);S['gate'].op(.80-.02*t);P.sway(t,.03,4);m1=mv(123,t,.58);use(n,0,0,0,0);tags(1,n)
        if A:
            d=ss(.85,1.15,t);pose(n,torso=(.02+.06*d,0,0),head=(.02+.22*d,.34-.05*d,-.06));fst(n,-.92,1.0,.25,lead=.15);both(n,.56,.16,.42);mlook(n,eye=1.15+.3*d,brow=-.3,browY=1.0,smile=-.05-.2*d,mouth=.06+.16*d,lx=.75*(1-.3*d),ly=.1-.7*d)
            T.set(.56,2.72+.06*sin(t*3),1.4,-.22,1.05,m1,1-.9*bump(.55,.69,t),.22*sin(t*6),.06*sin(t*3),0,(1.1-.5*d,1.1-.5*d),1+.05*sin(t*9)*(m1>0));h=.10+.90*ss(.05,.18,t)*.18+.82*d;hd.scale=(1,1,max(.05,h));pos(hd,.56,2.34-.95*h+.02*sin(t*3),1.75);hd.rotation_euler=(.0,0,-.12);SC.set(.72,-60,0) if 0 else pos(SC.R,.56,2.34-1.9*h-.05,1.80);SC.R.scale=(.78,.42,.42);SC.R.rotation_euler=(t*9*d,0,0);[pos(e,0,-60,0) for e in SC.P];[i.set(0,-60,0) for i in I];DS.tick(0,0,-60,0,1)
        else:
            pos(hd,0,-60,0);pos(T.G,0,-60,0);d=1.0+15.5*v+5*v*v;SC.R.scale=(1,1,1);SC.set(.55,1.4,d);use(n,0,0,0,PI);pose(n,torso=(.0,0,0),head=(-.10,-.16*ss(0,.4,v),.0));fst(n,-1.25,2.3,PI,lead=.2);both(n,.60,.3+.15*sin(t*4),.40);mlook(n)
            for j,i in enumerate(I):
                z=(-5.5,-10.0,-15.5)[j];x=(.45,.75,.30)[j];fl=ss(0,.07,d-abs(z-1.4)+.25) if d>abs(z-1.4)-.25 else 0;i.set(x,.07*fl,z+1.2*v*(1-fl),0,1.25,1-.90*fl,open=.8-.5*fl,arm=(2.4*(1-fl)+1.5*fl,2.2*(1-fl)+1.5*fl),az=(.3+1.1*fl,.3+1.1*fl),leg=(.7*sin(t*16)*(1-fl),-.7*sin(t*16)*(1-fl)),t=t,eye=1.1)
            DS.tick(v*2,.55,.1,1.4-d,1.2)
        cam(t,1.60,lambda:LK((.20-t*.10,2.25,7.4-t*.30),(.02,2.12,.8),43,-.03+.02*t,focus=(0,2.1,1.3),f=5),lambda:LK((1.15-v*.25,4.3-.5*v,8.8-v*.6),(.10,1.45,-5.5),47,-.05+.04*v,focus=(0,1,-5),f=14))
    return f
# 7 --- is there a short version
@shot(2.6)
def short():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);h=Horde(13);a,b=Imp(),Imp();DS=DUST(30,4,(0xd8d0f0,0xffffff),.08,6);WD=blocky.Cubes(20,1.5,2,(0xffffff,0xc8d8ff),9,.03,9)
    def f(t,u):
        A=t<1.0;v=max(0,t-1.0);S['tick'](t,0);S['gate'].op(.76);P.sway(t,.10,9);use(n,0,0,0,0);mo=1.4*mv(124,t,.62)
        if A:
            pos(n['root'],0,-60,0);use(n,0,-60,0,0);tags(0,n);a.set(0,-60,0);b.set(0,-60,0)
            for i in range(13):r=i//5;c=(i%5-2)*1.25+.4*(r%2);q=max(0,t-.16*(i%4)-.1*r);hp=(q*2.0)%1;h.set(i,c*(1+.15*q),.0+1.7*math.sin(PI*hp)*ss(0,.2,q),-10.5-2.2*r+7.6*q,0,t,1,1.25,-.25+.5*hp,.2*sin(i+t*3),1)
            DS.tick(t*1.5,0,.1,-6+5*t,1.4);LK((.5-.35*t,1.05,5.2-.5*t),(.05,1.75,-5),52,.06-.08*t,focus=(0,1.5,-5),f=9)
        else:
            k=ss(.12,.26,v)*(1-ss(.92,1.22,v));q=(v-.02)/.62;q2=(v-.55)/.62;use(n,0,0,0,0);tags(1,n);kneel(n,0,1.3,0,1.15*k) if k>.01 else fst(n,0,1.3,0,lead=.1);pose(n,torso=(.18+.34*k,0,.03*sin(t*19)*k),head=(-.06-.20*k,.05*sin(t*5),.04));both(n,lerp(.62,.50,k),lerp(.5,1.50,k),lerp(.5,.10,k),(1,.1,-.4));mlook(n,eye=1.35-.5*k*bump(.15,.5,v),brow=-.5,browY=1.1,smile=.1,mouth=max(mo,.12),ly=.35*k)
            for J_,Q_,x0,x1,y in((a,q,-3.2,3.3,2.45),(b,q2,3.3,-3.2,2.60)):
                if 0<Q_<1:J_.set(lerp(x0,x1,Q_),y+1.0*math.sin(PI*Q_)-.3,1.2 if J_ is a else .6,(1.25 if x1>x0 else -1.25),1.0,1,.35,0,hd=(.1,0,0),open=1.0,eye=1.3,brow=.5,arm=(2.4,2.5),az=(.3,.3),leg=(-.9,.9),ear=.3,t=t)
                else:J_.set(0,-60,0)
            for i in range(13):r=i//6;c=(i%6-2.5)*1.15+.4*(r%2);h.set(i,c,0,-4.6-1.5*r+.9*v,0,t,.8,1.0,.1)
            DS.tick(v*1.5,0,.1,1.2,1);LK((-.42+v*.30,1.85,7.0-v*.45),(.02,1.95-.15*k,.9),43,-.05+.05*v,focus=(0,1.9,1.5),f=6)
    return f
# 8 --- the short version
@shot(3.2)
def law():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);T=Tueng();LC=lawcard(None,1.42);a=Imp();h=Horde(9)
    def f(t,u):
        A=t<1.70;v=max(0,t-1.70);S['tick'](t,0);S['gate'].op(.72);P.sway(t,.03,5);m1=mv(125,t,.60);use(n,0,0,0,0);tags(1,n);a.set(0,-60,0)
        for i in range(9):r=i//5;c=(i%5-2)*1.35+.4*(r%2);h.set(i,c,0,-7.0-1.6*r+.4*t,0,t*.5,.25,1.05,.1)
        if A:
            pose(n,torso=(.06,0,0),head=(-.02,.30,-.05));fst(n,-1.02,.9,.2,lead=.12);both(n,.56,.14,.40);mlook(n,eye=1.2,brow=-.1,browY=.9,smile=.05,mouth=.05,lx=.75,ly=-.1);ps=ss(.02,.20,t);T.set(.56,3.22+.05*sin(t*3),1.25,-.15,.98,m1,1-.9*bump(1.2,1.34,t),.22*sin(t*6),.06*sin(t*3),0,(-.5,-.5),1+.05*sin(t*9)*(m1>0));pos(LC,.58,1.90+.04*sin(t*3),1.35);rot(LC,-.04,-.14,.025*sin(t*2.5));LC.scale=(max(.01,ps+.10*bump(.1,.35,t)),)*3
            LK((.12-t*.08,2.2,7.2-t*.34),(-.04,2.22,.8),45,-.03+.02*t,focus=(.1,2.1,1.3),f=5)
        else:
            pos(LC,0,-60,0);T.set(-1.35,2.75+.05*sin(t*3),.2,.3,.70,m1,1,.22*sin(t*6),0,0,(.7,.7));fi=ss(.25,.55,v);pose(n,torso=(.02,-.22*fi,0),head=(.10*ss(0,.25,v)*(1-fi),.25*fi-.04,.0));fst(n,-.55,1.2,.35,lead=.35,y=0);hand(n,'R',lambda:T_(n,-.50,.20,.50)().lerp(T_(n,-.50,.92+.02*sin(t*30),.55)(),fi),(1,-.5,-.3));hand(n,'L',lambda:T_(n,.52,.20,.50)().lerp(T_(n,.35,.66,.85)(),fi),(1,-.5,-.2));mlook(n,eye=1.1,brow=.55*fi-.1,browY=.5,smile=.28*fi,mouth=.05,lx=.55*fi,ly=-.5*(1-fi))
            a.set(1.20,0,.9-.5*(1-ss(0,.4,v)),-.85,1.02,1,open=.35+.15*sin(t*5),eye=1.1,brow=.45,arm=(.9+.3*sin(t*6),.9+.3*sin(t*6+1)),leg=(.2,-.2),hd=(-.1,0,.08*sin(t*3)),t=t)
            LK((.30-v*.14,1.95,7.3-v*.30),(.12,1.98,.8),43,.03-.03*v,focus=(0,1.9,1.3),f=5)
    return f
# 9 --- a pillow
@shot(3.0)
def punch():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);a=Imp();h=Horde(9);R=Ring7(2,0xffffff,1.2,.02);PF=DUST(16,2,(0xffffff,0xd8d0f0),.06,2);Q=Num(['?'],.95,0xb060ff);HT=.58
    def f(t,u):
        A=t<1.55;v=max(0,t-1.55);S['tick'](t,0);S['gate'].op(.68);P.sway(t,.05,7);use(n,0,0,0,0);tags(1,n);wu=ss(.05,.38,t);th=ss(.46,HT,t);hit=t-HT;bn=math.exp(-5*max(0,hit))*(hit>0);rt=ss(.15,.45,v);pt=ss(.50,.80,v)
        pose(n,torso=(.05+.16*th*(1-rt),-.40*wu+.72*th-.20*rt,0),head=(.02,.30*wu-.50*th+.20*rt+.10,0));fst(n,-1.02,1.1,.58,lead=.40)
        hand(n,'R',lambda:T_(n,-.55,.75,.55)().lerp(T_(n,-.85,1.0,.0)(),wu).lerp(a.H.matrix_world@V((-.16,-.44,.34)),th).lerp(T_(n,-.35,.45,.60)(),rt).lerp(a.H.matrix_world@V((-.05,-.05,.84+.05*abs(sin(t*9)))),pt),(1,-.3,-.3));hand(n,'L',lambda:T_(n,.38,.62,.72)(),(1,-.5,-.2));mlook(n,eye=1.15+.3*ss(0,.1,hit),brow=.6*(1-ss(.1,.35,hit))-.5*ss(.1,.35,hit),browY=.5+.6*ss(.1,.35,hit),smile=.15-.3*ss(.1,.4,hit),mouth=.30*th*(1-ss(.1,.4,hit))+.05,lx=.35,ly=-.2)
        lk=ss(.40,.60,hit);a.set(.72+.10*bn*sin(hit*30),0,1.1,-1.10+.9*ss(.0,.2,v),1.12,1-.20*bn*abs(math.cos(hit*17)),-.06*bn,.10*bn,hd=(.03,(.35*lk)*(1-ss(.0,.2,v)),.10*bn-.18*ss(.35,.6,v)),open=.35-.20*ss(.1,.3,hit),eye=1.25-1.0*bump(.55,.68,v)-.3*pt,lx=.9*lk*(1-ss(0,.25,v))+(-.9)*ss(0,.25,v)*(1-pt),ly=-.2,brow=.3-.8*ss(.1,.4,hit),arm=(.15,.15),leg=(.08,-.08),ear=.3*bn+.3*pt,tail=.3*sin(t*9)*pt,t=t)
        for i in range(9):r=i//5;c=(i%5-2)*1.35+.4*(r%2);h.set(i,c,0,-5.6-1.6*r,-c*.06,t*.3,.08,1.05,.02)
        R.set(.30,1.55,1.6,t,HT,.35,.9);PF.tick(max(0,hit)*1.2,.35,1.35 if hit>0 else -60,1.5,.5);k=ss(.55,.68,hit)*(1-ss(.9,1.0,hit)) if A else ss(.30,.42,v)*(1-ss(.62,.72,v));Q.at(0,.75,2.75,1.2,k) if k>.02 else Q.off()
        cam(t,1.55,lambda:LK((.10-t*.08,1.85,7.4-t*.26),(-.08,1.90,.8),44,.03-.02*t,focus=(0,1.7,1.2),f=5),lambda:LK((.75-v*.10,1.55,5.6-v*.25),(.42,1.52,1.0),38,-.03+.03*v,focus=(.5,1.4,1.4),f=4))
    return f
# 10 --- we never hit first
@shot(2.4)
def sorry():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);a=Imp();h=Horde(9);T=Tueng()
    def f(t,u):
        S['tick'](t,0);S['gate'].op(.65);P.sway(t,.05,6);m1=mv(126,t,.60);use(n,0,0,0,0);tags(1,n);b=ss(.45,.80,t)*(1-ss(1.45,1.8,t));pose(n,torso=(.06+.42*b,0,0),head=(.04+.20*b,.25*(1-b),-.06));fst(n,-1.0,.9,.55,lead=.12);both(n,.50,.22,.55);mlook(n,eye=1.1-.9*b,brow=-.6,browY=1.1,smile=-.05,mouth=.06,lx=.5,ly=-.2)
        a.set(1.05,0,.9,-.55,1.05,1,.0,0,hd=(-.02-.1*b,-.15,.14*sin(t*2)),open=.20,eye=1.1-.9*bump(1.2,1.33,t),lx=-.6,ly=.2+.3*b,brow=-.15,arm=(1.35,1.35),az=(-.55,-.55),leg=(.06,-.06),ear=.1,t=t);T.set(.05,3.02+.05*sin(t*3),1.0,.04*sin(t*2),1.08,m1,1-.9*bump(1.7,1.84,t),.20*sin(t*6),.07*sin(t*4),.10*b,(1.3+.25*sin(t*9),1.3+.25*sin(t*9)),1+.05*sin(t*9)*(m1>0))
        for i in range(9):r=i//5;c=(i%5-2)*1.35+.4*(r%2);h.set(i,c,0,-5.6-1.6*r,-c*.06,t*.3,.08,1.05,.02)
        LK((-.28+.24*u,2.15,7.3-.6*u),(.02,2.16,.7),44,-.03+.03*u,focus=(0,2,1),f=5)
    return f
# 11 --- so that is how it works
@shot(3.0)
def slap():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);a=Imp();h=Horde(9);B=LBox();R=Ring7(3);R2=Ring7(2,0xffffff,1.4,.025);OR=LT_(0,(.2,2.0,4.4),(0,1.8,1),(1,.55,.20),.6);TW=Num(['?'],.1);ST=_rm('tw7',0xfff0c0,.3,emit=5);tw=empty();[spike(ST,tw,i*PI/2,.62 if i%2 else .50,.10) for i in range(4)];HT=.50
    def f(t,u):
        A=t<1.15;v=max(0,t-1.15);S['tick'](t,0);S['gate'].op(.62-.01*t);P.sway(t,.06,7);use(n,0,0,0,0);tags(1,n);mo=1.4*mv(127,t,.62);hit=t-HT;k=math.exp(-4.5*max(0,hit))*(hit>0);bx_=ss(.62,.80,t);op=ss(.90,.98,t)
        TW.off();wd=ss(.12,.34,t);sl=ss(.42,HT,t);g=max(0,t-.96);pose(n,torso=(-.04-.10*ss(.9,1.0,t)*(1-ss(1.2,1.6,t)),-.30*k-.1*(1-ss(0,.2,v)),0),head=(.02,.40-.85*k-.35*ss(.1,.3,v),.10*k));fst(n,-.85*(1-ss(0,.01,v)),1.1,.55*(1-ss(0,.01,v)),lead=.20)
        up=ss(.10,.30,v);hand(n,'R',lambda:T_(n,-.55,.30,.62)().lerp(T_(n,-.62,1.02,.85)(),up),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.55,.30,.62)().lerp(T_(n,.50,.55,.80)(),up),(1,-.5,-.2));mlook(n,eye=1.15-.95*k*(hit<.25)+.25*ss(0,.2,v),brow=-.3+.3*up,browY=1.0+.3*up,smile=-.1+.75*up,mouth=max(mo,.10*k),lx=.4*(1-up))
        if g<=0:a.set(1.02,0,1.15,-1.0,1.12,1+.08*wd*(1-sl),.10*sl,0,hd=(0,.2*wd-.3*sl,0),open=.5,eye=1.2,brow=.5,arm=(.3,1.6*wd+.2),az=(.2,1.5*wd-1.9*sl),leg=(.1,-.1),t=t,lx=-.3)
        else:a.set(1.02+.25*g,1.2*g+5.2*g-2.2*g*g,1.15-26*g,-.2,1.12*(1 if g<1.3 else .01),1.15,-1.1,g*3,hd=(-.2,0,0),open=1.0,eye=1.5,brow=-.8,arm=(2.0+.6*sin(t*25),2.0-.6*sin(t*25)),az=(.9,.9),leg=(1.0+.4*sin(t*22),1.0-.4*sin(t*22)),t=t)
        for i in range(9):r=i//5;c=(i%5-2)*1.35+.4*(r%2);h.set(i,c,0,-5.6-1.6*r,-c*.06+(.0 if g<.1 else .9*(1 if i%2 else -1)*bump(1.0,1.8,t)),t*.3,.08+.25*ss(1,1.2,t),1.05,.02)
        R2.set(-.35,2.2,1.9,t,HT,.3,1.0);OR.data.energy=30+230*bx_*(1-ss(1.5,2.4,t));f.s=(bx_*(1-ss(1.5,1.9,t)),op,max(0,t-.90));e=ss(.62,.72,v)*(1-ss(.9,1.15,v));pos(tw,1.15,6.9,-26) if e>.02 else pos(tw,0,-60,0);tw.scale=(max(.01,e*2.2),)*3;rot(tw,0,0,v*2)
        R.set(.2,1.6,2.0,t,.94,.5,3.0)
        cam(t,1.15,lambda:LK((.16-t*.10,1.95,7.3-t*.30),(.02,2.02,.9),44,-.03+.03*t,focus=(0,1.9,1.2),f=5),lambda:LK((.42-v*.20,2.0,6.3-v*.35),(.10,2.45,.9),43,.03-.03*v,focus=(0,2.1,1.3),f=5.5))
    def tk(t):p=T_(n,0,.50,.98)();B.set(p.x,p.z,-p.y,.3*(t<1.15),.01+.52*f.s[0],f.s[1],t,0,.05*sin(t*11),f.s[2])
    LATE.append(tk);return f
