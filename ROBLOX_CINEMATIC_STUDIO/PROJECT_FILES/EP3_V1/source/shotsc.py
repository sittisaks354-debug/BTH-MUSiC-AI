"""EP.3 third part: the table, the chair, the names, the night."""
from shotsa import *
from shotsa import LK
from sets9 import _rm
LN=T0-T1_
def flat(g,x,y,z,yaw=PI,r=1.50):
    """lying on the belly, head toward yaw; x,z is where the feet are"""
    pos(g['root'],x,y,z);rot(g['root'],r,yaw,0,'XYZ')
def hallkey(e=150,x=-2.4,y=4.2,z=7,tz=1,ty=2):return KEY(e,(x,y,z),(0,ty,tz))
def spoon(s=1):G=empty();g=GD();tball(.10*s,0,0,.0,g,G,(1,.32,1.35));tb(.035*s,.03*s,.42*s,g,0,.02*s,-.30*s,.01,G);return G
def bread(s=1):
    G=empty();a=_rm('brd',0xc8803a,.6);b=_rm('brd2',0xf6e2b4,.8);H=[empty(G),empty(G)]
    for i,q in enumerate((-1,1)):tb(.34*s,.24*s,.30*s,a,q*.17*s,0,0,.09,H[i]);tb(.03*s,.18*s,.23*s,b,q*.012*s,0,0,.01,H[i]);[tb(.03*s,.03*s,.20*s,b,q*(.12+.12*j)*s,.12*s,0,.01,H[i]) for j in range(2)]
    return G,H
# 23 --- the express delivery
@shot(3.0)
def slide():
    S=hall(dish=0,ch=((-1,1.6),(1,1.6),(-1,-1.2),(1,-1.2)));tb(3.36,3.16,.06,pbr('hrb','medieval_blocks_03',1.5,0x7a4a30,val=.7,world=1),0,1.6,-8.48,0);LAY(rl((0,.5,-7.75),(0,1.9,-8.6),46,(1,.56,.26),1.2));nearwall();a=alden3();g=gork(shield=0);cup=empty();prism(12,.10,.13,0,.24,GD(),0,0,cup,.02);KEY(520,(1.6,5.0,-5.6),(0,1.6,1.5));LAY(rl((3.2,4.2,1.6),(0,2.0,-4.4),420,(1,.93,.82),1.4));LAY(rl((3.2,4.4,-5.5),(0,1.6,-2),240,(1,.84,.62),1.4))
    PL=[(plate(0,0,1+i%2,None,0),q,z) for i,(q,z) in enumerate(((-.62,2.7),(.62,2.2),(-.60,.8),(.62,.3),(-.62,-1.0),(.60,-1.5)))];HQ=blocky.Cubes(44,1.6,2.0,(0xe8bc50,0xf4d47c,0xfaf0d0),6,.08,7)
    def f(t,u):
        S['tick'](t);[setattr(G,'scale',(1,1,.5)) for G,_ in S['FL'] if t>=1.85];T1=1.75;q=clamp(t/T1);hz=lerp(8.2,-2.05,1-(1-q)**2.0);st=ss(T1-.05,T1+.1,t);use(g,0,0,0,PI);pose(g,torso=(0,0,.05*sin(t*16)*(1-q)),head=(-1.05-.12*bump(T1+.2,T1+.7,t),.10*sin(t*11)*(1-q)+.10*sin(t*3)*st,.12*sin(t*13)*(1-q)),legL=(.15+.35*sin(t*14)*(1-q),0,.28),legR=(.15-.35*sin(t*14)*(1-q),0,-.28),knL=.3+.5*(1-q),knR=.3+.4*(1-q))
        flat(g,0,TY+.66,hz+3.05,PI,1.52);[hand(g,sd,lambda s=s:V((s*-1*(.62+.10*sin(t*15+s)*(1-q)),-(hz-.55-.25*(1-q)),TY+.26+.55*(1-q)*abs(sin(t*9+s)))),(1,.6,-.2)) for sd,s in(('L',1),('R',-1))];mlook(g,eye=lerp(1.45,1.0,st),brow=lerp(-.9,-.3,st),browY=lerp(1.3,.8,st),smile=lerp(-.6,1.15,ss(T1+.25,T1+.6,t)),mouth=.75*(1-ss(T1-.1,T1+.2,t))+.35*ss(T1+.35,T1+.7,t),nob=1);g['tag'].show(0,0)
        lf=ss(T1-.62,T1-.22,t)*(1-ss(T1+.35,T1+.8,t));use(a,0,0,0,0);sit(a,0,T1_-.78,0,.66);pose(a,torso=(.02,.06*sin(t*1.4),0),head=(.04+.05*ss(T1,T1+.3,t),.10*sin(t*1.7),.05*sin(t*2)));cy=TY+.03+.95*lf;hand(a,'R',lambda:V((-.52,-(T1_+.42),cy+.12)),(1,-.6,-.2));hand(a,'L',lambda:V((.52,-(T1_+.30),TY+.10)),(1,-.6,-.2));mlook(a,smile=.8,browY=.3,eye=.9);pos(cup,-.36,cy,T1_+.60);tags(1 if t>T1+.3 else 0,a)
        for i,(P,x,z) in enumerate(PL):
            T=T1*(1-math.sqrt(max(0,1-(8.2-z-.3)/(8.2+2.05))));p=max(0,t-T);s=-1 if x<0 else 1;y=TY+3.6*p-5.2*p*p;fl=.02;yy=max(fl,y) if p>0 else TY;pos(P,x+s*min(2.6,3.2*p),yy,z-1.4*min(p,.9));rot(P,3.5*min(p,.9)*(i%2-.5)*2 if yy>.05 else 0,0,s*-4.5*min(p,.85) if yy>.05 else PI*(i%2))
        HQ.tick(max(0,t-.15)*1.5,0,TY+.2,hz+.8,1.2);jt=.05*math.exp(-abs(t-T1)*8)*sin(t*70)*(t>T1)
        cam(t,1.85,lambda:LK((.85-t*.12,2.95+jt,-5.0-.10*t),(-.02,1.55,-.2),46,.05-.03*t,focus=(0,1.7,max(-2.2,hz)),f=5),lambda:LK((.55-(t-1.85)*.25,4.7,1.7-(t-1.85)*.35),(-.02,2.0,-4.1),34,-.03,focus=(0,2.2,-4.7),f=5))
    return f
# 24 --- "delivery!"
@shot(3.6)
def bring():
    S=hall(dish=0,ch=((-1,1.6),(1,1.6)));nearwall();n=ren();P,L,Q=pot();l=livia();c=candle(0,0,.10,y=0,r=.095);candon(l,c,'L');KY=KEY(520,(-2.4,4.4,1.0),(0,2,7.5));LAY(rl((3.0,4.4,2.5),(0,1.8,6),240,(1,.84,.62),1.4));D_=blocky.Cubes(24,.9,1.3,(0xf0b850,0xffe0a0),5,.045,5)
    def f(t,u):
        S['tick'](t);A=t<2.0;TS=1.55;z0=9.6;v=1.95;c(.10,.6+.2*sin(t*17),t);b=t-2.0;use(n,0,0,0,PI)
        if A:
            sp=ss(.45,.62,t)*(1-ss(1.45,1.7,t));pose(n,torso=(-.08*sp,0,0),head=(-.10*sp,.06*sin(t*3),.05*sin(t*4)))
            if t<TS:walk(n,0,z0,PI,v*t,arms=0)
            else:settle(n,ss(TS,TS+.3,t),lambda:walk(n,0,z0,PI,v*TS,arms=0),lambda:fst(n,0,z0-v*TS-.12,PI))
            tray(n,P);lidon(P,L,rz=.03*sin(t*9))
        else:
            k=ss(.0,.42,b);hit=bump(.42,.75,b);pose(n,torso=(.10+.42*k-.30*ss(.95,1.4,b),0,0),head=(-.05-.10*k-.05*ss(.95,1.4,b),.30*ss(1.0,1.4,b),.05*sin(t*4)));fst(n,.55,5.25,PI);P.parent=None;P.rotation_mode='XYZ';P.scale=(1,1,1);pos(P,.55,lerp(1.72,TY+.40,k**1.6),lerp(4.25,3.55,k));rot(P,0,0,0);lidon(P,L,.34+.20*bump(.42,.64,b)+.06*bump(.64,.78,b),rz=.12*sin(t*30)*hit);rel=ss(.72,1.42,b);[hand(n,sd,lambda s=s:P.matrix_world@V((s*-.62,.05,.18)) .lerp(T_(n,s*.62,.50+.10*ss(.95,1.45,b),.50)(),rel),(.6,-1,-.2)) for sd,s in(('L',1),('R',-1))]
        mlook(n,eye=1.05+.1*sin(t*3),brow=-.15,browY=.6,smile=1.0,mouth=1.1*mv(24,t,.6)+(.45*ss(1.0,1.3,b) if not A else 0));tags(1,n);D_.tick(max(0,b-.42)*1.8,.55,TY+.75 if b>.42 else -60,3.5,1)
        use(l,0,0,0,PI-.1);pose(l,head=(.05,-.1,0));walk(l,1.55,11.4 if A else 11.3,PI-.1,1.6*t,arms=0);hand(l,'L',lambda:T_(l,.40,.62,.58)(),(1,-.6,-.2));hand(l,'R',T_(l,-.2,.45,.56),(1,-.6,-.2));mlook(l,brow=-.5,browY=.8,smile=.1);skirtk(l,t);tags(0,l)
        w=max(0,b);cam(t,2.0,lambda:LK((.70-t*.15,1.75,2.6-t*.10),(.02,2.35,7.6),43,-.03+.02*t,focus=(0,2.4,7),f=3),lambda:LK((-1.55+w*.25,2.25,.55+w*.1),(.52,1.78,4.0),44,.05-.03*w,focus=(.55,1.5,3.5),f=2.6))
    return f
