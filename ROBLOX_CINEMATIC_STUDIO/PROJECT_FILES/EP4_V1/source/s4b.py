"""EP.4 middle: nobody helps, the jelly cannot see him, he delivers his own number, everything bursts."""
from world4 import *
import shots2 as S2,edl4 as edl,mouth
from shots4 import run,DUST,wob
from s4a import tunnels,Bolts,fardoor,tongue_hit
from s4a import LK,mv,P2,kk,both,tags,kingset,inside,shield_on,GV
from shots4 import sitg
def kingat(K,t,x,y,z,yaw=0,sc=6.6,**k):K.set(x,y,z,yaw,sc,**{**dict(open=.14,eye=1,brow=.4,arm=(.5+.3*sin(t*5),.5+.3*sin(t*5+1)),hat=.04*sin(t*4)),**k})
def ghost(t,g,x,z,yaw=0,y=.5,fade=.9,DZ=None,i=0):
    """Gork as he hangs in the jelly while the others talk"""
    inside(g,t,x,y,z,yaw);[hand(g,sd,lambda s_=s_:T_(g,s_*.9,.9+.22*sin(t*9+s_),.40)(),(1,-.4,-.2)) for sd,s_ in(('L',1),('R',-1))];mlook(g,eye=1.45,brow=-.9,browY=1.2,smile=-.6,mouth=.22+.12*sin(t*9),nob=1);DZ and DZ(fade);g['tag'].show(i,1)
# 14 ---- the hero does not move
@shot(3.3)
def sniff():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.34,e=.07);C=Num(['720'],1.7);g=gork(shield=0);retag(g,['20']);DZ=dissolver(g);a=alden3();n=ren();T=Tower(n);kk(430,-3.0,4.4,7.4,fill=130);KEY(420,(-5,8,11),(0,5,-4));PK=LAY(rl((0,6.5,6.5),(0,3,1),240,(1,.45,.72),2.4));DR=[tear(.05,_rm('jtg',0xff4a6e,.16,emit=.16)) for _ in range(4)]
    def f(t,u):
        S['tick'](t,2);A=t<1.75;v=max(0,t-1.75);z0=-3.4;sh=ss(1.02,1.12,t);bk=ss(1.06,1.45,t);kingat(K,t,-.95 if A else -.35,0,z0-2.2*bk,.06,6.6,sq=1-.16*bump(1.02,1.35,t)+.03*sin(t*6)+.02*sin(t*41)*sh,eye=1.0+.45*sh,brow=.45-1.25*sh,browY=.1+.9*sh,open=.20+.14*sh,arm=(.5+.7*sh+.15*sin(t*33)*sh,.5+.7*sh+.15*sin(t*35)*sh),lx=.3);ghost(t,g,-1.35 if A else -.35,z0-2.2*bk+3.0,.05,DZ=DZ,fade=.85)
        TP=lambda:a['tag'].T[0].location+V((-.80+.14*sin(t*16)*(t<1.0),-.10,.10+.12*sin(t*13)*(t<1.0)));K.lick(TP if t<1.45 else None,ss(.05,.50,t)*(1-ss(1.08,1.40,t)),w=.062,sag=.10,tt=t);C.at(0,-.95,10.6,z0-2.2*bk,1) if A else C.off()
        use(a,0,0,0,.10 if A else .42);pose(a,torso=(0,-.06,0),head=(-.02,(-.10 if A else .16)+.05*sin(t*1.7),.03+.05*ss(.3,1.0,v)));fst(a,.95 if A else -.74,7.5 if A else 7.0,.10 if A else .42);hand(a,'L',T_(a,.66,.02+.01*sin(t*2),.16),(1,-.5,-.2));hand(a,'R',T_(a,-.66,.02,.16),(1,-.5,-.2));mlook(a,eye=.82 if A else .86,brow=.05,browY=.2,smile=.45 if A else .50-.35*ss(.5,1.1,v),lx=-.25 if A else .6,ly=.35*(t<1.1))
        sk=.5+.5*sin(v*9);use(n,0,0,0,-.85);pose(n,torso=(.12,.10*sin(v*8),0),head=(-.10,-.16,.05*sin(v*9)));fst(n,1.05 if not A else 40,7.5,-.85);hand(n,'L',lambda:T_(n,.42,.95+.16*sk,.66)(),(1,-.4,-.3));hand(n,'R',lambda:T_(n,-.42,.95+.16*sk,.66)(),(1,-.4,-.3));mlook(n,eye=1.4,brow=-1.0,browY=1.1,smile=-.5,mouth=.30+.16*sin(v*13),wet=.5,lx=-.5);T.sway(t,.05,8);tags(1,a);tags(0 if A else 1,n)
        for i,d in enumerate(DR):q=(t*1.5+i*.25)%1;hide(d,not(A and t<1.05));pos(d,lerp(.0,-.5,i/3),4.3-2.2*q,5.6-i*.8);rot(d,0,0,0)
        cam(t,1.75,lambda:LK((.45-t*.16,2.55,15.3-t*.35),(.16,3.45,5),42,-.03+.03*t,focus=(.9,2.5,7.8),f=4.6),lambda:LK((-.10+v*.14,2.40,13.3-v*.32),(.12,2.72,7),38,.03-.03*v,focus=(-.6,2.4,7.6),f=2.8))
    return f
def tear(r,m):
    """a drop: round below, pointed above"""
    return lathe([(.02*r,1.9*r),(.30*r,1.25*r),(.66*r,.62*r),(.92*r,.10*r),(1.0*r,-.28*r),(.86*r,-.66*r),(.5*r,-.92*r),(.05*r,-1.0*r)],14,m,None,smooth=1,cap=(1,1))
