"""EP.3 yard, second part: ice, the flying soup, the polite door, the plan."""
from shotsa import *
from shotsa import LK
from sets9 import _rm
IZ=2.4;IL=15.4    # the ice starts behind the first gate and runs to the door
def icelane(k=1):I=Ice(IZ,IL);return I
def skid(n,x,z,yaw,k=1,a=0):
    """sliding on the knees, body low"""
    pos(n['root'],x,-.52*k,z);rot(n['root'],0,yaw,0);s,c=math.sin(yaw),math.cos(yaw)
    for sd,q in(('R',-1),('L',1)):foot(n,sd,(x+q*.30*c-.52*s*k,.10*k,z-q*.30*s-.52*c*k),yaw,1.0*k)
def reachpot(n,P,t=0,dy=0):boxhands(n,.84,.22+dy,.60)
# 12 --- if the trap cannot see him, the floor will
@shot(2.4)
def ice_():
    H1,H2,Dr=yard(front=1);s=serena();n=ren();P,L,S=pot();I=icelane();KEY(1500,(-2.6,4.2,-9.5),(0,2.0,-3));KEY(500,(2.6,4.0,-1.0),(0,2.2,3.5));LAY(rl((3.4,4.8,4.5),(0,2.4,0),420,(.8,.9,1),1.3));staffon(s,(0,lambda:0,0) if 0 else (0,.0,0));Q=blocky.Cubes(80,2.0,2.6,(0xc8f0ff,0x8ad4ff,0xffffff),4,.08,7);bl=LAY(rl((0,1.2,2.6),(0,2.0,3.4),0,(.4,.8,1),.8))
    def f(t,u):
        T0=.62;k=clamp((t-T0)/.85)**.8 if t>T0 else 0;I.set(k*.86);H1.set(-1.35,(.6*sin(t*5),0),open_=.7);H2.set(1.35);Dr.set();up=ss(.05,.40,t)*(1-ss(.50,T0,t));d=ss(.50,T0,t);bl.data.energy=420*bump(T0-.02,T0+.9,t)
        use(s,0,0,0,PI);pose(s,torso=(-.12*up+.20*d,0,.04),head=(-.06*up+.06*d,.05,-.06));fst(s,.55,3.35,PI,lead=.18);hand(s,'R',lambda:T_(s,-.56,.42,.52)()+V((0,0,.62*up-.10*d)),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.70,.60+.5*d,.35)(),(1,-.5,-.2));mlook(s,eye=.85,brow=.7,browY=.4,smile=.95,mouth=.20*d);skirtk(s,t,.10*bump(T0,T0+.7,t))
        z0=-1.6;wv=1.5;TS=1.15;kk=ss(TS,TS+.3,t);use(n,0,0,0,PI);tw=ss(.95,1.35,t);w=ss(1.55,1.75,t)*sin((t-1.5)*13);pose(n,torso=(-.05-.10*w,.0,.10*w),head=(-.06,.62*tw,.05*sin(t*3)))
        if t<TS:walk(n,-.62,z0,PI,wv*t,arms=0)
        else:settle(n,kk,lambda:walk(n,-.62,z0,PI,wv*TS,arms=0),lambda:fst(n,-.62+.10*w,z0-wv*TS-.10,PI,lead=.12+.10*w))
        tray(n,P);lidon(P,L,rz=.05*w);mlook(n,eye=1.0+.45*ss(1.3,1.5,t),browY=.4+.9*ss(1.3,1.5,t),brow=-.2-.6*ss(1.3,1.5,t),smile=.7-1.2*ss(1.3,1.5,t),mouth=.30*ss(1.5,1.7,t),lx=.5*tw);tags(1,s,n);Q.tick(max(0,t-T0)*1.9,.55,.2 if t>T0 else -60,2.6,1.4)
        jt=.05*math.exp(-max(0,t-T0)*7)*sin(t*70)*(t>T0);LK((.95-u*.35,1.25+jt,-9.6-u*.5),(.0,1.95,-.5),41,-.05+.05*u,focus=(0,1.8,-3.2),f=4)
    return f
