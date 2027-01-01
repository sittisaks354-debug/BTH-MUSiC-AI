"""EP.7 the fist: chains on his wrists, a blow as heavy as a mountain, and a number the system cannot write."""
from s7b import *
from world5 import _rm
def chains(g,C1,C2,q=0,t=0,sh=0,x=9.5,z=-11,y=.5,sag=.8):
    bpy.context.view_layer.update()
    for k,C_,s_ in(('L',C1,1),('R',C2,-1)):p=g.A[k]['cuff'];C_.set((p.x,p.z,-p.y),(s_*x,y,z),sag,q,t,sh)
def glights(k=1,rev=0):
    """key and warm rim for somebody as big as a hill"""
    return LT_(2400*k,(-7,10,3.5),(0,5,-8),(.80,.86,1),3.5),LT_(1500*k,(6,9,-15),(0,6,-8),(1,.72,.40),3)
def underfist(n,t,kb=.30,tr=1,sp=.62,x=0,z=.3):
    """bent under it, both hands up, the way he carries everything"""
    use(n,0,0,0,PI);q=.012*sin(t*47)*tr;kneel(n,x,z,PI,kb) if kb>.02 else fst(n,x,z,PI,lead=.22);pose(n,torso=(.20*min(1,kb*2.5),0,q),head=(-.06,.03*sin(t*3),q*1.5));both(n,sp,1.52,.16+.02*sin(t*39)*tr,(1,.15,-.35))
# 22 --- somebody chained him
@shot(3.0)
def wrist():
    S=plaza(back=1);L=LR(tz=.3);g=Giant();K=glights();n,P=ren6();N=retag(n,['300']);C1=Chain(13,.34);C2=Chain(13,.34);C3=Chain(7,.30);FR=empty();prism(8,.62,.56,0,.14,g.ir,3.55,-1.25,FR,.03);KW=LT_(900,(1.5,7.5,2.5),(4.0,2.4,-3.8),(.86,.90,1),1.6);DS=DUST(20,1.5,(0xd8d0f0,0xffffff),.06,3)
    def f(t,u):
        A=t<1.25;v=max(0,t-1.25);L.on(A);S['tick'](t);S['gate'].op(.31);P.sway(t,.03,4);use(n,0,0,0,PI);tags(not A,n);mo=1.3*mv(133,t,.56);f.A=A
        pl=bump(.25,.95,t);jk=.05*sin(t*55)*ss(.5,.56,t)*(1-ss(.70,.9,t));f.j=ss(.45,.55,t)*(1-ss(.8,1.0,t))
        if A:g.set(0,0,-8.6,-.05,lean=.16,hd=(.30,.38,.04),eye=.85,lx=.5,ly=-.9,brow=-.35,smile=-.5);g.arm('L',(1.35+jk-.25*pl,2.35+.75*pl,-3.3),0,pole=(1,-.5,.9),to=(-2.2,2.1+1.0*pl,-2.9),hs=1.1);g.arm('R',(-4.6,1.3,-4.9),0);DS.tick(t,2.2,1.0,-2.6,1);pos(n['root'],0,-60,0)
        else:
            g.set(0,-60,0);g.arm('L',(4,-60,-4),0);g.arm('R',(-4,-60,-4),0);so=ss(.1,.6,v);pose(n,torso=(.03,0,0),head=(-.14+.05*so,.06*sin(t*1.5),.07*so));fst(n,0,.3,PI,lead=.14);both(n,.58,.16,.34);mlook(n,eye=1.15-.10*so-.9*bump(1.35,1.48,v),brow=-.55*so,browY=.9+.15*so,smile=-.25*so,mouth=max(mo,.04),ly=.35,wet=.6*so);DS.tick(0,0,-60,0,1)
        for o in K:o.data.energy=(2400 if o is K[0] else 1500)*A
        KW.data.energy=900*A
        cam(t,1.25,lambda:LK((1.2+t*.25,3.3,5.6-t*.30),(2.35,2.55+.25*pl,-3.4),47,.03-.03*t,focus=(2.4,2.6,-2.6),f=7),lambda:LK((.36-v*.15,2.0,-5.6+v*.30),(.02,2.18,.2),40,-.03+.02*v,focus=(0,2.1,.1),f=4.5))
    def tk(t):
        if f.A:chains(g,C1,C2,0,t,f.j*2,x=8.2,z=-9.5,sag=.9*(1-.9*f.j));C1.set((0,-60,0),(3,-60,0),.1);p=g.A['L']['cuff'];C3.set((p.x,p.z-.35,-p.y),(3.55,.12,-1.25),.22*(1-.85*f.j),0,t,f.j*2);pos(FR,0,0,0)
        else:[C_.set((0,-60,0),(3,-60,0),.1) for C_ in(C1,C2,C3)];pos(FR,0,-60,0)
    LATE.append(tk);return f
