"""EP.4 first part: the load, the wish, the mushrooms go dark, the jellies, the king."""
from world4 import *
import shots2 as S2,edl4 as edl,mouth
from shots4 import run,DUST,wob
_V={}
def mv(k,t,a=.46):
    if k not in _V:_V[k]=mouth.track(D+f'ep04/vf/{k}.wav')
    i=(t-edl.AT[k][1]+.03)*40;e=_V[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
P2=math.pi/2
_LK=LK
def LK(p,q,fv,*a,**k):k['f']=k.get('f',2.8)*.60;return _LK(p,q,fv*1.17,*a,**k)
def tags(on,*J):[j['tag'].show(j['tag'].i,on) for j in J]
def kk(e=330,x=-3.0,y=4.6,z=7,tx=0,ty=2.2,rim=300,fill=0):
    k=KEY(e,(x,y,z+7),(tx,ty,z));r=LAY(rl((3.6*(1 if x<0 else -1),5.0,z-4.5),(tx,ty,z),rim,(.55,.88,1),1.6))
    if fill:LAY(rl((2.8*(1 if x<0 else -1),2.6,z+6),(tx,ty,z),fill,(.80,.90,1),1.6))
    return k,r
def both(J,x,y,z,pole=(1,-.5,-.2),w=0):[hand(J,sd,lambda s=s:T_(J,s*x,y,z)(),pole) for sd,s in(('L',1),('R',-1))]
def tongue_hit(t,t0,t1,t2,t3):return ss(t0,t1,t)*(1-ss(t2,t3,t))
# 1 ---- everything heavy goes to the porter
@shot(2.7)
def load():
    S=forest();n=ren();T=Tower(n);g=gork();s=serena();kk(420,-3.4,4.8,7,fill=120);staffs(s);Q=DUST(30,4,(0xd8ccb0,0xf0e8d8),.06,4);TL=1.0;T0=.46
    def f(t,u):
        S['tick'](t);b=math.exp(-max(0,t-TL)*3.2)*(t>TL);k=ss(TL-.02,TL+.08,t);sq=.20*b*abs(math.cos((t-TL)*11));use(n,0,0,0,-.10);st=ss(1.75,2.05,t);pose(n,torso=(.10+.16*b,0,.05*sin(t*9)*b+.03*sin(t*3)*st),head=(-.12-.10*b*0+.16*b,.18*(1-k)-.10*st,.05*sin(t*4)));fst(n,.30,7.7,-.10,lead=.1);n['root'].location.z-=.24*b+.05*k;both(n,.56,.60-.06*b,.42)
        mlook(n,eye=lerp(1.0,1.45,k)-.35*st,browY=.5+.7*k-.3*st,brow=-.3-.5*b,smile=lerp(.4,-.5,k)+1.3*st,mouth=.42*b+.10*st,lx=-.5*(1-k),ly=-.5*(1-k)*ss(.3,.6,t));T.sway(t,.045+.10*b,6.5,sq=sq,anv=0)
        th=ss(T0-.10,T0+.06,t);bk=ss(T0+.25,T0+.55,t);use(g,0,0,0,.42);pose(g,torso=(-.10+.22*th-.10*bk,.10,0),head=(-.16*(1-bk)+.02,.10+.10*sin(t*2.5)*bk,.05*sin(t*4)));fst(g,-1.72,6.3,.42,lead=.15);hand(g,'R',lambda:T_(g,-.42,1.55+.30*th,.55)().lerp(T_(g,-.66,.10,.38)(),bk),(1,-.3,-.4));hand(g,'L',lambda:T_(g,.42,1.55+.30*th,.55)().lerp(T_(g,.62,.46+.06*sin(t*9),.62)(),bk),(1,-.3,-.4));mlook(g,eye=1.0,brow=.5,browY=.4,smile=.7,mouth=1.35*mv(51,t,.62),lx=.35)
        use(s,0,0,0,-.35);pose(s,head=(.12,.12*sin(t*1.5),.08),torso=(0,0,.04));fst(s,2.55,3.4,-.35);hand(s,'R',T_(s,-.62,.42,.42),(-1,-.6,-.2));hand(s,'L',T_(s,.26,.72+.02*sin(t*5),.52),(1,-.6,-.2));mlook(s,eye=.72,brow=.3,browY=.5,smile=-.1,ly=.5,lx=.3);skirtk(s,t);tags(1,n);tags(1 if t>.62 else 0,g);tags(0,s);Q.tick(max(0,t-TL)*1.6,.3,.1 if t>TL else -60,7.3,1)
        j=.05*b*sin(t*60);LK((.55-u*.30,1.75+j,16.3-u*.9),(-.18,3.02+j,7),42,.03-.03*u,focus=(0,2.4,7.6),f=3.6)
    def fl(t):
        q=clamp((t-T0)/(TL-T0));M=T.an0.matrix_world@Matrix.Translation((0,0,.20));h=(g['armLH'].matrix_world.translation+g['armRH'].matrix_world.translation)/2+V((0,-.05,.22))
        if t<T0:lie(T.anv,Matrix.Translation(h)@Matrix.Rotation(.10*sin(t*9),4,'Y'))
        elif q<1:p=h.lerp(M.translation,q);p.z+=2.0*q*(1-q)*1.6;lie(T.anv,Matrix.Translation(p)@Matrix.Rotation(2*PI*q,4,'Y'))
        else:lie(T.anv,M)
    LATE.append(fl);return f
def fardoor(z=-37):
    """far down the path: the door with its violet ring"""
    st=_rm('fds',0x464a86,.9,emit=.50);G=empty();pos(G,0,0,z);tb(13,17,.6,st,0,8.5,0,.2,G);tb(9.0,13.6,.5,_rm('fds2',0x6a70c0,.9,emit=.75),0,6.8,.3,.2,G);r=_rm('fdr',0xc090ff,.3,emit=4.2);ttube([(3.1*math.cos(a),8.6+3.1*math.sin(a),.75) for a in[i*PI/16 for i in range(33)]],1,r,G,.24);ttube([(2.3*math.cos(a),8.6+2.3*math.sin(a),.75) for a in[i*PI/16 for i in range(33)]],1,r,G,.12);tb(.14,13,.2,_rm('fdl',0x181a34,.9),0,6.6,.62,0,G)
    for q in(-1,1):tb(1.4,16,1.2,_rm('fds2',0,0),q*5.2,8,.4,.2,G);tball(.55,q*6.9,3.6,1.2,_rm('fdf',0xffc060,.4,emit=5),G)
    rayc(0,z+2,18,21,0,'ray3',0xd0b0ff,.34);return G
# 2 ---- a wish behind the stone door
@shot(4.0)
def goal():
    S=forest();fardoor();n=ren();T=Tower(n);a=alden3();s=serena();l=livia();kk(430,-3.2,4.4,6.5,fill=110);staffs(s);KEY(150,(3.2,4.4,14.5),(0,2.4,8))
    def front(t):   # seen from behind the cargo covers the number: slide it along the view line until it is in front
        if t>=2.0:G=n['tag'].T[n['tag'].i];c=rig.CAM.matrix_world.translation;G.location=G.location.lerp(c,1.9/(c-G.location).length)
    LATE.append(front)
    def f(t,u):
        S['tick'](t);A=t<2.0;v=max(0,t-2.0);T.sway(t,.05,4.6)
        if A:
            k=ss(.9,1.25,t);use(s,0,0,0,.30);pose(s,torso=(.02,.06*sin(t*2)+.16*k,.02),head=(-.05+.04*sin(t*5),-.10-.20*k,.06*sin(t*2.6)));fst(s,-.25,7.4,.30);hand(s,'R',lambda:T_(s,-.78,.02,.34)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.34,.95,.62)().lerp(T_(s,1.02,1.15,-.10)(),k),(1,-.5,-.2));mlook(s,eye=1.0,brow=.15,browY=.5,smile=.75,mouth=1.15*mv(52,t,.56),lx=-.2*k);skirtk(s,t)
            use(a,0,0,0,-.35);pose(a,head=(.0,.10+.06*sin(t*2),.03));fst(a,1.45,4.6,-.35);arms(a,t);mlook(a,smile=.9,browY=.3,lx=-.4);use(n,0,0,0,.1);pose(n);fst(n,0,40,0);use(l,0,0,0,0);pose(l);fst(l,0,44,0);tags(1,s,a);tags(0,n,l)
            LK((.22-t*.10,2.35,14.3-t*.25),(.16,2.50,7),36,-.02+.02*t,focus=(-.2,2.4,7.6),f=2.6)
        else:
            yw=PI;use(n,0,0,0,yw);pose(n,torso=(.06,0,0),head=(-.16,-.14*ss(.3,.7,v),.06*sin(t*2)));fst(n,1.42,8.6,yw);both(n,.56,.60,.42);mlook(n);use(s,0,0,0,PI-.4);pose(s,torso=(0,.10,0),head=(-.08,.10,.04*sin(t*3)));fst(s,-1.45,8.0,PI-.4);hand(s,'R',lambda:T_(s,-.66,.46,.44)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.30,1.30+.03*sin(t*6),.92)(),(1,-.5,-.2));mlook(s,mouth=1.1*mv(52,t,.5));skirtk(s,t)
            use(a,0,0,0,PI-.1);pose(a,head=(-.10,-.1,0));fst(a,2.45,4.4,PI-.1);arms(a,t);use(l,0,0,0,PI+.2);pose(l,head=(.12,0,0));fst(l,-2.7,4.6,PI+.2);arms(l,t);skirtk(l,t);tags(1,n,s);tags(0,a,l);LK((-.10+v*.10,3.3+v*.15,18.0-v*1.0),(-.02,4.6+.12*v,-4),42,.02-.02*v,focus=(0,3,2-v*6),f=8)
    return f
