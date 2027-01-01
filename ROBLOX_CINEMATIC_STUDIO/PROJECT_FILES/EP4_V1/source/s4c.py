"""EP.4 last part: the old flask, the wish, through the arch, nine packs, the word nobody else can read, the hand."""
from world4 import *
import shots2 as S2,edl4 as edl,mouth
from shots4 import run,DUST,wob
from s4a import LK,mv,P2,kk,both,tags
from s4b import tear
LT_=lambda e,p,q,c=(1,.72,.36),s=.5:LAY(rl(p,q,e,c,s))
def puddles(n=9,seed=5,box=((-3.2,3.2),(3,9.5))):
    R=random.Random(seed);m=_rm('goo3',0xff6fa8,.07,emit=.25,alpha=.80);return[prism(16,R.uniform(.4,1.0),R.uniform(.3,.8),.02,.06,m,R.uniform(*box[0]),R.uniform(*box[1])) for _ in range(n)]
# 25 ---- somebody carried before him
@shot(4.0)
def flask_():
    S=forest();puddles();n=ren();P=Pack4(n);g=gork(shield=0);l=livia();A_=anvil();kk(400,-3.0,4.3,7.6,fill=120);F,Ck=flask(s=1.15);wl=LT_(40,(-1.1,1.6,9.4),(0,1.4,8.2));GS=[tball(.05+.05*(i%3),0,0,0,_rm('goo2',0xff6fa8,.07,emit=.15,alpha=.80),None,(1,.5,1)) for i in range(9)];TW=.95
    def f(t,u):
        S['tick'](t,4);A=t<2.1;v=max(0,t-2.1);P.sway(t,.03,4);w=ss(.50,TW+.15,t);wp=sin((t-.5)*13)*(.5<t<1.15);use(n,0,0,0,0)
        if A:
            pose(n,torso=(.20,0,0),head=(.22,.05*sin(t*3),.05*sin(t*2)));kneel(n,-.10,7.4,.0,1);hand(n,'L',lambda:FP(t)+V((.36,.0,-.06)),(1,-.6,-.2));hand(n,'R',lambda:(FP(t)+V((-.30+.24*wp*(t<1.15),-.20*(t<1.15),.05)) if .42<t<1.2 else FP(t)+V((-.36,0,-.06))),(1,-.6,-.2));mlook(n,eye=1.0+.35*ss(1.0,1.2,t),brow=-.3,browY=.4+.5*ss(1.0,1.2,t),smile=-.05,mouth=.18*ss(1.0,1.2,t),ly=-.75);use(g,0,0,0,0);pose(g);fst(g,40,0,0);use(l,0,0,0,0);pose(l);fst(l,44,0,0);tags(1,n);tags(0,g,l)
        else:
            pose(n,torso=(.02,0,0),head=(-.08,-.30+.10*sin(t*3),.05));fst(n,1.38,7.3,-.45);hand(n,'L',lambda:FP(t)+V((.34,.0,-.06)),(1,-.6,-.2));hand(n,'R',lambda:FP(t)+V((-.34,0,-.06)),(1,-.6,-.2));mlook(n,eye=1.2,brow=-.5,browY=.8,smile=-.2,mouth=.08,lx=-.6)
            use(g,0,0,0,.20);pose(g,torso=(.02,.03*sin(t*3),.02*sin(t*5)),head=(-.02,lerp(.25,-.36,ss(.0,.35,v))+.30*bump(1.2,1.75,v),.05*sin(t*6)));fst(g,-.60,6.9,.20);hand(g,'R',lambda:AP()+V((-.40,-.10,.26)),(1,-.3,-.4));hand(g,'L',lambda:T_(g,.44,.12+.08*sin(t*9)*(v<1.7),.46)(),(.35,-1,-.2));mlook(g,eye=.9,brow=-.25,browY=.5,smile=-.15,mouth=1.35*mv(60,t,.58),lx=lerp(.6,-.8,ss(.0,.35,v)))
            use(l,0,0,0,.55);pose(l,torso=(.04,0,0),head=(.16,.30,.05));fst(l,.28,3.6,.55);[hand(l,sd,lambda q=q:T_(l,q*.13,.62,.52)(),(1,-.6,-.2)) for sd,q in(('L',1),('R',-1))];mlook(l,eye=.7,brow=-.9,browY=.6,smile=-.5,ly=-.7);skirtk(l,t);tags(1,n,g);tags(0,l)
        for i,o in enumerate(GS):q=max(0,t-.55-.05*i);hide(o,not A or q>1.0);p=FP(t);a=i*.7;pos(o,p.x+.30*math.cos(a)*(1 if q<=0 else 1+q*1.6),p.z+.26*math.sin(a)-3.0*q*q,-p.y+.20)
        cam(t,2.1,lambda:LK((.12-t*.05,1.95,12.9-t*.50),(-.06,1.62+.04*t,7.6),36,.03-.02*t,focus=(0,1.5,8.35),f=2.3),lambda:LK((.16-v*.06,2.35,14.8-v*.30),(.20,2.74,7),40,-.03+.03*v,focus=(-.3,2.4,7.6),f=3))
    def FP(t):return W(-.10,lerp(.50,.86,ss(.05,.40,t))+.02*sin(t*5),8.46) if t<2.1 else T_(n,0,.62,.84)()
    def AP():return T_(g,-.50,1.58,.10)()
    def fl(t):
        p=FP(t);lie(F,Matrix.Translation(p)@Matrix.Rotation((.0 if t<2.1 else -.45),4,'Z')@Matrix.Rotation(-.30 if t<2.1 else -.15,4,'X')@Matrix.Scale(1.15,4));hide(A_,t<2.1)
        if t>=2.1:lie(A_,Matrix.Translation(AP()+V((0,0,-.14)))@Matrix.Rotation(1.02,4,'Z'))
    LATE.append(fl);return f
