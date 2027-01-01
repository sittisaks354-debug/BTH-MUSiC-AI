"""EP.8 part 3: it expires today, and a machine that cannot see him."""
from s8b import *
from world5 import _rm
from shots4 import run
def rhand(n,s='R'):return lambda:n['arm%sH'%s].matrix_world.translation.copy()
def knot(m,x=0,y=.16):return lambda:m.front(x,y,MD/2+.10)
def rlight(e=0,p=(-2.2,2.6,3.2),to=(0,1.2,0),s=.8):return LT_(e,p,to,(1,.20,.14),s)
def beat(t,f=7.5):return .5+.5*max(0,sin(t*f))
# 21 --- three hundred years, and it ends today
@shot(3.0)
def alarm():
    S=nook();L=light8(.86,tz=.3);LE=[(o,o.data.energy) for o in L];m=Mochi(lab=1);m.gap();n,P=ren6();T=Tueng();T.sad=1;E=Expired(1.55);RD=rlight();R_=Ring7(2,0xff4030,1.9,.02);DS=DUST(40,3.0,(0xd8d0f0,0xffe2b0),.06,7)
    def f(t,u):
        A=t<1.20;v=max(0,t-1.20);S['tick'](t);mo=1.2*mv(158,t,.62);b=beat(t);on=ss(.14,.24,t);RD.data.energy=300*b*on;[setattr(o.data,'energy',e*(1-.35*on)) for o,e in LE];P.sway(t,.04,6);rum=ss(1.1,1.6,t);sh=.018*rum*sin(t*53)
        pp=1+.35*math.exp(-9*max(0,t-.20))*sin(max(0,t-.20)*30)
        if A:
            gone(n);m.set(-.22,0,0,.04,op=.24+.20*ss(.16,.24,t)-.10*ss(.3,.5,t),eye=1.0+.15*on-.9*bump(.50,.60,t),brow=-.35*on,browY=.2+.8*on,lx=.05,ly=.95*on,arm=(.25+.4*on,.25+.4*on),arx=(.2,.2),t=t,tong=-.25,sq=1+.10*bump(.14,.34,t))
            E.set(-.22,lerp(1.25,2.08,ss(.14,.24,t)),.15,0,on*pp,.05*sin(t*11)*on,0);T.set(1.00,1.62+.05*sin(t*3),.15,-.35,.92,mo,1,.22*sin(t*6),.06*sin(t*3),0,(.4,1.4+.15*sin(t*9)),1+.05*sin(t*9)*(mo>0))
        else:
            tn=ss(.10,.42,v);use(n,0,0,0,lerp(.75,-.15,tn));pose(n,torso=(.05,0,.01*sin(t*31)*rum),head=(-.04-.10*tn,lerp(.30,-.20,tn),.02*sin(t*37)*rum));fst(n,-.62,.75,lerp(.75,.05,tn),lead=.12);both(n,.58,.18,.40);mlook(n,eye=1.15+.25*ss(.6,.9,v)-.95*bump(.28,.40,v),brow=-.35,browY=.9,smile=-.15,mouth=.06+.10*ss(.7,1.0,v),lx=lerp(.6,-.25,tn),ly=.25*tn)
            m.set(.82,0,-.40,-.28,op=.30+.05*rum*sin(t*29),eye=1.1,brow=-.45,browY=.8,lx=-.35,ly=.5,arm=(.3,.3),t=t,tong=-.25);E.set(.78,1.92,-.30,-.05,.74,.05*sin(t*11),0);T.set(.72,2.72+.05*sin(t*3),.55,-.20,.92,mo,1,.22*sin(t*6),.06*sin(t*3),0,(.4,.5),1+.05*sin(t*9)*(mo>0))
        DS.tick(v*.9,0,5.0 if rum>0 else -60,-.5,-.5);R_.set(-.22,2.05,-.05,t,.16,.45,2.4)
        cam(t,1.20,lambda:LK((.26-t*.14,1.40,5.6-t*.30),(.02,1.42,.0),45,-.03+.03*t,focus=(0,1.3,.4),f=5),lambda:LK((.56-v*.16+sh,1.75+sh,6.8-v*.45),(.28,1.90,.4),47,.05-.035*v,focus=(-.4,1.9,.9),f=6))
    return f
def truckset(back=0,warm=420):
    S=plaza(gate=0,back=back);w=Sweeper();return S,w
