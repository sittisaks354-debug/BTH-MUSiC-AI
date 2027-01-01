"""EP.8 part 4: a name, a promise, five parcels in one gulp, and a question he cannot answer."""
from s8c import *
from world5 import _rm
def mine(m):m.gap();m.stamp(1);return m
def dark(w):w.set(0,-60,0);w.pipe((0,-60,0),(0,-61,0),(0,-62,0),(0,-63,0))
# 31 --- beep, beep, sorry
@shot(2.8)
def back():
    S,w=truckset();N=[];L=LR(rev=0,tz=1.2);n,P=ren6();m=mine(Mochi(lab=2));BL=LT_(900,(5.5,7.5,2.0),(0,5.0,-10),(.70,.78,1),2.4);WF=LT_(700,(-4.5,4.0,-1.0),(0,5.0,-11),(1,.70,.42),1.6);GE=[inst(general(i),s=1.25) for i in(0,1,2)];WB=LT_(0,(-.4,5.4,2.6),(0,.6,1.2),(1,.80,.55),.7);DS=DUST(40,1.6,(0xd8d0f0,0xffe2b0),.08,6);D2=DUST(40,5,(0xd8d0f0,0xffe2b0),.12,7);T0=(.08,.30,.54);HX=((-.95,1.05,0),(1.10,.85,0),(.06,.14,1.30));HL8=hill8(S['L'])
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);tags(0,n);P.sway(t,.04,5);w.sign(3);HL8(not A)
        if A:
            bw=bump(.55,1.30,t);z=-5.2-7.5*ss(0,1.5,t)**1.2;w.set(0,z,0,t,roll=z/1.25,bob=.05,lid=.10+.5*bw,lx=.2*sin(t*3),ly=-.7,brow=-.42,spin=0,tilt=.16*bw,lights=.25);w.pipe(*PIPE_UP(z));D2.tick(.3+t,0,.3,z+3,1.4);WF.location=W(-4.5,4.0,z+10);WB.data.energy=0;[pos(o,0,-60,0) for o in GE]
            use(n,0,0,0,PI);pose(n,torso=(.42*bump(.85,1.60,t),0,0),head=(-.06,.0,0));fst(n,-.85,1.7,PI,lead=.06);both(n,.50,.12,.36);mlook(n);m.set(.80,0,1.6,PI-.15,op=.35,arm=(.3,lerp(.3,2.3,ss(.4,.7,t))+.35*sin(t*12)),t=t)
        else:
            w.set(0,-60,0);w.pipe((-4,9,-7),(-3.6,10,-3),(-2.6,8.0,.8),(-1.5,4.3,.9));WB.data.energy=380;hug=ss(.80,1.0,v);gone(n)
            for o,t0,(x,z,h_) in zip(GE,T0,HX):
                q=max(0,v-t0);k=min(1,q/.26);y=lerp(3.6,h_,k**2)+.34*abs(sin(min(PI,max(0,q-.26)*12)))*(q>.26);pos(o,lerp(-1.4,x,k),y if v>t0 else -60,lerp(.9,z,k));rot(o,0,.25*(x<0)-.2*(x>0),3.2*(1-k))
            m.set(.06,.0,.10,-.05,op=.34+.35*bump(.05,.5,v)*(v<.5)+.05*sin(t*15)-.10*bump(.78,.92,v),eye=1.15,brow=-.3,browY=1,lx=lerp(-.8,.8,ss(.3,.5,v)),ly=-.1,happy=1 if v>.62 else 0,blush=ss(.6,.8,v),arm=(1.0+.5*sin(t*15),1.0-.5*sin(t*15)),arx=(.5,.5),t=t,bounce=.0,sq=1-.14*math.exp(-9*max(0,v-.80))*(v>.80)+.03*sin(t*15),tong=-.2);DS.tick(max(0,v-.36)*1.6,0,.1,1.0,1.2);D2.tick(0,0,-60,0,1)
        cam(t,1.60,lambda:LK((.45-t*.20,2.2+.05*t,8.9-t*.35),(-.03,3.85,-7),52,-.03+.03*t,focus=(0,2.8,-4),f=12),lambda:LK((.30-v*.14,1.35,5.9-v*.42),(.05,1.42,.3),46,.05-.04*v,focus=(0,1,.8),f=7))
    return f
