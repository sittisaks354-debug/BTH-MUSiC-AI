"""EP.7 last part: five stars, the door, and everything four friends left with him."""
from s7c import *
from world5 import _rm
def gwarm(e=900,z=-15.0):return LT_(e,(0,4.2,z),(0,1.8,-6),(1,.76,.44),2.6)
def fivecard(w=1.9):
    G=starcard(5,None,w)
    def d(dr):dr.rectangle([0,0,760,240],fill='#fff6e2');dr.rectangle([10,10,750,230],outline='#8a80b8',width=10);ltext(dr,380,112,'"ขอบใจ"',130,'#5a4a90',700)
    e=empty(G);pos(e,.0,-w*.42,.02);tb(w*.62+.05,w*.196+.05,.04,_rm('sc6p',0x8a80b8,.4,emit=.4),0,0,-.03,.02,e);film.card(w*.62,w*.196,ptx7('thx',760,240,d,emit=.42),0,0,0,e);return G
class Pad7:
    """the orange screen with an empty line to sign on"""
    def __init__(s,w=1.25):
        def d(k):
            def g(dr):
                dr.rectangle([0,0,800,620],fill='#fff6e2');dr.rectangle([0,0,800,150],fill='#ff7a14');ltext(dr,400,80,'เซ็นรับของ',104,'#ffffff',700);dr.line([90,500,710,500],fill='#b89a70',width=10);ltext(dr,120,452,'x',80,'#b89a70',60)
                if k:dr.ellipse([300,230,520,480],fill='#8a84b0');dr.ellipse([330,262,490,450],fill='#a8a2cc');ltext(dr,640,400,'✓' if 0 else 'ok',100,'#e05a10',160)
            return g
        G=s.G=empty();h=w*.775;tb(w+.10,h+.10,.07,_rm('sc6',0xff7a14,.35,emit=.8),0,0,-.04,.05,G);s.A=film.card(w,h,ptx7('pad0',800,620,d(0),emit=.36),0,0,.0,G);s.B=film.card(w,h,ptx7('pad1',800,620,d(1),emit=.36),0,0,.006,G)
    def on(s,k):hide(s.B,not k);hide(s.A,bool(k))
# 31 --- no more iron
@shot(3.2)
def free7():
    S=plaza();L=LR(rev=0,warm=420,tz=.3);g=Giant();K=glights();n,P=ren6();BT=[inst(S['L'][(i*7)%len(S['L'])],s=1.0) for i in range(10)];DS=DUST(70,7,(0xd8d0f0,0xffe2b0,0xffffff),.12,7);LK_=Chain(12,.30);LK2=Chain(12,.30);FW=LT_(700,(2.5,7.0,1.0),(0,8.6,-7.4),(1,.90,.74),1.6);PT=blocky.Cubes(46,3.0,6,(0xffb0c8,0xfff0a0,0xffffff),5,.07,1.5)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);S['gate'].op(.285);P.sway(t,.04,5);use(n,0,0,0,PI);tags(A,n);d=ss(0,.34,t)**1.5;sh=shk(t,.34,.14,6);bb=.25*math.exp(-6*max(0,t-.34))*sin(max(0,t-.34)*16);lk=ss(.55,.95,t);sm=ss(.45,1.0,v)
        g.set(0,1.1*(1-d),-8.6,0,bob=-.25*max(0,bb),lean=lerp(-.20,.12,d)+.05*sm,hd=(lerp(-.15,.26,lk)-.14*sm,.05*sin(t*1.9)*lk*(1-sm)-.03*sm,.08*sm),eye=1.1-.95*bump(.95,1.12,v)-.25*sm,lx=.5*sin(t*1.9)*(1-sm),ly=-.75*lk+.5*sm,brow=-.35,smile=-.2+1.15*sm,cuffs=0)
        r_=.20*sin(t*2.2);g.arm('L',(lerp(4.9,2.35,lk),lerp(8.5,4.6+r_,lk)+bb,lerp(-6.4,-4.1,lk)),1,pole=(1,-.5,.2),to=(lerp(5.5,1.9,lk),lerp(12,8.5,lk),lerp(-5.5,-3.5,lk)),roll=.35*sin(t*2.2)*lk,hs=1.2);g.arm('R',(lerp(-4.9,-2.35,lk),lerp(8.5,4.6-r_,lk)+bb,lerp(-6.4,-4.1,lk)),1,pole=(-1,-.5,.2),to=(lerp(-5.5,-1.9,lk),lerp(12,8.5,lk),lerp(-5.5,-3.5,lk)),roll=-.35*sin(t*2.2)*lk,hs=1.2)
        if A:pose(n,torso=(-.04,0,0),head=(-.28,0,0));fst(n,-1.1,2.6,PI,lead=.2);both(n,.62,.15,.25);mlook(n)
        else:use(n,0,-60,0,0);pos(n['root'],0,-60,0)
        for i,o in enumerate(BT):a=i*2*PI/10;r=4.6+1.2*(i%3);q=max(0,t+.25);y=max(-.05,4.5-6.5*q*q+(.5*(i%4)));pos(o,r*math.cos(a),y,-3+r*.6*math.sin(a));rot(o,1.5*min(q,.8)*(-1)**i,i*2,1.2*min(q,.8))
        DS.tick(.2+t*1.4,0,0,-5,1.6);PT.tick(t,0,3.0 if v>.5 else -60,-5.0,1);f.A=A
        cam(t,1.60,lambda:LK((.95-t*.25+sh*.6,1.9+sh,11.8-t*.35),(-.05+sh*.5,4.3,-5),53,-.04+.03*t,focus=(0,3,-3),f=16),lambda:LK((1.3-v*.4,7.2+.2*v,3.2-v*.35),(.05,8.35,-7.0),50,.04-.03*v,focus=(0,8,-6.4),f=12))
    def tk(t):
        LK_.set((2.6,.28,-1.2),(6.8,.28,-3.8),-.0);LK2.set((-3.0,.28,-.6),(-7.0,.28,-3.4),-.0)
    LATE.append(tk);return f
