"""EP.7 middle: a counter, a queue, a pile of them, the boxes from his old life, and something big wakes up."""
from s7a import *
from world5 import _rm
def qline(h,t,n,x=1.15,z=.9,dz=-1.30,hop=.0,k0=0,yaw=-.35,face=1,y=0):
    """the queue, one behind the other, back to the far end"""
    for i in range(k0,n):j=i-k0;h.set(i,x+.22*sin(j*1.9)+.10*j*.3,y,z+dz*j,yaw*(1-.06*j)+.10*sin(t*2+i),t*.6+i,.06+hop,1.06,.02,.05*sin(t*3+i*2))
# 12 --- please form a line
@shot(3.4)
def queue():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);C=counter();h=Horde(12);CD=cards7(h,12);DS=DUST(26,3,(0xffe2b0,0xffffff),.08,5);T=Tueng();Q=Num(['?'],1.0,0xb060ff)
    def f(t,u):
        A=t<1.75;v=max(0,t-1.75);S['tick'](t,0);S['gate'].op(.58);P.sway(t,.05,6);mo=1.4*mv(128,t,.60);use(n,0,0,0,0);tags(1,n);d=ss(.10,.30,t);bn=.10*abs(sin((t-.30)*16))*math.exp(-9*max(0,t-.30))*(t>.30);[hide(c,A) for c in CD]
        for o in C.W:pass
        if A:
            pos(C.Z,0,3.4*(1-d)**1.5*(t<.30)+bn,1.75);rot(C.Z,.0,0,.10*(1-d));up=ss(.55,.80,t);pose(n,torso=(.16*(1-up)-.03,0,.03*sin(t*6)*up),head=(.10*(1-up)-.04,.06*sin(t*3),.05*sin(t*6)*up));fst(n,0,.55,0,lead=.1);hand(n,'L',lambda:T_(n,.50,.42,.95)().lerp(T_(n,.98,1.32+.10*sin(t*12),.35)(),up),(1,-.2,-.3));hand(n,'R',lambda:T_(n,-.50,.42,.95)().lerp(T_(n,-.98,1.32-.10*sin(t*12),.35)(),up),(1,-.2,-.3));mlook(n,eye=1.15,brow=.15,browY=.9,smile=.55,mouth=max(mo,.05),lx=.1*sin(t*3));DS.tick(max(0,t-.28)*1.7,0,.05 if t>.28 else -60,1.75,1.3);T.set(0,-60,0)
            for i in range(12):r=i//5;c=(i%5-2)*1.35+.4*(r%2);h.set(i,c,0,-4.4-1.5*r,-c*.05,t*.3,.06,1.05,.0,.18*(-1)**i*ss(.9,1.2,t))
            k=ss(1.0,1.15,t)*(1-ss(1.6,1.72,t));Q.at(0,-1.45,2.9,-4.0,k) if k>.02 else Q.off()
        else:
            Q.off();pos(C.Z,-.66,0,1.55);rot(C.Z,0,.95,0);pose(n,torso=(.06,0,.02*sin(t*5)),head=(.02,-.10+.12*sin(t*2),.05*sin(t*5)));fst(n,-1.12,.55,.75,lead=.1);pt=ss(.05,.3,v);hand(n,'R',lambda:T_(n,-.30,.55,1.00)(),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.50,.42,.95)().lerp(T_(n,.66,1.05+.06*sin(t*10),.90)(),pt),(1,-.3,-.3));mlook(n,eye=1.1,brow=.2,browY=.8,smile=.55,mouth=max(mo,.05),lx=.55);DS.tick(0,0,-60,0,1);T.set(-1.55,3.9+.06*sin(t*3),-.3,.45,.72,0,1,.22*sin(t*6),.06*sin(t*3),0,(.8+.4*sin(t*9),.8+.4*sin(t*9)))
            hp=abs(sin(v*9))*(1-ss(.5,.8,v));qline(h,t,12,1.28,1.1,-1.42,.10+.5*(1-ss(.3,.7,v)),0,-.35,1,0)
        cam(t,1.75,lambda:LK((.30-t*.14,2.15,7.7-t*.28),(.0,2.12,.8),45,-.03+.02*t,focus=(0,1.9,1.2),f=6),lambda:LK((.10+v*.16,3.0-.15*v,8.0-v*.30),(.10,1.95,-1),46,.04-.03*v,focus=(0,1.5,1.0),f=10))
    return f