# 15 ---- then he does it himself
@shot(2.9)
def pull():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.34,e=.07);g=gork(shield=0);retag(g,['20']);DZ=dissolver(g);n=ren();T=Tower(n);kk(430,2.6,4.4,7.0,1.0,fill=130);KEY(380,(-2,8,13),(-3,4,2));DB=DUST(26,4,(0xff9ac0,0xd8ccb0),.07,4);DR=[tball(.06+.03*(i%3),0,0,0,_rm('goo2',0xff6fa8,.07,emit=.15,alpha=.78),None,(1,.7,1)) for i in range(12)];TS=1.18;K2=Jelly(0xff4f98,king=1);K2.after()
    def f(t,u):
        S['tick'](t,3);A=t<1.6;v=max(0,t-1.6);q=max(0,t-TS);pl=ss(.05,.25,t)*(1-ss(TS,TS+.06,t));jk=.10*abs(sin(t*11))*pl;kingat(K,t,-4.3 if A else -60,0,2.6,.50,6.4,sq=1+.03*sin(t*11)*pl-.05*ss(TS,TS+.1,t),brow=.7,ly=-.6,lx=.6,eye=.9)
        if A:
            hx=.16+.30*ss(.1,TS,t)+jk;inside(g,t*.6,-1.02+.22*ss(.1,TS,t)-.6*ss(TS,TS+.3,t),.35,4.9,1.05,amp=.5);mlook(g,eye=1.45,brow=-.9,browY=1.2,smile=-.7,mouth=.42,nob=1);hand(g,'L',lambda:W(hx-1.0*ss(TS,TS+.35,t),2.05,5.15),(0,-1,-.1));hand(g,'R',lambda:T_(g,-.8,.7,.3)(),(1,-.4,-.2));DZ(.95);g['tag'].show(0,1)
            fb=ss(TS,TS+.34,t);use(n,0,0,0,-P2+.28);sx=1.28+.30*ss(.1,TS,t)+1.0*fb;pose(n,torso=(-.34*pl-.55*fb,0,.04*sin(t*23)*pl),head=(.20*pl+.10,.22,.06*sin(t*19)),legL=(-.9*fb,0,.1),legR=(-.7*fb,0,-.1));
            if fb<.25:fst(n,sx,5.5,-P2+.28,lead=.42)
            else:pos(n['root'],sx,.28*math.sin(PI*fb)-.35*fb,5.5)
            [hand(n,sd,lambda w=w:W(hx+.20,2.0+w,5.2).lerp(T_(n,.5*(1 if w>0 else -1),1.25,.5)(),ss(TS,TS+.10,t)),(0,-1,.1)) for sd,w in(('L',.07),('R',-.09))];mlook(n,eye=.35 if pl>.5 else 1.4,brow=.5*pl-.6*fb,browY=-.2+1.2*fb,smile=-.4,mouth=.34*pl+.34*fb);T.sway(t,.06+.10*fb,9,tilt=.5*fb)
        else:
            sitg(n,0,7.4,.0,t,back=.18);sw=sin((v-.18)*5.2);n['head'].rotation_euler[2]+=.06*sin(v*6);n['head'].rotation_euler[0]-=.16;mlook(n,eye=1.5,brow=-.7,browY=1.3,smile=-.35,mouth=.20,lx=.9*math.cos((v-.18)*5.2-1.57)*-1,ly=.8);T.sway(t,.07*math.exp(-v)+.03,7);pos(g['root'],60,0,0);g['tag'].show(0,0)
        K2.set(-3.6,0,23 if not A else 90,PI-.15,6.4,eye=1);ph=clamp((v-.05)/1.2);K2.lick((lambda:W(lerp(-2.3,2.2,ss(0,.55,ph)) if ph<.55 else lerp(2.2,-2.3,ss(.55,1,ph)),3.45+.35*sin(ph*9),7.9)) if not A else None,1,w=.055,sag=.02,tt=t);tags(1,n)
        for i,d in enumerate(DR):w=q*(2+.4*(i%4));hide(d,q<=0 or not A);pos(d,.7+w*(.7+.25*sin(i*2)),2.0+1.5*w*math.cos(i)-4.5*q*q,5.3+.6*sin(i*4)*w)
        DB.tick(max(0,v-.0)*1.6 if not A else 0,0,.1 if not A else -60,7.8,1.2);jt=.05*math.exp(-v*9)*sin(t*60)*(not A)
        cam(t,1.6,lambda:LK((.20-t*.10,2.15,15.2-t*.40),(.36,2.60,4.6),41,.05-.06*t,focus=(.9,2.2,5.6),f=4),lambda:LK((.30-v*.15,1.85+jt,14.2-v*.55),(.0,2.35+jt,7),40,-.04+.04*v,focus=(0,1.7,7.9),f=3))
    return f