SHOTS['free']=SHOTS.pop('free7');DURS['free']=DURS.pop('free7')
# 32 --- please sign here
@shot(3.0)
def sign():
    S=plaza(back=1);L=LR(tz=-1);g=Giant();K=glights();n,P=ren6();PD=Pad7(1.35);PD.on(0);FW=LT_(700,(2.5,7.0,1.0),(0,6.6,-6.4),(1,.90,.74),1.6);W1=LT_(0,(.8,2.6,-5.6),(0,2.2,-.6),(1,.80,.50),.8)
    def f(t,u):
        A=t<.72;v=max(0,t-.72);L.on(A,1 if A else .95);S['tick'](t);S['gate'].op(.28);P.sway(t,.05,7);use(n,0,0,0,PI);tags(A,n);mo=1.35*mv(137,t,.58);up=ss(.05,.45,t);f.up=up;tp=.06*abs(sin(t*6))*up
        for o,e in zip(K,(2400,1500)):o.data.energy=e*A
        FW.data.energy=700*A;W1.data.energy=130*(not A)
        if A:g.set(0,0,-8.6,0,lean=.34,hd=(.34,0,.06*sin(t*3)),eye=1.0,ly=-.9,lx=-.1,brow=-.3,smile=.35,cuffs=0);g.arm('L',(4.6,1.3,-4.9),0);g.arm('R',(-4.6,1.3,-4.9),0)
        else:g.set(0,-60,0,cuffs=0);g.arm('L',(4,-60,0),0);g.arm('R',(-4,-60,0),0)
        pose(n,torso=(-.10*up,0,.03*sin(t*9)*up),head=(-.18*up,0,.05*sin(t*5)));fst(n,0,-.6,PI,lead=.10);n['root'].location.z+=.13*up+tp*.5;[foot(n,sd,(-q*.27,.16*up+tp*.5,-.6),PI,.55*up) for sd,q in(('L',1),('R',-1))];both(n,.56,lerp(.5,1.72,up),lerp(.9,.34,up),(1,.1,-.4));mlook(n,eye=1.1-.9*bump(1.15,1.28,v),brow=-.1,browY=.8,smile=.55,mouth=max(mo,.05),ly=.45)
        cam(t,.72,lambda:LK((1.15-t*.3,2.1,8.6-t*.4),(.0,4.5,-4.5),52,-.03+.03*t,focus=(0,3,-3),f=14),lambda:LK((-.38+v*.16,2.15,-7.3+v*.34),(.0,2.62,-.6),44,.04-.025*v,focus=(0,2.4,-.6),f=5.5))
    def tk(t):
        a=n['armLH'].matrix_world.translation;b=n['armRH'].matrix_world.translation;p=(a+b)/2;pos(PD.G,p.x,p.z+.28*f.up+.20,-p.y-.12);rot(PD.G,.0 if t>.72 else 0,PI if 1 else 0,.03*sin(t*7));
        if t<.72:rot(PD.G,-.35,PI,0)
        else:rot(PD.G,0,0,0);pos(PD.G,p.x,p.z+.28*f.up+.20,-p.y-.12);rot(PD.G,0,PI,.03*sin(t*7))
    LATE.append(tk);return f