# 23 --- the fist goes up
@shot(2.6)
def fist():
    S=plaza();L=LR(rev=0,warm=420,tz=.3);g=Giant();K=glights();n,P=ren6();N=retag(n,['300']);C1=Chain(16,.30);C2=Chain(16,.30);I=[Imp() for _ in range(3)];DS=DUST(40,5,(0xd8d0f0,0xffffff),.10,8);SH=tb(3.6,.02,3.6,_rm('shd7',0x1a1440,1,alpha=.55),0,.004,.3,.0)
    def f(t,u):
        r=ss(.15,1.7,t);S['tick'](t);S['gate'].op(.305);P.sway(t,.04,6);use(n,0,0,0,PI);tags(1,n);g.set(0,0,-8.6,0,lean=.14-.22*r,twist=-.20*r,hd=(.30-.05*r,.12*r,0),eye=.8,ly=-.9,brow=-.25,smile=-.45);sh=.03*sin(t*31)*r;g.arm('R',(-4.6+3.6*r,1.3+10.2*r+sh,-4.9+2.6*r),0,pole=(-1,.2,-.1),to=(-4.9+4.9*r,-.4+2.0*r,-3.4+3.6*r));g.arm('L',(4.6,1.3,-4.9),0)
        pose(n,torso=(-.05,0,0),head=(-.10-.34*r,-.12*r,0));fst(n,0,.3+.30*ss(.7,1.2,t),PI,lead=.2);both(n,.62,.30+.15*r,.30);mlook(n)
        for j,(i,x) in enumerate(zip(I,(-.9,.85,.1))):q=max(0,t-.75-.12*j);i.set(x+(x*1.1+.1)*q,.25*abs(sin(t*15+j))*(q>0),1.6+.5*(j==2)+6.0*q,PI if q<=0 else .25*x,.92,1,.10,0,hd=(-.2,0,0),open=.6,eye=1.5,brow=-.9,arm=(2.6*(q>0)+.6,2.6*(q>0)+.6),az=(.3,.3),leg=(.9*sin(t*22)*(q>0),-.9*sin(t*22)*(q>0)),ear=.6,t=t)
        SH.scale=(.15+.95*r,.15+.95*r,1);K[0].data.energy=2400;DS.tick(t,0,0,0,1);L.F[0][0].data.energy=L.F[0][1]*(1-.62*ss(.7,1.7,t))
        LK((1.55-.5*u,1.15-.15*u,9.6-.7*u),(-.25,4.3+1.0*ss(.3,1.8,t),-2.5),54,-.05+.07*u,focus=(0,3,0),f=13)
    LATE.append(lambda t:chains(g,C1,C2,0,t,ss(.3,.6,t)*(t<1.8)));return f