# 16 ---- it cannot see me
@shot(2.6)
def idea():
    S=forest();n=ren();T=Tower(n);kk(360,-3.0,4.4,7.6,fill=120);DB=DUST(50,5,(0xd8ccb0,0xf0e8d8,0xc8b890),.10,4);TB=1.62;gl=LAY(rl((0,3.6,8.6),(0,2.5,7.6),26,(.66,.42,1),.4));BX=[bedroll(None,0,-60,0,c,1.0,.2) for c in(0x3f6a9a,0xa8442f)]
    def f(t,u):
        S['tick'](t,4);A=t<1.4;v=max(0,t-1.4);k=ss(.55,.80,t);l=ss(1.0,1.12,t);use(n,0,0,0,.06);hp=bump(TB-.05,TB+.35,t);pose(n,torso=(.03+.10*ss(1.42,1.6,t)*(1-ss(1.62,1.8,t))-.10*ss(1.7,1.9,t),.06*sin(t*3),.0),head=(-.20*ss(.05,.25,t)*(1-k)-.02,-.34*k*(1-l)+.06*l,.10*l+.05*sin(t*5)));fst(n,0,7.6,.06,lead=.1,y=.16*hp);tags(1+.22*bump(.05,.5,t),n)
        mlook(n,eye=1.15+.3*bump(.05,.4,t)+.25*bump(.55,.85,t)-.25*l,brow=-.5*(1-l)+.75*l,browY=.9-.5*l,smile=-.1+1.35*l,mouth=.12*(1-l)+.16*l,ly=.95*(1-k),lx=-.85*k*(1-l))
        if A:T.sway(t,.035,5);hand(n,'L',T_(n,.50,.62,.42),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.50,.62,.42)().lerp(T_(n,-.66,1.45,.42)(),l),(1,-.5,-.2))
        else:
            T.sway(t,0,5);both(n,lerp(.55,.72,ss(1.62,1.9,t)),lerp(1.05,.42,ss(1.5,1.66,t)),lerp(.30,.42,v),w=0);q=clamp((t-1.45)/(TB-1.45));q=q*q;b=max(0,t-TB);s_=.10*math.exp(-b*6)*math.cos(b*20)*(b>0)
            LATE_T['m']=Matrix.Translation(W(lerp(.10,.62,q),lerp(1.02,.02,q),lerp(6.9,6.10,q)))@Matrix.Rotation(-.04*b,4,'X')@Matrix.Diagonal((1+s_*.5,1+s_*.5,1-s_,1))
            for i,e in enumerate(T.L[1:]):fa=ss(.05+.04*i,.60+.05*i,b);rot(e,-.10*fa,0,(.10,-.16,.30,.22)[i]*fa*(1+.0*i)+.06*sin(b*18+i)*math.exp(-b*4))
        LATE_T['on']=not A;DB.tick(max(0,t-TB)*1.5,.55,.1 if t>TB else -60,6.9,1.7);jt=.09*math.exp(-max(0,t-TB)*8)*sin(t*60)*(t>TB)
        cam(t,1.4,lambda:LK((.14-t*.16,2.35,13.0-t*.75),(.02,2.72,7.6),35,-.03+.04*t,focus=(0,2.4,8.1),f=2.2),lambda:LK((.55-v*.25,1.75+jt,15.6-v*.35),(.06,2.85+jt,7),43,.05-.05*v,focus=(0,2.2,7.9),f=4))
    LATE_T={'on':0,'m':Matrix()}
    def dr(t):
        if LATE_T['on']:lie(T.R,LATE_T['m'])
    LATE.append(dr);return f
# 17 ---- straight in
@shot(3.2)
def walkin():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.40,e=.09);C=Num(['720'],1.7);g=gork(shield=0);retag(g,['20']);DZ=dissolver(g);n=ren();straps(n);s=serena();l=livia();staffs(s);kk(430,-3.0,4.6,7.4,fill=130);KEY(520,(-4,8,12),(0,5,-4))
    def f(t,u):
        S['tick'](t,2);z0=-4.2;kingat(K,t,0,0,z0,.0,6.8,sq=1+.05*sin(t*4),open=.36+.10*sin(t*5),brow=.75,ly=-.5,lx=.7*sin(t*3.4));C.at(0,0,10.9,z0,1);ghost(t,g,-1.5,z0+3.1,.1,y=.3,DZ=DZ,fade=1.0);d=1.30*t;zz=8.7-d;ph=t*3.5+.5;sx=sin(ph);dk=sum(bump(c-.22,c+.22,t) for c in(.78,1.68,2.56))
        use(n,0,0,0,PI);pose(n,torso=(.06+.26*dk,0,.03*sin(t*9)),head=(-.16+.05*dk,.62*bump(1.85,2.55,t)*-1,.06*sin(t*6)));walk(n,0,8.7,PI,d,arms=.7,L=.62);mlook(n,eye=1,smile=1.1,lx=-.6,brow=.5);K.lick(lambda:W(2.5*sx,3.50+.55*sx*sx+.10*sin(t*7),zz-.15),ss(0,.20,t),w=.055,sag=-.03,tt=t)
        sw=bump(.4,1.2,t);use(s,0,0,0,PI+.95);pose(s,torso=(-.06,0,0),head=(-.06,.30+.25*sin(t*3.4),.0));fst(s,2.15,4.3,PI+1.25);hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.42,1.10+.05*sin(t*15),.60)(),(1,-.5,-.2));mlook(s,eye=1.5,browY=1.3,brow=-.6,smile=-.4,mouth=.30);skirtk(s,t);use(l,0,0,0,PI-1.25);pose(l,torso=(-.04,0,0),head=(-.05,-.30+.25*sin(t*3.4),0));fst(l,-2.25,3.6,PI-1.25);[hand(l,sd,lambda w=w:T_(l,w*.14,1.02+.03*sin(t*13),.60)(),(1,-.6,-.2)) for sd,w in(('L',1),('R',-1))];mlook(l,eye=1.5,brow=-1,browY=1.3,smile=-.5,mouth=.24);skirtk(l,t);tags(1,n);tags(0,s,l)
        LK((.60-u*.5,2.35,16.3-d*.9),(-.02,3.55+.25*u,zz-4),46,.04-.05*u,focus=(0,2.4,zz),f=5)
    return f