# 13 --- the whole pot of soup takes off
@shot(3.2)
def spill():
    H1,H2,Dr=yard(front=1);l=livia();n=ren();P,L,S=pot();I=icelane();B=Blob();c=candle(0,0,.40,y=0);candon(l,c,'L');KEY(1500,(-2.6,4.4,-10.5),(0,2.2,-4));KEY(700,(3.0,4.4,-6.0),(1.0,2.4,-1.5));LAY(rl((-3.4,4.8,2.5),(0,2.4,-3),460,(.8,.9,1),1.3));Q=blocky.Cubes(40,1.6,2.2,(0xc8f0ff,0xffffff),4,.06,6)
    def f(t,u):
        I.set(1);H1.set(-1.35,(0,0),open_=.6);H2.set(1.35);Dr.set();c(.40,1,t);T0=.70;q=max(0,t-T0);sl=t if t<1.5 else 1.5+(t-1.5)*.42      # the second camera sees it slowed down
        zz=-3.4-1.4*min(t,1.5)-.5*max(0,t-1.5);f1=ss(.25,.85,t);use(n,0,0,0,PI);w=sin(t*15)*(1-.7*f1)
        pose(n,torso=(-.42*f1+.10*w*(t<.7),.10*sin(t*6),.16*w),head=(-.30*f1,0,.10*w),legL=(-.95*f1+.35*w,0,.22*f1),legR=(-.55*f1-.35*w,0,-.22*f1),knL=.35+.3*f1,knR=.55)
        if t<.35:fst(n,-.35+.12*w,zz,PI,lead=.18+.22*w)
        else:h=.55*math.sin(PI*clamp((t-.35)/1.15)) if t<1.5 else .30+.12*sin((t-1.5)*2);pos(n['root'],-.35,h-.05,zz)
        e=ss(T0-.18,T0+.05,t)
        if t<T0-.18:tray(n,P);lidon(P,L,rz=.10*w)
        else:P.parent=n['torso'];P.location=(-.10*e,-.86-.10*e,.30+.42*e) if t<1.5 else (.58,-.95,.20);P.rotation_euler=(-.05-.75*e,.12*e*sin(t*6),0);boxhands(n,.92,.34+.36*e,.60) if t<1.5 else [hand(n,sd,lambda s=s:P.matrix_world@V((s*.60,0,.10)),(.6,-1,-.2)) for sd,s in(('L',1),('R',-1))];L.parent=None;L.scale=(1,1,1);k0=ss(0,.20,t-(T0-.18));pos(L,lerp(-.35,.95+.5*q,k0),lerp(2.05,2.6+3.4*q-2.6*q*q if t<1.5 else 4.3-.5*(t-1.5),k0),lerp(zz-.95,zz-.4,k0));rot(L,t*5,0,t*3)
        mlook(n,eye=1.5,brow=-.9,browY=1.4,smile=-.6,mouth=.25+.6*f1,ly=-.6*f1)
        hide(S,t>T0);bx_=(-.30,2.4+3.3*q-2.0*q*q if t<1.5 else 3.72+.22*sin((t-1.5)*1.6),zz-1.1);B.tick(sl*1.2,*(bx_ if t>T0-.02 else (0,-60,0)),k=.35+.75*ss(T0,T0+.35,t),sp=.45+.75*ss(T0,1.6,t)+.12*max(0,t-1.5))
        use(l,0,0,0,PI-.18);sh=ss(.02,.22,t);pose(l,torso=(.18*sh,0,.03*sin(t*18)*sh),head=(-.10*sh,.06,.05*sin(t*7)));fst(l,1.32,-1.7,PI-.18);hand(l,'L',lambda:T_(l,.62,.62,.46)(),(1,-.6,-.2));hand(l,'R',lambda:T_(l,-.60,.40+.75*sh,.50)(),(1,-.4,-.3));mlook(l,eye=1.4,brow=-.9,browY=1.3,smile=-.5,mouth=1.25*mv(45,t,.6)+.22*(t>.85));skirtk(l,t,.08*sh);tags(1 if t<1.5 else 0,l,n);Q.tick(t*1.4,-.35,.05,zz,1)
        v=max(0,t-1.5);cam(t,1.5,lambda:LK((.75-t*.15,1.85+.35*ss(.7,1.2,t),-10.0-t*.5),(.12,2.05+.75*ss(.75,1.25,t),-3),42,.03,focus=(0,2.2,-3.6),f=4),lambda:LK((2.55-v*.35,1.15,zz-5.0+v*.3),(-.16,3.05,zz-.7),42,-.10+.08*v,focus=(-.3,3.2,zz-1),f=3.6))
    return f