# 3 ---- home
@shot(2.6)
def want():
    S=forest(rows=((3.5,),(0.5,),(-4,),(-9,),(-15,),(-22,)));n=ren();T=Tower(n);kk(260,-2.6,3.8,8.5,0,2.3,260,70);M=Shroom(.98,8.05,2.30,.50,0,77,lit=0,g=1.0);G=LAY(rl((.95,2.1,9.0),(-.3,2.3,8.6),42,(.50,.95,1),.5));W=LAY(rl((-.8,1.7,10.2),(0,2.3,8.8),0,(1,.76,.42),.5));Q=blocky.Cubes(22,.9,1.5,(0xffe2a0,0xfff4d8),5,.032,7)
    def f(t,u):
        S['tick'](t,4);T.sway(t,.035,5);h=ss(.1,.5,t)*(1-ss(1.50,1.75,t));fk=1 if t<1.30 else (.35+.65*abs(sin(t*23)))*(1-ss(1.95,2.15,t))+.02;M.set(fk);G.data.energy=42*fk;W.data.energy=34*h;tr=ss(1.50,1.80,t);use(n,0,0,0,.05);pose(n,torso=(.05,0,0),head=(-.13*h+.02,-.06*h+.52*tr,.06*sin(t*2.2)));fst(n,-.42,8.4,.05);both(n,.44,.62,.42)
        mlook(n,eye=lerp(1.0,1.30,h)+.25*tr,brow=-.4*h-.5*tr,browY=.5+.5*h+.4*tr,smile=lerp(.5,1.35,h)-1.1*tr,mouth=.20*h+.22*tr,ly=-.55*h,lx=.5*tr,wet=.45*h);tags(1,n);Q.tick(t*.8,-.42,1.6 if h>.05 else -60,8.9,.8)
        LK((.10+u*.10,2.35,14.0-u*.55),(.10,2.60,8.4),35,.02-.03*u,focus=(-.1,2.4,8.9),f=2.0)
    return f
# 4 ---- row by row
@shot(2.4)
def dim():
    S=forest();n=ren();T=Tower(n);g=gork();l=livia();s=serena(staff=1);staffs(s);k_,r_=kk(420,-3.0,4.4,8,fill=130)
    def f(t,u):
        S['tick'](t,0);S['dim'](-24+15.5*t);d=3.3*t;use(n,0,0,0,0);pose(n,torso=(.05,0,.05*sin(t*13)),head=(-.10,-.45*bump(.5,1.1,t),.05*sin(t*6)));run(n,.10,1.2,0,d,L=.9,arms=0,lean=.14);both(n,.50,.62,.42);mlook(n,eye=1.4,brow=-.7,browY=1.0,smile=-.3,mouth=.32+.10*sin(t*12));T.sway(t,.13,7.5,bob=.05)
        use(g,0,0,0,0);pose(g,head=(.0,.15,0));run(g,-1.95,-.2,.02,3.45*t,L=1.05,lean=.2);mlook(g,eye=1.2,brow=.3,browY=.6,smile=-.4,mouth=.25);use(l,0,0,0,0);pose(l,head=(0,-.1+.4*bump(.9,1.6,t),0));run(l,1.60,-.6,0,3.25*t,L=.85);mlook(l,eye=1.35,brow=-.9,browY=1.1,smile=-.4,mouth=.2);skirtk(l,t,.25);use(s,0,0,0,0);pose(s);run(s,1.00,-4.2,0,3.5*t,L=.88);mlook(s,eye=1.3,brow=-.3,browY=.9,smile=-.5,mouth=.3);skirtk(s,t,.25)
        tags(1,n,g,l);tags(0,s);q=d;LK((.35-u*.5,1.65+.04*sin(t*14),9.2+q*.98-u*.4),(-.02,2.72,1.0+q),44,.03*sin(t*5),focus=(0,2.3,1.6+q),f=4)
    return f
