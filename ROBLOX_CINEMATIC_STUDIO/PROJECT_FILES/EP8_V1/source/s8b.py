"""EP.8 part 2: half a loaf, an army of stones, and a promise somebody made in the rain."""
from s8a import *
from world5 import _rm
def heads(n,rx,ry,rz):rot(n['head'],rx,ry,rz)
# 11 --- I met a wolf as big as a house just now
@shot(3.2)
def cute():
    S=nook();L=light8(tz=.3);m=Mochi();m.gap();n,P=ren6();ST=steam(16);SP=sparkle(7,12,(0xff8aa0,0xffd0d8))
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);S['tick'](t);tags(0,n);mo=1.3*mv(149,t,.60);big=ss(.35,.75,t)*(1-ss(1.45,1.8,t));pt=ss(0,.25,v);sits(n,t,-.62 if A else -.80,1.0,.18 if A else .62)
        hand(n,'L',lambda:T_(n,.62,.25,.60)().lerp(T_(n,1.02,2.02+.05*sin(t*13),.30)(),big).lerp(T_(n,.58,.62,1.05)(),pt*(1-ss(.75,1.1,v))),(1,-.2,-.3));hand(n,'R',lambda:T_(n,-.62,.25,.60)().lerp(T_(n,-1.02,2.02-.05*sin(t*13),.30)(),big),(1,-.2,-.3));heads(n,-.04,.10+.12*sin(t*2),.06*sin(t*3.1));mlook(n,eye=1.1-.9*bump(.9,1.02,t)-.35*ss(.5,.9,v),brow=-.05,browY=.7,smile=.75,mouth=max(mo,.04),lx=.30+.3*(not A),ly=.0)
        bl=ss(.25,.6,v);m.set(.92,0,-.25,-.42,op=.34+.06*sin(t*19)*bl,eye=1.0+.15*bl,brow=lerp(.45,-.35,bl),browY=.6*bl,lx=lerp(-.7,.6*sin(t*6),bl),ly=-.3*bl,blush=bl,arm=(.3+.2*bl,.3+.2*bl),arx=(1.9*bl,1.9*bl),t=t,tong=-.2,sq=1+.03*sin(t*21)*bl,roll=.03*sin(t*9)*bl);ST(t,.92,1.28,-.35,.72,bl,1.1);SP.tick(v*1.1,.92,1.5 if bl>.5 else -60,-.1,1)
        cam(t,1.75,lambda:LK((.42-t*.12,1.30,6.0-t*.32),(.04,1.42,.5),45,-.04+.03*t,focus=(-.5,1.3,1.1),f=4.5),lambda:LK((.34-v*.16,1.42,6.5-v*.40),(.06,1.24,.3),46,.04-.03*v,focus=(.1,1.2,.9),f=5.5))
    return f
# 12 --- the whole kingdom heard it
@shot(2.4)
def growl():
    S=nook(tx=2.3,tz=-3.2);L=light8(tz=.3);m=Mochi();m.gap();n,P=ren6();R_=Ring7(3,0xffe0a0,1.3,.018);DS=DUST(50,3.4,(0xd8d0f0,0xffe2b0),.06,6);G0=[(o.location.copy(),o.rotation_euler.copy()) for o in S['ge']]
    def f(t,u):
        A=t<1.20;v=max(0,t-1.20);S['tick'](t);tags(0,n);k=ss(.30,.42,t)*(1-ss(1.95,2.3,t));j=sin(t*47)*k
        sits(n,t,-1.05,1.0,.62);heads(n,-.02,.20,.10*k);mlook(n,eye=1.05+.25*k,brow=0,browY=.5+.6*k,smile=.2,mouth=.04,lx=.7,ly=-.2);n['root'].location.z+=.03*abs(j)
        m.set(.85 if A else .75,0,-.15,lerp(-.55,.35,ss(0,.28,t)),op=.30+.03*j,eye=lerp(.55,1.15,k),brow=lerp(.3,-.5,k),browY=.9*k,lx=lerp(.8,-.6,k),ly=-.5*k,arm=(.35,.35),arx=(1.25*k,1.25*k),blush=.9*k,sq=1+.06*j,roll=.02*j,t=t,tong=-.2)
        for (l,r),o in zip(G0,S['ge']):o.location=l+V((0,0,.10*abs(sin(t*31+l.x*3))*k));o.rotation_euler=(r.x,r.y+.10*sin(t*37+l.x)*k,r.z)
        R_.set(.85,.52,.62,t,.34,.5,2.6);DS.tick(.3+t*1.3,0,4.5 if k>.05 else -60,-2.0,-.4);sh=.045*j
        cam(t,1.20,lambda:LK((.30+t*.10+sh*.5,1.15+sh,4.9-t*.28),(.56,1.02,.1),44,.05-.04*t,focus=(.6,1.0,.5),f=5),lambda:LK((-.25+v*.25+sh,2.3+sh,9.0-v*.5),(.10+sh*.5,1.95,-1.5),50,-.05+.04*v,focus=(.1,1.2,-.5),f=9))
    return f