# 33 --- five stars
@shot(2.8)
def tap():
    S=plaza();L=LR(rev=0,warm=420,tz=-1);g=Giant();K=glights();n,P=ren6();PD=Pad7(1.35);FW=LT_(760,(2.5,7.0,1.0),(0,8.2,-7.0),(1,.90,.74),1.6);SC=fivecard(3.3);R=Ring7(3,0xffc060,2.4,.02);SP=blocky.Cubes(70,2.4,4.0,(0xffb400,0xfff0a0,0xffffff),5,.09,6);T=Tueng();HT=.92;FL=LT_(0,(0,3.6,1.0),(0,3,-2),(1,.66,.28),.6)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](t);S['gate'].op(.27);P.sway(t,.05,7);use(n,0,0,0,PI);tags(1,n);dn=ss(.05,HT,t);rb=bump(HT,HT+.18,t);f.A=A
        if A:
            g.set(0,0,-8.6,0,lean=.40,hd=(.30,-.05,.06),eye=.85,ly=-.9,brow=-.2,smile=.45,cuffs=0);g.arm('R',(lerp(-3.2,-.58,dn),lerp(8.0,5.12,dn)-.10*rb,lerp(-4.6,-4.15,dn)),2,pole=(-1,.2,-.2),to=(lerp(-1.0,.70,dn),lerp(3.0,1.6,dn),lerp(-1.0,-1.1,dn)),hs=1.0);g.arm('L',(4.6,1.3,-4.9),0);hide(SC,1);pos(SC,0,-60,0);SP.tick(0,0,-60,0,1);T.set(0,-60,0)
            sq=.10*rb;pose(n,torso=(-.08+.10*rb,0,.01*sin(t*9)),head=(-.20,-.05,.02));fst(n,0,-.6,PI,lead=.12);n['root'].location.z-=sq;both(n,.56,1.66-.14*rb,.40,(1,.1,-.4));mlook(n);PD.on(t>HT+.03);f.sh=shk(t,HT,.03)
        else:
            use(n,0,-60,0,0);pos(n['root'],0,-60,0);tags(0,n);f.sh=0;sm=ss(0,.5,v);g.set(0,0,-8.6,0,lean=.10,hd=(.10,.06*sin(t*2),.07*sin(t*2.6)),eye=.62+.3*(1-sm),brow=-.35,smile=1.0,ly=-.2,cuffs=0);g.arm('R',(-4.6,1.3,-4.9),0);g.arm('L',(4.6,1.3,-4.9),0);ps=ss(.05,.26,v);hide(SC,0);pos(SC,0,5.35+.06*sin(t*3),-3.9);SC.scale=(max(.01,ps*(1+.14*bump(.15,.42,v))),)*3;rot(SC,-.02,.05*sin(t*2),.03*sin(t*2.4));SP.tick(v*1.8,0,4.0,-4.2,1);T.set(2.05,7.0+.10*abs(sin(t*8)),-4.0,-.3,1.35,0,.9,.5*sin(t*13),.16*sin(t*8),0,(1.6+.4*sin(t*13),1.6+.4*sin(t*13)),1+.06*sin(t*16))
        R.set(.05,3.35,-1.05,t,HT,.5,1.8);FL.data.energy=70+600*math.exp(-6*max(0,t-HT))*(t>HT) if A else 260
        cam(t,1.50,lambda:LK((2.05-t*.22+f.sh,2.7+f.sh,6.6-t*.34),(-.05,3.35+.5*(1-dn),-2.0),47,-.05+.04*t,focus=(0,3,-1.2),f=9),lambda:LK((.75-v*.35,5.6,5.4-v*.40),(.0,6.85,-6.5),52,.03-.03*v,focus=(0,5.5,-4),f=14))
    def tk(t):
        if not f.A:pos(PD.G,0,-60,0);return
        a=n['armLH'].matrix_world.translation;b=n['armRH'].matrix_world.translation;p=(a+b)/2;pos(PD.G,p.x,p.z+.42,-p.y-.05);rot(PD.G,-.95,0,0) if 1 else 0
    LATE.append(tk);return f