# 5 ---- left or right
def tunnels():
    rk=pbr('tnk','rock_wall_10',2.6,0xa8b4bc,val=1.30,world=1,mix=.22,nor=1.6);R=random.Random(5)
    for x,w in((-7.0,6.6),(0,1.15),(7.0,6.6)):tb(w,6.6,3.0,rk,x,3.2,-.9,.4,None,0,R.uniform(-.06,.06),0,taper=(.95,.95))
    for x in(-2.10,2.10):
        for i in range(8):a=PI*i/7;tb(1.0,.85,2.7,rk,x+1.62*math.cos(a),2.9+1.55*math.sin(a),-.7+R.uniform(-.15,.15),.20,None,0,0,-(a-PI/2))
        for q in(-1,1):[tb(.85,1.15,2.7,rk,x+q*1.66,.5+k*1.05,-.7+R.uniform(-.15,.15),.18,None,0,R.uniform(-.15,.15),0) for k in range(3)]
    for i in range(16):tb(R.uniform(1.3,2.3),R.uniform(1.0,1.8),R.uniform(1.4,2.2),rk,-9+i*1.2,R.uniform(4.9,6.0),-1.0+R.uniform(-.2,.5),.25,None,R.uniform(-.2,.2),R.uniform(0,3),R.uniform(-.2,.2))
    tb(24,11,3,rk,0,10.6,-1.9,.4);tb(4.6,6,.5,_rm('tdk',0x2c3a48,.9,emit=.06),-2.1,2.6,-4.6,0);[tb(1.1,1.0,1.0,rk,-2.1+R.uniform(-1.4,1.4),.5+R.uniform(0,3),-4.0,.2,None,R.uniform(0,1),R.uniform(0,3),0) for _ in range(12)]
    film.card(5.6,6.6,fargrad(),2.1,2.9,-7.0);[Shroom(2.1+x,z,h,r,c,i+40) for i,(x,z,h,r,c) in enumerate(((-.95,-3.6,2.3,.55,0),(1.0,-4.6,3.0,.75,1)))];sprig(-4.0,1.6,6,3,4,1.3);sprig(.0,1.3,7,1,6,1.2);sprig(3.9,1.5,6,0,8,1.2)
    def dw(d):d.rectangle([0,0,300,220],fill='#8a5a30');[d.line([0,y,300,y+5],fill='#6e4422',width=4) for y in range(18,220,34)];d.rectangle([6,6,294,214],outline='#4a2a12',width=8);ltext(d,150,104,'?',190,'#ffe2a0',260)
    G=empty();pos(G,0,0,1.15);tb(.14,2.0,.14,pbr('hwd','dark_wooden_planks',1.4),0,1.0,0,.02,G);tb(.86,.62,.08,pbr('hwd','dark_wooden_planks',1.4),0,2.1,.05,.03,G);film.card(.78,.56,ptx4('sgq',300,220,dw,emit=.1),0,2.1,.10,G)
@shot(3.5)
def fork():
    S=forest(rows=((9.5,),(5.0,),),far=0,ray=0,shaft=300);tunnels();n=ren();T=Tower(n);g=gork();KY,_=kk(430,-3.0,4.4,6.4,fill=130);LAY(rl((2.9,3.6,-2.4),(2.6,1.5,5),260,(.5,.95,1),2.4));WD=[tb(.9,.018,.018,_rm('wnd',0xd8fbff,.5,emit=1.2,alpha=.55),0,0,0,0) for _ in range(20)];CP=empty();lathe([(.52,0),(.56,.05),(.50,.20),(.32,.36),(.04,.42)],12,_rm('jhcX',0x7a5ad0,.4,emit=.2),CP);[tball(.07,.44*math.cos(a),.16,.44*math.sin(a),_rm('jhs',0xfff2d0,.4,emit=.7),CP,(1,.6,1)) for a in(0,1.3,2.6,3.9,5.2)];DB=blocky.Cubes(40,1.5,2.0,(0x9fb0c0,0x6a7c90,0xd8ccb0),5,.12,6);ST=[tb(.11,.11,.04,_rm('dzz',0xffe27a,.3,emit=2.4),0,0,0,.02) for _ in range(5)];TB=2.02
    def f(t,u):
        S['tick'](t,4);A=t<1.55;b=max(0,t-TB);T.sway(t,.035+.08*math.exp(-b*3)*(t>TB),5)
        if t<TB+.10:
            k=ss(.95,1.10,t);use(g,0,0,0,.25);pose(g,torso=(.04,.1*sin(t*3),.02),head=(-.06+.05*sin(t*11)*(t<1),.05,.05*sin(t*5)))
            if t<.90:fst(g,-1.22,7.2,.25,lead=.15);hand(g,'R',lambda:T_(g,-.10,.78+.06*abs(sin(t*9)),.50)(),(1,-.5,-.2));hand(g,'L',lambda:T_(g,.66,.25,.35)(),(1,-.5,-.2))
            else:use(g,0,0,0,lerp(.25,PI+.16,ss(.82,1.10,t)));run(g,-1.22,7.2,lerp(.25,PI+.16,ss(.90,1.12,t)),5.9*max(0,t-1.04),L=1.05);h_=1-ss(.94,1.16,t);h_>0 and [hand(g,sd,lambda q=q:T_(g,q*(.10 if q<0 else .66),.60,.45)().lerp(T_(g,q*.66,.30,.30)(),1-h_),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))]
        else:   # comes back with a new hat
            e_=t-TB-.10;d=.95*max(0,e_-.30);use(g,0,0,0,.15);pose(g,torso=(.10+.12*sin(b*7),0,.16*sin(b*5)),head=(.10,0,.20*sin(b*5+1)))
            if e_<.30:q_=ss(0,.30,e_);pos(g['root'],lerp(-2.24,-2.05,q_),0,lerp(.91,1.3,q_));rot(g['root'],0,lerp(PI+.16,.12,q_),0)
            else:walk(g,-2.05,1.3,.12,d,arms=.3,L=.5)
        mlook(g,eye=1.1 if t<TB else .55,brow=.5 if t<TB else -.4,browY=.5,smile=.9 if t<TB else -.3,mouth=1.35*mv(63,t,.62) if t<TB else .25);H_=None
        w=ss(.50,.85,t);pt=ss(2.35,2.62,t);use(n,0,0,0,-.35 if not A else -.25);pose(n,torso=(.04,0,0),head=(-.08-.10*w*(1-pt),.20*(1-w)-.25*w+.55*bump(TB,TB+.6,t),.05*sin(t*3)));fst(n,1.18 if A else .30,7.0 if A else 6.2,-.3);hand(n,'R',lambda:T_(n,-.50,.62,.42)().lerp(T_(n,-.46,1.66+.03*sin(t*6),.52)(),w*(1-ss(TB,TB+.3,t))),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.50,.62,.42)().lerp(T_(n,1.10,.98,.35)(),pt),(1,-.5,-.2));mlook(n,eye=1.0+.35*bump(TB,TB+.7,t),brow=-.2,browY=.6+.5*bump(TB,TB+.7,t),smile=.3+.7*pt,mouth=.22*bump(TB,TB+.6,t)+.10*pt,ly=-.5*w*(1-pt),lx=.3*w*(1-pt)-.5*bump(TB,TB+.7,t))
        for i,o in enumerate(WD):q=(i*.618+t*(1.1+.3*(i%3)))%1;y=1.0+2.9*((i*.382)%1);pos(o,lerp(2.1,.6+1.6*((i*.77)%1),q)+.2*sin(q*5+i),y,lerp(-2.5,8.5,q));rot(o,0,P2+.15,0);hide(o,q<.04 or q>.95)
        DB.tick(max(0,t-TB)*1.7,-2.1,.3 if t>TB else -60,.9,1.2);tags(1,n);tags(1 if t<1.3 else 0,g);v=max(0,t-1.55);jt=.06*math.exp(-b*7)*sin(t*60)*(t>TB)
        cam(t,1.55,lambda:LK((.10+t*.08,2.25,15.9-t*.25),(-.02,2.85,5.5),42,-.02+.02*t,focus=(-.6,2.6,7.4),f=3.6),lambda:LK((.22-v*.10,2.6+jt,14.4-v*.45),(.0,2.75+jt,2),43,.03-.02*v,focus=(.4,2.4,6.4) if t<TB+.3 else (-1.6,2.4,3.0),f=5.0))
    def hat(t):
        on=t>=TB+.05;hide(CP,not on);M=g['head'].matrix_world
        if on:lie(CP,M@Matrix.Translation((.02,0,.87))@Matrix.Rotation(.10,4,'Y')@Matrix.Scale(1.38,4))
        for i,o in enumerate(ST):a=t*5+i*2*PI/5;hide(o,not on);p=M.translation+V((.92*math.cos(a),.92*math.sin(a),1.06+.05*sin(t*7+i)));o.location=p;o.rotation_euler=(t*3,t*2,0)
    LATE.append(hat);return f