# 13 --- half of a half
@shot(3.2)
def bread():
    S=nook();L=light8(tz=.3);m=Mochi();m.gap();n,P=ren6();H1,H2=crumb(),crumb(3);rot(H2,0,PI,0);CR=DUST(20,.5,(0xffe0a8,0xd89a4e),.028,4);WL=LT_(60,(-.2,2.2,3.2),(-.3,1.1,1.5),(1,.80,.55),.5);BRK=.92
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);tags(0,n);mo=1.3*mv(150,t,.60);sits(n,t,-.55 if A else -.78,1.0,.10 if A else .60);ps=ss(0,.35,t);br=ss(BRK-.10,BRK+.06,t)*.22;of=ss(.05,.35,v);f.ps,f.br,f.of,f.A=ps,br,of,A
        if A:[hand(n,sd,lambda q=q:T_(n,q*.60,.05,.35)().lerp(T_(n,q*(.34+br),.62,.92)(),ps),(1,-.4,-.3)) for sd,q in(('L',1),('R',-1))]
        else:hand(n,'L',lambda:T_(n,.50,.62,.92)().lerp(T_(n,.62,.60,1.15)(),of),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.50,.60,.80)(),(1,-.4,-.3))
        heads(n,.14*(1-of)*(t>.2),.14*of,.05*sin(t*2.5));mlook(n,eye=1.0-.35*ps*A-.9*bump(.85,.97,v),brow=-.15,browY=.4,smile=.65,mouth=max(mo,.04),lx=.1+.5*of,ly=-.55*(1-of))
        dr=ss(.3,.8,t);m.set(.98,0,-.25,-.45,op=.36+.10*dr,eye=1.15,brow=-.25,browY=.9*dr,lx=-.75,ly=lerp(.2,.05,of),arm=(.3,.3),arx=(.7*dr+.1*sin(t*13),.7*dr-.1*sin(t*13)),tong=.5*dr,hang=.7,t=t,sq=1+.015*sin(t*11));CR.tick(max(0,t-BRK)*1.6,-.45,1.05 if t>BRK else -60,2.0,1)
        cam(t,1.60,lambda:LK((.05-t*.06,1.62,5.0-t*.30),(-.46,1.30,1.0),42,-.03+.025*t,focus=(-.45,1.2,1.8),f=4),lambda:LK((.42-v*.18,1.45,6.6-v*.36),(.12,1.28,.4),46,.04-.03*v,focus=(0,1.2,1.1),f=5.5))
    def tk(t):
        for g,sd,q in((H1,'L',1),(H2,'R',-1)):
            p=n['arm%sH'%sd].matrix_world.translation;ps=f.ps
            if ps<.30:pos(g,0,-60,0);continue
            if f.A:x0=.5*(n['armLH'].matrix_world.translation.x+n['armRH'].matrix_world.translation.x);X=lerp(x0+q*.30,p.x-q*.05,min(1,f.br/.22));pos(g,X,p.z+.20,-p.y+.16);rot(g,.10,(0 if q>0 else PI),q*.25*min(1,f.br/.22))
            else:pos(g,p.x,p.z+.22,-p.y+.10);rot(g,.05,(.5 if q>0 else PI-.3),.06*sin(t*4))
            g.scale=(.92,)*3
    LATE.append(tk);return f