PIPE_UP=lambda z:((3.2,10.5,z-4),(3.9,15.5,z-2),(4.6,13.5,z+4),(3.9,8.4,z+5.0))
# 22 --- it comes for things nobody wants any more
@shot(3.0)
def truck():
    S,w=truckset();L=LR(rev=0,tz=1,k=.85);n,P=ren6();m=Mochi(lab=1);m.gap();R=random.Random(3);cl=S['L'];HP=[(inst(cl[i%len(cl)],s=R.uniform(.9,1.7)),R.uniform(-4.2,4.2),R.uniform(.1,1.9),R.uniform(1.3,3.6),R.uniform(0,6)) for i in range(34)];D1=DUST(70,6,(0xd8d0f0,0xffe2b0,0xffffff),.20,9);RD=rlight(0,(-3.0,4.5,-3.0),(0,2.0,2.0),1.2);BL=LT_(900,(5.5,7.5,2.0),(0,5.0,-10),(.70,.78,1),2.4);WF=LT_(700,(-4.5,4.0,-1.0),(0,5.0,-11),(1,.70,.42),1.6)
    def f(t,u):
        A=t<1.70;v=max(0,t-1.70);S['tick'](t);z=lerp(-33,-12.5,1-(1-min(1,t/1.70))**1.25) if A else -10.5+v*1.1;roll=(z+33)/1.25;b=beat(t);RD.data.energy=420*b;sh=.03*sin(t*47)*ss(.3,1.4,t);P.sway(t,.05,8)
        w.set(0,z,0,t,roll=roll,bob=.07,lid=.30+.55*(not A)*bump(.62,.76,v),lx=.0,ly=-.6,brow=.34,spin=t*4.5);w.pipe(*PIPE_UP(z));WF.location=W(-4.5,4.0,z+10)
        for o,x,y,dz,r in HP:pos(o,x+.05*sin(t*19+r),y*.8+.10*abs(sin(t*13+r)),z+dz);rot(o,r+roll*.35,r*2,.2*sin(t*9+r))
        D1.tick((t*1.1)%2.2,0,.3,z+3,2.0)
        if A:use(n,0,0,0,PI);tags(1,n);pose(n,torso=(-.05-.06*ss(.9,1.5,t),0,.01*sin(t*33)),head=(-.16-.16*ss(.6,1.4,t),-.06,0));fst(n,-.95,1.6,PI,lead=.22);both(n,.62,.25,.30);mlook(n);m.set(.85,0,1.5,PI-.1,op=.3+.05*sin(t*27),arm=(.5,.5),arx=(.3,.3),t=t)
        else:gone(n);m.set(0,-60,0)
        cam(t,1.70,lambda:LK((.55-t*.20+sh*.5,2.15+sh,8.6-t*.45),(-.05+sh*.3,3.75+.35*t,-12),52,.04-.03*t,focus=(0,3,-4),f=12),lambda:LK((-1.6+v*.45+sh,.95+.15*v+sh,-1.6+v*.2),(-.10,4.75,-10.6),60,-.08+.06*v,focus=(0,4.2,-10),f=12))
    return f
