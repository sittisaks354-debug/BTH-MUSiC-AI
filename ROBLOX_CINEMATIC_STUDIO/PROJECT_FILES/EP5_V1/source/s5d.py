"""EP.5 last part: the hand, the letting go, the long fall, the dark, the orange light."""
import sys
from s5c import *
from s5c import _rm
from s4c import note
from shots4 import prone
sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep06');from world6 import Tueng,top6
# 28 --- nine hundred and ninety nine
@shot(2.2)
def nine():
    S=hallow(pil=lambda x,z:1);L=S['L'];n=ren();P=Pack5(n);belt(n);a=alden3();crewkey(.6,400);RL=LT_(0,(.2,.3,2.1),(.1,1.6,.6),(1,.20,.12),.8);TS,TD=.52,1.50;DS=DUST(70,6,(0xe8dcc8,0xffb8a0,0xb8a8c8),.11,6);SH=blocky.Cubes(40,1.4,1.2,(0xffc870,0xff6a4a),5,.06,7);M_=lambda t,y=0:W(.06,1.50+y+.01*sin(t*2),1.05)
    def f(t,u):
        S['tick'](t,-1);S['W']['set'](t,1+.4*ss(TS,1,t));r=ss(TS,TS+.18,t);fl=max(0,t-TD);vb=.03*sin(t*63)*r*(fl<=0);L.set(vb+drops(t,TD,19),vb*.4+.35*fl,.3*fl,red=r,k=1+.5*r,crack=t>TS+.25);S['say'](1 if TS+.05<t<TD+.05 else None);RL.data.energy=230*r*(1-.6*ss(TD,TD+.2,t));DS.tick(max(0,t-TD+.1)*1.5,0,.0 if t>TD-.1 else -60,.1,1.7);SH.tick(max(0,t-TS)*1.6,.55,.05 if t>TS else -60,.9,1)
        yn=drops(t,TD+.06,13);P.sway(t,.05+.2*(fl>0),12);use(n,0,0,0,.42);pose(n,torso=(.04,0,vb),head=(-.03+.20*ss(TS+.1,TS+.35,t)-.34*ss(TD,TD+.12,t),.06,vb),legL=(0,0,0));fst(n,-.66,.15,.42,lead=.1,y=yn+vb*.5) if fl<.07 else pos(n['root'],-.66,yn,.15);hand(n,'L',lambda:V(M_(t,yn*.35))+V((-.16,0,0)),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.62,.14,.25)().lerp(T_(n,-.95,1.3,.3)(),ss(TS+.2,TS+.5,t)),(1,-.5,-.2));mlook(n,eye=.95+.6*ss(TS+.1,TS+.3,t),brow=-.3-.5*r,browY=.6+.6*r,smile=.65-1.2*r,mouth=.05+.42*r,ly=-.8*ss(TS+.05,TS+.25,t)*(1-ss(TD,TD+.1,t)),lx=.4)
        st=ss(.05,TS,t);zk=ss(TD-.1,TD+.35,t);use(a,0,0,0,-.55);pose(a,torso=(.06+.5*zk,0,0),head=(.02-.1*zk,.05,0));ax,az=1.42,1.35;pos(a['root'],ax-.14*st+.1*zk,-.04-.30*zk,az-.25*st+.45*zk);rot(a['root'],0,-.55,0);foot(a,'L',(ax+.42,0,az+.32),-.55,0);foot(a,'R',(lerp(ax-.20,.86,st)+.35*zk,.26*bump(.05,TS,t),lerp(az+.1,.78,st)+.75*zk),-.55,-.25*bump(.05,TS,t));hand(a,'R',lambda:V(M_(t,yn*.35))+V((.17,0,0)),(1,-.5,-.2));hand(a,'L',T_(a,.66,.10,.20),(1,-.5,-.2));mlook(a,eye=.8,brow=-.5,browY=.5,smile=-.15,mouth=.02,lx=-.4,ly=-.5);tags(1,a,n)
        LK((.85-.55*u,.95+.35*u,7.6-.5*u),(.18,1.62-.25*zk,.6),44,-.06+.07*u,focus=(.3,1.2,1.0),f=3.2)
    return f
# ---------------------------------------------------------------- the edge
GX,GZ,GY=-.10,.72,-.66
def edge5(up=1):
    """the front half of the island is gone. a broken lip of rock at z=0, the ring behind it, nothing below"""
    S=depth5(far=-44,z1=-38,x0=8.2,warm=1,fl=0);H_=halo(-10.5,4.6,6.2);fl=pbr('ifl','cobblestone_floor_04',2.6,0xd0c6cc,world=1,val=1.18,mix=.22,nor=1.5);rk=AR2();R=random.Random(12);gl=_rm('ig5',0xffcf70,.3,emit=1.1)
    tb(17,1.0,12,fl,0,-.52,-6.25,.12);tb(15.5,22,11,AR(),0,-12,-6.6,.5,taper=(.75,.8))
    for i in range(15):x=-7+i;q=R.uniform(.55,1.05);tb(q*1.35,q*1.0,q*1.0,rk,x+R.uniform(-.2,.2),-.50-.15*q,-.32+R.uniform(-.1,.06),.15*q,None,R.uniform(-.2,.2),R.uniform(0,3),R.uniform(-.2,.2),taper=(.85,.85))
    for i in range(26):x=R.uniform(-5.5,5.5);y=R.uniform(-9,-1.5);q=R.uniform(.7,1.9);tb(q*1.4,q,q*.9,rk,x,y,-1.35-.02*y*-1+R.uniform(-.2,.25),.2*q,None,R.uniform(-.3,.3),R.uniform(0,3),R.uniform(-.3,.3),taper=(.8,.8))
    for q,b in((5.4,.035),(7.4,.035)):ttube([(q*math.cos(a),.012,-.35-q*math.sin(a)*.95) for a in[i*PI/24 for i in range(25)]],1,gl,None,b)
    [crystals(x,-3.2+.4*i,-1.0,1.0,i%2,i+3) for i,x in enumerate((-3.4,3.2,-4.6,4.4))];S['W']=wishring(-8.5,3.9,3.1);S['WD']=blocky.Cubes(70,3.2,8,(0xe8e0ff,0xffe2b0,0xc8d8ff),9,.045,12);_t=S['tick'];S['tick']=lambda t,z=1,v=1.5:(_t(t,z,v),H_(t),S['WD'].tick(t*1.6,0,-4,1,1));return S