def gatecrew(t,L_,z=-9):
    """three small ones who came to see him off"""
    for j,(i,x) in enumerate(zip(L_,(-2.55,2.5,3.25))):i.set(x,.16*abs(sin(t*7+j)),z+.5*j,(.5 if x<0 else -.5),.92,1,0,0,hd=(-.1,0,.12*sin(t*5+j)),open=.5,eye=1.0,brow=-.35,arm=(2.5,.4),az=(.35+.35*sin(t*11+j),.2),leg=(.1,-.1),t=t)
# 34 --- a lift to the door
@shot(3.0)
def lift7():
    S=plaza();L=LR(rev=0,warm=420,tz=-6);g=Giant();K=glights();n,P=ren6();FW=LT_(700,(-2.5,7.5,-1.0),(-5.0,6.6,-9),(1,.90,.74),1.8);GW=gwarm(700);I=[Imp() for _ in range(3)];DS=DUST(20,1.6,(0xffe2b0,0xffffff),.06,3)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);S['gate'].op(.26-.008*t);P.sway(t,.06,7);use(n,0,0,0,PI);tags(1,n);q=ss(.20,1.55,t);x=lerp(-1.6,0,q);z=lerp(-3.4,-9.2,q);y=.35+2.6*math.sin(PI*min(1,q*1.02))*(q<.98)+.0;y=max(0,y-.35*q)
        g.set(-6.6,0,-10.2,.62,lean=.24,hd=(.20,.18+.25*(q-.5),.05*sin(t*2)),eye=.95,lx=.6*(q-.3),ly=-.5,brow=-.25,smile=.8,cuffs=0);py=y-.28;g.arm('L',(x-1.75,py-.05,z-.1),1,pole=(-.3,-1,.5),to=(x+3.0,py-.05,z-.1),roll=PI/2,hs=1.15);g.arm('R',(-8.9,1.3,-5.2),0)
        gatecrew(t,I,-8.2)
        if A:pose(n,torso=(-.04,0,.05*sin(t*6)),head=(-.05,.25*sin(t*2.5),0));fst(n,x,z,PI,lead=.14,y=y);hand(n,'L',lambda:T_(n,.98,.75+.08*sin(t*7),.2)(),(1,-.2,-.3));hand(n,'R',lambda:T_(n,-.98,.75-.08*sin(t*7),.2)(),(1,-.2,-.3));mlook(n)
        else:g.arm('L',(lerp(-1.75,-4.2,ss(0,.6,v)),lerp(py-.05,2.4+.5*sin(v*9)*ss(.5,.7,v),ss(0,.6,v)),-9.0),1,pole=(-.3,-1,.5),to=(lerp(3,-3.4,ss(0,.6,v)),lerp(py,7.0,ss(0,.6,v)),-8.6),roll=PI/2*(1-ss(0,.6,v)),hs=1.15);pose(n,torso=(.0,.30*ss(.35,.7,v),0),head=(-.04,.55*ss(.35,.7,v),.06));fst(n,0,-9.2,PI,lead=.14);hand(n,'R',lambda:T_(n,-.60,.15,.3)(),(1,-.3,-.3));hand(n,'L',lambda:T_(n,.60,.15,.3)().lerp(T_(n,.92,1.55+.14*sin(v*15),.15)(),ss(.4,.7,v)),(1,-.1,-.3));mlook(n,eye=1.1,smile=.6)
        DS.tick(t*1.5,0,.0,-9.2 if t>1.5 else 60,1)
        cam(t,1.60,lambda:LK((1.9-t*.3,2.5+.3*t,5.0-t*1.3),(-1.3+t*.35,3.2,-9),52,-.04+.03*t,focus=(-1,2.5,-5),f=14),lambda:LK((1.35-v*.35,2.1,-.6-v*.35),(-.35,3.1,-10.5),49,.04-.03*v,focus=(0,2.2,-9),f=11))
    return f
