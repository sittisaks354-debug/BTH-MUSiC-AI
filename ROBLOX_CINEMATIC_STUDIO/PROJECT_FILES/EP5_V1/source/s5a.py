"""EP.5 first part: the rope instead of the hand, the bridge that reads numbers, and the porter it cannot see."""
from world5 import *
import shots2 as S2,edl05 as edl,mouth
from shots4 import run,DUST,wob,sitg
_V={}
def mv(k,t,a=.46):
    if k not in _V:_V[k]=mouth.track(D+f'ep05/vf/{k}.wav')
    i=(t-edl.AT[k][1]+.03)*40;e=_V[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
P2=math.pi/2
_LK=LK
def LK(p,q,fv,*a,**k):k['f']=k.get('f',2.8)*.60;return _LK(p,q,fv*1.17,*a,**k)
def tags(on,*J):[j['tag'].show(j['tag'].i,on) for j in J]
def kk(e=330,x=-3.0,y=4.6,z=7,tx=0,ty=2.2,rim=320,fill=0,rc=(1,.80,.52)):
    """cool-white key, and the gold of the wish ring as rim light"""
    k=KEY(e,(x,y,z+7),(tx,ty,z));r=LAY(rl((3.4*(1 if x<0 else -1),5.0,z-4.5),(tx,ty,z),rim,rc,1.6))
    if fill:LAY(rl((2.8*(1 if x<0 else -1),2.6,z+6),(tx,ty,z),fill,(.82,.88,1),1.6))
    return k,r
def both(J,x,y,z,pole=(1,-.5,-.2),w=0):[hand(J,sd,lambda s=s:T_(J,s*x,y,z)(),pole) for sd,s in(('L',1),('R',-1))]
LT_=lambda e,p,q,c=(1,.72,.36),s=.5:LAY(rl(p,q,e,c,s))
class Pan:
    """the frying pan that hangs on his pack"""
    def __init__(s):
        m=_rm('pan5',0x5a6070,.32,metal=.75);m2=_rm('pan6',0x30333c,.45,metal=.6);s.G=empty();o=prism(18,.34,.37,-.05,.06,m,0,0,s.G,.02);o2=prism(18,.30,.33,.03,.065,m2,0,0,s.G,.0);tb(.70,.05,.10,_rm('pks',0x4a3020,.7),.68,.02,0,.02,s.G);tb(.10,.07,.14,m,.36,.02,0,.01,s.G)
class Pack5(Pack4):
    """his own pack with the pan on its side. hang=0 lets the pan go its own way"""
    def __init__(s,J,lan=1,hang=1):
        super().__init__(J,lan);s.pan=Pan();s.hang=hang;s.J=J;LATE.append(s.hk);s.t=0
    def hk(s,t):
        if s.hang:M=s.R.matrix_world;bpy.context.view_layer.update();p=s.R.matrix_world@V((.72,0,.52));lie(s.pan.G,Matrix.Translation(p)@Matrix.Rotation(s.J['root'].rotation_euler[2] if 0 else 0,4,'Z')@Matrix.Rotation(P2+.10*sin(t*5),4,'Y')@Matrix.Scale(.82,4))
def bridge(z0,n,vals=('700','?'),x=None,step=1.62,seed=2):
    R=random.Random(seed);return[Slab((x[i] if x else R.uniform(-.10,.10)),z0-i*step,vals=vals) for i in range(n)]
def sides(z,y=0,vals=('640','?')):
    """the first row of the bridge is three stones wide"""
    return[Slab(q*2.86,z,vals=vals) for q in(-1,1)]
def far_ring(z=-27,y=0):
    """the island of the wish, far away at the other end"""
    G=empty();st=pbr('gs2','medieval_blocks_03',1.9,0xd4cbd0,val=1.20,world=1,mix=.40);prism(14,5.6,6.2,-.9,0,st,0,z,None,.1);lathe([(1.0,-15),(3.6,-7),(5.4,-2.2),(5.9,-.8)],12,AR(),G,cap=(1,0),bev=.1);pos(G,0,y,z);W_=wishring(z-1.5,3.4,2.8);[prism(8,.42,.36,0,h,st,x,z+zz,None,.05) for x,zz,h in((-4.3,.5,3.2),(4.3,.2,4.4),(-3.6,3.0,1.5),(3.7,2.8,2.1))];return W_
def sag(i,t):return .05*sin(t*1.7+i*.9)
# 1 ---- not the hand, the rope
@shot(3.2)
def rope():
    S=depth5(far=-54,warm=1);ledge(4.3,far=1);SL=bridge(3.2,12,step=1.66);SD=sides(3.2);FR=far_ring(-22);n=ren();P=Pack5(n);a=alden3();belt(n);kk(430,-3.0,4.4,7.2,fill=130);rp=pbr('rop5','fabric_leather_02',.25,0xc8a468,nor=2.2,val=1.25);LP=empty();[ttube([(r*math.cos(q),y,r*.86*math.sin(q)) for q in[i*PI/10 for i in range(21)]],1,rp,LP,.040) for r,y in((.36,0),(.345,.07),(.37,-.07))];K=tball(.09,0,0,.33,rp,LP);T1=.95
    RP=Rope5(lambda:LP.matrix_world@V((0,-.36,0)),lambda:n['armLH'].matrix_world.translation+V((0,-.10,.02)),sag=lambda:.16-.13*ss(1.9,2.2,RP.t),r=.038);RP.t=0;CO=empty();[ttube([(.20*math.cos(q)+.02*i,.19*math.sin(q)+.01*i,.05*i-.1) for q in[j*PI/8 for j in range(17)]],1,rp,CO,.034) for i in range(5)]
    def f(t,u):
        S['tick'](t,3);FR['set'](t,1);[s.set(sag(i,t),k=1+.3*sin(t*2+i)) for i,s in enumerate(SL)];RP.t=t;A=t<1.75;v=max(0,t-1.75);P.sway(t,.03,4);pu=ss(1.90,2.15,t)
        use(a,0,0,0,-.55);pose(a,torso=(.04,0,0),head=(.02+.20*ss(.75,1.05,t)*(1-ss(2.2,2.6,t)),.05+.04*sin(t*2),.07*ss(1.3,1.7,t)));fst(a,1.22,6.9,-.55,lead=.1);hand(a,'R',lambda:T_(a,-.30,.66+.012*sin(t*3)-.05*bump(.9,1.2,t),1.16)()+V((-.10*pu,0,0)),(.5,-1,-.1));hand(a,'L',T_(a,.66,.05,.18),(1,-.5,-.2));mlook(a,eye=1.0+.35*ss(.9,1.15,t)-.25*ss(2.3,2.7,t),brow=-.35*ss(1,1.4,t),browY=.4+.6*ss(.9,1.15,t)-.3*ss(2.3,2.7,t),smile=lerp(.95,.10,ss(.9,1.3,t))+.35*ss(2.4,2.9,t),mouth=.10*bump(.9,1.5,t),lx=-.5,ly=-.6*ss(.75,1.0,t)*(1-ss(2.2,2.5,t)))
        use(n,0,0,0,.42);pose(n,torso=(.05+.06*bump(.5,1.2,t)-.12*pu,0,0),head=(-.02+.08*ss(.3,.6,t)*(1-ss(1.15,1.5,t)),.10*ss(1.2,1.6,t),.07*sin(t*4)+.06*ss(2.0,2.4,t)));fst(n,-1.02,7.2,.42,lead=.16);q=ss(.50,T1,t);hand(n,'R',lambda:T_(n,-.30,.78,.62)().lerp(LP.matrix_world.translation+V((-.12,-.02,-.20+.16*ss(.75,1.05,t))),1) if t<.88 else (LP.matrix_world.translation+V((-.12,-.02,-.10))).lerp(T_(n,-.52,.42+.03*sin(t*6),.62)(),ss(.88,1.18,t)),(1,-.6,-.2));hand(n,'L',lambda:T_(n,.42,.62,.62)().lerp(T_(n,.36,.60,.30)(),pu),(1,-.6,-.2))
        mlook(n,eye=1.05-.35*ss(2.3,2.6,t),brow=-.15,browY=.6,smile=.55+.5*ss(1.9,2.4,t),mouth=1.3*mv(71,t,.56),lx=.45*(1-.6*v),ly=-.35*bump(.3,1.5,t));tags(1,n,a)
        cam(t,1.75,lambda:LK((.10-t*.10,2.35,15.0-t*.45),(.08,2.92,6.9),41,-.03+.03*t,focus=(-.3,2.4,7.6),f=3.6),lambda:LK((.35-v*.20,2.35,13.8-v*.40),(.10,2.78,7.0),40,.04-.04*v,focus=(-.8,2.4,7.7),f=2.8))
    def lp(t):
        h=a['armRH'].matrix_world.translation;w=h+V((.16,.10,.02));s0=n['torso'].matrix_world@V((-.02,-.86,.50));q=ss(.45,T1,t);p=s0.lerp(w+V((-.42,0,0)),ss(0,.6,q)).lerp(w,ss(.5,1,q));d=(a['armRH'].matrix_world.to_3x3()@V((0,0,1)));M=Matrix.Translation(p)@(d.to_track_quat('Y','Z')).to_matrix().to_4x4();lie(LP,M@Matrix.Scale(1.12-.30*ss(T1+.05,T1+.35,t)-.12*ss(1.9,2.1,t),4));lie(CO,n['torso'].matrix_world@Matrix.Translation((.66,-.05,.10)))
    LATE.insert(0,lp) if 0 else LATE.append(lp);LATE.remove(RP.tk);LATE.append(RP.tk);return f
# 2 ---- over there
@shot(3.4)
def goal():
    S=depth5(far=-54,warm=1);ledge(1.6,far=1);SL=bridge(.5,12,step=1.66);SD=sides(.5);FR=far_ring(-25);n=ren();P=Pack5(n);s=serena();staffs(s);belt(n);belt(s);g=gork(shield=0);belt(g);kk(430,-3.0,4.4,7.2,fill=120);TD=(.95,2.35);DB=DUST(26,5,(0xc8bcd8,0xe8e0f0),.10,3);AN=anvil()
    def f(t,u):
        S['tick'](t,1);A=t<1.70;v=max(0,t-1.70);FR['set'](t,1+.25*ss(.6,1.2,t));P.sway(t,.03,4)
        for i,q in enumerate(SL):
            t0=2.35 if i==7 else 2.95 if i==4 else 99;r=ss(t0-.35,t0,t);q.set(sag(i,t)+drops(t,t0)+(.03*sin(t*60)*r if t<t0 else 0),red=r,rx=.5*max(0,t-t0),hid=t>t0+1.4)
        k=ss(.55,.95,t);use(s,0,0,0,.20 if A else PI-.25)
        if A:
            pose(s,torso=(.02,.08*sin(t*2)+.16*k,.03),head=(-.06+.04*sin(t*6),-.05-.34*k+.30*ss(1.25,1.6,t),.07*sin(t*2.6)));fst(s,-.42,4.3,.20);hand(s,'R',lambda:T_(s,-.80,.06,.36)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.42,.95,.62)().lerp(T_(s,1.06,1.38,-.28)(),k),(1,-.5,-.2));mlook(s,eye=1.0,brow=.2,browY=.45,smile=.80,mouth=1.15*mv(72,t,.56),lx=.15*k);use(n,0,40,0,0);use(g,3,40,0,0);tags(1,s);tags(0,n,g)
        else:
            pose(s,torso=(-.02,0,0),head=(-.10,-.10,.05*sin(t*3)));fst(s,1.85,3.6,PI+.30);hand(s,'R',lambda:T_(s,-.66,.46,.44)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.30,1.30+.03*sin(t*6),.92)(),(1,-.5,-.2));mlook(s,mouth=1.15*mv(72,t,.5));use(n,0,0,0,PI);pose(n,torso=(.05+.06*ss(.5,.9,v),0,0),head=(-.06+.16*ss(.6,.95,v),.10,.05*sin(t*3)));fst(n,-1.25,4.0,PI-.05);both(n,.56,.60,.42);mlook(n);use(g,0,0,0,PI);pose(g,torso=(0,0,0),head=(-.05,0,0));fst(g,-3.15,2.9,PI-.2);hand(g,'R',lambda:AP()+V((.40,-.05,.0)),(1,-.3,-.4));hand(g,'L',T_(g,.66,.1,.3),(1,-.5,-.2));mlook(g);tags(1,s,n);tags(0,g)
        skirtk(s,t);DB.tick(max(0,t-2.35)*1.4,0,-.8 if t>2.35 else -60,.5-7*1.66,1.4)
        cam(t,1.70,lambda:LK((.25-t*.12,2.35,11.2-t*.30),(.20,2.66,4),39,-.02+.02*t,focus=(-.3,2.4,4.8),f=3.4),lambda:LK((.20-v*.10,5.3+v*.15,14.6-v*1.2),(.0,1.75-.1*v,-4),44,.02-.02*v,focus=(0,1.5,-2-v*5),f=7))
    def AP():return T_(g,-.50,1.58,.10)()
    LATE.append(lambda t:lie(AN,Matrix.Translation(AP()+V((0,0,-.14)))@Matrix.Rotation(1.02,4,'Z')));return f