# 32 --- that is the name of a sweet
@shot(3.0)
def candy_():
    S=nook();L=light8(tz=.3);m=mine(Mochi(lab=2));n,P=ren6();ST=steam(16);SP=sparkle(15,14,(0xff8aa0,0xffd0d8));DS=DUST(18,1.0,(0xd8d0f0,0xffffff),.05,4)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);tags(0,n);mo=mv(165,t,.62);an=ss(.05,.2,t)*(1-ss(1.0,1.35,t));bl=ss(1.05,1.4,t);j=abs(sin(t*10))*an
        if A:gone(n);m.set(.02,0,0,-.06+.55*ss(1.25,1.55,t),op=.34+.95*mo,eye=1.1-.15*bl,brow=lerp(.55,-.25,bl),browY=.2+.4*bl,lx=-.55*bl,ly=-.25*bl,arm=(lerp(1.4+.7*sin(t*19),.4,bl),lerp(1.4-.7*sin(t*19),.4,bl)),arx=(.4,.4),bounce=.20*j,sq=1+.08*(j-.4),blush=bl,t=t,tilt=.07*an,tong=-.25);DS.tick((t*3)%1,0,0,.3,1)
        else:
            sits(n,t,-.66,.85,.62);hand(n,'L',lambda:T_(n,.56,.10,.45)(),(1,-.2,-.3));hand(n,'R',lambda:T_(n,-.60,.22,.55)(),(1,-.2,-.3));rot(n['head'],-.02,.14,.16*ss(.2,.5,v));mlook(n,eye=1.0-.9*bump(.5,.62,v),brow=-.10,browY=.6,smile=.8,mouth=.05,lx=.55,ly=-.05);m.set(.80,0,-.25,lerp(.75,.45,ss(.7,1.0,v)),op=.30+.90*mo,eye=.95,brow=-.30,browY=.6,lx=lerp(.3,-.95,ss(.55,.8,v)),ly=-.1,arm=(.3,.3),arx=(1.1+.12*sin(t*12),1.1-.12*sin(t*12)),blush=1,t=t,tong=-.25,sq=1+.015*sin(t*13));DS.tick(0,0,-60,0,1)
        ST(t,.02 if A else .92,1.30,-.3,.75,.9*(an if A else .5*bl));SP.tick(v*1.1,.92,1.5 if not A else -60,-.1,1)
        cam(t,1.60,lambda:LK((.28-t*.14,1.02,4.7-t*.26),(.02,1.08+.05*j,-.1),43,.05-.04*t,focus=(.0,1.0,.5),f=5),lambda:LK((.30-v*.16,1.42,6.3-v*.40),(.10,1.24,.3),47,-.04+.03*v,focus=(.1,1.2,.9),f=5.5))
    return f