# 14 --- and lands
@shot(3.4)
def catch():
    H1,H2,Dr=yard(front=1);n=ren();P,L,S=pot();I=icelane();B=Blob();KY=KEY(1500,(-2.6,4.6,-12),(0,2.0,-7));KZ=KEY(0,(4.6,4.4,-10.2),(0,1.8,-12.5));LAY(rl((3.4,4.8,-5.0),(0,2.2,-9),460,(1,.84,.66),1.3));Q=blocky.Cubes(60,1.6,2.4,(0xc8f0ff,0xffffff,0x9adcff),4,.07,7);D_=blocky.Cubes(30,1.0,1.6,(0xf0b850,0xffe0a0),5,.05,6)
    def f(t,u):
        TC=1.30;TB=2.62;I.set(1);H1.set(-1.35);H2.set(1.35-.0*t,(.8*sin(t*5),-.6),open_=1);A=t<2.1;z=lerp(-5.2,-9.0,t/2.1) if A else lerp(-10.7,-12.55,1-(1-clamp((t-2.1)/(TB-2.1)))**1.3);use(n,0,0,0,PI);hit=bump(TC,TC+.45,t);b=bump(TB,TB+.40,t)
        lk=1-ss(TC+.2,TC+.6,t);pose(n,torso=(-.16*lk+.10*hit+.12*b,.04*sin(t*3),.05*sin(t*9)*(t<TB)),head=(-.30*lk+.12*b,(-.85 if not A else 0)*ss(TB+.15,TB+.5,t)-(.35 if not A else 0),.05*sin(t*5)))
        skid(n,0,z,PI);n['root'].location.z-=.05*hit
        tray(n,P,.30+.24*lk-.10*hit,.88);P.rotation_euler=(-.05+.10*lk,0,.0);boxhands(n,.86,.22+.24*lk-.10*hit,.60)
        pos(KY,-2.5,4.6,max(-13.3,z-6.6));KY.data.energy=1700 if A else 0;pos(KZ,4.2,4.4,-12.8);KZ.data.energy=0 if A else 900;y=lerp(4.4,1.75,clamp(t/TC)**1.8);on=t<TC;B.tick(t*2.0,*((.0,y,z-.92) if on else (0,-60,0)),k=1.10-.35*ss(TC-.35,TC,t),sp=1.25-.8*ss(.2,TC-.05,t));hide(S,on)
        TL=1.92;ly=lerp(5.6,0,clamp(t/TL)**1.7)
        if t<TL:L.parent=P;L.scale=(1,1,1);pos(L,.10*(1-clamp(t/TL)),.34+ly,0);rot(L,6.2*(1-clamp(t/TL)),0,1.4*(1-clamp(t/TL)))
        else:lidon(P,L,.34+.10*math.exp(-(t-TL)*7)*abs(sin((t-TL)*18)),rz=.10*sin(t*28)*math.exp(-(t-TL)*5))
        rl_=ss(TB+.15,TB+.4,t);mlook(n,eye=lerp(1.45,.08,ss(TC-.06,TC,t)*(1-ss(TL,TL+.12,t))),brow=-.8+.6*rl_,browY=1.2-.6*rl_,smile=-.4+1.35*rl_,mouth=.45*lk+.40*rl_,ly=-.6*lk+.2*rl_,nob=1);n['tag'].show(0,1);Q.tick(t*2.2,0,.05,z+.6,1.1);D_.tick(max(0,t-TC)*1.8,0,1.9 if TC<t<TC+.7 else -60,z-.9,.8)
        Dr.set(look=(0,-.5));jt=.05*math.exp(-max(0,t-TB)*8)*sin(t*70)*(t>TB)+.035*math.exp(-max(0,t-TC)*8)*sin(t*70)*(t>TC)
        cam(t,2.1,lambda:LK((1.25-t*.35,1.75+jt+.1*t,z-4.5+t*.1),(.0,2.75-.35*clamp(t/TC),z-.4),42,-.06+.06*t,focus=(0,2.2,z-.4),f=4),lambda:LK((4.5-(t-2.1)*.25,1.95+jt,-13.25),(-.05,1.72,z-.35),37,.04,focus=(0,1.8,z-.2),f=3))
    return f
# 15 --- "nobody is at the door"
@shot(4.2)
def door():
    H1,H2,Dr=yard(front=1);n=ren();P,L,S=pot();I=icelane();KEY(520,(3.0,5.0,-8.0),(0,3,-13));kb=KEY(1500,(-2.3,5.0,-13.3),(0,2.0,-11.2));eb=LAY(rl((0,6.4,-12.6),(0,2.4,-11.2),0,(.4,.8,1),.7));hide(Dr.E,0);DE=[o for o in bpy.context.scene.objects if 0]
    def f(t,u):
        I.set(1);H1.set(0);H2.set(1.2);B=t>=2.55;look=(.9*sin((t-.6)*4.2),-.25+.2*sin(t*3)) if .5<t<3.5 else (0,0);sp=mv(37,t,.6);Dr.set(look=look,open_=.92+.16*sp-.9*bump(3.62,3.86,t));eb.data.energy=60+240*sp;kb.data.energy=900 if B else 0
        yw=PI;zr=-11.35;w=ss(.15,.5,t);jp=abs(sin((t-2.9)*7.2))*.42*(2.9<t<3.77);pp=1
        use(n,0,0,0,yw);pose(n,torso=(-.02-.05*B,0,.05*sin(t*8)*B),head=(-.24-.10*B,.10*sin(t*3)*(not B),.05*sin(t*4)));fst(n,-.05,zr,yw,y=jp);tray(n,P);lidon(P,L,.34+.10*jp,rz=.05*sin(t*16)*B)
        if B:hand(n,'R',lambda:T_(n,-.62+.30*sin(t*15),1.62,.30)(),(1,-.3,-.2));P.location=(.06,-.86,.24)
        mlook(n,eye=1.2,brow=-.55,browY=1.0,smile=-.15+.5*bump(2.6,3.3,t)-.4*ss(3.6,3.9,t),mouth=.34*bump(2.7,3.5,t),ly=-.6);tags(1,n)
        v=max(0,t-2.55);cam(t,2.55,lambda:LK((.75-t*.12,1.75,-5.9-t*.35),(.02,3.75,-13),46,.02,focus=(0,4,-13),f=6),lambda:LK((.35-v*.15,4.75,-13.62),(-.06,1.95,-10.75),46,.05-.04*v,focus=(0,2.5,-11.5),f=3))
    return f