# 13 --- next
@shot(3.2)
def next_():
    S=lane();S['clear']();n,P=ren6();L=LR(rev=0);C=counter();h=Horde(12);CD=cards7(h,12,5);I=[Imp() for _ in range(3)];IC=[qcard(k,i.G) for k,i in zip((2,3,4),I)];[(pos(c,.1,2.05,.2)) for c in IC];B=LBox(24);R=Ring7(3,0xffc060,2.2,.028);OR=LT_(0,(-.2,2.0,4.0),(-.5,1.8,1),(1,.55,.20),.6);T0=(-.06,.50,1.04);D_=.54
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t,0);S['gate'].op(.55);P.sway(t,.08,11);mo=1.45*mv(129,t,.62);use(n,0,0,0,0);tags(1,n);pos(C.Z,-.66,0,1.55);rot(C.Z,0,.95,0);kk_=0;bxs=(0,0,0)
        for j,(I_,t0) in enumerate(zip(I,T0)):
            q=t-t0;ht=.24
            if q<-.05 or q>1.4:I_.set(0,-60,0);continue
            a=ss(0,.18,q);b=ss(.14,ht,q);k=math.exp(-7*max(0,q-ht))*(q>ht);g=max(0,q-.34)
            if g<=0:
                x=lerp(2.1,.95,a)-.28*b*(j!=2);I_.set(x,.5*math.sin(PI*a)*(a<1)+.35*b*(j==2),1.15-.1*j,-1.1,1.05,1,(.20,.55,.25)[j]*b,0,hd=((0,.45*b,.10)[j],0,0),open=(.5,.3,1.2-.9*b)[j],eye=1.2,brow=.5,arm=((.3,2.0*a),(-.6,-.6),(1.6,1.6))[j],az=((.2,1.4*a-1.6*b),(.3,.3),(.1,.1))[j],leg=(.5*sin(q*30),-.5*sin(q*30)),t=t);hide(IC[j],0)
            else:I_.set(.7+(.4,2.0,-.5)[j]*g,(.35*(j==2))+7.5*g-3.0*g*g,1.1-27*g,-.2,1.05,1.12,-1.1,g*(3,-4,5)[j],hd=(-.2,0,0),open=1.0,eye=1.5,brow=-.8,arm=(2.0+.6*sin(t*25),2.0-.6*sin(t*25)),az=(.9,.9),leg=(1+.4*sin(t*22),1-.4*sin(t*22)),t=t)
            if 0<q<.62:kk_=max(kk_,k);bxs=(ss(.22,.30,q)*(1-ss(.50,.60,q)),ss(.30,.36,q),max(0,q-.31));R.set(-.30,1.75,1.9,q,.32,.30,1.7,gap=.05)
        if not bxs[0] and not kk_>.05:R.set(0,-60,0,0,9)
        f.s=bxs;OR.data.energy=30+260*bxs[0]*(A or v<.3);c=ss(.20,.42,v)
        pose(n,torso=(-.02-.14*kk_,-.10*kk_,0),head=(.02-.08*kk_,.10+.10*sin(t*4)-.25*c,.05*sin(t*6)));fst(n,-1.12,.55,.75*(1-.45*c),lead=.1);hand(n,'R',lambda:T_(n,-.44,.50,.92)().lerp(T_(n,-.70,1.35+.06*sin(t*11),.60)(),c),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.46,.50,.92)(),(1,-.4,-.3));mlook(n,eye=1.1-.35*(kk_>.4)+.1*c,brow=.25,browY=.7,smile=.60,mouth=max(mo,.10*kk_),lx=.6*(1-.6*c))
        s_=ss(0,.5,v);qline(h,t,12,1.55-.30*s_,-.75+1.0*s_,-1.42,.10+.45*bump(0,.5,v),0,-.35)
        for i in range(12):hide(CD[i],0)
        C.bell.scale=(1,1,1-.3*bump(.30,.45,v))
        cam(t,1.60,lambda:LK((.14-t*.10,2.25,7.5-t*.30),(-.08,2.05,.6),45,.03-.03*t,focus=(0,1.8,1.1),f=7),lambda:LK((.10+v*.08,2.25,6.3-v*.30),(-.62,2.22,.5),43,-.04+.03*v,focus=(-1,2,.8),f=5.5))
    def tk(t):p=T_(n,0,.50,1.05)();B.set(p.x,p.z,-p.y,.5,.01+.54*f.s[0],f.s[1],t,0,.05*sin(t*11),f.s[2])
    LATE.append(tk);return f