# 18 ---- special delivery
@shot(3.0)
def deliver():
    S=forest();n=ren();straps(n);kk(440,-3.0,4.3,7.6,fill=140);K2=Jelly(0xff4f98,king=1);K2.after();gl=LAY(rl((.2,3.6,8.9),(0,2.6,7.8),0,(.66,.42,1),.5));Q=blocky.Cubes(40,.4,1.4,(0xc08aff,0xe8d0ff,0xff9ac0),5,.055,8);TP=2.08
    def f(t,u):
        S['tick'](t,4);gr=ss(.05,.26,t);up=ss(TP-.34,TP,t);hit=max(0,t-TP)*(t>TP);use(n,0,0,0,.0);pose(n,torso=(.05-.10*gr+.04*sin(t*7)*(1-up),.0,.03*sin(t*5)),head=(-.08+.05*sin(t*9)*(t<1.8),.05*sin(t*3),.10*sin(t*4)));fst(n,0,7.6,0,lead=.12)
        A_=lambda:T_(n,-1.02,1.10+.05*sin(t*16),.62)();B_=lambda:n['tag'].T[0].location+V((-.10,-.12,-.05-.05*math.sin(hit*30)*math.exp(-hit*7)));tip=lambda:W(-2.2,4.4,8.9).lerp(A_(),gr).lerp(B_(),up)
        hand(n,'R',lambda:tip()+V((-.04,.02,-.20)),(1,-.4,-.2));hand(n,'L',lambda:T_(n,.72,.52,.42)().lerp(T_(n,.80,1.55,.40)(),ss(.45,.7,t)*(1-up)).lerp(tip()+V((.34,.02,-.16)),up),(1,-.4,-.2));mlook(n,eye=1.0-.35*bump(.45,1.9,t),brow=.35,browY=.6,smile=1.45,mouth=1.45*mv(24,t,.62)+.10,ly=.5*up);K2.set(-4.0,0,24,PI-.18,6.4);K2.lick(tip,1,w=.062,sag=.04-.10*gr,tt=t*.7);n['tag'].show(0,1+.45*math.exp(-hit*6)*(t>TP)+.06*sin(t*19)*(t>TP));gl.data.energy=90*(t>TP)*(1+.3*sin(t*23));Q.tick(hit*1.6,0,3.5 if t>TP else -60,8.1,1);jt=.05*math.exp(-hit*8)*sin(t*60)*(t>TP)
        LK((.30-u*.26,2.20+jt,14.3-u*.9),(-.06,2.92+jt,7.6),38,-.04+.05*u,focus=(0,2.4,8.1),f=2.8)
    return f
# 19 ---- what does it taste like
@shot(3.2)
def taste():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.46,e=.10);C=Num(['720','760','820','860','940','999','???'],2.1);g=gork(shield=0);retag(g,['20','40']);kk(300,-3.0,4.6,7.4,fill=100);KEY(760,(-4,8,12),(0,5,-4));PL=LAY(rl((0,9.5,1.5),(0,6,-4),0,(.66,.42,1),1.6));SP=blocky.Cubes(60,2.6,3,(0xffe27a,0xffb0d8,0xffffff),6,.11,8);Y0=[(0,0),(.70,1),(.80,2),(.90,3),(1.5,4),(1.60,5),(2.25,6)]
    def f(t,u):
        S['tick'](t,1);A=t<1.5;v=max(0,t-1.5);z0=-3.6;i=[b for a_,b in Y0 if t>=a_][-1];tc=[a_ for a_,b in Y0 if t>=a_][-1];ch=sin(t*17)*(t<.72);yum=ss(.72,.85,t)*(1-ss(1.5,1.62,t));od=ss(2.22,2.36,t);puf=.06*ss(.8,1.0,t)+.10*ss(1.5,1.9,t)
        kingat(K,t,0,0,z0,.0,6.8*(1+puf),sq=1+.05*ch-.05*yum*sin(t*14)+.05*sin(t*23)*od,eye=lerp(1.0,.16,ss(.05,.14,t)*(1-ss(.60,.72,t)))+.30*yum+.5*od,brow=.2-.9*od-.4*yum,browY=.3+.9*od+.4*yum,open=.10+.05*ch+.30*yum+.14*od,wide=1+.35*yum-.35*od,arm=(.5+1.1*yum+.4*sin(t*15)*yum,.5+1.1*yum+.4*sin(t*15+1)*yum),ly=.9*od,hat=.10*sin(t*15)*yum)
        C.at(i,0,11.6+2.2*puf*6.8*.5+.10*sin(t*3),z0,(1+.45*math.exp(-(t-tc)*9)*(i>0))*(1+.05*sin(t*37)*od),.06*sin(t*31)*od);PL.data.energy=900*od*(1+.25*sin(t*21));inside(g,t*1.2,1.0,-.35,z0+3.0,0);[hand(g,sd,lambda s_=s_:T_(g,s_*.8,1.25+.10*sin(t*9+s_),.40)(),(1,-.4,-.2)) for sd,s_ in(('L',1),('R',-1))];mlook(g,eye=1.45,browY=1.2,brow=-.5,smile=-.4,mouth=.2,ly=1,nob=1);g['tag'].show(0,1);SP.tick(max(0,t-.72)*1.3,0,5.0 if yum>.05 else -60,z0+4.5,1.4);jt=.06*od*sin(t*47)
        cam(t,1.5,lambda:LK((.9-t*.25,3.2,11.6-t*.5),(0,7.3,z0),52,-.04+.04*t,focus=(0,6,z0+3),f=6),lambda:LK((-.8+v*.35,4.4+jt,10.8+v*.25),(0,8.7+jt,z0),50,.05-.05*v,focus=(0,7,z0+3),f=6))
    return f