# 14 --- I am not hungry
@shot(3.2)
def eat():
    S=nook();L=light8(tz=.3);m=Mochi();m.gap();n,P=ren6();BR=crumb();wt=_rm('drl8',0xaee4ff,.06,emit=.35,alpha=.75);DR=[empty() for _ in(0,1,2)];[prism(10,.024,.062,-1,0,wt,0,0,e,0) for e in DR];DB=[droplet() for _ in DR];PD=prism(22,.46,.38,0,.030,wt,0,0,None,.015);CR=DUST(24,.9,(0xffe0a8,0xd89a4e),.035,4);SP=sparkle(9,22,(0xffe9a0,0xff9ab0));ST=.20;HT=1.45+.28;HK=Ring7(2,0xfff2d0,1.6,.02)
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);S['tick'](t);tags(0,n);mo=mv(151,t,.62);q=max(0,t-HT);b=math.exp(-6*q)*(q>0);ch=q>.16;cz=abs(sin(q*15))*ch*(1-ss(1.15,1.4,q));f.A,f.q=A,q
        if A:gone(n);d=ss(.30,.95,t);m.set(.12,0,0,lerp(-.15,.50,ss(0,.20,t)),op=.36+.95*mo,eye=1.05,brow=.25,lx=-.95*ss(.28,.5,t),ly=-.25,arm=(.3,.3),arx=(1.1,1.1),blush=.7,t=t,tong=.25,hang=.6,sq=1+.012*sin(t*15))
        else:
            d=1;sits(n,t,-.80,1.0,.60);hand(n,'L',lambda:T_(n,.62,.62,1.15-.30*ss(0,.10,q))(),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.60,.35,.60)(),(1,-.4,-.3));heads(n,-.02-.10*b,.14,.05*sin(t*3));mlook(n,eye=1.05+.35*b-.9*bump(.7,.82,q),brow=-.05,browY=.5+.6*b,smile=.25+.45*ss(.5,.8,q),mouth=.05+.3*b,lx=.6,ly=-.1)
            m.set(.90-.22*bump(HT-.14,HT+.20,t),.10*bump(HT-.14,HT+.14,t),-.15+.30*bump(HT-.14,HT+.20,t),-.48,op=lerp(.36,1.30,ss(HT-.14,HT-.03,t))*(1-ss(HT-.02,HT+.04,t))+(.14+.20*cz)*(q>0),eye=1.1,brow=-.1,lx=-.7,happy=1 if q>.35 else 0,blush=ss(.3,.6,q),arm=(.5+.5*ss(.6,.8,q)*abs(sin(t*9)),.5+.5*ss(.6,.8,q)*abs(sin(t*9))),arx=(.6,.6),sq=1-.16*b+.07*cz,roll=.05*sin(q*8)*ch,t=t,tong=-.25,bounce=.08*abs(sin(q*7.5))*ss(.5,.7,q))
        bpy.context.view_layer.update()
        for i,(e,b_,x) in enumerate(zip(DR,DB,(-.44,.08,.46))):   # it grows, hangs, lets go, and the next one starts
            p=m.front(x,m.y0+MH-.02,MD/2+.07);on=(t>.22+.14*i) and (A or q<=0);ph=(max(0,t-.22-.14*i)*1.55)%1;h=p.z*lerp(.10,.52,ss(0,.66,ph))*(1-ss(.68,.80,ph));y_=p.z-p.z*lerp(.10,.52,ss(0,.66,ph))-(max(0,ph-.68)/1.55)**2*16
            lie(e,Matrix.Translation(p)@Matrix.Diagonal(V((1,1,max(.01,h),1)))) if on and h>.03 else pos(e,0,-60,0);pos(b_,p.x,max(y_,.06) if on and y_>-.2 else -60,-p.y);b_.scale=(2.1,2.1,2.1+.5*(ph<.66))
        c=m.front(0,0,MD/2+.25);pos(PD,c.x,.005,-c.y);PD.scale=(1.0*d,.75*d,1) if A or q<.5 else (1,.75,1);CR.tick(q*1.7,.50,1.0 if q>0 else -60,.7,1);SP.tick(max(0,q-.35)*1.1,.90,1.6 if q>.35 else -60,0,1);HK.set(.55,1.05,.85,t,HT,.4,1.7);sh=shk(t,HT,.07)
        cam(t,1.45,lambda:LK((.05+t*.06,1.05,4.1-t*.22),(.10,.92,.1),40,.03-.03*t,focus=(.1,.9,.6),f=4.5),lambda:LK((.44-v*.18+sh,1.45+sh,6.7-v*.38),(.12,1.26,.4),46,-.04+.035*v,focus=(.1,1.2,.9),f=5.5))
    def tk(t):
        if f.A or f.q>0:pos(BR,0,-60,0);return
        p=n['armLH'].matrix_world.translation;pos(BR,p.x,p.z+.22,-p.y+.10);rot(BR,.05,.5,0);BR.scale=(.92,)*3
    LATE.append(tk);return f