# 33 --- he has never lost a parcel
@shot(6.0)
def vow():
    S=nook();L=light8(.95,tz=.3);m=mine(Mochi(lab=2));n,P=ren6();LN=lantern(0,0,0,.62,.25,9,0);WL=LT_(60,(-.9,1.5,2.6),(-.5,1.9,.8),(1,.70,.36),.4);HL=LT_(0,(1.6,3.6,-1.6),(-.2,2.0,.9),(1,.80,.50),.5);GE=S['ge'];pos(GE[0],-2.0,0,-1.9);pos(GE[1],2.05,0,-1.6);pos(GE[2],-1.25,0,-2.5);SP=sparkle(17,20,(0xffe9a0,0xffd070))
    def f(t,u):
        c=0 if t<2.0 else 1 if t<3.6 else 2;v=t-(0,2.0,3.6)[c];S['tick'](t);tags(0,n);P.sway(t,.02,3);mo=1.25*(mv(166,t,.60) or mv(167,t,.60));pos(LN,-1.55,.02,1.6);br=.012*sin(t*2.2)
        k=ss(3.55,4.3,t);X,Z=(-.55,.95);yw=.55 if c!=2 else .40
        def body():
            use(n,0,0,0,yw);pose(n,torso=(.10+br+.04*k,0,0),head=((-.02+.05*bump(.5,1.1,t)) if c<2 else .02,(.16 if c!=2 else .08)+.04*sin(t*1.3),.05*sin(t*1.7)+(.05 if c==2 else 0)));kneel(n,X,Z,yw,.95)
        body()
        if c==0:hand(n,'R',lambda:T_(n,-.20,.78+.03*sin(t*5),.90)().lerp(T_(n,-.50,.30,.60)(),ss(1.5,1.9,t)),(1,-.5,-.3));hand(n,'L',lambda:T_(n,.55,.25,.62)(),(1,-.3,-.3))
        else:
            r_=ss(0,.4,v) if c==1 else 1;tp=lambda:m.H.matrix_world@V((-.30,-.55,LH+.14));hand(n,'L',lambda:T_(n,.58,.02,.34)().lerp(tp(),r_ if c==2 else .0 if v<.0 else r_*.0+ss(.8,1.3,v)),(1,-.1,-.3));hand(n,'R',lambda:T_(n,-.50,.30,.60)(),(1,-.3,-.3))
        mlook(n,eye=(1.05,1.0,1.08)[c]-.95*bump(1.30,1.42,t)-.95*bump(2.9,3.02,t)-.95*bump(5.35,5.47,t),brow=(.10,.05,.02)[c],browY=.45,smile=(.25,.40,.60)[c],mouth=max(mo,.04),lx=(.35,.45,.22)[c],ly=(-.30,-.25,-.12)[c],wet=0)
        m.set(.72 if c!=2 else .78,0,-.05 if c!=2 else .10,-.55,op=.30+.05*ss(3.0,3.4,t)-.04*k,eye=1.05+.12*ss(2.2,2.8,t)-.95*bump(2.55,2.67,t)-.9*bump(4.7,4.82,t),brow=-.45,browY=.5+.4*ss(2.2,2.8,t),lx=-.55,ly=.55,arm=(.25,.25),arx=(.35*ss(2.2,2.7,t),.35*ss(2.2,2.7,t)),t=t,tong=-.25,tear=.8*ss(4.2,4.8,t),sq=1-.05*bump(4.0,4.5,t))
        WL.data.energy=(60,70,80)[c];HL.data.energy=(120,160,200)[c];SP.tick(.2+v*.7,-.1,1.6 if c==2 else -60,.6,1)
        if c==0:LK((.62-v*.20,1.72+.03*v,5.0-v*.26),(-.30,1.92,.8),40,.04-.02*v,focus=(-.5,2.0,1.3),f=4)
        elif c==1:LK((.55-v*.22,1.40,6.7-v*.42),(.10,1.35,.4),45,-.04+.03*v,focus=(0,1.4,.8),f=6)
        else:LK((.34-v*.16,1.62+.02*v,5.3-v*.30),(.06,1.62,.8),43,.035-.02*v,focus=(-.3,1.8,1.2),f=4)
    return f
# 34 --- you said it
@shot(2.9)
def hide8():
    S=nook();L=light8(.9,tz=.3);m=mine(Mochi(lab=2));n,P=ren6();WL=LT_(60,(-1.2,1.5,2.6),(0,.9,.4),(1,.70,.36),.4);IN=LT_(0,(0,.75,.15),(0,1.05,.55),(.78,.70,1),.2);SP=sparkle(19,16,(0xffe9a0,0xbfe8ff))
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](t);gone(n);mo=mv(168,t,.50);cl=ss(.05,.35,t);m.set(0,0,0,-.10 if A else .05,op=lerp(.36,.15,cl)+.62*mo,eye=1.05-.95*bump(1.05,1.17,t)-.9*bump(2.55,2.67,t),brow=-.45,browY=.5,lx=.2*sin(t*1.4) if A else 0,ly=lerp(.3,.05,cl),arm=(lerp(.3,1.15,cl),lerp(.3,1.15,cl)) if A else (.3,.3),arx=(lerp(.2,2.2,cl),lerp(.2,2.2,cl)) if A else (.25,.25),t=t,tong=-.3,blush=.9,tear=ss(.6,1.0,t),sq=1-.05*cl+.014*sin(t*11));hide(m.tg,mo<.05);IN.data.energy=14;SP.tick(.2+t*.5,0,1.4,-.4,1)
        cam(t,1.50,lambda:LK((.28-t*.14,1.05,4.5-t*.26),(.0,.88,.1),41,-.04+.03*t,focus=(0,.9,.6),f=4.5),lambda:LK((.0+v*.10,1.02,3.7-v*.30),(.10,1.00,.4),37,.03-.03*v,focus=(0,1.0,.6),f=4.5))
    return f