# 26 ---- what will you ask for
@shot(3.3)
def ask():
    S=forest();puddles(6,8);n=ren();P=Pack4(n);l=livia();kk(400,-3.0,4.2,7.4,fill=120);wl=LT_(46,(.2,1.3,9.6),(0,2.3,7.6),s=.8);CL=tb(.34,.05,.30,pbr('clo','rough_linen',.5,0xe8f0ea,nor=1.5),0,0,0,.02);GF=[tball(.06,0,0,0,_rm('goo2',0xff6fa8,.07,emit=.15,alpha=.85),n['head'],(1,1,.5)) for _ in range(3)];[setattr(o,'location',q) for o,q in zip(GF,((-.36,-.47,.12),(-.28,-.47,.02),(.30,-.47,.62)))]
    def f(t,u):
        S['tick'](t,4);P.sway(t,.03,4);wi=ss(.05,.30,t)*(1-ss(1.45,1.75,t));wp=sin(t*12)*wi;use(n,0,0,0,-.38);pose(n,torso=(.02,0,0),head=(-.04+.02*wp,-.10+.10*ss(2.2,2.6,t),.10*wi+.03*wp));fst(n,1.00,7.4,-.38);both(n,.50,.62,.42);mlook(n,eye=1.05-.55*bump(.15,1.3,t)*(.6+.4*abs(wp))+.10*ss(1.7,2,t),brow=-.2,browY=.5+.4*ss(1.9,2.3,t),smile=.35,mouth=.0,lx=-.7)
        use(l,0,0,0,.46);pose(l,torso=(.03+.02*sin(t*2),.05,0),head=(-.02-.03*sin(t*5),.10-.22*ss(2.5,2.9,t),-.05+.05*sin(t*3)));fst(l,-.84,7.4,.46);hand(l,'L',lambda:n['head'].matrix_world@V((-.44+.05*wp,-.62,.02+.06*wp)) if wi>.98 else T_(l,.34,.92,.72)().lerp(n['head'].matrix_world@V((-.44+.05*wp,-.62,.02+.06*wp)),wi),(.6,-1,-.1));hand(l,'R',lambda:T_(l,-.24,.55,.60)(),(1,-.6,-.2));mlook(l,eye=1.0,brow=-.45-.25*ss(2.3,2.8,t),browY=.6,smile=.45-.55*ss(2.5,2.9,t),mouth=1.2*mv(59,t,.54),lx=.6-.5*ss(2.5,2.9,t),ly=-.3*ss(2.5,2.9,t));skirtk(l,t);tags(1,n,l)
        [o.__setattr__('scale',((1-ss(.3+.35*i,.6+.35*i,t)),)*3) for i,o in enumerate(GF[:2])];LK((-.10+u*.14,2.35,14.3-u*.7),(.03,2.70,7),38,.03-.05*u,focus=(0,2.4,7.9),f=2.6)
    def cl(t):M=l['armLH'].matrix_world;lie(CL,Matrix.Translation(M.translation+V((0,-.04,.14)))@Matrix.Rotation(1.3,4,'X')@Matrix.Rotation(.1*sin(t*9),4,'Y'))
    LATE.append(cl);return f
# 27 ---- home
@shot(3.6)
def home():
    S=forest();n=ren();P=Pack4(n);KY,_=kk(330,-3.0,4.2,7.8,fill=100);wl=LT_(0,(.9,2.2,9.2),(0,2.3,7.8),(1,.70,.34),.6);R=random.Random(3);CB=[]
    for y in range(3):
        for x in range(4):
            if not(y<2 and x in(1,) ):CB.append((x-1.5,y))
    CB+=[(-2,3),(-1,3),(0,3),(1,3),(2,3),(-1.2,4),(-.2,4),(.8,4),(-.5,5),(.3,5),(1.3,4.6)];cu=[tb(.140,.140,.140,_rm('hm%d'%(0 if CB[i][1]<3 else 1),(0xffc468,0xff8a3c)[CB[i][1]>=3],.4,emit=1.15),0,0,0,.012) for i in range(len(CB))];SR=[(R.uniform(-2.2,2.2),R.uniform(-.6,3.6),R.uniform(-1.0,1.0)) for _ in CB]
    def f(t,u):
        S['tick'](t,4);P.sway(t,.03,4);k=ss(.9,1.9,t);use(n,0,0,0,.10);pose(n,torso=(.01,0,0),head=(-.04-.05*k,-.16+.34*k,.05*sin(t*1.7)+.05*k));fst(n,-.46,7.6,.10);hand(n,'L',lambda:T_(n,.50,.62,.42)().lerp(T_(n,.80,.86+.03*sin(t*2.4),.70)(),k),(1,-.6,-.2));hand(n,'R',T_(n,-.50,.62,.42),(1,-.5,-.2));mlook(n,eye=1.05+.15*k,brow=-.45,browY=.5+.3*k,smile=.15+.75*ss(2.2,2.9,t),mouth=1.3*mv(18,t,.56),lx=.55*k,ly=-.25*k,wet=.35+.45*ss(1.5,2.6,t));tags(1,n);wl.data.energy=70*k*(1+.05*sin(t*9))
        H=T_(n,.80,1.06,.70)();
        for i,(o,(x,y),(a,b,c)) in enumerate(zip(cu,CB,SR)):q=ss(.55+.035*i,1.25+.035*i,t);hide(o,q<.02);p=H+V((x*.155,0,.10+y*.155));o.location=p+V((a*(1-q),c*(1-q),b*(1-q)+.02*sin(t*3)));rot(o,(1-q)*5*a,(1-q)*4,0);o.scale=(.3+.7*q,)*3
        KY.data.energy=330-110*k;LK((.02+u*.06,2.35,12.9-u*1.0),(.10,2.56,7.6),35,-.02+.03*u,focus=(-.2,2.4,8.1),f=2.1)
    return f