# 20 ---- full
@shot(2.6)
def swell():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.50,e=.10);C=Num(['???'],2.2);n=ren();straps(n);kk(330,-3.0,4.6,7.6,fill=90);KEY(520,(-4,8,12),(0,5,-4));IN_=LAY(rl((0,4.0,-.2),(0,2.6,7.6),0,(.66,.40,1),2.2,3.0));RY=[rayc(0,-3.0,2.6,15,a,'ray4',0xd0a0ff,.55) for a in(-1.15,-.72,-.30,.18,.66,1.12)];Q=blocky.Cubes(60,3.0,6,(0xc08aff,0xe8d0ff,0xff9ac0),6,.10,8)
    def f(t,u):
        S['tick'](t,1);A=t<1.35;v=max(0,t-1.35);w=ss(0,2.5,t);z0=-3.6;tr=.02+.05*w;gp=1+.30*w+.05*sin(t*(9+9*w))*w;kingat(K,t,.04*sin(t*57)*w if A else 60,0,z0,.0,6.9*gp,sq=1-.10*w+tr*sin(t*41),eye=1.35+.15*sin(t*31)*w,brow=-.9,browY=1.1+.4*w,open=.07,wide=.55,arm=(1.3+.4*sin(t*33),1.3+.4*sin(t*33+2)),hat=.10*sin(t*27)*w);em(K.m,.10+1.3*w*(.7+.3*sin(t*19)));C.at(0,0,12.6+3.0*w,z0,1.15+.12*sin(t*29),.10*sin(t*37)) if A else C.off()
        for i,r in enumerate(RY):hide(r,not A);r.scale=(.35+.9*w*(.8+.2*sin(t*13+i*2)),1,.9+.1*sin(t*9+i));r.location.z=6.5
        IN_.data.energy=0 if A else 420+260*sin(t*17)*ss(0,1,v)+300*ss(.3,1.2,v);Q.tick(t*1.4,0,2.5 if A else -60,z0+5,1.6)
        bk=.60*ss(.35,.62,v);use(n,0,0,0,.0);pose(n,torso=(-.06-.10*ss(.35,.6,v),.04*sin(t*3),0),head=(-.16-.04*v,.26*ss(0,.25,v)-.20*ss(.55,.8,v),.10*ss(.0,.3,v)));fst(n,.0 if not A else 60,8.0-bk*.5,0,lead=.14);hand(n,'L',lambda:T_(n,lerp(.62,.50,ss(.6,.9,v)),lerp(.60,1.10,ss(.6,.9,v)),.60)(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-lerp(.62,.50,ss(.6,.9,v)),lerp(.60,1.10,ss(.6,.9,v)),.60)(),(1,-.5,-.2));mlook(n,eye=1.1+.4*ss(.5,.8,v),brow=-.3-.4*ss(.5,.8,v),browY=.6+.7*ss(.5,.8,v),smile=.55-1.0*ss(.45,.8,v),mouth=.05+.25*ss(.6,.9,v),ly=.8);tags(0 if A else 1,n);jt=.07*w*sin(t*49)
        cam(t,1.35,lambda:LK((.5-t*.3+jt,2.6,13.3+t*.3),(0,7.9+jt,z0),54,.05-.06*t,focus=(0,6,z0+3),f=7),lambda:LK((-.16+v*.16,2.15+jt*.5,13.6-v*.6),(.0,2.78+jt*.5,7.8),37,-.03+.05*v,focus=(0,2.4,8.3),f=2.6))
    return f
# 21 ---- and out it all comes
@shot(2.8)
def pop_():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.50,e=1.0);g=gork(shield=0);retag(g,['700']);n=ren();straps(n);kk(420,-3.0,4.6,7.0,fill=130);KEY(560,(-4,8,12),(0,5,-2));BL=LAY(rl((0,6,1.5),(0,2,7),0,(1,.55,.85),5));R=random.Random(7);GP=[tball(R.uniform(.14,.62),0,0,0,_rm('goo3',0xff6fa8,.07,emit=.25,alpha=.80),None,(1,.75,1)) for _ in range(90)];GD_=[(R.uniform(0,6.28),R.uniform(-.25,1.35),R.uniform(9,26)) for _ in GP];DG=digits(34,4,1.25);DD=[(R.uniform(0,6.28),R.uniform(.0,1.25),R.uniform(10,22)) for _ in DG];DN=digits(26,9,.70);TB=.46;HT=lathe([(3.3,.0),(3.5,.25),(3.2,.9),(2.4,1.6),(1.3,2.1),(.1,2.25)],14,_rm('jhcZ',0xf08a3c,.4,emit=.12),None,bev=.04);HU=lathe([(3.2,-.05),(.9,.25)],14,_rm('spst',0xe8dcc8,.7),HT,cap=(0,0));HV=lathe([(.9,-1.3),(.75,.3)],12,_rm('spst',0,0),HT);RG=[lathe([(1.0,-.05),(1.06,0),(1.0,.05),(.94,0)],40,_rm('rng%d'%i,(0xffffff,0xffa0d8)[i],.4,emit=7),None,cap=(0,0)) for i in(0,1)];PD=[prism(16,R.uniform(.4,1.0),R.uniform(.3,.8),.02,.06,_rm('goo3',0,0),R.uniform(-3.2,3.2),R.uniform(3,9)) for _ in range(9)];DB=DUST(30,4,(0xff9ac0,0xffffff),.09,4);TL=1.25+.52
    def f(t,u):
        S['tick'](t,1);A=t<1.25;q=max(0,t-TB);v=max(0,t-1.25);z0=-1.6;k_=ss(0,TB,t);kingat(K,t,.05*sin(t*70) if t<TB+.05 and A else 60,0,z0,0,8.9*(1+.05*k_),sq=1-.20*k_+.04*sin(t*60),eye=1.6,brow=-1,browY=1.5,open=.05,wide=.4,arm=(1.6,1.6));em(K.m,1.0+3.5*k_);BL.data.energy=(500*k_+(3600*math.exp(-q*7) if q>0 else 0)) if A else 0
        for o,(a,e_,sp) in zip(GP,GD_):
            hide(o,q<=0 or not A);r=sp*q*(1-.25*q);x=r*math.cos(a)*math.cos(e_*.9);y=4.2+sp*q*math.sin(e_)*.9-7.5*q*q;z=z0+r*math.sin(a)*math.cos(e_*.9)*.8+1.5;pos(o,x,max(.06,y),z);o.scale=tuple(c*(1+.35*sin(q*19+a)) for c in(1,.85,1.1))
        for o,(a,e_,sp) in zip(DG,DD):hide(o,q<=0 or not A);r=sp*q;pos(o,r*math.cos(a)*math.cos(e_),4.8+sp*q*math.sin(e_)*.95-6*q*q,z0+2+r*.55*abs(math.sin(a)));rot(o,0,.6*sin(q*5+a),q*4*math.cos(a))
        [(hide(o,not(0<q<.42) or not A),pos(o,0,4.4,z0+1),rot(o,.35+1.1*i,0,.3),setattr(o,'scale',((.6+21*q*(1-.5*i*.5)),)*2+(.6+3*(1-q*2.3),))) for i,o in enumerate(RG)];hq=min(q,1.5);hide(HT,q<=0 or not A);pos(HT,-1.2*hq,8.6+13*hq-8*hq*hq,z0-1-3*hq);rot(HT,.9*hq,0,1.5*hq)
        for i,o in enumerate(DN):x=((i*.618)%1-.5)*5.6;zz=3.0+6.0*((i*.382)%1);y0=7.5+5*((i*.27)%1);y=y0-7.5*v;b=.30;y=y if y>b else b+.45*abs(math.sin((b-y)*1.6))*math.exp(-(b-y)*.55);hide(o,A);pos(o,x*(1.0 if abs(x)>.9 else 1.9),y,zz-1.5);rot(o,0,.5*sin(t*4+i),.9*sin(t*3+i*2)*(y>b+.05)+.3*sin(i))
        fl=clamp((v-.0)/.52);use(g,0,0,0,0)
        if A:pos(g['root'],60,0,0);use(n,0,0,0,PI+.25);pose(n,torso=(-.18*ss(0,.12,q)*(q>0)-.02,0,0),head=(.10,0,0));fst(n,.55,8.2,PI+.25);both(n,.62,1.55*ss(.0,.15,q)*(q>0)+.5*(1-ss(0,.15,q)*(q>0)),.35);mlook(n)
        else:
            if fl<1:pose(g,torso=(.2*sin(t*14),0,.25*sin(t*9)),head=(-.1,0,.2*sin(t*12)),legL=(-.9+.5*sin(t*17),0,.3),legR=(-.9-.5*sin(t*17),0,-.3),knL=.6,knR=.6);pos(g['root'],-.55,lerp(7.2,-.6,fl*fl),6.9);rot(g['root'],0,.15,.35*(1-fl));[hand(g,sd,lambda s_=s_:T_(g,s_*1.0,1.5+.35*sin(t*25+s_),.2)(),(1,-.3,-.2)) for sd,s_ in(('L',1),('R',-1))]
            else:b=t-TL;sitg(g,-.55,6.9,.15,t,back=.16);g['root'].location.z+=.30*abs(math.sin(b*8))*math.exp(-b*5);g['head'].rotation_euler[2]+=.16*sin(b*9)*math.exp(-b*1.2)
            mlook(g,eye=1.5 if fl<1 else .9,browY=1.2,brow=-.7,smile=-.6 if fl<1 else -.15,mouth=.42 if fl<1 else .14,nob=fl<1);use(n,0,0,0,-.55);pose(n,torso=(.02,0,0),head=(-.05-.10*(fl<1),-.10+.22*(1-fl),.08*sin(t*6)));fst(n,1.45,6.2,-.55);hand(n,'L',T_(n,.55,.9,.55),(1,-.5,-.2));hand(n,'R',T_(n,-.55,.9,.55),(1,-.5,-.2));mlook(n,eye=1.4,brow=-.4,browY=1.1,smile=.1+.6*ss(.9,1.3,v),mouth=.22,ly=.8*(1-fl),lx=-.5)
        g['tag'].show(0,0);tags(1,n);[hide(p,A) for p in PD];DB.tick(max(0,t-TL)*1.7,-.5,.1 if t>TL else -60,7.3,1.3);jt=(.16*math.exp(-q*5)*(q>0)*A+.07*math.exp(-max(0,t-TL)*8)*(t>TL))*sin(t*61)
        cam(t,1.25,lambda:LK((.35-t*.2,2.5+jt,17.8+q*1.0),(0,4.9+jt,0),47,.04-.05*t,focus=(0,4,2),f=7),lambda:LK((.35-v*.2,2.35+jt,16.0-v*.6),(.12,2.95+jt,6),42,-.04+.04*v,focus=(-.3,2,7),f=4.4))
    return f