def hangs(n,t,sw=.05,w=1.7,y=0,**k):
    """he hangs from his left hand. the whole body swings round that point"""
    a=sw*sin(t*w)+.03;use(n,0,0,0,0);k_=n['root'].scale[2];pose(n,torso=(-.05,0,.10+.3*a),head=(-.50+k.pop('hx',0),.20+k.pop('hy',0),-.16+k.pop('hz',0)),legL=(.10+.14*sin(t*w+.6),0,.06),legR=(-.10+.16*sin(t*w+.2),0,-.10),knL=.30+.1*sin(t*w),knR=.18+.1*sin(t*w+1));G=V(W(GX,GY+y,GZ));L_=3.05*k_;dx=-.62*k_;x=G.x+dx*math.cos(a)+L_*math.sin(a)*-1*-1;pos(n['root'],G.x+dx+L_*math.sin(a),GY+y-L_*math.cos(a),GZ+.02);rot(n['root'],0,0,a,'XYZ');hand(n,'L',lambda:G+V((.03,0,.07)),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.80,.10+.05*sin(t*3),.20)(),(1,-.5,-.2));mlook(n,**k)
def reach(a,t,y=0,**k):
    """Alden on his belly at the lip, one arm down"""
    s_=a['root'].scale[2];prone(a,.66,.34+k.pop('by',0),-2.02*s_+.50,0,t,p=1.60);pose(a,torso=(-.10,0,.02*sin(t*2)),head=(-.92+k.pop('hx',0),k.pop('hy',-.16),k.pop('hz',0)+.02*sin(t*2.2)),legL=(.1,0,.1),knL=.2,legR=(.1,0,-.1),knR=.16);G=V(W(GX,GY+y,GZ));hand(a,'R',lambda:G+V((.02,0,.20)),(1,-.2,.3));hand(a,'L',V(W(1.66,.16,.12)),(1,.1,.6));mlook(a,**k)
class Grip5:
    """glove fingers that close over the front of the smaller hand. ks: 1 closed .. 0 open, one number per finger"""
    def __init__(s,a,n):
        m=_rm('glv5',0xe8ecf6,.6);g=GD();s.a,s.n=a,n;s.ks=[1]*4;s.F=[];s.opn=1.55;s.fan=0;s.B=None
        for i in range(4):p=tb(.112,.27,.13,m,0,-.125,0,.045,empty());q=tb(.105,.22,.12,m,0,-.10,0,.045,empty());s.F.append((p.parent,q.parent))
        s.T=tb(.13,.34,.14,m,0,-.14,0,.05,empty()).parent;LATE.append(s.tk)
    def tk(s,t):
        H=s.a['armRH'].matrix_world.translation;R_=s.n['armLH'].matrix_world.translation;sc=s.a['armRH'].scale[0]
        for i,((p,q),k) in enumerate(zip(s.F,s.ks)):
            M=Matrix.Translation(H+V((-.172+.115*i,-.265,-.07)))@Matrix.Rotation(s.fan*(i-1.1)*(1-k),4,'Y')@Matrix.Rotation(-.10+s.opn*(1-k),4,'X')@Matrix.Scale(sc,4);lie(p,M);lie(q,M@Matrix.Translation(V((0,0,-.245)))@Matrix.Rotation(.34*k+.25*(1-k),4,'X'))
        if s.B:lie(s.B,Matrix.Translation(H+V((.0,-.16,-.06)))@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(sc,4))
        k=s.ks[0];lie(s.T,Matrix.Translation(H+V((-.25,-.09,-.05)))@Matrix.Rotation(-.10+.9*(1-k),4,'Y'))
# 29 --- one hand
@shot(2.8)
def catch():
    S=edge5();n=ren();P=Pack5(n);belt(n);a=alden3();FG=Grip5(a,n);N=note();kk(430,-3.0,4.8,6.5,ty=-.2,fill=330,rc=(1,.80,.46));KEY(260,(3,-3,8),(0,-2,0));DB=DUST(50,8,(0xd8ccc0,0xf0e8d8,0xb8a8c8),.11,6)
    def f(t,u):
        S['tick'](t);S['W']['set'](t,1);A=t<1.35;v=max(0,t-1.35);j=math.exp(-t*4)*sin(t*26);DB.tick(t*1.4+.2,0,-.3,.6,1.6);P.sway(t,.16*math.exp(-t*1.2)+.05,8)
        hangs(n,t,.20*math.exp(-t*.7)+.05,2.6,y=.10*j,eye=1.45-.2*ss(1.6,2.2,t),brow=-.8,browY=1.2,smile=-.55,mouth=.42*(1-.6*ss(1.2,2.0,t)),hx=.10*j+.10*ss(1.7,2.1,t),hy=-.30*ss(1.65,2.0,t),lx=-.3-.4*ss(1.65,2.0,t),ly=.5-.6*ss(1.65,2.0,t));n['legs']=0
        reach(a,t,y=.10*j,by=.06*j,eye=1.05,brow=-.4,browY=.7,smile=-.25,mouth=.22*(1-ss(.5,1.0,t)),ly=-.7,lx=-.4);tags(1,n,a)
        cam(t,1.35,lambda:LK((.9-t*.35,-.55+.1*t,9.6-t*.4),(.05,-.75,.4),47,.07-.06*t,focus=(0,-.8,1.2),f=4),lambda:LK((.10-v*.10,-.55,7.4-v*.35),(-.42,-1.42,.9),41,-.04+.03*v,focus=(-.5,-1.5,1.5),f=2.6))
    def tk(t):
        q=(t-1.25)/1.6;hide(N,q<0)
        if q<0:return
        x=lerp(-2.0,.55,q)+.08*sin(t*5);y=lerp(-3.1,-2.35,q)+.08*sin(t*4);M=Matrix.Translation(W(x,y,2.55))@Matrix.Rotation(.18*sin(t*3.4),4,'Z')@Matrix.Rotation(P2*0+.22*sin(t*4.2+1),4,'X')@Matrix.Rotation(-.16+.14*sin(t*3),4,'Y');lie(N,M@Matrix.Scale(.86,4))
    LATE.append(tk);return f