# 14 --- the number starts to run
@shot(2.6)
def num():
    S=lane();S['clear']();n,P=ren6();N=retag(n,['-0','2','20','40','90']);L=LR(rev=0);h=Horde(9);OR=LT_(0,(-.2,2.2,4.4),(0,1.9,1),(1,.55,.20),.6);B=LBox(20);R=Ring7(3,0xffc060,2.2,.028);SP=blocky.Cubes(40,.8,1.6,(0xffc840,0xfff2c0,0x7ad8ff),5,.05,4);TT=(.30,.72,1.14,1.56)
    def f(t,u):
        S['tick'](t,0);S['gate'].op(.52);P.sway(t,.09,11);use(n,0,0,0,0);i=sum(t>=q for q in TT);lt=t-(TT[i-1] if i else -9);hit=min([abs(t-q) for q in TT]+[9]);po=1+.75*math.exp(-9*max(0,lt))*(i>0);k=max([math.exp(-8*max(0,t-q))*(t>=q) for q in TT]+[0]);N.show(i,po*(1+.10*i*(i>0)));f.i=i
        pose(n,torso=(-.06*k,.08*(-1)**i*k,0),head=(-.05-.16*ss(.5,.9,t),.10*(-1)**i*k,.05*(-1)**i*k));fst(n,0,1.0,0,lead=.14);both(n,.62+.10*k,.38+.10*k,.55);mlook(n,eye=1.2+.25*ss(1.3,1.7,t),brow=.1,browY=.9+.3*ss(1,1.5,t),smile=.30+.15*k,mouth=.10+.16*k+.10*ss(1.6,1.8,t),ly=.95*ss(.5,.9,t))
        for j in range(9):
            t0=TT[min(3,j//2)]+.03*(j%2);g=t-t0;sd=1 if j%2 else -1;h.set(j,sd*(1.45+1.2*max(0,g)),.3+(5.5*g-2.2*g*g if g>0 else 0),.4-22*g if g>0 else .6,-sd*1.0 if g<0 else 0,t,.3,1.0,-1.1*(g>0),g*5*(g>0),1*(g>0)) if -.22<g<1.2 and j<8 else h.off(j)
            if -.22<g<0 and j<8:G=h.L[j]['G'];G.location.x+=sd*(-g*6)
        f.s=(max(0,1-abs((lt if i else 9)-.05)/.16),1,max(0,lt) if i else 0);OR.data.energy=30+300*k;R.set(0,1.6,.0,lt if i else -1,0,.30,1.9,gap=.05)
        SP.tick(t*1.5,0,3.3 if i else -60,1.0,1)
        LK((.28-.32*u,1.85+.05*k*sin(t*50),6.9-.9*u),(.0,2.34,.8),43,-.04+.06*u,focus=(0,2.3,1.1),f=5)
    def tk(t):p=T_(n,0,.50,.95)();B.set(p.x,p.z,-p.y,0,.01+.55*f.s[0],1,t,0,0,f.s[2])
    LATE.append(tk);return f
def heap7(h,t,k=1,sq=0,cx=0,cz=1.0,sh=0):
    """they lie on top of him in a mound. k 0 far away, 1 on the heap"""
    R=random.Random(8);n=len(h.L)
    for i in range(n):
        r=0 if i<7 else 1 if i<12 else 2;m=(7,5,3)[r];a=(i-(0,7,12)[r])*2*PI/m+.5*r+.3;d=(1.35,.85,.34)[r];yy=(.10,1.02,1.80)[r]*(1+.08*sq);x,z=cx+d*math.cos(a),cz+d*math.sin(a)*.75;q=ss(.05*i*.6,.25+.05*i*.6,k);X=lerp(x*2.0+(-1)**i*1.5,x,q);Z=lerp(z-5.5,z,q);Y=yy*q+2.0*math.sin(PI*q)*(q<1);h.set(i,X+.03*sin(t*50+i)*sh,Y+.03*sin(t*43+i*2)*sh,Z,-a+PI/2+R.uniform(-.5,.5),t,.9*(1-q)+.06,1.05,.35*q+R.uniform(-.2,.2)*q,R.uniform(-.5,.5)*q,(1-q)*1.0+.5*q*abs(sin(t*9+i)))
# 15 --- nobody waits for a number
@shot(2.6)
def pile_():
    S=lane();S['clear']();n,P=ren6();N=retag(n,['90']);L=LR(rev=0);h=Horde(15);DS=DUST(40,4,(0xd8d0f0,0xffffff),.09,6);CD=[qcard(k) for k in(7,8,9,20,22,23,24,25)];C=counter();OR=LT_(0,(0,1.4,1.0),(0,2.4,4),(1,.55,.20),.5)
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);S['tick'](t,0);S['gate'].op(.48);P.sway(t,.10,11);use(n,0,0,0,0);tags(1,n);pos(C.Z,-1.9,0,2.3) if A else pos(C.Z,-2.1,0,2.0);rot(C.Z,0,.5,0)
        if A:
            sc=ss(.40,.65,t);pose(n,torso=(-.16*sc,0,.02*sin(t*30)*sc),head=(-.05,.06*sin(t*9)*sc,.04));fst(n,0,1.5,0,lead=.2);both(n,lerp(.60,.62,sc),lerp(.35,1.10,sc),lerp(.5,.85,sc),(1,-.3,-.2));mlook(n,eye=1.1+.35*sc,brow=-.7*sc+.1,browY=.8+.4*sc,smile=.4-.7*sc,mouth=.06+.40*sc,lx=.2*sin(t*8))
            for i in range(15):r=i//5;c=(i%5-2)*1.15+.4*(r%2);z=-9.0-1.5*r+8.6*ss(.05,1.45,t)*(1+.02*i);h.set(i,c*(1-.25*ss(.8,1.4,t)),1.3*ss(1.05,1.42,t)*(r==0),z,-c*.05,t,1,1.06,.15,0,1)
            for i,c in enumerate(CD):q=max(0,t-.25-.05*i);pos(c,(-1)**i*(.5+.35*i)*(.6+.6*q),1.9+3.4*q-2.2*q*q,-3.2+3.2*q+.4*i);rot(c,5*q,4*q+i,3*q);c.scale=(1.3 if q>0 else .001,)*3
            DS.tick(t*1.6,0,.1,-3+3*t,1.5)
        else:
            [pos(c,0,-60,0) for c in CD[2:]];heap7(h,t,1,.5*sin(t*11),0,1.0,1);pose(n,torso=(0,0,0),head=(0,0,0));fst(n,0,.80,0,lead=.1,y=1.15);w_=.10*sin(t*13);hand(n,'R',lambda:T_(n,-.62+w_,1.75,.30)(),(1,0,-.3));hand(n,'L',lambda:T_(n,.55,.3,.3)(),(1,-.3,-.3));mlook(n,eye=.1);DS.tick(t*1.3,0,.1,1.5,1.5);pos(CD[0],-1.5,.9-.9*ss(0,.4,v),2.9);rot(CD[0],-1.35*ss(0,.4,v),.4,.2*sin(v*9)*(1-ss(0,.4,v)));pos(CD[1],1.35,1.6-1.55*ss(.1,.7,v),2.7);rot(CD[1],-1.4*ss(.3,.7,v),-.3,.5*sin(v*7)*(1-ss(.1,.7,v)))
        OR.data.energy=0 if A else 60*ss(.6,1.1,v)
        cam(t,1.45,lambda:LK((.34-t*.18,1.75,7.0-t*.25),(.0,2.10,.8),45,-.05+.05*t,focus=(0,2,1.5),f=6),lambda:LK((-.34+v*.22,2.1,8.3-v*.35),(.05,2.35,.8),45,.04-.04*v,focus=(0,1.8,1.5),f=7))
    return f
# 16 --- all of it, back to all of them
@shot(2.8)
def boom():
    S=lane();S['clear']();n,P=ren6();N=retag(n,['90','300']);L=LR(rev=0);h=Horde(15);DS=DUST(60,7,(0xffe2b0,0xffffff,0xffb060),.11,8);B=LBox(70);R=Ring7(4,0xffb050,2.6,.035);OR=LT_(0,(0,1.4,1.4),(0,2.4,5),(1,.55,.20),.8);RY=[tb(.10,5.5,.10,_rm('ry7',0xffc060,.3,emit=3.0),0,2.9,0,0,empty(),taper=(3.2,1)) for _ in range(9)];TR=[ttube([(0,0,0),(0,-1.0,0)],1,_rm('trl7%d'%(i%3),(0xffb050,0x7ad8ff,0xd8a0ff)[i%3],.3,emit=2.6),empty(),.05) for i in range(15)];ST=[(lambda e:([spike(_rm('tw7%d'%(i%3),(0xfff0c0,0xbfe8ff,0xf0c8ff)[i%3],.3,emit=5),e,j*PI/2,.50 if j%2 else .40,.085) for j in range(4)],e)[1])(empty()) for i in range(15)];HT=1.0
    def f(t,u):
        A=t<1.25;v=max(0,t-HT);S['tick'](t,0);S['gate'].op(.45);P.sway(t,.12,11);use(n,0,0,0,0);po=1+1.2*math.exp(-7*max(0,t-1.55))*(t>1.55);N.show(1 if t>1.55 else 0,po);gl=ss(0,.9,t);sw=ss(.3,1.0,t)
        pose(n,torso=(-.16*ss(0,.2,v)*(1-ss(.9,1.4,v)),0,.01*sin(t*40)),head=(-.16*ss(.3,.7,v),.05*sin(t*3),0));fst(n,0,1.0,0,lead=.18);o_=ss(0,.18,v);hand(n,'L',lambda:T_(n,.45,.35,.6)().lerp(T_(n,1.05,1.25,.35)(),o_),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.45,.35,.6)().lerp(T_(n,-1.05,1.25,.35)(),o_),(1,-.3,-.3));mlook(n,eye=1.25,brow=.1,browY=1.0,smile=.5*ss(.3,.7,v),mouth=.35*(1-ss(.5,1.0,v))+.12,ly=.7*ss(.3,.7,v))
        if v<=0:heap7(h,t,1,1.5*sw+.8*sin(t*17)*sw,0,1.0,1+3*sw);[pos(o.parent,0,-60,0) for o in TR];[pos(e,0,-60,0) for e in ST]
        else:
            for i in range(15):
                a=i*2.4+.4;sp=.55+.45*((i*7)%5)/5;e=1-math.exp(-2.2*v);X=(1.0+5.2*sp*e)*math.cos(a)*(.62);Y=1.2+(4.2+5.2*((i*3)%7)/7)*e*1.15-1.1*v*v;Z=1.0-(2+9*e)*(.55+.45*sp);h.set(i,X,Y,Z,a,t,.2,1.0*(1-.55*ss(.5,1.3,v)),-1.0+v*3,v*(5+i%4),1);tr=TR[i].parent;pos(tr,X,Y-.3,Z);rot(tr,0,0,-math.cos(a)*.5);tr.scale=(1,1,max(.05,2.2*(1-ss(.2,1.1,v))+.05));s_=ss(.75+.05*i,.85+.05*i,v)*(1-ss(1.05+.05*i,1.35+.05*i,v));e_=ST[i];pos(e_,X,Y,Z+.6) if s_>.02 else pos(e_,0,-60,0);e_.scale=(max(.01,1.5*s_),)*3;rot(e_,0,0,v*2)
                if v>.85+.05*i:h.off(i)
        for i,o in enumerate(RY):e=o.parent;on=.25<t<1.15;pos(e,0,1.0 if on else -60,1.0);rot(e,.5*sin(i*1.7),0,(i-4)*.36+.08*sin(t*9+i));e.scale=(.5+.6*gl,.5+.6*gl,max(.02,gl*(.7+.3*sin(t*21+i)))*(1-ss(1.0,1.15,t)))
        R.set(0,1.6,1.6,t,HT,.6,6);DS.tick(max(0,v)*2,0,.2 if v>0 else -60,.8,1.4);OR.data.energy=500*gl*(1-.75*ss(.3,1.2,v));f.s=(ss(0,.06,v)*(1-ss(1.2,1.5,v)),ss(0,.08,v),v)
        sh=shk(t,HT,.16)
        cam(t,1.25,lambda:LK((-.14+t*.10,2.0+sh,8.0-t*.15),(.05+sh,2.45,.8),46,.02+.02*t,focus=(0,1.8,1.5),f=8),lambda:LK((.10-v*.10,1.55,8.6+v*.35),(0,3.75+.25*v,-1),52,-.04+.03*v,focus=(0,2,1),f=12))
    def tk(t):p=T_(n,0,.55,1.05)();B.set(p.x,p.z,-p.y,0,.01+.72*f.s[0],f.s[1],t,0,0,f.s[2])
    LATE.append(tk);return f
