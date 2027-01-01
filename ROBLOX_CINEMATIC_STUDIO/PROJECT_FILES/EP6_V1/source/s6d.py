"""EP.6 last part: a blind alley, a pack full of names, and a button nobody ever told him about."""
from s6c import *
from world5 import _rm
def frontpack(k=.80):
    """his pack held in front of him: pockets and the names toward the lens"""
    G=empty();I=empty(G);rot(I,0,PI,0);packbox(I);SH,_=shoe6();SH.parent=G;pos(SH,.30,1.40,.02);rot(SH,0,-.5,.06);SH.scale=(.72,)*3;pos(_,0,-90,0);TG=[]
    for nm,x,y,r in(('ฟ้า',-.40,.66,.12),('อิน',.10,1.30,-.06),('ตาล',.40,.70,-.10)):t_=ntag(nm,G,.52 if nm=='อิน' else .46);pos(t_,x,y,.49 if y<1 else .46);rot(t_,0,0,r);TG.append((t_,r))
    G.scale=(k,)*3;return G,TG
def crouch(f_,t,k=.75):
    """a big beast low on its front legs"""
    a,b,c=.80*k,1.50*k,.70*k;return ((a,b,c),(a*1.05,b,c),(-.25*k+.05*sin(t),.75*k,.45*k),(-.2*k,.7*k,.45*k))
def paw(t,a=1.22,b=.08,c=-1.9,k=.35,s=-.50):
    L=list(crouch(None,t,k));L[0]=(a,b,c,s);return tuple(L)
FZ=dict(x=.95,y=0,z=-4.15,yaw=-.15,sc=1.05,bob=.30,pitch=-.34,neck=(.80,-.02),hd=(.34,.03,-.05),jaw=.78,eye=1.1,brow=.35,ear=.5)
def frozen(w,t=0):w.set(**FZ,legs=paw(0),t=1.0,smoke=0)
def beside(J,dx=-.98,dz=-.42):
    """his number hangs beside his head, so it never sits on the wolf's nose"""
    def tk(t):
        for G in J['tag'].T:G.location=V(G.location)+V((dx,0,dz))
    LATE.append(tk)
def hugp(n,G,t,z=1.5,yaw=0,x=0,k=.85,lift_=0,sq=0,tr=.0):
    """kneeling, arms round the pack"""
    kneel(n,x,z,yaw,k);s,c=math.sin(yaw),math.cos(yaw);pos(G,x+.92*s,-.02+lift_+.008*sin(t*40)*tr,z+.92*c);rot(G,-.05,yaw,.02*sin(t*3)*(1-sq));both(n,.46,.33,1.02)
class Aura:
    """light that comes out of the middle of his chest"""
    def __init__(s):
        s.m=_rm('aur6',0xff8a20,.3,emit=1.7);s.w=_rm('aurw',0xfff2d0,.3,emit=2.0);s.G=empty();s.B=[];R=random.Random(4)
        for i in range(16):a=i*2*PI/16+R.uniform(-.1,.1);e=empty(s.G);rot(e,0,0,a);l=R.uniform(1.6,3.4);tb(.05+.05*(i%3),l,.03,s.m if i%2 else s.w,0,l/2+.62,0,.01,e,taper=(.15,1));s.B.append((e,a,R.uniform(.7,1.3)))
        s.R=[ttube([(math.cos(a),math.sin(a),0) for a in[i*PI/20 for i in range(41)]],1,s.m,None,.028) for _ in range(3)];s.Q=blocky.Cubes(70,.5,3.4,(0xff8a20,0xffe0a0,0xffffff),3,.06,7)
    def set(s,x,y,z,k,t):
        pos(s.G,x,y+.25,z-1.05);s.G.scale=(max(.001,k),)*3;rot(s.G,0,0,t*.25)
        for e,a,v in s.B:e.scale=(1,(.55+.45*abs(sin(t*3*v+a*5)))*max(.01,k),1)
        for i,o in enumerate(s.R):q=((t*.9+i/3)%1);hide(o,k<.05 or q>.9);pos(o,x,y,z);o.scale=(.3+3.6*q,)*3
        s.Q.tick(t,x,y if k>.05 else -60,z,1)