# 30 --- would you be angry
@shot(4.6)
def ask():
    S=edge5();n=ren();P=Pack5(n);belt(n);a=alden3();FG=Grip5(a,n);kk(390,-3.0,4.4,6.5,ty=0,fill=330,rc=(1,.80,.46));K2=KEY(150,(1.5,-2.6,6),(.4,.2,.5))
    def f(t,u):
        S['tick'](t);S['W']['set'](t,1);A=t<2.20;v=max(0,t-2.2);P.sway(t,.05,4);lk=1-ss(2.9,3.4,t)*.0;m_=max(1.3*mv(88,t,.52),1.3*mv(89,t,.52))
        reach(a,t,eye=.92-.22*ss(3.5,4.2,t),brow=-.9,browY=.75+.15*ss(2.2,2.8,t),smile=-.40+.12*ss(4.0,4.5,t),mouth=m_,ly=-.8,lx=-.35,wet=.5+.5*ss(1.6,2.6,t),hx=.06*ss(1.5,1.9,t)-.04*ss(2.2,2.5,t),hy=-.16+.10*bump(1.4,2.3,t),hz=.05*ss(2.3,3.0,t));hangs(n,t,.05,1.7,eye=1.15,brow=-.6+.3*ss(3.3,4.0,t),browY=.9,smile=-.1+.45*ss(3.8,4.5,t),mouth=.05,ly=.55,lx=.15);tags(0 if A else 1,n);tags(1,a)
        cam(t,2.20,lambda:LK((-.20+t*.08,-.62+.05*t,6.0-t*.22),(.52,.34,.3),35,-.06+.02*t,focus=(.5,.25,1.1),f=2.0),lambda:LK((-.95+v*.18,-.10,7.9-v*.36),(.08,-.62,.7),42,.05-.03*v,focus=(.2,-.3,1.1),f=3.0))
    return f
# 31 --- thank you for the curry
@shot(4.6)
def thanks():
    S=edge5();n=ren();P=Pack5(n);belt(n);a=alden3();FG=Grip5(a,n);KEY(420,(-2.2,3.4,5.4),(-.5,-1.6,1));WG=LT_(150,(1.6,1.6,3.6),(-.5,-1.6,1),(1,.78,.45),1.0);RM=LAY(rl((1.5,-3.5,-.6),(-.6,-1.6,1),260,(.66,.56,1),1.4));_m=_rm('tear5',0xaedcff,.03,emit=.45,alpha=.85);from s4b import tear;TR=[tear(.045,_m) for _ in range(2)]
    def f(t,u):
        S['tick'](t);S['W']['set'](t,1);A=t<2.55;v=max(0,t-2.55);P.sway(t,.05,4);m_=max(1.3*mv(90,t,.54),1.3*mv(91,t,.54));hangs(n,t,.05,1.7,eye=1.0-.72*ss(2.7,3.0,t)*(1-ss(3.9,4.2,t)*.6),brow=-.95,browY=.9,smile=.35+.70*ss(.1,.5,t),mouth=m_,ly=.55,lx=.2,wet=1,hx=-.06+.06*sin(t*2.1),hy=.02,hz=.05*sin(t*1.5)+.05*ss(2.6,3.0,t));reach(a,t,eye=.9,brow=-.9,browY=.8,smile=-.5,ly=-.8,lx=-.35,wet=1);tags(1 if A else 0,n);tags(0,a)
        cam(t,2.55,lambda:LK((.30-t*.06,1.30-.04*t,4.9-t*.10),(-.48,-1.66,1.0),44,.05-.02*t,focus=(-.55,-1.2,1.5),f=2.2),lambda:LK((-.02-v*.06,.10-.05*v,4.55-v*.14),(-.58,-1.48,1.1),36,-.03+.02*v,focus=(-.6,-1.3,1.6),f=1.9))
    def tk(t):
        H=n['head'].matrix_world
        for i,o in enumerate(TR):
            q=(t*.55+i*.5)%1.15;hide(o,q>1 or t<.5);p=H@V(((-1,1)[i]*.21,-.54,-.02-.33*min(1,q/.7)))
            if q>.7:p=p+V((0,-.03,-5*(q-.7)**2))
            lie(o,Matrix.Translation(p)@Matrix.Scale(ss(0,.18,q),4))
    LATE.append(tk);return f
SQ5=(.34,.80,1.26)
def handset():
    """the two hands, close: his glove round the smaller hand"""
    S=edge5();n=ren();P=Pack5(n);belt(n);a=alden3();F=Grip5(a,n);return S,n,P,a,F