# 16 --- "this door opens for people with a number, dear"
@shot(2.9)
def laughs():
    H1,H2,Dr=yard(front=1);s=serena();l=livia();c=candle(0,0,.22,y=0);candon(l,c,'L');I=icelane();KEY(1300,(-2.6,4.4,-12.6),(0,2.3,-7.4));LAY(rl((3.4,4.8,-4.5),(0,2.4,-7.5),460,(1,.84,.70),1.3));staffon(s,(0,-.80,0),rz=.10)
    def f(t,u):
        I.set(1);H1.set(0);H2.set(1.35,(.5*sin(t*3),-.4));Dr.set();c(.22-.02*u,1,t);h=sin(t*15)*ss(2.3,2.5,t);use(s,0,0,0,PI+.16);pose(s,torso=(-.10+.05*h,.08*sin(t*1.8),.05),head=(-.14+.04*sin(t*6)+.05*h,-.10+.14*sin(t*1.5),.10));fst(s,-.42,-7.0,PI+.16);hand(s,'R',T_(s,-.70,.42,.40),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.34,1.20+.03*sin(t*5),.52)(),(1,-.6,-.2));mlook(s,eye=.62,brow=.4,browY=.55,smile=1.05,mouth=1.05*mv(38,t,.55)+.40*ss(2.45,2.6,t)*(.7+.3*sin(t*15)));skirtk(s,t)
        use(l,0,0,0,PI-.12);pose(l,torso=(.05,0,0),head=(.10+.05*sin(t*2),-.25,.04));fst(l,1.52,-5.6,PI-.12);hand(l,'L',lambda:T_(l,.44,.62,.58)(),(1,-.6,-.2));hand(l,'R',T_(l,-.2,.45,.56),(1,-.6,-.2));mlook(l,eye=1.05,brow=-.8,browY=.9,smile=-.4,lx=-.3,ly=.3);skirtk(l,t);tags(1,s,l)
        LK((-.20+u*.35,2.05,-12.9+u*.75),(.30,2.45,-6.5),42,.04-.04*u,focus=(-.3,2.5,-7.2),f=2.6)
    return f
# 17 --- two fingers of candle left
@shot(2.6)
def stuck():
    H1,H2,Dr=yard(front=1);n=ren();P,L,S=pot();l=livia();c=candle(0,0,.16,y=0,r=.095);candon(l,c,'L');I=icelane();KEY(900,(-2.6,4.2,-11.5),(0,2.2,-7));LAY(rl((3.4,4.8,-4.5),(0,2.4,-7.5),460,(1,.84,.70),1.3));KEY(700,(3.4,4.4,-8.6),(0,2,-13));fl=LAY(rl((.05,2.35,-8.3),(.05,2.3,-7),30,(1,.66,.28),.35));wx=[tball(.03,0,0,0,_rm('wax',0,0)) for _ in range(3)];ck=film.TICK if 0 else None
    def f(t,u):
        A=t<1.4;I.set(1);H1.set(0);H2.set(1.2);Dr.set(op=.012*max(0,sin(t*17))*(not A),look=(0,.2),open_=.45);c(.17-.03*t,.85+.12*sin(t*19),t);fl.data.energy=26+6*sin(t*13);use(l,0,0,0,PI+.40);pose(l,torso=(.04,0,0),head=(.20,-.10,.03*sin(t*2)));fst(l,.80 if A else 40,-7.0,PI+.40);hand(l,'L',lambda:V((0,8.05,1.86+.012*sin(t*3))),(1,-.6,-.2));hand(l,'R',T_(l,-.2,.45,.56),(1,-.6,-.2));mlook(l,eye=1.1,brow=-.9,browY=1.1,smile=-.5,lx=.3,ly=.45);skirtk(l,t);tags(0,l)
        for i,o in enumerate(wx):q=(t*.6+i*.33)%1;c_=l['armLH'].matrix_world.translation;o.location=(c_.x+.09*math.cos(i*2.2+.6),c_.y-.06+.09*math.sin(i*2.2-1.6),c_.z+.30-.12*q)
        v=max(0,t-1.4);ps=sin(v*13);use(n,0,0,0,.12);pose(n,torso=(-.34-.05*ps,0,.04*ps),head=(.10+.10*sin(v*9),.12*sin(v*4),.06*ps));fst(n,-.25,-12.55+.0,.12,lead=.30);z=-12.62;sl=(v*2.2)%1;n['_ik']=[q for q in n['_ik'] if q[0]!='l'];[foot(n,sd,(-.25+q*.28,.06*abs(sin((sl+o)*PI)) if ((sl+o)%1)>.7 else 0,-11.78+.42*(((sl+o)%1)/.7 if ((sl+o)%1)<.7 else 1-(((sl+o)%1)-.7)/.3)),.12) for sd,q,o in(('L',1,0),('R',-1,.5))];tray(n,P,.06,.88);lidon(P,L,rz=.04*ps);mlook(n,eye=.35+.1*ps,brow=.8,browY=.1,smile=-.7,mouth=.34);n['tag'].show(0,1)
        cam(t,1.4,lambda:LK((-.18-t*.08,2.62,-11.7+t*.35),(.14,2.42,-7.2),34,-.03,focus=(0,2.2,-8.1),f=1.8),lambda:LK((1.55-v*.2,1.95,-6.7-v*.25),(-.10,2.0,-13),40,.04,focus=(-.2,2.2,-12.4),f=3.4))
    return f