# 6 ---- how sweet
@shot(3.0)
def cute():
    S=forest();s=serena();retag(s,['700','680']);staffs(s);kk(400,-3.0,4.2,7.2,fill=110);P=Shroom(1.36,7.5,1.30,.72,1,55,g=.55);J=Jelly();J.after();HT=blocky.Cubes(14,.5,1.3,(0xff8ab8,0xffc0d8),4,.06,2);SPK=blocky.Cubes(26,.55,.9,(0xffc840,0xfff0b0),6,.05,7);TL=1.22
    def f(t,u):
        S['tick'](t,4);h=clamp(t/.55);hx=lerp(4.4,1.36,ss(0,1,h));hy=1.80+1.5*math.sin(PI*h)*(1-h*.3) if h<1 else 1.80;ld=max(0,t-.55);sq=1+.12*sin(t*6)*(t>.9)*.5-.34*math.exp(-ld*7)*math.cos(ld*16)*(t>.55);op=ss(TL-.16,TL,t);k=tongue_hit(t,TL-.02,TL+.14,2.62,2.80);J.set(hx,hy-.02,7.55,-.62,.92,sq,open=.10+.30*op*(1-ss(2.7,2.9,t)),eye=1.25-.5*ss(1.5,1.9,t),brow=-.5,browY=.5,arm=(.4+.5*sin(t*9),.4+.5*sin(t*9+1)),hat=.10*sin(t*6),lx=-.4,ly=.5)
        J.lick(lambda:s['tag'].T[s['tag'].i].location+V((.34-.10*sin(t*13)*(t>1.75),-.10,-.03+.12*sin(t*13)*(t>1.75))),k,w=.095,sag=-.10,tt=t);aw=ss(.45,.75,t)*(1-ss(TL,TL+.12,t));sh=ss(TL+.02,TL+.16,t);use(s,0,0,0,.18);pose(s,torso=(.03-.10*sh,.10*aw,.05*aw),head=(.02-.12*sh,.32*aw+.14*sh,.12*aw+.05*sin(t*22)*sh*(t<2.5)));fst(s,-.55,7.4,.18)
        hand(s,'R',lambda:T_(s,-.66,.02,.34)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.40,.35,.50)().lerp(T_(s,.24,1.02,.56)(),aw).lerp(T_(s,.80,1.10+.08*sin(t*17),.34)(),sh),(1,-.6,-.2));mlook(s,eye=lerp(1.0,.55,aw) if sh<.5 else 1.5,brow=-.6*aw-.6*sh,browY=.7+.6*sh,smile=1.15*aw-.7*sh+.1,mouth=.10*aw+.40*sh,lx=.45*aw,ly=-.7*sh);skirtk(s,t)
        s['tag'].show(1 if t>2.28 else 0,1+.12*abs(sin(t*13))*(1.75<t<2.7));HT.tick(t*1.1,1.5,2.6 if .55<t<TL else -60,7.8,1);SPK.tick(max(0,t-1.5)*1.5,-.2,3.6 if t>1.5 else -60,7.5,.9);v=max(0,t-1.75)
        cam(t,1.75,lambda:LK((.50-t*.12,2.15,14.9-t*.35),(.36,2.50,7),38,-.02+.02*t,focus=(.4,2.4,7.7),f=3),lambda:LK((.10-v*.16,2.55,13.2-v*.22),(.0,2.95,7.3),34,.05-.04*v,focus=(-.3,3.0,7.6),f=2.4))
    return f
# 7 ---- it eats numbers
@shot(3.2)
def swarm():
    S=forest();[setattr(q.l.data,'energy',q.le*.2) for r_ in S['rows'][:2] for q in r_ if q.l];l=livia();g=gork();s=serena();retag(s,['680']);staffs(s);n=ren();T=Tower(n);kk(430,-3.0,4.6,6.6,fill=130);R=random.Random(4);P=[(-2.2,8.2),(2.25,8.0),(-.55,9.0),(1.15,9.2),(-3.1,5.6),(3.0,5.4),(-1.55,4.0),(.55,3.4),(2.0,3.0)];JJ=[Jelly((0xff6fa8,0xff86b8,0xf45f9c)[i%3],hat=3) for i in range(9)];[j.after() for j in JJ];DB=DUST(26,4,(0xff9ac0,0xffd0e0),.07,4)
    def f(t,u):
        S['tick'](t,4);A=t<1.75;v=t-1.75;k=ss(.05,.25,t);use(l,0,0,0,-.10);pose(l,torso=(.10*k+.04*sin(t*14)*(t<2),.10,0),head=(-.14*k,.10*sin(t*3),.05*sin(t*6)));fst(l,0 if A else 40,8.2,-.10);hand(l,'R',lambda:T_(l,-.36,.80,.62)().lerp(T_(l,-.50,1.85+.05*sin(t*9),.46)(),k),(1,-.5,-.2));hand(l,'L',lambda:T_(l,.72,.55+.08*sin(t*11),.50)(),(1,-.5,-.2));mlook(l,eye=1.4,brow=-.9,browY=1.15,smile=-.4,mouth=1.3*mv(53,t,.60));skirtk(l,t)
        for i,(j,(x,z)) in enumerate(zip(JJ,P)):
            t0=1.75+.06+i*.085;q=max(0,t-t0);y=max(0,6.5-15*q*q) if t>t0-.01 else 9;ld=max(0,q-.655);hp=.35*abs(sin(ld*7+i))*(ld>.25)*ss(.25,.35,ld);fa=(-.35*x/2.2);j.set(x if not A else x+60,y+hp,z,fa,(.95,1.1,.9,1.0)[i%4],1+(.25 if y>0 and ld==0 else 0)-.42*math.exp(-ld*8)*math.cos(ld*17)*(ld>0),open=.12+.22*ss(.1,.3,ld),eye=1.2,brow=-.3,browY=.3,arm=(.5+.6*sin(t*11+i),.5+.6*sin(t*11+i+1)),ly=.8,lx=-.5*x/2,hat=.1*sin(t*8+i));W_=j.G;j.lick((lambda j=j,x=x,y=y,z=z,hp=hp,i=i:W(x*.82,y+hp+1.5+.12*sin(t*8+i),z+.55)) if ld>.12 and not A else None,ss(.12,.30,ld),w=.06,sag=.05,tt=t+i)
        for J,x,z,y,br in((g,-1.55,6.3,.30,.5),(s,1.65,6.1,-.30,-.4),(n,.05,6.9,0,-.5)):
            use(J,0,0,0,y);hp=ss(0,.25,v);pose(J,torso=(-.05*hp,.12*sin(t*5+x),0),head=(-.08,.35*sin(t*4.2+x),.05));fst(J,x if not A else x*1.7+(0 if J is not n else 30),z if not A else 3.2,y);mlook(J,eye=1.45,brow=br,browY=1.0,smile=-.45,mouth=.28,lx=.5*sin(t*4.2+x))
        both(n,.50,.62,.42);hand(g,'L',lambda:T_(g,.62,.80,.62)(),(1,-.5,-.2));hand(g,'R',lambda:T_(g,-.62,.80,.62)(),(1,-.5,-.2));hand(s,'R',lambda:T_(s,-.66,.60,.50)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.40,.85,.60)(),(1,-.5,-.2));skirtk(s,t);T.sway(t,.06,7);tags(1 if A else 0,l);tags(0 if A else 1,g,s,n);DB.tick(max(0,v-.5)*1.5,0,.2 if v>.5 else -60,8,1.4)
        cam(t,1.75,lambda:LK((.16-t*.08,2.20,13.4-t*.45),(.0,2.62,8),37,-.03+.03*t,focus=(0,2.4,8.5),f=2.6),lambda:LK((.35-v*.25,3.15,16.9-v*.5),(0,2.45,6.5),44,.03-.03*v,focus=(0,2.0,7.4),f=4.4))
    return f