# 23 --- the whole kingdom goes up the pipe
@shot(2.6)
def suck():
    S=nook(tx=2.35,tz=-3.1);L=light8(.9,tz=.3);w=Sweeper();m=Mochi(lab=1);m.gap();n,P=ren6();GE=S['ge'];TH=S['th'];[pos(o,0,-60,0) for o in GE];R=random.Random(5);cs=[(candy(CANDY[i%5],None,0,-60,0,1.4),R.uniform(-3.4,3.4),R.uniform(-3.4,-.4),R.uniform(0,.8)) for i in range(16)];so=[(S['gd'][i],x,z,t0) for i,x,z,t0 in((0,-1.35,-2.6,.10),(1,-2.45,-2.0,.34),(2,.55,-2.9,.52))];gg=[(inst(o,s=1.15),x,z,t0) for o,x,z,t0 in so];WN=Wind(30);RD=rlight(0,(-2.5,3.2,4.0));LN=LT_(0,(.9,6.4,-.6),(0,0,-1),(1,.80,.55),.7);hero=inst(S['gd'][0],s=1.35)
    def f(t,u):
        A=t<1.30;v=max(0,t-1.30);S['tick'](t);b=beat(t);RD.data.energy=260*b;F=(1.05+.10*sin(t*7),lerp(8.6,4.85,ss(0,.30,t)),-1.0);w.set(0,60,0,t,spin=t*4);w.pipe((3.5,12,12),(3.4,13,7),(1.9,9.6,-.4) if 0 else (1.6,11,1.5),F);pu=ss(.22,.5,t);WN.set(t,(-.6,.0,-1.4),F,3.4,.6,pu);LN.data.energy=420*pu;sh=.02*sin(t*51)*pu;P.sway(t,.2,11)
        def fly(t0,x,z,d=.62):
            q=clamp((t-t0)/d,0,1);e=q*q*(1.6-.6*q);a=3.5*q+x;r=.9*math.sin(PI*q);return lerp(x,F[0],e)+r*math.cos(a),lerp(0,F[1]+.5,e),lerp(z,F[2],e)+r*.6*math.sin(a),q
        for o,x,z,t0 in gg:
            X,Y,Z,q=fly(.30+t0,x,z);pos(o,X,Y if q<1 else -60,Z);rot(o,5*q,.2,4*q);o.scale=(1.15*(1-.45*q*q),)*3
        for o,x,z,t0 in cs:
            q0=(t*.95+t0)%1.0;X,Y,Z,q=fly(t-q0*.62 if 0 else 0,x,z);q=q0*pu;e=q*q;pos(o,lerp(x,F[0],e)+.7*math.sin(PI*q)*math.cos(5*q+x),lerp(.1,F[1]+.4,e),lerp(z,F[2],e));rot(o,q*9+x,q*7,x);o.scale=(1.4*(1-.5*q),)*3
        tp=ss(.55,1.25,t);rot(TH,0,-.42,0);pos(TH,lerp(2.35,1.5,tp),lerp(0,1.3,tp)+.06*sin(t*41)*pu,-3.1);TH.rotation_euler=(TH.rotation_euler.x,TH.rotation_euler.y,TH.rotation_euler.z) if 0 else TH.rotation_euler;TH.scale=(1-.25*tp,)*3
        if A:
            pos(hero,0,-60,0);use(n,0,0,0,.25);pose(n,torso=(.16,0,.03*sin(t*19)),head=(-.30,.15,.05*sin(t*13)));fst(n,-1.25,.35,.35,lead=.26);hand(n,'L',lambda:T_(n,.42,1.30,.75)(),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.75,.35,.35)(),(1,-.3,-.3));tags(0,n);mlook(n,eye=.9,brow=-.3,browY=.5,smile=-.3,mouth=.18,lx=.5,ly=.9)
            m.set(.35,.03*abs(sin(t*23))*pu,.2,-.15,op=.22+.28*pu*abs(sin(t*21)),eye=1.1,brow=-.5,browY=.9,lx=.3,ly=.95,arm=(.9,.9),arx=(.2,.2),t=t,tong=-.10,hang=-.8)
        else:
            gone(n);q=ss(.10,.95,v);pos(hero,lerp(-1.35,1.25,q),lerp(.05,2.6,q**1.4),.95-.3*q);rot(hero,-.2,.5+2.2*q,-.5-2.0*q);lf=ss(.45,1.25,v);m.set(-.05+.03*sin(t*31),.22*lf+.03*abs(sin(t*23)),.1,lerp(-.25,.35,q),op=.35+.35*abs(sin(t*21)),eye=1.15,brow=-.55,browY=1,lx=lerp(-.9,.8,q),ly=.35+.6*q,arm=(1.0,1.0),arx=(lerp(.3,1.4,q),lerp(.3,1.4,q)),t=t,tong=.5,hang=-.9,tilt=-.10*lf,roll=.10*sin(t*17))
        cam(t,1.30,lambda:LK((-.30+t*.25+sh,1.35+sh,7.6-t*.45),(.20,2.75,-1.2),55,-.05+.05*t,focus=(0,2,-.6),f=9),lambda:LK((-.35+v*.20+sh,.85+sh,5.0-v*.35),(.02,1.12+.25*v,.1),46,.07-.06*v,focus=(0,1.0,.6),f=6))
    return f