# 3 ---- tight is safe
@shot(2.6)
def tie():
    S=depth5(far=-54,warm=1);ledge(2.6,far=1);SL=bridge(1.5,11,step=1.66);SD=sides(1.5);FR=far_ring(-23);n=ren();P=Pack5(n);g=gork(shield=0);s=serena();l=livia();staffs(s);[belt(J) for J in(n,s,l,g)];kk(430,-3.0,4.4,7.0,fill=130);T0=.55;TT=(.55,1.20,1.85);R1=Rope5(lambda:g['knot'].matrix_world.translation+V((.0,-.10,.02)),lambda:n['armRH'].matrix_world.translation+V((.05,-.06,0)),sag=lambda:.02,r=.040);R2=Rope5(lambda:T_(g,.5,.30,.2)(),lambda:T_(s,-.4,.30,.3)(),sag=.34);R3=Rope5(lambda:T_(s,.4,.30,.2)(),lambda:T_(l,-.4,.30,.2)(),sag=.30);SW=[tball(.05,0,0,0,_rm('swt',0xbfe8ff,.05,emit=.5,alpha=.85),None,(1,1,1.3)) for _ in range(4)]
    def f(t,u):
        S['tick'](t,3);FR['set'](t,1);[q.set(sag(i,t)) for i,q in enumerate(SL)];P.sway(t,.05,6);pl=sum(bump(x-.22,x+.30,t) for x in TT);last=ss(1.80,1.95,t);sq=.06*ss(.5,.6,t)+.06*ss(1.15,1.25,t)+.08*ss(1.8,1.9,t)
        use(g,0,0,0,-.25);pose(g,torso=(.06*pl,0,.03*sin(t*9)*pl),head=(-.06-.12*last,.15*(1-last),.05*sin(t*5)));fst(g,1.05,6.6,-.25,lead=.1);g['torso'].scale=(1-sq*.6,1-sq*.6,1+sq*.9);[hand(g,sd,lambda q=q:T_(g,q*(.72+.10*pl),.62+.30*last+.1*pl,.42)(),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(g,eye=1.0+.5*pl+.35*last,brow=.3-.9*last,browY=.5+.7*last,smile=-.35,mouth=.10+.45*pl,ly=-.6*(1-last),lx=-.4*(1-last))
        use(n,0,0,0,.75);pose(n,torso=(.10-.42*pl,0,0),head=(-.04+.20*pl,.05,.06*sin(t*5)));fst(n,-1.02,7.5,.75,lead=.42);hand(n,'R',lambda:T_(n,-.14,.50+.05*pl,.78-.22*pl)(),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.14,.44+.05*pl,.86-.22*pl)(),(1,-.5,-.2));mlook(n,eye=1.0-.55*min(1,pl)+.1*last,brow=.35*min(1,pl)-.1,browY=.3+.4*last,smile=.2+.95*last,mouth=.10*min(1,pl)+.14*last,lx=.45)
        use(s,0,0,0,-.35);pose(s,torso=(.02,0,0),head=(.10,.14,.08*sin(t*3)));fst(s,2.62,3.9,-.35);hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.16,.52+.03*sin(t*12),.50)(),(1,-.6,-.2));mlook(s,eye=.8,brow=.35,browY=.3,smile=-.25,ly=-.6);skirtk(s,t);use(l,0,0,0,.25);pose(l,head=(.10,.20,0),torso=(.03,0,0));fst(l,-2.55,3.4,.35);both(l,.14,.50,.52);mlook(l,eye=.9,brow=-.6,browY=.6,smile=-.05,lx=.5,ly=-.3);skirtk(l,t);tags(1,n,g);tags(0,s,l)
        H=g['head'].matrix_world.translation
        for i,o in enumerate(SW):q=max(0,t-1.85);hide(o,q<=0 or q>.7);pos(o,H.x+(-1,-.7,.7,1)[i]*(.5+1.1*q),H.z+.55+1.4*q-3.0*q*q,-H.y+.2)
        LK((.30-u*.35,2.25,14.9-u*.75),(.02,2.72,6.6),42,-.03+.05*u,focus=(0,2.3,7.3),f=3.4)
    return f
