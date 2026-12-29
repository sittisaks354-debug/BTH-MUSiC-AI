"""stair14.py : B1..B7, the man who cannot say no"""
from act14 import *
def pile(S,k):
    """what the neighbours have already put on him: list of (object, height above the first box, sway share)"""
    L=[]
    if k>=1:L.append((plant(.75,0xb5562c,5,18,'plantM'),.72,.5,(.10,.02,0),20))
    return L
def B1(S):
    """customer leans over the banister and roars; Nathi looks up from under his box, flinches, takes a step back"""
    st=stairwell(S,door=0,floor='');n=nathi();c=customer();b=cardbox((.86,.78,.70));N=Actor(n,(-.62,-.5,0),40);C=Actor(c,(1.36,2.42,1.65),-28)
    N.step('R',.80,1.05,(-.82,-.38,0),38,.14).step('L',1.08,1.32,(-.82,-.38,0),38,.12);N.step('L',2.30,2.52,(-.68,-.46,0),46,.10)
    def f(t):
        o,w=talk('02',.26,t);r=ss(.05,.28,t);p=[pulse(t,x,5) for x in(.34,1.02,1.62)];P=sum(p)
        C.go(t,sit=.02+.05*P,lean=(0,-.42*r),hips=(22*r,0,0),spine=(12*r+3*P,0,4*nz(t,1)),chest=(8*r+5*P,3*nz(t,2,1.4),-4+5*nz(t,3)),head=(-8-6*P+3*nz(t,4,2),4*nz(t,5),12+3*nz(t,6)),
          hands=lambda G:((1.92,1.74,3.10),(np.float64([.40-.02*r,1.62-.52*r,3.70-1.05*r])+np.float64([-.05*p[1],-.10*P,.50*pulse(t,.98,7)+.55*pulse(t,1.58,7)-.30*pulse(t,1.16,7)-.32*pulse(t,1.76,7)+.09*math.sin(t*15)*(o>.12)]) if t<9 else 0)),sw=(18,-20),wr=((40,0,0),(10,0,0)),
          face=dict(mouth=(1.05+.35*w*(o>0),min(1.25,o*1.35),-.85),brow=(-17,-17),browy=-.55,look=(-.75,-.75),blink=bl(t,2.72),wide=.35,squint=.12))
        q=ss(.30,.55,t);fl=pulse(t,.36,4)+.8*pulse(t,1.05,4)+.8*pulse(t,1.66,4);d=ss(2.1,2.6,t)
        N.go(t,sit=.03+.07*fl,lean=(.01*nz(t),.02),spine=(4-7*fl,0,3*nz(t,9)),chest=(-5*fl,2*nz(t,3),-3),head=(-24*q-6*fl+14*d,-3+2*nz(t,7),12*q-6*d),hands=onbody(N,b,(.86,.78,.70),t,(0,-.88,-.54-.05*fl),(-4-6*fl,2.5*nz(t,5),0)),sw=(0,0),
          face=dict(mouth=(.62+.3*fl,.10+.30*fl,-.55),brow=(12,12),browy=.55+.3*fl-.4*d,look=(.55*q,.95*q-1.1*d),blink=bl(t,.33,1.04,2.2),wide=.2+.6*fl,squint=0))
    S.cam((-.55,-10.8,1.95),(.06,.2,2.46),58,0);return f
def B2(S):
    """he hides it behind a smile and says yes, one deep nod with the whole back"""
    st=stairwell(S,door=0,floor='');n=nathi();b=cardbox((.86,.78,.70));N=Actor(n,(-.05,-.5,0),30)
    def f(t):
        o,w=talk('03',.28,t);g=ss(.02,.22,t);nod=key(t,(.26,0),(.44,1),(.62,.1),(.78,.55),(.98,0));N.go(t,sit=.02+.07*nod,spine=(3+9*nod,0,0),chest=(6*nod,-2+2*nz(t),2),head=(-10+20*nod-4*g,5-7*g,-8+3*nz(t,4)),hands=onbody(N,b,(.86,.78,.70),t,(0,-.88,-.54+.03*nod),(2*nod,2*nz(t,5),0)),
          face=dict(mouth=(1.0+.3*g,o*.95+.0*g,.95*g),brow=(9,9),browy=.35+.3*nod,look=(.35-.5*g,.55*(1-g)),blink=max(bl(t,.40,.62),0),squint=.35*g,wide=0))
    S.cam((.25,-6.9,2.55),(.02,-.5,2.16),76,0);return f