def march(t,w=9):return dict(feet=(.20*sin(t*w),-.20*sin(t*w)),fl=(.16*max(0,math.cos(t*w)),.16*max(0,-math.cos(t*w))),bounce=.07*abs(sin(t*w)),roll=.07*sin(t*w))
# 15 --- this is General Lump
@shot(3.4)
def army():
    S=nook(tx=.35,tz=-4.0,ty=0);L=light8(tz=-1.0,k=1.1);m=Mochi();m.gap();n,P=ren6();BT=candy(0xff5a6e,None,0,0,0,1.0);SK=tb(.05,.85,.05,_rm('ca8w',0xfff4e4,.3),0,-.45,0,.02,BT);HS=tball(.0,0,-50,0,_rm('ge8k',0x241430,.5));CP=prism(14,.30,.36,0,.12,_rm('ge8a',0xd8382c,.35,metal=.4,emit=.06),0,0,None,.02);PL=LT_(150,(-.3,3.6,.9),(-.9,.8,-3),(1,.80,.55),.8)
    GE=S['ge'];[pos(GE[i],x,0,z) for i,x,z in((0,-.85,-1.75),(1,-.02,-1.95),(2,.80,-1.80),(3,1.62,-1.95))];Q0=[(.10,-1.75),(-.85,-.02)];[rot(GE[i],0,y,0) for i,y in((0,.10),(1,.25),(2,-.05),(3,-.20))]
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);S['tick'](t);tags(0,n);mo=mv(152,t,.62);P.sway(t,.03,5)
        if A:x=lerp(1.75,-.05,min(1,t/1.6));use(n,0,0,0,-.5);pose(n,torso=(.04,0,0),head=(.10,.25-.5*min(1,t/1.6),.05*sin(t*3)));fst(n,-1.65,.15,.9,lead=.12);both(n,.56,.10,.38);mlook(n,eye=1.15,browY=.7,smile=.5,lx=.4,ly=-.5);m.set(x,0,-.75,lerp(-.55,-.30,t/1.7),op=.36+.95*mo,eye=1,brow=.25,browY=.4,lx=-.4,arm=(.25,1.5+.35*sin(t*9)),arx=(.2,.2),t=t,tong=-.2,**march(t,11))
        else:gone(n);k2=ss(.30,.52,v);m.set(-.62 if 1 else 0,0,-.95,lerp(.55,-.30,k2),op=.36+.95*mo,eye=1,brow=.2,browY=.6,lx=lerp(.9,-.9,k2),ly=.05,arm=(lerp(1.75,.3,k2),lerp(.3,1.75,k2)),arx=(.2,.2),t=t,tong=-.2,bounce=.05*abs(sin(t*9)),tilt=-.05,happy=1 if v>1.05 else 0,blush=ss(.9,1.1,v))
        f.a=1 if (A or v>.41) else 0
        for i,xa,za,xb,zb in((0,-.85,-1.75,-1.72,-.45),(1,-.02,-1.95,.62,-.45),(2,.80,-1.80,1.75,-2.2),(3,1.62,-1.95,-2.7,-2.3)):GE[i].location.x=xa if A else xb;GE[i].location.y=-(za if A else zb)
        for i,o in enumerate(GE[:4]):o.scale=(1,)*3;o.location.z=(.05*abs(sin(t*11+i)) if A else .0)
        cam(t,1.75,lambda:LK((.75-t*.35,2.25+.05*t,7.1-t*.45),(-.12-.05*t,1.55,-1.6),51,-.04+.03*t,focus=(0,1.0,-1.6),f=8),lambda:LK((-.75+v*.20,1.45,5.0-v*.28),(-.58+v*.04,1.02,-1.0),48,.045-.035*v,focus=(-.8,.9,-1.2),f=6))
    def tk(t):
        bpy.context.view_layer.update();h=m.A[1 if f.a else 0][2].matrix_world;p=h.translation;pos(BT,p.x,p.z+.55,-p.y+.05);rot(BT,0,0,.15*sin(t*9));q=m.H.matrix_world@V((-.02,-MD*.55,LH+.03));lie(CP,Matrix.Translation(q)@m.H.matrix_world.to_quaternion().to_matrix().to_4x4())
    LATE.append(tk);return f