# 24 --- run, my child
@shot(3.0)
def warn():
    S=plaza(back=1);L=LR(tz=.3);n,P=ren6();N=retag(n,['300']);T=Tueng();T.sad=1;SH=LT_(0,(0,7,0),(0,2,.3),(.5,.45,1),1);SW=blocky.Cubes(14,.5,.8,(0xa8e0ff,0xe0f4ff),3,.05,3)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);L.on(0,.86);S['tick'](t);P.sway(t,.05,7);use(n,0,0,0,PI);tags(1,n);m1=mv(134,t,.62);a=.16*sin(t*21)
        if A:
            pose(n,torso=(-.05,-.10,0),head=(-.16,-.10+.20*sin(t*3),.04));fst(n,.70,.3,PI,lead=.15);both(n,.60,.20,.35);mlook(n,eye=1.25,brow=-.35,browY=1.0,smile=-.15,mouth=.08,lx=-.55,ly=.35);T.set(-.54+.16*sin(t*8),2.62+.10*abs(sin(t*9)),-.75,PI+.20*sin(t*8),1.10,m1,1.25,.7*sin(t*19),.14*sin(t*13),-.08,(1.5+.9*sin(t*19),1.5-.9*sin(t*19)),1+.08*sin(t*17));SW.tick(t*1.6,-.62,2.9,-.9,1)
        else:
            c=ss(.85,1.02,v);pose(n,torso=(.0,-.16*ss(0,.2,v),0),head=(.0,-.40*ss(0,.22,v),-.16*c));fst(n,.70,.3,PI,lead=.15);both(n,.60,.18,.35);mlook(n,eye=1.15+.15*c,brow=-.1-.3*c,browY=.9+.3*c,smile=-.05,mouth=.07,lx=-.75,ly=.10);T.set(-.50,2.42+.04*sin(t*4),-.45,PI+.35-.55*ss(.95,1.15,v),1.15,m1*(1-ss(1.2,1.3,v)),1.15-.25*ss(1.05,1.15,v),.15*sin(t*9)-.35*c,.05*sin(t*4)-.16*c,.10*c,(.7,.7),1-.07*c+.05*sin(t*9)*(m1>0));SW.tick(0,0,-60,0,1)
        cam(t,1.50,lambda:LK((-.14+t*.08,2.05,-6.3+t*.34),(-.03,2.34,.0),43,.04-.03*t,focus=(0,2.2,-.3),f=5),lambda:LK((.18-v*.10,2.15,-5.6+v*.28),(-.02,2.24,.0),41,-.03+.02*v,focus=(0,2.2,0),f=4.5))
    return f
# 25 --- i have carried heavy things all my life
@shot(4.2)
def arms():
    S=plaza(back=1);L=LR(tz=.3);n,P=ren6();N=retag(n,['300']);W1=LT_(0,(-.8,2.4,-5.0),(0,2.0,.3),(1,.74,.42),.8);DS=DUST(26,3,(0xffe2b0,0xffffff),.05,4);DK=LT_(0,(0,8,-2),(0,2,.3),(.6,.55,1),1)
    def f(t,u):
        A=t<2.10;v=max(0,t-2.10);L.on(0,.92);S['tick'](t);P.sway(t,.03,4);use(n,0,0,0,PI);tags(1,n);mo=1.35*mv(135,t,.58);DS.tick(t,0,.1,-.5,1);W1.data.energy=120+60*ss(1.8,3,t)
        if A:
            q=ss(.25,.55,t);h_=ss(.95,1.35,t);pose(n,torso=(.06*(1-h_)-.02,0,.02*sin(t*2)),head=(.14*(1-q)-.10*q,.05*sin(t*2),.05));fst(n,0,.3,PI,lead=.16);hand(n,'L',lambda:T_(n,.58,.12,.30)().lerp(T_(n,.36,1.18,.42)(),q).lerp(T_(n,.62,.34,.55)(),h_),(1,-.5,-.1));hand(n,'R',lambda:T_(n,-.58,.12,.30)().lerp(T_(n,-.36,1.18,.42)(),q).lerp(T_(n,-.62,.34,.55)(),h_),(1,-.5,-.1));mlook(n,eye=1.0-.35*bump(.1,.6,t),brow=-.05+.25*h_,browY=.5+.1*h_,smile=.10+.15*h_,mouth=max(mo,.03),ly=-.3*(1-q)+.30*h_)
        else:
            o_=ss(.20,.95,v);pose(n,torso=(-.10*o_,0,.01*sin(t*3)),head=(-.08-.04*o_,0,.04*(1-o_)));fst(n,0,.3-.22*ss(.15,.5,v),PI,lead=.20+.10*ss(.15,.5,v));both(n,lerp(.62,1.22,o_),lerp(.34,1.10,o_),lerp(.55,.30,o_),(1,-.1,-.4));mlook(n,eye=1.05-.9*bump(.55,.68,v)+.05*o_,brow=.30*o_,browY=.7,smile=.25+.42*o_,mouth=max(mo,.04),ly=.35,wet=.5)
        cam(t,2.10,lambda:LK((.34-t*.11,1.95,-6.1+t*.30),(.0,2.18,.2),42,.04-.025*t,focus=(0,2.1,.2),f=5),lambda:LK((-.50+v*.20,1.35,-7.0+v*.34),(.0,2.20,.2),46,-.05+.03*v,focus=(0,2.0,.2),f=6))
    return f