SHOTS['hide']=SHOTS.pop('hide8');DURS['hide']=DURS.pop('hide8')
# 35 --- a voice in a telephone should not be able to do that
@shot(4.4)
def cry():
    S=nook();L=light8(tz=.3);T=Tueng();T.sad=1;n,P=ren6();m=mine(Mochi(lab=2));DR=[droplet() for _ in range(6)];SPL=blocky.Cubes(20,.5,.5,(0x9fdcff,0xffffff),3,.03,1.2);WL=LT_(70,(1.4,2.2,3.0),(0,2.2,.8),(1,.72,.40),.5)
    def f(t,u):
        A=t<2.45;v=max(0,t-2.45);S['tick'](t);tags(0,n);ma=mv(169,t,.60);mb=1.3*mv(170,t,.60);sb=.03*abs(sin(t*8.5))*(A or v<.9);P.sway(t,.02,3)
        if A:
            use(n,0,0,0,.3);pose(n,torso=(.03,0,0),head=(-.02,.30,.04*sin(t*2)));fst(n,-1.15,-.55,.35,lead=.1);both(n,.56,.10,.36);mlook(n,eye=1.1+.2*ss(.8,1.1,t),browY=.5+.5*ss(.8,1.1,t),brow=-.15,smile=.05,mouth=.05,lx=.7,ly=.1);X,Y,Z,yw,sc=.15,1.62+.05*sin(t*2.6)+sb,1.35,-.08,1.35;m.set(1.25,0,-1.1,-.3,op=.22,eye=1.1,browY=.6,lx=-.4,ly=.6,arm=(.2,.2),t=t)
        else:
            tl=ss(.15,.5,v);wp=ss(.55,.95,v);use(n,0,0,0,.35);pose(n,torso=(.06,0,0),head=(.0,.26,-.20*tl));fst(n,-.66,.75,.42,lead=.14);hand(n,'L',lambda:T_(n,.60,.20,.50)().lerp(W(.38,1.74+.05*sin(t*6),1.15),wp),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.56,.10,.36)(),(1,-.3,-.3));mlook(n,eye=1.1-.95*bump(1.1,1.22,v),brow=-.15,browY=.8,smile=.50,mouth=max(mb,.05),lx=.62,ly=.05);X,Y,Z,yw,sc=1.0,2.34+.05*sin(t*2.6)+sb,.95,-.55-.5*ss(1.1,1.5,v),.95;m.set(0,-60,0)
        T.set(X,Y,Z,yw,sc*(1),ma if A else .10*(v<1.2),(.72+.10*sin(t*5)) if A else lerp(.9,.25,ss(1.1,1.4,v)),.10*sin(t*6),.08*sin(t*2.2),.10*sin(t*8.5)*(A or v<.9),(1.9+.2*sin(t*9),1.9-.2*sin(t*9)) if A else (.5,.5),1+.05*sin(t*8.5)*(A or v<.9));f.X=(X,Y,Z,yw,sc,A,v)
        WL.data.energy=70
        cam(t,2.45,lambda:LK((.34-t*.10,1.72,4.9-t*.28),(.02,1.72,1.0),41,-.03+.02*t,focus=(.1,1.7,1.5),f=4.5),lambda:LK((.46-v*.15,1.95,6.2-v*.40),(.20,2.15,.8),43,.035-.025*v,focus=(0,2.2,1.1),f=5.5))
    def tk(t):
        X,Y,Z,yw,sc,A,v=f.X
        for i,o in enumerate(DR):
            q=(t*.9+i/6)%1;sd=1 if i%2 else -1;on=A or (v<1.0 and i<2)
            if not on:pos(o,0,-60,0);continue
            a=sd*.215*sc;zz=.42*sc+.02;x=X+a*math.cos(yw)+zz*math.sin(yw);z=Z-a*math.sin(yw)+zz*math.cos(yw);g=max(0,q-.45)/.55;y=Y+(.10-.34*min(1,q/.45))*sc-1.5*g*g;pos(o,x+sd*.10*g,y,z+.15*g);rot(o,0,yw,0);o.scale=(.85*sc*min(1,q*6),)*3
        SPL.tick(0,0,-60,0,1)
    LATE.append(tk);return f