# 30 --- it has arrived
@shot(3.2)
def here():
    S=alley(back=2);S['bk'](0);n,P=ren6();K=light6(1,620);w=Wolf();T=Tueng();LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);OR=LT_(0,(.5,2.9,4.6),(0,2.2,1.4),(1,.60,.24),.4);RD=LT_(0,(0,7,-5),(0,2,1.4),(1,.24,.16),2.2)
    def f(t,u):
        A=t<1.95;v=max(0,t-1.95);S['tick'](t);P.sway(t,.04,5);m1=mv(114,t,.58);use(n,0,0,0,0);tags(1,n);po=ss(.15,.42,t);lk=ss(.35,.6,t);gl=ss(1.35,1.65,t);en=ss(1.1,3.1,t);pz=-12.5+7.2*en
        if A:pose(n,torso=(.02,0,.01*sin(t*25)*gl),head=(-.04,.42*lk*(1-gl)-.10*gl,.05));fst(n,-.42,1.3,0,lead=.15);both(n,.60,.35,.50);mlook(n,eye=1.15+.4*gl,brow=-.6,browY=1.1,smile=-.35,mouth=.05+.08*gl,lx=.8*lk*(1-gl)+.1*gl)
        else:use(n,0,0,0,PI);bk=.8*ss(.3,1.1,v);pose(n,torso=(-.05,0,0),head=(-.30,0,0));fst(n,-.35,1.7+bk,PI,lead=.28);both(n,.70,.45,.25);mlook(n)
        T.set(.72 if A else .95,2.15*po+.15+.06*sin(t*3),1.9 if A else 2.6,-.15 if A else PI-.5,.98,m1,1-.9*bump(1.5,1.64,t),.25*sin(t*6)+.5*bump(.4,.9,t),.08*sin(t*3),0,(.9+.7*sin(t*9)*(t<1.5),.9+.7*sin(t*9)*(t<1.5)),1+.05*sin(t*9)*(m1>0)+.25*bump(.2,.5,t));OR.data.energy=40*po*A;RD.data.energy=520*ss(1.2,2.2,t)
        w.prowl(.35,0,pz,-.02,t,sc=1.12,f=.85,jaw=.12+.35*ss(.5,1.1,v),eye=ss(1.15,1.4,t),brow=.3,hd=(.10-.15*ss(.5,1.1,v),.0,.05*sin(t*2)))
        cam(t,1.95,lambda:LK((.35-t*.10,2.2,7.1-t*.25),(.12,2.28,1.0),41,-.03+.02*t,focus=(0,2.2,1.6),f=3.6),lambda:LK((.75-v*.25,1.55+.1*v,9.4-v*.3),(.10,3.55,-2),50,-.06+.05*v,focus=(0,2.4,0),f=8))
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
# 31 --- a nose as big as his head
@shot(3.0)
def sniff():
    S=alley(back=2);S['bk'](0);n,P=ren6();K=light6(1,620);w=Wolf();Q=Num(['?'],.85,0xb060ff);RD=LT_(260,(2.4,4.6,3.2),(.6,2.4,1),(1,.24,.16),1.0);BR=DUST(30,4,(0xd8d0f0,0xffffff),.07,4);NF=[ntag(x,P.R,.50) for x in('อิน','ฟ้า','ฝน')];[(pos(g,x,.95+.2*i,-.50),rot(g,0,PI,r_)) for i,(g,x,r_) in enumerate(zip(NF,(-.30,.05,.34),(.1,-.1,.1)))]
    def f(t,u):
        A=t<1.55;v=max(0,t-1.55);S['tick'](t);P.sway(t,.03,5);use(n,0,0,0,0);sn=.5+.5*sin(t*17);hf=bump(.75,1.35,t)
        if A:pose(n,torso=(-.02,0,.05+.012*sin(t*37)),head=(-.05,-.10,.10+.05*hf));fst(n,-.66,1.45,0,lead=.1);both(n,.56,.14,.36);mlook(n,eye=.12+1.3*(1-ss(.1,.25,t)),brow=-.9,browY=1.2,smile=-.55,mouth=.02,nob=1)
        else:pose(n,torso=(-.02,0,.012*sin(t*37)),head=(-.04,.50*ss(.2,.5,v)-.1,0));fst(n,-.75,1.45,-1.05,lead=.1);both(n,.56,.20,.40);mlook(n,eye=1.5,brow=-.8,browY=1.3,smile=-.45,mouth=.07,lx=.85*ss(.2,.5,v),nob=1)
        tags(1,n);x=(2.05-.20*ss(0,.5,t)+.04*sin(t*17)*(.3<t)) if A else 1.95-.12*sn
        w.set(x,0,-2.75 if A else -3.75,-.26 if A else -.22,1.0,bob=-.95+.03*sin(t*17),neck=(1.05,-.02),hd=(-.72+.06*sn-.10*hf,-.12,.10*sin(t*2.1)),jaw=.05 if A else .10+.45*ss(.55,.95,v),eye=.8 if A else .8+.5*ss(.5,.8,v),brow=.05+.3*ss(.5,.8,v),legs=crouch(None,t,1.15),t=t,smoke=0);k=ss(.70,.85,t)*(1-ss(1.4,1.5,t));Q.at(0,1.05,4.65+.05*sin(t*4),.9,k,.1*sin(t*3)) if k>.02 else Q.off();BR.tick(max(0,t-.75)*1.3,-.1,2.1 if .75<t<1.5 else -60,1.9,1)
        cam(t,1.55,lambda:LK((.10-t*.10,2.25,7.2-t*.25),(.18,2.62,.8),43,.04-.04*t,focus=(0,2.3,1.6),f=5),lambda:LK((-.25+v*.18,2.1,7.3-v*.3),(.25,2.28,.8),43,-.04+.04*v,focus=(0,2.1,1.5),f=5))
    return f