def shield_on(g,f_=None):
    """the shield leaves his back and rides on the left forearm"""
    def tk(t):
        M=g['armLH'].matrix_world;a=f_(t) if f_ else 0;y=g['root'].rotation_euler[2];F=V((math.sin(y+a),-math.cos(y+a),0));lie(g['shd'],Matrix.Translation(M.translation+F*.16+V((0,0,.10)))@Matrix.Rotation(y+a+PI,4,'Z'));g['shd'].scale=(1,1,1)
    LATE.append(tk)
# 8 ---- strength is the answer to everything
@shot(2.6)
def bash():
    S=forest();g=gork();kk(430,-3.0,4.4,7.0,fill=130);J=Jelly();J.after();K=[Jelly(0xff86b8) for _ in range(3)];TH=.62;TS=1.72;PW=blocky.Cubes(30,.6,1.0,(0xffe2a0,0xff9ac0,0xffffff),5,.08,7);SP=goo(10,4,s=.07,R0=.5);STR=Shroom(3.1,5.6,3.6,1.2,4,31)
    shield_on(g,lambda t:-.55+1.25*ss(TH-.16,TH+.06,t) if t<1.25 else .2)
    def f(t,u):
        S['tick'](t,4);A=t<1.25;sw=ss(TH-.18,TH+.05,t);wd=ss(.1,.4,t)*(1-sw);use(g,0,0,0,.10);hit=ss(TS,TS+.05,t);pr=ss(TH+.15,TH+.4,t)*(1-hit);pose(g,torso=(.12*sw-.06*wd-.10*hit,(-.40*wd+.45*sw)*(1-ss(TH+.1,TH+.4,t)),.10*sin(t*15)*hit),head=(-.04-.10*pr-.15*hit,.15*pr,.08*sin(t*17)*hit));fst(g,-.35,7.0,.10,lead=.2)
        hand(g,'L',lambda:T_(g,lerp(.95,.15,sw),.80,lerp(.35,1.02,sw))().lerp(T_(g,.78,.20,.40)(),ss(1.0,1.3,t)),(1,-.5,-.2));hand(g,'R',lambda:T_(g,-.66,.40,.50)().lerp(T_(g,-.72,1.25,.20)(),pr).lerp(T_(g,-.70,1.35+.20*sin(t*19),.45)(),hit),(1,-.5,-.2));mlook(g,eye=1.1,brow=.9*(1-hit),browY=.5,smile=.2+.9*pr,mouth=.35*sw+.25*pr+.3*hit)
        if t<TH:q=clamp(t/TH);p=(lerp(-2.6,.62,q)+.5,lerp(.2,1.55,ss(0,1,q))+.9*math.sin(PI*q),8.6);sq=1.1;sc=1.05;rl_=-.3*q;yw=-2.6+1.2*q
        elif A:q=(t-TH)/.63;k=math.exp(-(t-TH)*22);p=(lerp(1.05,4.6,q),1.45+1.1*q-1.2*q*q,lerp(8.5,7.2,q));sq=1-.55*k;sc=1.05;rl_=-9*q;yw=.5
        elif t<TS:q=(t-1.25)/(TS-1.25);p=(lerp(4.4,-.30,q),lerp(2.4,2.36,q)+.9*math.sin(PI*q),lerp(7.0,7.92,q));sq=1.15;sc=1.05;rl_=7*(1-q);yw=.0
        else:q=t-TS;p=(-.30+.03*sin(t*21),2.34-.10*ss(0,.8,q),7.90);sq=1-.45*math.exp(-q*9)*math.cos(q*19);sc=1.05;rl_=.05*sin(t*13);yw=.10
        J.set(*p,yw,sc,sq,roll=rl_,open=.14+.20*ss(TS+.1,TS+.25,t),eye=1.3 if A else 1.1,brow=-.3,browY=.6,arm=(.6+.8*sin(t*16),.6+.8*sin(t*16+1)),ly=.9*hit);J.lick((lambda:g['tag'].T[0].location+V((.20*sin(t*11),-.05,-.06))) if t>TS+.16 else None,ss(TS+.16,TS+.34,t),w=.08,sag=-.05,tt=t)
        for i,j in enumerate(K):j.set((-2.5,2.3,1.4)[i],.3*abs(sin(t*6+i)),(5.2,4.6,3.0)[i],0,.9,1+.1*sin(t*7+i),open=.2,eye=1.2,brow=-.3,arm=(.9*sin(t*9+i),.9*sin(t*9)))
        PW.tick(max(0,t-TH)*2.0 if A else max(0,t-TS)*2,.7 if A else -.3,1.6 if t>TH and A else 2.2 if t>TS else -60,8.6,1);pos(SP,-.3,-60,7);g['tag'].show(0,1);jt=.07*math.exp(-max(0,t-TH)*8)*sin(t*60)*(t>TH) if A else .05*math.exp(-max(0,t-TS)*8)*sin(t*60)*(t>TS);v=max(0,t-1.25)
        cam(t,1.25,lambda:LK((.85-t*.30,1.95+jt,15.0-t*.35),(.15,2.45+jt,7),41,.05-.05*t,focus=(0,2.2,8),f=3.6),lambda:LK((.15+v*.10,2.55+jt,13.2-v*.55),(-.20,2.88+jt,7.2),36,-.04+.04*v,focus=(-.3,2.7,7.9),f=2.8))
    return f