# 16 --- how do you do
@shot(2.6)
def bow():
    S=nook(tx=2.9,tz=-4.0);L=light8(tz=-.6);m=Mochi();m.gap();n,P=ren6();DS=DUST(24,1.0,(0xd8d0f0,0xffffff),.06,5);GE=S['ge'];[pos(o,0,-60,0) for o in GE];g=inst(S['gd'][0],s=1.25);g2=inst(S['gd'][2],2.5,0,-1.9,0,-.4,0,1.0);HT=1.25+.62
    def f(t,u):
        A=t<1.25;v=max(0,t-1.25);S['tick'](t);tags(0,n);P.sway(t,.05,5);bw=ss(.18,.60,t)*(1-ss(HT+.15,HT+.5,t));use(n,0,0,0,1.2);pose(n,torso=(.95*bw,0,0),head=(.20*bw,.10*(1-bw),0));fst(n,-1.15,0,1.25,lead=.03);both(n,.50,lerp(.10,-.10,bw),lerp(.34,.50,bw));mlook(n,eye=lerp(1.05,.05,bw) if t<HT else 1.25,browY=.5+.5*(t>HT),smile=.55,mouth=.05+.15*(t>HT)*(t<HT+.5),lx=.4,ly=-.4)
        q=ss(HT-.42,HT,t)**2;wb=.10*sin(t*20)*ss(HT-.75,HT-.45,t)*(1-q);a=q*1.45+.10*abs(sin(max(0,t-HT)*16))*math.exp(-7*max(0,t-HT))*(t>HT)*-1
        g.rotation_mode='XYZ';px=.62;g.matrix_world=Matrix.Translation(W(px-.42,0,.55))@Matrix.Rotation(-(a+wb),4,'Y')@Matrix.Translation(V((.42,0,0)))@Matrix.Rotation(-1.05,4,'Z')@Matrix.Scale(1.25,4)
        su=ss(HT,HT+.12,t);m.set(1.75,0,-.55,-.75,op=.34+.25*su,eye=1+.2*su,brow=-.1-.3*su,browY=1.0*su,lx=-.7,ly=-.3,arm=(.3+.9*su,.3+.9*su),arx=(.3,.3),t=t,tong=-.2,bounce=.15*bump(HT,HT+.25,t));DS.tick(max(0,t-HT)*2,-.1,.05 if t>HT else -60,.6,1);sh=shk(t,HT,.07)
        cam(t,1.25,lambda:LK((.55-t*.25,1.55,6.2-t*.35),(-.05,1.32,-.1),47,-.04+.03*t,focus=(-.3,1.3,.3),f=7),lambda:LK((.16-v*.10+sh,1.12+sh,5.7-v*.3),(-.20,1.14,.0),48,.04-.03*v,focus=(.2,.9,.4),f=6))
    return f