# 32 --- he could simply walk out
@shot(3.4)
def choose():
    S=alley(back=2);S['bk'](0);n=ren();belt(n);straps(n);K=light6(1,620);w=Wolf();G,TG=frontpack();RD=LT_(200,(2.4,4.6,3.2),(.6,2.4,1),(1,.24,.16),1.0);W1=LT_(130,(-1.2,2.6,5.2),(0,1.6,1.8),(1,.68,.38),.5);EX=LT_(900,(-2.4,5,-7),(-2.0,0,-5),(1,.78,.50),1.2)
    def f(t,u):
        A=t<1.80;v=max(0,t-1.80);S['tick'](t);use(n,0,0,0,0);tags(1,n);lo=ss(.1,.8,t)*(1-ss(.75,1.15,v));aw=ss(.75,1.05,t)*(1-ss(0,.2,v))
        pose(n,torso=(.10+.22*lo,-.10*aw,0),head=(.02+.10*lo+.10*(v>0)*(1-ss(1.05,1.4,v)),-.62*aw,.05*sin(t*2)));fst(n,-.20 if A else 0,1.3,0,lead=.2);y=.60-.45*lo;x=-.20 if A else 0;pos(G,x+.03*sin(t*3),y,2.30);rot(G,0,.06*sin(t*2),.03*sin(t*4));[hand(n,sd,lambda q=q:G.matrix_world@V((q*.60,-.05,1.02)),(1,-.3,-.2)) for sd,q in(('L',1),('R',-1))]
        rs=ss(.95,1.3,v);mlook(n,eye=1.15-.1*rs,brow=-.6+1.0*rs,browY=1.0-.4*rs,smile=-.25+.1*rs,mouth=.03,lx=-.9*aw,ly=-.65*(1-aw)*(1-rs)-.1,wet=.5+.4*ss(.3,.9,v))
        for g,r_ in TG:rot(g,.05*sin(t*3+r_*20),0,r_+.06*sin(t*4+r_*30))
        w.set(1.45,0,-5.2,-.15,1.05,bob=-.5,neck=(.85+.05*sin(t*5),-.1),hd=(-.35+.06*sin(t*7),-.15,.14*sin(t*1.7)),jaw=.20+.10*sin(t*5),eye=.9,brow=.1,legs=crouch(None,t,.6),t=t,smoke=0)
        cam(t,1.80,lambda:LK((.45-t*.16,2.15,8.0-t*.28),(.10,2.25,.9),45,-.03+.02*t,focus=(0,2.0,1.6),f=5),lambda:LK((-.32+v*.12,2.15,6.6-v*.26),(.0,1.92,1.2),38,.03-.02*v,focus=(0,1.9,1.9),f=4.5))
    return f