OLDN=('ได้ครับ','ไม่เป็นไร/ครับ','เดี๋ยวผม/ทำเอง','ผมไหว/ครับ','ขอโทษ/ครับ')
# 17 --- everything he ever swallowed
@shot(3.2)
def old():
    S=lane();S['clear']();n,P=ren6();N=retag(n,['300']);L=LR(rev=0);T=Tueng();D0=[]
    for i,x in enumerate(OLDN):o=oldbox(x,1.0,(0xb88e5c,0xa87848,0xc89a68,0x9a7048,0xb08a60)[i],('#ffe27a','#ffd0a0','#c8f0b0','#b8e0ff','#ffc8d8')[i]);D0.append(baked(o,'ob'));bpy.data.objects.remove(o)
    A_=[inst(D0[i]) for i in range(5)];R=random.Random(4);B_=[(inst(D0[i%5],s=R.uniform(.9,1.15)),i) for i in range(46)];W1=LT_(160,(.6,4.2,3.6),(0,1.9,1),(1,.84,.58),.9)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t,0);S['gate'].op(.42);P.sway(t,.03,4);use(n,0,0,0,0);tags(1,n);m1=mv(130,t,.58);f.A=A
        if A:
            for i,o in enumerate(A_):q=ss(.05+.22*i,.60+.22*i,t);pos(o,(.78,.95,.62,1.05,.80)[i],lerp(6.0,(2.25,3.35,1.18,4.4,.38)[i],q)+.05*sin(t*2.4+i*1.7),(1.35,.5,1.5,-.2,1.3)[i]);rot(o,.06*sin(t*2+i),-.22+.10*sin(t*1.6+i),.10*(-1)**i+.05*sin(t*2+i))
            [pos(o,0,-60,0) for o,_ in B_];lk=ss(.25,.5,t);pose(n,torso=(.02,.05,0),head=(-.02-.08*lk,.36*lk,-.05*lk));fst(n,-.85,1.1,.15,lead=.14);hand(n,'L',lambda:T_(n,.50,.25,.45)().lerp(T_(n,.42,.80+.03*sin(t*3),1.0)(),ss(.6,1.0,t)),(1,-.4,-.3));hand(n,'R',lambda:T_(n,-.55,.25,.40)(),(1,-.4,-.2));mlook(n,eye=1.25,brow=-.45,browY=1.0,smile=.05-.2*ss(.8,1.3,t),mouth=.08+.10*ss(.3,.6,t),lx=.75*lk,ly=.25*lk,wet=.4);T.set(-.02,4.75+.05*sin(t*3),-.6,.0,.80,m1,1-.9*bump(.6,.74,t),.22*sin(t*6),.05*sin(t*3),.05,(.5,.5+.3*sin(t*5)),1+.05*sin(t*9)*(m1>0))
        else:
            [pos(o,0,-60,0) for o in A_]
            for o,i in B_:a=i*.42;q=i/46;z=.2-i*.62;pos(o,1.15+1.15*sin(a*.9)*ss(0,6,i)-.4*q,.62+.05*sin(t*2+i)+7.5*q**1.5+.10*i*(i<8)*0,z);rot(o,0,-.3+.25*sin(i*1.3+t),.08*sin(t*1.7+i))
            use(n,0,0,0,PI-.5);pose(n,torso=(-.05,0,0),head=(-.14-.10*ss(.1,.8,v),-.30+.3*ss(.1,.9,v),.05));fst(n,-.95,1.6,PI-.5,lead=.15);both(n,.60,.12,.15);mlook(n);T.set(-1.75,2.65+.05*sin(t*3),.6,-.1+.9,.78,m1,1,.22*sin(t*6),.05*sin(t*3),-.1,(.5,1.9+.15*sin(t*5)),1+.05*sin(t*9)*(m1>0))
        cam(t,1.60,lambda:LK((.20-t*.10,2.25,7.5-t*.30),(.04,2.45,.8),45,-.03+.02*t,focus=(0,2.2,1.2),f=6),lambda:LK((.75-v*.28,2.1+.35*v,9.0-v*.35),(.12,3.55+.45*v,-6),51,.05-.04*v,focus=(0,2.5,-3),f=14))
    return f