def curl(F,ks):F.ks=list(ks)
# 32 --- once, twice, three times
@shot(4.0)
def squeeze():
    S,n,P,a,F=handset();kk(390,-3.0,4.4,6.5,ty=0,fill=330,rc=(1,.80,.46));KH=KEY(170,(-1.6,.9,4.2),(GX,GY,GZ));K2=KEY(150,(1.5,-2.6,6),(.4,.2,.5));SP=blocky.Cubes(26,.35,.5,(0xffe2a0,0xffffff),5,.018,7);_m=_rm('tear5',0xaedcff,.03,emit=.45,alpha=.85);from s4b import tear;TR=[tear(.055,_m) for _ in range(2)];WL=blocky.Cubes(90,2.2,3.0,(0xe8e0ff,0xffffff,0xc8d8ff),4,.03,26)
    def f(t,u):
        S['tick'](t,1,4);S['W']['set'](t,1);WL.tick(t*2.6,0,-1.2,1.4,1);A=t<1.65;v=max(0,t-1.65);sq=sum(bump(x-.16,x+.20,t) for x in SQ5);P.sway(t,.05,4)
        reach(a,t,by=.03*sq,eye=.95-.45*ss(1.8,2.3,t)-.3*ss(3.4,3.9,t),brow=-1.0,browY=.8,smile=-.55,mouth=1.3*mv(92,t,.52),ly=-.8,lx=-.35,wet=1,hx=.05*ss(2.9,3.4,t),hz=.03*sin(t*9)*.5);hangs(n,t,.04,1.7,y=.035*sq,eye=1.2,brow=-.5,browY=.9,smile=.15,mouth=.06,ly=.55,lx=.15);curl(F,[.90+.10*sq]*4);a['armRH'].scale=(1+.07*sq,1+.07*sq,1-.10*sq);SP.tick((t%.46)*1.6,GX,-1.0,GZ+.2,1) if sq>.05 else SP.tick(0,0,-60,0,1);tags(0,n);tags(0 if A else 1,a)
        cam(t,1.65,lambda:LK((-.42+t*.10,GY+.34,3.55-t*.14),(GX+.04,GY+.02,GZ),38,.05-.03*t,focus=(GX,GY,GZ+.3),f=1.9),lambda:LK((-.14+v*.06,-.75+.04*v,5.9-v*.26),(.48,.12,.3),37,-.05+.02*v,focus=(.55,.25,1.1),f=1.9))
    def tk(t):
        H=a['head'].matrix_world
        for i,o in enumerate(TR):
            q=(t-2.1-i*.75)/1.0;hide(o,not 0<=q<1);p=H@V(((1,-1)[i]*.21,-.54,-.02-.10*min(1,q/.45)))
            if q>.45:p=p+V((0,-.10,-6.5*(q-.45)**2))
            lie(o,Matrix.Translation(p)@Matrix.Scale(ss(0,.18,q)*max(.001,1-ss(.9,1,q)),4))
    LATE.append(tk);return f
# 33 --- one finger after another
@shot(2.6)
def letgo():
    S,n,P,a,F=handset();F.opn=.86;F.fan=-.16;F.B=tb(.49,.17,.30,_rm('glv5',0xe8ecf6,.6),0,0,0,.06,empty()).parent;kk(390,-3.0,4.4,6.5,ty=0,fill=330,rc=(1,.80,.46));KH=KEY(170,(-1.6,.9,4.2),(GX,GY,GZ));K3=KEY(300,(-2.5,5,5),(0,-5,1.5));TF=1.14
    def f(t,u):
        S['tick'](t,1,4);S['W']['set'](t,1);A=t<1.20;v=max(0,t-1.20);q=max(0,t-TF);y=-.20*ss(.25,TF,t)*.55-.5*9*q*q;ks=[.95*(1-ss(.16+.22*i,.38+.22*i,t)) for i in range(4)][::-1];curl(F,ks);P.sway(t,.12,6)
        reach(a,t,eye=.55,brow=-1.0,browY=.8,smile=-.6,mouth=.06,ly=-.9,lx=-.35,wet=1);hand(a,'R',lambda:V(W(GX,GY,GZ))+V((.02,0,.20)),(1,-.2,.3))
        if A:hangs(n,t,.03,1.7,y=y,eye=1.2,brow=-.6,browY=1,smile=0,mouth=.1,ly=.5)
        else:
            use(n,0,0,0,0);e=ss(0,1.2,v);pose(n,torso=(-.15,0,.05*sin(t*4)),head=(-.30,.05,0),legL=(-.55+.2*sin(t*6),0,.16),legR=(-.25+.2*sin(t*6+1),0,-.16),knL=.7,knR=.5);pos(n['root'],-.70,-3.72+y*.86,GZ+.1+2.0*e);rot(n['root'],-.75*e,0,.16*e,'XYZ');hand(n,'L',lambda:T_(n,.42,2.05,.55)(),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-1.15,1.2+.1*sin(t*9),.3)(),(1,-.5,-.2));mlook(n,eye=1.45,brow=-.9,browY=1.2,smile=-.1,mouth=.34,ly=.4,wet=1)
        tags(0,n,a)
        cam(t,1.20,lambda:LK((-.40+t*.10,GY+.30,3.45-t*.10),(GX+.04,GY-.02-.05*t,GZ),38,-.05+.04*t,focus=(GX,GY,GZ+.3),f=1.9),lambda:LK((.15-v*.10,1.55+.1*v,3.1),(-.42,-3.4-.6*v,1.9+.8*v),50,.06-.05*v,focus=(-.6,-2.9-4.0*v*v,1.9),f=4))
    return f