# 33 --- somebody is waiting for every one of these
@shot(3.6)
def hug():
    S=alley(back=2);S['bk'](0);n=ren();belt(n);straps(n);K=light6(1,620);w=Wolf();G,TG=frontpack();RD=LT_(260,(2.4,4.6,2.2),(.3,2.0,1),(1,.24,.16),1.0);W1=LT_(150,(-1.0,2.2,5.4),(0,1.5,1.8),(1,.68,.38),.5)
    beside(n,-.84)
    def f(t,u):
        A=t<1.90;v=max(0,t-1.90);S['tick'](t);use(n,0,0,0,0);tags(1,n);mo=1.25*mv(115,t,.55);d=ss(0,.5,t);hugp(n,G,t,1.5,0,-.05,k=.85*d,lift_=.50*(1-d),sq=d,tr=ss(1.6,2.2,t));cl=ss(.55,.85,v);pose(n,torso=(.16*d+.06*cl,0,.012*sin(t*33)*ss(1.5,2,t)),head=(.0+.10*cl-.03*d,.06*sin(t*1.6),.06-.05*cl));mlook(n,eye=1.0*(1-.93*cl),brow=-.45,browY=1.0,smile=.15-.35*cl,mouth=mo,ly=-.3,lx=.15*sin(t),wet=1)
        for g,r_ in TG:rot(g,.05*sin(t*3+r_*20),0,r_+.05*sin(t*4+r_*30))
        up=ss(1.6,2.9,t);w.set(2.35 if A else 1.05,0,-5.0+.85*ss(1.4,3.2,t),-.22 if A else -.17,1.05,bob=-.45+.75*up,pitch=.06-.48*up,neck=(.85-.27*up,-.05),hd=(-.30+.30*up,.04,-.06+.05*sin(t*2)),jaw=.15+.68*up+.04*sin(t*23)*up,eye=1+.1*up,brow=.1+.25*up,legs=paw(t,a=.3+2.45*up,b=.4+.2*up,c=-2.1*up,s=-.30-.25*up),ear=.5*up,t=t,smoke=0)
        cam(t,1.90,lambda:LK((.50-t*.18,1.90,7.0-t*.28),(.02,1.72,1.0),43,-.03+.02*t,focus=(0,1.6,1.9),f=4.5),lambda:LK((-.55+v*.2,1.35,8.4-v*.35),(.12,2.85,-.5),49,.05-.05*v,focus=(0,1.7,1.6),f=8))
    return f
# 34 --- the claw
@shot(2.2)
def claw():
    S=alley(back=2);S['bk'](0);n=ren();belt(n);straps(n);K=light6(1,620);w=Wolf();G,TG=frontpack();RD=LT_(300,(2.4,4.6,2.2),(.3,2.0,1),(1,.24,.16),1.0);W1=LT_(110,(-1.0,2.2,5.4),(0,1.5,1.8),(1,.68,.38),.5);sm=_rm('slh6',0xd8ccff,.3,emit=3.2);SL=[]
    for i in range(4):P=[(1.55+.34*i-1.25*q*q*.9-.25*q,5.6-3.75*q-.10*i,.15+1.1*math.sin(q*PI*.55)) for q in[j/12 for j in range(13)]];SL.append(ttube(P,1,sm,None,.022))
    beside(n)
    def f(t,u):
        S['tick'](t);use(n,0,0,0,0);tags(1,n);hugp(n,G,t,1.5,0,-.05,tr=1);pose(n,torso=(.24,0,.014*sin(t*35)),head=(.12,.0,.02));mlook(n,eye=.06,brow=-1.0,browY=1.2,smile=-.55,mouth=.05,wet=1)
        up=1+.12*ss(0,.85,t);h_=ss(.95,1.42,t)**1.6;q=lerp(2.75*up,1.22,h_);w.set(**{**FZ,'pitch':-.34-.12*(1-h_),'neck':(.80-.28*(1-h_),-.02),'hd':(.34-.36*(1-h_),.03,-.05),'jaw':.78+.10*(1-h_)+.03*sin(t*25)*(t<1.45)},legs=paw(0,a=q,b=lerp(.6,.08,h_),c=lerp(-2.1,-1.9,h_),s=lerp(-.55,-.50,h_)),t=1+min(t,1.45)*.1,smoke=0)
        for i,o in enumerate(SL):hide(o,not(1.15+.02*i<t<1.50));
        rl_=ss(1.42,1.55,t)
        LK((-.95+.75*u,1.05+.55*u,9.6-2.0*ss(.9,1.5,t)),(.22,3.05-.75*ss(1.0,1.5,t),-.3),50-4*ss(1,1.5,t),.08-.07*u,focus=(0,1.7,1.4),f=7)
    return f