def B3(S):
    """grandpa plants a flower pot on top; the box drops under the weight and Nathi's knees give"""
    st=stairwell(S,door=0,floor='3');n=nathi();c=grandpa();b=cardbox((.86,.78,.70));p=plant(.52,0xb5562c,5,14,'plantM');N=Actor(n,(-.66,-.35,0),50);C=Actor(c,(1.50,-.42,0),-58);C.step('L',.0,.22,(1.38,-.48,0),-60,.16)
    def f(t):
        h=t-.38;d=pulse(t,.38,5);u=ss(-.05,.36,t);o=.30*(math.sin(t*22)*.5+.5)*(t>.45)
        N.go(t,sit=.03+.20*d,lean=(0,.03),spine=(5+5*d,0,-2),chest=(2+4*d,5*hit(t,.38),0),head=(-4+9*d,-4,-14-10*ss(.5,.8,t)),hands=onbody(N,b,(.86,.78,.70),t,(0,-.88,-.62-.14*d),(5*d,6*hit(t,.38,1,3),0)),face=dict(mouth=(.75,.12+.75*pulse(t,.36,3.5),-.2),brow=(14,14),browy=.9,look=(.75-.4*ss(.5,.75,t),-.55*u),blink=bl(t,.40),wide=.75*(t>.34),squint=0))
        T=N.box@E4((0,0,0),(.0,0,.70));pp=T[:3,3]+np.float64([.34,.0,.66])*(1-u)*[1,1,1];p.pos(pp,(0,8*(1-u)+4*hit(t,.38,1,3),40),.80);q=ss(.52,.85,t)
        H=lambda s:pp+np.float64([.36+.30*q,s*(.24+.10*q),.12-.22*q])
        C.go(t,sit=.03+.05*u,lean=(0,-.06*u),spine=(10*u-8*q,0,0),chest=(5*u-3*q,0,3*nz(t,2,2)),head=(4-6*q,5*math.sin(t*9),0),hands=(H(-1),H(1)),sw=(-15,15),face=dict(mouth=(1.25,o,1.),brow=(9,9),browy=.6,look=(-.45,-.1),blink=.0 if t<.5 else .86*ss(.5,.62,t),squint=.5,wide=0))
    S.cam((.30,-10.4,2.10),(.38,0,2.0),62,0);return f
def B4(S):
    """a little girl jumps as high as she can and drops her bear on top"""
    st=stairwell(S,door=0,floor='5');n=nathi();c=girl();b=cardbox((.86,.78,.70));b2=cardbox((.74,.66,.40),0xc08d56,'b2');p=plant(.45,0xb5562c,5,14,'plantM');br=bear();N=Actor(n,(.74,-.25,0),-56);C=Actor(c,(-1.45,-.70,0),58)
    def f(t):
        j=t/.62;z=1.05*max(0,4*j*(1-j)) if t<.62 else 0;ln=pulse(t,.62,8);d=pulse(t,.42,5);u=ss(.0,.36,t);w=hit(t,.42,1,2.6,3.5)
        N.go(t,sit=.05+.16*d,lean=(.03*w,.02),spine=(4+8*d,3*w,2),chest=(6*d,4*w,0),head=(2+4*d,-3*w,14+14*ss(.5,.8,t)),hands=onbody(N,b,(.86,.78,.70),t,(0,-.88,-.72-.12*d),(4*d,5*w,0)),face=dict(mouth=(1.05,.42+.4*d,-.75),brow=(15,15),browy=.75,look=(-.7,-.35+.8*(t>.45)),blink=bl(t,.44),wide=.7,squint=0))
        B=N.box@E4((0,3*w,8),(.02,0,.70));b2.at(B);P_=B@E4((0,2*w,0),(-.22,.02,.40));P_[:3,:3]*=.74;p.at(P_);T=(B@np.array([.12,-.20,.40,1]))[:3]
        x=-1.45+.34*ss(0,.4,t)-.10*ss(.45,.7,t);C.plan={'L':[],'R':[]};C.at=np.float64([x,-.70,0]);tuck=.30*max(0,math.sin(min(j,1)*math.pi))
        q=ss(.40,.55,t);bp=(np.float64([x+.62,-.66,.55+1.75*ss(-.06,.34,t)])*(1-ss(.24,.42,t))+T*ss(.24,.42,t));br.pos(bp,(-10*(1-q),14*(1-q)+6*w,-14+6*q),.76)
        feet=[C.spot(s)+np.float64([0,.10*tuck,z+tuck*(.55 if s=='L' else .25)]) for s in'LR'];C.foot=lambda sd,t,F=feet:(F['LR'.index(sd)],58,-34*tuck)
        hp=lambda s:bp+np.float64([-.16,s*.27,.30]) if t<.44 else np.float64([x+.30,-.72+s*.74,z+1.62-.35*ss(.5,.75,t)])
        C.go(t,at=(x,-.70,z),yaw=58,sit=.02+.22*ln+.10*(t<.05),spine=(-8*(1-q)+10*ln,0,0),head=(-20+12*q,4*nz(t,3),0),hands=(hp(-1),hp(1)),sw=(-10,10),face=dict(mouth=(1.25,.65,1.),brow=(10,10),browy=1.,look=(.4,.6),blink=.88*ss(.62,.74,t),wide=.4))
    S.cam((-.34,-10.6,2.25),(-.30,0,2.14),58,0);return f