# 18 --- the smallest one
@shot(3.6)
def small():
    S=lane();S['clear']();n,P=ren6();N=retag(n,['300']);L=LR(rev=0);ob=oldbox('ได้ครับ/ครั้งแรก',.62,0xc89a68,'#fff0a0');W1=LT_(0,(.3,3.2,4.4),(0,1.8,1.4),(1,.78,.44),.6);SP=blocky.Cubes(26,.35,1.0,(0xffe0a0,0xfff6e0),4,.022,4);T=Tueng()
    def f(t,u):
        A=t<1.80;v=max(0,t-1.80);S['tick'](t,0);S['gate'].op(.40);P.sway(t,.02,3);use(n,0,0,0,0);tags(1,n);mo=1.3*mv(131,t,.55);d=ss(.0,.75,t);hv=.02*sin(t*2.6);rc=ss(.85,1.15,t)*(1-ss(1.25,1.55,t));hg=ss(.55,1.05,v);f.d=d;f.hg=hg;f.hv=hv
        pose(n,torso=(.06+.08*hg,0,.012*sin(t*2)),head=(.10+.10*hg,.06*sin(t*1.4),.05+.05*sin(t*1.5)));fst(n,-.05,1.2,0,lead=.14)
        hand(n,'L',lambda:T_(n,.34,.42+hv,1.05)().lerp(T_(n,.30,.50,.72)(),hg),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.66,.30,.60)().lerp(T_(n,-.14,1.08,1.05)(),rc).lerp(T_(n,-.30,.50,.72)(),ss(.35,.95,v)),(1,-.5,-.2))
        mlook(n,eye=1.05-.9*bump(1.0,1.15,v)-.2*hg,brow=-.65,browY=1.0,smile=.10-.10*rc+.12*hg,mouth=max(mo,.03),ly=-.55,wet=.8);W1.data.energy=90*d;T.set(1.15,3.1+.05*sin(t*3),-.4,-.35,.70,0,1-.9*bump(1.0,1.14,t),.16*sin(t*4),.10,.15,(.2,.2)) if A else T.set(0,-60,0)
        tags(A,n)
        cam(t,1.80,lambda:LK((.26-t*.11,2.20,6.5-t*.34),(.06,2.06,.9),42,-.03+.02*t,focus=(0,1.8,1.9),f=4.5),lambda:LK((-.34+v*.14,1.95,5.5-v*.28),(.0,1.92,1.0),39,.03-.02*v,focus=(0,1.8,1.7),f=4))
    def tk(t):
        bpy.context.view_layer.update();a=T_(n,.05,.68+f.hv,1.20)().lerp(T_(n,.0,.60,.66)(),f.hg);p=V((a.x-1.45*(1-f.d),a.y,a.z+1.9*(1-f.d)));pos(ob,p.x,p.z,-p.y);rot(ob,-.10,.10*sin(t*1.8)+1.2*(1-f.d),.05*sin(t*2));SP.tick(t*.9,p.x,p.z-.1,-p.y,1)
    LATE.append(tk);return f