# 9 ---- and magic is even better
class Bolts:
    def __init__(s,n=7,c=0xc080ff):
        m=_rm('blt%x'%c,c,.2,emit=6);s.B=[[tball(.11*(1-.7*k/7),0,0,0,m) for k in range(8)] for _ in range(n)]
    def tick(s,i,a,b,q,h=1.2,ph=0):
        for k,o in enumerate(s.B[i]):r=q-.05*k;v=0<r<1;hide(o,not v);v and pos(o,lerp(a[0],b[0],r)+.35*sin(r*7+ph)*(1-r),lerp(a[1],b[1],r)+h*math.sin(PI*r),lerp(a[2],b[2],r))
@shot(3.5)
def spell():
    S=forest();s=serena();retag(s,['680']);staffs(s);kk(420,-3.0,4.3,7.0,fill=110);gl=LAY(rl((-.2,3.6,8.8),(0,2.3,7.2),0,(.78,.46,1),.8));Q=blocky.Cubes(50,1.3,2.6,(0xc080ff,0x8fd8f4,0xffffff),5,.06,9);P=[(-1.9,4.6),(-.75,5.2),(.45,4.4),(1.65,5.0),(.0,3.2)];JJ=[Jelly((0xff6fa8,0xff86b8)[i%2],hat=3) for i in range(5)];BT=Bolts();fl=LAY(rl((0,3.2,8.0),(0,1,4.5),0,(.80,.52,1),2.2));BG=Jelly(0xff5f9e,king=1,alpha=.55);SP=blocky.Cubes(70,2.0,2.2,(0xe0b0ff,0xffc0e0,0xffffff),8,.09,8);TH=2.22
    def f(t,u):
        S['tick'](t,4);A=t<1.85;v=t-1.85;sp=ss(.1,.9,t);use(s,0,0,0,-.10);pose(s,torso=(-.04,.20*sin(t*5)*(t<1.5),.05*sin(t*5)),head=(-.08,.12*sin(t*4),.07*sin(t*5)));fst(s,-.05,7.4 if A else 60,-.10);c_=lambda:T_(s,-.98+.10*math.cos(t*7)*(1-ss(1.3,1.6,t)),.55+.14*sin(t*7)+.45*ss(1.3,1.6,t),.40)();hand(s,'R',c_,(1,-.5,-.2));hand(s,'L',lambda:T_(s,.78,.86+.05*sin(t*6),.45)(),(1,-.5,-.2));mlook(s,eye=.95,brow=.45,browY=.35,smile=1.0,mouth=1.2*mv(56,t,.58));skirtk(s,t,.10*sp);Q.tick(t*1.3,-.2,1.4 if A else -60,7.5,1.2);gl.data.energy=(70*sp*(1+.2*sin(t*19))) if A else 0;tags(1 if A else 0,s)
        h=max(0,t-TH);m_=ss(.34,.86,h)
        for i,(j,(x,z)) in enumerate(zip(JJ,P)):
            BT.tick(i,(0.2,4.2,10.5),(x,.7,z),clamp((v-.02-.03*i)/.34) if not A else 0,1.3,i);jl=1-.5*math.exp(-h*9)*math.cos(h*18)*(h>0);j.set(lerp(x,0,m_) if not A else 60,.9*math.sin(PI*clamp(h/.5))*(h>0)+.3*m_,lerp(z,4.5,m_),.5*sin(t*9+i)*(h>0)*(1-m_)-.2*x,1.05*(1+.15*(h>0)),jl,open=.10+.25*(h>0),eye=1.35,brow=-.5,browY=.8,arm=(.9*sin(t*14+i),.9*sin(t*14+i+1)),lx=-.6*x/2*(h>.2),hat=.15*sin(t*12+i));hide(j.G,m_>.97 or A)
        g_=ss(.62,1.22,h);BG.set(0 if g_>.01 and not A else 60,0,4.5,0,lerp(1.2,4.6,g_),1+.25*math.exp(-max(0,h-.62)*3)*sin((h-.62)*17)*(h>.62),open=.10,eye=ss(.95,1.15,h)*1.1+.05,brow=.5,browY=.1,arm=(.4,.4));hide(BG.G,g_<.01 or A);fl.data.energy=(560*math.exp(-h*6)) if h>0 else 0;SP.tick(h*1.6,0,.3 if h>0 else -60,4.6,1.4);jt=.06*math.exp(-h*6)*sin(t*60)*(h>0)
        cam(t,1.85,lambda:LK((.25-t*.22,2.05,14.2-t*.35),(-.12,2.78,7),38,.05-.04*t,focus=(0,2.5,7.8),f=2.8),lambda:LK((-.40+v*.15,2.30+jt,13.9+v*.6),(.0,1.75+.75*ss(.7,1.6,v)+jt,4.4),40,-.03+.02*v,focus=(0,1.2,4.8),f=3.6))
    return f
def kingset(S,c=0xff4f98,a=.44,e=.13):
    K=Jelly(c,king=1,alpha=a,emit=e);K.after();return K
# 10 ---- oh
@shot(3.2)
def king():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.60);C=Num(['80'],1.9);g=gork();s=serena();retag(s,['680']);n=ren();T=Tower(n);l=livia();staffs(s);kk(430,-3.0,4.6,7.4,fill=120);KL=KEY(700,(-5,8,11),(0,5,-4));PK=LAY(rl((0,7.5,9.5),(0,2.4,7),0,(1,.45,.72),3.0));DB=DUST(40,5,(0xff9ac0,0xd8ccb0),.12,4)
    def f(t,u):
        S['tick'](t,2);A=t<1.7;v=t-1.7;r=ss(0,.75,t);rr=bump(.85,1.65,t);K.set(0,-4.5*(1-r),-4.5,.04*sin(t*3),7,1+.16*math.exp(-max(0,t-.3)*2.2)*sin(t*11)+.05*rr*sin(t*40),lean=.10*ss(.8,1.0,t),open=.10+.55*rr,wide=1+.15*rr,eye=lerp(.5,1.15,ss(.5,.8,t)),brow=.65,browY=-.2,arm=(.5+1.0*rr,.5+1.0*rr),hat=.05*sin(t*7),ly=-.5);C.at(0,0,10.5+.10*sin(t*4),-1.2,ss(.55,.80,t)) if A else C.off();KL.data.energy=700 if A else 0;PK.data.energy=0 if A else 330
        hv=ss(.55,1.0,v)
        for J,x,z,y in((g,-1.72,5.7,.22),(s,1.72,5.9,-.22),(l,62,5.6,-.25),(n,.0,7.4,0)):use(J,0,0,0,y);pose(J,torso=(-.10+.02*sin(t*13+x),0,0),head=(-.34+.03*sin(t*15+x),.04*sin(t*2+x),0));fst(J,x if not A else x+60,z,y);mlook(J,eye=1.5,browY=1.3,brow=-.6,smile=-.5,mouth=.34 if J is not s else .18,ly=-.8);tags(0 if A or J is l else 1,J)
        both(n,.50,.62,.42);T.sway(t,.03,4);hand(g,'R',lambda:T_(g,-.70,.15,.35)(),(1,-.5,-.2));hand(g,'L',lambda:T_(g,.70,.15,.35)(),(1,-.5,-.2));hand(s,'R',lambda:T_(s,-.66,.56,.46)().lerp(T_(s,-.30,.02,-.62)(),hv),(1,-.2,-.6));hand(s,'L',lambda:T_(s,.52,.10,.30)(),(1,-.5,-.2));[hand(l,sd,lambda q=q:T_(l,q*.13,.92,.58)(),(1,-.6,-.2)) for sd,q in(('L',1),('R',-1))];skirtk(s,t);skirtk(l,t);DB.tick(t*1.2,0,.2 if A else -60,-1.0,1.6);jt=.05*rr*sin(t*50)
        cam(t,1.7,lambda:LK((.9-t*.35,1.45+jt,13.9-t*.45),(0,5.75+jt,-4.5),50,.05-.05*t,focus=(0,4.5,-1.5),f=6),lambda:LK((.20+v*.10,2.95,15.4-v*.45),(.16,2.72,6.5),42,-.03+.02*v,focus=(.2,2.6,7.2),f=3.4))
    return f