# 22 ---- whose number is whose
@shot(3.3)
def swap():
    S=forest();g=gork(shield=0);g['tag'].show(0,0);s=serena();staffs(s);n=ren();straps(n);kk(430,-3.0,4.4,7.4,fill=130);CG=Num(['700','640'],.95);CS=Num(['640','700'],.95);[goo(9,4+i,p=J['torso'],R0=.34,s=.09) for i,J in enumerate((g,s))];R=random.Random(5);PD=[prism(16,R.uniform(.4,1.0),R.uniform(.3,.8),.02,.06,_rm('goo3',0xff6fa8,.07,emit=.25,alpha=.80),R.uniform(-3.2,3.2),R.uniform(2,9)) for _ in range(9)];DN=digits(16,9,.55);HG=tball(.30,0,0,0,_rm('goo3',0,0),g['head'],(1.3,.6,1.2));HG.location=(0,0,.52);T1,T2=.34,.62;TX=2.78
    def f(t,u):
        S['tick'](t,4);A=t<1.45;v=max(0,t-1.45);g['tag'].show(0,0);s['tag'].show(0,0)
        for i,o in enumerate(DN):x=((i*.618)%1-.5)*6;y=7-7*t-((i*.27)%1)*3+4*((i*.27)%1);b=.24;y=y if y>b else b+.3*abs(math.sin((b-y)*1.6))*math.exp(-(b-y)*.7);pos(o,x,y,3+5*((i*.382)%1)-1);rot(o,0,.5*sin(t*4+i),.9*sin(t*3+i*2)*(y>b+.05)+.4*sin(i))
        gx,gz,sx,sz=(-1.08,7.0,1.10,7.2) if A else (-1.22,5.3,.78,7.3);hg=math.exp(-max(0,t-T1)*7)*(t>T1);hs=math.exp(-max(0,t-T2)*7)*(t>T2)
        pr=ss(.75,.95,t);use(g,0,0,0,.20);pose(g,torso=(.12*hg-.10*pr,0,.05*sin(t*5)),head=(.22*hg-.20*bump(.55,1.3,t)-.06*pr*(not A),-.05,.06*sin(t*6)));fst(g,gx,gz,.20);hand(g,'L',lambda:T_(g,.66,.30,.35)().lerp(T_(g,.50,.34,.20)(),pr),(1,-.3,-.5));hand(g,'R',lambda:T_(g,-.66,.30,.35)().lerp(T_(g,-.50,.34,.20)(),pr),(1,-.3,-.5));mlook(g,eye=lerp(.35,1.3,ss(.45,.6,t))-.35*pr,browY=1.0,brow=-.2+.5*pr,smile=-.2+1.3*pr*(1-ss(TX,TX+.1,t)*1.2),mouth=.12+.14*pr,ly=.9*bump(.5,1.4,t))
        an=ss(1.15,1.35,t);use(s,0,0,0,-.16 if A else -.42);pose(s,torso=(.14*hs+.05*an,-.10*an,.04*sin(t*17)*an),head=(.22*hs-.22*bump(.8,1.25,t),(-.30*an) if A else -.06+.05*sin(t*13),.06*sin(t*9)));fst(s,sx,sz,-.16 if A else -.42);hand(s,'R',lambda:T_(s,-.72,.14 if A else .44,.36)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.66,.42,.40)().lerp(T_(s,.05,.52+.09*abs(sin(t*11)),1.0)(),an),(.4,-1,-.2));mlook(s,eye=lerp(.3,1.35,ss(.72,.85,t)),brow=-.5*(1-an)+1.0*an,browY=.9-.5*an,smile=-.5,mouth=.22*(1-an)+1.35*mv(57,t,.62)+.05,ly=.9*bump(.75,1.2,t),lx=-.6*an);skirtk(s,t,.1*hs)
        def at(C,i,J,t0,k0=1):
            q=clamp((t-t0+.30)/.30);h=J['head'].matrix_world.translation;b=max(0,t-t0);yy=h.z+J['tag'].up+4.6*(1-q*q)+.34*abs(math.sin(b*9))*math.exp(-b*5)+.03*sin(t*2.1);return h.x,yy,-h.y
        LT.update(t=t,at=at);use(n,0,0,0,-.2);pose(n,head=(-.06,-.12,.05*sin(t*5)),torso=(0,0,0));fst(n,2.05 if A else .05,4.4 if A else 3.0,-.2);arms(n,t);mlook(n,eye=1.2,smile=.9,browY=.8,lx=-.5);tags(1,n);tags(0,s,g)
        cam(t,1.45,lambda:LK((.20-t*.10,2.35,15.0-t*.35),(.06,2.95,7),40,.03-.03*t,focus=(0,2.4,7.6),f=3.2),lambda:LK((.16-v*.12,2.35,14.1-v*.45),(-.06,2.90,6.6),39,-.04+.04*v,focus=(.5,2.4,7.9),f=3.2))
    LT={}
    def nu(t):
        a=LT['at'](CG,0,g,T1);b=LT['at'](CS,0,s,T2);k=ss(TX,TX+.34,t);kk_=1+.25*bump(TX,TX+.34,t)
        if k<=0:CG.at(0,*a,1);CS.at(0,*b,1)
        else:
            mx,my=(a[0]+b[0])/2,max(a[1],b[1]);p=[lerp(a[i],b[i],k) for i in range(3)];q=[lerp(b[i],a[i],k) for i in range(3)];h=math.sin(PI*k);CG.at(0,p[0],p[1]+.85*h,p[2]+.3*h,kk_) if k<.999 else CG.at(1,*a,1);CS.at(0,q[0],q[1]-.05*h,q[2]-.3*h,kk_) if k<.999 else CS.at(1,*b,1)
    LATE.insert(0,nu);return f