# 19 --- something big
@shot(2.6)
def quake():
    S=lane();S['clear']();n,P=ren6();N=retag(n,['300']);L=LR(rev=0);I=[Imp() for _ in range(4)];PB=[tb(.16+.05*(i%3),.13,.15,pbr('cr7','medieval_blocks_03',1.1,0xb0a8d4,val=1.15,nor=1.7),0,-60,0,.02) for i in range(16)];DS=DUST(50,5,(0xd8d0f0,0xffffff),.09,6);J=[inst(S['L'][(i*5)%len(S['L'])],s=1.0) for i in range(6)]
    def f(t,u):
        A=t<1.30;v=max(0,t-1.30);bt=max(math.exp(-6*((t-q)%9 if t>=q else 9)) for q in(.15,.75,1.40,2.0));S['tick'](t,0);S['gate'].op(.36);P.sway(t,.06+.10*bt,15);use(n,0,0,0,0);tags(1,n);sh=.10*bt*sin(t*61)
        for i,o in enumerate(PB):x,z=-2.9+.42*i+.3*sin(i*3),2.4-1.1*(i%4);pos(o,x,.06+.55*(.6+.4*((i*7)%5)/5)*abs(sin(min(PI,max(0,((t-.15)%.60)*5.2)))),z);rot(o,3*sin(t*5+i)*bt,i,2*bt)
        for i,o in enumerate(J):q=max(0,t-.2-.14*i);s_=(-1)**i;pos(o,s_*(3.2-1.4*min(q,.75)),max(0,4.0+.3*i-7.5*q*q),-1.0-1.4*i);rot(o,3*min(q,.73),s_*2*min(q,.73),2*min(q,.73))
        DS.tick(t*1.4,0,.05,-1,1.6)
        if A:pose(n,torso=(.03,.10*sin(t*3),sh*.5),head=(-.04,.45*sin(t*3.4+.4),sh));fst(n,0,1.1,0,lead=.16);both(n,.72+.05*bt,.55+.15*bt,.50);mlook(n,eye=1.35,brow=-.4,browY=1.2,smile=-.15,mouth=.12+.15*bt,lx=.9*sin(t*3.4+.6));[i.set(0,-60,0) for i in I]
        else:
            pose(n,torso=(.0,0,sh*.5),head=(.02,.55*ss(.35,.6,v)*1-.1,.06));fst(n,0,1.1,0,lead=.16);both(n,.70,.48,.45);mlook(n,eye=1.15,brow=-.15,browY=1.0,smile=-.15*ss(.5,.8,v),mouth=.06,lx=.8*ss(.35,.6,v))
            for j,(i,x,y,z,t0) in enumerate(zip(I,(-.98,.98,-1.45,1.55),(0,0,.0,.0),(.35,.25,-.45,-.6),(0,.08,.18,.25))):q=ss(t0,t0+.38,v);i.set(lerp(x*2.6,x,q),.35*abs(sin(v*18))*(q<1),lerp(z+1.5,z,q),(-1 if x>0 else 1)*1.3*(1-q)+(-.15 if x>0 else .15),.95,1-.10*q+.02*sin(t*37)*q,0,0,hd=(.0,0,(-.28 if x>0 else .28)*-q),open=.25,eye=1.45,brow=-.9,arm=(1.9*q+.5,1.9*q+.5),az=(-.3*q,-.3*q),leg=(.8*sin(v*26)*(1-q),-.8*sin(v*26)*(1-q)),ear=.9*q,lx=.3*sin(t*9),ly=.2,t=t)
        cam(t,1.30,lambda:LK((.30-t*.14+sh*.5,1.95+sh,7.0-t*.28),(.0+sh*.6,2.12,.6),44,-.04+.03*t+sh*.15,focus=(0,2,1.3),f=6),lambda:LK((-.34+v*.20+sh*.5,1.85+sh,7.2-v*.32),(.0+sh*.6,1.95,.6),44,.04-.03*v,focus=(0,1.8,1),f=6))
    return f