def tower(S):
    """five floors of kindness"""
    return [(cardbox((.86,.78,.70)),(0,0,0),0),(cardbox((.74,.66,.52),0xc08d56,'b2'),(.02,0,.70),6),(cardbox((.80,.70,.30),0xb07c44,'b3'),(-.03,0,1.22),-6)]
def stack(L,base,w,lag=1.6):
    m=base
    for i,(o,l,r) in enumerate(L):
        if i:pl=L[i-1][1];m=m@E4((0,w*lag,(r-L[i-1][2])),(l[0]-pl[0],0,l[2]-pl[2]))
        o.at(m)
    return m
def B5(S):
    """auntie comes out of her door, chatting, swings two bin bags over to him; he takes them because he cannot say no"""
    st=stairwell(S,door=1,floor='8');n=nathi();c=auntie();b=cardbox((.86,.78,.70));p=plant(.42,0xb5562c,5,14,'plantM');br=bear();g=[bag(),bag()];N=Actor(n,(-.02,-.45,0),-54);C=Actor(c,(-2.45,2.7,0),8)
    P=[(-2.35,1.55,0),(-2.10,.75,0),(-1.92,.10,0)];T=0
    for i,(q,sd) in enumerate(((P[0],'L'),(P[1],'R'),(P[2],'L'),(P[2],'R'))):C.step(sd,.02+.26*i,.28+.26*i,q,(12,26,40,42)[i],.20)
    N.step('R',1.72,1.95,(.10,-.36,0),-50,.12)
    def f(t):
        o,w=talk('04',.10,t);op=ss(-.35,.30,t);st['door'].pos((-3.35,1.98,0),(0,0,78*op+4*hit(t,.3,1,3)));L=ss(1.15,1.62,t);k=pulse(t,1.62,4);sw=nz(t,2,1.5)
        N.go(t,sit=.04+.10*k,lean=(-.03*L,.02),spine=(3+6*k,6*k,0),chest=(3*k,5*k,-4*L),head=(-2+6*k-3*ss(2.2,2.6,t),3*nz(t,2),10+10*ss(2.2,2.6,t)),hands=lambda G:((lambda h:(h[0],h[1] if L<.55 else h[1]*(1-ss(.55,.85,L))+(C.bagp+np.float64([.10,-.10,.12]))*ss(.55,.85,L)))(onbody(N,b,(.86,.78,.70),t,(.06*L,-.88,-.70),(3*k,-4*L+4*hit(t,1.62,1,2.6),0))(G))),
          face=dict(mouth=(.62+.35*ss(1.7,2.,t),.30*pulse(t,.35,2.5)+.35*k,-.35+.7*ss(2.0,2.5,t)),brow=(13,13),browy=.75-.3*ss(2,2.5,t),look=(-.65,-.05-.75*L*(1-ss(2.1,2.4,t))),blink=bl(t,.55,1.66,2.35),wide=.55*(t<1.9),squint=.25*ss(2.1,2.5,t)))
        m=N.box;P_=m@E4((0,3*hit(t,1.62,1,2.6),0),(-.20,-.12,.70));P_[:3,:3]*=.75;p.at(P_);Q_=m@E4((0,4*hit(t,1.62,1,2.4),30),(.14,-.20,.70));Q_[:3,:3]*=.76;br.at(Q_)
        z=.92+.08*abs(math.sin(t*8.5))*(t<1.05)+.12*L;x=key(t,(0,(-2.35,1.3)),(1.0,(-1.72,-.40)),(1.62,(-1.22,-.80)));bp=np.float64([x[0],x[1],z+.12]);C.bagp=bp
        for i,q in enumerate(g):q.pos(bp+np.float64([.10*(i*2-1),.16*(i*2-1),0]),(7*nz(t,i,2.2),9*nz(t,i+2,2.)+10*hit(t,1.62,1,2.4),30*i))
        C.go(t,sit=.03,lean=(0,-.05*L),spine=(4+8*L,2*nz(t,1),0),chest=(2+3*math.sin(t*9)*(o>.1),3*nz(t,2,1.6),0),head=(-7+4*math.sin(t*10)*(o>.1),7*nz(t,3,1.3),6),hands=(bp+np.float64([.02,.30,.20]),bp+np.float64([-.26,-.14,.20])),sw=(-12,12),
          face=dict(mouth=(1.05+.25*w,min(1.,o*1.05),.9),brow=(8,8),browy=.45+.35*(o>.2),look=(.55,.1),blink=max(bl(t,.7,1.3,1.9),.85*ss(2.35,2.5,t)),squint=.35,wide=0))
    S.cam((-.92,-10.6,2.1),(-.95,0,2.08),59,0);return f