# 26 --- it comes down
@shot(2.2)
def hit():
    S=plaza();L=LR(rev=0,warm=420,tz=.3);g=Giant();K=glights();n,P=ren6();N=retag(n,['300']);C1=Chain(16,.30);C2=Chain(16,.30);CR=crater();R=Ring7(4,0xfff0d0,2.6,.03);R2=Ring7(3,0xffc060,2.4,.03);DS=DUST(120,9,(0xd8d0f0,0xffe2b0,0xffffff),.22,6);FL=LT_(0,(0,2.5,3.5),(0,2,-4),(1,.86,.6),2);HT=.72;FLY=[inst(S['L'][(i*5)%len(S['L'])],s=1.1) for i in range(12)];SL=[tb(.05,2.2,.05,_rm('spd7',0xe8e0ff,.3,emit=2.2),0,0,0,0) for _ in range(10)]
    def f(t,u):
        h_=ss(.38,HT,t)**2.2;q=max(0,t-HT);wd=ss(0,.36,t);S['tick'](t);S['gate'].op(.295);P.sway(t,.08,12);use(n,0,0,0,PI);tags(t<HT-.06,n);sh=shk(t,HT,.30,5);g.set(0,0,-8.6,0,lean=-.08-.10*wd+.62*h_,twist=-.20*(1-h_),hd=(.25+.05*h_,.12*(1-h_),0),eye=.55,ly=-.9,brow=-.45,smile=-.55);g.arm('R',(-1.0*(1-h_),lerp(11.5+.5*wd,5.55,h_),lerp(-2.3-.4*wd,.10,h_)),0,pole=(-1,.4,-.1),to=(0,lerp(1.6,-9,h_),lerp(.2,.45,h_)));g.arm('L',(4.6,1.3+.6*h_,-4.9),0)
        k=ss(.60,HT+.03,t);pose(n,torso=(-.08+.30*k,0,0),head=(-.20,0,0));kneel(n,0,.3,PI,.62*k) if k>.02 else fst(n,0,.3,PI,lead=.24);both(n,lerp(1.22,.62,k),lerp(1.10,1.52,k),lerp(.30,.16,k),(1,-.1,-.4));mlook(n)
        CR(0,.3,q if q>0 else 0);R.set(0,.35,.3,t,HT,.60,11,flat=1,gap=.09);R2.set(0,2.0,1.2,t,HT,.45,6,gap=.07);DS.tick(q*2.2,0,.0 if q>0 else -60,.6,1.5);FL.data.energy=3200*math.exp(-6*q)*(q>0)
        for i,o in enumerate(SL):on=.44<t<HT;pos(o,-1.9+.42*i+.2*sin(i*5),8.6-16*(t-.44)-1.1*(i%3),1.6-.3*(i%4)) if on else pos(o,0,-60,0)
        for i,o in enumerate(FLY):a=i*2*PI/12+.2;e=min(q,1.3);r=5.2+2.2*e;y=(5.0+.5*(i%3))*e-5.0*e*e;pos(o,r*math.cos(a),max(-.05,y),r*math.sin(a)*.8);rot(o,4*e*(-1)**i,i,3*e)
        LK((1.5-.35*u+sh*.7,1.25+sh,10.2+.9*ss(HT,1.6,t)),(-.10+sh*.8,lerp(5.2,3.2,ss(.3,HT,t)),-1.5),54,-.03+sh*.12,focus=(0,2.5,0),f=14)
    LATE.append(lambda t:chains(g,C1,C2,0,t,t<1.0));return f