# 35 --- and the world stops
@shot(3.0)
def still():
    S=alley(back=2);S['bk'](0);n=ren();belt(n);straps(n);K=light6(1,600);w=Wolf();G,TG=frontpack();RD=LT_(160,(2.4,4.6,2.2),(.3,2.0,1),(.72,.60,1),1.0);W1=LT_(130,(-1.0,2.2,5.4),(0,1.5,1.8),(.86,.86,1),.5);R=random.Random(6);L=S['L'];[inst(L[i%len(L)],R.uniform(-2.6,2.6),R.uniform(3.2,5.4),R.uniform(-3.5,-1.0),R.uniform(-1,1),R.uniform(-3,3),R.uniform(-1,1),R.uniform(.35,.6)) for i in range(7)];PD=[tb(.05,.05,.05,_rm('pdz',0xe8e0ff,.5,emit=1.0),R.uniform(-2.2,2.2),R.uniform(.5,4.2),R.uniform(-1,3.2),0) for _ in range(44)]
    beside(n)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](1.0);use(n,0,0,0,0);tags(1 if A else 0,n);hugp(n,G,0,1.5,0,-.05,sq=1);op=ss(.10,.35,v);lk=ss(.65,.95,v);pose(n,torso=(.24-.08*op,0,0),head=(.12-.12*op,.55*lk,.02+.04*lk));mlook(n,eye=.06+1.35*op,brow=-1.0+.3*op,browY=1.2,smile=-.5+.25*op,mouth=.04+.12*lk,lx=.8*lk,ly=.4*lk,wet=1);frozen(w)
        for o in PD:pass
        an=-.27+.30*ss(0,1.5,t)
        cam(t,1.50,lambda:LK((8.0*sin(an)+.1,1.9+.35*t,1.2+7.6*math.cos(an)),(.20,2.35,.6),46,-.05+.04*t,focus=(0,1.9,1.2),f=8),lambda:LK((-.34+v*.14,1.78,6.1-v*.28),(.12,1.82,1.2),39,.03-.02*v,focus=(0,1.7,1.9),f=5))
    return f
def orange(e=150):return LT_(e,(.2,2.0,5.2),(0,1.6,1.9),(1,.55,.20),.7)
def rear(n,t,z=3.3,x=-.98,yaw=PI-.22):
    """over his shoulder. he is still on one knee"""
    use(n,0,0,0,yaw);kneel(n,x,z,yaw,.55)
# 36 --- would you like to send it back
@shot(3.4)
def ask():
    S=alley(back=2);n=ren();belt(n);straps(n);K=light6(.9,600);w=Wolf();G,TG=frontpack();OR=orange(0);T=Tueng();Q=Screen();BK=LT_(260,(-.5,7,5),(0,3.0,-5),(.80,.74,1),2.4);OS=LT_(0,(.5,2.7,1.0),(-.5,2.0,3.3),(1,.60,.24),.9)
    beside(n)
    def f(t,u):
        A=t<1.80;v=max(0,t-1.80);S['tick'](1.0);S['bk'](not A);m1=mv(116,t,.58);tags(0,n);po=ss(.10,.38,t);sc=ss(.0,.30,v);use(n,0,0,0,0);hide(w.G,0)
        if A:hugp(n,G,0,1.5,0,-.05,sq=1);lk=ss(.25,.5,t);pose(n,torso=(.16,0,0),head=(.0-.05*lk,.40*lk,.05));mlook(n,eye=1.3,brow=-.6,browY=1.1,smile=-.15,mouth=.07,lx=.75*lk,ly=.2*lk,wet=.7);frozen(w);OR.data.energy=170*po;OS.data.energy=0;Q.set(0,-60,0);T.set(1.02,1.95*po+.15+.06*sin(t*3),2.1,-.35+.1*sin(t*2),.95,m1,1-.9*bump(1.1,1.24,t),.22*sin(t*6)+.5*bump(.3,.7,t),.08*sin(t*3),0,(.9,.9+.6*sin(t*8)),1+.05*sin(t*9)*(m1>0)+.25*bump(.15,.45,t))
        else:
            rear(n,t,x=-.76);pose(n,torso=(.05,0,0),head=(-.10,-.20,.03*sin(t*2)));both(n,.5,.4,.6);mlook(n);pos(G,0,-60,0);pos(w.G,0,-80,0);OR.data.energy=0;OS.data.energy=240*sc;K[0].data.energy=420;Q.set(.66,2.78+.03*sin(t*2),.2,-.06+.03*sin(t*1.5),.84*sc+.05*bump(.1,.4,v),0,.5+.5*sin(t*8),0);T.set(1.20,1.02+.05*sin(t*3),1.0,-.25,.92,m1,1-.9*bump(2.9,3.03,t),.22*sin(t*6),.06*sin(t*3),0,(.4,1.9+.15*sin(t*7)),1+.05*sin(t*9)*(m1>0))
        cam(t,1.80,lambda:LK((.45-t*.14,1.85,6.9-t*.28),(.22,1.85,1.2),41,-.03+.02*t,focus=(.1,1.8,1.9),f=4.5),lambda:LK((.10+v*.08,2.55,8.2-v*.30),(.12,2.48,.2),43,.02-.02*v,focus=(.3,2.6,.3),f=7))
    return f