# 36 --- there is no bottom in there
@shot(3.6)
def gulp():
    S=nook(tx=-60);L=light8(tz=.3);F5=Five8(-1.15,.45,.35);m=mine(Mochi(lab=2));n,P=ren6();ST=steam(10);SP=sparkle(21,26,(0xffe9a0,0xffb050));R_=Ring7(2,0xfff2d0,2.0,.02);RA=Ring7(3,0xffd070,2.0,.02);ORD=(3,2,1,0,4);H0=[]
    def f(t,u):
        c=0 if t<1.20 else 1 if t<2.45 else 2;v=t-(0,1.20,2.45)[c];S['tick'](t);tags(0,n);mo=mv(171,t,.62);P.sway(t,.03,5);F5.home(-1.15 if c==0 else -1.55,.45 if c==0 else .35,.35);f.c,f.v=c,v
        if c==0:
            pt=ss(.15,.45,t);use(n,0,0,0,.0);pose(n,torso=(.02,0,0),head=(.0,.35*sin(t*3.0)*pt,0));fst(n,-1.95,-.75,.45,lead=.1);hand(n,'L',lambda:T_(n,.60,.20,.45)().lerp(T_(n,.50,.85,.95)(),pt),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.55,.12,.36)(),(1,-.3,-.3));mlook(n,eye=1.05,browY=.6,smile=.3,lx=.5,ly=-.3)
            o_=ss(.62,1.10,t);m.set(.72,0,.15,-.50,op=.30+1.05*o_+.1*sin(t*15)*(1-o_),eye=1.1,brow=.25,browY=.3,lx=-.8,ly=lerp(.5,.1,pt),arm=(.5+.7*o_,.5+.7*o_),arx=(.5,.5),t=t,tong=.3+.5*o_,hang=.2,sq=1+.10*o_,tilt=-.12*o_)
        elif c==1:
            gone(n);g=sum(math.exp(-11*max(0,v-(.20+.20*i+.24)))*(v>.20+.20*i+.24) for i in range(5));m.set(.55,0,.10,-.62,op=1.45-.12*g,eye=1.0,brow=.35,lx=-.5,arm=(1.2,1.2),arx=(.3,.3),feet=(.06*sin(t*20),-.06*sin(t*20)),t=t,tong=.75,hang=.1,sq=1-.13*g,tilt=-.16,blush=0)
        else:
            use(n,0,0,0,.35);pose(n,torso=(-.05,0,0),head=(.06,.30,.0));fst(n,-.98,.15,.45,lead=.08);both(n,.62,.30,.40);mlook(n,eye=1.35,browY=1.2,brow=-.1,smile=.1,mouth=.16,lx=.7,ly=-.35);b=bump(.0,.30,v);m.set(.44,0,.75,-.20,op=.16+.55*bump(.02,.22,v)*0+.90*mo,eye=1.0,brow=.30,browY=.2,lx=-.3,ly=.0,happy=1 if v>.85 else 0,arm=(.45+.2*sin(t*8)*(v>.1),.45),arx=(1.0,1.0),t=t,tong=-.25,sq=1+.10*math.exp(-5*v)*sin(v*26),blush=.6);ST(t,0,-60,0,1,0)
        SP.tick(v*1.2,.6,1.6 if c==2 else -60,.5,1);R_.set(.55,1.35,.6,t,1.2+1.05,.4,2.4);RA.set(0,-60,0,0,9);ST(0,0,-60,0,1,0)
        if c==0:LK((.34-v*.16,1.55,6.6-v*.45),(-.18,1.35,.2),47,-.04+.03*v,focus=(0,1.2,.5),f=7)
        elif c==1:LK((-.55+v*.30,1.55,5.6-v*.45),(.02,1.45,.2),47,.07-.06*v,focus=(.3,1.2,.5),f=7)
        else:LK((.30-v*.14,1.30,5.7-v*.30),(-.06,1.30,.6),46,-.03+.025*v,focus=(.2,1.2,1.0),f=5)
    def tk(t):
        if f.c==2:F5.home(0,0,0,(0,)*5);[p.set(0,-60,0) for p in F5.P];return
        if f.c==1:
            bpy.context.view_layer.update();h=m.mouth();
            for j,i in enumerate(ORD):
                p=F5.P[i];q=(f.v-(.20+.20*j))/.26
                if q<0:continue
                if q>=1:p.set(0,-60,0);continue
                a=p.G.location;x0,y0,z0=a.x,a.z,-a.y;sc=.80 if i<4 else .62;k=ss(0,1,q);p.set(lerp(x0,h.x,k),lerp(y0,h.z-.15,k)+1.1*math.sin(PI*q),lerp(z0,-h.y+.1,k),.35+3*q,2.2*q,0,1,sc*(1-.62*q*q))
    LATE.append(tk);return f