# 24 --- one hand
@shot(3.0)
def catch():
    S=nook(tx=-60);[pos(o,0,-60,0) for o in S['ge']];L=light8(.9,tz=.3);w=Sweeper();m=Mochi(lab=1);m.gap();n,P=ren6();WN=Wind(30,6);RD=rlight(0,(-2.5,3.2,4.0));DS=DUST(36,1.6,(0xd8d0f0,0xffffff),.07,4);R_=Ring7(2,0xfff2d0,2.0,.02);HT=.95;LN=LT_(200,(1.2,6.2,.4),(0,1.5,0),(1,.80,.55),.7);RP=Rope5(knot(m),rhand(n),lambda:.18*(1-f_.k),11,.045);f_=type('q',(),{})();f_.k=0
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);b=beat(t);RD.data.energy=240*b;F=(1.3,7.0,-.6);w.set(0,60,0,t,spin=t*4);w.pipe((3.5,14,12),(3.4,15,7),(1.8,12.5,1.5),F);WN.set(t,(0,.0,-.6),F,3.0,.6,1);P.sway(t,.25,12);q=max(0,t-HT);k=ss(HT-.02,HT+.10,t);f_.k=k;b2=math.exp(-5*q)*(q>0);sh=shk(t,HT,.10)+.012*sin(t*49)*k
        up=ss(0,.9,t);mx=lerp(.20,.85,up)+.10*sin(t*5);my=lerp(.25,3.05,up**1.3)+.14*b2+.07*sin(t*9)*k;tags(0,n)
        m.set(mx,my,.05,-.25+.5*sin(t*3.1)*(1-k),op=.55+.25*abs(sin(t*19)),eye=1.15,brow=-.6,browY=1,lx=-.5,ly=-.8,arm=(1.7+.5*sin(t*17),1.7-.5*sin(t*17)),arx=(.4,.4),feet=(.16*sin(t*15),-.16*sin(t*15)),t=t,tilt=.22+.15*sin(t*4),roll=.35*sin(t*4.4)*(1-.6*k),tong=.4,hang=-.5)
        rr=ss(.10,HT,t);x0=lerp(-2.6,-.55,rr);RP.on=1
        if t<HT:
            j=ss(.55,HT,t);use(n,0,0,0,PI/2-.45);run(n,-3.0,.75,PI/2-.10,2.45*ss(0,HT,t),.95,0,.30,1.0);n['root'].location.z+=.75*math.sin(PI/2*j);hand(n,'R',lambda:T_(n,-.45,lerp(.9,2.0,j),.85)(),(1,-.2,-.2));mlook(n,eye=1.1,brow=.35,smile=-.2,mouth=.25,ly=.9,lx=.3)
        else:
            use(n,0,0,0,.35);lift_=.75*math.exp(-9*q)+.03*abs(sin(t*21));pose(n,torso=(-.26,0,-.14+.02*sin(t*29)),head=(-.22,.10,.10));fst(n,-.55,.62,.35,lead=.34);n['root'].location.z+=lift_*.9;hand(n,'R',lambda:T_(n,-.42,2.02,.45)().lerp(V(knot(m)()),.10),(1,-.2,-.2));hand(n,'L',lambda:T_(n,.85,.55+.10*sin(t*9),-.15)(),(1,-.3,-.3));mlook(n,eye=.85+.3*b2,brow=.5,browY=0,smile=-.45,mouth=.30+.05*sin(t*23),lx=.3,ly=.9)
        DS.tick(q*2,-.5,.1 if q>0 else -60,.8,1.2);R_.set(-.6,2.9,.8,t,HT,.4,1.5)
        cam(t,1.60,lambda:LK((-.25+t*.20+sh,1.55+sh,8.2-t*.55),(.02,2.75+.15*t,.1),54,-.05+.04*t,focus=(0,2.4,.4),f=9),lambda:LK((1.05-v*.25+sh,1.45+sh,5.7-v*.35),(-.02,2.98,.55),49,.09-.06*v,focus=(-.5,2.5,.9),f=5))
    return f
# 25 --- let me go
@shot(3.2)
def let():
    S=nook(tx=-60);[pos(o,0,-60,0) for o in S['ge']];L=light8(.82,tz=.3);w=Sweeper();m=Mochi(lab=1);m.gap();n,P=ren6();WN=Wind(26,7);RD=rlight(0,(-2.5,3.2,4.0));RP=Rope5(knot(m),rhand(n),.03,11,.045);LN=LT_(240,(1.0,5.6,2.6),(.6,2.6,.2),(1,.80,.58),.6)
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);S['tick'](t);RD.data.energy=170*beat(t);F=(1.5,7.6,-.9);w.set(0,60,0,t,spin=t*4);w.pipe((3.5,14,12),(3.4,15,7),(1.9,12.5,1.0),F);WN.set(t,(0,.0,-.9),F,3.2,.6,1);P.sway(t,.25,12);mo=mv(159,t,.60);sh=.010*sin(t*49);tags(0,n)
        mx,my=(.30,2.75) if A else (.78,2.85);mx+=.06*sin(t*4);my+=.07*sin(t*6)
        m.set(mx,my,.1,-.22 if A else -.62,op=.26+.85*mo,eye=lerp(1.1,.85,ss(.5,1.2,t))-.9*bump(.30,.42,t),brow=-.70,browY=.55,lx=-.35,ly=-.75,arm=(.55+.2*sin(t*9),.55-.2*sin(t*9)),arx=(.3,.3),feet=(.08*sin(t*8),-.08*sin(t*8)),t=t,tilt=.20,roll=.10*sin(t*4),tong=-.25,tear=ss(1.0,1.6,t))
        use(n,0,0,0,.42);pose(n,torso=(-.24,0,-.10+.02*sin(t*29)),head=(-.34,.12,.08));fst(n,-.62 if not A else -.95,.85,.42,lead=.34);hand(n,'R',lambda:T_(n,-.30,2.02,.52)(),(1,-.2,-.2));hand(n,'L',lambda:T_(n,.80,.50,.05)(),(1,-.3,-.3));mlook(n,eye=1.1-.35*ss(.6,1.0,v),brow=-.45,browY=.5,smile=-.30,mouth=.12,lx=.45,ly=.9)
        cam(t,1.75,lambda:LK((.06+t*.10+sh,2.35+sh,6.6-t*.34),(-.15,2.90,.1),48,-.06+.04*t,focus=(.3,3.0,.6),f=5),lambda:LK((.28-v*.16+sh,1.95+sh,6.9-v*.42),(.05,2.80,.3),48,.06-.04*v,focus=(0,2.7,.6),f=7))
    return f