# ---------------------------------------------------------------- the long fall
def lying(n,t,x=0,y=0,z=1.45,sp=1,fl=.10,arms=1,**k):
    """falling on his back, face to the light he came from"""
    use(n,0,0,0,0);pose(n,torso=(-.16+.05*sin(t*1.7),.05*sin(t*1.1),.05*sin(t*1.4)),head=(.10+k.pop('hx',0)+.05*sin(t*1.6),k.pop('hy',0)+.05*sin(t*1.2),k.pop('hz',0)+.05*sin(t*1.9)),legL=(-.35+.12*sin(t*2.1),0,.20),legR=(-.62+.12*sin(t*1.8+1),0,-.18),knL=.65+.1*sin(t*2),knR=.95+.1*sin(t*1.7));pos(n['root'],x,y+fl*sin(t*1.5),z);rot(n['root'],-1.34+.05*sin(t*1.3),.10*sin(t*.9),.12*sin(t*1.1),'XYZ')
    if arms:hand(n,'L',lambda:T_(n,1.02+.05*sin(t*2),1.30+.08*sin(t*1.8),.62)(),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-1.10+.05*sin(t*2.2),1.05+.08*sin(t*1.6),.55)(),(1,-.3,-.3))
    mlook(n,**k)
def wordsat(WS,*a,**k):
    if not hasattr(WS,'arg'):LATE.append(lambda t:_wordsat(WS,*WS.arg[0],**WS.arg[1]))
    WS.arg=(a,k)
def _wordsat(WS,t,v=2.2,R=5.2,H=13,y0=-6.5,k=1,face=1,ex=0,flat=1):
    """words drift up past him. flat=1: turned to a camera that looks down"""
    c=rig.CAM.matrix_world.translation
    for G,(a,r,h,s,tl) in zip(WS.G,WS.P):
        yy=(h*H+t*v*(.7+.6*r))%H;f=min(1,yy/1.6,(H-yy)/1.6);rr=R*r+ex*(3+4*r);p=V(W(rr*math.cos(a),y0+yy,rr*math.sin(a)*.8));G.location=p;d=(c-p);hd=WS.J['head'].matrix_world.translation if getattr(WS,'J',None) else V((0,0,0));ax=(hd-c);w_=max(0,min(1,(p-c).dot(ax)/ax.length_squared));f*=ss(.9,1.9,((c+ax*w_)-p).length);G.rotation_mode='QUATERNION';q=(d.to_track_quat('Z','Y')@Matrix.Rotation(-P2,3,'X').to_quaternion()) if 0 else None
        fw=d.normalized();up=V((0,1,0)) if flat else V((0,0,1));rt=up.cross(fw).normalized();u2=fw.cross(rt);M=Matrix((rt,-fw,u2)).transposed();G.rotation_quaternion=M.to_quaternion();kk_=max(.001,s*k*max(0,f));G.scale=(kk_,)*3
def shaftset(c=(.72,.80,1)):
    S=shaft5(64,6.6,5,-52);o=film.card(40,40,_rm('dpth',0x241c58,1,emit=.55),0,-40,0,rx=-PI/2);o.visible_shadow=False;KEY(520,(-2.5,7.5,3.5),(0,0,0));LAY(rl((3.0,-4.5,-2.0),(0,0,0),420,(.55,.48,1),2.6));LAY(rl((-3.5,-2,3),(0,0,0),200,c,2.0));S['ds']=blocky.Cubes(80,3.4,12,(0xc8d8ff,0xffffff,0xb8a0ff),5,.04,3);return S
# 34 --- yes sir, of course, no problem
@shot(4.4)
def fall():
    S=shaftset();n=ren();belt(n);P=Pack5(n);WS=Words(30,'ได้ครับ',3,0xa8b8f8,1.0);WS.J=n;DK=film.card(9,9,soft('disc5',__import__('numpy').clip(1.25-((__import__('numpy').mgrid[0:200,0:200]-99.5)**2).sum(0)**.5/80,0,1)**1.4,0xffe8c0,5.0),0,24,0,rx=PI/2);DK.visible_shadow=False
    def f(t,u):
        A=t<2.30;v=max(0,t-2.3);pos(S['G'],0,6.2*t,0);S['ds'].tick(t*2.4,0,-5,0,1);P.sway(t,.14,5);lying(n,t,0,0,1.55,eye=1.05-.35*ss(1.2,1.9,t),brow=-.75,browY=.85,smile=.55-.55*ss(1.3,2.1,t),mouth=1.3*mv(93,t,.52),wet=1,ly=.0,hx=-.05);tags(0 if A else 0,n)
        kw=ss(.9,2.0,t);wordsat(WS,t,1.5,4.0,12,-7.5 if A else -4.5,k=kw*(1.9 if A else 1.45),flat=1 if A else 0)
        if A:LK((.35-t*.12,6.9-t*.35,1.15),(.0,0,.02),45,.22-.06*t,focus=(0,1,.1),f=3.0)
        else:LK((2.3-v*.25,4.5-.25*v,2.3-v*.1),(.05,.35,-.25),50,-.42+.10*v,focus=(0,.8,-.3),f=4.0)
    return f