# 27 --- and he is still standing
@shot(3.2)
def stand():
    S=plaza(back=1);L=LR(tz=.3);g=Giant(0);n,P=ren6();NB=Num(['300','500','800','999'],1.5);CR=crater();DS=DUST(90,4,(0xd8d0f0,0xffe2b0,0xffffff),.18,5);OR=LT_(0,(0,2.6,-3.4),(0,2.2,.3),(1,.60,.24),.7);SP=blocky.Cubes(40,1.6,2.0,(0xffc840,0xfff2c0),6,.06,4);FW=LT_(520,(-3,6,-6),(0,4.5,.2),(.86,.90,1),2)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);L.on(0,.95);S['tick'](t);P.sway(t,.04,9);tags(0,n);kb=.58-.30*ss(.5,1.3,t)+.10*(t>1.6)*bump(1.9,2.3,t);ps=.05*sin(t*6);sh=.02*sin(t*41);g.set(0,-60,0);fy=3.10-.50*kb;g.arm('R',(sh,fy+1.98+.02*sin(t*33),.25),0,sh=(-1.0,13,-4),to=(0,-9,.55));g.arm('L',(4,-60,0),0);underfist(n,t,kb,1.4)
        mlook(n,eye=(.10+1.05*ss(.70,.95,t)),brow=-.15+.55*ss(1.0,1.4,t),browY=.6,smile=-.25+.45*ss(1.7,2.3,t),mouth=.16+.05*sin(t*9),ly=.1,wet=.0);CR(0,.3,2.0);DS.tick(.4+t*.8,0,.0-.3*t,-.2,1.1);i=0 if t<1.95 else 1 if t<2.35 else 2 if t<2.75 else 3;lt=t-(0,1.95,2.35,2.75)[i];ap=ss(1.05,1.25,t);NB.at(i,0,fy+.34,-2.50,ap*(.40+.03*i)*(1+.55*math.exp(-9*lt)*(i>0)));OR.data.energy=20+70*i+170*math.exp(-7*lt)*(i>0);SP.tick(t*1.6,0,2.2 if i else -60,-.6,1)
        cam(t,1.60,lambda:LK((.50-t*.20,1.40,-8.0+t*.30),(.0,2.65,.2),47,.05-.04*t,focus=(0,2.0,.1),f=7),lambda:LK((-.34+v*.18,1.75,-6.7+v*.38),(.0,2.95,.1),44,-.04+.03*v+.01*math.exp(-9*lt)*sin(t*50),focus=(0,2.5,-.4),f=6))
    return f