# 25 --- the seventh drop
@shot(3.8)
def drop():
    S=hall(dish=0,ch=((-1,-1.4),));n=ren();P,L,Q=pot();l=livia();c=candle(0,0,.07,y=0,r=.095);KEY(260,(4.6,3.6,6.6),(1,1.2,3.6));LAY(rl((-1.0,2.4,7.4),(1.2,1.0,4),90,(1,.84,.62),1.0));LAY(rl((3.4,2.6,6.6),(2.2,1.2,4),150,(1,.93,.82),.9));so=_rm('drp',0xb04c02,.03,emit=.05);d=empty();tball(.085,0,0,0,so,d);prism(18,.074,.004,.036,.235,so,0,0,d,.0);pt=tball(.030,0,0,0,so);gl=LAY(rl((1.75,1.1,4.4),(1.3,.8,3.9),3,(1,.80,.45),.25));tr=tball(.026,1.125,1.22,3.77,so,None,(1,5.0,.42))
    PX,PZ=1.18,3.80
    def f(t,u):
        S['tick'](t);c(.07,.42+.18*sin(t*19),t);A=t<1.9;pos(P,.62,TY+.40,3.45);lidon(P,L);use(n,0,0,0,PI);pose(n,head=(-.05,.25,.04*sin(t*3)));fst(n,-.45,4.9,PI);arms(n,t);mlook(n,smile=.9,browY=.5);tags(0,n)
        TD=1.55;g_=ss(.15,TD,t);y0=1.00;q=max(0,t-TD);y=y0-.10*g_-(.55*q*q if q>0 else 0);TC=2.62;hy=.44;k=ss(1.95,2.45,t);cat=t>TC;y=max(y,hy+.12) if not cat else -60;pos(d,PX,y,PZ);sz=(.35+.75*g_);d.scale=(sz*(1-.10*sin(t*11)),sz*(1-.10*sin(t*11)),sz*(1.0+.45*g_*(t<TD)+.15*sin(t*11)));pos(pt,PX,y0+.02,PZ);tr.scale=(1,.5,4.2*(.7+.5*g_))
        up=ss(2.75,3.10,t);w=ss(3.15,3.3,t);LX=2.42+(6 if A else 0);use(l,0,0,0,-P2+.50);pose(l,torso=(.42-.20*up,0,0),head=(.16*(1-up)-.12*up,.10+.10*up,.08*up));kneel(l,LX,4.05,-P2+.50,1);hand(l,'L',lambda:V((PX+.55*(1-k)+.02,-(PZ+.35*(1-k)),hy-.10*(1-k)-.10-.03*bump(TC,TC+.25,t))),(1,-.6,-.2));hand(l,'R',lambda:T_(l,-.52,.35,.46)().lerp(l['head'].matrix_world@V((.02,-.78,-.10)),up),(1,-.7,-.2));mlook(l,eye=1.1-.1*w,brow=-.4+.4*up,browY=.9,smile=-.1+.75*up,ly=.5*(1-up),lx=-.1);skirtk(l,t);tags(0,l)
        v=max(0,t-1.9);LATE
        cam(t,1.9,lambda:LK((2.75-t*.10,1.10,6.10-t*.10),(1.02,1.02,3.62),21,.03,focus=(PX,.95,PZ),f=2.4),lambda:LK((1.70+v*.06,1.45+.30*up,8.7-v*.25),(1.76,1.10+.34*up,4.0),36,-.04+.03*v,focus=(1.4+.6*up,.8+.8*up,4.1),f=3.6))
    LATE.append(lambda t:lie(c.G,Matrix.Translation(V((.35,-4.05,TY)))));return f
# 26 --- out goes the light
@shot(2.6)
def out():
    S=hall(dish=0,ch=((-1,1.6),(1,1.6),(-1,-1.2)));g=gork(shield=0);c=candle(.52,3.1,.05,r=.10);KEY(330,(-2.4,4.0,3.6),(-.6,2.0,-1.4));LAY(rl((3.0,3.6,1.0),(-.6,1.8,-1.4),180,(1,.84,.62),1.2));P=plate(0,0,0);bd=empty();tb(.46,.26,.30,_rm('brd',0xc8803a,.6),0,0,0,.09,bd);sm=[tball(.05,0,0,0,_rm('smk',0xd8dce8,.9,emit=.30,alpha=.055)) for _ in range(40)];hb=blocky.Cubes(16,.50,.35,(0xf4d47c,0xe8bc50),3,.08,.01)
    def f(t,u):
        S['tick'](t);TO=.72;fk=1 if t<TO-.35 else max(0,.55+.45*sin(t*40))*(1-ss(TO-.08,TO,t));c(.05,max(0,fk)*(1-ss(TO-.05,TO,t)),t)
        for i,o in enumerate(sm):q=(t-TO)*.85-i*.040;v=0<q<1.15;hide(o,not v);v and (pos(o,.52+(.05+.22*q)*sin(q*6+t*1.3),TY+.20+.85*q,3.1+.10*sin(q*7+1)),o.scale.__setitem__(slice(0,3),((.55+2.2*q)*(1-q/1.15)**.5,)*3))
        use(g,0,0,0,.22);sit(g,-.72,-1.35,.22,.80,fwd=.55);th=ss(1.15,1.45,t);ch=sin(t*17)*(t<1.15);pose(g,torso=(.05+.03*ch,.06*sin(t*2),0),head=(-.04+.05*ch-.05*th,.08*sin(t*2),.08*th+.03*sin(t*4)));hand(g,'R',lambda:T_(g,-.50,.42,.72)().lerp(T_(g,-.58,.98+.04*sin(t*9),.74)(),th),(1,-.6,-.2));hand(g,'L',lambda:T_(g,.40,.46+.06*ch,.72)(),(1,-.6,-.2));mlook(g,eye=1.0-.25*th,brow=.4,browY=.4,smile=.2+.75*th,mouth=.28*max(0,ch)+1.3*mv(42,t,.6));g['tag'].show(0,1)
        H_=g['head'].matrix_world@V((0,0,.98));pos(P,H_.x+.03,H_.z+.02,-H_.y);rot(P,.08*sin(t*5),0,.14+.05*sin(t*7));hb.tick(0,H_.x,H_.z-.25,-H_.y,1);pass
        LK((.22-u*.18,1.98,7.4-u*.55),(.0,1.92,1.0),33,.03-.02*u,focus=(.52,1.2,3.1) if 0 else (lerp(.4,-.5,ss(.75,1.1,t)),1.6,lerp(3.1,-.9,ss(.75,1.1,t))),f=2.4)
    LATE.append(lambda t:lie(bd,Matrix.Translation(g['armLH'].matrix_world.translation+V((0,-.16,.26)))));return f