SHOTS['lift']=SHOTS.pop('lift7');DURS['lift']=DURS.pop('lift7')
# 35 --- stronger than everybody, and nobody can write it down
@shot(4.2)
def less():
    S=plaza(back=1);L=LR(tz=-9.2);n,P=ren6();T=Tueng();g=Giant();K=glights(.6,0);GL=LT_(300,(0,3.0,-14.5),(0,1.9,-9),(1,.74,.42),1.8);SP=blocky.Cubes(16,.5,.7,(0xd8a0ff,0xffffff),3,.03,4)
    def f(t,u):
        A=t<2.40;v=max(0,t-2.40);L.on(0);S['tick'](t,1);P.sway(t,.03,4);use(n,0,0,0,PI);mo=1.35*mv(138,t,.58);m1=mv(139,t,.60);tags(1,n);g.set(-5.6,0,.8,1.35 if 0 else PI-.9,lean=.20,hd=(.18,.0,.06*sin(t*2)),eye=.8,brow=-.3,smile=.9,cuffs=0,lx=.2);g.arm('L',(-7.5,1.3,-3.2),0);g.arm('R',(-2.6,1.3,-2.6),0) if 0 else g.arm('R',(-3.4,1.3,-3.0),0)
        pk=ss(.95,1.20,t)*(1-ss(1.75,2.05,t));tpk=max(0,sin(t*17))*pk;f.w=.35*sin(t*23)*math.exp(-3*max(0,t-1.25))*(t>1.2)
        if A:pose(n,torso=(-.03,0,.01*sin(t*2)),head=(-.10-.16*ss(.0,.3,t),.05*sin(t*2),.06));fst(n,0,-9.2,PI,lead=.14);hand(n,'R',lambda:T_(n,-.58,.15,.35)().lerp(T_(n,-.52,1.95+.10*tpk,.52)(),pk),(1,.1,-.4));hand(n,'L',lambda:T_(n,.58,.15,.35)(),(1,-.4,-.2));mlook(n,eye=1.15-.9*bump(1.9,2.03,t),brow=-.15,browY=.9,smile=.05+.1*ss(1.5,2.2,t),mouth=max(mo,.03),ly=.95,lx=0);T.set(0,-60,0)
        else:sh_=ss(.45,.75,v);pose(n,torso=(-.02,-.12,0),head=(-.02,-.30,-.05-.05*sh_));fst(n,.52,-9.2,PI,lead=.14);both(n,.58,.16,.35);mlook(n,eye=1.05-.9*bump(1.15,1.28,v),brow=-.1,browY=.8,smile=.20,mouth=.04,lx=-.7,ly=.15);T.set(-.60,2.55+.05*sin(t*3),-9.7,PI+.20,1.10,m1,1-.9*bump(.2,.34,v)-.15*sh_,.20*sin(t*6)-.25*sh_,-.12*sh_+.04*sin(t*3),.05,(.6+1.1*sh_,.6+1.1*sh_),1+.05*sin(t*9)*(m1>0))
        SP.tick(t*1.4,-.2,3.2 if pk>.5 else -60,-9.9,1)
        cam(t,2.40,lambda:LK((.34-t*.13,1.95,-15.3+t*.28),(.0,2.42,-9.2),41,-.03+.02*t,focus=(0,2.3,-9.4),f=5),lambda:LK((-.26+v*.14,2.15,-14.9+v*.26),(-.02,2.24,-9.4),42,.03-.02*v,focus=(0,2.2,-9.5),f=5))
    def tk(t):
        o=n['tag']
        for G in o.T:
            if not G.hide_render if hasattr(G,'hide_render') else 1:
                c=rig.CAM.matrix_world.translation;G.rotation_mode='XYZ';G.rotation_euler=(0,f.w,math.atan2(c.x-G.location.x,-(c.y-G.location.y)))
    LATE.append(tk);return f
# 36 --- into the light
@shot(2.2)
def step():
    S=plaza(gz=-17);L=LR(rev=0,warm=500,tz=-11);n,P=ren6();GW=gwarm(1300,-15.6);I=[Imp() for _ in range(3)];DS=DUST(30,2.5,(0xffe2b0,0xffffff),.05,5)
    def f(t,u):
        S['tick'](t);S['gate'].op(.235-.012*t);P.sway(t,.06,7);use(n,0,0,0,PI);pose(n,torso=(.05,0,.02*sin(t*6)),head=(-.06,.06*sin(t*3),0));d=1.15*t;walk(n,0,-10.6,PI,d,L=.66,arms=.5);tags(1,n);mlook(n);gatecrew(t,I,-12.2);DS.tick(t,0,.3,-13,1)
        LK((1.0-.7*u,1.55+.25*u,-3.4-1.5*u),(.0,3.0+.15*u,-14),50,-.03+.03*u,focus=(0,2.2,-11),f=9)
    return f