# 4 ---- first, of course
@shot(2.6)
def tread():
    S=depth5(far=-54);ledge(4.6,wall=1);SL=bridge(6.0,5,vals=('700',),step=-1.62);SD=sides(6.0);s=serena();staffs(s);belt(s);n=ren();belt(n);P=Pack5(n);g=gork(shield=0);l=livia();kk(430,-3.0,4.6,7.4,fill=130,rc=(.74,.60,1));TF=1.05;TD=1.98;CR=Rope5(lambda:T_(s,0,.30,-.40)(),lambda:n['armRH'].matrix_world.translation,sag=.25);DB=DUST(34,6,(0xc8bcd8,0xe8e0f0,0xa898c8),.10,4)
    def f(t,u):
        S['tick'](t,4);A=t<1.45;v=max(0,t-1.45);r=ss(TF,TF+.45,t);d=min(2.05,1.9*t);fl=max(0,t-TD);sk=.035*sin(t*57)*ss(1.5,1.9,t)*(fl<=0);[q.set(sag(i,t)) for i,q in enumerate(SL)];SL[0].set(sk+drops(t,TD-.12,22)-.05*ss(TF,TF+.08,t),red=r,say=0 if t>TF+.10 else None,crack=t>1.55,rx=.9*fl,rz=.5*fl,hid=fl>1.0)
        use(s,0,0,0,0);y=0 if fl<.30 else drops(t,TD+.30,17);pose(s,torso=(-.04,.06*sin(t*5)*(t<1.2),0),head=(-.14*(1-ss(1.55,1.75,t))+.34*ss(1.55,1.75,t)-.30*ss(2.05,2.2,t),.10*sin(t*3)*(t<1.3),.05*sin(t*4)))
        if t<1.10:walk(s,-.05,3.95,0,d,L=.55,arms=.0)
        else:fst(s,-.05,6.0,0,y=y,lead=.1)
        up=ss(2.02,2.25,t);hand(s,'R',lambda:T_(s,-.72,.30,.40)().lerp(T_(s,-.95,1.45,.30)(),up),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.34,.96,.60)().lerp(T_(s,.66,.30,.40)(),ss(.7,1.0,t)).lerp(T_(s,.95,1.45,.30)(),up),(1,-.5,-.2));mlook(s,eye=lerp(.62,1.05,ss(1.45,1.6,t))+.5*ss(1.72,1.9,t),brow=.35-.9*ss(1.7,1.95,t),browY=.4+.8*ss(1.7,1.95,t),smile=1.0-1.5*ss(1.65,1.9,t),mouth=.08+.34*ss(1.95,2.1,t),ly=-.9*ss(1.5,1.65,t)*(1-ss(2.0,2.1,t)));skirtk(s,t,.1+.5*ss(2.28,2.5,t));tags(1,s)
        for J,x,z,y_ in((n,1.55,2.0,-.15),(g,-2.1,1.4,.25),(l,2.9,.8,-.3)):use(J,0,0,0,y_);pose(J,head=(-.02,.06*sin(t*2+x),0),torso=(.02+.08*ss(1.7,2,t),0,0));fst(J,x,z,y_);mlook(J,eye=1+.4*ss(1.2,1.5,t),browY=.4+.6*ss(1.2,1.5,t),smile=.2-.5*ss(1.2,1.5,t),mouth=.25*ss(1.7,1.9,t))
        both(n,.5,.62,.42);both(g,.66,.2,.35);both(l,.14,.6,.52);skirtk(l,t);tags(1 if A else 0,n,g);tags(0,l);P.sway(t,.03,4);DB.tick(max(0,t-TD+.1)*1.6,0,-.9 if t>TD-.1 else -60,6.0,1.3)
        cam(t,1.45,lambda:LK((.55-t*.20,1.05+.15*t,13.3-t*.30),(.02,1.95,5.6),44,.05-.04*t,focus=(0,1.6,6.6),f=4),lambda:LK((-.25+v*.15,2.45,12.8-v*.25),(0,2.10,5.9),44,-.04+.04*v,focus=(0,2.3,6.5),f=2.8))
    return f