# 28 ---- she knows
@shot(2.2)
def tear_():
    S=forest();l=livia();n=ren();P=Pack4(n);kk(330,-3.0,4.2,7.8,fill=110);wl=LT_(40,(1.9,2.3,9.0),(0,2.3,7.8),(1,.70,.34),.6);m=_rm('tear',0xaedcff,.03,emit=.45,alpha=.85);TR=[tear(.042,m) for _ in range(2)]
    def f(t,u):
        S['tick'](t,4);P.sway(t,.02,4);k=ss(.15,.60,t);use(l,0,0,0,-.30);pose(l,torso=(.05*k,-.04,.014*sin(t*23)*k),head=(.02+.14*k,-.30*k+.06,-.06*k+.02*sin(t*19)*k));fst(l,-.28,7.6,-.30);[hand(l,sd,lambda q=q:T_(l,q*.15,.60+.02*sin(t*21),.58)(),(1,-.6,-.2)) for sd,q in(('L',1),('R',-1))];mlook(l,eye=.95-.35*k,brow=-1.0*k,browY=.9,smile=.2-.9*k,mouth=.05*k,lx=-.3*k,ly=-.6*k,wet=.3+.7*k);skirtk(l,t);use(n,0,0,0,PI-.25);pose(n,head=(-.08,0,.03*sin(t*3)));fst(n,1.35,4.7,PI-.25);both(n,.5,.62,.42);mlook(n);tags(1,l);tags(0,n)
        LK((.10-u*.12,2.32,12.6-u*.9),(-.06,2.54,7.6),34,.03-.03*u,focus=(-.25,2.35,8.1),f=2.0)
    def tk(t):
        M=l['head'].matrix_world
        for i,(o,sd,t0) in enumerate(((TR[0],-1,.55),(TR[1],1,1.05))):q=ss(0,1,(t-t0)/1.05);hide(o,t<t0);lie(o,M@Matrix.Translation((sd*.27+.02*sd*q,-.485,.235-.40*q))@Matrix.Scale(.5+.5*ss(t0,t0+.3,t),4))
    LATE.append(tk);return f
def arch(z=0,s=1,m=None):
    """a gate of rough stones between forest and hall"""
    rk=m or pbr('tnk','rock_wall_10',2.6,0xa8b4bc,val=1.30,world=1,mix=.22,nor=1.6);R=random.Random(11);G=empty();pos(G,0,0,z);G.scale=(s,)*3
    for i in range(11):a=PI*i/10;tb(1.25,1.15,2.2,rk,2.75*math.cos(a),3.9+2.35*math.sin(a),R.uniform(-.12,.12),.22,G,0,R.uniform(-.06,.06),-(a-PI/2))
    for q in(-1,1):
        [tb(1.2,1.30,2.2,rk,q*2.85+R.uniform(-.1,.1),.6+k*1.2,R.uniform(-.12,.12),.20,G,0,R.uniform(-.15,.15),0) for k in range(3)];[tb(R.uniform(2.2,3.6),R.uniform(2.6,3.8),2.0,rk,q*(4.8+j*2.3),1.2+k*2.7,-.3+R.uniform(-.3,.3),.35,G,0,R.uniform(-.2,.2),R.uniform(-.1,.1)) for j in range(3) for k in range(5)]
    [tb(3.4,R.uniform(2.8,3.4),2.0,rk,-4+i*2.6,8.4+R.uniform(-.2,.4),-.3,.35,G,0,R.uniform(-.15,.15),0) for i in range(4)];return G