# 26 --- no
@shot(2.6)
def hold():
    S=nook(tx=-60);[pos(o,0,-60,0) for o in S['ge']];L=light8(.9,tz=.3);w=Sweeper();m=Mochi(lab=1);m.gap();n,P=ren6();WN=Wind(26,8);RD=rlight(0,(-2.5,3.2,4.0));RP=Rope5(knot(m),rhand(n),.03,11,.045);LN=LT_(260,(.8,4.8,3.0),(-.2,2.3,.6),(1,.78,.50),.6);DS=DUST(50,1.8,(0xffe2b0,0xffffff),.07,5);R_=Ring7(3,0xffc060,2.4,.022);HT=1.45+.34
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);S['tick'](t);RD.data.energy=170*beat(t)*(A or 1);F=(1.5,7.6,-.9);w.set(0,60,0,t,spin=t*4);w.pipe((3.5,14,12),(3.4,15,7),(1.9,12.5,1.0),F);WN.set(t,(0,.0,-.9),F,3.2,.6,1);P.sway(t,.22,12);mo=1.45*mv(160,t,.66);sh=.012*sin(t*49)+shk(t,HT,.16);tags(0,n);q=max(0,t-HT);b2=math.exp(-6*q)*(q>0)
        if A:
            g=ss(.45,.80,t);use(n,0,0,0,.30);pose(n,torso=(-.20+.10*g,0,-.08+.02*sin(t*31)),head=(lerp(.14,-.20,g),.10,.06));fst(n,-.45,.85,.30,lead=.34);hand(n,'R',lambda:T_(n,-.34,1.75,.80)(),(1,-.2,-.2));hand(n,'L',lambda:T_(n,.80,.50,.05)().lerp(T_(n,.36,.78,.92)(),g),(1,-.3,-.3));mlook(n,eye=lerp(.18,1.15,g),brow=.55,browY=.1,smile=-.25,mouth=max(mo,.10+.06*g),lx=.35,ly=.55*g,wet=.5)
            m.set(.86,3.22+.05*sin(t*6),.1,-.5,op=.30,eye=1.1,brow=-.6,browY=.8,lx=-.4,ly=-.9,arm=(.5,.5),t=t,tilt=.20,tear=.7,tong=-.25)
        else:
            d=ss(1.45,HT,t)**1.6;use(n,0,0,0,.40);pose(n,torso=(lerp(-.10,.30,d),0,.02*sin(t*31)),head=(lerp(-.22,-.12,d),.25,0));fst(n,-.62,.75,.42,lead=.34);n['root'].location.z-=.10*d
            hand(n,'R',lambda:T_(n,-.30,lerp(1.85,.30,d),lerp(.60,.92,d))(),(1,-.2,-.2));hand(n,'L',lambda:T_(n,.20,lerp(1.55,.45,d),lerp(.80,1.05,d))(),(1,-.3,-.3));mlook(n,eye=1.1,brow=.55,smile=-.1,mouth=max(mo,.16),lx=.45,ly=lerp(.7,-.3,d))
            m.set(lerp(.90,.72,d),lerp(2.9,0,d)+.14*abs(sin(min(PI,q*10)))*(q>0),.35,-.45,op=.55-.25*d+.30*b2,eye=1.2,brow=-.5,browY=1,lx=-.7,ly=.3,arm=(1.2-.8*ss(0,.3,q),1.2-.8*ss(0,.3,q)),arx=(.5,.5),t=t,sq=1-.24*b2*math.cos(q*22),tear=.6,tong=.2,hang=-.5)
        DS.tick(q*2,.6,.1 if q>0 else -60,.5,1.4);R_.set(.1,.08,.7,t,HT,.6,4.6,flat=1)
        cam(t,1.45,lambda:LK((.34-t*.18+sh,2.05+sh,5.7-t*.40),(.10,2.66,.6),46,-.05+.04*t,focus=(-.3,2.4,1.1),f=4),lambda:LK((-.30+v*.20+sh,1.35+sh,7.2-v*.45),(.02,1.75,.2),49,.06-.04*v,focus=(0,1.6,.6),f=8))
    return f