# 28 --- the number breaks
@shot(2.8)
def crack():
    S=plaza(back=1);L=LR(tz=.3);g=Giant(0);n,P=ren6();NB=Num(['999','-0'],1.7);CR=crater();SH=Shards(60);FW=LT_(520,(-3,6,-6),(0,4.5,.2),(.86,.90,1),2);FL=LT_(0,(0,4.2,-3.4),(0,4,.2),(1,.86,.6),.7);R=Ring7(2,0xfff2c0,2.4,.025);KL=_rm('ck7',0x2a1408,.6);KR=empty();T0,T1=.95,1.95
    for P_ in([(-.95,.42),(-.62,.10),(-.70,-.08),(-.30,-.20),(-.42,-.46)],[(.18,.50),(.02,.22),(.20,.06),(.05,-.18),(.22,-.48)],[(.98,.30),(.66,.14),(.72,-.06),(.40,-.10),(.52,-.44)],[(-.62,.10),(-.30,.18),(.02,.22)],[(.20,.06),(.42,.10),(.66,.14)]):ttube([(x,y,.0) for x,y in P_],1,KL,KR,.013)
    def f(t,u):
        L.on(0,.95);S['tick'](t);P.sway(t,.04,9);tags(0,n);kb=.34;fy=3.10-.50*kb;g.set(0,-60,0);g.arm('R',(.02*sin(t*41),fy+1.98,.25),0,sh=(-1.0,13,-4),to=(0,-9,.55));g.arm('L',(4,-60,0),0);underfist(n,t,kb,1.2);CR(0,.3,2.0);k=ss(.10,.9,t);q=max(0,t-T0);bk=ss(T0+.45,T1,t);ny=fy+1.10;jt=.035*sin(t*57)*k*(t<T0)
        mlook(n,eye=1.15+.25*ss(T0,T0+.1,t)-.1*bk,brow=-.1,browY=.9+.3*ss(T0,T0+.1,t),smile=.05,mouth=.10+.22*bump(T0,T0+.9,t),ly=.85)
        if t<T0:NB.at(0,jt,ny+jt*.5,-2.50,.52*(1+.06*k),.05*sin(t*43)*k)
        elif t>T1-.06:lt=t-T1+.06;NB.at(1,0,ny,-2.50,.66*ss(0,.14,lt)*(1+.5*math.exp(-8*max(0,lt-.08))))
        else:NB.off()
        f.q=q;f.bk=bk;f.ny=ny;f.jt=jt;f.k=k;FL.data.energy=900*math.exp(-7*q)*(q>0)+500*math.exp(-7*max(0,t-T1))*(t>T1);R.set(0,ny,-2.4,t,T0,.45,2.4)
        LK((.28-.30*u,2.35+.25*u+shk(t,T0,.08),-6.4+.55*u),(.0,3.45,.0),42,.04-.05*u,focus=(0,3.6,-1.4),f=6)
    def tk(t):
        c=W(0,f.ny,-2.55);c_=rig.CAM.matrix_world.translation;SH.set(c,f.q if t<T1 else 0,f.bk);on=.12<t<T0;hide(KR,not on);KR.location=W(f.jt,f.ny+f.jt*.5-.02,-2.50-.125);KR.rotation_mode='XYZ';KR.rotation_euler=(0,.05*sin(t*43)*f.k,math.atan2(c_.x,-(c_.y-2.50)));KR.scale=(.60*(.96*ss(.1,.5,t)+.04),.7,.47*(.96*ss(.1,.5,t)+.04))
    LATE.append(tk);return f