# 35 --- why
@shot(4.4)
def why():
    S=shaftset();n=ren();belt(n);P=Pack5(n);WS=Words(30,'ได้ครับ',3,0xa8b8f8,1.0);WS.J=n
    def f(t,u):
        A=t<2.20;v=max(0,t-2.2);pos(S['G'],0,6.2*t,0);S['ds'].tick(t*2.4,0,-5,0,1);P.sway(t,.14,5);an=ss(2.0,3.4,t);lying(n,t,0,0,1.55,sp=1,eye=.80+.35*ss(.3,.6,t)+.15*an,brow=lerp(-.9,.85,an),browY=lerp(.8,.15,an),smile=lerp(-.35,-.65,an),mouth=max(1.3*mv(94,t,.55),.05),wet=1,hx=-.04+.12*an,lx=.45*sin(t*1.9)*(1-an),arms=0)
        cl=ss(2.4,3.4,t);hand(n,'L',lambda:T_(n,1.02,1.30+.08*sin(t*1.8),.62)().lerp(T_(n,.50,.80,.80)(),cl),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-1.10,1.05+.08*sin(t*1.6),.55)().lerp(T_(n,-.50,.80,.80)(),cl),(1,-.3,-.3));tags(0,n);wordsat(WS,t+4.4,1.5,lerp(4.0,3.0,ss(0,4.2,t)),12,-8.0,k=1.7+.25*an,flat=1)
        sh=.02*an*sin(t*31)
        if A:LK((-.30+t*.10,5.6-t*.28,1.05),(.0,.3,-.10),43,-.18+.05*t,focus=(0,1,.0),f=2.4)
        else:LK((.20-v*.06+sh,4.15-v*.22,.62),(.02,.5,-.42),38,.14-.07*v,focus=(0,1,-.4),f=1.9)
    return f
# 36 --- ouch
@shot(2.6)
def shout():
    S=shaftset();n=ren();belt(n);P=Pack5(n);WS=Words(30,'ได้ครับ',3,0xa8b8f8,1.0);WS.J=n;T0=.80;Q=[blocky.Cubes(110,1.2+.9*i,1.6,c,5+i,.085,7) for i,c in enumerate(((0xcfe0ff,0xffffff),(0xffb060,0xffe0a0),(0xcfe0ff,0xff8a4a)))];OR=LT_(0,(0,3.4,-.3),(0,.4,-.4),(1,.58,.22),.9);RG=[ttube([(math.cos(a),0,math.sin(a)) for a in[i*PI/20 for i in range(41)]],1,_rm('rg5%d'%j,0xffb050,.3,emit=5),None,.035) for j in range(3)]
    def f(t,u):
        pos(S['G'],0,6.2*t+8,0);S['ds'].tick(t*2.4,0,-5,0,1);P.sway(t,.2,8);e=max(0,t-T0);hit=ss(T0-.06,T0+.05,t);sh=.09*math.exp(-e*3.2)*sin(t*67)*(e>0);br=ss(.15,.62,t)*(1-ss(.70,.80,t))
        lying(n,t+1.1,0,0,1.55,eye=lerp(.95-.3*br,.22,hit)+.6*ss(1.75,2.1,t),brow=lerp(.9,1.0,hit)-.9*ss(1.9,2.3,t),browY=.10,smile=-.5+.5*ss(1.9,2.3,t),mouth=max(1.9*mv(95,t,.62),.95*bump(T0-.1,1.85,t),.16*ss(1.75,2.2,t)),wet=1,hx=.10-.34*hit+.15*ss(1.7,2.1,t),arms=0)
        [hand(n,sd,lambda q=q:T_(n,q*.50,.80-.1*br,.80)().lerp(T_(n,q*1.05,.95,.60)(),hit),(1,-.3,-.3)) for sd,q in(('L',1),('R',-1))];tags(0,n);k=(1+.12*br) if e<=0 else max(0,1-e/.10);wordsat(WS,8.8+t,1.5,3.0*(1-.12*br),12,-8.0,k=max(.001,k*1.95),flat=1)
        for i,q in enumerate(Q):q.tick(.02+e*3.4,0,-.2,0,1+e*3.6) if e>0 else q.tick(0,0,-60,0,1)
        OR.data.energy=340*hit*math.exp(-e*.9)
        for j,o in enumerate(RG):r=max(0,e-.10*j)*6.5;hide(o,r<=0 or r>6);o.scale=(max(.01,r),)*2+(1,);o.location=W(0,-.2,0)
        LK((.10+sh,4.3-.45*ss(.1,.7,t)+1.25*hit+.25*e,.72),(.02+sh*.5,.4,-.30),42,.05-.10*u+sh*.4,focus=(0,1,-.4),f=2.2)
    return f
# ---------------------------------------------------------------- the bottom
def bottom(amb=.5):
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.50,.56,1.0),cam=.01);film.card(70,44,ptx5('bot',512,512,lambda dr:[dr.line([0,y,512,y],fill=tuple(int(a+(b-a)*(1-abs(y/511-.62)/.62)**2) for a,b in zip((22,20,62),(92,82,176)))) for y in range(512)],emit=1.0,rough=1),0,6,-20);B=heap(4,8.5,n=86);R=random.Random(9);mn=pbr('hpb','rough_linen',1.2,0x8a80b8,world=1,val=1.1);hl=lift(pbr('hpk2','rough_linen',1.6,0x3a3470,val=.9,world=1),0x2c2860,.35);prism(16,11,2.2,-1,4.6,hl,.5,-12.5,None,.3);prism(14,6,1.4,-1,3.2,hl,-5.5,-10.5,None,.3);prism(14,6,1.2,-1,3.4,hl,5.8,-10.8,None,.3)
    prism(18,11,7,-1.5,-.20,mn,0,0,None,.2);S=dict(B=B)
    for i in range(7):x=(-1)**i*R.uniform(5.5,10);tb(R.uniform(2,4),R.uniform(3,7),3,lift(pbr('hpk','rock_wall_10',2.2,0x6a62a0,val=1.0,world=1,mix=.34),0x4a4290,.10),x,R.uniform(0,2),-9-i*.8,.5,None,0,R.uniform(0,2),R.uniform(-.1,.1),taper=(.6,.6))
    return S