def ride(n,m,t,x=.60,y=1.52,z=-.62,sc=.62,yaw=0,**k):
    """Mochi sits on the pack and looks over his shoulder. to be called in LATE"""
    bpy.context.view_layer.update();p=T_(n,x,y,z)();m.set(p.x,p.z+.02*sin(t*6),-p.y,yaw,sc=sc,t=t,**k);bpy.context.view_layer.update()
def gold(e=900,z=-19.0,to=-12):return LT_(e,(0,4.0,z),(0,2.0,to),(1,.76,.42),2.4)
# 37 --- light
@shot(2.8)
def light():
    S=plaza(back=1);L=LR(tz=-10);n,P=ren6();m=mine(Mochi(lab=2));DS=DUST(50,2.4,(0xffe2b0,0xffffff),.07,6);SP=sparkle(23,40,(0xffe9a0,0xffd070,0xffffff));GL=gold(0);FL=LT_(0,(0,5.5,-8.0),(0,1.5,-15),(1,.74,.42),2.4);R_=Ring7(2,0xffe0a0,2.0,.02)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);L.on(0 if A else 1,1.0);S['tick'](t);P.sway(t,.05,7);tags(0,n);f.A=A;pos(S['gate'].G,0,-60 if A else 0,-17);op=ss(.10,1.05,v);S['gate'].op(0 if A else op)
        if A:
            sq=bump(.02,.34,t);q=clamp((t-.30)/.62,0,1);y=1.35*4*q*(1-q);ld=bump(.92,1.16,t);use(n,0,0,0,PI);pose(n,torso=(.16*sq+.12*ld-.10*math.sin(PI*q),0,.05*sin(t*5)),head=(.05*sq-.14*math.sin(PI*q),.10*sin(t*4),0));fst(n,0,-10.6,PI,lead=.10);n['root'].location.z+=y-.16*sq-.14*ld
            if 0<q<1:foot(n,'L',(-.27,y-.05+.10,-10.5+.25*math.sin(PI*q)),PI,.5);foot(n,'R',(.27,y-.05+.22*math.sin(PI*q),-10.5+.35*math.sin(PI*q)),PI,.7)
            w_=math.sin(PI*q);[hand(n,sd,lambda q_=q_:T_(n,q_*lerp(.62,1.35,w_),lerp(.15,1.10,w_),.25)(),(1,-.3,-.3)) for sd,q_ in(('L',1),('R',-1))];mlook(n,eye=1.2+.15*w_-.95*bump(1.25,1.37,t),brow=-.05,browY=.9,smile=.9,mouth=.14+.34*w_,ly=.1);GL.data.energy=300;GL.location=W(0,4.2,-17.5);DS.tick(max(0,t-.92)*2,0,.1 if t>.92 else -60,-11,1.2);R_.set(0,.1,-10.8,t,.94,.5,3.0,flat=1);FL.data.energy=0;SP.tick(.1+t*.8,0,3.0,-10.5,1)
        else:
            use(n,0,0,0,PI);d=max(0,v-.35)*1.5;walk(n,-.05,-9.4,PI,d,.85,0,.6);rot(n['head'],-.14,.0,0);both(n,.60,.22,.36);mlook(n);GL.data.energy=0;FL.data.energy=200;DS.tick(0,0,-60,0,1);R_.set(0,-60,0,0,9);SP.tick(.2+v*.8,0,4.0,-14,1)
        cam(t,1.50,lambda:LK((-.40+t*.18,1.70,-16.6+t*.35),(.04,2.45,-10.5),44,.05-.04*t,focus=(0,2.4,-10.6),f=7),lambda:LK((.42-v*.16,2.0,-1.9-v*.55),(.02,4.10,-15),50,-.03+.025*v,focus=(0,3,-11),f=12))
    def tk(t):
        if f.A:ride(n,m,t,yaw=PI-.15,op=.42+.14*abs(sin(t*9)),eye=1.1,happy=1 if t>.45 else 0,blush=.6,arm=(1.3+.6*sin(t*17),1.3-.6*sin(t*17)),browY=.5,tong=-.2)
        else:ride(n,m,t,yaw=PI,op=.34,arm=(.5,.5))
    LATE.append(tk);return f