# 29 --- delivery for you
@shot(3.0)
def open_():
    S=plaza(back=1);L=LR(tz=.3);g=Giant(0);n,P=ren6();FW=LT_(520,(-3,6,-6),(0,4.5,.2),(.86,.90,1),2);OR=LT_(0,(0,1.6,-2.6),(0,2.2,.3),(1,.55,.18),.5);B=LBox(40);CR=crater();SP=blocky.Cubes(40,1.2,2.4,(0xff9a2a,0xffe0a0,0xffffff),3,.045,6);R=Ring7(2,0xffb050,2.2,.02);GE=_rm('geye7',0xff8a1a,.3,emit=0);f_=[0]
    def f(t,u):
        A=t<1.15;v=max(0,t-1.15);L.on(0,.92);S['tick'](t);P.sway(t,.05,8);tags(not A,n);mo=1.35*mv(136,t,.60);ri=ss(1.15,1.9,t);kb=.34*(1-ri);fy=3.10-.50*kb+.55*ri;g.set(0,-60,0);g.arm('R',(.02*sin(t*41),fy+1.98,.25+.35*ri),0,sh=(-1.0,13,-4),to=(0,-9,.55));g.arm('L',(4,-60,0),0);CR(0,.3,2.0);o_=ss(.42,.62,t);OR.data.energy=50*o_+40*ss(1.5,2.3,t)
        if A:underfist(n,t,kb,.8);mlook(n,eye=.05+1.20*o_,brow=.15+.25*o_,browY=.6,smile=.10+.25*o_,mouth=.03,ly=-.1+.2*o_,wet=.3)
        else:
            use(n,0,0,0,PI);pose(n,torso=(.20*(1-ri)*.8-.04*ri,0,.008*sin(t*37)),head=(-.04,.0,.05*ri));kneel(n,0,.3,PI,kb) if kb>.02 else fst(n,0,.3,PI,lead=.24);both(n,lerp(.62,.64,ri),lerp(1.52,.40,ri),lerp(.16,.92,ri),(1,.15-.5*ri,-.35));mlook(n,eye=1.15,brow=.35,browY=.6,smile=.60,mouth=max(mo,.04),ly=.1)
        SP.tick(t*1.4,0,.9 if t>.45 else -60,-.4,1);R.set(0,2.35,-.5,t,.45,.5,1.4);f.s=ss(1.45,2.0,t)
        cam(t,1.15,lambda:LK((.12-t*.06,2.02,-3.55+t*.16),(.0,2.18,.0),33,.03-.02*t,focus=(0,2.15,-.2),f=3),lambda:LK((.34-v*.16,1.80,-6.3+v*.30),(.0,2.12,.2),43,-.03+.02*v,focus=(0,2.0,0),f=5))
    def tk(t):p=T_(n,0,.50,1.28)();B.set(p.x,p.z,-p.y,PI,.01+.95*f.s,0,t,0,.04*sin(t*9),0)
    LATE.append(tk);return f