# 23 ---- he does not say thank you
@shot(3.5)
def proud():
    S=forest();[setattr(q.l.data,'energy',q.le*.15) for r_ in S['rows'][:2] for q in r_ if q.l];g=gork(shield=0);n=ren();P=Pack4(n);KY,_=kk(330,-3.0,4.4,7.0,fill=130);goo(9,4,p=g['torso'],R0=.34,s=.09);AN=anvil();DB=DUST(20,4,(0xd8ccb0,0xf0e8d8),.06,3);T0,T1=2.20,2.66;M={}
    def f(t,u):
        S['tick'](t,4);A=t<1.95;v=max(0,t-1.95);KY.data.energy=260;P.sway(t,.05,5);hm=bump(.25,1.9,t);use(n,0,0,0,-.55 if A else -.45);pose(n,torso=(.02,.04*sin(t*2),0),head=(-.07,-.10+.06*sin(t*3),.05*sin(t*2)+.06*ss(.9,1.3,v)));fst(n,1.22 if A else 1.38,7.0 if A else 7.2,-.55);hand(n,'L',T_(n,.50,.62,.42),(1,-.5,-.2));hand(n,'R',T_(n,-.50,.62,.42),(1,-.5,-.2));mlook(n,eye=1.05+.35*bump(2.3,3.2,t),brow=-.2,browY=.6+.5*bump(2.3,3.2,t),smile=.25+.95*ss(2.75,3.1,t),mouth=.16*bump(2.35,2.9,t)+.08*ss(2.9,3.2,t),lx=-.6)
        if A:use(g,0,0,0,.30);pose(g,torso=(-.05,.06*sin(t*2),0),head=(-.08,-.42+.72*bump(.95,1.6,t),.04*sin(t*7)));fst(g,-.86,7.0,.30);hand(g,'L',lambda:T_(g,-.06,.50,.78)(),(.35,-1,0));hand(g,'R',lambda:T_(g,.10,.34,.72)(),(.35,-1,0));mlook(g,eye=.80,brow=.55,browY=.2,smile=-.15,mouth=1.35*mv(58,t,.60),lx=-.8+1.5*bump(.95,1.6,t))
        else:
            dn=ss(.0,.24,v)*(1-ss(.30,.62,v));use(g,0,0,0,.18);pose(g,torso=(.62*dn-.04,0,.06*sin(v*6)*ss(.7,.8,v)),head=(-.18*dn,.20*ss(.7,.95,v),0));fst(g,-1.06,7.1,.18,lead=.22);hand(g,'L',lambda:(AP(t)+V((.40,-.10,.26))).lerp(T_(g,.60,.14,.34)(),ss(.66,.96,v)),(.35,-1,-.2));hand(g,'R',lambda:AP(t)+V((-.40,-.10,.26)),(1,-.3,-.4));mlook(g,eye=1.0-.5*bump(.25,.6,v),brow=.5*(1-ss(.75,1,v)),browY=.4,smile=-.2+.9*ss(.75,1.05,v),mouth=.10+.22*bump(.22,.6,v),lx=.5*ss(.75,1,v))
        tags(1,n,g);DB.tick(max(0,t-T0)*1.3,-1.0,.1 if t>T0 else -60,7.9,.9);cam(t,1.95,lambda:LK((.16+t*.06,2.35,14.6-t*.30),(.14,2.72,7),38,-.03+.02*t,focus=(-.3,2.4,7.9),f=2.8),lambda:LK((.35-v*.18,2.25,15.7-v*.40),(.16,2.86,6.8),40,.04-.04*v,focus=(-.2,2.2,7.6),f=3.2))
    def AP(t):
        q=ss(T0,T1,t);a=W(-.96,.16,8.35);b=T_(g,-.50,1.58,.10)();p=a.lerp(b,q);p.y-=.55*math.sin(PI*q);return p
    def an(t):
        if t<1.95:lie(AN,Matrix.Translation(W(-.66,.02,9.9))@Matrix.Rotation(.5,4,'Z')) if 0 else hide(AN);return
        hide(AN,False);p=AP(t);b=max(0,t-T1);lie(AN,Matrix.Translation(p+V((0,0,-.14+.06*math.sin(b*20)*math.exp(-b*6))))@Matrix.Rotation(.12+.9*ss(T0,T1,t),4,'Z'))
    LATE.append(an);return f