# 18 --- if it only opens for numbers, borrow one
@shot(3.0)
def idea():
    H1,H2,Dr=yard(front=1);n=ren();P,L,S=pot();g=gork();hy=hay(-4.9,5.2);I=icelane();KEY(1300,(-2.4,4.2,-8.4),(0,2.2,-12));KEY(2600,(-3.6,6.4,-3.0),(-4.9,2.2,5.2));R=Ribbon(lambda q:(.90+.16*sin(q*6),1.45+1.45*q,-11.55+.15*sin(q*4)),26,.08);vl=LAY(rl((0,3.9,-10.8),(0,3,-11.6),0,(1,.85,.5),.4));bt=bigtxt('640',-4.62,5.35,5.3,None,1.05,3)
    def f(t,u):
        A=t<1.5;I.set(1);H1.set(0);H2.set(1.35);Dr.set();b=ss(.95,1.12,t);use(n,0,0,0,.06);sn=bump(.30,.95,t);pose(n,torso=(.12-.16*b,0,0),head=(.26-.10*sn-.36*b,-.10+.05*sin(t*3)-.35*b,.06*sin(t*3)+.08*sn));fst(n,0,-12.35,.06);tray(n,P);lidon(P,L,rz=.10*sn);mlook(n,eye=lerp(.85,1.45,b),brow=lerp(-.7,.05,b),browY=lerp(.3,1.3,b),smile=lerp(-.5,.95,b),ly=.6*(1-b),lx=-.45*b,mouth=.22*b);n['tag'].show(0,1);R.tick(t,0,ss(.15,.7,t),.22);vl.data.energy=60*b
        use(g,0,0,0,PI);kk=sin(t*11);pose(g,torso=(.05,0,0),legL=(-.45-.5*kk,0,.24),legR=(-.45+.5*kk,0,-.24),knL=.7+.5*kk,knR=.7-.5*kk);pos(g['root'],-4.85,4.05,5.3);rot(g['root'],PI-.12+.05*sin(t*6),0,.10*sin(t*8));[hand(g,sd,T_(g,s*.9,1.0,.1),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))];mlook(g);g['tag'].show(0,0)
        bt(ss(1.95,2.15,t)*(1+.12*bump(1.95,2.35,t)+.03*sin(t*9)));v=max(0,t-1.5);cam(t,1.5,lambda:LK((.18-t*.08,2.35,-6.55-t*.35),(.02,2.42,-12.3),34,.03,focus=(0,2.5,-12),f=2.0),lambda:LK((-2.7+.1*v,2.9,-5.6),(-4.72,3.15+.05*v,5.2),28-2.2*v,.02,focus=(-4.9,2.5,5.2),f=8))
    return f
# 19 --- dinner bell
@shot(2.6)
def aroma():
    H1,H2,Dr=yard();n=ren();P,L,S=pot();I=icelane();KEY(900,(3.2,4.8,-7.0),(0,2.4,-12));gl=LAY(rl((0,1.7,-11.0),(0,2.6,-12),0,(1,.80,.40),.5));st=[]
    PA=lambda q:(1.25*ss(0,.20,q)-2.6*ss(.35,1,q)+.25*sin(q*8),1.72+.35*ss(0,.10,q)+1.5*ss(.2,.6,q)+.25*sin(q*9),-11.5+8.2*q)
    R=Ribbon(PA,130,.14)
    def f(t,u):
        I.set(1);H1.set(0);H2.set(1.30,(-.4,-.6));Dr.set(look=(.4*sin(t*2),-.3));T0=.45;o=ss(T0,T0+.22,t);fan=sin(t*12)*ss(.85,1.0,t);use(n,0,0,0,.0);pose(n,torso=(.02-.08*bump(T0,T0+.4,t),.05*sin(t*3),0),head=(.10-.12*o,.10*sin(t*2.6),.05*sin(t*4)));fst(n,.0,-12.35,0);tray(n,P);hand(n,'R',lambda:P.matrix_world@V((-.12,-.05,.66)) if 0 else T_(n,-.20,.86,.86)().lerp(T_(n,-.86,1.10+.10*sin(t*12)*o,.62)(),o),(1,-.4,-.2))
        if o<=0:lidon(P,L)
        else:L.parent=None;L.scale=(1,1,1);M=n['armRH'].matrix_world.translation;pl=P.matrix_world@V((0,0,.34));q=ss(0,.35,o);p=pl.lerp(M+V((-.10,-.10,-.10)),q);L.location=p;L.rotation_mode='XYZ';L.rotation_euler=(.55*o+.25*fan,.35*o,0)
        mlook(n,eye=1.05,brow=.35*ss(1.0,1.3,t),browY=.6,smile=1.0,mouth=.30*ss(.9,1.2,t),lx=-.25);n['tag'].show(0,1-ss(.62,.88,t));R.tick(t,0,ss(T0,2.3,t)*1.05,.16);gl.data.energy=130*o
        LK((1.05-u*.55,2.45+u*.35,-4.6+u*1.5),(-.12,2.25+.10*u,-11.6),42,.05-.07*u,focus=(0,2.4,-11.8),f=3.6)
    return f