class Eyes5:
    """a pair of red eyes that opens in the dark"""
    def __init__(s,L):
        s.L=[];m=_rm('ey5',0xff2a1a,.3,emit=6.0);d=lift(pbr('imp6','polar_fleece',.7,0x3a3178,nor=1.5),0x2a2470,.12)
        for i,(x,y,z,k,ry) in enumerate(L):
            G=empty();pos(G,x,y,z);rot(G,0,ry,0);E_=[]
            for q in(-1,1):e=empty(G);pos(e,q*.24*k,0,0);tb(.24*k,.15*k,.06,m,0,0,0,.02,e,rz=-q*.28);tb(.05*k,.14*k,.07,d,0,0,.01,.01,e);E_.append(e)
            tb(.95*k,.72*k,.5*k,d,0,-.05*k,-.34*k,.12*k,G);tb(1.15*k,1.5*k,.7*k,d,0,-1.1*k,-.50*k,.2*k,G,taper=(.8,.9));[prism(4,.10*k,.02*k,.25*k,.62*k,d,q*.30*k,-.3*k,G,.01) for q in(-1,1)];s.L.append((E_,i,G,y))
    def tick(s,t,t0=.3,st=.16):
        for E_,i,G,y in s.L:
            a=t-t0-i*st;k=0 if a<0 else ss(0,.12,a)*(1-.95*bump(.9+.2*(i%4),1.04+.2*(i%4),a%3.1));G.location[2]=y+.02*sin(t*2+i);[setattr(e,'scale',(1,1,max(.02,k))) or hide(e,k<.03) for e in E_]
EY=((-2.6,1.5,-4.4,1.0,.3),(2.5,1.9,-5.0,1.1,-.3),(-1.9,2.5,-6.4,1.0,.1),(1.2,1.0,-3.8,.8,-.2),(3.6,3.3,-7.6,1.2,-.4),(-3.5,3.4,-7.8,1.2,.4),(.0,5.4,-11.0,1.1,0),(-1.9,4.6,-10,1.2,.2),(2.0,4.9,-10.2,1.2,-.2),(-3.9,1.0,-3.2,.8,.5),(3.7,.9,-3.4,.8,-.5),(2.1,3.2,-7.2,.9,0))
def bed(n,t,z=1.35,y=.05,**k):
    """on his back on the soft pile, the pack beside him"""
    use(n,0,0,0,0);pose(n,torso=(-.10+k.pop('tx',0),0,.02*sin(t*2)),head=(.34+k.pop('hx',0),k.pop('hy',0),k.pop('hz',0)),legL=(-.30,0,.22),legR=(-.55,0,-.20),knL=.5,knR=.9);pos(n['root'],0,y,z);rot(n['root'],-1.05,0,.05,'XYZ');mlook(n,**k)