# 27 --- stop, please
@shot(3.0)
def block():
    S=plaza(gate=0,back=1);w=Sweeper();L=LR(tz=-1,k=.95);n,P=ren6();m=Mochi(lab=1);m.gap();RD=rlight(0,(-2.5,3.4,-6.5),(0,2.0,0),1.0);BL=LT_(900,(5.5,7.5,2.0),(0,5.0,-10),(.70,.78,1),2.4);WF=LT_(700,(-4.5,4.0,-1.0),(0,5.0,-11),(1,.70,.42),1.6);SB=LT_(0,(0,1,-2),(0,1,0),(1,.34,.24),.3);DS=DUST(50,5,(0xd8d0f0,0xffe2b0),.14,7)
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);L.on(0 if A else 1,1);S['tick'](t,1 if A else 1);mo=1.5*mv(161,t,.66);mr=mv(175,t,.6);P.sway(t,.03,7);tags(1,n);ar=ss(.10,.30,t);z=-9.2+t*.55 if A else -9.0+v*1.3
        use(n,0,0,0,PI);pose(n,torso=(.05+.10*ss(.3,.45,t)*A,0,.012*sin(t*33)),head=(-.16,0,0));fst(n,0,0,PI,lead=.30);[hand(n,sd,lambda q=q:T_(n,q*lerp(.62,1.62,ar),lerp(.1,.98,ar),.15)(),(0,-1,-.3)) for sd,q in(('L',1),('R',-1))];mlook(n,eye=1.05,brow=.55,browY=0,smile=-.25,mouth=max(mo,.06),ly=.35)
        m.set(.62 if A else .9,0,1.75,PI-.2,op=.24+.05*sin(t*25),eye=1.15,brow=-.6,browY=.8,lx=.4,ly=.4,arm=(.4,.4),arx=(.9,.9),t=t,tear=.4,tong=-.25);S['gx']=0
        w.set(0,-60 if A else z,0,t,roll=t,bob=.05,lid=.25+.6*bump(.28,.40,v)+.12*(mr>0),lx=.7*sin(t*3.4)*(v<.55),ly=-.7,brow=.28,spin=t*4.5,y=0);w.pipe(*PIPE_UP(-60 if A else z));w.sign(0 if v<.62 else 1);DS.tick(.3+t,0,.3,z+2,1.4)
        sy=lerp(.15,3.35,ss(.0,.52,v)) if not A else None;w.bar(None if (A or v>.56) else sy,.50,0,.9);SB.data.energy=0 if (A or v>.6) else 160;SB.location=W(0,sy or 0,1.3);RD.data.energy=520*beat(t) if A else 0
        cam(t,1.45,lambda:LK((-.55+t*.22,1.75,-6.3+t*.45),(.04,2.42,0),45,.05-.04*t,focus=(0,2.3,0),f=6),lambda:LK((.75-v*.25,1.95+.15*v,8.9-v*.35),(.02,4.05+.9*ss(.5,1.0,v),-9),55,-.04+.03*v,focus=(0,2.6,-3),f=12))
    return f
def teeth(w,t,z,lid=.25,spin=None,**k):
    """the mouth of the machine fills the picture behind somebody"""
    w.set(0,z,0,t,roll=t*.6,bob=.05,lid=lid,ly=-.9,brow=.25,spin=t*4.5 if spin is None else spin,**k);w.pipe(*PIPE_UP(z))
def glow3(e=520,z=-3.6):return LT_(e,(0,2.6,z),(0,1.8,6),(1,.42,.18),2.2)
# 28 --- then it is my delivery
@shot(3.0)
def job():
    S,w=truckset();L=LR(rev=0,tz=1.4);n,P=ren6();T=Tueng();J=Job8(1.75);G3=glow3();OR=LT_(0,(.5,2.0,4.6),(0,2.0,1.5),(1,.56,.20),.9);R_=Ring7(3,0xff9a30,2.2,.02);HT=.98;DS=DUST(40,5,(0xd8d0f0,0xffe2b0),.10,7);SP=sparkle(11,26,(0xffb050,0xffe9a0))
    def f(t,u):
        A=t<1.35;v=max(0,t-1.35);S['tick'](t);mo=1.35*mv(162,t,.62);tags(0,n);P.sway(t,.05,8);teeth(w,t,-6.4+.55*t);ps=ss(.02,.20,t);q=max(0,t-HT);b2=math.exp(-7*q)*(q>0);J.set(0,0,-60,0)
        if A:
            rc=ss(.72,HT,t);use(n,0,0,0,.30);pose(n,torso=(.04+.10*rc,.10*rc,0),head=(-.02,.42-.1*rc,0));fst(n,-.98,.9,.55,lead=.20);J.set(0,.60,2.15+.04*sin(t*3),1.25,-.16,.82*(.01+ps*(1+.07*math.exp(-8*t)*sin(t*30)))*(1-.05*b2),0,.03*sin(t*3));hand(n,'L',lambda:T_(n,.55,.55,.72)().lerp(W(.36,1.66,1.40),rc),(.4,-.6,-.3));hand(n,'R',lambda:T_(n,-.62,.20,.45)(),(1,-.3,-.3));mlook(n,eye=1.15,brow=.15+.25*rc,browY=.6*(1-rc),smile=.0,mouth=.05,lx=.75,ly=-.15);T.set(-.15,3.28+.05*sin(t*3),.9,.15,.72,0,1,.22*sin(t*6),0,0,(1.6,.4))
        else:
            pt=ss(0,.16,v);use(n,0,0,0,0);pose(n,torso=(.05*pt,0,0),head=(-.05,.03,.03*sin(t*4)));fst(n,-.06,2.0,0,lead=.24);hand(n,'R',lambda:T_(n,-.50,.25,.60)().lerp(T_(n,-.20,.72,.92)(),pt),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.66,.10,.20)(),(1,-.3,-.3));mlook(n,eye=1.1,brow=.40,browY=.1,smile=.55,mouth=max(mo,.06),ly=.05);T.set(.92,2.72+.05*sin(t*3),1.7,-.25,.72,0,1.1,.3*sin(t*8),.05*sin(t*5),0,(1.5,1.5))
        OR.data.energy=150*ps if A else 210;R_.set(.50,1.62,1.5,t,HT,.45,2.6);DS.tick(.4+t,0,4.0,-2,-.4);SP.tick(.3+v,-.1,2.2 if not A else -60,1.3,1);sh=shk(t,HT,.06)+.010*sin(t*47)
        cam(t,1.35,lambda:LK((.50-t*.14+sh,1.95+sh,7.6-t*.40),(.16+.10*t,2.20,1.0),47,-.05+.04*t,focus=(-.1,2.1,1.2),f=6),lambda:LK((-.34+v*.20+sh,1.72+sh,6.4-v*.42),(.10,2.42,2.0),43,.05-.035*v,focus=(0,2.4,2.3),f=5))
    return f