STK=(.0,.34,.70,1.06)
def stack(PC,t,n,T0,sc=.80,sway=1):
    """the parcels lie on his bent back, one on the other"""
    bpy.context.view_layer.update();b=T_(n,0,1.08,-.62)();y=b.z+.60;x,z=b.x,-b.y
    for i,(p,t0) in enumerate(zip(PC,T0)):
        q=t-t0;h=p.h_*sc
        if q<-.34:p.set(0,-60,0);continue
        fall=max(0,-q)*9.0*(1+max(0,-q)*1.2);sq=1-.22*math.exp(-9*max(0,q))*abs(math.cos(q*20))*(q>=0);w=.035*sin(t*3.1+i*.8)*(i+1)*sway;p.set(x+w,y+fall,z+.02*i,PI+(-.16,.13,-.08,.17)[i],.05*sin(t*3.1+i)*sway+(.03,-.04,.05,-.03)[i],0,sq,sc);y+=h*sq
    return y
# 37 --- something of theirs
@shot(3.4)
def drop7():
    S=plaza(back=1,gate=0);L=LR(tz=-12);n,P=ren6();PC=[Parcel7(i) for i in range(4)];GL=LT_(330,(0,3.0,-17.0),(0,1.9,-12),(1,.74,.42),1.8);T0=(.34,.74,1.14,1.54);DS=DUST(40,2.5,(0xd8d0f0,0xffffff),.07,4);I=[Imp() for _ in range(3)];TL=LT_(260,(-1.5,6.5,-16),(0,4.2,-11.5),(1,.92,.80),1.2)
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);L.on(0);S['tick'](t,1);k=sum(ss(a,a+.07,t) for a in T0)/4;bn=sum(math.exp(-8*(t-a))*(t>=a) for a in T0);use(n,0,0,0,PI);tags(0,n);kb=.10+.72*k+.08*bn;ps=.012*sin(t*39)*k;P.sway(t,.02,4)
        kneel(n,0,-12.0,PI,kb);pose(n,torso=(.10+.44*k+.05*bn,0,ps),head=(-.10-.30*k+.10*bn,.04*sin(t*2),ps));kx=ss(.9,1.5,t);hand(n,'L',lambda:T_(n,.62,.30,.45)().lerp(T_(n,.52,-.12,.98)(),kx),(1,-.2,-.2));hand(n,'R',lambda:T_(n,-.62,.30,.45)().lerp(T_(n,-.52,-.12,.98)(),kx),(1,-.2,-.2));e_=.55*min(1,bn);lu=ss(.15,.5,v)
        mlook(n,eye=1.25-e_*.9*(t<1.9)-.8*bump(1.0,1.12,v),brow=-.35-.3*min(1,bn)-.1*lu,browY=1.0,smile=-.20,mouth=.10+.35*min(1,bn)*(1-lu)+.05*lu,ly=.85*lu,lx=.15*sin(t*2));DS.tick(t*1.8,0,0,-12.2,1.3);[i.set(x,.1*abs(sin(t*9+j)),-9.2+.4*j,PI-(.35 if x<0 else -.35),.92,1,0,0,hd=(-.3*k,0,.1),open=.5+.4*min(1,bn),eye=1.4,brow=-.7,arm=(1.9,1.9),az=(-.2,-.2),leg=(.05,-.05),t=t) for j,(i,x) in enumerate(zip(I,(-2.0,2.1,2.9)))]
        sh=sum(shk(t,a,.05,9) for a in T0)
        cam(t,1.75,lambda:LK((.42-t*.16+sh,1.6+sh,-19.6+t*.25),(.0+sh,2.7+.35*k,-12),48,.04-.03*t,focus=(0,1.8,-12.3),f=7),lambda:LK((-.50+v*.28,1.65+.15*v,-18.9+v*.25),(.0,3.05,-12),46,-.05+.04*v,focus=(0,2.4,-12.2),f=8))
    LATE.append(lambda t:stack(PC,t,n,T0));return f
SHOTS['drop']=SHOTS.pop('drop7');DURS['drop']=DURS.pop('drop7')
def held(n,t,k=.82,x=0,z=-12,yaw=PI,tr=1):
    """on one knee under four parcels"""
    use(n,0,0,0,yaw);ps=.012*sin(t*39)*tr;kneel(n,x,z,yaw,k);pose(n,torso=(.54,0,ps),head=(-.40,.04*sin(t*2),ps));both(n,.52,-.12,.98,(1,-.2,-.2))