# 20 --- "soup! MY soup!"
@shot(2.6)
def sniff():
    H1,H2,Dr=yard(h2=0);g=gork(shield=0);HX,HZ_=-4.9,5.2;hy=hay(HX,HZ_);keyy(560,-3.0,5.0,14,5);LAY(rl((0.5,5,2.0),(-4,2,5),520,(1,.84,.62),1.5));HQ=blocky.Cubes(130,2.4,3.4,(0xe8bc50,0xf4d47c,0xd8a43c),6,.11,8);R=Ribbon(lambda q:(lerp(1.6,HX+.35,q)+.3*sin(q*5),lerp(3.4,1.95,q)+.35*sin(q*9),lerp(3.4,HZ_+1.9,q)),84,.12);hb=blocky.Cubes(22,.55,.45,(0xf4d47c,0xe8bc50),3,.09,.01)
    def f(t,u):
        T0=.80;H1.set(0);Dr.set();st=1-ss(.32,.45,t);kk=sin(t*13)*st;R.tick(t,ss(.75,1.3,t),ss(-.1,.45,t),.5);q=t-T0;b=q>0
        if not b:use(g,0,0,0,PI);tw=.25*sin(t*22)*(t>.45);pose(g,torso=(.05,0,0),legL=(-.45-.5*kk-.25*(1-st),0,.24+tw*.4),legR=(-.45+.5*kk-.25*(1-st),0,-.24-tw*.4),knL=.7+.45*kk,knR=.7-.45*kk);pos(g['root'],HX+.05,3.98,HZ_+.1);rot(g['root'],PI-.12,PI+.2,.08*sin(t*9)*st);[hand(g,sd,T_(g,s*.9,1.0,.1),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        else:
            r=math.exp(-q*6)*math.cos(q*18);use(g,0,0,0,.42);pose(g,torso=(.05-.10*r,.05*sin(t*5),.05*sin(t*9)),head=(-.08+.05*sin(t*13),.18+.06*sin(t*6),.05*sin(t*8)));pos(g['root'],HX+.05,.62-.45*r*(q<.5),HZ_+.25);rot(g['root'],0,.42,0);wq=ss(0,.24,q);an=PI*(1-wq)
            if wq<1:pos(g['root'],HX+.05+1.7*sin(an)*.55,2.30-1.70*math.cos(an)+.55*sin(PI*wq),HZ_+.1+.15*wq);rot(g['root'],0,.42,an)
            [hand(g,sd,lambda s=s:T_(g,s*.80,1.25+.12*sin(t*14+s),.40)(),(1,-.3,-.2)) for sd,s in(('L',1),('R',-1))]
        mlook(g,eye=1.35,brow=.1,browY=1.0,smile=1.1,mouth=1.35*mv(39,t,.62)+.15*(t>2.3),lx=.35);g['tag'].show(0,1 if q>.05 else 0);HQ.tick(max(0,q)*1.6,HX,.9 if b else -60,HZ_+.2,1.4);hy.scale=(1+.12*bump(T0,T0+.35,t),)*2+(1+.10*bump(T0,T0+.35,t),)
        if b:H_=g['head'].matrix_world@V((0,0,.92));hb.tick(0,H_.x,H_.z,-H_.y,1)
        else:hb.tick(0,0,-60,0,1)
        LK((HX+1.5-u*.35,2.75,HZ_+9.0-u*1.3),(HX+.22,2.85,HZ_),41,-.03+.04*u,focus=(HX,2.8,HZ_+.6),f=3.6)
    return f
# 21 --- six hundred and forty levels of appetite
@shot(2.2)
def charge():
    H1,H2,Dr=yard(front=1);g=gork(shield=0);s=serena();I=icelane();KY=KEY(1800,(-2.6,4.8,-9),(0,2.6,-1));KEY(500,(3.0,4.2,-4),(1.9,2.2,1));Q=blocky.Cubes(110,2.2,2.6,(0xc8f0ff,0x8ad4ff,0xffffff),4,.13,9);R=Ribbon(lambda q:(1.35+.3*sin(q*9),2.9+.3*sin(q*8),lerp(-12,3.0,q)),80,.11);staffon(s,(0,-.05,0))
    def f(t,u):
        I.set(1);H1.set(1.0*math.cos(t*2.6+.3),(.6*sin(t*9),-.6));H2.set(1.35);Dr.set();z0=.8;v=3.55;d=v*(t+.12);z=z0-d;use(g,0,0,0,PI);pose(g,head=(-.05+.05*sin(t*21),.04*sin(t*9),.05*sin(t*17)));run(g,-.15,z0,PI,d,L=1.35,lean=.30,arms=0);[hand(g,sd,lambda s_=s_:T_(g,s_*(.62+.10*sin(t*14+s_)),.95+.16*sin(t*16+s_),.80)(),(1,-.3,-.2)) for sd,s_ in(('L',1),('R',-1))];mlook(g,eye=1.45,brow=.25,browY=.9,smile=1.25,mouth=.72+.14*sin(t*15),nob=1);g['tag'].show(0,1)
        pos(KY,-2.4,4.6,max(-13.3,z-8));sc=ss(1.9,.2,z-.8) if 0 else ss(.35,.75,t);hp=.45*math.sin(PI*clamp(sc));use(s,0,0,0,PI+.35);pose(s,torso=(-.28*sc,0,.16*sc),head=(-.12*sc,.45*sc,0));fst(s,2.20+.30*sc,-1.9,PI+.35,y=hp);hand(s,'R',T_(s,-.66,.42,.40),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.62,.4,.4)().lerp(T_(s,.8,1.25,.3)(),sc),(1,-.5,-.2));mlook(s,eye=1+.4*sc,browY=.4+.9*sc,brow=.3,smile=.3-.8*sc,mouth=.5*sc,lx=-.4);skirtk(s,t,.15*sc);tags(0,s)
        Q.tick((t*1.9)%2.2,-.15,.10,z+.9,1.3);R.tick(t,0,clamp((z+9.5)/13),.12)
        LK((.55-u*.6,1.45+.06*sin(t*26),z-8.2+u*1.7),(-.05,2.75,z),43,.06-.10*u,focus=(-.1,2.9,z),f=3)
    return f
# 22 --- the key is delivered
def hallback(B=-22.80):
    """what the open door shows: the far wall of the dining hall, as in the hall set"""
    ws,g=WS(),GD();wp=pbr('hws2','medieval_blocks_03',3.6,0xf6e6c8,val=1.30,world=1,mix=.42);wn=pbr('hwn','dark_wooden_planks',1.6,0x9a6238,val=1.35,world=1,mix=.35);lp=lampm('hsc',0xffb860,7.0);em=_rm('emb',0xff7a20,.4,emit=7)
    tb(11,8.2,.1,wp,0,4.1,B,0);tb(11,.012,8.6,pbr('hfl','monastery_stone_floor',3.2,0xd9c29a,world=1,val=.95,mix=.15),0,.012,B+4.6,0)
    tb(4.6,.45,.9,ws,0,3.45,B+.3,.05);tb(4.8,.12,1.0,g,0,3.72,B+.3,.02);[tb(.8,3.3,.8,ws,q*1.9,1.65,B+.3,.05) for q in(-1,1)];tb(3.0,3.2,.06,pbr('hrb','medieval_blocks_03',1.5,0x7a4a30,val=.7,world=1),0,1.6,B+.09,0)
    [prism(6,.24,.02,.2,1.3+.35*((i*7)%5)/4,em,-1.05+i*.35,B+.40) for i in range(7)]
    prism(24,1.25,1.25,-.10,.10,g,0,0,None,.03).__setattr__('rotation_euler',(PI/2,0,0));pos(bpy.context.scene.collection.objects[-1],0,5.55,B+.16);prism(24,1.06,1.06,-.12,.12,_rm('dbl',0x2f55b8,.45),0,0,None,.02).__setattr__('rotation_euler',(PI/2,0,0));pos(bpy.context.scene.collection.objects[-1],0,5.55,B+.20);tb(.78,.78,.26,g,0,5.55,B+.30,.05,rz=PI/4);tb(.50,.50,.30,_rm('ycr',0x2f7ae8,.1,emit=.8),0,5.55,B+.32,.05,rz=PI/4)
    for q in(-1,1):tb(2.6,2.4,.14,wn,q*3.75,1.2,B+.12,.02);tb(2.7,.13,.2,g,q*3.75,2.44,B+.14,.02);[tb(.09,2.2,.2,g,q*3.75+x,1.2,B+.15,.01) for x in(-.85,0,.85)];tb(.16,.6,.36,g,q*2.75,3.75,B+.26,.02);tb(.36,.5,.36,lp,q*2.75,4.25,B+.42,.05);prism(4,.34,.04,4.52,4.78,g,q*2.75,B+.42,None,.02,PI/4)
    fc=[_rm('fl%d'%i,k,.8) for i,k in enumerate((0x2f62c8,0xf6efe0,0xe8b040))];f_=lambda x:7.2-.55*(1-(x/5)**2);ttube([(x*.7,f_(x*.7),B+1.2) for x in range(-7,8)],1,WD(),None,.018)
    for i in range(13):x=-4.5+i*.75;y=f_(x);msh([(x-.24,y,B+1.2),(x+.24,y,B+1.2),(x,y-.56,B+1.25),(x,y-.05,B+1.18)],[(0,2,1),(0,1,2)],fc[i%3],None,.0)
    LAY(rl((0,6.6,B+5.2),(0,3.4,B),420,(1,.90,.76),2.2));LAY(rl((0,5.4,B+9.2),(0,1.4,B+5.6),260,(1,.88,.72),1.6))
@shot(3.4)
def launch():
    H1,H2,Dr=yard(front=1);hallback();g=gork(shield=0);n=ren();P,L,S=pot();I=icelane();KEY(1700,(-2.4,4.6,-13.6),(0,2.4,-8));KEY(620,(3.4,5.0,-6.0),(0,3,-13));LAY(rl((3.4,4.8,-5.0),(0,2.4,-9),460,(1,.84,.70),1.3));Q=DUST(90,4,s=.12,sp=10);W=blocky.Cubes(60,2.4,3.0,(0xffe08a,0xffffff,0x8ad4ff),6,.10,8);eb=LAY(rl((0,6.4,-12.6),(0,2.4,-11.2),0,(.4,.8,1),.7))
    def f(t,u):
        A=t<1.45;T0=.98;I.set(1);H1.set(0);lock=ss(.35,.5,t);a=lerp(1.35,1.62,lock) if t<.72 else lerp(1.62,-1.30,((t-.72)/.40)**1.6) if t<1.12 else lerp(-1.30,1.35,ss(1.16,2.2,t)) if A else 1.35;H2.set(a,(0,-1),beam=(0,3.0,-6.6-1.6*clamp(t/.9)) if .2<t<.80 else None)
        z=-4.5-4.1*min(t,T0);sd=ss(.58,.90,t);use(g,0,0,0,PI)
        if t<T0:pose(g,head=(-.05,0,.05*sin(t*17)));run(g,0,-4.5,PI,4.1*t,L=1.35,lean=.30,arms=0);[hand(g,sd_,lambda s_=s_:T_(g,s_*.62,1.0+.12*sin(t*16+s_),.80)(),(1,-.3,-.2)) for sd_,s_ in(('L',1),('R',-1))]
        elif A:q=t-T0;pose(g,torso=(-.25,0,0),head=(-.2,0,0),legL=(-.3,0,.4),legR=(.2,0,-.4),knL=.6,knR=.4);pos(g['root'],-.05+1.1*q,.3+4.6*q-1.5*q*q,z-8.0*q);rot(g['root'],.5+1.0*q,PI,-.7*q);[hand(g,sd_,T_(g,s_*1.1,1.2,.1),(1,-.4,-.2)) for sd_,s_ in(('L',1),('R',-1))]
        else:
            q=t-1.45;TH_=.22;op=ss(1.30,1.62,q);zz=lerp(-9.4,-13.1,clamp(q/TH_)) if q<TH_ else -13.1;sl=max(0,q-TH_);pose(g,torso=(0,0,.02*sin(t*30)*(q<.6)),head=(0,.6,0),legL=(-.05,0,.55),legR=(-.05,0,-.55),knL=.1,knR=.1);yy=.70-.18*ss(.35,1.2,sl)*(op<=0)-0;pos(g['root'],0,lerp(1.2,.62,ss(0,TH_,q))-.45*ss(.4,1.2,sl),zz-2.6*op-6*max(0,q-1.62));rot(g['root'],-1.1*op,PI,0);[hand(g,sd_,T_(g,s_*1.25,1.25,.18),(1,-.4,-.2)) for sd_,s_ in(('L',1),('R',-1))]
        mlook(g,eye=1.45,brow=.2 if t<T0 else -.9,browY=1.0,smile=1.2 if t<T0 else -.6,mouth=.8);g['tag'].show(0,1 if t<T0 else (1.0 if not A and t<2.7 else 0))
        use(n,0,0,0,lerp(0,-P2+.35,sd));yn=lerp(0,-P2+.35,sd) if A else PI+.55;pose(n,torso=(.02-.10*sd,0,-.05*sd),head=(-.04,.30*sd if A else -.35,.05*sin(t*4)));fst(n,lerp(0,-1.95,sd) if A else -2.05,-10.9 if A else -11.2,yn,y=.22*math.sin(PI*sd));tray(n,P);lidon(P,L,.34+.10*math.sin(PI*sd));mlook(n,eye=1.2+.2*sd,browY=.9,brow=-.1,smile=.6 if A else 1.0,mouth=.2*sd,lx=.4*sd);n['tag'].show(0,0)
        op=ss(1.30,1.75,t-1.45) if not A else 0;sp=mv(40,t,.6);Dr.set(op=op,look=(0,-.8) if t<1.9 else (.0,-.5),open_=1.0+.12*sp-.35*ss(1.7,1.8,t)*(1-ss(2.7,2.9,t)),glow=op);eb.data.energy=(80+260*sp)*(not A);Q.tick(max(0,t-T0)*2,0,2.2 if t>T0 and A else -60,z-.4,1.6);W.tick(max(0,t-1.67)*1.8,0,2.6 if t>1.67 else -60,-13.0,1.6)
        jt=.09*math.exp(-abs(t-T0)*9)*sin(t*70)*(t>T0)+.09*math.exp(-abs(t-1.67)*8)*sin(t*70)*(t>1.67)
        v=max(0,t-1.45);cam(t,1.45,lambda:LK((1.75-u*.3,1.75+jt,-15.0 if 0 else -13.55),(-.30,2.9,-7.4),50,-.05,focus=(0,2.8,-8.6),f=4),lambda:LK((1.0-v*.2,2.5+jt,-4.9-v*.4),(-.05,3.15,-13),45,.03,focus=(0,3,-13),f=5))
    return f
for k in list(SHOTS):
    if k in edl.DUR:DURS[k]=edl.DUR[k]
if __name__=='__main__':S2.main()