# 29 --- it needs a name
@shot(3.2)
def name():
    S,w=truckset();L=LR(rev=0,tz=1.4);n,P=ren6();T=Tueng();m=Mochi(lab=1);m.gap();J=Job8(1.55);G3=glow3();OR=LT_(0,(.5,2.0,4.6),(0,2.0,1.5),(1,.56,.20),.9);R_=Ring7(3,0xffc040,2.6,.022);HT=2.38;SP=sparkle(13,34,(0xffe9a0,0xffb050,0xffffff));DS=DUST(40,5,(0xd8d0f0,0xffe2b0),.10,7)
    def f(t,u):
        c=0 if t<1.78 else 1 if t<2.30 else 2;v=t-(0,1.78,2.30)[c];S['tick'](t);mo=1.2*mv(163,t,.62);mn=1.6*mv(164,t,.72);tags(0,n);P.sway(t,.05,8);teeth(w,t,-4.9+.85*t);J.set(0,0,-60,0);m.set(0,-60,0);T.set(0,-60,0);sh=.014*sin(t*47)+shk(t,HT,.07)
        if c==0:
            use(n,0,0,0,.35);lk=ss(1.10,1.45,t);pose(n,torso=(.06,0,0),head=(.0+.12*lk,.35-.55*lk,0));fst(n,-.92,1.15,.45,lead=.18);both(n,.60,.30,.48);mlook(n,eye=1.2-.95*bump(.55,.67,t),brow=-.25,browY=.9,smile=-.15,mouth=.07,lx=lerp(.75,.1,lk),ly=lerp(.1,-.8,lk));J.set(1,.66,1.85+.04*sin(t*3),1.25,-.15,.86,0,.03*sin(t*3));T.set(.74,3.22+.05*sin(t*3),1.25,-.10,.95,mo,1,.25*sin(t*8),.05*sin(t*4),0,(.4,-.4),1+.05*sin(t*9)*(mo>0));m.set(-.15,0,2.3,.25,op=.24+.05*sin(t*27),eye=1.1,brow=-.55,browY=.7,lx=-.4,ly=.9,arm=(.3,.3),t=t,tong=-.25,tear=.5)
        elif c==1:use(n,0,0,0,0);gone(n);m.set(0,0,2.0,-.08,op=.30,eye=1.15,brow=-.6,browY=.9,lx=.0,ly=.95,arm=(.3,.3),t=t,tong=-.3,tear=.6,sc=1.0)
        else:
            j=ss(0,.12,v);use(n,0,0,0,0);pose(n,torso=(.14*j,0,0),head=(-.10,-.05,.02*sin(t*29)));fst(n,-.62,2.0,.10,lead=.28);both(n,.60,.20,.62);mlook(n,eye=1.2,brow=.45,browY=.3,smile=.2,mouth=max(mn,.10),lx=.15);J.set(2,.72,2.78+.04*sin(t*3),1.5,-.12,.82+.16*math.exp(-9*max(0,t-HT))*(t>HT),0,-.04);m.set(.80,0,1.9,-.35,op=.34+.3*ss(HT,HT+.15,t),eye=1.25,brow=-.3,browY=1.1,lx=-.5,ly=.9,arm=(.4,.4),t=t,tong=-.2)
        OR.data.energy=150+120*(c==2);R_.set(-.4,2.5,2.9,t,HT,.45,3.2);SP.tick(max(0,t-HT)*1.3+.1,.1,2.2 if t>HT else -60,2.2,1);DS.tick(.4+t,0,4.0,-2,-.4)
        if c==0:LK((.46-t*.16+sh,1.95+sh,7.4-t*.35),(.00,2.28,1.1),47,-.05+.035*t,focus=(0,2.2,1.4),f=6)
        elif c==1:LK((.18-v*.16+sh,.80+sh,5.1-v*.5),(.0,.72,2.3),34,.03-.03*v,focus=(0,.7,2.7),f=6)
        else:LK((.58-v*.14+sh,1.85+sh,7.4-v*.5),(.34,2.15,2.0),47,.05-.04*v,focus=(0,2.2,2.3),f=5.5)
    return f
