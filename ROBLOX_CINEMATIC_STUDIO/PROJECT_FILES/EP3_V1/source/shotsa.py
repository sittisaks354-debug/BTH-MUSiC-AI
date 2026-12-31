"""EP.3 first half: the yard. Every shot is acted against edl3's times."""
from world3 import *
import shots2 as S2,edl3 as edl,mouth
from shots4 import run,DUST,wob
_V={}
def mv(k,t,a=.46):
    if k not in _V:_V[k]=mouth.track(D+f'ep03/vf/{k}.wav')
    i=(t-edl.AT[k][1]+.03)*40;e=_V[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
P2=math.pi/2
_LK=LK
def LK(p,q,fv,*a,**k):k['f']=k.get('f',2.8)*.60;return _LK(p,q,fv*1.17,*a,**k)   # .60 = V18's soft backgrounds
def keyy(e=300,x=-3.2,y=4.6,z=14,tz=8):return KEY(e,(x,y,z),(0,2.1,tz))
SRZ=-.24
def staffon(s,off=(0,0,0),rx=0,rz=0):LATE.append(lambda t:lie(s['staff'],Matrix.Translation(s['armRH'].matrix_world.translation+V((off[0],-off[2],off[1])))@Matrix.Rotation(rx(t) if callable(rx) else rx,4,'X')@Matrix.Rotation(rz(t) if callable(rz) else rz,4,'Y')))
def candon(l,c,sd='L',y=.10):LATE.append(lambda t:lie(c.G,Matrix.Translation(l['arm%sH'%sd].matrix_world.translation+V((0,-.06,y)))))
def tray(n,P,y=.30,z=.86):grip(n,P,z,y);boxhands(n,z-.02,y-.08,.60)
def tags(on,*J):[j['tag'].show(0,on) for j in J]
def face(l=0):return dict(lx=l)
# 1 ---- a hero on one knee
@shot(3.0)
def lace():
    H1,H2,Dr=yard(h2=0);n=ren();a=alden3();keyy(300);LAY(rl((3.4,4.4,5.4),(0,2,8),420,(1,.86,.66),1.4));w=_rm('lce',0xfffaf0,.6,emit=.15);B=empty();[ttube([(0,0,0),(q*.16,.13,.03),(q*.31,.07,.05),(q*.20,-.07,.04),(0,0,0)],.034,w,B) for q in(-1,1)];E1=[empty(),empty()];[ttube([(0,0,0),(q*.13,-.06,.05),(q*.25,-.17,.05)],.030,w,E1[i]) for i,q in enumerate((-1,1))]
    tb(.86,.50,.74,WS(),-.16,.25,8.62,.05);tb(.92,.08,.80,GD(),-.16,.46,8.62,.02);YW=P2-.95;X,Y,Z=-.02,.84,8.93
    def f(t,u):
        H1.set(-1.35,(0,-.5));Dr.set();pl=.5+.5*sin(t*7.5);k=ss(.10,.75,t);use(n,0,0,0,YW);pose(n,torso=(.05+.04*sin(t*9)*(t>1.6),.05*sin(t*2),.03*sin(t*11)),head=(.26-.10*(t>1.6)+.03*sin(t*12),.10*sin(t*3),.05*sin(t*5)));fst(n,-.62,8.05,YW,lead=.1);n['_ik']=[q for q in n['_ik'] if not(q[0]=='l' and q[1]=='L')];foot(n,'L',(-.16,.50,8.66),YW)
        [hand(n,sd,lambda s=s:T_(n,s*(.62+.08*sin(t*13+s)),.66+.14*sin(t*12+s*2),.40)(),(1,-.5,-.2)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.4,brow=-.9,browY=1.25,smile=-.35,mouth=.24+.16*sin(t*10),nob=1,ly=.5,lx=.35)
        ya=-P2+.50;use(a,0,0,0,ya);pose(a,torso=(.40,0,0),head=(.10-.40*ss(1.35,1.8,t),.10*ss(1.4,1.9,t),.05*sin(t*2)));kneel(a,1.12,8.62,ya,1);q=.10+.16*pl*k;hand(a,'R',lambda:V((X-.16-q,-(Z+.10),Y+.02+.08*pl)),(1,-.6,-.2));hand(a,'L',lambda:V((X+.34+q,-(Z+.06),Y+.02+.08*pl)),(1,-.6,-.2));mlook(a,smile=.95,brow=.05,browY=.35,ly=.4*(1-ss(1.35,1.8,t)))
        r=k*(1+.10*sin(t*7.5));B.scale=(r,)*3;pos(B,X,Y,Z);rot(B,-.5,.35,0);[(pos(e,X,Y,Z),rot(e,-.5,.35,.2*sin(t*7.5))) for e in E1];tags(1,n,a)
        cam(t,1.6,lambda:LK((-.05-t*.08,1.75,12.0-t*.22),(.16,1.22,8.6),32,.02,focus=(0,.9,8.9),f=2.6),lambda:LK((.35-(t-1.6)*.2,2.05,15.2-(t-1.6)*.45),(.16,1.95,8),36,-.02+.02*t,focus=(0,1.8,8.4),f=4))
    return f
# 2 ---- the team is not amused
@shot(2.9)
def gork_():
    H1,H2,Dr=yard(h2=0);g=gork();s=serena();l=livia();keyy(420,-3.4,4.6,12.4,6);LAY(rl((3.6,4.6,3.6),(0,2.4,6),520,(1,.84,.62),1.4));staffon(s,(0,-.1,0))
    def f(t,u):
        H1.set(-1.35,(0,-.5));Dr.set();k=ss(.05,.32,t);h=sin(t*16)*(.35<t<2.7);use(g,0,0,0,.12);pose(g,torso=(.20*k+.05*h,-.10+.06*sin(t*3),.03*h),head=(-.06+.05*h,.10,.04*sin(t*5)));fst(g,-.92,6.7,.12,lead=.2,y=.05*abs(sin(t*8))*(t<.5));hand(g,'R',lambda:T_(g,-.62,.86+.05*h,.88)().lerp(T_(g,-.70,.2,.4)(),1-k),(1,-.5,-.2));hand(g,'L',lambda:T_(g,.60,.06+.03*h,.46)(),(1,-.4,-.2));mlook(g,eye=1.3,brow=.9,browY=.8,smile=-.6,mouth=1.35*mv(31,t,.62))
        use(s,0,0,0,-.18);pose(s,torso=(-.03,.04*sin(t*2),.03),head=(-.10,.12*sin(t*1.3),-.06+.04*sin(t*2)));fst(s,.98,4.3,-.18);hand(s,'R',T_(s,-.62,.42,.42),(-1,-.6,-.2));hand(s,'L',T_(s,.30,.86+.03*sin(t*4),.50),(1,-.6,-.2));mlook(s,eye=.72,brow=.35,browY=.5,smile=-.25,lx=-.5);skirtk(s,t)
        use(l,0,0,0,-.28);pose(l,torso=(.03,0,0),head=(.16-.10*bump(1.2,1.9,t),.10*sin(t*1.7),.03));fst(l,1.98,3.0,-.28);[hand(l,sd,T_(l,q*.10,.34,.56),(1,-.6,-.2)) for sd,q in(('L',1),('R',-1))];mlook(l,eye=.95,brow=-.7,browY=.6,smile=-.25,ly=.5,lx=.3);skirtk(l,t);tags(1,g,s,l)
        LK((2.05-u*.30,2.15+.02*h,14.2-u*1.0),(.10,2.50,5.6),47,.03-.05*u,focus=(0,2.5,6.7),f=4.4)
    return f

# 3 ---- "my team is one porter short"
@shot(2.7)
def boss():
    H1,H2,Dr=yard(h2=0);n=ren();a=alden3();keyy(330);LAY(rl((3.2,4.2,5.4),(0,2.4,8),420,(1,.86,.66),1.2))
    def f(t,u):
        H1.set(-1.35);Dr.set();p=bump(.1,.45,t);use(a,0,0,0,.30);pose(a,torso=(.02,.05*sin(t*1.7),.04),head=(-.04+.05*sin(t*4)*(t<2.4),.34-.30*ss(.2,.7,t),.05+.03*sin(t*3)));fst(a,-.72,8.0,.30);hand(a,'L',lambda:n['torso'].matrix_world@V((-.52,-.02,1.05+.12*p)),(1,-.4,-.3));hand(a,'R',lambda:T_(a,-.55,.30+.10*sin(t*3.2),.48)(),(1,-.6,-.2));mlook(a,smile=1.0,brow=.05,browY=.4,mouth=mv(26,t),lx=.25*(t<.7))
        use(n,0,0,0,-.22);pose(n,torso=(.03+.06*p,0,.03*sin(t*3)),head=(.02-.08*ss(1.0,1.6,t),-.20+.08*sin(t*1.6),.05*sin(t*2.6)));fst(n,.90,8.0,-.22,y=.04*abs(sin(t*9))*(1.2<t<2.0));[hand(n,sd,lambda s=s:T_(n,s*.24,.40+.03*sin(t*5+s),.60)(),(1,-.6,-.2)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.25,browY=.95,brow=-.35,smile=lerp(.1,1.0,ss(1.0,1.7,t)),lx=-.4,mouth=.16*ss(1.1,1.6,t));tags(1,n,a)
        LK((.10+u*.25,2.45,14.6-u*.6),(.04,2.25,8),35,-.02+.03*u,focus=(0,2.4,8.2),f=2.6)
    return f
# 4 ---- one pot, full to the brim
@shot(5.2)
def pot_():
    H1,H2,Dr=yard();n=ren();g=gork();P,L,S=pot();Q=blocky.Cubes(30,1.0,1.4,(0xf0b850,0xffe0a0),4,.05,5);keyy(420);LAY(rl((3.6,4.6,5.0),(0,2.4,8),480,(1,.84,.62),1.4))
    def f(t,u):
        T0=.50;sw=sin(t*1.8);H1.set(-1.35+(1.35+1.1*math.cos((t-3.75)*2.6))*(t>3.75) if 0 else -1.35,(0,-.4));H2.set(1.35,(0,-.4));Dr.set(glow=0)
        b=bump(T0,T0+.55,t);k=ss(T0-.02,T0+.10,t);sq=.16*math.exp(-(t-T0)*4)*(t>T0);use(n,0,0,0,.12 if t<3.75 else PI-.06);pose(n,torso=(.16*k*(1-ss(1.0,1.5,t))+.04,0,.04*sin(t*17)*k*(t<1.6)),head=(-.05-.10*k,.35-.5*ss(1.2,1.6,t),.04*sin(t*3)));YR=.12 if t<3.75 else PI-.06;fst(n,.74 if t<3.75 else .62,8.0 if t<3.75 else 8.6,YR,lead=.12);n['root'].location.z-=sq
        use(g,0,0,0,.45-.05);W=ss(1.2,1.6,t);pose(g,torso=(.24*k+.10*W+.03*sin(t*9)*W,.20*(1-k)+.10*sin(t*2)*W,0),head=(.10+.03*sin(t*8),.30-.25*W,.06*sin(t*3)));fst(g,-1.15 if t<3.75 else -40,7.6,.40,lead=.2);mlook(g,eye=1.1,brow=.75,browY=.4,smile=.55,mouth=1.3*mv(32,t,.6),lx=.3*(1-W));mlook(n,eye=1.4,browY=1.2,brow=-.75,smile=-.5,mouth=.34*bump(T0,T0+1.0,t)+.05,lx=-.45*(1-W))
        if t<3.75:tray(n,P,.30-.10*b)
        else:tray(n,P)
        lidon(P,L,.34+.16*bump(T0,T0+.28,t),rz=.12*sin(t*30)*b)
        if t<1.1:hand(g,'R',lambda:P.matrix_world@V((-.66,.10,.22+.02*sin(t*9))),(1,-.5,-.2),k=1);hand(g,'L',T_(g,.60,.45,.46),(1,-.5,-.2))
        else:hand(g,'R',lambda:T_(g,-.52,.40+.10*sin(t*6),.62)(),(1,-.6,-.2));hand(g,'L',lambda:T_(g,.60,.45,.46)().lerp(T_(g,.84,1.50+.05*sin(t*7),-.10)(),W),(1,-.4,-.4))
        Q.tick(max(0,t-T0)*1.8,.75,1.5 if T0<t<1.15 else -60,8.8,1);tags(1,n);g['tag'].show(0,1 if t<1.15 or t>3.75 else 0)
        if t<T0:P.parent=None;q=ss(.05,T0,t);M=lambda:0;P.parent=n['torso'];P.location=(-.25*(1-q),-.86-.25*(1-q),.30+1.10*(1-q)**1.2);P.rotation_euler=(-.05,.12*(1-q),0)
        if t<1.15:LK((.45-t*.15,2.3,15.2-t*.5),(.02,2.15,8),40,.02,focus=(0,2.3,8.2),f=3.6)
        elif t<3.75:v=(t-1.15)/2.6;LK((-.15+v*.25,1.75,12.3-v*.5),(-.70+.12*v,3.05-.05*v,7.8),36,.05-.04*v,focus=(-1.0,3.0,8),f=2.6)
        else:v=(t-3.75)/1.45;LK((-.75+.2*v,3.7+.2*v,15.4-v*.8),(.05,2.55+.2*v,0),37,-.02,focus=(0,2.4,2),f=6)
    return f

# 5 ---- the candle is lit
@shot(2.6)
def stake():
    H1,H2,Dr=yard(h2=0);s=serena();l=livia();c=candle(0,0,.62,y=0,r=.095);keyy(230,-3,4.4,13);fl=LAY(rl((.05,2.5,9.6),(.05,2.3,8),0,(1,.66,.28),.35));staffon(s,(0,.0,0),rx=.0,rz=lambda t:.95*ss(.10,.55,t)*(1-ss(1.05,1.6,t)));candon(l,c,'L');Q=blocky.Cubes(26,.35,.7,(0xffd070,0xd8a0ff),5,.03,4)
    def f(t,u):
        H1.set(-1.35);Dr.set();a=ss(.10,.55,t)*(1-ss(1.05,1.6,t));e=ss(.62,.80,t);use(l,0,0,0,.42);pose(l,torso=(.04,.03*sin(t*2),0),head=(.16,-.06+.05*sin(t*2),.04*sin(t*1.5)));fst(l,-.86,8.0,.42);hand(l,'L',lambda:V((.02,-9.0,1.72+.015*sin(t*2.4))),(1,-.6,-.2));hand(l,'R',T_(l,-.16,.30,.60),(1,-.6,-.2));mlook(l,eye=1.0,brow=-.75,browY=.8,smile=-.25,lx=.4,ly=.35);skirtk(l,t)
        use(s,0,0,0,-.50);pose(s,torso=(.10*a,-.08,0),head=(.04,.10-.10*a,-.10));fst(s,1.16,8.1,-.50);hand(s,'R',lambda:T_(s,-.62,.42,.42)().lerp(V((1.02,-8.95,1.62)),a),(-1,-.5,-.2));hand(s,'L',T_(s,.42,.30,.44),(1,-.6,-.2));mlook(s,eye=.8,brow=.4,browY=.5,smile=.6,lx=-.4,ly=.3);skirtk(s,t);tags(0,s,l)
        c(.62-.03*u,e*(1+.5*bump(.62,1.0,t)),t);fl.data.energy=30*e*(1+.1*sin(t*13));Q.tick(max(0,t-.62)*1.6,.02,2.35 if t>.62 else -60,9.0,1)
        LK((-.05-u*.10,2.62,12.9-u*.6),(-.06,2.25,8.4),38,.02-.03*u,focus=(.03,2.3,9.0),f=1.9)
    return f
# 6 ---- "spill six drops and go home"
@shot(3.4)
def ser():
    H1,H2,Dr=yard(h2=0);s=serena();n=ren();P,L,S=pot();keyy(280);LAY(rl((3.2,4.2,5.2),(0,2.4,8),440,(1,.84,.70),1.2));staffon(s,(0,-.55,0),rz=SRZ)
    def f(t,u):
        H1.set(-1.35);Dr.set();A=t<2.4;use(s,0,0,0,.22 if A else 0);pose(s,torso=(-.05+.03*sin(t*2),.10*sin(t*1.6),.05),head=(-.12+.04*sin(t*7)*(t<2.4),.10-.24*ss(.9,1.5,t),.12*ss(.2,.8,t)));fst(s,0 if A else -40,8.2,.22);hand(s,'R',T_(s,-.66,.42,.40),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.52,1.12+.05*sin(t*4),.46)()+V((.05*sin(t*6),0,.03*math.cos(t*6))),(1,-.6,-.2));mlook(s,eye=.70+.12*sin(t*2),brow=.45,browY=.45,smile=.75,mouth=mv(33,t),lx=.2);skirtk(s,t)
        v=max(0,t-2.4);use(n,0,0,0,-.15);pose(n,torso=(.05,0,.02*sin(t*14)),head=(.22-.30*ss(.35,.62,v),.05*sin(t*2),.03*sin(t*11)));fst(n,0 if not A else 40,8.2,-.15);tray(n,P);lidon(P,L,rz=.03*sin(t*25));mlook(n,eye=1.05+.2*bump(.0,.35,v),brow=lerp(-.7,.75,ss(.35,.65,v)),browY=lerp(1.0,.15,ss(.35,.65,v)),smile=lerp(-.5,-.05,ss(.35,.65,v)),ly=.6*(1-ss(.3,.55,v)));tags(1,s,n)
        cam(t,2.4,lambda:LK((.10-t*.08,2.05,13.3-t*.28),(.02,2.45,8),36,-.05+.02*t,focus=(0,2.6,8.4),f=2.2),lambda:LK((.12,2.25+.1*v,13.4-v*.7),(.0,2.2,8),36,.02,focus=(0,2.4,8.5),f=2.2))
    return f
# 7 ---- "watch and learn!"
@shot(2.8)
def demo():
    H1,H2,Dr=yard(front=1);g=gork();g['tag'].up+=.20;n=ren();P,L,S=pot();KEY(1100,(-2.6,4.4,-2.2),(0,2.4,5));LAY(rl((3.6,5,9),(0,2.6,5),620,(1,.84,.62),1.5));bl=LAY(rl((0,7.0,1.8),(0,2.4,4),0,(.35,.75,1),.6))
    def f(t,u):
        a=ss(1.62,1.78,t);H1.set(-1.35-.25*a,(0,-1),beam=None);H2.set(1.35);Dr.set();d=1.7*min(t,1.35)*1.0;k=ss(1.35,1.65,t);use(g,0,0,0,PI);pose(g,torso=(-.10+.02*sin(t*6),.06*sin(t*2),0),head=(-.02-.20*a,.05*sin(t*3),.05*sin(t*4)))
        z0=7.0
        if t<1.35:walk(g,0,z0,PI,d,L=.86,arms=0)
        else:settle(g,k,lambda:walk(g,0,z0,PI,1.7*1.35,L=.86,arms=0),lambda:fst(g,0,z0-1.7*1.35-.1,PI,lead=.15))
        hand(g,'R',lambda:T_(g,-.22,.62+.10*sin(t*9)*(t<1.4),.46)(),(1,-.2,-.2));q=ss(1.3,1.62,t)*(1-a);hand(g,'L',lambda:T_(g,.86,.55,.30)().lerp(T_(g,.80,1.30,.10)(),q),(1,-.3,-.2));mlook(g,eye=1.05+.45*a,brow=lerp(.35,-.9,a),browY=lerp(.3,1.35,a),smile=lerp(1.0,-.5,a),mouth=1.3*mv(34,t,.6)+.25*a,ly=-.7*a);g['tag'].show(0,1+.35*a*(1+.15*sin(t*20)));bl.data.energy=900*a
        use(n,0,0,0,PI+.2);pose(n,torso=(.02,0,0),head=(-.04,.10*sin(t*1.5),.05*sin(t*2)));fst(n,-1.62,9.6,PI+.2);tray(n,P);lidon(P,L);mlook(n,eye=1.15,browY=.8,brow=-.3,smile=.1);tags(1,n)
        LK((.55-u*.3,1.15,-2.2+u*.35),(.05,2.75,5.5),43,-.04+.05*u,focus=(0,2.8,4.4),f=3.6)
    return f
# 8 ---- whack
@shot(2.8)
def whack():
    H1,H2,Dr=yard(front=0);g=gork();HX,HZ_=-4.9,5.2;hy=hay(HX,HZ_);Q=DUST(70,4,s=.11,sp=9);HQ=blocky.Cubes(120,2.4,3.4,(0xe8bc50,0xf4d47c,0xd8a43c),6,.11,8);keyy(420,-1.0,5.4,15,3);LAY(rl((3.0,5,1.0),(-3,2,5),500,(1,.84,.62),1.5))
    def f(t,u):
        T0=.52;T1=1.30;TL=1.72;a=-1.60 if t<.26 else lerp(-1.60,1.35,((t-.26)/.36)**1.5) if t<.62 else 1.35-.55*(1-math.cos((t-.62)*3.0));H1.set(a,(0,-1),beam=(0,3.0,3.2) if t<.45 else None);H2.set(1.35);Dr.set()
        use(g,0,0,0,PI)
        if t<T0:pose(g,torso=(-.22,0,0),head=(-.25,0,.04*sin(t*30)));fst(g,0,3.55,PI);[hand(g,sd,T_(g,s*.86,.9,.3),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        elif t<T1:q=(t-T0);pose(g,torso=(.30,0,0),head=(.3,0,0),legL=(-.9,0,.35),legR=(-.5,0,-.35),knL=.5,knR=.9);pos(g['root'],-.2-2.4*q,.2+7.2*q-2.6*q*q,3.6+9.5*q);rot(g['root'],-1.0*q-.35,PI,2.6*q);[hand(g,sd,T_(g,s*1.1,1.1+.2*sin(t*25+s),.1),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        else:
            q=clamp((t-T1)/(TL-T1));y=lerp(9.5,3.75,q**1.3) if t<TL else 3.75-.22*math.exp(-(t-TL)*5)*math.cos((t-TL)*16);w=t>TL;kk=sin(t*13);pose(g,torso=(.05,0,0),head=(0,0,0),legL=(-.45-.45*kk*w,0,.24),legR=(-.45+.45*kk*w,0,-.24),knL=.7+.45*kk*w,knR=.7-.45*kk*w);pos(g['root'],HX+.05,y,HZ_+.1);rot(g['root'],PI-.12+.05*sin(t*7),PI+.35,.10*sin(t*9)*w);[hand(g,sd,T_(g,s*.9,1.0,.1),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        mlook(g,eye=1.4,brow=-.9,browY=1.3,smile=-.6,mouth=.8);g['tag'].show(0,1 if t<T0 else 0);Q.tick(max(0,t-T0)*2,0,2.0 if T0<t<T1 else -60,3.2,1.6);HQ.tick(max(0,t-TL)*1.7,HX,.6 if t>TL else -60,HZ_,1.3);hy.scale=(1+.10*bump(TL,TL+.4,t),)*2+(1-.12*bump(TL,TL+.4,t),)
        jt=.10*math.exp(-abs(t-T0)*9)*sin(t*70)*(t>T0)+.09*math.exp(-abs(t-TL)*8)*sin(t*70)*(t>TL)
        cam(t,T1,lambda:LK((2.3-t*.3,1.75+jt,11.4-t*.4),(-.05,3.0,2.4),46,.05,focus=(0,2.6,3.4),f=4),lambda:LK((HX+.9-(t-T1)*.2,2.9+jt,HZ_+9.6-(t-T1)*.4),(HX+.02,2.75,HZ_),40,-.04,focus=(HX,2.2,HZ_+.5),f=4))
    return f
# 9 ---- the rule, understood
@shot(2.0)
def think():
    H1,H2,Dr=yard(h2=0);n=ren();P,L,S=pot();l=livia();keyy(300);LAY(rl((3.2,4.2,5.2),(0,2.4,8),440,(1,.84,.70),1.2));vl=LAY(rl((.1,3.9,8.6),(0,3.0,8.2),0,(.62,.36,1),.4))
    def f(t,u):
        H1.set(-1.35+.5*math.exp(-t*1.2)*math.cos(t*4));Dr.set();b=ss(1.0,1.25,t);use(n,0,0,0,.10);pose(n,torso=(.03,0,0),head=(-.02-.12*b,-.55*(1-ss(.65,.95,t)),.04*sin(t*3)));fst(n,0,8.2,.10);tray(n,P);lidon(P,L,rz=.02*sin(t*30));mlook(n,eye=1.40-.15*b,brow=-.85+.3*b,browY=1.3,smile=-.45+.25*b,mouth=.16*(1-b),lx=-.6*(1-ss(.6,.9,t)),ly=-.75*b,nob=1);n['tag'].show(0,1+.28*b);vl.data.energy=30*b
        use(l,0,0,0,.4);pose(l,head=(.05,-.2,0));fst(l,-1.75,6.0,.4);arms(l,t);mlook(l,brow=-.6,browY=.8,smile=-.2,lx=-.3);skirtk(l,t);tags(0,l)
        LK((.16-u*.12,2.30,13.6-u*.65),(.02,2.40,8),35,-.03+.03*u,focus=(0,2.55,8.5),f=2.0)
    return f
# 10 --- it looks for a number, and finds nobody
@shot(4.0)
def gate1():
    H1,H2,Dr=yard();n=ren();P,L,S=pot();KA=keyy(380,-3.0,4.8,12,3.4);LAY(rl((3.4,4.8,-1.0),(0,2.2,3),420,(1,.84,.70),1.3));bl=LAY(rl((0,6.6,2.2),(0,2.4,4.4),0,(.35,.75,1),.6));qm=bigtxt('?',1.35,7.75,2.0,0xfff0c0,1.7,3);Q=DUST(50,5,s=.08,sp=7);TW=2.3
    def f(t,u):
        z0=5.9;d=1.85*min(t,1.35);zs=z0-1.85*1.35-.06;k=ss(1.35,1.62,t);tr=ss(1.70,2.18,t);se=ss(.55,.75,t)*(1-ss(1.95,2.1,t));lk=(.9*sin((t-.6)*6)*(t<1.5),-.7);w=ss(1.60,1.95,t)
        SW=2.28;SP=2.62;a=-1.35-.28*w if t<SW else lerp(-1.63,.16,((t-SW)/(SP-SW))**1.6) if t<SP else .16-.10*math.sin((t-SP)*26)*math.exp(-(t-SP)*6)+.115*bump(3.42,3.62,t);H1.set(a,lk if t<3.0 else (.7*sin(t*7),-.8),open_=1-.45*bump(1.0,1.6,t)-.3*(t>2.7),beam=(.35*sin((t-.6)*5),2.6,lerp(z0-1.0,zs,ss(.6,1.4,t))) if .55<t<2.0 else None);H2.set(1.35);Dr.set();bl.data.energy=520*se;qm(ss(1.05,1.22,t)*(1-ss(2.05,2.2,t))*(1+.06*sin(t*9)) if t<TW else 0)
        yw=PI-(PI-.12)*tr;use(n,0,0,0,yw);b=ss(SP-.02,SP+.05,t);op=ss(3.02,3.12,t);bp=bump(3.50,3.75,t)
        pose(n,torso=(.05+.26*tr*(1-ss(3.1,3.5,t)),0,.02*sin(t*32)*tr*(1-op)),head=(.03+.20*tr*(1-op)-.10*op+.22*bp,.22*op*sin((t-3.0)*5),.04*sin(t*3)))
        if t<1.35:walk(n,0,z0,PI,d,arms=0)
        elif t<1.70:settle(n,k,lambda:walk(n,0,z0,PI,1.85*1.35,arms=0),lambda:fst(n,0,zs,PI))
        else:fst(n,0,zs,yw,lead=.1+.16*bump(1.72,2.16,t),y=0);n['root'].location.z-=.10*tr*(1-ss(3.1,3.5,t))+.05*bp
        tray(n,P);lidon(P,L,.34+.05*bump(SP,SP+.2,t),rz=.05*sin(t*30)*b*math.exp(-max(0,t-SP)*3));mlook(n,eye=lerp(lerp(1.15,.05,ss(1.75,2.0,t)),1.35,op),brow=-.7 if t>1.7 else -.2,browY=lerp(.3,1.2,op),smile=-.45+.5*ss(3.3,3.7,t),mouth=.22*bump(2.0,3.1,t)+.12*op,ly=-.5*op*(t<3.6),nob=1);tags(1,n);Q.tick(max(0,t-SP)*1.8,0,2.2 if t>SP else -60,zs-.3,1.3)
        jt=.05*math.exp(-max(0,t-SP)*8)*sin(t*70)*(t>SP);v=max(0,t-TW);cam(t,TW,lambda:LK((.95-t*.12,2.35+t*.12,12.4-t*.75),(.02,4.35,1.0),47,.02,focus=(0,3.5,2.5),f=5),lambda:LK((.30-v*.15,2.30+jt,8.9-v*.3),(.03,2.32,3),42,-.03+.02*v,focus=(0,2.4,3.6),f=2.8))
    return f
# 11 --- a walk in the garden
@shot(2.8)
def stroll():
    H1,H2,Dr=yard(front=1);n=ren();P,L,S=pot();s=serena();l=livia();KEY(2600,(-2.6,4.6,-9.5),(0,2.2,-2.5));KEY(300,(-3.2,4.6,12.0),(0,2.2,6));LAY(rl((3.4,4.8,2.5),(0,2.4,-2),420,(1,.84,.70),1.3));staffon(s,(0,-.55,0),rz=SRZ)
    def f(t,u):
        z0=-.4;d=1.75*(t+.1);H1.set(.35*sin(t*3.2),(sin(t*8),.3*sin(t*5)),open_=.8);H2.set(1.35,(0,-.2));Dr.set();use(n,0,0,0,PI);pose(n,torso=(-.06,0,0),head=(-.08,.12*sin(t*2.4),.08*sin(t*3.6)));walk(n,0,z0,PI,d,arms=0);tray(n,P);lidon(P,L,rz=.03*sin(t*8));mlook(n,eye=1.0,browY=.6,brow=-.1,smile=.95,lx=.4*sin(t*2.4));tags(1,n)
        v=max(0,t-1.35);use(s,0,0,0,PI+.1 if t<1.35 else .12);YS=PI+.1 if t<1.35 else .12;pose(s,torso=(-.10*bump(1.35,2.2,t)+.04*sin(t*20)*(t>1.5),0,0),head=(-.04,.05*sin(t*15)*(t>1.5),.06));fst(s,1.5 if t<1.35 else 0,6.4 if t<1.35 else 8.2,YS);hand(s,'R',T_(s,-.62,.40,.42),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.42,.95+.02*sin(t*22),.52)(),(1,-.6,-.2));mlook(s,eye=1.4,brow=.55,browY=1.0,smile=-.7,mouth=1.15*mv(36,t,.6));skirtk(s,t);tags(1,s)
        if t<1.35:s['tag'].show(0,1-ss(.93,1.10,t))
        use(l,0,0,0,PI-.1);pose(l,head=(-.05,0,0));fst(l,-1.55,6.8,PI-.1);arms(l,t);mlook(l,eye=1.1,browY=.8,smile=.2);skirtk(l,t);tags(0,l)
        cam(t,1.35,lambda:LK((.75-t*.2,1.9,-7.9-d*.55),(.02,2.45,-.8-d*.5),41,.03,focus=(0,2.4,z0-d),f=3.4),lambda:LK((.10,2.35,13.3-v*.8),(.0,2.45,8),35,.05-.06*v,focus=(0,2.6,8.5),f=2.2))
    return f
S2.KEYS.update({k:1.0 for k in edl.DUR})
for k in list(SHOTS):
    if k.endswith('_') and k[:-1] in edl.DUR:SHOTS[k[:-1]]=SHOTS[k]
for k in list(SHOTS):
    if k in edl.DUR:DURS[k]=edl.DUR[k]
if __name__=='__main__':S2.main()