NT=lambda m,f=.70,y=.62:(lambda:m.B.matrix_world@V((0,-f,y)))
def handtags(G,tk_,m,t,y=.30,fw=.95,sc=1.0,a=.10,rx=0,xo=.38):
    """the string of names hangs between his two hands"""
    p=m.B.matrix_world@V((xo,-fw,y));pos(G,p.x,p.z,-p.y);rot(G,rx,f_yaw(m),.03*sin(t*2));G.scale=(sc,)*3;tk_(t,a)
def f_yaw(m):return m.yw
# 38 --- why did you keep these
@shot(2.8)
def tags8():
    S=plaza(back=1,gate=0);L=LR(tz=-11,k=.92);n,P=ren6();m=mine(Mochi(lab=2));GL=gold(560,-18.5);G,tg=ninefall();SP=sparkle(25,26,(0xffe9a0,0xffd070))
    def f(t,u):
        A=t<1.35;v=max(0,t-1.35);L.on(0,.92);S['tick'](t,1);P.sway(t,.04,5);tags(0,n);f.A,f.v=A,v;d=.95*t if A else 1.28+.25*min(v,.5);use(n,0,0,0,PI);walk(n,-.30,-9.4,PI,d,.85,0,.6);rot(n['head'],-.05,(-.0 if A else -.42*ss(.25,.6,v)),.03*sin(t*5));both(n,.60,.20,.36);mlook(n,eye=1.05-.95*bump(.5,.62,t),browY=.4,smile=.55 if A else .35,mouth=.05,lx=0 if A else .85*ss(.25,.6,v),ly=.1);SP.tick(.2+t*.5,0,2.6,-11,1)
        z=-9.4-d
        cam(t,1.35,lambda:LK((-.50+t*.16,1.90,z-6.3+t*.20),(-.55,2.65,z),46,-.04+.03*t,focus=(0,2.5,z-.4),f=6),lambda:LK((-.55+v*.10,2.62,z-5.0+v*.25),(-.68,2.72,z),43,.04-.03*v,focus=(.3,2.8,z-.2),f=5))
    def tk(t):
        mo=mv(172,t,.60);m.yw=PI-.10;pu=ss(.55,1.05,t);ride(n,m,t,x=.62,y=1.62,z=-.55,sc=.70,yaw=PI-.10,op=.30+.95*mo,eye=1.1-.95*bump(1.9,2.0,t),brow=.10-.3*pu,browY=.3+.4*pu,lx=-.2+(-.4*ss(.2,.5,f.v) if not f.A else 0),ly=-.8 if f.A or f.v<.9 else -.2,arm=(.30+.3*sin(t*13)*(1-pu),.30-.3*sin(t*13)*(1-pu)),arx=(lerp(.5,1.35,pu),lerp(.5,1.35,pu)),tong=-.25)
        if pu<.02:pos(G,0,-60,0)
        else:handtags(G,tg,m,t,y=lerp(-.1,.20,pu),fw=1.30,sc=lerp(.5,.95,pu),a=.14)
    LATE.append(tk);return f