# 27 --- "don't thank me"
@shot(3.2)
def thanks():
    S=hall(ch=((-1,-1.4),));n=ren();l=livia();hallkey(300,-2.4,4.2,10,6,2);LAY(rl((3.0,3.8,3.0),(0,2,6),220,(1,.84,.62),1.2))
    def f(t,u):
        S['tick'](t);b=ss(.10,.45,t)*(1-ss(.85,1.2,t));use(n,0,0,0,P2-.95);pose(n,torso=(.05+.55*b,0,0),head=(.02+.20*b,-.05,.04*sin(t*3)));fst(n,-1.05,5.7,P2-.95);[hand(n,sd,lambda s=s:T_(n,s*.60,-.05,.25)(),(1,-.5,-.2)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.0,browY=.6,brow=-.3,smile=1.0-.55*ss(1.7,2.4,t),lx=.35)
        aw=ss(1.0,1.45,t);use(l,0,0,0,-P2+.95);pose(l,torso=(.03,.10*aw,0),head=(.06+.16*aw,.05+.62*aw,-.06*aw+.03*sin(t*2)));fst(l,.92,6.0,-P2+.95);[hand(l,sd,lambda s=s:T_(l,s*(.12+.03*sin(t*4)),.36,.58)(),(1,-.6,-.2)) for sd,s in(('L',1),('R',-1))];mlook(l,eye=lerp(1.05,.78,aw),brow=-.9,browY=.8,smile=-.35,mouth=mv(41,t),ly=.35*aw,lx=.25*aw,wet=.5*aw);skirtk(l,t);tags(1,n,l)
        LK((.02+u*.22,2.30,13.1-u*.55),(.04+.05*u,2.34,5.8),36,-.02+.03*u,focus=(.4,2.4,6.2),f=2.4)
    return f
# 28 --- the seat beside him
@shot(2.8)
def chair_():
    S=hall(ch=((-1,1.6),(-1,-1.4)));n=ren();a=alden3();C=chair(1.55,-1.6,-P2);nearwall();KA=KEY(520,(-.6,4.4,1.6),(2.4,2,-2));KB=LAY(rl((3.8,4.0,-1.6),(1.6,2.1,2.6),0,(1,.93,.82),1.3));LAY(rl((4.4,3.6,1.0),(2,1.8,-1.6),240,(.8,.88,1),1.3));DU=DUST(26,4,s=.05,sp=2);plate(-.62,1.6);plate(-.62,-1.4)
    def f(t,u):
        S['tick'](t);pl=ss(.25,.85,t);x=lerp(1.45,2.02,pl);pos(C,x,0,-1.6);rot(C,0,-P2+.45*pl,0);pt=ss(1.05,1.25,t);tp=abs(sin((t-1.25)*8))*(1.25<t<2.05);KA.data.energy=520 if t<1.55 else 90;KB.data.energy=0 if t<1.55 else 420;use(a,0,0,0,-.35);pose(a,torso=(.10+.12*(1-pl)+.06*pt,-.10,0),head=(-.04-.05*pt,.30-.10*pt,.06+.04*sin(t*3)));fst(a,2.72+.22*pl,-2.35,-.35,lead=.16);hand(a,'L',lambda:V((x+.62,2.15,1.45)),(1,-.6,-.2));hand(a,'R',lambda:V((x-.32,1.95,1.95)).lerp(V((x-.12,1.55,.98+.22*tp)),pt),(1,-.6,-.2));mlook(a,smile=1.0,browY=.45,lx=-.35);DU.tick(t*1.2,x,.05,-1.4,.7)
        ap=ss(1.2,1.7,t);use(n,0,0,0,PI-.10);pose(n,torso=(-.05*ap,0,.02*sin(t*3)),head=(-.05,-.10-.08*ap,.06*sin(t*3)));fst(n,1.72,2.7,PI-.10,y=.05*abs(sin(t*9))*(1.3963<t<2.0944));[hand(n,sd,lambda s=s:T_(n,s*.5,.1,.35)().lerp(T_(n,s*.20,.62,.55)(),ap),(1,-.5,-.2)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.45-.35*ss(2.1,2.4,t),browY=1.3-.5*ss(2.1,2.4,t),smile=.05+1.0*ss(2.1,2.4,t),mouth=.30*(1-ss(2.1,2.4,t)));tags(1,a);tags(1 if t>1.55 else 0,n)
        cam(t,1.55,lambda:LK((.75+t*.08,2.75,3.0-t*.30),(2.22,1.72,-2.0),44,-.03+.03*t,focus=(2.5,2.2,-2.2),f=4.4),lambda:LK((2.45-(t-1.55)*.12,2.25,-1.15+(t-1.55)*.22),(1.70,2.30,2.7),39,.03,focus=(1.7,2.4,2.4),f=3))
    return f
# 29 --- his mother's soup
@shot(4.8)
def soup():
    S=hall(ch=((1,-1.6),(-1,1.6)));n=ren();a=alden3();B=sbowl(.92,TY,-1.6);sp=spoon(.72);KA=KEY(260,(-2.4,3.6,.6),(1.4,1.9,-1.6));LAY(rl((3.4,3.6,-4.0),(1.6,2,-1.7),240,(1,.84,.62),1.2));gm=LAY(rl((.2,2.3,-.6),(1.6,2.1,-1.6),0,(1,.78,.42),.7));tr=[tball(.021,0,0,0,_rm('tear',0xaedcff,.03,emit=.35)) for _ in range(2)];stm=blocky.Cubes(24,.30,.75,(0xfff4dc,0xffe0a0),6,.030,.9);so=tball(.085,0,0,0,_rm('drp',0xffa820,.04,emit=.35));so.scale=(1,1.2,.3)
    def f(t,u):
        S['tick'](t);yw=-P2+.62;k=ss(.12,.75,t);e=ss(.75,.95,t)*(1-ss(1.05,1.25,t));w=ss(1.35,2.2,t);use(n,0,0,0,yw);sit(n,1.72,-1.6,yw,.66);pose(n,torso=(.12+.05*e,-.05,0),head=(.12-.05*k+.04*sin(t*1.7)*w+.12*ss(3.4,4.3,t),.05-.10*w,.05*sin(t*1.4)));mth=lambda y=0:n['head'].matrix_world@V((0,-.56,-.14+y));bl=V((1.02,1.40,TY+.30));hand(n,'R',lambda:(bl+V((.05,-.25,.10))).lerp(mth()+V((.08,-.34,-.32)),k*(1-ss(1.25,1.8,t))),(1,-.6,-.2));hand(n,'L',lambda:V((1.18,1.18,TY+.14)),(1,-.6,-.2))
        mlook(n,eye=lerp(1.0,1.15,w)-.35*e,brow=lerp(-.2,-.95,w),browY=.7+.4*w,smile=lerp(.6,.25,w),mouth=.42*e,ly=.35*(1-w)-.1*w,lx=-.1,wet=w);gm.data.energy=36*w;n['tag'].show(0,1 if t<2 else 0);stm.tick(t,.92,TY+.25,-1.6,1)
        use(a,0,0,0,.25);sit(a,.0,T1_-.70,.25,.66);pose(a,torso=(.02,.06,0),head=(.02,.42+.05*sin(t),.04));arms(a,t);mlook(a,smile=.5-.6*ss(2.0,3.0,t),brow=-.3*ss(2.0,3.0,t),browY=.3,lx=.3);tags(0,a)
        v=max(0,t-2.0);cam(t,2.0,lambda:LK((-.15+t*.08,2.05,3.0-t*.20),(1.35,1.95,-1.8),36,.02,focus=(1.45,2.0,-1.5),f=2.2),lambda:LK((.10+v*.07,2.12,.92-v*.14),(1.50,2.10,-1.62),33,-.02,focus=(1.6,2.2,-1.5),f=1.7))
    def tk(t):
        H_=n['head'].matrix_world;h=n['armRH'].matrix_world.translation;m=H_@V((0,-.56,-.14));dv=(m-h);dv.normalize();lie(sp,Matrix.Translation(h+dv*.42+V((0,0,.02)))@dv.to_track_quat('-Y','Z').to_matrix().to_4x4());so.location=h+dv*.42+V((0,0,.05));hide(so,t>1.0);[hide(o_,t>1.99) for o_ in sp.children]
        for i,(o,s) in enumerate(zip(tr,(-1,1))):q=clamp((t-2.55-.35*i)/1.5);o.location=H_@V((s*.24,-.475,.36-.34*q**1.4));z=ss(2.35+.35*i,2.65+.35*i,t)*(q<1);o.scale=(z,z*.6,z*1.4)
    LATE.append(tk);return f
# 30 --- half of everything
@shot(4.2)
def bread_():
    S=hall(ch=((1,-1.6),(-1,1.6)));n=ren();a=alden3();G,H=bread(1.15);sbowl(.92,TY,-1.6);lie(S['c'][2].G,Matrix.Translation(V((-.62,1.2,TY))));KEY(300,(-2.2,3.8,.4),(.6,1.9,-3));LAY(rl((3.4,3.6,-3.4),(.6,2,-3),240,(1,.84,.62),1.2));CR=blocky.Cubes(26,.5,.7,(0xf6e2b4,0xc8803a),5,.035,4)
    def f(t,u):
        S['tick'](t);TB=.55;s=ss(TB,TB+.22,t);A=t<2.35;of=ss(.80,1.10,t);v=max(0,t-2.35);tk_=ss(.55,.98,v);use(a,0,0,0,.38);sit(a,.0,T1_-.62,.38,.66);pose(a,torso=(.05+.10*of,.08*of,0),head=(.10-.10*of,.10+.18*of,.05+.03*sin(t*3)));c0=T_(a,.05,.62,.80);dx=.10+.22*s
        hand(a,'R',lambda:T_(a,-.22-.16*s,.52,.80)(),(1,-.6,-.2));hand(a,'L',lambda:T_(a,.22+.10*s,.52,.80)().lerp(V((1.02,2.75,1.62)),of*(1-.35*ss(1.05,1.40,v))),(1,-.6,-.2));mlook(a,smile=.75-.15*of,browY=.35,brow=-.25*of,mouth=mv(27,t),lx=.45*of,ly=.4*(1-of))
        yw=-P2+.75;use(n,0,0,0,yw);sit(n,1.72,-1.6,yw,.66);ny=ss(.10,.35,v);pose(n,torso=(.06+.05*tk_,0,0),head=(.04-.06*ny+.06*sin(t*9)*(.45<v<.95),(-.55+.35*ny) if not A else -.55,.06*sin(t*2)));hand(n,'L',lambda:T_(n,.30,.30,.62)(),(1,-.6,-.2));hand(n,'R',lambda:T_(n,-.36,.36,.62)().lerp(a['armLH'].matrix_world.translation+V((.26,-.12,.16)),tk_ if v<1.05 else 1).lerp(T_(n,-.16,.66,.70)(),ss(1.05,1.70,v)),(1,-.6,-.2));mlook(n,eye=1.1,brow=-.65+.4*ny,browY=.9,smile=.35+.75*ny,mouth=1.05*mv(22,t,.6),wet=1.0,lx=-.35 if A else -.15);tags(1,n,a) if A else tags(0,n,a);CR.tick(max(0,t-TB)*1.7,.12,1.75 if t>TB else -60,T1_+.30,.6)
        cam(t,2.35,lambda:LK((-.55+t*.10,2.25,1.75-t*.18),(.42,2.10,-3.6),37,-.02,focus=(.2,2.2,-4.2),f=2.4),lambda:LK((-.05+v*.07,2.20,1.10-v*.16),(1.52,2.02,-1.75),35,.02,focus=(1.55,2.1,-1.5),f=2.0))
    def tk(t):
        s=ss(.55,.77,t);R_=a['armRH'].matrix_world.translation;L_=a['armLH'].matrix_world.translation;m=(R_+L_)/2;q=ss(.55,.72,t);v=max(0,t-2.35);nh=n['armRH'].matrix_world.translation
        for h,p,sg in((H[0],R_,1),(H[1],L_,-1)):
            c_=m+V((0,-.20,.20));b=(p+V((0,-.20,.24)));loc=c_.lerp(b,q)
            if sg==-1 and v>.98:loc=nh+V((-.02,-.20,.22))
            elif sg==-1 and v>.62:loc=loc.lerp(nh+V((-.02,-.20,.22)),ss(.62,.98,v))
            h.parent=None;h.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(.35*sg*q,4,'Y')
    LATE.append(tk);return f
# 31 --- a spoon falls
UH=float(__import__('os').environ.get('UH','.9'))
@shot(2.2)
def under():
    S=hall(ch=());C=chair(1.72,-1.6,-P2);n=ren();sp=spoon(1.5);KEY(250,(3.6,2.6,3.4),(1.4,.8,-1.4));LAY(rl((3.6,2.4,.4),(1.4,.6,-1.5),160,(1,.84,.62),1.0))
    def f(t,u):
        S['tick'](t);T0=.42;q=t-T0;y=max(.07,1.10-6.2*max(0,t-.0)**2) if q<0 else .07+abs(math.sin(q*9.5))*.42*math.exp(-q*3.6);pos(sp,.92+.30*clamp(t/1.1),y,-.72);rot(sp,.25+3.2*min(1.0,t)*(1-ss(.9,1.15,t)),1.0+2.4*ss(0,1.1,t),0);b=ss(.85,1.45,t);yw=-P2+.62
        use(n,0,0,0,yw);sit(n,1.72,-1.6,yw,.66);pose(n,torso=(.10+.95*b,-.10*b,-.10*b),head=(-.55*b,UH*b,.12*b+.05*sin(t*4)*b));hand(n,'R',lambda:T_(n,-.40,.30,.60)().lerp(V((1.14,.62,.34)),b),(1,-.6,-.2));hand(n,'L',lambda:V((1.05,1.62,TY+.10)),(1,-.4,-.2));mlook(n,eye=1.2,browY=1.0,brow=-.1,smile=.2,mouth=.18*ss(1.5,1.7,t),lx=.2);tags(0,n)
        LK((2.05-u*.15,.70,3.3-u*.35),(1.36,.92,-1.3),36,.05-.03*u,focus=(1.2,.6,-1.0),f=3.6)
    return f
NM=('โบ','ต้น','พลอย','โชค','อิน','ก้อง','ฝน','นุ่น','เมฆ')
def ltext(d,x,y,s,size,fill,maxw):   # looped letters: easier to read as a carved name
    from PIL import ImageFont
    p='/usr/share/fonts/opentype/tlwg/Loma-Bold.otf';F=ImageFont.truetype(p,size);b=d.textbbox((0,0),s,font=F)
    while b[2]-b[0]>maxw:size-=3;F=ImageFont.truetype(p,size);b=d.textbbox((0,0),s,font=F)
    d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),s,font=F,fill=fill,stroke_width=max(1,size//(45 if size<200 else 120)),stroke_fill=fill)
def board():
    """photographed planks with the names really cut in: pale fresh wood, a dark upper edge, and a height map so that the lamp rakes across them"""
    import cv2,numpy as np
    from PIL import Image,ImageDraw
    W_,H_=1280,2400;p=D+'ep02/tex_names3.png';ph=D+'ep02/tex_names3h.png'
    if not(os.path.exists(p) and os.path.exists(ph)):
        w=cv2.imread(D+'v8/tx/dark_wooden_planks_diff.jpg').astype('f4')/255;w=cv2.resize(w,(W_,W_),interpolation=cv2.INTER_CUBIC);w=np.vstack([w,w[::-1]])[:H_];g=w.mean(2,keepdims=True);w=np.clip((g*.75+w*.25)*np.array((.60,.95,1.42),'f4')*.86,0,1)
        old=Image.new('L',(W_,H_));new_=Image.new('L',(W_,H_));cut=Image.new('L',(W_,H_));do,dn,dc=map(ImageDraw.Draw,(old,new_,cut));R=random.Random(4)
        for i,s in enumerate(NM):
            x,y=(340 if i%2==0 else 910),220+i//2*350+(80 if i%2 else 0);ltext(do,x,y,s,236,255,520);q=R.choice((-1,1));n_=9
            P=[(x-262+524*k/n_,y+28+q*40*(2*k/n_-1)+R.uniform(-4,4)) for k in range(n_+1)];dc.polygon([(a,b-(11 if 0<k<n_ else 1)-R.uniform(0,4)) for k,(a,b) in enumerate(P)]+[(a,b+(11 if 0<k<n_ else 1)+R.uniform(0,4)) for k,(a,b) in list(enumerate(P))[::-1]],fill=255)
        ltext(dn,640,2060,'เรน',500,255,940);O,N_,C=[np.asarray(m).astype('f4')[...,None]/255 for m in(old,new_,cut)];M=np.maximum(O,N_)
        gr=.80+.75*(g[np.arange(H_)[::-1]] if 0 else np.vstack([cv2.resize(g,(W_,W_))[...,None],cv2.resize(g,(W_,W_))[::-1,:,None]])[:H_]);B=lambda m,s:cv2.GaussianBlur(m,(0,0),s)[...,None];S_=lambda m,dx,dy:np.roll(m,(dy,dx),(0,1))
        halo=B(M,9)*(1-M);w*=1-.45*halo
        fr=np.array((.50,.74,.92),'f4')*gr;fo=np.array((.42,.62,.78),'f4')*gr;im=w*(1-O)+fo*O;im=im*(1-N_)+fr*N_
        edge=np.clip(M-B(S_(M,7,11),3),0,1)*M;im*=1-.62*edge;lit=np.clip(M-B(S_(M,-6,-9),3),0,1)*M;im=im+lit*.16
        im=im*(1-B(C,7)*.35);im=im*(1-C)+np.array((.02,.05,.13),'f4')*C;ce=np.clip(C-S_(C,0,-5),0,1);im=im*(1-ce*.8)+np.array((.10,.22,.62),'f4')*ce*.8
        h=1-.75*B(M,2.2)-.9*B(C,2.0)+.25*(g-.3);q=p+'.%d.png'%os.getpid();cv2.imwrite(q,(np.clip(im,0,1)*255).astype('u1'));os.replace(q,p);q=ph+'.%d.png'%os.getpid();cv2.imwrite(q,(np.clip(h,0,1)*255).astype('u1'));os.replace(q,ph)
    m=bpy.data.materials.get('pxnames3')
    if m:return m
    m=bpy.data.materials.new('pxnames3');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);k=t.nodes.new('ShaderNodeTexImage');k.image=bpy.data.images.load(ph);k.image.colorspace_settings.name='Non-Color';u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.75;u.inputs['Distance'].default_value=.035
    t.links.new(k.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal']);t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.05;b.inputs['Roughness'].default_value=.62;return m
# 32 --- nine names, crossed out
@shot(4.2)
def names():
    S=hall(ch=(),top=0,dish=0);G=empty();pos(G,0,1.5,-1.5);rot(G,-.12,0,0);w=pbr('chw','dark_wooden_planks',1.0,val=1.5);film.card(1.6,3.0,board(),0,0,.06,G);[tb(.16,3.3,.30,w,q*.88,0,0,.03,G) for q in(-1,1)];[tb(1.9,.16,.30,w,0,q*1.58,0,.03,G) for q in(-1,1)];KEY(120,(-3.0,3.4,.2),(0,1.4,-1.4));cl=LAY(rl((-1.25,2.6,-.75),(.1,2.1,-1.5),17,(1,.74,.42),.35));gl=LAY(rl((.5,.9,.6),(0,.5,-1.4),0,(1,.80,.42),.4));n=ren();SH=[tb(.10,.02,.05,_rm('shv',0xf4d49a,.7),0,0,0,.008,None) for _ in range(9)];R=random.Random(3);sp=[(R.uniform(-.55,.55),R.uniform(0,1),R.uniform(1.5,4),R.uniform(0,6)) for _ in SH]
    def f(t,u):
        S['tick'](t);A=t<2.3;v=max(0,t-2.3);k=ss(1.25,2.25,t);cl.location=V((-1.15+.35*sin(t*1.1),.62,lerp(2.75,1.05,ss(.1,2.2,t)))) if A else V((-1.0+.25*sin(t*1.5),.55,.95));cl.data.energy=17*(1+.10*sin(t*13)+.07*sin(t*21));d_=ss(-.3,1.7,t);gl.data.energy=10*ss(1.5,2.4,t)+14*(not A);use(n,0,0,0,PI);use(n,0,0,0,PI-.2);pose(n);fst(n,30,0,0);tags(0,n)
        [hand(n,'R',lambda:V((0,0,0)),(1,-.6,-.2)) for _ in()]
        for o,(x,p,w_,a) in zip(SH,sp):q=(p+t*.42)%1;pos(o,x*.8+.08*sin(t*w_+a),lerp(1.05,.02,q),-1.15+.12*sin(a));rot(o,t*w_,a,t*w_*.7);hide(o,A and t<1.5)
        cam(t,2.3,lambda:LK((lerp(-.62,.10,d_),lerp(2.72,1.25,k)-.14*d_*(1-k),lerp(2.05+.55*d_,2.45,k)),(lerp(-.10,0,d_),lerp(2.36-.20*d_,.92,k),-1.5),33,lerp(-.05,.03,d_),focus=(0,lerp(2.1,.9,k),-1.4),f=3),lambda:LK((-.42+v*.16,1.0,2.05-v*.30),(.0,.62,-1.4),28,-.05+.03*v,focus=(0,.5,-1.35),f=2))
    return f
# 33 --- he thinks it is a welcome
@shot(2.6)
def glad():
    S=hall(ch=(),dish=0,top=0);n=ren();l=livia();G=empty();pos(G,-1.22,1.10,3.9);rot(G,0,1.12,0);w=pbr('chw','dark_wooden_planks',1.0,val=1.5);film.card(1.0,1.9,board(),0,0,.06,G);tb(1.16,2.05,.10,w,0,0,0,.03,G);[tb(.10,1.1,.10,w,q*.5,-1.0,-.5,.02,G) for q in(-1,1)];hallkey(260,-1.8,3.6,8.6,4,1.6);LAY(rl((3.2,3.8,2.0),(.6,2,3.6),240,(1,.84,.62),1.2))
    def f(t,u):
        S['tick'](t);yw=-.30;use(n,0,0,0,yw);h=.5+.5*sin(t*4);pose(n,torso=(.18,.04*sin(t*3),.03*sin(t*2)),head=(-.04+.05*sin(t*5),-.42+.40*ss(.5,1.0,t),.10*ss(.6,1.0,t)+.05*sin(t*3)));kneel(n,-.12,4.3,yw,1);hand(n,'R',lambda:V((-.86,-4.62,.74+.02*sin(t*4))),(1,-.6,-.2));hand(n,'L',lambda:T_(n,.12,.66+.03*h,.52)(),(1,-.6,-.2));mlook(n,eye=1.1-.25*bump(1.0,1.5,t),browY=.7,brow=-.35,smile=1.25,mouth=.30+.10*sin(t*6),wet=.8);tags(0,n)
        g=ss(.35,.75,t);use(l,0,0,0,-.18);pose(l,torso=(-.10*g+.02*sin(t*17)*g,0,0),head=(.12-.05*g,-.10,.03*sin(t*15)*g));fst(l,1.02,1.6,-.18);hand(l,'R',lambda:T_(l,-.28,.42,.55)().lerp(l['head'].matrix_world@V((-.16,-.80,-.10)),0*g).lerp(T_(l,-.10,.98,.52)(),g),(1,-.7,-.2));hand(l,'L',lambda:T_(l,.28,.42,.55)().lerp(T_(l,.14,.92,.54)(),g),(1,-.7,-.2));mlook(l,eye=1.35,brow=-1.0,browY=1.3,smile=-.6,mouth=.20*g,lx=-.35,ly=.35);skirtk(l,t);tags(0,l)
        LK((.18+u*.18,1.85,9.6-u*.6),(.12,1.75,3.6),37,.02-.03*u,focus=(lerp(-.1,.9,ss(1.25,1.65,t)),2.0,lerp(4.7,1.9,ss(1.25,1.65,t))),f=1.7)
    return f
# ---------------------------------------------------------------- that night
NX,NZ=-4.6,5.2
def night(h=1):
    H=yard(night=2,h2=0);H[0].set(0,open_=.05);H[2].set(open_=.1);hy=hay(NX,NZ) if h else None;KEY(150,(-1.0,5.6,13.0),(NX+1,1.6,5.4));LAY(rl((-8.6,5.4,2.6),(NX,1.6,5.4),420,(.42,.58,1),1.6));LAY(rl((-1.0,2.6,6.6),(-3.6,1.8,6.0),110,(1,.66,.30),.6));return hy
def fly(n,x,y,z,yaw,a,sp=0):pos(n['root'],x,y,z);rot(n['root'],a,yaw,sp,'XYZ')
# 34 --- tap, tap, tap
@shot(3.6)
def shove():
    hy=night();n=ren();a=alden3();HQ=blocky.Cubes(100,2.0,2.8,(0xe8bc50,0xf4d47c,0xd8a43c),6,.09,7)
    def f(t,u):
        A=t<2.2;TP=1.62;q=t-TP;tp=max(0,1-abs((t-.42)/.13))+max(0,1-abs((t-.76)/.13))+max(0,1-abs((t-1.10)/.13));ps=ss(TP-.12,TP+.02,t)*(1-ss(TP+.25,TP+.6,t));wd=ss(1.28,1.48,t)*(1-ss(TP-.12,TP,t));ya=-P2+.35;use(a,0,0,0,ya);pose(a,torso=(.05+.20*ps-.10*wd,0,0),head=(-.02,.12-.04*tp,.04*sin(t*2)));fst(a,-.52,6.1,ya,lead=.18+.12*ps)
        sh=lambda:n['torso'].matrix_world@V((.40,.10,.98));hand(a,'R',lambda:(sh()+V((.10,-.04,.12+.22*(1-min(1,tp))))).lerp(T_(a,-.30,.80,.55+.52*ps-.12*wd)(),ss(1.22,1.48,t)),(1,-.5,-.2));hand(a,'L',lambda:T_(a,.30,.30,.45)().lerp(T_(a,.26,.80,1.05)(),ps),(1,-.5,-.2));mlook(a,smile=.35,brow=.05,browY=.2,eye=.95)
        yw=.55
        if q<0:use(n,0,0,0,yw);pose(n,torso=(.02+.04*min(1,tp),0,-.05*min(1,tp)),head=(-.02,.10+.45*ss(.35,.6,t)-.20*ss(1.2,1.45,t),.05*sin(t*3)));fst(n,-2.05,6.0,yw);[hand(n,sd,lambda s=s:T_(n,s*.5,.1,.35)(),(1,-.5,-.2)) for sd,s in(('L',1),('R',-1))]
        else:
            r=clamp(q/.46);use(n,0,0,0,yw);pose(n,torso=(-.15,0,0),head=(-.25*(1-r)+.1+.35*ss(.5,.75,q),0,.10*sin(t*8)*(q>.5)),legL=(-.8*r,0,.25),legR=(-.5*r,0,-.25),knL=.6*r,knR=.9*r);k=q-.46;by=0 if k<0 else .10*math.sin(min(PI,k*9))*math.exp(-k*3);fly(n,lerp(-2.05,-3.85,r),.0+1.25*math.sin(PI*r*.62)*(1-.30*r)-.10*r+by,lerp(6.0,5.55,r),yw+.45*r,-1.15*r+.45*ss(.46,.75,q));[hand(n,sd,lambda s=s:T_(n,s*.5,.1,.35)().lerp(T_(n,s*1.1,1.0+.2*sin(t*20+s)*(1-ss(.5,.8,q)),.1)(),ss(0,.24,q)),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        mlook(n,eye=1.1+.35*(q>0),browY=.6+.8*(q>0),brow=-.2-.5*(q>0),smile=.5-.6*(q>0),mouth=.55*bump(TP,TP+.9,t),lx=.5*(q<0));tags(1 if A else 0,n,a);HQ.tick(max(0,q-.46)*1.6,-4.4,1.0 if q>.46 else -60,5.5,1.2);hy.scale=(1+.08*bump(TP+.46,TP+.8,t),)*2+(1-.10*bump(TP+.46,TP+.8,t),)
        cam(t,2.2,lambda:LK((-1.15-t*.10,2.25,12.1-t*.20),(-1.45,2.05,5.8),40,.02,focus=(-1.6,2.3,6.2),f=3),lambda:LK((-3.7-(t-2.2)*.2,3.2,11.4-(t-2.2)*.5),(-4.35,1.85,5.4),37,-.04,focus=(-4.0,1.6,5.8),f=3))
    return f
# 35 --- again, again, again
@shot(3.3)
def again():
    hy=night();n=ren();a=alden3();P,L,S=pot(s=.9);HQ=blocky.Cubes(100,2.0,2.8,(0xe8bc50,0xf4d47c,0xd8a43c),6,.09,7);hb=blocky.Cubes(18,.42,.32,(0xf4d47c,0xe8bc50),3,.07,.01)
    def f(t,u):
        i=0 if t<1.1 else 1 if t<2.2 else 2;q=t-1.1*i;TL=.40;r=clamp((q+.10)/(TL+.10));k=max(0,q-TL);use(n,0,0,0,0);x=lerp(-2.6,-4.05,r);ar=math.sin(PI*(.12+.62*r))*1.55;sq=math.exp(-k*7)*math.cos(k*20)*.10*(k>0)
        if i==0:   # flat on his face
            yw=-P2-.25;pose(n,torso=(.1,0,0),head=(-.2+.3*bump(TL,TL+.5,q),0,.1*sin(t*9)),legL=(.2+.5*sin(t*15)*(1-ss(.25,.6,k)),0,.25),legR=(.2-.5*sin(t*15)*(1-ss(.25,.6,k)),0,-.25),knL=.6,knR=.8);fly(n,lerp(-1.4,-2.55,r),ar*.75+.45*r+sq,5.6,yw,1.35*r);[hand(n,sd,lambda s=s:T_(n,s*1.1,1.2+.2*sin(t*19+s),.2)(),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        elif i==1: # upside down
            yw=.2;pose(n,torso=(.1,0,0),head=(0,0,0),legL=(-.5-.5*sin(t*13),0,.25),legR=(-.5+.5*sin(t*13),0,-.25),knL=.8,knR=.8);fly(n,lerp(-3.2,-4.2,r),lerp(4.8,3.05,r)+sq,5.7,yw,PI*lerp(.55,1.0,r)-.12);[hand(n,sd,lambda s=s:T_(n,s*.9,1.1,.1)(),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))]
        else:      # chin in, parcel held
            yw=.30;w=ss(.55,.80,q);pose(n,torso=(.45*(1-w)-.25*w,0,0),head=(.42*(1-w)+.12*w,0,.10*w),legL=(-1.35+.35*w,0,.12),legR=(-1.35+.25*w,0,-.12),knL=1.5-.7*w,knR=1.5-.6*w);fly(n,lerp(-2.9,-4.0,r),lerp(2.9,.62,r**1.6)+sq,5.75,yw,-.62*r-.0,(1-r)*2*PI*0)
            grip(n,P,.74,lerp(.30,-.12,ss(.45,.75,q)));P.scale=(.82,)*3;boxhands(n,.74,lerp(.22,-.18,ss(.45,.75,q)),.52);lidon(P,L,.34+.10*bump(TL,TL+.25,q))
        if i<2:P.parent=None;pos(P,0,-60,0);L.parent=P
        mlook(n,eye=(1.3 if i<2 else lerp(.08,1.15,ss(.50,.62,q))),brow=-.6 if i<2 else -.1,browY=1.0,smile=(-.5 if i<2 else lerp(-.1,1.25,ss(.5,.75,q))),mouth=.45*(i<2)+.40*(i==2)*ss(.55,.8,q),nob=1);tags(0,n);HQ.tick(max(0,k)*1.7,-4.1,.9 if k>0 else -60,5.7,1.2);hy.scale=(1+.08*bump(TL,TL+.3,q),)*2+(1-.12*bump(TL,TL+.3,q),);H_=n['head'].matrix_world@V((0,0,.92));hb.tick(0,H_.x,H_.z if i==2 else -60,-H_.y,1)
        use(a,0,0,0,-P2+.55);nod=.10*sin(q*11)*(i==2)*(q>.55);pose(a,torso=(.06,0,0),head=(-.02+nod,.05,.04*sin(t*3)));fst(a,-.80,4.2,-P2+.55);hand(a,'R',lambda:T_(a,-.24,.46,.58)(),(1,-.6,-.2));hand(a,'L',lambda:T_(a,.24,.38,.58)(),(1,-.6,-.2));mlook(a,smile=.3+.5*(i==2)*ss(.5,.8,q),browY=.3,eye=.95);tags(0,a)
        jt=.06*math.exp(-k*9)*sin(t*70)*(k>0);[lambda:LK((-3.0+q*.12,2.35+jt,11.9-q*.25),(-3.45,1.70,5.4),40,.04,focus=(-3.8,1.6,5.8),f=3),lambda:LK((-4.7+q*.12,2.6+jt,11.7-q*.25),(-3.85,2.10,5.4),40,-.05,focus=(-4.1,1.8,5.8),f=3),lambda:LK((-3.45,3.0+jt,10.9-q*.35),(-3.86,1.80,5.4),36,.02,focus=(-4.0,1.9,5.9),f=2.4)][i]()
    return f
# 36 --- "does it have to be him?"
@shot(3.8)
def moon():
    hy=night();n=ren();a=alden3();l=livia();a['tag'].k=0;FF=[tball(.030,0,0,0,_rm('ffl',0xffe27a,.4,emit=9)) for _ in range(14)];LAY(rl((1.6,3.4,12.0),(-.2,2.2,8.4),90,(.55,.68,1),1.2));LAY(rl((-2.6,3.4,10.6),(-.2,2.2,8.6),120,(1,.72,.42),1.0));mb=empty();moonm=_rm('mon',0xf4f0d8,.6,emit=1.6)
    def f(t,u):
        A=t<1.4;br=sin(t*2.2);use(n,0,0,0,.25);pose(n,torso=(-.05+.03*br,0,0),head=(.42+.03*br,.30,.20),legL=(-.25,0,.18),legR=(-.10,0,-.12),knL=.35,knR=.15);fly(n,-3.72,.88,6.75,.25,-1.14);hand(n,'R',lambda:T_(n,-.10,.50+.02*br,.34)(),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.42,.95,.18)(),(1,-.3,-.2));mlook(n,eye=.04,browY=.4,smile=.95,mouth=.05,nob=1);tags(1 if A else 0,n)
        for i,o in enumerate(FF):a_=i*2.4;pos(o,-3.4+2.4*math.cos(a_+t*.35),1.6+.9*sin(a_*1.7+t*.9)+.8,6.4+1.4*sin(a_+t*.4));o.scale=(.6+.6*abs(sin(t*2.4+a_)),)*3
        v=max(0,t-1.4);use(l,0,0,0,.30);pose(l,torso=(.06+.02*sin(t*9),0,0),head=(.12-.10*bump(.1,1.9,v),.30+.05*sin(t*2),-.05+.03*sin(t*3)));fst(l,-.92,8.3,.30);[hand(l,sd,lambda s=s:T_(l,s*.10,.62+.02*sin(t*5),.56)(),(1,-.6,-.2)) for sd,s in(('L',1),('R',-1))];mlook(l,eye=1.0,brow=-1.0,browY=.9,smile=-.5,mouth=mv(43,t),lx=.45,wet=1.0);skirtk(l,t);tags(0,l)
        use(a,0,0,0,PI-.5);pose(a,torso=(.05,0,0),head=(.16+.04*sin(t*1.5),.05,.03));fst(a,.98,7.4,.62);[hand(a,sd,lambda s=s:T_(a,s*.60,.0,.25)(),(1,-.5,-.2)) for sd,s in(('L',1),('R',-1))];mlook(a,eye=.55,brow=-.5,browY=.2,smile=-.35,ly=.7,lx=.3);tags(0,a)
        cam(t,1.4,lambda:LK((-2.75-t*.12,3.45,11.6-t*.35),(-3.78,1.75,5.9),33,.05,focus=(-3.8,1.9,6.2),f=2.4),lambda:LK((-.10+v*.07,2.42,14.9-v*.24),(.06,2.34,8),42,-.02+.02*v,focus=(-.8,2.4,8.6),f=2.2))
    def clear(t):   # no firefly may drift in front of the number
        if t>=1.4:return
        T=n['tag'].T[n['tag'].i].location;C_=film7.rig.CAM.matrix_world.translation if hasattr(film7,'rig') else shots17.rig.CAM.matrix_world.translation;D_=T-C_;L_=D_.length
        for o in FF:
            q=(o.location-C_).dot(D_)/L_;d_=(o.location-C_-D_*(q/L_)).length*(L_/max(q,.5));k=ss(.55,.95,d_) if q<L_+.4 else 1;o.scale=tuple(x*max(k,.001) for x in o.scale);hide(o,k<.02)
    LATE.append(clear);return f
# 37 --- the knife that carved the names
def bucket(y=.92):
    G=empty();w=pbr('chw','dark_wooden_planks',1.0,val=1.5);prism(14,.56,.70,0,y,w,0,0,G,.02);[prism(14,.60+.09*q,.60+.09*q+.01,yy,yy+.07,_rm('gir',0x565c6a,.34,metal=.75),0,0,G,.01) for q,yy in((.15,.12),(1.15,.66))];wt=_rm('wtr',0x2f74c0,.02,emit=.28);wt.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;prism(14,.60,.60,y+.00,y+.02,wt,0,0,G,.0);[tb(.17,.09,.10,_rm('gir',0,0),.67*math.cos(i*PI/8+PI/16),y+.03,.67*math.sin(i*PI/8+PI/16),.01,G,0,PI/2-(i*PI/8+PI/16)) for i in range(16)];return G,wt
def knife():G=empty();tb(.09,.42,.04,_rm('kbl',0xe8f0ff,.12,metal=.9),0,-.24,0,.012,G);tb(.13,.07,.09,GD(),0,.0,0,.01,G);tb(.09,.30,.08,_rm('khd',0x5a3320,.6),0,.18,0,.02,G);return G
@shot(2.8)
def knife_():
    night(0);a=alden3();a['tag'].k=0;B,wt=bucket();pos(B,.05,0,8.6);K=knife();KEY(230,(-2.2,3.6,13.0),(0,2.2,7.2));LAY(rl((2.6,2.8,7.0),(0,1.4,8.6),200,(.45,.6,1),1.0));W=blocky.Cubes(46,.65,1.0,(0x9ac8ff,0xe8f4ff),6,.05,6);SH=[tb(.13,.02,.06,_rm('shv',0xf4d49a,.7),0,0,0,.008) for _ in range(12)]
    def f(t,u):
        TD=1.10;TW=1.36;op=ss(TD-.08,TD+.05,t);q=max(0,t-TD);use(a,0,0,0,.10);pose(a,torso=(.30,0,0),head=(.30,0,.03*sin(t*2)));fst(a,.05,6.9,.10);hand(a,'R',lambda:V((-.34-.05*op,-8.62,1.66+.02*sin(t*5)+.08*op)),(1,-.5,-.2));hand(a,'L',lambda:V((.58,-8.35,1.02)),(1,-.6,-.2));mlook(a,eye=.45,brow=-.6,browY=.2,smile=-.5,ly=.8)
        y=1.46 if t<TD else 1.46-5.0*q*q;pos(K,-.32,y if y>.55 else -60,8.98);rot(K,.10*sin(t*6),.3+q*3,PI*0+.12*sin(t*4)+q*1.2)
        for i,o in enumerate(SH):p=max(0,t-.15-.11*i);fl=1.52-.75*p;pos(o,-.30+.24*sin(i*2.1+t*2),max(.90,fl) if p>0 else 1.60+.02*i,8.98+.22*math.cos(i*1.7+t));rot(o,t*3+i,i,t*2 if fl>.9 else 0)
        W.tick(max(0,t-TW)*1.7,-.28,.92 if t>TW else -60,8.75,1);jt=.03*math.exp(-abs(t-TW)*9)*sin(t*60)*(t>TW)
        LK((.55-u*.25,2.55+jt,12.9-u*.55),(.0,1.78-.12*ss(TD,TW+.2,t),8.5),35,-.04+.05*u,focus=(0,1.3,8.9),f=2)
    return f
# 38 --- the face in the water
def hgold(n,c,ro):
    """beaten gold: real metal with hammer marks, no glow of its own"""
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=ro
    co=t.nodes.new('ShaderNodeTexCoord');v=t.nodes.new('ShaderNodeTexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=9;z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=26;a=t.nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.18;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.05
    L=t.links.new;L(co.outputs['Object'],v.inputs['Vector']);L(co.outputs['Object'],z.inputs['Vector']);L(z.outputs[0],a.inputs[0]);L(v.outputs['Distance'],a.inputs[2]);L(a.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal']);return m
@shot(3.0)
def mask():
    wetness(0);env('gruntowa-meadow-after',.42,1.0,cam=.1);w=pbr('chw','dark_wooden_planks',1.0,val=1.5);tb(12,.2,12,pbr('yfl','stone_pavers',3.0,0x8088a0,world=1,val=.8,mix=.1),0,-1.6,0,0);W=_rm('wtr2',0x0c1c3a,.03);W.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;prism(40,1.95,1.95,-.30,-.28,W,0,0,None,0);[multi([((2.06*math.cos(i*PI/12),2.06*math.sin(i*PI/12),-.15),(.30,.30,.55)) for i in range(24) if i%2==k],w if k else pbr('chw2','weathered_brown_planks',1.0,val=1.0),None,.04) for k in(0,1)]
    M=empty();g=hgold('mgd',(1.0,.56,.13),.30);g2=hgold('mgd2',(.62,.27,.045),.36);dk=_rm('mdk',0x05060c,.5);ee=_rm('mey',0xa050ff,.3,emit=3.2);prism(8,.80,.80,-.05,.05,g,0,0,M,.04,PI/8).scale=(1,1.22,1);[tb(.36,.10,.15,dk,q*.32,.05,-.16,.03,M,-q*.25) for q in(-1,1)];E_=[tb(.17,.05,.06,ee,q*.32,.11,-.16,.02,M,-q*.25) for q in(-1,1)];tb(.10,.12,.62,g,0,.07,.08,.03,M);tb(1.24,.12,.16,g,0,.0,-.90,.03,M);[tb(.05,.03,.46,_rm('mdg',0x0a0604,.6),q*.20,.065,.52,.01,M) for q in(-2,-1,0,1,2)];[tb(.09,.10,.40,g,q*.24,.0,-1.08+.09*abs(q),.03,M,-q*.18) for q in(-2,-1,0,1,2)];tb(.26,.10,.26,_rm('mgm',0x7a30ff,.1,emit=1.1),0,.09,-.52,.04,M,PI/4)
    prism(8,.93,.88,-.10,.0,g2,0,0,M,.03,PI/8).scale=(1,1.20,1);[tb(.50,.13,.10,g2,q*.33,.10,-.32,.03,M,-q*.25) for q in(-1,1)];[tb(.24,.09,.50,g,q*.52,.06,.12,.05,M,q*.30) for q in(-1,1)];tb(.52,.07,.50,g2,0,.05,-.52,.05,M,PI/4);tb(1.02,.09,.09,g2,0,.06,.24,.03,M);tb(.86,.09,.09,g2,0,.06,.80,.03,M)
    RR=[ttube([(r*math.cos(i*PI/18),0,r*math.sin(i*PI/18)) for i in range(37)],.016,_rm('rip',0x9ab8ff,.2,emit=.5)) for r in(1,1,1)];L1=LAY(rl((-2.9,1.5,.9),(0,-.2,0),150,(.45,.62,1),.9));L2=LAY(rl((1.9,2.6,-2.0),(0,-.2,0),230,(1,.80,.52),1.1));vl=LAY(rl((0,1.6,.2),(0,-.3,0),0,(.62,.32,1),.6));Q=blocky.Cubes(40,1.4,1.8,(0xa050ff,0xffc648),5,.035,2)
    def f(t,u):
        k=ss(.20,.95,t);sp=mv(44,t,.6);wv=math.exp(-t*1.3);pos(M,.05*sin(t*7)*wv,-.27+.02*sin(t*2),.05*sin(t*5)*wv+.10);rot(M,.05*sin(t*8)*wv,.06*sin(t*2)+.10*wv*sin(t*6),.05*sin(t*7)*wv);z=(.35+.65*k)*(1+.02*sin(t*9)*wv);M.scale=(z*(1+.10*sin(t*11)*wv),z*(1-.10*sin(t*11)*wv),max(.05,k));vl.data.energy=8+26*sp+10*k
        for o in E_:o.scale=(1,1+.5*sp,1+1.4*sp)
        for i,r in enumerate(RR):q=((t*.55+i/3)%1);s=.25+1.65*q;r.scale=(s,s,1);pos(r,0,-.255,0);hide(r,q>.93)
        Q.tick(t*1.2,0,-.2,0,1);LK((.20-u*.12,3.75-u*.45,1.95-u*.2),(.0,-.30,.05),39,-.10+.16*u,focus=(0,-.2,.1),f=3)
    return f
# 39 --- the number that is breaking, and the empty hook
@shot(5.2)
def crack():
    night(0);a=alden3();a['tag'].k=0;KEY(120,(-2.4,3.8,12.6),(0,1.9,8));LAY(rl((2.4,3.0,7.0),(0,1.8,8.4),190,(.45,.6,1),1.0))
    def skinmark(n,broken,emit):
        """the number as a mark ON the skin: everything but the ink is see-through, so no pasted square"""
        from PIL import Image,ImageDraw
        im=Image.new('RGBA',(800,600),(255,180,30,0));d=ImageDraw.Draw(im);[ctext(d,400+a,292+b,'999',420,(84,20,4,255),768) for a in(-14,-7,0,7,14) for b in(-14,-7,0,7,14)];ctext(d,400,292,'999',420,(255,176,22,255),768)
        if broken:
            pts=[(70,30),(196,150),(250,262),(372,250),(430,356),(560,372),(716,570)];br=[((196,150),(330,70)),((250,262),(120,372)),((372,250),(470,120)),((430,356),(360,500)),((560,372),(690,250))]
            for w_,cc in((34,(20,6,8,255)),(13,(214,120,255,255))):
                for q in range(len(pts)-1):
                    d.line([pts[q],pts[q+1]],fill=cc,width=w_);d.ellipse([pts[q+1][0]-w_/2,pts[q+1][1]-w_/2,pts[q+1][0]+w_/2,pts[q+1][1]+w_/2],fill=cc)
                for a,b in br:d.line([a,b],fill=cc,width=max(5,int(w_*.55)))
        p=D+'ep02/tex_%s.png'%n;q=p+'.%d.png'%os.getpid();im.save(q);os.replace(q,p);mt=bpy.data.materials.new('sk'+n);mt.use_nodes=True;t=mt.node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeTexImage');g.image=bpy.data.images.load(p);L=t.links.new;L(g.outputs[0],b.inputs['Base Color']);L(g.outputs[1],b.inputs['Alpha']);L(g.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit;b.inputs['Roughness'].default_value=.45;return mt
    mk=empty();mk2=empty();film.card(.42,.315,skinmark('mk999a',0,.75),0,0,0,mk);film.card(.42,.315,skinmark('mk999b',1,1.0),0,0,0,mk2);gl=LAY(rl((.1,2.2,9.7),(.1,1.9,9),0,(1,.72,.36),.4));sk=_rm('bskn',0xf2b88c,.55);hb=tb(.50,.50,.44,sk,0,0,0,.08);cf=empty();wh=_rm('cuf',0xf4f0e4,.7);tb(.56,.58,.52,wh,0,0,0,.10,cf);tb(.62,.12,.58,GD(),0,-.26,0,.03,cf)
    # the wall: nine packs and one free hook
    WZ=-60;wl=pbr('hws','medieval_blocks_03',2.6,0xe6d8bf,val=1.12,world=1,mix=.35);tb(12,14,.4,wl,0,6.4,WZ,.02);tb(12,.2,9,pbr('hfl','monastery_stone_floor',3.2,0xd9c29a,world=1,val=.95,mix=.15),0,-.1,WZ+4,0);bm=pbr('chw','dark_wooden_planks',1.0,val=1.5);PK=[];cl=(0x7a4a40,0x4a6478,0x66704a,0x7a6240,0x5c5678,0x466a62,0x744858,0x505c68,0x6e563e)
    YR=(5.30,3.86,2.42);[tb(4.6,.24,.24,bm,0,y+.13,WZ+.30,.03) for y in YR];tb(1.5,.22,.24,bm,0,1.13,WZ+.30,.03);st=pbr('hpl','stone_brick_wall_001',2.0,0xd8c8b0,world=1,mix=.3) if 0 else wl;[tb(.62,14,.5,st,q*2.15,6.4,WZ+.25,.05) for q in(-1,1)];[tb(.70,.10,.60,GD(),q*2.15,y,WZ+.25,.02) for q in(-1,1) for y in(.45,6.35)];SB=empty();pos(SB,0,6.28,WZ+.34);tb(2.3,.74,.14,bm,0,0,0,.05,SB);[tb(.10,.80,.18,GD(),q*1.10,0,0,.02,SB) for q in(-1,1)]
    def ds(d):d.rectangle([0,0,900,280],fill='#4a2a14');[d.line([0,y,900,y+6],fill='#5c3719',width=4) for y in range(20,280,34)];ltext(d,454,146,'ผู้แบก',210,'#1c0c04',820);ltext(d,450,140,'ผู้แบก',210,'#ffd98a',820)
    film.card(1.96,.61,ptex('sgbk',900,280,ds,emit=.22),0,0,.075,SB)
    P_=[(-1.18+1.18*i,y-.02) for y in YR for i in range(3)]+[(0,.98)]
    for i,(x,y) in enumerate(P_):
        tb(.07,.09,.26,GD(),x,y+.06,WZ+.50,.015)
        if i<9:
            G=empty();pos(G,x,y,WZ+.62);G.scale=(1.18,)*3;m=_rm('pk%d'%i,cl[i],.85);dk=_rm('pks',0x4a3020,.7);tb(.62,.78,.34,m,0,-.62,0,.08,G);tb(.64,.30,.38,m,0,-.30,.02,.07,G);tb(.34,.26,.10,m,0,-.80,.20,.03,G);tb(.10,.10,.06,GD(),0,-.36,.22,.01,G);[tb(.07,.70,.03,dk,q*.22,-.50,.185,.01,G) for q in(-1,1)];ttube([(-.12,-.18,0),(0,.05,-.02),(.12,-.18,0)],.03,dk,G);PK.append(G)
            def dq(d,s_=NM[i]):d.rectangle([0,0,300,150],fill='#d8c49a');d.rectangle([6,6,294,144],outline='#8a5a2a',width=5);ltext(d,150,72,s_,104,'#4a3420',250);d.line([20,96,280,52],fill='#8a2418',width=8)
            film.card(.46,.23,ptex('pkn%d'%i,300,150,dq,emit=.12),0,-.555,.262,G)
    def dn(d):d.rectangle([0,0,360,200],fill='#e8d4a8');d.rectangle([8,8,352,192],outline='#8a5a2a',width=7);ltext(d,180,94,'เรน',150,'#5a2a10',300)
    TAG=empty();pos(TAG,0,.70,WZ+.68);film.card(.66,.37,ptex('hkren',360,200,dn,emit=.25),0,-.18,0,TAG);ttube([(-.16,0,0),(0,.30,-.05),(.16,0,0)],.018,_rm('str2',0x6a4420,.8),TAG);wk=KEY(0,(-1.2,5.2,WZ+7),(0,2.9,WZ));lt=LAY(rl((1.7,1.7,WZ+2.2),(.1,.9,WZ),0,(1,.66,.30),.6));FM=candle(.70,WZ+.80,.30,y=.36);tb(.56,.36,.56,bm,.74,.18,WZ+.80,.03)
    # moonlight through a barred window: the bars fall across the wall
    LP=V((-4.6,-(WZ+6.2),8.4));LT=V((.05,-WZ,3.15));sp=bpy.data.lights.new('moonsp','SPOT');sp.energy=0;sp.color=(.62,.76,1);sp.spot_size=.60;sp.spot_blend=.08;sp.shadow_soft_size=.035;so=bpy.data.objects.new('moonsp',sp);bpy.context.collection.objects.link(so);qd=(LT-LP);so.matrix_world=Matrix.Translation(LP)@qd.to_track_quat('-Z','Y').to_matrix().to_4x4()
    GB=empty();blk=_rm('gob',0x050505,.9);[tb(.07,.04,3.0,blk,x,0,0,0,GB) for x in(-.24,.24)];[tb(3.0,.04,.07,blk,0,0,z,0,GB) for z in(-.30,.30)];[tb(1.4,.04,3.4,blk,q*1.36,0,0,0,GB) for q in(-1,1)];[tb(3.4,.04,1.2,blk,0,0,q*1.52,0,GB) for q in(-1,1)];lie(GB,Matrix.Translation(LP+qd*.34)@qd.to_track_quat('-Z','Y').to_matrix().to_4x4());DU=[tball(.007,0,0,0,_rm('dus',0xdfe8ff,.5,emit=1.4)) for _ in range(26)]
    def f(t,u):
        A=t<2.3;k=ss(.35,1.0,t);fl=.8+.2*sin(t*17)*sin(t*5);use(a,0,0,0,.12);tr=sin(t*24)*.012*k;pose(a,torso=(.10,.03*sin(t*2),0),head=(.26-.05*ss(1.3,1.9,t),.10,-.05));fst(a,-.10,7.6,.12);W_=V((.02+tr,-8.72,1.62+tr));hand(a,'R',lambda:W_,(1,-.75,-.2));hand(a,'L',lambda:W_+V((.52+.16*k,-.05,-.10-.20*k)),(1,-.6,-.2));mlook(a,eye=.70,brow=-.85,browY=.4,smile=-.55,ly=.5,lx=-.1);gl.data.energy=22*k*fl
        v=max(0,t-2.3);wk.data.energy=(175 if not A else 0);wk.data.color=(.62,.74,1);lt.data.energy=(120*fl if not A else 0);sp.energy=(11500 if not A else 0);hide(GB,A)
        for i,o in enumerate(DU):hide(o,A);pos(o,-1.5+3.0*((i*.618)%1)+.12*sin(t*.8+i),.4+5.6*((i*.382+t*.03)%1),WZ+1.0+2.4*((i*.271)%1));FM(.40,1,t)
        for i,G in enumerate(PK):rot(G,0,0,.035*sin(t*1.7+i*1.3))
        rot(TAG,.05*sin(t*1.6),.30*sin(t*1.9),.10*sin(t*2.3))
        cam(t,2.3,lambda:LK((.26-t*.05,2.15,11.9-t*.22),(.03,2.02,8.2),35,.03,focus=(.02,lerp(2.6,1.7,ss(.35,.7,t)),8.75),f=2.6),lambda:LK((.10+.05*v,lerp(3.30-.20*v,1.00,ss(.62,1.80,v)),WZ+lerp(10.4-.5*v,4.75,ss(.62,1.95,v))-.12*v),(0,lerp(3.22-.20*v,.62,ss(.62,1.80,v)),WZ),37,-.02+.015*v,focus=(0,lerp(4,.8,ss(.62,1.6,v)),WZ+.6),f=3.4))
    def tk(t):
        p=a['armRH'].matrix_world.translation;g=ss(.30,1.0,t);R_=Matrix.Rotation(.06*sin(t*3),4,'Y');lie(hb,Matrix.Translation(p)@R_);lie(cf,Matrix.Translation(p+V((.62*g,-.06-.10*sin(PI*g),-.16*g)))@Matrix.Rotation(-.5*g,4,'Y'));B_=t>=1.30;hide(mk,B_);hide(mk2,not B_);[lie(q,Matrix.Translation(p+V((0,-.226,.0)))@R_) for q in(mk,mk2)]
    LATE.append(tk);return f
for k in list(SHOTS):
    if k in edl.DUR:DURS[k]=edl.DUR[k]
if __name__=='__main__':S2.main()