# 29 ---- in, before the last one goes out
@shot(3.4)
def lastrun():
    S=forest(rows=((8.5,),(4.5,),(0.5,),(-4,),(-9,),(-15,),(-22,)));AR=arch(9.5);n=ren();P=Pack4(n);g=gork(shield=0);AN=anvil();l=livia();s=serena();staffs(s);a=alden3();kk(330,-2.6,4.2,13.5,0,2.2,0,100);KF=KEY(430,(-3.0,4.4,10.5),(0,2.2,2.5));KR=LAY(rl((3.0,4.6,-4),(0,2.2,2),260,(.55,.88,1),1.6));K0=KF.location.copy();R0=KR.location.copy();VL=LAY(rl((1.6,4.6,17.5),(0,2,11),230,(.74,.60,1),2.4));DB=DUST(40,4,(0xd8ccb0,0xf0e8d8),.09,4);HU=Shroom(-2.75,13.0,1.7,.55,1,91,g=.35);TL=2.72
    def f(t,u):
        S['tick'](t,2);A=t<1.8;v=max(0,t-1.8);S['dim'](lerp(-16,1.5,t/1.8) if A else lerp(1.5,9.4,ss(0,1.0,v)),3.0,.03);P.sway(t,.10,8)
        if A:
            d=4.0*t
            for J,x,z,L,ph in((n,-.42,-3.6,.95,0),(g,-1.92,-5.3,1.05,.4),(s,1.95,-4.2,.88,.7),(l,.78,-5.7,.85,.2)):use(J,0,0,0,0);pose(J,torso=(.04,0,.04*sin(t*13+ph)),head=(-.08,.35*bump(.5+ph*.5,1.2+ph*.5,t)*(1 if x<0 else -1),.04*sin(t*9+ph)));run(J,x,z,0,d+ph,L=L,lean=.20,arms=.9 if J not in(g,s) else 0);mlook(J,eye=1.4,brow=-.5 if J is not g else .2,browY=.9,smile=-.35,mouth=.30+.12*sin(t*12+ph))
            hand(g,'R',lambda:AP()+V((-.40,-.10,.26)),(1,-.3,-.4));hand(g,'L',lambda:T_(g,.42,.30+.2*sin(t*13),.50)(),(.35,-1,-.2));hand(s,'R',lambda:T_(s,-.66,1.10+.05*sin(t*13),.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.6,.6+.25*sin(t*13),.5)(),(1,-.5,-.2));use(a,40,0,0,0)
        else:   # through the arch, he comes last
            use(a,0,0,0,-.45);pose(a,torso=(0,0,0),head=(-.02,-.15+.05*sin(t*2),.03));fst(a,1.88,11.8,-.45);arms(a,t);mlook(a,eye=.95,smile=.5,lx=-.5)
            for J,x,z,sp,L,x1 in((g,-.90,11.5,4.2,1.05,-1.98),(s,-.62,10.0,4.0,.88,-1.18),(l,1.00,9.0,4.1,.85,1.18)):
                e=min(v,1.05);d=sp*(e-.30*max(0,e-.55)**2*2.0);use(J,0,0,0,0);st=ss(.80,1.10,v);pose(J,torso=(.04+.10*st*(.6+.4*sin(t*9)),0,.03*sin(t*13)),head=(-.04,(.9*ss(1.0,1.25,v))*(1 if x1>0 else -1)*-.5,.04*sin(t*9)));run(J,x,z-3.4,math.atan2(x1-x,3.8),d,L=L,lean=.20*(1-st),arms=.9*(1-st) if J not in(g,s) else 0);mlook(J,eye=1.3,brow=-.4,browY=.9,smile=-.3,mouth=.30+.12*sin(t*12))
            hand(g,'R',lambda:AP()+V((-.40,-.10,.26)),(1,-.3,-.4));hand(g,'L',lambda:T_(g,.42,.35,.50)(),(.35,-1,-.2));hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.6,.6,.5)(),(1,-.5,-.2))
            lp=clamp((t-2.18)/(TL-2.18));use(n,0,0,0,.03)
            if t<2.18:pose(n,torso=(.05,0,0),head=(-.10,0,0));run(n,.03,3.4,.0,4.9*v,L=1.0,lean=.24,arms=.9)
            elif lp<1:z=lerp(5.26,10.9,lp);pose(n,torso=(.45,0,0),head=(-.40,0,0),legL=(-.9,0,.1),legR=(.8,0,-.1),knL=.9,knR=.7);pos(n['root'],.03,1.25*math.sin(PI*lp)**.9,z);rot(n['root'],0,0,0);[hand(n,sd,lambda w=w:T_(n,w*.60,.50,.40)().lerp(T_(n,w*.55,1.25,.95)(),ss(2.18,2.34,t)),(1,-.3,-.3)) for sd,w in(('L',1),('R',-1))]
            else:
                b=t-TL;z=10.9+1.3*(1-math.exp(-b*5));pose(n,torso=(.22*math.exp(-b*2),0,.05*sin(b*14)*math.exp(-b*3)),head=(-.10,0,0));kneel(n,.03,z,0,1-.0*b);hand(n,'L',lambda:T_(n,.55,1.25,.95)().lerp(T_(n,.55,.35,.55)(),ss(0,.15,b)),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.55,1.25,.95)().lerp(V(W(-.50,.16,z+.9)),ss(0,.15,b)),(1,-.5,-.2))
            mlook(n,eye=1.45,brow=-.4,browY=1.0,smile=-.2+.8*ss(TL+.2,TL+.45,t),mouth=.34)
        skirtk(l,t,.25);skirtk(s,t,.25);tags(1,n);tags(1 if A else 0,g,s,l);tags(0,a);DB.tick(max(0,t-TL)*1.4,.2,.1 if t>TL else -60,11.6,1.3);KF.data.energy=(820 if A else 1100)*(1-.9*ss(.2,1.0,v));dk=4.0*min(t,1.8)-6.2 if A else 5.0;KF.location=K0+V((0,-dk,0));KR.location=R0+V((0,-dk if A else 0,0));jt=.05*math.exp(-max(0,t-TL)*8)*sin(t*60)*(t>TL);dz=4.0*t
        cam(t,1.8,lambda:LK((.30-t*.2,1.75+.04*sin(t*14),6.6+dz),(.02,2.55,-2+dz),48,.04*sin(t*4),focus=(0,2.3,-2.5+dz),f=4),lambda:LK((.35-v*.25,2.05+jt,21.0-v*.7),(.0,2.75+jt,11),49,-.04+.04*v,focus=(.1,2.2,11),f=5))
    def AP():return T_(g,-.50,1.58,.10)()
    LATE.append(lambda t:lie(AN,Matrix.Translation(AP()+V((0,0,-.14)))@Matrix.Rotation(1.02,4,'Z')));return f
# 30 ---- the stone door
@shot(3.2)
def gate_():
    S=gate();n=ren();P=Pack4(n,lan=0);LN=lantern4(s=1.55);a=alden3();s=serena();staffs(s);KEY(330,(-3.0,4.8,13.5),(0,2.2,5));wl=LT_(0,(0,2,6),(0,2.2,2),(1,.66,.30),.5)
    def f(t,u):
        S['tick'](t,1);S['set'](0,0,.55+.45*ss(.8,1.8,t),1.0+.9*ss(.6,1.6,t)+.25*sin(t*4),0);P.sway(t,.03,4);up=ss(.45,.95,t);d=min(1.5,1.1*t);use(n,0,0,0,PI);pose(n,torso=(-.03-.06*up,0,0),head=(-.18-.14*up,.08*sin(t*1.5),.04*sin(t*2)));walk(n,.15,7.2,PI-.04,d,arms=.3);hand(n,'R',lambda:T_(n,-.66,.50,.42)().lerp(T_(n,-1.22,1.45+.04*sin(t*3),.12)(),up),(1,-.5,-.2));hand(n,'L',T_(n,.60,.40,.40),(1,-.5,-.2));mlook(n)
        use(a,0,0,0,PI-.15);pose(a,torso=(0,0,0),head=(-.16,-.10,0));fst(a,-2.15,2.6,PI-.15);arms(a,t);mlook(a);use(s,0,0,0,PI+.2);pose(s,torso=(0,0,0),head=(-.18,.08,0));fst(s,2.75,2.9,PI+.2);hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.55,.1,.3)(),(1,-.5,-.2));mlook(s);skirtk(s,t);tags(1,n);tags(1,a,s)
        LK((.40-u*.35,2.0+u*.5,16.2-u*1.5),(.02,2.9+1.5*ss(.2,2.2,t),-4),48,.03-.03*u,focus=(0,3,2-4*ss(.3,1.5,t)),f=6)
    def ln(t):
        h=n['armRH'].matrix_world.translation;lie(LN,Matrix.Translation(h+V((.02,-.02,-.96)))@Matrix.Rotation(.12*sin(t*3.4),4,'X')@Matrix.Rotation(.10*sin(t*2.9),4,'Y'));wl.location=h+V((.3,.3,-.3));wl.data.energy=260
    LATE.append(ln);return f