# 11 ---- one gulp
@shot(2.7)
def gulp():
    S=forest(rows=((8.5,),(2.0,),(-5,),(-10,),(-16,),(-23,)));K=kingset(S,a=.25,e=.05);C=Num(['80','720'],1.9);IL=LAY(rl((0,4.4,7.5),(0,1.8,2.6),0,(1,.9,.9),1.2));g=gork();s=serena();retag(s,['680']);staffs(s);kk(430,-3.0,4.6,6.0,fill=130);KEY(620,(-5,8,13),(0,4.5,0));DB=DUST(44,5,(0xff9ac0,0xd8ccb0,0xffffff),.14,5);SH=prism(24,3.2,3.2,0,.006,_rm('shd4',0x04060a,.95,alpha=.55),0,1.2,None,0);TL=1.12
    shield_on(g)
    def f(t,u):
        S['tick'](t,2);q=max(0,t-TL);ins=t>=TL-.03;x0,z0=-.10,1.2;use(g,0,0,0,PI);
        if not ins:pose(g,torso=(0,0,0),head=(-.45*ss(.62,.80,t),0,0));run(g,x0,6.4,PI,min(5.2,6.2*t*.84),L=1.1);hand(g,'L',lambda:T_(g,.10,.75,.92)(),(1,-.5,-.2));hand(g,'R',lambda:T_(g,-.70,1.45,.30)(),(1,-.5,-.2));mlook(g)
        else:fl=ss(0,.5,q);pose(g,torso=(.10*sin(t*6),.2*sin(t*3),.12*sin(t*5)),head=(.1*sin(t*7),0,.1*sin(t*6)),legL=(-.6+.3*sin(t*9),0,.3),legR=(-.4-.3*sin(t*9),0,-.3),knL=.7,knR=.9);pos(g['root'],x0+.15*sin(t*3)*fl,.55*fl+.1*sin(t*4)*fl,z0+1.7*ss(0,.26,q));IL.data.energy=420;rot(g['root'],0,PI*(1-ss(.05,.55,q)),.25*sin(t*3));[hand(g,sd,lambda s_=s_:T_(g,s_*(.85+.10*sin(t*8)),1.05+.25*sin(t*11+s_),.45)(),(1,-.3,-.3)) for sd,s_ in(('L',1),('R',-1))];mlook(g,eye=1.5,brow=-.8,browY=1.2,smile=-.6,mouth=.15+.15*sin(t*12),nob=1)
        jp=clamp((t-.34)/(TL-.34));y=0 if t<.34 else 8.5*math.sin(PI*jp*.5)*(1-jp**3.2)+0 if jp<1 else 0;zz=lerp(-5.2,z0,ss(0,1,jp));cr=ss(.10,.32,t)*(1-ss(.32,.42,t));K.set(x0,y,zz,.0,6.6,1-.25*cr+.20*ss(0,.16,jp)*(1-ss(.78,1,jp))-.42*math.exp(-q*5)*math.cos(q*13)*ss(0,.09,q),open=.16+.40*(jp>.2)*(1-ss(0,.25,q)),eye=1.1-.5*ss(.35,.6,q)*(1-ss(1.2,1.4,q)),brow=.5-.8*ss(.35,.6,q),browY=.1,arm=(.6+.5*sin(t*9),.6+.5*sin(t*9+1)),hat=.10*sin(t*9)*math.exp(-q*2));K.lick((lambda:K.M.matrix_world.translation+V((.75*sin(t*9),-.85,-.05))) if q>.62 else None,ss(.62,.82,q),w=.075,sag=.30,tt=t)
        SH.scale=(.25+.75*jp,)*2+(1,);pos(SH,x0,.06,z0);hide(SH,jp<=0 or jp>=1);C.at(1 if q>.75 else 0,x0,10.0+y+.15*bump(.75,1.0,q),zz,(1 if t<.5 else 0)+ss(.35,.55,q)*(1+.35*bump(.75,1.05,q)) if t<.5 or q>.35 else 0);use(s,0,0,0,PI+.6);pose(s,torso=(-.12*ss(0,.2,q),0,0),head=(-.2,0,0));fst(s,2.45,6.2,PI+.6);hand(s,'R',lambda:T_(s,-.66,.56,.46)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.5,1.0,.5)(),(1,-.5,-.2));mlook(s);skirtk(s,t,.15*math.exp(-q*3)*(q>0));g['tag'].show(0,1 if not ins else 0);tags(1,s);DB.tick(q*1.7,x0,.1 if q>0 else -60,z0+1.5,1.8);jt=.10*math.exp(-q*6)*sin(t*55)*(q>0)
        LK((.55-u*.35,2.3+jt,18.6-u*.8),(.05,4.55+jt,1.2),46,.03-.04*u,focus=(0,3,2.2),f=6)
    return f
GV=['640','480','320','90','40','20','9','3']
def inside(g,t,x,y,z,yaw=0,amp=1):
    """floating in jelly"""
    use(g,0,0,0,yaw);pose(g,torso=(.10*sin(t*3)*amp,.12*sin(t*2.1),.10*sin(t*2.6)),head=(.06*sin(t*3.4),.10*sin(t*2.2),.08*sin(t*2.9)),legL=(-.55+.25*sin(t*5),0,.28),legR=(-.35-.25*sin(t*5),0,-.28),knL=.7+.2*sin(t*5),knR=.8);pos(g['root'],x+.10*sin(t*1.9),y+.10*sin(t*2.4),z);rot(g['root'],.05*sin(t*2),yaw,.14*sin(t*1.7),'XYZ')