# 5 ---- the rope holds
@shot(2.6)
def drop():
    S=depth5(far=-54);ledge(7.9,wall=1);n=ren();belt(n);P=Pack5(n);g=gork(shield=0);l=livia();s=serena(staff=1);belt(s);staffs(s);kk(430,-3.0,4.6,7.2,fill=130,rc=(.74,.60,1));T0=.30;T1=.95;DB=DUST(40,5,(0xd8ccc0,0xf0e8d8),.10,4);WN=blocky.Cubes(60,3.0,9,(0xe8e0ff,0xc8d8ff),5,.05,9);AN=anvil();pos(AN,-2.5,0,2.6)
    R1=Rope5(lambda:n['knot'].matrix_world.translation+V((0,-.08,0)),lambda:W(.06,.02,7.95) if R1.t<1.30 else T_(s,0,.30,-.35)(),sag=lambda:.35*(1-ss(T0-.05,T0+.04,R1.t)),r=.045);R1.t=0;R2=Rope5(lambda:W(.06,.02,7.95) if R1.t<1.30 else W(.0,6.5,5.9),lambda:W(.10,-5,8.35) if R1.t<1.30 else T_(s,0,.30,-.35)(),sag=0,r=.045);KL=KEY(0,(-2.6,-1.0,14.0),(0,-3.6,6))
    def f(t,u):
        S['tick'](t,4);R1.t=t;A=t<1.30;v=max(0,t-1.30);P.sway(t,.10,9);sl=ss(0,1,(t-T0)/(T1-T0));z=lerp(4.4,7.15,sl**.8);yk=math.exp(-max(0,t-T0)*3)*(t>T0);use(n,0,0,0,0);R1.on=A;R2.on=1
        pose(n,torso=(.05+.10*ss(0,T0,t)-.50*ss(T0,T0+.15,t)+.10*sin(t*31)*(t>T0)*.2,0,.04*sin(t*23)*(t>T0)),head=(.10-.05*ss(T0,T0+.1,t),.0,.05*sin(t*19)*(t>T0)));kx=ss(T0,T0+.14,t);fst(n,0,z-.55*kx,0,y=0,lead=.14);pos(n['root'],0,-.03-.34*kx,z-.55*kx);[foot(n,sd,(q*.34,.0,z+.18+.08*q),0,-.45*kx) for sd,q in(('R',-1),('L',1))]
        hand(n,'R',lambda:n['knot'].matrix_world.translation+V((-.03,-.30-.10*kx,.06)),(1,-.5,-.2));hand(n,'L',lambda:n['knot'].matrix_world.translation+V((.03,-.52-.10*kx,.02)),(1,-.5,-.2));mlook(n,eye=1.4-.95*kx*(1-ss(T1,T1+.2,t)),brow=.7*kx-.6*(1-kx)-1.0*ss(T1,T1+.2,t),browY=.9-.6*kx+.7*ss(T1,T1+.2,t),smile=-.5,mouth=.42,ly=-.6*ss(T1,T1+.2,t));tags(1 if A else 0,n)
        for J,x,z_,y_ in((g,-2.0,2.9,.3),(l,1.95,3.1,-.3)):rk=ss(.35,.9,t);use(J,0,0,0,y_);pose(J,torso=(.10*rk,0,.03*sin(t*9)),head=(-.02,-.2*(1 if x>0 else -1)*rk*-1,0));fst(J,x+.5*rk*(1 if x<0 else -1),z_+.9*rk,y_);[hand(J,sd,lambda J=J,q=q:T_(J,q*.60,.3,.4)().lerp(T_(J,q*.55,1.15+.1*sin(t*13),.75)(),rk),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(J,eye=1.45,brow=-.8,browY=1.2,smile=-.6,mouth=.36);tags(1 if A else 0,J)
        skirtk(l,t,.1);sw=.28*sin(v*3.3+.4);dp=-5.3;
        if A:use(s,0,-30,0,0)
        else:
            use(s,0,0,0,0);pose(s,torso=(.10,0,0),head=(-.22+.1*sin(t*9),.25*sin(t*4),.10*sin(t*6)),legL=(-.5+.55*sin(t*12),0,.22),legR=(-.5-.55*sin(t*12),0,-.22),knL=.7,knR=.7);pos(s['root'],-.05+sw*.9,dp+.10*math.exp(-v*3)*sin(v*18),6.0);rot(s['root'],.25,.35*sin(v*2.2),.34*sin(v*3.3+.4),'XYZ');hand(s,'L',lambda:T_(s,.95+.1*sin(t*13),1.15+.35*sin(t*14),.35)(),(1,-.4,-.2));hand(s,'R',lambda:T_(s,-.85,.9+.3*sin(t*12+1),.45)(),(-1,-.6,-.2));mlook(s,eye=1.5,brow=-.9,browY=1.3,smile=-.7,mouth=.46+.10*sin(t*17),ly=-.5)
        skirtk(s,t,.35);s['tag'].show(0,0 if A else 1);DB.tick(max(0,t-T0)*1.4,0,.1 if t>T0 and A else -60,z+.3,1.4);WN.tick(t*2.2,0,-11 if not A else -80,6.5,1);KL.data.energy=0 if A else 420;jt=.06*math.exp(-max(0,t-T0)*6)*sin(t*60)*(t>T0)
        cam(t,1.30,lambda:LK((.50-t*.25,1.35+jt,15.6-t*.4),(0,2.15+jt,6.2),44,.05-.05*t,focus=(0,2.0,7.0),f=3.6),lambda:LK((.45-v*.2,-2.1,13.4-v*.4),(0,-2.95,6),45,-.06+.08*v,focus=(0,-2.9,6.6),f=3.2))
    return f

def bank(edge=4.6,n_=5,cr=1):
    """the first bank seen from above the void: door behind, bridge coming at us. the middle stone of row one is gone"""
    S=depth5(far=-54);ledge(edge,wall=1);SL=bridge(edge+1.4+1.62,n_,step=-1.62);SD=sides(edge+1.4);S['SL']=SL;S['SD']=SD;S['ed']=edge;return S
def messy(s):
    """her long hair hangs in front of her face"""
    m=mat('hairSE2',0xb7a2e8,.55,.04);C=empty(s['head']);pos(C,0,.50,.50);R=random.Random(2)
    for i in range(7):x=-.44+i*.147;h=R.uniform(.72,1.02);G=empty(C);pos(G,x,0,.06+.02*(i%2));tb(.155,h,.09,m,0,-h/2+.04,0,.03,G,rz=R.uniform(-.06,.06));tb(.12,.3,.08,m,R.uniform(-.03,.03),-h-.02,.01,.03,G,rz=R.uniform(-.25,.25))
    return C
# 6 ---- she meant to
@shot(3.0)
def haul():
    S=bank(7.4,3);hide(S['SL'][0].G);n=ren();belt(n);P=Pack5(n);s=serena();belt(s);staffs(s);g=gork(shield=0);l=livia();a=alden3();kk(430,-3.0,4.6,9.4,fill=150,rc=(.74,.60,1));HR=messy(s);R1=Rope5(lambda:n['knot'].matrix_world.translation+V((0,-.08,0)),lambda:n['armRH'].matrix_world.translation if R1.t>1.35 else s['knot'].matrix_world.translation,sag=.02,r=.045);R1.t=0;DS=DUST(26,5,(0xd8ccc0,0xf0e8d8),.08,3)
    def f(t,u):
        S['tick'](t,4);R1.t=t;A=t<1.35;v=max(0,t-1.35);P.sway(t,.05,8);ph=t*7.4;pu=.5+.5*sin(ph);R1.on=A
        if A:
            k=1-(1-min(1,t/1.2))**1.6+.02*sin(ph*2);use(n,0,0,0,.25);pose(n,torso=(-.28+.20*pu,.08*sin(ph),0),head=(.16,0,.05*sin(ph)));fst(n,-.85,6.3,.25,lead=.36);RP=lambda q:n['knot'].matrix_world.translation.lerp(s['knot'].matrix_world.translation,q)
            hand(n,'R',lambda:RP(.20+.10*pu),(1,-.5,-.2));hand(n,'L',lambda:RP(.30-.10*pu),(1,-.5,-.2));mlook(n,eye=.75,brow=.8,smile=-.45,mouth=.34+.08*pu,ly=-.5,lx=.4)
            use(s,0,0,0,0);y=lerp(-4.0,-1.55,k);pose(s,torso=(.10,0,0),head=(.16,0,.08*sin(t*6)),legL=(-.25+.3*sin(t*8),0,.1),legR=(-.25-.3*sin(t*8),0,-.1),knL=.5,knR=.5);pos(s['root'],.95,y,8.2);rot(s['root'],.05,-.1,.10*sin(t*4),'XYZ');hand(s,'L',lambda:T_(s,.75,1.62,.15)(),(1,-.4,-.2));hand(s,'R',lambda:T_(s,-.72,.9+.1*sin(t*7),.45)(),(-1,-.6,-.2));mlook(s,eye=.5,brow=.4,smile=-.5,mouth=.1);rot(HR,.10*sin(t*6),0,0);DS.tick(t*1.2,.3,.1,7.4,1.3)
            for J,x,z,y_ in((g,2.5,3.9,-.2),(l,-3.0,3.6,.3)):use(J,0,0,0,y_);pose(J,head=(.04,.08*sin(t*3),0),torso=(.10,0,0));fst(J,x,z,y_);both(J,.5,1.05,.7);mlook(J,eye=1.3,browY=1,brow=-.6,smile=-.5,mouth=.3);tags(0,J)
            use(a,0,-40,0,0);tags(1,n);tags(0,s,a)
        else:
            to=ss(1.50,1.68,t)-.0;flip=ss(1.46,1.66,t);use(s,0,0,0,0);sitg(s,.10,6.2,0,t,back=.02+.10*bump(1.40,1.56,t)*0-.10*(1-flip)+.16*flip);P0=lambda:s['root'].matrix_world
            pose(s,torso=(.14-.26*flip,.05*sin(t*3),0),head=(.22-.46*flip+.10*ss(1.7,2.0,t)-.04*sin(t*9)*flip,.30*bump(1.44,1.72,t)-.10*ss(2.3,2.6,t),.10*bump(1.5,1.8,t)+.04*sin(t*5)),legL=(-1.42,0,.24),knL=.18,legR=(-1.36,0,-.26),knR=.30);hand(s,'L',lambda:T_(s,.50,.50,.62)().lerp(T_(s,.70,1.55,.30)(),bump(1.44,1.86,t)).lerp(T_(s,.20,.78,.66)(),ss(1.9,2.2,t)),(1,-.5,-.2));hand(s,'R',lambda:T_(s,-.74,.42,.40)(),(-1,-.6,-.2));mlook(s,eye=.95-.35*ss(2.3,2.6,t),brow=.65,browY=.45,smile=.05,mouth=1.25*mv(73,t,.56),ly=.25*flip,lx=-.5*ss(2.2,2.5,t));rot(HR,-.10+.10*sin(t*9)*(1-flip)-2.35*flip,0,0);HR.scale=(1,1,1-.55*flip)
            use(n,0,0,0,.30);pose(n,torso=(.34+.05*sin(t*8),0,0),head=(-.24,.1,.05*sin(t*4)));fst(n,-1.55,4.6,.30,lead=.2);hand(n,'R',lambda:T_(n,-.24,.06,.52)(),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.24,.06,.52)().lerp(T_(n,.52,.95,.72)(),ss(2.35,2.6,t)),(1,-.5,-.2));mlook(n,eye=.7-.4*ss(2.3,2.5,t),brow=-.3,smile=.55+.5*ss(2.2,2.5,t),mouth=.26+.06*sin(t*16),lx=.5)
            use(g,0,0,0,-.25);pose(g,torso=(.04,0,0),head=(.02,.10,0));fst(g,1.85,3.9,-.25);both(g,.66,.15,.35);mlook(g,eye=1.0-.5*ss(2.3,2.6,t),brow=.2,smile=.2,lx=-.5,ly=-.4);use(l,0,0,0,.3);fst(l,-3.1,3.3,.3);both(l,.14,.6,.52);pose(l,head=(.06,.1,0));mlook(l,eye=1,brow=-.5,smile=.1,lx=.5);use(a,0,-40,0,0);tags(1,s);tags(0,n,g,l,a);DS.tick(t,0,-60,0,1)
        skirtk(s,t,.18 if A else -.12);skirtk(l,t)
        cam(t,1.35,lambda:LK((.35-t*.15,1.6+.25*t,16.2-t*.4),(.05,1.45+.15*t,6.9),42,.04-.03*t,focus=(0,1.7,7.2),f=3.6),lambda:LK((-.16+v*.12,1.72,12.0-v*.35),(.04,1.78,6.2),38,-.03+.03*v,focus=(.1,1.7,6.9),f=2.6))
    return f
# 7 ---- the higher, the faster
@shot(3.9)
def rule():
    S=bank(4.6,4);SL,SD=S['SL'],S['SD'];g=gork(shield=0);l=livia();s=serena();staffs(s);n=ren();P=Pack5(n);[belt(J) for J in(g,l,s,n)];kk(430,-3.0,4.6,7.6,fill=150,rc=(.74,.60,1));TT,TD=.26,.52;DB=DUST(34,6,(0xc8bcd8,0xe8e0f0,0xa898c8),.10,4)
    def f(t,u):
        S['tick'](t,4);A=t<1.02;v=max(0,t-1.02);P.sway(t,.03,4);[q.set(sag(i,t),hid=False) for i,q in enumerate(SL)];r=ss(TT,TT+.14,t);fl=max(0,t-TD);SD[0].set((.03*sin(t*60)*r if fl<=0 else 0)+drops(t,TD,22),red=r,say=0 if t>TT+.04 else None,crack=t>TT+.08,rx=.8*fl,rz=-.6*fl,hid=fl>.9);SD[1].set(sag(9,t),hid=not A and False);DB.tick(max(0,t-TD)*1.6,-2.86,-.9 if t>TD else -60,6.0,1.3)
        if A:
            use(g,0,0,0,0);bk=ss(TD,TD+.22,t);pose(g,torso=(.16-.34*bk,0,.03*sin(t*9)),head=(.14-.10*bk,.0,.05*sin(t*6)));x0,z0=-2.86,3.75;pos(g['root'],x0,-.06,z0-.35*bk);rot(g['root'],0,0,0);dn=ss(.06,TT,t)*(1-bk);foot(g,'L',(x0+.36,.0,z0-.35),0,0);foot(g,'R',(x0-.36,.34*(1-dn)+.02-.0*dn,z0+.30+1.05*ss(0,.2,t)-.9*bk),0,-.25*(1-dn));[hand(g,sd,lambda q=q:T_(g,q*(.80+.15*bk),.55+.55*bk,.35)(),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(g,eye=.85+.7*bk,brow=.1-.9*bk,browY=.4+.9*bk,smile=-.2-.5*bk,mouth=.06+.42*bk,ly=-.85*(1-bk)-.3)
            use(l,0,0,0,-.5);pose(l,torso=(.10,0,0),head=(.10,-.10,0));fst(l,-1.0,2.4,-.5);both(l,.16,.75,.55);mlook(l,eye=1.25,brow=-.5,browY=.9,smile=-.3,mouth=max(.14*ss(TT,TD,t),1.2*mv(74,t,.5)),lx=-.6,ly=-.5);use(s,0,0,0,0);fst(s,-5.0,2.0,.3);both(s,.5,.5,.5);use(n,0,0,0,0);fst(n,1.6,2.2,-.3);both(n,.5,.6,.4);tags(1,g);tags(0,l,s,n)
        else:
            up=ss(1.9,2.15,t);dn=ss(2.75,3.0,t);use(l,0,0,0,-.05);pose(l,torso=(.02,.05*sin(t*3),0),head=(-.02+.05*sin(t*9)*.6,.10*sin(t*2.2)-.25*up*(1-dn),.05*sin(t*4)));fst(l,-.25,5.0+.15*up,-.05,lead=.14);hand(l,'L',lambda:T_(l,.20,.72,.62)().lerp(T_(l,.66,1.50,.35)(),up).lerp(T_(l,.52,.34,.80)()+V((0,0,.16*sin(t*14))),dn),(1,-.5,-.2));hand(l,'R',lambda:T_(l,-.20,.70,.62)().lerp(T_(l,-.34,.95,.66)(),up),(1,-.5,-.2));mlook(l,eye=1.15,brow=-.55,browY=.8,smile=-.15,mouth=1.25*mv(74,t,.56),lx=.3*up*(1-dn),ly=.5*up*(1-dn)-.3*dn)
            use(g,0,0,0,-.35);pose(g,torso=(.02,0,0),head=(-.12*up*(1-dn)+.10*dn,.12,.04*sin(t*3)));fst(g,1.30,3.0,-.35);both(g,.5,.80,.55);mlook(g,eye=1.15+.25*dn,brow=-.6,browY=.9,smile=-.45,mouth=.06+.25*dn,ly=.8*up*(1-dn)-.6*dn,lx=-.2);use(s,0,0,0,.35);pose(s,torso=(0,0,0),head=(-.12*up+.04,-.10,0));fst(s,-2.25,2.8,.35);hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.30,.95,.62)(),(1,-.5,-.2));mlook(s,eye=1.1,brow=-.3,browY=.8,smile=-.35,mouth=.12,ly=.7*up*(1-dn));use(n,0,-40,0,0);tags(1,l,g);tags(0,n,s)
        skirtk(l,t);skirtk(s,t)
        cam(t,1.02,lambda:LK((-1.6-t*.25,1.15+.15*t,12.2-t*.3),(-2.55,1.55,4.6),44,-.05+.05*t,focus=(-2.7,1.3,5.2),f=3.4),lambda:LK((.18-v*.12,2.30,11.6-v*.42),(-.05,2.72,4.8),40,.02-.02*v,focus=(-.25,2.5,5.6),f=2.8))
    return f
# 8 ---- his pan
@shot(2.6)
def pan():
    S=bank(4.6,5);SL,SD=S['SL'],S['SD'];hide(SD[0].G);n=ren();P=Pack5(n,hang=0);PN=P.pan;g=gork(shield=0);s=serena();l=livia();a=alden3();staffs(s);[belt(J) for J in(n,s,l,g)];kk(430,-3.0,4.6,7.6,fill=150,rc=(.74,.60,1));YW=-.446;X0,Z0=2.62,3.2;SP=blocky.Cubes(14,.5,.6,(0xffe08a,0xffffff),3,.035,6)
    def pth(t):                     # the pan rolls over the stones
        q=max(0,t-.42);d=1.9*q+1.15*q*q*.9 if t<2.6 else 0;return d
    def f(t,u):
        S['tick'](t,4);A=t<1.35;v=max(0,t-1.35);P.sway(t,.05,8);[q.set(sag(i,t)) for i,q in enumerate(SL)];SD[1].set(sag(9,t));SD[0].set(hid=True);tags(1 if A else 0,n)
        if A:
            sn=ss(.50,.66,t);use(n,0,0,0,0);pose(n,torso=(.04+.16*ss(.75,1.1,t),0,0),head=(.06+.16*ss(.6,.85,t),-.38*ss(.5,.72,t)*(1-ss(.9,1.15,t)),.05*sin(t*4)));fst(n,X0-.35,Z0,0,lead=.1+.3*ss(.95,1.3,t));[hand(n,sd,lambda q=q:T_(n,q*.52,.62,.42)().lerp(T_(n,q*.60,.9,.80)(),ss(.75,1.1,t)),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(n,eye=1.0+.45*ss(.6,.8,t),brow=-.5*ss(.6,.8,t),browY=.5+.6*ss(.6,.8,t),smile=.5-.5*sn,mouth=.05+.34*ss(.72,.9,t),lx=-.6*ss(.5,.7,t)*(1-ss(.85,1.1,t)),ly=-.6*ss(.5,.9,t))
        else:
            d=4.6*v+.5;use(n,0,0,0,YW);pose(n,head=(.02,0,.05*sin(t*9)));run(n,X0-.1,Z0+.6,YW,d,L=.78,lean=.34,arms=.0);hand(n,'L',lambda:T_(n,.42,.50,1.10+.05*sin(t*11))(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.46,.62+.1*sin(t*12),.9)(),(1,-.5,-.2));mlook(n,eye=1.2,brow=-.4,browY=.9,smile=.1,mouth=.36+.08*sin(t*13),ly=-.5)
        lk=ss(.8,1.05,t)
        for i,(J,x,z,y_) in enumerate(((g,-1.55,1.7,.2),(s,-3.55,2.5,.4),(l,.55,.9,.1),(a,3.9,1.2,-.3))):
            gr=ss(1.45+.1*i,1.75+.1*i,t);use(J,0,0,0,y_);pose(J,torso=(.02+.20*gr,0,0),head=(-.02,.14*lk*(1 if x<1 else -1),0));fst(J,x+.1*gr,z+.55*gr,y_,lead=.1+.25*gr);[hand(J,sd,lambda J=J,q=q:T_(J,q*.60,.25,.35)().lerp(T_(J,q*.34,1.02+.05*sin(t*15+i),.98)(),gr),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(J,eye=1+.5*gr,brow=-.7*gr,browY=.4+.9*gr,smile=.1-.6*gr,mouth=.05+.42*gr)
        tags(0,g,s,l,a);skirtk(s,t);skirtk(l,t)
        cam(t,1.35,lambda:LK((X0+.55-t*.25,1.55-.1*t,10.0-t*.25),(X0-.15,1.75-.35*ss(.4,.9,t),3.4),42,.05-.05*t,focus=(X0-.1,1.5,4.0),f=3.2),lambda:LK((-.50+v*.2,1.05+.1*v,14.4+v*.9),(.55-v*.3,1.55,6.4),45,-.05+.04*v,focus=(1.2-v*1.0,1.3,7.4+v*2.5),f=4.2))
    def tk(t):
        s=math.sin(YW);c=math.cos(YW)
        if t<.50:
            sw=1.0*ss(.16,.34,t)+.3*sin(t*22)*ss(.16,.3,t);M=P.R.matrix_world@Matrix.Translation(V((.72,0,.52-.10*ss(.3,.5,t))));p=M.translation;lie(PN.G,Matrix.Translation(p)@Matrix.Rotation(P2+.10*sin(t*9),4,'Y')@Matrix.Rotation(-sw*.5,4,'X')@Matrix.Scale(.82,4));SP.tick(t,0,-60,0,1);return
        q=min(1,(t-.50)/.24);b=abs(sin((t-.74)*7.5))*.22*math.exp(-(t-.74)*2.2) if t>.74 else 0;y=lerp(1.15,.33,q*q)+b;d=max(0,t-.74);d=2.1*d+1.35*d*d;x=X0+.55-.25*0+s*d;z=Z0+.15+c*d;a_=d/.33
        M=Matrix.Translation(W(x,y,z))@Matrix.Rotation(YW,4,'Z')@Matrix.Rotation(P2,4,'Y')@Matrix.Rotation(-a_ if 0 else a_,4,'Z')@Matrix.Scale(.90,4);lie(PN.G,M);SP.tick(max(0,t-.74)*3,x if t<.95 else 0,.05 if .74<t<1.1 else -60,z,1)
    LATE.append(tk);return f
# 9 ---- it did not fall
@shot(2.8)
def zero():
    S=depth5(far=-54);ledge(-1.2,wall=1);SL=bridge(.2+1.62,7,vals=('?',),step=-1.62);SD=sides(.2);hide(SD[0].G);n=ren();belt(n);P=Pack5(n,hang=0);PN=P.pan;g=gork(shield=0);s=serena();l=livia();a=alden3();staffs(s);[belt(J) for J in(s,l,g)];KX=kk(430,-3.0,4.6,9.0,fill=150,rc=(.74,.60,1));C=SL[3];zc=C.z;WL_=LT_(60,(0,.6,zc+1.6),(0,1.4,zc),(.5,.8,1),.8);KEY(300,(-3,5,4),(0,2,-3))
    def f(t,u):
        S['tick'](t,6);A=t<1.35;v=max(0,t-1.35);P.sway(t,.03,5);tp=bump(.50,.80,t)+bump(.86,1.12,t);[q.set(sag(i,t)*.3) for i,q in enumerate(SL)];fk=.5+.5*math.copysign(1,sin(t*26+sin(t*9)*3));on=1 if t<.16 else fk if t<.55 else (1 if .55<t<1.25 else 0);C.set(-.05*bump(.62,.80,t)-.05*bump(.98,1.14,t),say=0 if on and t<1.25 else None,k=(1.9*on+.1) if t<1.25 else .12)
        use(n,0,0,0,0);pose(n,torso=(.05+.08*(1-ss(1.15,1.35,t)),0,0),head=(.30*(1-ss(1.18,1.38,t))-.05*ss(1.3,1.5,t),.10*sin(t*2)*(t>1.3),.14*ss(1.45,1.7,t)));hh=.30*bump(.56,.80,t)+.34*bump(.92,1.13,t);pos(n['root'],0,-.02,zc-.1);rot(n['root'],0,0,0);foot(n,'L',(.26,0,zc-.1),0,0);foot(n,'R',(-.27,hh,zc+.05+.1*hh),0,-.4*hh);hand(n,'L',lambda:T_(n,.86,.50+.02*sin(t*3),.50)(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.62,.18,.42)().lerp(T_(n,-.46,1.34+.03*sin(t*18),.20)(),ss(1.45,1.72,t)*(1-0)),(1,-.5,-.2));mlook(n,eye=1.0+.25*bump(.1,1.3,t),brow=-.2,browY=.7,smile=.15+.75*ss(1.4,1.7,t),mouth=max(1.35*mv(75,t,.58),.10*bump(.3,1.2,t)),ly=-.85*(1-ss(1.18,1.38,t)))
        for i,(J,x,z,y_) in enumerate(((g,1.75,-3.0,-.15),(s,-1.95,-2.7,.2),(l,-.62,-4.3,.05),(a,3.1,-4.0,-.3))):
            use(J,0,0,0,y_);j=ss(1.5+.08*i,1.72+.08*i,t);pose(J,torso=(.10,0,0),head=(.02-.06*j,.03*sin(t*3+i),0));fst(J,x,z,y_,lead=.15);[hand(J,sd,lambda J=J,q=q:T_(J,q*.50,.95,.80)().lerp(T_(J,q*.66,.10,.35)(),j),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(J,eye=1.45,brow=-.5,browY=1.2,smile=-.25 if J is not a else .3,mouth=(.62*j if J is not a else .03)+.02)
        tags(1,n);tags(0 if A else 1,g,s);tags(0,l,a);skirtk(s,t);skirtk(l,t)
        cam(t,1.35,lambda:LK((.32-t*.14,.72+.20*t,zc+6.0-t*.2),(.0,1.02+.14*t,zc),40,-.04+.03*t,focus=(0,.9,zc+.6),f=3.4),lambda:LK((.30-v*.16,2.15,zc+6.3-v*.35),(.06,2.42,zc),40,.03-.03*v,focus=(0,2.4,zc+.6),f=4.6))
    LATE.append(lambda t:lie(PN.G,Matrix.Translation(n['armLH'].matrix_world.translation+V((0,-.06,0)))@Matrix.Rotation(.16+.06*sin(t*5),4,'Y')@Matrix.Translation(V((0,0,.72)))@Matrix.Rotation(P2,4,'Y')@Matrix.Rotation(P2,4,'X')@Matrix.Scale(.84,4)));return f
# 10 --- then I will deliver you
@shot(2.6)
def offer():
    S=depth5(far=-54);ledge(7.2,wall=1);n=ren();belt(n);P=Pack5(n,lan=0);P.pan.G.scale=(0,)*3;P.hang=0;hide(P.pan.G);g=gork(shield=0);s=serena();l=livia();a=alden3();staffs(s);[belt(J) for J in(s,l,g)];kk(430,-3.0,4.6,9.0,fill=150,rc=(.74,.60,1));KEY(300,(-3,5,8),(0,2,2))
    def f(t,u):
        S['tick'](t,4);A=t<1.25;v=max(0,t-1.25);e=ss(.08,.58,t);b=.10*math.exp(-max(0,t-.58)*7)*sin(t*30)*(t>.58);an=PI*e;cr=ss(1.28,1.55,t);pt=bump(1.50,1.72,t)+bump(1.74,1.96,t)+bump(1.98,2.20,t)
        use(n,0,0,0,0);pose(n,torso=(.04+.06*bump(.5,.8,t)+.30*cr,.35*bump(.0,.55,t)*-1,0),head=(-.03-.26*cr,.12*sin(t*3)+.46*cr*(1-ss(2.1,2.4,t)),.07*sin(t*4)+.08*cr));fst(n,0,6.3-.25*cr,0,lead=.12+.22*cr,y=0)
        hand(n,'R',lambda:T_(n,-.50,.62,.55)().lerp(T_(n,-.42,.60,-.42)()+V((0,.16*(1-pt)*1,0)),ss(1.28,1.48,t)),(1,-.2,-.6));hand(n,'L',lambda:T_(n,.50,.62,.55)().lerp(T_(n,.56,.20,.62)(),cr),(1,-.5,-.2));mlook(n,eye=1.05-.35*ss(2.0,2.3,t),brow=.05,browY=.6,smile=1.05,mouth=1.35*mv(76,t,.58),lx=.6*cr*(1-ss(2.1,2.4,t)))
        P.R.location=V((.95*sin(an)*1.0,-.55*(math.cos(an)*-1)*1.0,-.05+.16*sin(an)-.36*e+b*.3));P.R.rotation_mode='XYZ';P.R.rotation_euler=(0,.15*sin(an),an*1.0);q=1-.26*e;P.R.scale=(q,q,q)
        for i,(J,x,z,y_) in enumerate(((g,1.55,3.4,-.15),(s,-1.50,3.5,.15),(l,-3.0,2.5,.25),(a,3.3,2.2,-.3))):
            j=ss(1.62+.10*i,1.90+.10*i,t);use(J,0,0,0,y_);pose(J,torso=(.02-.08*j,0,0),head=(-.02+.04*j,(.20 if x<0 else -.20)*(.5+.5*sin(t*2+i))*j,.05*sin(t*3+i)));fst(J,x,z,y_,lead=.1);[hand(J,sd,lambda J=J,q=q:T_(J,q*.64,.15,.35)().lerp(T_(J,q*.30,.98,.66)(),j if J in(g,l) else 0),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(J,**(dict(eye=1+.5*j,brow=-.8*j,browY=.5+.8*j,smile=-.3*j,mouth=.05+.30*j) if J is g else dict(eye=1-.5*j,brow=.7*j,browY=.4,smile=.1-.6*j,mouth=.04) if J is s else dict(eye=1,brow=-.8*j,browY=.7,smile=.1-.3*j) if J is l else dict(eye=1,brow=0,smile=.7)))
        hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));skirtk(s,t);skirtk(l,t);tags(1,n,g,s);tags(0,l,a)
        cam(t,1.25,lambda:LK((.28-t*.14,2.25,12.4-t*.3),(.05,2.38,6.3),39,-.03+.03*t,focus=(0,2.3,7.0),f=3.0),lambda:LK((-.40+v*.16,2.15,13.9-v*.5),(.02,2.05,5.0),42,.04-.03*v,focus=(0,2.0,6.4),f=5))
    return f