# 17 --- two letters
@shot(3.2)
def label():
    S=nook();L=light8(.80,tz=.3);m=Mochi();m.gap();n,P=ren6();LN=lantern(0,0,0,.62,.25,9,0);WL=LT_(0,(0,1,2),(0,.6,0),(1,.68,.34),.25);DS=DUST(26,.7,(0xc8b898,0xa89878),.030,4)
    def f(t,u):
        A=t<1.15;v=max(0,t-1.15);S['tick'](t);tags(0,n);mo=1.3*mv(153,t,.60);w=ss(.25,.85,t);f.A=A;m.lab(1 if t>.58 else 0)
        if A:
            use(n,0,0,0,1.9);kneel(n,-1.25,.95,1.95,.85);pose_k=pose(n,torso=(.28,0,0),head=(.16,.1,0));kneel(n,-1.25,.95,1.95,.85);m.set(0,0,0,-.10,op=.36,eye=1.1,brow=-.15,browY=.7,lx=-.9+1.2*w,ly=-.9,arm=(.2,.2),t=t,tong=-.2,blush=.5*w);bpy.context.view_layer.update();x=-.34+.66*w;hand(n,'L',lambda:m.front(x,m.y0+.42+.09*sin(t*17),MD/2+.16),(0,-.4,.8));hand(n,'R',lambda:T_(n,-.55,.45,.6)(),(1,-.3,-.3));mlook(n,lx=.4,ly=-.5)
        else:
            use(n,0,0,0,.55);kneel(n,-.78,1.0,.55,.95);pose(n,torso=(.10,0,0),head=(-.0,.12,.05*sin(t*2)));kneel(n,-.78,1.0,.55,.95);hand(n,'L',lambda:T_(n,.66,.85,.72)(),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.50,.25,.55)(),(1,-.3,-.3));mlook(n,eye=1.2-1.0*bump(1.0,1.12,v),brow=-.2,browY=1.0,smile=.15,mouth=max(mo,.04),lx=.55,ly=-.35);m.set(.95,0,-.35,-.40,op=.34,eye=1.0,brow=-.45,browY=.5,lx=-.5*(1-ss(.9,1.3,v))+.7*ss(.9,1.3,v),ly=-.3,arm=(.25,.25),t=t,tong=-.2)
        DS.tick(max(0,t-.3)*1.1,-.1,.75 if A and t>.3 else -60,.9,1)
        cam(t,1.15,lambda:LK((.28-t*.14,.95,3.0-t*.20),(-.02,.72,.2),37,-.03+.025*t,focus=(0,.62,.65),f=5),lambda:LK((.44-v*.14,1.72,6.5-v*.36),(.12,1.36,.3),43,.04-.025*v,focus=(-.5,1.6,1.2),f=5))
    def tk(t):
        if f.A:pos(LN,.95,-60,1);p=(.75,1.25,1.5);WL.data.energy=34;put(WL,(.5,1.0,1.9),(0,.62,.6));return
        q=n['armLH'].matrix_world.translation;pos(LN,q.x+.02,q.z-.36,-q.y+.10);rot(LN,0,.3,.07*sin(t*3));WL.data.energy=52;put(WL,(q.x+.05,q.z-.25,-q.y+.55),(-.5,1.5,.9))
    LATE.append(tk);return f
# 18 --- he has just not come yet
@shot(2.9)
def wait():
    S=nook();L=light8(.72,tz=.3);m=Mochi(lab=1);m.gap();n=ren();gone(n);WL=LT_(60,(-1.6,1.5,2.4),(0,.8,0),(1,.68,.34),.4);SS=S['so']
    def f(t,u):
        S['tick'](t);mo=mv(154,t,.58);cv=ss(.0,.25,t);tn=ss(2.0,2.55,t);m.set(.0,0,0,-.10+2.45*tn,op=.28+.85*mo-.10*tn,eye=.92-.85*bump(.95,1.07,t),brow=-.55,browY=.2,lx=.35+.2*sin(t*1.3),ly=-.6,arm=(.30,.30),arx=(1.15*cv*(1-tn),1.15*cv*(1-tn)),t=t,tong=-.25,sq=1-.05*ss(.8,1.8,t),tilt=.05,bounce=.03*abs(sin(tn*PI*3)),feet=(.10*sin(tn*PI*4),-.10*sin(tn*PI*4)))
        LK((.34-t*.14,1.12+.05*t,4.5-t*.24),(.02,.98+.05*t,0),42,-.03+.02*t,focus=(0,.9,.5),f=4)
    return f