def B6(S):
    """he is almost hidden behind the tower; it sways, he chases it with his feet, tired yes"""
    st=stairwell(S,door=0,floor='8');n=nathi();L=tower(S);p=plant(.45,0xb5562c,5,14,'plantM');br=bear();g=bag();N=Actor(n,(-.42,-.3,0),58)
    seq=[('R',.08,.34,(-.64,-.30,0)),('L',.38,.62,(-.64,-.30,0)),('L',.88,1.12,(-.28,-.38,0)),('R',1.16,1.40,(-.28,-.38,0))];[N.step(a,b_,c_,d,58,.16) for a,b_,c_,d in seq]
    def f(t):
        o,w=talk('05',.38,t);s=7*math.sin(t*3.9-.4);d=pulse(t,1.05,5);N.go(t,sit=.07+.05*abs(math.sin(t*7.8))+.10*d,lean=(-.004*s,.05),hips=(0,.3*s,0),spine=(-6,-.5*s,0),chest=(-4,-.7*s,0),head=(3+4*d,9-.4*s,-34+3*nz(t,3)),hands=onbody(N,L[0][0],(.86,.78,.70),t,(.02,-.92,-.84),(-3,.9*s,0)),
          face=dict(mouth=(1.0+.2*w,min(.9,o*1.1),-.45+.6*ss(1.0,1.5,t)),brow=(16,16),browy=.7,look=(.55-.6*ss(.9,1.1,t),.55*(t<.9)),blink=max(bl(t,.30,1.06),.14),squint=.30,wide=0))
        m=stack(L,N.box,.55*s,1.);P_=m@E4((0,.5*s,0),(.27,-.15,.30));P_[:3,:3]*=.58;p.at(P_);Q_=N.G['head']@E4((-4+3*nz(t,8,2),.6*s,6),(.06,-.02,1.10));Q_[:3,:3]*=.95;br.at(Q_);h=N.G['wrR']@np.array([-.04,-.10,-.44,1]);g.pos(h[:3],(8*nz(t,2,2),1.6*s,20))
    S.cam((.06,-10.4,2.2),(.10,0,2.32),57,0);return f
def B7(S):
    """he sits on the first step, the light of the phone on his face; one star. he shrinks"""
    st=stairwell(S,door=0,floor='');n=nathi();ph=phone();b=cardbox((.78,.70,.60));b.pos((1.05,-.1,0),(0,0,14));s2=Obj('seat');s2.box((3.4,.9,.62),(0,.42,.31),img('ter2','terrazzo13',.36,axis='b',rr=(.25,.6),val=.80),.02);s2.box((3.42,.05,.05),(0,-.035,.60),mat('nose',0xe0b23a,.5),.01);s2.done();N=Actor(n,(-.02,-.46,0),26);N.off={'L':(.27,-.22,0),'R':(-.27,-.12,0)};L_=S.point((.1,-1.2,2.0),45,(.55,.8,1.),.15)
    def f(t):
        h=ss(.50,.66,t);sl=ss(1.15,1.8,t);d=pulse(t,.62,4);N.go(t,at=(-.02,.06,-.27),yaw=26,sit=.0,lean=(0,.05),hips=(-6,0,0),spine=(8+4*sl-8*d,0,0),chest=(6+4*sl-6*d,2*nz(t),0),head=(6+6*sl-14*d,4*nz(t,2)*.6,4),
          hands=lambda G:tuple((G['chest']@np.array([q*.25+.02,-.58,-.20-.05*sl,1]))[:3] for q in(1,-1)),sw=(-14,14),wr=((-18,0,0),(-18,0,0)),face=dict(mouth=(.70+.35*d,.08+.80*d+.10*(t>.6)*(1-sl),-.35-.55*sl),brow=(6+10*h,6+10*h),browy=.25+.85*h-.6*sl,look=(-.05,-.85+.25*d),blink=max(bl(t,.30,1.30),.32*sl),wide=.9*h*(1-sl),squint=.25*sl))
        G=N.G;m=G['chest']@E4((34,0,180),(.02,-.80,-.02-.05*sl));m[:3,:3]*=.9;ph.at(m);q=(m@np.array([0,-.12,.1,1]))[:3];L_.location=Vector(q)+Vector((0,-.02,.1))
    S.cam((2.0,-6.9,2.0),(.10,0,1.62),66,0);return f
CUT=dict(B1=96,B2=39,B3=32,B4=32,B5=87,B6=57,B7=72)