# 38 --- the fifth one
@shot(3.2)
def black():
    S=plaza(back=1,gate=0);L=LR(tz=-12);n,P=ren6();PC=[Parcel7(i) for i in range(5)];GL=LT_(300,(0,3.0,-17.0),(0,1.9,-12),(1,.74,.42),1.8);RD=LT_(0,(1.7,2.6,-15.6),(1.9,1.2,-11.8),(1,.16,.22),.6);T0=(-9,)*4;HT=1.05;DS=DUST(60,2.6,(0xd8d0f0,0xffffff),.10,4);I=[Imp() for _ in range(3)];R=Ring7(3,0xff4060,2.0,.02);SK=blocky.Cubes(46,1.5,3.4,(0x6a58c8,0x3a2f88,0xc02a4a),7,.10,.7);TL=LT_(260,(-1.5,6.5,-16),(0,4.2,-11.5),(1,.92,.80),1.2)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);L.on(0,.95-.25*ss(.2,1.0,t));S['tick'](t,1);tags(0,n);P.sway(t,.02,4);d=ss(.15,HT,t)**1.6;q=max(0,t-HT);b2=math.exp(-7*q)*(q>0);bt=.5+.5*max(0,sin(t*5.2))**4 if t>HT else 0;f.y=8.5*(1-d);held(n,t,.82+.03*b2,x=-.95);hd=n['head'];rot(hd,-.36,-.42*ss(.5,.9,t),.06);mlook(n,eye=1.2+.25*ss(HT,HT+.1,t)-.9*bump(1.0,1.12,v),brow=-.6,browY=1.1,smile=-.3,mouth=.08+.14*b2,lx=-.85*ss(.4,.8,t),ly=.5*(1-d)+.1)
        PC[4].set(1.15,f.y,-12.0,PI+.12,.015*sin(t*31)*(t<HT),0,1-.10*b2,.92*(1+.035*(bt-.5)*(t>HT)));RD.data.energy=(30+170*bt)*(t>HT);DS.tick(q*2,1.1,0 if q>0 else -60,-12,1.3);SK.tick(t,1.15,f.y,-11.8,1);sh=shk(t,HT,.16,6);R.set(1.15,1.0,-13.6,(t*5.2-PI/2)/(2*PI)%1*1.2,0,.9,1.8,gap=.12) if t>HT+.3 else R.set(0,-60,0,0,9)
        for j,(i,x) in enumerate(zip(I,(-2.9,2.9,-2.2))):r_=ss(HT,HT+.4,t);i.set(x*(1+.35*r_),.2*abs(sin(t*13+j))*r_,-9.4+.6*j+1.6*r_,PI-(.35 if x<0 else -.35),.92,1,-.1*r_,0,hd=(-.1,0,.1),open=.9*r_+.2,eye=1.5,brow=-.9,arm=(2.3*r_+.3,2.3*r_+.3),az=(.3,.3),leg=(.5*sin(t*16)*r_,-.5*sin(t*16)*r_),ear=.6*r_,t=t)
        cam(t,1.60,lambda:LK((-.34+t*.14+sh*.6,1.75+sh,-20.2+t*.3),(.10+sh*.5,2.75,-12),48,-.03+.02*t,focus=(0,2,-12.5),f=8),lambda:LK((.25+v*.30,1.75,-18.4+v*.45),(.90,1.72,-12.5),42,.04-.03*v,focus=(1.1,1.5,-13.2),f=6))
    LATE.append(lambda t:stack(PC[:4],t,n,T0));return f