# 37 --- can i do that
@shot(3.0)
def can():
    S=alley(back=2);S['bk'](0);n=ren();belt(n);straps(n);K=light6(.9,600);w=Wolf();G,TG=frontpack();OR=orange(190)
    beside(n)
    def f(t,u):
        S['tick'](1.0);mo=1.3*mv(117,t,.58);use(n,0,0,0,0);tags(0,n);hugp(n,G,0,1.5,0,-.05,sq=1);q=bump(1.15,1.9,t);pose(n,torso=(.14-.05*u,0,0),head=(-.02-.05*q,.16*sin(t*1.5),.05+.13*q));mlook(n,eye=1.35-.95*bump(1.02,1.16,t),brow=-.7,browY=1.1+.2*q,smile=-.1,mouth=mo,lx=.3*sin(t*2.1),ly=.1,wet=.9);frozen(w);OR.data.energy=190+14*sin(t*7)
        LK((.32-.34*u,1.78,5.9-.65*u),(.08,1.78,1.2),38,-.02+.03*u,focus=(0,1.72,1.9),f=4)
    return f
# 38 --- you always could
@shot(4.2)
def always():
    S=alley(back=2);n=ren();belt(n);straps(n);K=light6(.9,600);w=Wolf();G,TG=frontpack();OR=orange(0);T=Tueng();Q=Screen();BK=LT_(240,(-.5,7,5),(0,3.0,-5),(.80,.74,1),2.4);FL=LT_(60,(-.6,2.6,5.0),(0,2.2,2.2),(1,.86,.7),.5)
    beside(n)
    def f(t,u):
        A=t<2.20;v=max(0,t-2.20);S['tick'](1.0);S['bk'](A);m1=mv(118,t,.58);use(n,0,0,0,0)
        if A:
            pos(n['root'],0,-60,0);tags(0,n);pos(G,0,-60,0);pos(w.G,0,-80,0);OR.data.energy=0;FL.data.energy=60;Q.set(.55,2.75,-.6,-.10,.95,0,.5+.5*sin(t*8));sd=ss(1.0,1.5,t);T.set(-.10,2.10+.06*sin(t*2.6),2.2,.10+.10*sin(t*1.7),1.75,m1,1-.15*sd-.85*bump(.75,.89,t),.16*sin(t*5)-.25*sd,-.16*sd+.04*sin(t*2),.06*sd,(.3+.2*sin(t*4),.3+.2*sin(t*4)),1+.04*sin(t*9)*(m1>0))
        else:
            tags(0,n);FL.data.energy=0;pos(T.G,0,-60,0);Q.set(0,-60,0);hugp(n,G,0,1.5,0,-.05,sq=1);a=ss(.35,1.1,v);pose(n,torso=(.14,0,.02*sin(t*3)*a),head=(.02+.20*ss(.15,.6,v)-.26*ss(1.05,1.5,v),.04,.05));mlook(n,eye=1.3-.35*a-.6*bump(.55,.75,v),brow=-.8,browY=1.2,smile=-.25-.15*a,mouth=.05+.10*a,ly=-.55*ss(.15,.6,v)*(1-ss(1.05,1.5,v)),wet=1.3);frozen(w);OR.data.energy=190
        cam(t,2.20,lambda:LK((.22-t*.10,2.2,6.4-t*.20),(.02,2.22,1.6),37,-.03+.025*t,focus=(0,2.15,2.4),f=4.5),lambda:LK((-.25+v*.10,1.78,5.6-v*.22),(.03,1.80,1.2),36,.02-.015*v,focus=(0,1.72,1.9),f=4))
    return f