def jellyroom(z):
    """the inside of the king: deep pink all round, light from above, the hat over it"""
    def d(dr):
        for i in range(140):
            k=i/139;c=tuple(int(a+(b-a)*k**1.15) for a,b in zip((92,14,70),(255,132,176)));w=1.25*(1-k)+.06;h=1.20*(1-k)+.05;dr.ellipse([512-900*w,400-900*h,512+900*w,400+900*h],fill=c)
        R=random.Random(4)
        for i in range(46):x,y,q=R.uniform(0,1024),R.uniform(0,1024),R.uniform(6,34);dr.ellipse([x-q,y-q,x+q,y+q],outline=(255,190,214),width=3);dr.ellipse([x-q*.5,y-q*.6,x-q*.1,y-q*.2],fill=(255,222,234))
    G=empty();pos(G,0,0,z);film.card(13,13,ptx4('jin',1024,1024,d,emit=.45,rough=1),0,3.0,0,G);tb(15,.06,11,_rm('jfl',0xe0689a,.25,emit=.10),0,.07-0,5,0,G);rs=[LAY(rl((q*3.0,4.2,z+1.2),(0,2.3,z+2.4),330,(1,.34,.62),1.0)) for q in(-1,1)];tp=LAY(rl((0,6.6,z+3.6),(0,2.4,z+2.2),240,(1,.80,.88),1.4));return G,[*rs,tp]
# 12 ---- "my number!"
@shot(3.2)
def help_():
    S=forest(rows=((3.5,),(-1.0,),(-5,),(-10,),(-16,)));g=gork(shield=0);retag(g,GV[:5],up=1.44);kk(470,-3.0,4.4,6.5,fill=150);K=kingset(S,0xff6aa8,a=.035,e=.02);KEY(560,(3.2,3.6,15),(0,2.4,7.5));jellyroom(4.4);BB=[tball(.05+.05*((i*7)%5)/5,0,0,0,_rm('bbl',0xffd8ea,.05,emit=.35,alpha=.40)) for i in range(30)];DG=[tb(.07,.07,.07,_rm('dgs',0xffc840,.4,emit=3),0,0,0,.01) for _ in range(34)]
    def f(t,u):
        S['tick'](t,0);inside(g,t,-.05,.55,6.8,.06);sp=mv(54,t,.62);ch=.30*(t<.75);[hand(g,sd,lambda s_=s_:T_(g,s_*(.62+.10*sin(t*8+s_)),.95+.22*sin(t*9+s_*2),.66)(),(1,-.4,-.2)) for sd,s_ in(('L',1),('R',-1))];mlook(g,eye=1.45,brow=-.9,browY=1.25,smile=-.5,mouth=1.35*sp+.10*(t<.7),ly=-.6*(t<.7),nob=1);i=0 if t<.55 else 1 if t<1.15 else 2 if t<1.95 else 3 if t<2.65 else 4;tc=(0,.55,1.15,1.95,2.65)[i];g['tag'].show(i,1+.35*math.exp(-(t-tc)*6)*(i>0))
        K.set(0,-1.2,6.0,0,7.2,1+.02*sin(t*5),eye=1);pos(K.F,0,0,0) if 0 else hide(K.F);H_=g['head'].matrix_world.translation
        for j,o in enumerate(BB):q=(j*.618+t*(.22+.1*(j%3)))%1;x_=-1.9+3.8*((j*.382)%1)+.12*sin(t*3+j);pos(o,x_,.3+4.6*q,8.3+1.0*((j*.27)%1) if abs(x_)>.95 else 5.4)
        for j,o in enumerate(DG):q=(j*.618+t*.55)%1;a=j*2.4+t*2;pos(o,H_.x+(.25+.9*q)*math.cos(a),H_.z+1.25+1.9*q,-H_.y+(.25+.6*q)*math.sin(a));rot(o,t*3+j,t*2,0);o.scale=(1-q,)*3
        LK((.22-u*.20,2.55,14.0-u*.75),(.0,3.12,6.8),38,-.05+.07*u,focus=(0,3.1,7.5),f=3.2)
    return f
# 13 ---- no number, no Gork
@shot(3.1)
def rule():
    S=forest(rows=((3.5,),(-1.0,),(-5,),(-10,),(-16,)));l=livia();n=ren();T=Tower(n);g=gork(shield=0);retag(g,['40','20'],up=1.46);DZ=dissolver(g);kk(430,-3.0,4.3,7.4,fill=120);K=kingset(S,0xff6aa8,a=.035,e=.02);KEY(520,(3.2,3.8,14),(0,2.2,6));JR,JL=jellyroom(3.2);PK=LAY(rl((3.0,4.5,10),(0,2.2,7),150,(1,.45,.72),2.0));SP=blocky.Cubes(60,1.2,2.4,(0xffc86a,0xfff0c0),5,.06,9)
    def f(t,u):
        S['tick'](t,0);A=t<2.15;v=max(0,t-2.15);k=ss(.05,.25,t);use(l,0,0,0,.28);pose(l,torso=(.08*k+.03*sin(t*13),.08,0),head=(-.05+.05*sin(t*8),.14,.05*sin(t*5)));fst(l,-.69 if A else 60,7.5,.28);hand(l,'L',lambda:n['torso'].matrix_world@V((-.52,-.10,.72)),(1,-.5,-.2));hand(l,'R',lambda:T_(l,-.46,.82+.06*sin(t*9),.66)(),(1,-.5,-.2));mlook(l,eye=1.45,brow=-1.0,browY=1.2,smile=-.5,mouth=1.25*mv(55,t,.58),wet=.6,lx=.3);skirtk(l,t)
        use(n,0,0,0,-.35);pose(n,torso=(.03,0,.03*sin(t*12)*k),head=(-.05,.38-.55*ss(1.1,1.45,t),.04*sin(t*3)));fst(n,.95 if A else 66,7.2,-.35);both(n,.50,.62,.42);mlook(n,eye=1.45,brow=-.8,browY=1.15,smile=-.45,mouth=.16,lx=-.5*(1-ss(1.1,1.45,t)));T.sway(t,.04,6);tags(1 if A else 0,l,n);PK.data.energy=150 if A else 60
        inside(g,t,0,.55,5.6,0);[hand(g,sd,lambda s_=s_:T_(g,s_*.95,.85+.25*sin(t*13+s_),.35)(),(1,-.4,-.2)) for sd,s_ in(('L',1),('R',-1))];mlook(g,eye=1.5,brow=-.9,browY=1.3,smile=-.7,mouth=.35,ly=.9,nob=1);DZ(lerp(.15,1.35,v/.95) if not A else -9) if 0 else None;DZ(-9 if A else .35+1.05*ss(0,.95,v));[hide(c_,A) for c_ in JR.children if c_.type=='MESH'];[setattr(l_.data,'energy',0 if A else e_) for l_,e_ in zip(JL,(330,330,240))];g['tag'].show(0 if v<.45 else 1,0 if A else 1);pos(g['root'],g['root'].location.x+(60 if A else 0),g['root'].location.z,-g['root'].location.y);K.set(0 if not A else 60,-1.0,4.8,0,7.2,1,eye=1);hide(K.F);SP.tick(v*1.3+.6,0,.5 if not A else -60,5.9,1.2)
        cam(t,2.15,lambda:LK((.20-t*.08,2.25,13.6-t*.30),(.10,2.58,7.2),38,.03-.02*t,focus=(-.4,2.4,7.9),f=2.8),lambda:LK((.35-v*.2,1.75,12.6-v*.5),(.0,2.25,5.6),40,-.05+.05*v,focus=(0,1.5,6.2),f=3.4))
    return f
for k in list(SHOTS):
    if k in edl.DUR:DURS[k]=edl.DUR[k]