# 19 --- one star for every day
@shot(3.6)
def years():
    S=nook(h=24);L=light8(.80,tz=.3);m=Mochi(lab=1);m.gap();n,P=ren6();LN=lantern(0,0,0,.62,.25,9,0);WL=LT_(0,(0,1,2),(0,.6,0),(1,.68,.34),.25);WW=LT_(0,(.2,2.4,1.4),(0,7.5,-5),(1,.78,.46),.5);W2=LT_(0,(-.5,5.5,1.0),(0,13,-5),(.86,.84,1),1.6);SH=blocky.Cubes(40,4.5,9,(0xfff2c0,0xffd870,0xbfe0ff),6,.05,1.0)
    def f(t,u):
        A=t<1.85;v=max(0,t-1.85);S['tick'](t);tags(0,n);f.A=A;ma=1.3*mv(155,t,.60);mb=mv(156,t,.60);up=ss(.9,1.5,t)
        if A:
            use(n,0,0,0,.45);kneel(n,-.45,1.0,.45,.95);pose(n,torso=(.04-.08*up,0,0),head=(-.02-.34*up,.14,.03*sin(t*2)));kneel(n,-.45,1.0,.45,.95);hand(n,'L',lambda:T_(n,.66,.70,.72)().lerp(T_(n,.62,1.45,.55)(),up),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.50,.22,.50)(),(1,-.3,-.3));mlook(n,eye=1.05+.3*up-.9*bump(.55,.67,t),brow=-.25,browY=.5+.7*up,smile=.1,mouth=max(ma,.04+.12*up),lx=.45*(1-up),ly=-.25+1.1*up);m.set(1.05,0,-.55,2.3,op=.25,arm=(.15,.15),t=t)
        else:
            lk=.9;use(n,0,0,0,PI-.35);pose(n,torso=(-.08,0,0),head=(-.42,0,.02*sin(t*2)));fst(n,-1.15,.0,PI-.25,lead=.08);hand(n,'R',lambda:T_(n,-.62,1.40,.50)(),(1,-.3,-.3));hand(n,'L',lambda:T_(n,.55,.15,.35)(),(1,-.3,-.3));mlook(n);m.set(.82,0,.55,-1.15-.35*ss(.9,1.5,v),op=.40+.90*mb,eye=1.05,brow=-.35,browY=.6,lx=-.3,ly=.85,arm=(.3,.3),t=t,tong=-.2,tilt=-.16)
        WW.data.energy=0 if A else 520;W2.data.energy=0 if A else 760;SH.tick(.3+t*.5,0,2.0 if not A else -60,-4.4,.5)
        cam(t,1.85,lambda:LK((.22-t*.10,1.45,4.9-t*.34),(-.22,1.62+.12*up,.6),41,.04-.03*t,focus=(-.4,1.7,1.2),f=4.5),lambda:LK((.10-v*.06,.62,5.6-v*.18),(.02,2.05+.75*ss(.3,1.6,v),0),60,-.03+.02*v,focus=(.2,2.0,-1),f=11))
    def tk(t):
        p=n['arm%sH'%('L' if f.A else 'R')].matrix_world.translation;pos(LN,p.x,p.z-.36,-p.y+.06);rot(LN,0,.3,.07*sin(t*3));WL.data.energy=56 if f.A else 90;put(WL,(p.x+.05,p.z-.25,-p.y+(.55 if f.A else -.3)),(-.3,1.7,1.0) if f.A else (0,3.5,-5))
    LATE.append(tk);return f
# 20 --- he said he would be right back
@shot(3.8)
def shadow():
    S=nook(star=0,king=0,lamp=0);L=light8(.27,tz=.3);h=Shadow8(y=4.0);m=Mochi(lab=1);m.gap();n=ren();gone(n);jar(-2.2,0,-3.2,1.0,30)
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);S['tick'](t);mo=mv(157,t,.58)
        if A:
            k=ss(.25,.95,t);off=ss(.35,.50,t);h.set(t,man=(-1.15+.25*k,1),arms=(.15+1.1*k,.25+1.15*k),box=(1.05,0),cloak=None if t<.42 else (lerp(-.9,1.05,ss(.42,1.05,t)),lerp(2.25,1.22,ss(.42,1.05,t))+.35*bump(.42,1.05,t),lerp(.92,.84,ss(.42,1.05,t)),lerp(.92,.60,ss(.42,1.05,t))))
            m.set(1.95,0,-1.3,PI+.25,op=.30,arm=(.2,.2),t=t)
        else:
            wv=ss(.10,.35,v)*(1-ss(.85,1.05,v));go=max(0,v-.95);d=go*1.25;h.set(t,man=(-.90-d,1 if v<.92 else -1),walk=d*1.5,arms=(.2+.35*sin(d*4.6),(.25 if wv<.01 else .25)-.35*sin(d*4.6)),wave=(2.35+.35*sin(t*15))*wv,box=(1.05,0),cloak=(1.05,1.22+.03*sin(t*3),.84,.60))
            m.set(1.02,0,.55,-1.35+.30*ss(1.2,1.7,v),op=.36+.90*mo,eye=1.0-.9*bump(.3,.42,v),brow=-.5,browY=.5,lx=-.2,ly=.55,arm=(.25,.25+1.2*wv),arx=(.1,.2+.3*wv*sin(t*15)),t=t,tong=-.25,tear=.0,tilt=-.06)
        cam(t,1.75,lambda:LK((.15+t*.10,2.1,7.2-t*.45),(.05,3.05+.05*t,-4),46,.03-.02*t,focus=(0,2.6,-4.5),f=12),lambda:LK((-.25+v*.15,1.30,5.6-v*.22),(.08,2.20,-2),52,-.03+.025*v,focus=(.5,1.8,-1),f=12))
    return f