# 37 --- something soft
@shot(2.4)
def land():
    S=top6();n=ren();belt(n);P=Pack5(n);T0=.42;KEY(900,(-1.2,9,3.0),(0,.4,0));LAY(rl((3,3,-4),(0,.6,0),620,(.55,.48,1),2));ry=rayc(0,-2.5,3.4,16,.04,'ray8',0xc8d8ff,.34);Q=[DUST(70,5+i,(0xb8b0d8,0xd8d0f0,0x8a84b8),.12+.03*i,6) for i in range(2)];R=random.Random(3);B0=[(b,tuple(b.location),R.uniform(.5,1.2)) for b in S['B']]
    def f(t,u):
        e=max(0,t-T0);q=min(1,t/T0);y=lerp(9.5,.32,q*q) if e<=0 else .32-.55*math.exp(-e*5)*sin(e*13+.4)*1.0+.38*bump(.0,.55,e)*0;P.sway(t,.2,8);use(n,0,0,0,0);pose(n,torso=(-.12-.15*math.exp(-e*4)*(e>0),0,0),head=(.10+.24*ss(0,.5,e)+.15*math.exp(-e*5)*sin(e*18)*(e>0),.15*ss(1.0,1.5,e),.05),legL=(-.45-.5*math.exp(-e*4)*(e>0),0,.22),legR=(-.65-.4*math.exp(-e*4)*(e>0),0,-.2),knL=.6,knR=.9);pos(n['root'],0,y,1.35);rot(n['root'],-1.15+.10*ss(0,.5,e),0,.08,'XYZ');[hand(n,sd,lambda w=w:T_(n,w*lerp(1.0,1.05,q),lerp(1.5,.8,ss(0,.4,e))+.2*math.exp(-e*4)*(e>0),.5-.35*ss(0,.4,e))(),(1,-.3,-.3)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.3 if e<=0 else .08+.75*ss(1.05,1.5,e),brow=-.6,browY=.7,smile=-.4,mouth=.5*(1-ss(.1,.6,e))+.05);tags(0,n)
        for b,p,k in B0:d=(p[0]**2+p[1]**2)**.5;w=max(0,e-d*.05);b.location=(p[0],p[1],p[2]+.55*k*math.exp(-d*.35)*(math.sin(min(PI,w*7.5)) if e>0 else 0))
        for i,Q_ in enumerate(Q):Q_.tick(e*(1.3-.3*i)+.02,0,.1 if e>0 else -60,0,1.8+.6*i+e*.8)
        sk=.10*math.exp(-e*5)*sin(t*60)*(e>0);LK((1.5-.9*u,2.7+sk,7.9-.7*u),(.0,1.5-.85*ss(.25,.6,t)+sk*.5,0),44,-.08+.09*u,focus=(0,.7,.3),f=3.2)
    return f
# 38 --- he is not alone
@shot(3.0)
def eyes():
    S=top6();n=ren();belt(n);P=Pack5(n);KK=KEY(640,(-2.4,6.5,3.4),(0,1.2,0));LAY(rl((3,3.5,-3.5),(0,1,0),620,(.55,.48,1),2));E5=Eyes5(EY);RL=LT_(0,(0,3,-3),(0,1.5,1),(1,.16,.10),2.4);DS=blocky.Cubes(50,3.5,5,(0xb8b0d8,0x8a84b8),5,.04,2);RE=LT_(0,(0,1.8,4.6),(0,1.5,0),(1,.22,.14),1.0)
    def f(t,u):
        E5.tick(t,.35,.15);r=ss(.5,2.2,t);RL.data.energy=260*r;DS.tick(t,0,1,0,1);P.sway(t,.03,4);up=ss(.05,.75,t);tu=ss(1.0,1.5,t);use(n,0,0,0,0);pose(n,torso=(-.30+.34*up,.0,.03*sin(t*17)*r*.5),head=(.25*(1-up)-.05,-.50*bump(.7,1.5,t)+.55*bump(1.5,2.4,t),.04*sin(t*13)*r));sitg(n,0,.55,0,t,back=.26-.10*up);pose(n,torso=(-.26+.16*up,0,.012*sin(t*27)*r),head=(.18-.10*up,-.55*bump(.6,1.5,t)+.60*bump(1.4,2.5,t),.02*sin(t*23)*r),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);[hand(n,sd,lambda w=w:n['root'].matrix_world@V((w*.78,.30,.95)) if up<1e-3 else (n['root'].matrix_world@V((w*.78,.30,.95))).lerp(T_(n,w*.30,.72+.01*sin(t*21),.60)(),ss(1.9,2.4,t)),(1,.2,-.6)) for sd,w in(('L',1),('R',-1))]
        mlook(n,eye=1.15+.4*ss(1.2,1.9,t),brow=-.7,browY=.8+.4*ss(1.2,1.9,t),smile=-.45,mouth=.06+.20*ss(1.5,2.2,t),lx=-.8*bump(.6,1.5,t)+.8*bump(1.4,2.5,t));tags(1 if t>.4 else 0,n);n['tag'].k=ss(.3,.6,t)
        LK((.45-.5*u,2.15+.35*u,8.4+1.1*u),(.0,2.15+.55*u,-1.5),44,.04-.05*u,focus=(0,1.9,.8),f=5)
    return f
# 39 --- you have a new parcel
@shot(4.8)
def ting():
    S=top6();n=ren();belt(n);P=Pack5(n);KK=KEY(520,(-2.4,6.5,3.4),(0,1.2,0));LAY(rl((3,3.5,-3.5),(0,1,0),560,(.55,.48,1),2));E5=Eyes5(EY);OR=LT_(0,(.0,1.9,3.3),(0,1.9,.6),(1,.56,.18),.7);OR2=LT_(0,(0,2.0,2.4),(0,.2,0),(1,.56,.18),1.6);TU=Tueng();G=TU.G;om=_rm('ob5',0xff7a14,.35,emit=1.5);SP=blocky.Cubes(44,.6,1.2,(0xffb050,0xfff0d0),5,.035,5);RE=blocky.Cubes(30,3.5,5,(0xb8b0d8,0x8a84b8),5,.04,2);ring=[ttube([(.6*math.cos(a),.6*math.sin(a),0) for a in[i*PI/18 for i in range(37)]],1,om,None,.018) for _ in range(2)]
    def f(t,u):
        E5.tick(t+4,.0,.0);RE.tick(t,0,1,0,1);P.sway(t,.03,4);on=ss(.45,.62,t);b=.5+.5*sin(t*5);OR.data.energy=(82+14*b)*on;OR2.data.energy=120*on;A=t<2.6;v=max(0,t-2.6);use(n,0,0,0,0);sitg(n,0,.55,0,t,back=.16);lk=ss(.5,.8,t);pose(n,torso=(-.10+.16*lk,0,0),head=(.08-.06*lk+.05*sin(t*2),.10*(1-lk)+.04*sin(t*1.7),.10*ss(1.3,1.8,t)),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65)
        [hand(n,sd,lambda w=w:T_(n,w*.30,.72,.60)().lerp(T_(n,w*.50,.20+.02*sin(t*3),.95)(),ss(1.2,1.8,t)),(1,-.5,-.2)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.3-.15*ss(1.2,1.8,t),brow=-.5+.3*ss(1.5,2.2,t),browY=1.0,smile=-.35+.30*ss(1.6,2.4,t),mouth=.16*bump(.5,1.5,t)+.04,ly=.0,wet=.5);tags(1,n)
        mo=mv(96,t,.55);k=max(.001,on*(.86+.10*bump(.55,.8,t)));TU.set(0,0,0,0,k,mo,1-.9*bump(1.5,1.66,t)-.9*bump(3.1,3.26,t),.25*sin(t*6)*(1-.5*ss(1,2,t)),.06*sin(t*2.2),.04,(.6+.5*sin(t*7),.6+.5*sin(t*7)),1+.05*sin(t*8)*(mo>0));YG=.30*sin(t*1.3)+PI*2*(1-ss(.45,1.0,t));rot(G,.04,YG,.06*sin(t*2.2));hide(G,on<=0);hide(TU.sm,on<=0 or mo>.10);hide(TU.M,on<=0 or mo<=.10);SP.tick(max(0,t-.45)*1.1,0,1.0 if t>.45 else -60,1.6,1)
        for j,o in enumerate(ring):q=((t-.55)*.8+j*.5)%1;hide(o,t<.55);o.location=G.location;o.scale=((.5+.9*q,)*3) if q<.86 else (.001,)*3
        cam(t,2.6,lambda:LK((.28-t*.10,2.15,7.6-t*.32),(.0,1.98,.4),40,-.03+.02*t,focus=(0,2.0,1.1),f=2.6),lambda:LK((-.15+v*.06,2.5+.16*v,9.2+v*.55),(.0,3.05+.25*v,-2),46,.02-.01*v,focus=(0,2,.8),f=6))
    def tk(t):
        G.location=T_(n,0,.42+.04*sin(t*2.6),1.15)()
        for o in ring:o.location=G.location
    LATE.append(tk);return f