SHOTS['tags']=SHOTS.pop('tags8');DURS['tags']=DURS.pop('tags8')
# 39 --- not even his own mother
@shot(6.2)
def hook():
    S=plaza(back=1,gate=0);L=LR(tz=-11,k=.86);n,P=ren6();m=mine(Mochi(lab=2));GL=gold(460,-18.5);G,tg=ninefall();SP=sparkle(27,30,(0xffe9a0,0xffd070));WT=LT_(60,(-.4,3.6,-14.2),(.4,2.6,-11),(1,.80,.50),.5)
    def f(t,u):
        c=0 if t<1.60 else 1 if t<3.05 else 2;v=t-(0,1.60,3.05)[c];L.on(0,(.92,.86,.80)[c]);S['tick'](t,1);P.sway(t,.02,3);tags(0,n);f.c,f.v=c,v;use(n,0,0,0,PI);sm=1-ss(.5,1.4,t);pose(n,torso=(.02*sin(t*1.8),0,0),head=(.0,(-.42 if c<2 else lerp(-.42,0,ss(1.3,2.1,v)))+.02*sin(t*1.2),.0 if c<2 else .05*ss(.2,.8,v)+(.0)));fst(n,-.30,-11.0,PI,lead=.10);both(n,.58,.12,.34)
        lo=ss(1.55,2.3,v) if c==2 else 0;mlook(n,eye=(1.05 if c<2 else 1.25-.30*lo)-.95*bump(.9,1.02,t)-.95*bump(4.25,4.37,t)-.9*bump(5.5,5.62,t),brow=-.10-.45*ss(.4,1.2,t),browY=.5+.3*(c==2),smile=.35*sm-.30*(1-sm),mouth=.05+.03*(c==2),lx=.85 if c<2 else lerp(.85,0,ss(1.3,2.1,v)),ly=.1-.55*lo,wet=.5*ss(.5,1.5,v)*(c==2));SP.tick(.2+t*.35,0,2.4,-11,1)
        if c==0:LK((-.60+v*.08,2.70,-16.2+v*.24),(-.68,2.74,-11.5),42,.03-.02*v,focus=(.3,2.7,-11.3),f=5)
        elif c==1:LK((-1.10+v*.08,2.55,-15.3+v*.24),(-.92,2.58,-11.5),40,-.03+.025*v,focus=(.4,2.4,-11.8),f=5)
        else:LK((-.45+v*.05,2.35+.02*v,-17.6+v*.24),(-.50,3.05,-11),45,-.02+.008*v,focus=(0,2.6,-11.3),f=6)
    def tk(t):
        mo=mv(173,t,.58) or mv(174,t,.58);c,v=f.c,f.v;m.yw=PI-.10;up=ss(.0,.5,v) if c==2 else 0;ride(n,m,t,x=.66,y=1.62,z=-.55,sc=.70,yaw=PI-.10+(.22*up),op=.28+.90*mo,eye=.98-.95*bump(1.1,1.22,t)-.95*bump(3.4,3.52,t),brow=-.50,browY=.45,lx=(.5*sin(t*1.9)) if c<2 else -.55*up,ly=-.85 if c<2 else lerp(-.85,-.15,up),arm=(.30,.30),arx=(1.35-.35*ss(1.2,2.2,v)*(c==2),)*2,tong=-.25)
        handtags(G,tg,m,t,y=.16-.16*ss(1.2,2.2,v)*(c==2),fw=1.32,sc=1.0,a=.08)
    LATE.append(tk);return f