def shardobj(s=.5):
    """a piece of a number that should not exist"""
    G=txt('???',0xb060ff,s,3.4);return G
# 24 ---- one man knows what it means
@shot(2.7)
def shard():
    S=forest();a=alden3();KY,_=kk(260,-3.0,4.2,7.6,fill=90);SH=shardobj(.42);VL=LAY(rl((0,2.2,8.7),(0,2.4,7.8),0,(.66,.42,1),.35));Q=blocky.Cubes(46,.14,1.5,(0xc08aff,0xe8d0ff,0x8a50e0),6,.040,8);TC=2.02;R=random.Random(4);PD=[prism(14,R.uniform(.3,.7),R.uniform(.2,.5),.02,.05,_rm('goo3',0xff6fa8,.07,emit=.25,alpha=.80),R.uniform(-2.2,2.2),R.uniform(5.5,9.5)) for _ in range(9)];DN=digits(9,12,.42);[(pos(o,((i*.618)%1-.5)*4.4,.24,6.0+3.6*((i*.382)%1)),rot(o,-.2,.5*sin(i*2),.4*sin(i*3))) for i,o in enumerate(DN)]
    def f(t,u):
        S['tick'](t,4);A=t<1.5;v=max(0,t-1.5);cr=ss(TC-.10,TC+.03,t);dn=1-ss(.72,1.25,t)
        if A:use(a,0,0,0,.25);pose(a,torso=(.50*dn+.06,0,.05),head=(-.05+.10*dn,-.05,0));kneel(a,-.35,6.9,.25,.9*dn+.1);hand(a,'R',lambda:W(lerp(-.25,-.10,1-dn),lerp(.62,1.55,1-dn)+.10*(1-ss(.0,.35,t)),8.35),(1,-.4,-.3));hand(a,'L',lambda:T_(a,.55,.10,.45)(),(1,-.5,-.2));mlook(a,eye=.8,brow=.1,browY=.2,smile=.15,ly=-.9*dn-.2)
        else:use(a,0,0,0,.10);pose(a,torso=(.02,.05,0),head=(.06-.10*ss(.75,1.0,v),-.06+.34*ss(.78,1.05,v),.02));fst(a,0,7.5,.10);hand(a,'R',lambda:T_(a,-.30,.66+.04*sin(t*33)*bump(TC-.25,TC+.1,t),.82)(),(1,-.5,-.2));hand(a,'L',lambda:T_(a,.66,.05,.18)(),(1,-.5,-.2));mlook(a,eye=.80-.28*ss(.1,.4,v)+.10*ss(.8,1,v),brow=.55*ss(.05,.35,v),browY=-.15,smile=.05-.30*ss(.05,.3,v)+.75*ss(.90,1.15,v),ly=-.8*(1-ss(.75,.95,v)),lx=.7*ss(.80,1.0,v))
        KY.data.energy=130 if A else 260;tags(1 if not A else 0,a);VL.data.energy=46*(1-cr)*(1+.2*sin(t*17)) if not A else 30
        cam(t,1.5,lambda:LK((.35-t*.18,1.85,12.3-t*.2),(-.06,lerp(1.05,1.75,1-dn),8),33,.05-.04*t,focus=(-.2,lerp(.9,1.7,1-dn),8.3),f=1.9),lambda:LK((.12-v*.10,2.15,12.7-v*.75),(.0,2.52,7.5),36,-.03+.03*v,focus=(0,2.3,8.1),f=2.4));Q.tick(max(0,t-TC)*1.3,*HP[:2],HP[2],1) if t>TC else Q.tick(0,0,-60,0,1)
    HP=[0,0,0]
    def sh(t):
        M=a['armRH'].matrix_world.translation;HP[:]=[M.x,M.z,-M.y+.1];cr=ss(TC-.10,TC+.03,t);gr=ss(.30,.42,t) if t<1.5 else 1;p=W(-.25,.38,8.45).lerp(M+V((0,-.16,.16)),gr);hide(SH,cr>.9);c=rig.CAM.matrix_world.translation;SH.location=p;SH.rotation_mode='XYZ';SH.rotation_euler=(0,.10*sin(t*9),math.atan2(c.x-p.x,-(c.y-p.y)));SH.scale=((1-cr)*(1+.06*sin(t*21)),)*3;VL.location=p+V((0,-.35,.1))
    LATE.append(sh);return f
for k in list(SHOTS):
    if k in edl.DUR:DURS[k]=edl.DUR[k]