# 30 --- all of it goes back, and the chains with it
@shot(3.0)
def ret():
    S=plaza();L=LR(rev=0,warm=420,tz=.3);g=Giant();K=glights();n,P=ren6();C1=Chain(18,.32);C2=Chain(18,.32);R=Ring7(4,0xffb050,2.6,.03);R2=Ring7(3,0xfff0d0,2.6,.03);B=LBox(90);OR=LT_(0,(0,2.4,-1.3),(0,5,-8),(1,.58,.22),1.2);HT=.42;BK=1.50;FL=[(inst(S['L'][(i*5)%len(S['L'])],s=.8+.3*(i%3)),i) for i in range(30)];BM=[tb(.5,9,.5,_rm('bm7',0xffb040,.3,emit=2.2,alpha=.5),0,0,0,0),tb(.22,9,.22,_rm('bm7b',0xfff4d8,.3,emit=4),0,0,0,0)];CF=[(tb(1.0,2.2,.62,g.ir,0,-60,0,.10),q) for q in(-1,1,-1,1)];DS=DUST(70,8,(0xffe2b0,0xffffff),.12,9);SPK=blocky.Cubes(50,.9,1.6,(0xfff0c0,0xffb050,0xffffff),8,.07,7)
    def f(t,u):
        A=t<BK;v=max(0,t-BK);q=max(0,t-HT);S['tick'](t,1.0);S['gate'].op(.29);P.sway(t,.10,12);use(n,0,0,0,PI);tags(1,n);up=1-math.exp(-5.5*q);sh=shk(t,HT,.16,5)+shk(t,BK+.42,.20,5);bq=max(0,v-.42);op=ss(HT-.10,HT+.04,t);f.bq=bq
        back_=up*(1-.55*ss(1.7,2.9,t));g.set(0,0,-8.6-.5*up,0,lean=.44-.95*back_,hd=(.30-.60*back_,0,.06*sin(t*5)),eye=.6+.75*ss(HT,HT+.15,t),ly=-.8+1.0*up,brow=-.3-.3*up,smile=-.2,cuffs=bq<=0);wf=.10*sin(t*9);g.arm('R',(lerp(0,-4.6,up),lerp(5.55,10.6,up)+wf,lerp(.1,-6.4,up)),lambda:0 if 0 else 1 if t>HT+.5 else 0,pole=(-1,-.3,.3),to=(lerp(0,-5.6,up),lerp(-9,14.5,up),lerp(.45,-5.4,up))) if 0 else g.arm('R',(lerp(0,-4.6,up),lerp(5.55,10.6,up)+wf,lerp(.1,-6.4,up)),1 if t>HT+.45 else 0,pole=(-1,-.3,.3),to=(lerp(0,-5.6,up),lerp(-9,14.5,up),lerp(.45,-5.4,up)));g.arm('L',(lerp(4.6,4.8,up),lerp(1.9,10.0,up)-wf,lerp(-4.9,-6.4,up)),1 if t>HT+.45 else 0,pole=(1,-.3,.3),to=(lerp(4.6,5.9,up),lerp(1.3,14.0,up),lerp(-2,-5.4,up)))
        pose(n,torso=(.04-.16*op,0,.01*sin(t*40)),head=(-.16-.14*op,0,0));fst(n,0,.3+.25*ss(HT,HT+.3,t),PI,lead=.30);both(n,.72+.30*op,.50+.25*op,.85-.30*op);mlook(n);OR.data.energy=2000*op*(1-.6*ss(1.0,1.5,t));bt=ss(HT-.02,HT+.10,t)*(1-ss(HT+.35,HT+.6,t))
        for o,w_ in zip(BM,(1,1)):pos(o,-1.2,5.6,-2.6) if bt>.02 else pos(o,0,-60,0);rot(o,-.55,0,.22);o.scale=(max(.02,bt),max(.02,bt),1)
        for o,i in FL:a=i*2.4;r=3.2+5.5*((i*7)%11)/11;e=ss(HT+.05,HT+1.1,t);y=(1.2+6.5*((i*5)%13)/13)*e+.15*sin(t*2+i);X=r*math.cos(a);X=X if abs(X)>3.1 or y<2.2 else (3.1+.3*(i%3))*(1 if X>=0 else -1)*e+X*(1-e);pos(o,X,y-.1,-3.5+r*.75*math.sin(a));rot(o,.5*e*sin(t*1.5+i),i+e*t,.5*e*math.cos(t*1.3+i))
        for (o,s_),j in zip(CF,range(4)):
            if bq<=0:pos(o,0,-60,0);continue
            p0=f.cp['L' if s_>0 else 'R'];e=min(bq,1.3);pos(o,p0[0]+(.6 if j<2 else -.6)*s_*(.4+1.6*e),max(.3,p0[1]+1.4*e-6.5*e*e),p0[2]+1.5*e);rot(o,3*e*(-1)**j,j,2.5*e*s_)
        SPK.tick(max(0,bq)*2.2,0,-60,0,1);R.set(0,1.7,.9,t,HT,.6,7,gap=.09);R2.set(0,7.5,-5.2,t,BK+.42,.55,9,gap=.08);DS.tick(t*1.4,0,0,-3,1.6);f.op=op;f.A=A
        cam(t,BK,lambda:LK((1.35-t*.25+sh*.6,1.35+sh,9.4+t*.15),(-.10+sh*.5,3.9+1.2*up,-2.5),54,-.04+.04*t,focus=(0,3,0),f=14),lambda:LK((-1.1+v*.45+sh*.5,2.2+sh,10.6-v*.35),(.0,7.0,-6.5),55,.05-.05*v,focus=(0,6,-5),f=16))
    f.cp={'L':(5,8,-7),'R':(-5,8,-7)}
    def tk(t):
        p=T_(n,0,.50,1.28)();s_=ss(1.15,1.5,t);B.set(p.x,p.z,-p.y,PI,.96*(1-s_)+.01,f.op,t,0,0,max(0,t-HT));chains(g,C1,C2,f.bq,t,(t>HT and f.bq<=0)*1.5,x=8.5,z=-8.5,sag=.35)
        if f.bq<=0:f.cp={k:(lambda c:(c.x,c.z,-c.y))(g.A[k]['cuff']) for k in('L','R')}
    LATE.append(tk);return f