def W2(lx,y,lz):return(-7.7+lz,y,-3.5-lx)      # wall coordinates -> stage
def WL(p,q,fv,roll,focus,f):LK(W2(*p),W2(*q),fv,roll,focus=W2(*focus),f=f)
# 31 ---- nine packs
@shot(3.6)
def nine():
    S=gate(amb=.20);w=S['W'];n=ren();P=Pack4(n,lan=0);LN=lantern4(s=1.55);ky=KEY(150,W2(-2.5,5.2,8.5),W2(0,3,0));wl=LAY(rl(W2(0,2.5,2.4),W2(0,3,0),0,(1,.70,.36),.8));[pos(o,0,-50,0) for o in()];hide(S['FG'][0])
    def f(t,u):
        S['tick'](t,1);P.sway(t,.03,4);y=lerp(1.35,4.1,ss(.15,2.6,t));sx=.95*sin(t*2.1-.6);use(n,0,0,0,-P2-.12);d=.55*min(t,2.2);pose(n,torso=(-.02-.10*ss(.6,2.4,t),0,0),head=(-.10-.34*ss(.3,2.4,t),.20*sin(t*2.1-.6),.03*sin(t*3)));walk(n,*W2(-1.95,0,4.3)[::2],-P2-.12,d,arms=.0);hand(n,'L',lambda:T_(n,.55,.40,.40)(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.95,lerp(.6,1.62,ss(.15,1.6,t)),.45)(),(1,-.5,-.2));mlook(n);tags(0,n)
        wl.location=V(W(*W2(-.1+sx,y+.4,2.5)));wl.data.energy=260*ss(.05,.5,t);ky.data.energy=60+110*ss(1.7,3.0,t);WL((.05+.10*u,4.0+.3*u,11.0-u*1.3),(-.06,3.45+.25*u,0),47,.02-.02*u,(0,3.5,.9),6)
    def ln(t):
        h=n['armRH'].matrix_world.translation;lie(LN,Matrix.Translation(h+V((-.02,0,-.96)))@Matrix.Rotation(.12*sin(t*3.4),4,'X')@Matrix.Rotation(.10*sin(t*2.9),4,'Y'))
    LATE.append(ln);return f
# 32 ---- and after nine?
@shot(4.4)
def count_():
    S=gate(amb=.34);n=ren();P=Pack4(n);s=serena();staffs(s);g=gork(shield=0);AN=anvil();ky=KEY(400,W2(-3.0,4.4,9.5),W2(0,2.3,3.0));LAY(rl(W2(3.2,4.8,1.0),W2(0,2.4,3),240,(.70,.55,1),1.6));wl=LT_(60,W2(1.0,1.8,5.2),W2(0,2.6,2.2),s=.8);KB=KEY(330,(-3.0,4.4,10.0),(0,2.3,3));KB.data.energy=0;hide(S['FG'][0])
    def f(t,u):
        S['tick'](t,1);A=t<2.15;v=max(0,t-2.15);P.sway(t,.03,4);ky.data.energy=400 if A else 0;KB.data.energy=0 if A else 380;wl.data.energy=60 if A else 0
        if A:   # his back to the packs, asks them
            x,_,z=W2(0,0,3.4);yw=P2+.10;pt=ss(.25,.45,t)*(1-ss(1.55,1.8,t));use(n,0,0,0,yw);pose(n,torso=(.02,.04*sin(t*3),0),head=(-.06,lerp(.45,-.10,ss(.20,.45,t))+.05*sin(t*5),.10*ss(1.2,1.7,t)+.04*sin(t*3)));fst(n,x,z,yw);hand(n,'L',lambda:T_(n,.50,.62,.42)().lerp(T_(n,.92,1.32+.05*sin(t*7),-.10)(),pt),(1,-.5,-.2));hand(n,'R',T_(n,-.50,.62,.42),(1,-.5,-.2));mlook(n,eye=1.1,brow=-.25,browY=.7,smile=.15,mouth=1.25*mv(13,t,.56),lx=.3*(1-ss(.2,.45,t)));tags(1,n);use(s,40,0,0,0);use(g,44,0,0,0);tags(0,s,g);WL((.30-.10*t,2.35,10.2-t*.35),(.04,2.95,2),40,-.02+.02*t,(0,2.5,3.6),3.6)
        else:
            use(n,0,0,0,PI-.5);pose(n,head=(-.06,0,0));fst(n,2.05,8.4,PI-.5);both(n,.5,.62,.42);mlook(n);sh=bump(.25,1.9,v);use(s,0,0,0,.18);pose(s,torso=(-.02,.05*sin(t*4),.03*sin(t*6)),head=(-.05+.04*sin(t*9),.10,.16*sh+.05*sin(t*5)));fst(s,-.52,6.0,.18);hand(s,'R',lambda:T_(s,-.80,-.18,.44)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.62,.42,.45)().lerp(T_(s,.84,.92+.05*sin(t*8),.42)(),sh),(.6,-1,-.2));mlook(s,eye=.95-.15*sh,brow=.15,browY=.6,smile=.25,mouth=1.25*mv(61,t,.58),lx=.5);skirtk(s,t)
            use(g,0,0,0,.25);pose(g,torso=(0,0,0),head=(-.02,.10+.10*sin(t*2),.12*sh));fst(g,1.02,3.4,.05);hand(g,'R',lambda:AP()+V((-.40,-.10,.26)),(1,-.3,-.4));hand(g,'L',lambda:T_(g,.42,1.35+.05*sin(t*11),.45)(),(1,-.5,-.2));mlook(g,eye=1.1,brow=-.4,browY=.7,smile=-.1,lx=-.1);tags(1,s,g);tags(0,n);LK((.06-v*.08,2.35,13.4-v*.35),(.06,2.82,5.6),40,.03-.03*v,focus=(-.3,2.4,6.5),f=3.0)
    def AP():return T_(g,-.50,1.58,.10)()
    LATE.append(lambda t:lie(AN,Matrix.Translation(AP()+V((0,0,-.14)))@Matrix.Rotation(1.02,4,'Z')));return f