# 20 --- the hill opens its eyes
@shot(3.2)
def giant():
    S=plaza();L=LR(rev=0,warm=420);g=Giant();n,P=ren6();N=retag(n,['300']);G8=Num(['888'],2.1);K=LT_(2600,(-7,10,3.5),(0,5,-8),(.80,.86,1),3.5);RM=LT_(1500,(6,9,-15),(0,6,-8),(1,.72,.40),3);C1=Chain(16,.30);C2=Chain(16,.30);DS=DUST(80,8,(0xd8d0f0,0xffe2b0,0xffffff),.16,9);I=[inst(S['L'][(i*5)%len(S['L'])],s=1.25) for i in range(14)];E=LT_(0,(0,9,-5.5),(0,2,2),(1,.80,.42),1)
    def f(t,u):
        A=t<1.70;v=max(0,t-1.70);S['tick'](t);S['gate'].op(.34);P.sway(t,.05,7);r=ss(.10,1.55,t);sh=.05*sin(t*47)*(r*(1-r)*4);ey=ss(.18,.34,v);N_=0;use(n,0,0,0,PI);tags(1,n)
        g.set(0,-6.4*(1-r),-8.6,0,lean=.30*(1-r),hd=(.34*(1-r)+.18*ss(.5,1.1,v)-.06,.0,.05*sin(t*1.5)),eye=.02 if t<1.88 else ey*(1-.9*bump(.62,.76,v)),ly=-.6*ss(.5,1.0,v),brow=.35,smile=-.2,roll=sh*.3);yg=-6.4*(1-r);g.arm('L',(4.6,yg*1.0+1.3,-4.9),0);g.arm('R',(-4.6,yg*1.0+1.3,-4.9),0)
        for i,o in enumerate(I):a=i*2*PI/14;q=max(0,t-.15-.05*(i%5));x=3.9*math.cos(a);z=-8.6+2.6*math.sin(a);y0=1.9+.9*((i*3)%4);pos(o,x*(1+.35*min(q,1.1)),max(-.05,y0*ss(0,.5,t+.3)+1.2*q-3.2*q*q),z+1.6*min(q,1.1));rot(o,2.2*min(q,1.1)*(-1)**i,i,1.6*min(q,1.1))
        if A:pose(n,torso=(-.05,0,sh),head=(-.10-.22*r,0,0));fst(n,-1.15,4.2+.35*ss(.5,1.2,t),PI,lead=.2);both(n,.68,.45,.35);mlook(n);DS.tick(t*1.3,0,-.1,-6.0,1.6);G8.off()
        else:use(n,0,-60,0,0);pos(n['root'],0,-60,0);tags(0,n);DS.tick(t*1.3,0,3.0,-5.0,1.4);k=ss(.42,.60,v);G8.at(0,0,13.15,-7.2,k*(1+.5*math.exp(-8*max(0,v-.45)))) if k>.02 else G8.off()
        K.data.energy=2600;E.data.energy=900*ey*(not A)
        cam(t,1.70,lambda:LK((.55-t*.22+sh,1.55+.15*t,12.4-t*.35),(.05+sh,3.9+.5*r,-4),53,-.04+.03*t,focus=(0,3,0),f=14),lambda:LK((1.5-v*.5,6.4+.2*v,4.2-v*.5),(.05,9.75,-7.6),52,.05-.05*v,focus=(0,10,-6.5),f=12))
    def tk(t):
        bpy.context.view_layer.update()
        for k,C_,x in(('L',C1,9.5),('R',C2,-9.5)):p=g.A[k]['cuff'];C_.set((p.x,p.z,-p.y),(x,.5,-11),.8,0,t)
    LATE.append(tk);return f