# 39 --- send it back
@shot(4.8)
def press():
    S=alley(back=2);n=ren();belt(n);straps(n);K=light6(.9,600);w=Wolf();G,TG=frontpack();OR=orange(0);Q=Screen();BK=LT_(260,(-.5,7,5),(0,3.0,-5),(.80,.74,1),2.4);OS=LT_(230,(.5,2.7,1.0),(-.5,2.0,3.3),(1,.60,.24),.9);AU=Aura();T=Tueng();BL=LT_(0,(0,1.9,2.9),(0,2.3,-2),(1,.55,.20),.5);TP=1.72
    beside(n)
    def f(t,u):
        A=t<2.40;v=max(0,t-2.40);S['tick'](1.0 if t<3.0 else t-2.0);S['bk'](A);tags(not A,n);use(n,0,0,0,0)
        if A:
            pr=ss(TP,TP+.10,t)-.5*ss(TP+.25,TP+.45,t);K[0].data.energy=420;rear(n,t,z=1.78,x=-.95,yaw=PI-.42);pose(n,torso=(.10,-.10,0),head=(-.06,-.25,0));mlook(n);pos(G,0,-60,0);pos(w.G,0,-80,0);f.au=None;OR.data.energy=0;OS.data.energy=230+500*bump(TP,TP+.5,t);Q.set(.42,2.55,.2,-.06,.94,pr,(.5+.5*sin(t*8))*(t<TP));tr=.03*sin(t*41)*(1-ss(TP-.15,TP,t));q=ss(.25,1.25,t)*.86+.14*ss(TP-.12,TP,t)
            hand(n,'R',lambda:T_(n,-.5,.4,.6)().lerp(Q.B.matrix_world@V((.12+tr,-.22,-.08+tr)),q) if 0 else T_(n,.1,.5,.7)().lerp(Q.B.matrix_world@V((.10+tr,-.20,-.06+tr*.7)),q),(1,-.3,-.2));hand(n,'L',lambda:T_(n,.5,.4,.6)(),(1,-.4,-.2));T.set(1.25,1.02+.05*sin(t*3)+.25*bump(TP+.05,TP+.45,t),1.0,-.3,.90,0,1,.22*sin(t*6),.06*sin(t*3),0,(.5+1.6*ss(TP,TP+.15,t),.5+1.6*ss(TP,TP+.15,t)))
        else:
            Q.set(0,-60,0);pos(T.G,0,-60,0);OS.data.energy=0;k=ss(.05,.5,v);up=ss(.35,1.0,v);kneel(n,-.05,1.5,0,.85-.75*up);pos(G,-.95,-.02,2.0+.1*up);rot(G,-.05,.35,.0);pose(n,torso=(.10-.28*up,0,.015*sin(t*40)*k),head=(.10-.16*up,.03*sin(t*2),0));both(n,.62+.38*up,.35+.22*up+.03*sin(t*11),.66-.35*up);mlook(n,eye=1.0+.45*k,brow=-.3+.5*up,browY=1.1-.3*up,smile=-.1,mouth=.05+.12*bump(.05,.7,v),ly=-.6*(1-ss(.3,.7,v)),wet=.5);f.au=(k*(1+.05*sin(t*13)),v);OR.data.energy=90+160*k;BL.data.energy=700*k;K[0].data.energy=560;frozen(w)
        cam(t,2.40,lambda:LK((2.15-t*.14,2.15,4.9-t*.42),(-.22-.03*t,1.92-.06*t,.45),41,-.04+.02*t,focus=(-.2,1.6,.5),f=6),lambda:LK((.45-v*.16,1.95,7.4+v*.35),(.06,2.45+.22*v,.8),45,-.03+.015*v,focus=(0,1.9,1.7),f=5))
    def tk(t):
        if f.au:p=T_(n,0,.60,.42)();AU.set(p.x,p.z,-p.y,*f.au)
        else:AU.set(0,-60,0,0,t)
    LATE.append(tk);return f