# 33 ---- the last hook
@shot(2.6)
def hook_():
    S=gate(amb=.30);w=S['W'];n=ren();ky=KEY(260,W2(-2.4,3.8,6.0),W2(.4,1.4,.8));wl=LAY(rl(W2(-.7,1.4,2.5),W2(0,1.0,.5),60,(1,.70,.36),.5));hide(S['FG'][0])
    def f(t,u):
        S['tick'](t,1);rot(w['TAG'],.10*sin(t*3.1),.10*sin(t*2.3),.34*math.exp(-t*.55)*sin(t*4.2));x,_,z=W2(1.16,0,1.55);lk=ss(.9,1.5,t);use(n,0,0,0,.22);pose(n,torso=(.16,0,0),head=(.10-.05*lk,-.05+.05*sin(t*3)+.40*lk,.05*sin(t*2)));kneel(n,x,z,.22,1);hand(n,'R',lambda:T_(n,-.30,.35,.60)().lerp(V(W(*W2(.36,.64,1.15))),ss(.30,.80,t)),(.3,-1,-.2));hand(n,'L',lambda:T_(n,.45,.20,.50)(),(1,-.5,-.2));mlook(n,eye=1.05+.5*ss(.45,.75,t),brow=-.9,browY=.6+.6*ss(.45,.75,t),smile=-.45,mouth=.04+.20*ss(.45,.75,t),ly=-.7*(1-lk),lx=-.3);tags(1,n)
        WL((.10+.12*u,1.95,8.3-u*1.1),(.40,1.72,.9),33,.04-.04*u,(.5,1.4,1.3),3.0)
    return f
def note():
    """torn from a diary"""
    def d(dr):
        dr.rectangle([0,0,600,420],fill='#efe3c4');[dr.line([30,70+i*72,570,74+i*72],fill='#c9b98e',width=3) for i in range(5)];ltext(dr,300,205,'อย่าจับมือ',190,'#7a1420',520);dr.line([70,330,520,316],fill='#7a1420',width=9)
    G=empty();R=random.Random(4);m=ptx4('nte',600,420,d,emit=.30);film.card(1.0,.70,m,0,0,.012,G);e=_rm('pap',0xe8dcbc,.8,emit=.12);tb(1.0,.70,.012,e,0,0,0,.004,G);[tb(R.uniform(.06,.14),R.uniform(.04,.09),.012,e,-.48+i*.088,-.355+R.uniform(-.02,.01),0,.0,G,rz=R.uniform(-.5,.5)) for i in range(12)];return G
# 34 ---- do not take the hand
@shot(3.5)
def note_():
    S=gate(amb=.32);w=S['W'];n=ren();N=note();ky=KEY(330,W2(-2.6,4.6,6.6),W2(0,3.0,1));wl=LAY(rl(W2(.9,2.2,4.4),W2(0,3.0,1.2),70,(1,.72,.40),.7));g5,fl5=w['PK'][1];DQ=blocky.Cubes(24,.3,.8,(0xe8dcbc,0xd8c8a0),5,.03,5);YP=5.28;hide(S['FG'][0])
    def f(t,u):
        S['tick'](t,1);A=t<1.5;v=max(0,t-1.5);op=ss(.18,.50,t);pl=ss(.62,1.05,t);rot(fl5,-1.75*op*(1-.0),0,0);rot(g5,0,0,.10*sin(t*17)*bump(.15,1.1,t));DQ.tick(max(0,t-.2)*1.2,*W2(0,0,1.0)[:1],YP-.6 if t>.2 and A else -60,W2(0,0,1.0)[2],1)
        x,_,z=W2(.30,0,2.35);use(n,0,0,0,-P2);pose(n,torso=(-.05,0,0),head=(-.24,0,.04*sin(t*3)));fst(n,x,z,-P2,y=1.55);hand(n,'L',lambda:V(W(*W2(.22,YP-.52+.10*op,1.12))).lerp(NP(t)+V((0,-.34,-.06)),ss(1.05,1.3,t)),(1,-.5,-.2));hand(n,'R',lambda:V(W(*W2(-.22,YP-.20+.30*op,1.12))).lerp(NP(t)+V((0,.34,-.06)),ss(.50,.66,t)),(1,-.5,-.2));mlook(n);tags(0,n)
        if A:WL((-1.25+.35*t,4.55,6.6-t*.5),(.02,4.85,.8),40,.05-.04*t,(0,YP-.6,1.0),2.8)
        else:dn=.50*ss(1.20,2.0,t);WL((-.10+v*.10,YP+.10-dn,5.05-v*.42),(.0,YP-.18-dn,1.0),34,-.04+.03*v,(0,YP-.1-dn,1.8),2.4)
    def NP(t):
        v=max(0,t-1.5);a=V(W(*W2(0,YP-.35,.95)));b=V(W(*W2(0,YP-.10,1.95)));return a.lerp(b,ss(.62,1.15,t))+V((0,0,.02*sin(t*3)-.50*ss(1.20,2.0,t)))
    def nt(t):hide(N,t<.58);lie(N,Matrix.Translation(NP(t))@Matrix.Rotation(P2,4,'Z')@Matrix.Rotation(-.10+.05*sin(t*2.3),4,'X')@Matrix.Rotation(.05*sin(t*1.7),4,'Y')@Matrix.Scale(lerp(.5,1.0,ss(.58,.95,t)),4))
    crate(*W2(.30,0,2.35),1.55,.1);LATE.append(nt);return f
# 35 ---- only he can read it
@shot(3.7)
def door():
    S=gate();n=ren();P=Pack4(n);a=alden3();kk(300,-3.0,4.4,6.0,fill=90);VL=LAY(rl((.6,3.8,8.8),(0,2.4,4.6),0,(.66,.46,1),1.6));GL=LAY(rl((-.5,2.0,8.4),(0,2.4,4.6),0,(1,.80,.42),.7))
    def f(t,u):
        S['tick'](t,1);A=t<2.2;v=max(0,t-2.2);rd=ss(1.15,1.55,t);P.sway(t,.03,4)
        if A:
            S['set'](0,1 if t>1.28 else 0,1.0+.9*bump(1.15,1.6,t)+.10*sin(t*5),1.4+.5*rd,0);use(n,0,0,0,PI);pose(n,torso=(-.05,0,0),head=(-.30,.07*sin(t*2),.05*sin(t*2)));fst(n,.0,1.4,PI);both(n,.55,.35,.40);mlook(n);tags(1,n);use(a,40,0,0,0);tags(0,a);VL.data.energy=0;GL.data.energy=0;LK((.35-.25*t,3.0,8.6-t*.45),(.0,5.15,GDZ),44,.03-.03*t,focus=(0,6,GDZ+1),f=5)
        else:
            S['set'](0,1,1,2,0);use(n,0,0,0,.0);rs=ss(0,.35,v);pose(n,torso=(.02,0,0),head=(-.16*(1-.3*ss(.5,.8,v)),-.06*(1-rs),.05*sin(t*3)));fst(n,-.05,4.2,0);hand(n,'L',T_(n,.52,.60,.42),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.52,.60,.42)().lerp(T_(n,-.62,1.00,.80)(),rs),(1,-.5,-.2));mlook(n,eye=1.15+.25*rs,brow=-.25,browY=.8,smile=.10,mouth=1.5*mv(25,t,.66)+.03,ly=.65);tags(1,n);use(a,0,0,0,.1);pose(a,head=(.02,-.08,0),torso=(0,0,0));fst(a,1.50,1.2,-.2);arms(a,t);mlook(a,eye=.75,brow=.35,smile=-.15,lx=-.5);tags(1,a);VL.data.energy=150*(1+.1*sin(t*7));GL.data.energy=70*rs
            LK((.05+v*.06,2.35,10.5-v*.55),(.10,2.62,4.2),37,-.02+.03*v,focus=(-.05,2.4,4.7),f=2.4)
    return f