# 21 --- after you
@shot(2.6)
def hide_():
    S=plaza();L=LR(rev=0,warm=420);g=Giant();n,P=ren6();N=retag(n,['300']);G8=Num(['888'],2.1);K=LT_(2400,(-7,10,3.5),(0,5,-8),(.80,.86,1),3.5);RM=LT_(1500,(6,9,-15),(0,6,-8),(1,.72,.40),3);I=[Imp() for _ in range(3)];C1=Chain(16,.30);C2=Chain(16,.30);DS=DUST(20,1.2,(0xd8d0f0,0xffffff),.06,2)
    def f(t,u):
        A=t<1.25;v=max(0,t-1.25);S['tick'](t);S['gate'].op(.32);P.sway(t,.07,11);use(n,0,0,0,0);tags(1,n);mo=1.45*mv(132,t,.62);p_=.5+.5*sin(t*15)
        if A:
            g.set(0,0,-8.6,0,lean=.10,hd=(.22,0,0),eye=1,ly=-.8,brow=.35,smile=-.2);g.arm('L',(4.6,1.3,-4.9),0);g.arm('R',(-4.6,1.3,-4.9),0);G8.at(0,0,13.6,-7.6,1)
            z=5.6-1.1*t-.10*p_;use(n,0,0,0,PI);pose(n,torso=(-.26,0,.04*sin(t*15)),head=(.05,.10*sin(t*9),0));fst(n,-.80,z-.55,PI,lead=.18);both(n,.95,.75+.15*sin(t*15),.10,(1,-.1,-.3));mlook(n)
            for j,(i,x,dz) in enumerate(zip(I,(-.46,.48,.0),(1.15,1.1,2.25))):i.set(x-.80,0,z+dz-.35,PI-(.1 if x<0 else -.1),.92,1,.38+.06*p_,0,hd=(-.25,0,0),open=.3,eye=.3,brow=.7,arm=(1.75,1.75),az=(-.1,-.1),leg=(.7*sin(t*15+j),-.7*sin(t*15+j)),t=t)
            DS.tick(t*2,-.80,.02,z-.4,1)
        else:
            g.set(0,-60,0);g.arm('L',(4.6,-60,-4.9),0);g.arm('R',(-4.6,-60,-4.9),0);G8.off();z=.4+1.0*v+.09*p_;pose(n,torso=(-.24,0,.05*sin(t*15)),head=(.10,.34*sin(v*4.5)+.1,.05*sin(t*15)));fst(n,0,z+.55,0,lead=.18);hand(n,'L',lambda:T_(n,.98,.95+.20*sin(t*17),.15)(),(1,-.1,-.3));hand(n,'R',lambda:T_(n,-.98,.95-.20*sin(t*17),.15)(),(1,-.1,-.3));mlook(n,eye=1.35,brow=-.5,browY=1.1,smile=-.1,mouth=max(mo,.15),lx=.6*sin(v*4.5))
            for j,(i,x,dz) in enumerate(zip(I,(-.92,.94,.30),(-.55,-.60,-1.55))):i.set(x,.02+.95*(j==2),z+dz,.15*(1 if x<0 else -1),.92,1,.20,0,hd=(-.15,0,.20*(1 if x<0 else -1)),open=.4,eye=1.3,brow=-.7,arm=(1.75,1.75),az=(-.45,-.45),leg=(.7*sin(t*15+j),-.7*sin(t*15+j)),lx=.3*sin(t*7+j),t=t)
            DS.tick(t*2,0,.02,z+.9,1)
        cam(t,1.25,lambda:LK((.75-t*.25,1.75,12.8-t*.45),(.04,4.1,-3),53,-.03+.03*t,focus=(0,2.4,0),f=14),lambda:LK((.34-v*.18,1.80,7.6-v*.05),(.0,2.02,.8),44,.05-.05*v,focus=(0,2,1),f=5.5))
    def tk(t):
        bpy.context.view_layer.update()
        for k,C_,x in(('L',C1,9.5),('R',C2,-9.5)):p=g.A[k]['cuff'];C_.set((p.x,p.z,-p.y),(x,.5 if t<1.25 else -60,-11),.8,0,t)
    LATE.append(tk);return f