# 39 --- too heavy
@shot(4.8)
def shut():
    S=plaza(back=1);L=LR(tz=-12);n,P=ren6();PC=[Parcel7(i) for i in range(5)];T=Tueng();GL=LT_(0,(0,3.0,-17.0),(0,1.9,-12),(1,.74,.42),1.8);GW=gwarm(900,-15.4);RD=LT_(0,(1.7,2.6,-15.6),(1.9,1.2,-11.8),(1,.16,.22),.6);T0=(-9,)*4;HT=1.18;DS=DUST(40,2.2,(0xffe2b0,0xffffff),.08,5);I=[Imp() for _ in range(3)];TL=LT_(260,(-1.5,6.5,-16),(0,4.2,-11.5),(1,.92,.80),1.2)
    def sgn(dr):dr.rectangle([0,0,1000,300],fill='#c8281e');dr.rectangle([14,14,986,286],outline='#ffe0c0',width=12);ltext(dr,500,142,'น้ำหนักเกิน',190,'#ffffff',920)
    SG=empty();tb(2.9,.95,.08,_rm('sgr',0x8a1a14,.4,emit=.5),0,0,-.05,.04,SG);film.card(2.8,.84,ptx7('over',1000,300,sgn,emit=.6),0,0,0,SG);R=Ring7(3,0xff4060,2.0,.02);NT=LT_(0,(-3.0,6.5,3.0),(0,2,-9),(.62,.66,1),2.0)
    def f(t,u):
        m1=mv(140,t,.62);c=0 if t<1.60 else 1 if t<3.10 else 2;S['tick'](t,1);P.sway(t,.02,4);tags(0,n);sl=ss(.72,HT,t)**2;S['gate'].op(.20*(1-sl));bt=.5+.5*max(0,sin(t*5.2))**4;f.c=c;pos(S['gate'].G,0,-60 if c==1 else 0,-17);sh=shk(t,HT,.13,6)
        for j,(i,x) in enumerate(zip(I,(-2.9,3.2,-2.2))):i.set(x,.1*abs(sin(t*6+j)),-9.0+.6*j,(PI if c<2 else PI)-(.35 if x<0 else -.35),.92,1,0,0,hd=(-.1,0,.1),open=.3,eye=1.2,brow=-.7,arm=(.5,.5),az=(.2,.2),leg=(.05,-.05),t=t)
        PC[4].set(1.20,0,-12.0,PI+.12 if c==1 else .10,0,0,1,.92*(1+.035*(bt-.5)));f.fr=c!=1
        if c==0:
            L.on(1,1.0);held(n,t,.82,x=-.75);rot(n['head'],-.36,.05,.03);mlook(n);ps=ss(.05,.22,t);T.set(-1.95,3.55+.05*sin(t*3),-12.8,.35,1.15,m1,1,.22*sin(t*6),.06*sin(t*3),0,(.3,1.9+.15*sin(t*9)),1+.05*sin(t*9)*(m1>0));pos(SG,.12,7.95,-15.6);SG.scale=(max(.01,1.35*ps*(1+.06*sin(t*17)*(t<1.0))),)*3;GW.data.energy=900*(1-sl);RD.data.energy=0;NT.data.energy=420;DS.tick(max(0,t-HT)*2,0,.2 if t>HT else -60,-15,1.3)
            LK((.62-t*.18+sh*.6,1.95+sh,-4.6-t*.28),(.0+sh*.5,3.75,-14),52,.03-.02*t,focus=(0,2.5,-13),f=10)
        elif c==1:
            v=t-1.60;L.on(0,1.08);held(n,t,.82,x=-.75);rot(n['head'],-.36+.10*ss(.5,.8,v),.05*sin(v*2),.10*ss(.5,.9,v));mlook(n,eye=1.35-1.2*bump(.25,.40,v)-1.2*bump(.55,.70,v)-.35*ss(.8,1.1,v),brow=-.2-.3*ss(.7,1.0,v),browY=1.1,smile=-.15,mouth=.05,ly=.1);T.set(-1.9,3.9,-12.2,PI+.3,.9,0,.5,.1*sin(t*6),-.08,.25,(.2,.2));GW.data.energy=0;GL.data.energy=120*(1-ss(0,.2,v));RD.data.energy=40+130*bt;NT.data.energy=0;pos(SG,0,-60,0);DS.tick(.4+v*1.5,-.2,.3,-13.4,1.2)
            LK((-.10-v*.12,1.55,-17.9+v*.40),(-.42,2.05,-12.2),43,-.04+.03*v,focus=(-.7,1.6,-12.7),f=5)
        else:
            v=t-3.10;L.on(1,.85);held(n,t,.82,x=-.75);rot(n['head'],-.30,-.45*ss(.3,.8,v),.05);mlook(n,eye=1.1,brow=-.4,lx=-.5);T.set(0,-60,0);GW.data.energy=0;RD.data.energy=0;NT.data.energy=520;RD.location=W(1.9,2.4,-9.4);RD.data.energy=20+240*bt;pos(SG,0,-60,0);DS.tick(v,0,.3,-12,1)
            R.set(1.2,1.0,-10.4,(t*5.2-PI/2)/(2*PI)%1*1.2,0,.9,2.0,gap=.12)
            LK((.35-v*.12,1.9+.1*v,-2.0-v*.55),(.12,3.55+.08*v,-13),52,-.02+.012*v,focus=(0,2,-11.5),f=10)
        if c<2:R.set(0,-60,0,0,9)
    def tk(t):
        stack(PC[:4],t,n,T0)
        if f.fr:   # labels toward the lens
            for p in PC[:4]:p.G.rotation_euler.z+=PI
    LATE.append(tk);return f