# 36 ---- the porter has been accepted
@shot(3.1)
def open_():
    S=gate(amb=.34);n=ren();P=Pack4(n);a=alden3();s=serena();staffs(s);KEY(150,(-3.0,4.8,12.5),(0,2.2,5));RY=[rayc(0,GDZ+.6,2.0,15,a_,'ray5',0xc8a0ff,.26) for a_ in(-.95,-.5,0,.5,.95)];Q=blocky.Cubes(80,3.6,7,(0xc8a0ff,0xf0e0ff,0xffe2a0),6,.07,9);DB=DUST(40,5,(0xb8b0d0,0xe0d8f0),.10,5)
    def f(t,u):
        S['tick'](t,1);o=ss(.25,2.9,t)**1.2;sk=bump(.12,1.6,t);gl=ss(.18,1.4,t);S['set'](o,1,1-ss(.1,.5,t),1.4+2*gl,1.3*gl);P.sway(t,.03+.03*sk,7)
        for i,r in enumerate(RY):r.scale=(max(.02,(.25+1.5*o)*(1+.12*sin(t*5+i*2))),1,1);hide(r,gl<.03);pos(r,(i-2)*.9*o,7.0,GDZ+.9+i*.05)
        use(n,0,0,0,PI);pose(n,torso=(-.05-.08*gl,0,.02*sin(t*31)*sk),head=(-.14,.10*sin(t*2),0));fst(n,0,4.6,PI,lead=.18);hand(n,'L',lambda:T_(n,.60,.45,.40)().lerp(T_(n,.52,1.62,.60)(),gl*(1-ss(1.9,2.6,t))),(1,-.4,-.2));hand(n,'R',T_(n,-.60,.35,.35),(1,-.5,-.2));mlook(n);use(a,0,0,0,PI+.05);pose(a,torso=(0,0,0),head=(-.10,-.2,0));fst(a,-2.0,3.0,PI-.05);arms(a,t);mlook(a);use(s,0,0,0,PI+.15);pose(s,torso=(-.06*gl,0,0),head=(-.14,.15,0));fst(s,2.2,3.4,PI+.15);hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.5,.3+.9*gl,.45)(),(1,-.5,-.2));mlook(s);skirtk(s,t,.12*gl);tags(1,n);tags(1,a,s);Q.tick(t*1.1,0,.1 if gl>.05 else -60,GDZ+5,1.6);DB.tick(max(0,t-.25)*.8,0,.1 if t>.25 else -60,GDZ+1.5,1.8);jt=.045*sk*sin(t*47)
        LK((.05-u*.05+jt*.5,2.5+jt,15.4-u*1.5),(0,4.05+jt,-3),47,.02*sin(t*3),focus=(0,2.6,4),f=6)
    return f
# 37 ---- one step back, all three
@shot(2.6)
def step():
    S=gate(amb=.36);n=ren();P=Pack4(n);g=gork(shield=0);s=serena();l=livia();staffs(s);a=alden3();KEY(430,(-3.0,4.6,10.5),(0,2.3,2.6));RB=LAY(rl((0,6.0,-5.5),(0,2.0,3),620,(.70,.48,1),3.0));T0=(.30,.58,.90);AN=anvil();Q=blocky.Cubes(70,3.4,6,(0xc8a0ff,0xf0e0ff,0xffe2a0),6,.055,9);FL=LAY(rl((0,4.6,10.5),(0,2.0,5),90,(.85,.84,1),2.4))
    def f(t,u):
        S['tick'](t,1);S['set'](1,1,0,2.4+.5*sin(t*3),1.0+.12*sin(t*5));Q.tick(t*.9,0,.2,-2,1.2);P.sway(t,.03,4);tn=ss(.10,.60,t);use(n,0,0,0,.10);pose(n,torso=(.01,.60*(1-tn),0),head=(-.05,.55*(1-tn)-.30*bump(.55,1.15,t)+.32*ss(1.25,1.7,t),.05*sin(t*3)));fst(n,.02,2.9,.10,lead=.14);hand(n,'L',T_(n,.52,.60,.42),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.52,.60,.42)().lerp(T_(n,-.55,.95,.72)(),ss(1.1,1.6,t)),(1,-.5,-.2));mlook(n,eye=1.15+.35*ss(.4,.8,t),brow=-.6,browY=.9,smile=.1-.6*ss(.4,.9,t),mouth=.06+.16*ss(1.2,1.6,t),lx=-.7*bump(.5,1.2,t)+.7*ss(1.25,1.7,t));tags(1,n)
        use(a,0,0,0,.50);pose(a,torso=(0,0,0),head=(-.02,.10+.04*sin(t*2),0));fst(a,-1.22,.0,.50);arms(a,t);mlook(a,eye=.85,smile=.3,lx=-.3);tags(0,a)
        for J,x,z,y,t0 in((g,1.50,1.5,-.80,T0[0]),(s,2.85,6.7,PI-.25,T0[1]),(l,-1.78,4.7,PI+.25,T0[2])):
            use(J,0,0,0,y);pose(J,torso=(-.08*bump(t0,t0+.6,t),0,.02*sin(t*3+x)),head=(.05+.16*ss(t0+.3,t0+.8,t),.42*ss(t0+.3,t0+.8,t)*(-1 if x<0 else 1),.03*sin(t*3+x)))
            w=.27*J['root'].scale[2];d=1.15*ss(t0,t0+.55,t);pos(J['root'],x-d*math.sin(y),-.03+.03*bump(t0,t0+.5,t),z-d*math.cos(y));rot(J['root'],0,y,0)
            for i,(sd,q) in enumerate((('R',-1),('L',1))):a0=t0+.02+.24*i;e=1.15*ss(a0,a0+.28,t);foot(J,sd,(x+q*w*math.cos(y)-e*math.sin(y),-.23*(1-J['root'].scale[2])+.16*bump(a0,a0+.28,t),z-q*w*math.sin(y)-e*math.cos(y)+.08*q),y)
            mlook(J)
        hand(g,'R',lambda:AP()+V((-.40,-.10,.26)),(1,-.3,-.4));hand(g,'L',lambda:T_(g,.42,.55+.30*ss(.35,.6,t),.50)(),(.35,-1,-.2));mlook(g,eye=1.2,brow=-.5,browY=.8,smile=-.4,mouth=.20,lx=-.5+1.0*ss(.6,1.0,t));hand(s,'R',lambda:T_(s,-.66,.40,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.55,.10,.30)(),(1,-.5,-.2));[hand(l,sd,lambda q=q:T_(l,q*.13,.66,.55)(),(1,-.6,-.2)) for sd,q in(('L',1),('R',-1))];skirtk(s,t);skirtk(l,t);tags(1,g,s,l)
        LK((.28-u*.20,2.55,13.9+u*.35),(.06,2.85,2.9),43,.03-.03*u,focus=(0,2.3,3.4),f=3.6)
    def AP():return T_(g,-.50,1.58,.10)()
    LATE.append(lambda t:lie(AN,Matrix.Translation(AP()+V((0,0,-.14)))@Matrix.Rotation(1.02,4,'Z')));return f