# 30 --- being delivered
@shot(2.6)
def stamp():
    S,w=truckset();L=LR(rev=0,tz=1.4);n,P=ren6();m=Mochi(lab=2);m.gap();SM=Stamp8();G3=glow3();OR=LT_(150,(.5,2.4,4.6),(0,1.2,1.5),(1,.62,.30),.9);R_=Ring7(3,0xffc040,2.6,.022);DS=DUST(50,1.4,(0xffe2b0,0xffffff),.06,5);HT=.40;D2=DUST(50,4,(0xd8d0f0,0xffe2b0),.14,6);BK=1.15+.30;BL=LT_(700,(5.5,7.5,4.0),(0,5.0,-4),(.70,.78,1),2.4)
    def f(t,u):
        A=t<1.15;v=max(0,t-1.15);S['tick'](t);tags(0,n);P.sway(t,.05,8);q=max(0,t-HT);b2=math.exp(-7*q)*(q>0);st=ss(1.15,BK,t);z=-2.6+.6*t if A else lerp(-1.0,.12,1-(1-st)**2);qq=max(0,t-BK);jk=.10*math.exp(-6*qq)*sin(qq*26)*(qq>0);m.stamp(1 if t>HT else 0);sh=shk(t,HT,.12)+shk(t,BK,.16)
        if A:
            gone(n);teeth(w,t,z);m.set(0,0,2.0,-.06,op=.02+.06*b2,eye=.06,sq=1-.28*b2*math.cos(q*24),arm=(.15+.5*b2,.15+.5*b2),t=t,tong=-.3);hide(m.tg,True);d=ss(.05,HT,t)**2;up=ss(HT+.14,HT+.5,t);SM.set(.0,lerp(4.2,1.40,d)+2.8*up if t>.02 else 4.2,2.0,.10*(1-d)+.3*up,0,.25*(1-d)+.35*up)
        else:
            SM.set(0,-60,0);w.sign(0 if v<.72 else 2);ey=ss(BK,BK+.18,t);w.set(0,z,0,t,roll=z/1.25,bob=.05*(t<BK),lid=lerp(.25,-.05,ey)+.9*bump(.95,1.07,v),lx=0,ly=-.95,brow=lerp(.28,-.25,ey),spin=5.2+t*4.5*(t<BK)+(BK*4.5+jk*2)*(t>=BK),tilt=.03*jk*10);w.pipe(*PIPE_UP(z))
            use(n,0,0,0,0);lean=.10+.08*bump(BK-.1,BK+.3,t);pose(n,torso=(.16+lean,0,.008*sin(t*35)*(qq<.4)),head=(.05,0,0));kneel(n,-.45,2.05,.15,.75);pose(n,torso=(.22+lean,0,.008*sin(t*35)*(qq<.4)),head=(-.06,-.05,0));kneel(n,-.45,2.05,.15,.75);hand(n,'L',lambda:m.B.matrix_world@V((.30,-.35,1.34)),(1,.1,-.3));hand(n,'R',lambda:m.B.matrix_world@V((-.55,-.55,.85)),(1,-.3,-.3));op_=ss(.62,.80,v);mlook(n,eye=lerp(.05,1.25,op_),brow=-.5,browY=.3+.7*op_,smile=-.35,mouth=.10+.05*op_,lx=-.55*op_*0,ly=.1);m.set(.62,0,2.25,-.10,op=.10+.16*ss(.75,.95,v),eye=1.2,brow=-.55,browY=.9,lx=.0,ly=.2,arm=(.3,.3),arx=(.4,.4),t=t,tong=-.25,tear=.0)
        R_.set(0,1.30,2.7,t,HT,.45,3.0);DS.tick(q*2.0,0,1.3 if t>HT else -60,2.2,1);D2.tick(qq*1.4,0,.3 if qq>0 else -60,1.2,1.6)
        cam(t,1.15,lambda:LK((.40-t*.22+sh,1.75+.05*t+sh,5.9-t*.35),(.0,1.10+.10*t,2.1),39,-.04+.035*t,focus=(0,1.0,2.5),f=5),lambda:LK((.70-v*.26+sh*.6,1.35+sh*.6,7.6-v*.35),(.02,2.95+.55*ss(.5,1.0,v),.5),54,.05-.035*v,focus=(0,2.2,2.0),f=8))
    return f