# 38 ---- you don't have to take it
@shot(5.4)
def hand_():
    S=gate(amb=.36);S['set'](1,1,0,3,1.1);a=alden3();n=ren();P=Pack4(n);N=note();KEY(330,(-3.0,4.4,11.0),(0,2.3,4.4));RB=LAY(rl((0,6.0,-3.5),(0,2.4,4),520,(.70,.48,1),3.0));Q=blocky.Cubes(70,3.4,6,(0xc8a0ff,0xf0e0ff,0xffe2a0),6,.055,9);WG=LT_(0,(-.9,1.4,8.4),(-.2,2.2,6.2),(1,.74,.42),.7)
    def f(t,u):
        S['tick'](t,1);S['set'](1,1,0,2.4+.5*sin(t*3),1.0+.12*sin(t*5));A=t<2.3;v=max(0,t-2.3);P.sway(t,.02,3);ex=ss(.25,.80,t);Q.tick(t*.8,0,.2,-2,1.2)
        if A:use(a,0,0,0,.62);pose(a,torso=(.05*ex,-.05,0),head=(-.02+.03*sin(t*4),-.20+.05*sin(t*2),.05*ss(.8,1.5,t)));fst(a,-.62,4.6,.62,lead=.15);hand(a,'L',lambda:T_(a,.66,.05,.18)().lerp(T_(a,.28,.60+.015*sin(t*3),1.30)(),ex),(.5,-1,-.1));hand(a,'R',lambda:T_(a,-.66,.03,.16)(),(1,-.5,-.2));mlook(a,eye=.92,brow=.0,browY=.45,smile=.95,mouth=1.35*mv(27,t,.60));tags(1,a);use(n,0,0,0,PI+.75);pose(n,head=(-.05,0,0));fst(n,1.55,6.9,PI+.75);both(n,.5,.5,.4);mlook(n);tags(0,n);hide(N);WG.data.energy=0;LK((.05+t*.10,2.25,13.0-t*.45),(.10,2.60,4.6),39,.02-.02*t,focus=(.1,2.2,5.2),f=2.8)
        else:
            dn=ss(.15,.55,v)*(1-ss(1.35,1.75,v));use(n,0,0,0,.30);pose(n,torso=(.05*dn,0,.008*sin(t*17)),head=(.02+.20*dn,lerp(.26,-.02,dn)+.0*v,.05*sin(t*1.6)));fst(n,-.92,6.2,.30);hand(n,'R',lambda:NP()+V((-.20,.05,-.16)),(1,-.6,-.2));hand(n,'L',lambda:T_(n,.55,.35,.35)().lerp(T_(n,.72,.72,.72)(),ss(1.9,2.6,v)*.85),(.6,-1,-.2));mlook(n,eye=1.1+.2*ss(1.6,2,v),brow=-.75,browY=.9,smile=-.35,mouth=.06+.05*sin(t*2),ly=-.85*dn,lx=.75*(1-dn));tags(1,n);use(a,0,0,0,-.80);pose(a,torso=(.03,0,0),head=(-.02,.22+.03*sin(t*1.4),.05));fst(a,1.66,5.7,-.80);hand(a,'L',lambda:T_(a,.66,.05,.18)(),(1,-.5,-.2));hand(a,'R',lambda:T_(a,-.30,.52+.012*sin(t*3),1.26)(),(.5,-1,-.1));mlook(a,eye=.9,browY=.4,smile=.95,lx=-.5);tags(0,a);hide(N,False);WG.data.energy=46;LK((.06-v*.03,2.45,14.0-v*.42),(.10,3.55-.05*v,5),43,-.02+.01*v,focus=(-.4,2.3,6.8),f=3.0)
    def NP():return T_(n,-.16,.72,.92)()
    def nt(t):
        if t>=2.3:lie(N,Matrix.Translation(NP())@Matrix.Rotation(.22,4,'Z')@Matrix.Rotation(-.55,4,'X')@Matrix.Scale(.72,4))
    LATE.append(nt);return f
for k in list(SHOTS):
    if k in edl.DUR:DURS[k]=edl.DUR[k]
