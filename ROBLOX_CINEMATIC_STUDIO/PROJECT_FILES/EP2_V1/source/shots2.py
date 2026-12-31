"""EP.2 'the town with no one': key shots, acted (not posed stills)."""
from world2 import *
import edl2
_EV={}
def mo(k,t,a=.46):
    """mouth opening from the real recording of line k at shot time t"""
    if k not in _EV:
        import mouth;_EV[k]=mouth.track(D+f'ep02/vf/{k}.wav')
    i=(t-edl2.AT[k][1]+.03)*40;e=_EV[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0   # the lips part above .12: quiet vowels stay a little open, only the dips close
def cam(t,cut,A,B):
    """two cameras on one performance"""
    (A if t<cut-1e-6 else B)()
def eyeflash(J,t,a,b):return .1 if a<t<b else 1
def seated(names):
    L=[]
    for n,lv,x,z,yw in names:J=folk(n,lv);L.append((J,x,z,yw))
    def f(t):
        for i,(J,x,z,yw) in enumerate(L):
            sit(J,x,z,yw);a=.5+.5*sin(t*3.2+i*1.7);pose(J,torso=(.10+.05*a,.05*sin(t+i),0),head=(.10-.12*a,.18*sin(t*.9+i*2),0));hand(J,'R',lambda J=J,a=a:T_(J,-.26,.42+.40*a,.66)(),(1,-.6,-.2));hand(J,'L',T_(J,.24,.40,.70),(1,-.6,-.2));mlook(J,smile=.8,lx=.3*sin(t+i))
    return f,L
# 1 ---- it stands a hand's breadth from her face and she sees nobody
@shot(3.6)
def slip1():
    S,pe,CR,ey_,ee=cracks();n=ren();m=mil();h=hat17();K9=SM.killer9();P=slip(s=.9);z0=1.9;sun(.42);dim(.8);pe.default_value=.8;ee.default_value=1.7;KEY(240,(3.0,3.4,8.6),(.6,2.3,z0));rim=rl((-4.4,4.6,z0-2.6),(-.8,2.6,z0),700,(.62,.32,1),1.2);fr=rl((-1.2,3.2,z0+4.6),(-1.0,2.6,z0),120,(.72,.60,1),1.0);[setattr(l,'visible_glossy',False) for l in(rim,fr)];C=blocky.Cubes(80,1.7,3.4,(0xa050ff,0x6a30ff,0xe0b0ff),6,.045,5)
    def f(t,u):
        S['glow'](.18*(.8+.2*sin(t*23)),(.45,.10,1),.1);n['tag'].show(0,0);m['tag'].show(0,1);q=ss(.35,1.05,t);b=ss(1.3,2.1,t);C.tick(t*1.2,-1.1,.2,z0-.2,1)
        pos(K9['root'],-1.44+.10*b,.02+.03*sin(t*1.7),z0-.10);rot(K9['root'],.02+.12*b,PI/2-1.02,0);bk=ss(2.55,3.05,t);rot(K9['armL'],-.95*b*(1-.85*bk)-.05,0,-.10+.10*bk);rot(K9['elL'],-.45*b*(1-.6*bk)-.2,0,0);rot(K9['armR'],.06,0,-.08);rot(K9['elR'],-.2,0,0);rot(K9['head'],.12+.06*b,.38,.05*sin(t*1.3))
        use(m,0,0,0,-PI/2+.62);pose(m,torso=(.06,-.08,.04*sin(t*2)),head=(-.10-.05*b,.10*sin(t*1.5),.16*q));fst(m,1.22,z0+.10,-PI/2+.62);hand(m,'L',T_(m,.62,.16,.26),(.8,-1,-.2));hand(m,'R',T_(m,-.66,.10,.10),(1,-.5,-.2));mlook(m,smile=.62,browY=.55,brow=-.1,eye=1.02,lx=-.25,mouth=mo(2,t))
        use(n,0,0,0,.05);pose(n,torso=(-.05,0,0),head=(-.02,-.16+.06*sin(t*13),.03));fst(n,.26,z0-1.35,.05);hand(n,'L',lambda:V((.84,-(z0-.72),1.95)),(1,-.5,-.1));hand(n,'R',T_(n,-.30,.42,.74),(1,-.7,-.4));mlook(n,eye=1.36,brow=-.85,browY=1.25,smile=-.62,lx=-.55,mouth=.34*(t<2.45),nob=1)   # Mila speaks over his close-up: his own lips stay shut
        v=max(0,t-2.5)/1.1;cam(t,2.5,lambda:LK((.25-u*.5,2.35,10.8+z0-u*1.0),(-.13,2.52,z0-.4),40,-.02+.03*u,focus=(.6,2.5,z0+.3),f=2.6),lambda:LK((-.35+v*.12,2.75,z0+4.2-v*.35),(-.02,1.98,z0-.6),40,.03-.02*v,focus=(.05,1.95,z0-.35),f=1.8))
    def tk(t):
        b=ss(1.3,2.1,t);M=n['torso'].matrix_world@Matrix.Translation((-.22,-.80,.30))@Matrix.Rotation(.45,4,'X')@Matrix.Scale(.91,4);h.parent=None;h.matrix_world=M;top=M@V((-.18,-.10,.62));hp=K9['armLH'].matrix_world.translation;p=hp.lerp(top,ss(2.1,2.45,t));P.parent=None;P.matrix_world=Matrix.Translation(p+V((0,-.04,.12*(t<2.1))))@Matrix.Rotation(-.12,4,'Y')@Matrix.Rotation(.12,4,'X')
    LATE.append(tk);return f
# 1b ---- the insert: two words, and his own name
@shot(2.2)
def slip2():
    town(stone=0,gar=(-9.5,));sun(.50);dim(.8);n=ren();m=mil();h=hat17();P=slip(s=1.0);KEY(260,(-2.6,3.6,6.6),(0,2.2,1.6));pl=rl((.0,1.6,3.6),(0,2.2,2.4),16,(.65,.35,1),.5);pl.visible_glossy=False
    def f(t,u):
        n['tag'].show(0,0);m['tag'].show(0,0);use(n,0,0,0,.05);q=ss(.1,.55,t);up=ss(.80,1.10,t)*(1-ss(2.45,2.75,t));pose(n,torso=(.10-.04*up,.03*sin(t*1.6),0),head=(.30-.20*up,.09*sin(t*1.5)*up,.03*sin(t*2)+.05*up));fst(n,0,1.2,.05);hand(n,'R',T_(n,-.20,.50+.10*q,.80),(1,-.7,-.3));hand(n,'L',T_(n,.42,.24,.72),(1,-.7,-.4));mlook(n,eye=1.2+.12*up,brow=-.8,browY=1+.25*up,smile=-.5,ly=.75-.75*up,lx=.45*ss(1.5,1.7,t)*up,mouth=mo(3,t,.40),nob=1 if .6<t<2.3 else 0);use(m,0,0,0,-.4);pose(m,head=(.05,-.2,.1));fst(m,1.6,.2,-.4);mlook(m,smile=.3)
        LK((.10-u*.14,2.50,5.5-u*.45),(.04,2.12,2.2),31,.02,focus=(-.1,1.95,2.4),f=1.7)
    def tk(t):
        c=n['armRH'].matrix_world.translation;P.parent=None;P.matrix_world=Matrix.Translation(c+V((.16,-.16,.14)))@Matrix.Rotation(.05+.02*sin(t*21),4,'Y')@Matrix.Rotation(.22,4,'X')@Matrix.Scale(1.30,4);h.parent=None;h.matrix_world=n['torso'].matrix_world@Matrix.Translation((.52,-.66,-.10))@Matrix.Rotation(.5,4,'X')@Matrix.Scale(.8,4)
    LATE.append(tk);return f
# 2 ---- one bowl too many
@shot(3.6)
def bowls():
    depot();n=ren();m=mil();h=hat17();B=[bowl(s*.50,1.045,z) for z in(1.55,.45,-1.75,-2.75) for s in(-1,1)]+[bowl(.50,1.045,-.70)];tb(.60,.34,.60,_rm('pot',0x2c2a30,.35,metal=.6),0,1.21,-1.75,.10);fe,L=seated((('man','62',-1.42,-1.28,PI/2),('smith','56',1.42,-2.30,-PI/2),('girl','29',-1.42,-3.12,PI/2)));L[2][0]['tag'].k=0;L[0][0]['tag'].k=0;KEY(680,(-2.0,4.4,7.6),(0,1.6,0));bw=bowl(0,0,0)
    def f(t,u):
        fe(t);n['tag'].show(0,1);m['tag'].show(0,1);w=ss(.15,.95,t);use(m,0,0,0,-PI/2+.55);pose(m,torso=(.10+.22*w,0,0),head=(.12+.16*w,.05,.06*sin(t*2)));fst(m,1.62,.62,-PI/2+.55);hand(m,'R',lambda:T_(m,-.22,.52,.66)().lerp(V((.52,.42,1.20)),w),(1,-.6,-.2));hand(m,'L',T_(m,.30,.44,.62),(1,-.6,-.2));mlook(m,smile=.95,browY=.3,ly=.5*w,lx=-.2)
        k=ss(1.1,2.9,t);use(n,0,0,0,PI/2-.62);pose(n,torso=(.10,-.04,0),head=(.20-.05*k-.14*ss(2.05,2.35,t)+.05*sin(t*7)*(2.2<t<3.2),-.30+.85*k+.05*sin(t*8)*(t<2.0)-.25*ss(2.05,2.4,t),.10*ss(2.3,2.7,t)));sit(n,-1.42,.62,PI/2-.55);hand(n,'R',lambda:T_(n,-.14,.44,.72)().lerp(T_(n,-.10,.80,.80)(),ss(.9,1.2,t)),(1,-.6,-.3),wr=(.8,.1,.2));hand(n,'L',T_(n,.28,.26,.60),(1,-.6,-.3));mlook(n,eye=1.05,brow=-.35,browY=.7,smile=-.05,lx=-.5+1.0*k,ly=.35-.45*ss(2.05,2.3,t),mouth=mo(4,t,.42),nob=1 if 1.9<t<3.2 else 0)
        v=max(0,t-2.0)/1.7;cam(t,2.0,lambda:LK((-.15+u*.4,3.15-u*.2,8.9-u*.9),(-.02,1.95,-.3),48,.02-u*.03,focus=(0,1.7,.4),f=3.4),lambda:LK((.25-v*.18,2.75-v*.05,6.7-v*.35),(-.95,1.98,.55),36,-.02+.02*v,focus=(-1.3,2.3,.9),f=2.4))
    def tk(t):w=ss(.15,.95,t);p=m['armRH'].matrix_world.translation;lie(bw,Matrix.Translation(p.lerp(V((.50,-.45,1.045)),w) if w<1 else V((.50,-.45,1.045))))
    LATE.append(tk)
    for o in(B[3],):hide(o)
    h.parent=n['torso'];pos(h,.0,-.02,.56) if 0 else None;hide(h);return f
# 3 ---- the hand remembers
def dropshape(o,wh):
    """a ball pulled into a tear: round below, pointed above, with one small light on it"""
    r=max(v.co.z for v in o.data.vertices)
    for v in o.data.vertices:
        z=v.co.z/r
        if z>0:q=(1-z)**.55*(1+.35*z);v.co.x*=q/max(1e-3,(1-z*z)**.5);v.co.y*=q/max(1e-3,(1-z*z)**.5);v.co.z=z*r*2.1
    tball(r*.24,-r*.34,-r*.10,r*.86,wh,o)
@shot(4.0)
def tear():
    depot(tz=-1.7,lu=.95);n=ren();m=mil();h=hat17();bw=bowl(0,0,0);[bowl(*q) for q in((-.5,1.045,-1.4),(.5,1.045,-3.3),(-.5,1.045,-3.2))];KEY(360,(-2.0,3.6,6.8),(.3,2.4,1.4));rl((3.6,3.6,-1.0),(.8,2.6,1.4),160,(1,.62,.36),1).visible_glossy=False;dr=_rm('drp',0x8fd6f2,.05,emit=.10);wh=_rm('drw',0xffffff,.1,emit=.9);D_=[tball(.033,0,0,0,dr,None,(1,1,1)) for _ in range(2)];[dropshape(o,wh) for o in D_]
    def f(t,u):
        n['tag'].show(0,1);m['tag'].show(0,1);a=ss(.5,.8,t);b=ss(2.05,2.6,t);use(m,0,0,0,-.16);pose(m,torso=(.10-.06*a,0,0),head=(.26-.10*b,-.05-.06*sin(t*1.4),.04+.08*b));fst(m,.60,1.55,-.16);hand(m,'R',T_(m,-.17,.44+.02*a*sin(t*24),.74),(1,-.7,-.3));hand(m,'L',lambda:T_(m,.22,.42,.74)().lerp(m['head'].matrix_world@V((.36,-.60,.17)),b),(1,-.8,-.2));mlook(m,eye=.92+.2*b,brow=-.75,browY=.55+.5*b,smile=.12-.42*a,ly=.75-.85*b,wet=1,nob=1 if t>1 else 0,mouth=mo(6,t,.40))
        use(n,0,0,0,.42);pose(n,torso=(.06,0,0),head=(.06,.34,.05));fst(n,-1.02,.75,.42);[hand(n,sd,lambda w=w:T_(n,w*.50,.36,.74)(),(1,-.7,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.0,brow=-.9,browY=.7,smile=-.45,lx=.7,wet=t>2.4);h.parent=n['torso'];h.location=(0,-.80,.28);h.rotation_mode='XYZ';h.rotation_euler=(.35,0,0);h.scale=(.88,)*3
        v=max(0,t-2.0)/2.0;cam(t,2.0,lambda:LK((.35-u*.30,2.35,8.5-u*1.35),(-.06,2.40+.06*u,1.2),36,-.02+.02*u,focus=(.6,2.6,2.2),f=1.9),lambda:LK((-.10+v*.16,2.62,6.7-v*.5),(.46,2.62,1.5),31,.02-.02*v,focus=(.55,2.7,2.0),f=1.8))
    def tk(t):
        A,B_=m['armRH'].matrix_world.translation,m['armLH'].matrix_world.translation;b=ss(2.05,2.6,t);p=A+m['torso'].matrix_world.to_3x3()@V((.19,-.03,.02));lie(bw,Matrix.Translation(p)@Matrix.Scale(1.05,4))
        for i,o in enumerate(D_):
            q=t-(1.25+i*.55);e=m['head'].matrix_world@V((-.22+.44*i,-.53,.30));k=clamp(q/.5);o.parent=None;o.location=V((e.x,e.y-.02,e.z-.18*k-(3.2*(q-.5)**2 if q>.5 else 0)));hide(o,q<0 or o.location.z<p.z+.1)
    LATE.append(tk);return f
# 4 ---- the clerk
@shot(3.2)
def desk():
    HN=guild();n=ren();m=mil();p=pam();st=stamp();n['tag'].k=0;KEY(260,(1.6,4.4,3.4),(-.2,2.2,-2.6));pp=[tb(.44,.012,.56,_rm('gpp%x'%0xf4ead0,0xf4ead0,.85),-.14,1.152+.012*i,-2.45,0,ry=.05*i) for i in range(3)];R=random.Random(3);D_=[(R.uniform(-.5,.5),R.uniform(.2,1),R.uniform(-.3,.4),R.uniform(0,6)) for _ in range(10)];fl=[tb(.10,.006,.14,_rm('gpp%x'%0xf4ead0,0,0),0,0,0,0) for _ in D_]
    BT=(.32,1.02,1.72)
    def hit(t):return min((abs(t-b) for b in BT))
    def f(t,u):
        rot(HN[0],0,0,1.2);rot(HN[1],0,0,-2.4-u*.1);n['tag'].show(0,0);m['tag'].show(0,0);p['tag'].show(0,1);y=0
        for b in BT:
            if b-.34<t<=b:y=max(y,ss(b-.34,b-.12,t)*(1-((t-(b-.12))/.12)**2 if t>b-.12 else 1))
        s=bump(-.05,.18,min((t-b for b in BT if t>=b),default=9));z=ss(2.0,2.4,t);use(p,0,0,0,.10);pose(p,torso=(.10-.06*y+.03*s,.06,0),head=(.24-.05*y-.20*z,-.14+.10*z,.04));fst(p,.34,-3.62,.10);hand(p,'R',lambda:V((-.14-.32*y,2.50,1.50+.98*y)),(1,-.5,-.1));hand(p,'L',lambda:V((.84,2.62,1.24)),(1,-.5,-.1));mlook(p,eye=.52+.18*z,brow=.05,browY=.1+.35*z,smile=-.32,ly=.8-.7*z,lx=-.2-.3*z,mouth=mo(9,t))
        use(n,0,0,0,PI/2-.12);pose(n,torso=(.06,0,0),head=(.02-.06*s,-.30,.05*sin(t*2)));fst(n,-1.26,-1.35,PI/2-.12);[hand(n,sd,T_(n,w*.60,.14,.28),(.8,-1,-.2)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.05,lx=.8,browY=.4,smile=.1);use(m,0,0,0,PI);pos(m['root'],0,-30,0)
        for (x,v,w,r),o in zip(D_,fl):
            q=min((t-b for b in BT if t>=b),default=-1);hide(o,not 0<=q<.62);pos(o,x*(.3+q*1.5),1.2+v*1.5*q-2.0*q*q,-2.4+w*(.3+q));rot(o,r+q*7,r,q*5)
        LK((.95-u*.30,2.35,5.3-u*.5),(-.38,2.62,-3.0),43,-.02+u*.03,focus=(.2,2.6,-3.2),f=2.4)
    LATE.append(lambda t:lie(st,Matrix.Translation(p['armRH'].matrix_world.translation+V((0,-.02,-.34)))));return f
# 5 ---- the word nobody has
@shot(3.2)
def hush():
    guild();n=ren();m=mil();C_=crowd((('smith','56',.10,3.3,PI),('mage','72',-1.75,4.0,PI+.1),('arch','38',1.95,4.3,PI-.1),('rich','88',-.75,6.2,PI),('guard','75',.95,6.6,PI),('maid','34',-2.3,7.4,PI+.1),('girl','29',2.5,7.6,PI-.1)));whut(C_[1][0]);[C_[i][0]['tag'].__setattr__('k',0) for i in(2,5,6)];KEY(330,(-2.2,4.2,-3.2),(0,2.3,1.2));gl=_rm('gls',0xbfe4ff,.03,trans=1);mug=empty();prism(10,.12,.15,0,.36,_rm('mugw',0xb0743c,.7),0,0,mug,.01);prism(10,.155,.155,.26,.31,_rm('cgold',0xf4b636,.22,metal=1),0,0,mug,.005)
    def f(t,u):
        n['tag'].show(0,1);m['tag'].show(0,0);a=ss(.45,.75,t);use(n,0,0,0,PI+.14);pose(n,torso=(.02,.0,0),head=(-.02,.08*sin(t*2)+.0,.10*(1-a)));fst(n,.78,-.75,PI+.14);hand(n,'R',lambda:T_(n,-.58,.14,.28)().lerp(T_(n,-.62,1.22,.40)(),ss(.02,.3,t)),(1,-.6,-.2),wr=lambda:V((0,0,1)));hand(n,'L',T_(n,.58,.14,.28),(.8,-1,-.2));mlook(n,eye=lerp(1,1.3,a),smile=lerp(.7,-.3,a),browY=lerp(.4,1.1,a),brow=-.3-.4*a,lx=.5*bump(.9,2.8,t)-.2,mouth=.10*(1-a),nob=1)
        use(m,0,0,0,PI-.35);pose(m,torso=(.05*a,0,0),head=(-.05,-.12*a,0));fst(m,-1.02,-.35,PI-.35);[hand(m,sd,lambda w=w:T_(m,w*.6,.14,.3)().lerp(T_(m,w*.80,.92,.42)(),a),(1,-.6,-.2)) for sd,w in(('L',1),('R',-1))];mlook(m,eye=1+.32*a,browY=1.2*a,brow=-.7*a,smile=.6-1.2*a,lx=.5,mouth=.4*a,nob=1)
        for i,(J,x,z,y) in enumerate(C_):
            b=ss(.55+.05*i,.80+.05*i,t);yw=y+(1-b)*(.9 if i%2 else -.9);use(J,0,0,0,yw);pose(J,torso=(-.05*b,0,0),head=(-.03,(1-b)*.3,0));fst(J,x,z,yw)
            if i==0:hand(J,'R',lambda J=J:T_(J,-.40,.62,.62)(),(1,-.6,-.2))
            mlook(J,eye=lerp(.95,1.32,b),browY=1.1*b,brow=-.4*b,smile=.5-1.0*b,mouth=.42*b,nob=1)
        LK((.22-u*.35,3.35-u*.15,-5.72+u*.35),(-.06,2.36,1.0),47,.02-u*.03,focus=(.3,2.6,.9),f=5.0)
    def tk(t):
        q=t-.70;J=C_[0][0];p0=J['armRH'].matrix_world.translation
        if q<0:lie(mug,Matrix.Translation(p0+V((0,0,-.10))));mug['y']=0
        else:lie(mug,Matrix.Translation(V((-.35,-2.55,max(.12,1.55-2.6*q*q))))@Matrix.Rotation(q*3.0 if 1.55-2.6*q*q>.12 else 2.2,4,'X'))
    LATE.append(tk);return f
# 6 ---- nine, and tomorrow twenty
@shot(3.4)
def nine():
    guild();n=ren();m=mil();o=omyim();st=pbr('gst','medieval_blocks_03',2.4);KEY(250,(-2.2,3.6,8.4),(0,2.0,3.0));fe,L=seated(()) ;C_=crowd((('arch','38',2.7,-.6,PI/2),('smith','56',-2.4,-1.0,-PI/2)))
    def f(t,u):
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);pose(J,torso=(.05,0,0),head=(.05*sin(t*2+i),0,0));fst(J,x,z,y);mlook(J,smile=.5)
        n['tag'].show(0,1);m['tag'].show(0,1);e=ss(.25,.65,t);b=ss(1.5,1.95,t);up=1-(1-e)**2;use(o,0,0,0,0);pose(o,torso=(-.04,0,.05*sin(t*6)),head=(-.22,.10*sin(t*3),.10*sin(t*5)));fst(o,.02,4.05-.55*(1-e),0,y=.16*abs(sin((t-.65)*6))*(.65<=t<.65+PI/3));hand(o,'R',T_(o,-.70,1.10+.05*sin(t*6),.45),(1,-.6,-.2));hand(o,'L',lambda:T_(o,.6,.2,.3)().lerp(T_(o,.62,1.05,.55)(),e),(1,-.6,-.2));mlook(o,smile=1.25,eye=1.16,browY=.7,brow=-.2,mouth=.08+mo(15,t,.5))
        use(n,0,0,0,.36);pose(n,torso=(.12*e-.10*b,0,0),head=(.30*e-.22*b,.22*e,.04));fst(n,-1.12,2.75,.36);hand(n,'R',lambda:T_(n,-.30,.55,.62)(),(1,-.7,-.2));hand(n,'L',lambda:T_(n,.10,.66,.66)().lerp(T_(n,.55,.20,.35)(),b),(1,-.7,-.2));mlook(n,eye=1+.36*b,brow=-.4-.3*b,browY=.4+.9*b,smile=.2-.5*b,lx=.45,ly=.7-.2*b,mouth=.55*b,nob=1 if b>.1 else 0)
        use(m,0,0,0,-.36);pose(m,torso=(.10*e,0,0),head=(.24*e,-.18,.08*sin(t*3)));fst(m,1.14,2.75,-.36);[hand(m,sd,T_(m,w*.62,.30,.20),(1.2,-.1,-.6)) for sd,w in(('L',1),('R',-1))];mlook(m,smile=1.1,eye=.9,lx=-.4,ly=.6,browY=.3)
        LK((.30-u*.3,2.0,10.4-u*.8),(.0,2.08,2.6),43,.02-.03*u,focus=(0,2.0,3.6),f=2.4)
    LATE.append(lambda t:lie(o['lol'],Matrix.Translation(o['armRH'].matrix_world.translation+V((0,-.05,.52)))@Matrix.Rotation(.12*sin(t*6),4,'Y')@Matrix.Scale(.86,4)));return f
# 7 ---- they jump what is not there
@shot(3.4)
def gap():
    S=stairs2();Z=S['Z'];n=ren();K=[(folk('kid','8'),-.62,0),(folk('kid2','7'),.62,.42),(folk('kid3','6'),1.82,.84)];PT=blocky.Cubes(40,3,5,(0xf7a8c4,0xfbd6e2),4,.05,.4);KEY(420,(-4.5,4.6,Z+8),(0,1.5,Z+1));rl((.9,3.3,Z+8.2),(-1.56,1.9,Z+2.7),150,(1,.93,.84),1.2).visible_glossy=False;Q=blocky.Cubes(40,1.9,2.4,(0xa050ff,0xd0a0ff),6,.035,3)
    def f(t,u):
        PT.tick(t*.5,0,0,Z+2,.8);Q.tick(t*1.0,0,0,Z,.7);g=.75+.25*sin(t*4);S['gm'].default_value=5*g;[setattr(l.data,'energy',16*g) for l in S['l']]
        for i,(J,x,d) in enumerate(K):
            q=(t-.25-d*.62)/.62;a=clamp(q);y=0
            if q<=0:z=Z+2.35-(clamp((q+1.0))*.75);y=.10*abs(sin(t*9+i))
            else:z=lerp(Z+1.60,Z-1.15,a);y=lerp(0,.83,a)+1.05*math.sin(PI*a)*.9
            if q>1:c=(q-1)*.9;k=min(int(c),2);z=Z-1.15-1.15*k;y=.83+.40*k;fr_=c-k;fr_=0 if k==2 else fr_;z-=1.15*ss(0,.8,fr_);y+=.40*ss(0,.5,fr_)+.35*math.sin(PI*min(1,fr_/.8)) if fr_>0 else 0
            use(J,0,0,0,PI+.12*(i-1));w=math.sin(PI*a) if 0<q<1 else 0;pose(J,torso=(.12-.2*w,0,.08*sin(t*7+i)),head=(-.05,.3*sin(t*3+i),.08*sin(t*7+i)));fst(J,x,z,PI+.12*(i-1),y=y);[hand(J,sd,lambda J=J,s=s,w=w:T_(J,s*.50,.34,.42)().lerp(T_(J,s*.60,1.62,.15)(),w),(1,-.4,-.2)) for sd,s in(('L',1),('R',-1))];mlook(J,smile=1.2,eye=1,browY=.6)
        use(n,0,0,0,PI/2+.28);r=ss(1.2,2.0,t);pose(n,torso=(.06+.10*r,0,0),head=(.12+.20*r,-.22,.03));fst(n,-1.56,Z+2.7,PI/2+.28);[hand(n,sd,T_(n,s*.58,.14,.28),(.8,-1,-.2)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.2,brow=-.5,browY=.8,smile=-.2,ly=.8);n['tag'].show(0,1)
        LK((1.7-u*.6,2.5-u*.3,Z+11.4-u*1.2),(-.12,1.95-.2*u,Z+.3),46,-.02+.02*u,focus=(-.4,1.4,Z+1.2),f=3.2)
    return f
# 8 ---- nine hundred and ninety-nine
def kneeler(J,x,z,yaw,t,i,k=1):
    use(J,0,0,0,yaw);pose(J,torso=(.22*k,0,0),head=(.30*k,.05*sin(t+i),0));kneel(J,x,z,yaw,k);hand(J,'R',T_(J,-.24,.36,.62),(1,-.6,-.4));hand(J,'L',T_(J,.40,.10,.50),(1,-.6,-.4));mlook(J,smile=.7,ly=.4)
@shot(3.6)
def hero():
    S=stairs2();Z=S['Z'];a=alden();Cc=cup2();C_=crowd((('guard','72',-1.62,Z+1.75,PI-.95),('maid','34',1.66,Z+1.6,PI+.95),('man','62',-.98,Z+3.05,PI-.5),('girl','29',1.05,Z+2.95,PI+.5),('rich','88',-2.6,Z+3.0,PI-.7),('smith','56',2.7,Z+2.9,PI+.7)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];[C_[i][0]['tag'].__setattr__('k',0) for i in(0,1)];[hide(o) for o in bpy.data.objects if o.type=='MESH' and any(q.material and q.material.name.startswith('hdoor') for q in o.material_slots)];KEY(520,(-5,8.2,Z+6),(0,4.2,Z-5));rm=rl((3.8,8.5,Z-9.5),(0,4.6,Z-5),900,(1,.86,.55),1.6);rm.visible_glossy=False;PT=blocky.Cubes(70,3.2,6,(0xffe08a,0xfff6d8,0xf7a8c4),4,.05,1);G=blocky.Cubes(40,1.3,3.4,(0xffd060,0xfff2c0),5,.035,3)
    def f(t,u):
        d=1.02*t;st=3.3-d/1.15*1.0;k=max(0,st);z0=Z-1.15*k-.55;y0=.42+.40*k
        z=Z-5.1+d*1.0;y=lambda zz:.62+.21+.40*math.floor(max(0,(Z-zz-.60)/1.15))
        ph=t*1.6;use(a,0,0,0,0);pose(a,torso=(-.05,.06*sin(ph*PI),.02*sin(ph*PI)),head=(-.02,.22*sin(t*1.3),.03));ry=.83+.40*max(0,(Z-z-1.15)/1.15);pos(a['root'],0,ry-.05+.03*abs(sin(ph*PI)),z)
        for sd,s,o in(('R',-1,0),('L',1,.5)):
            q=ph/2+o;kk=math.floor(q);r=q-kk;L_=1.02/1.6*2;zf=lambda c:Z-5.1+1.02*(c-o)*2/1.6+.30;c0,c1=zf(kk),zf(kk+1)
            if r<.6:zz=c0;yy=y(c0)
            else:e=(r-.6)/.4;e=e*e*(3-2*e);zz=lerp(c0,c1,e);yy=lerp(y(c0),y(c1),e)+.22*math.sin(PI*e)
            foot(a,sd,(s*.27,yy,zz),0)
        hand(a,'R',lambda:T_(a,-.80,1.62+.05*sin(t*9),.25)()+V((.10*sin(t*8),0,0)),(1,-.3,-.2));hand(a,'L',T_(a,.66,.26,.60),(1,-.7,-.2));mlook(a,smile=1.15,eye=.95,browY=.3,mouth=.15);rot(a['cape'],.16+.08*sin(t*3),0,.03*sin(t*2.3));a['tag'].show(0,1.25)
        PT.tick(t*.7,0,0,Z+1,1);G.tick(t,0,ry,z,1)
        for i,(J,x,zc,yw) in enumerate(C_):kneeler(J,x,zc,yw,t,i,ss(-.2+i*.05,.25+i*.08,t))
        v=max(0,t-2.0)/1.6;cam(t,2.0,lambda:LK((.65-u*.6,3.1+u*.10,Z+12.8-u*1.6),(.0,2.72-.30*u,Z-1.6),39,.02-u*.03,focus=(0,4.0,Z-4.4+u),f=3.0),lambda:LK((.10-v*.12,3.02-v*.12,Z+2.75+v*1.0),(.02,3.62-v*.42,Z-2.75+v*1.5),43,.03-.05*v,focus=(0,3.7,Z-2.6+v*1.5),f=2.4))
    LATE.append(lambda t:lie(Cc,Matrix.Translation(a['armLH'].matrix_world.translation+V((.0,-.06,-.02)))@Matrix.Scale(.92,4)));return f
# 9 ---- he knows this face
@shot(3.6)
def cupback():
    S=stairs2();Z=S['Z'];a=alden();n=ren();Cc=cup2();C_=crowd((('maid','34',-2.6,Z+1.2,PI/2),('man','62',2.75,Z+.9,-PI/2),('girl','29',3.4,Z+2.6,-PI/2)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];KEY(330,(-3.4,4.6,Z+9.2),(0,2.4,Z+2.4));rl((3.8,4.6,Z+.4),(.6,2.8,Z+2.6),260,(1,.80,.50),1.2).visible_glossy=False;z0=Z+2.7
    def f(t,u):
        n['tag'].show(0,1);a['tag'].show(0,1.05);g=ss(.15,.75,t);w=ss(1.05,1.35,t);use(n,0,0,0,PI/2-.85);pose(n,torso=(.20*g,0,0),head=(-.08+.08*g,.14,.04*sin(t*2)));fst(n,-1.10,z0,PI/2-.85);[hand(n,sd,lambda s=s:T_(n,s*.36,.30,.60)().lerp(V((-.22+.04*s,-(z0+.66-.16*s),1.30)),g),(1,-.7,-.3)) for sd,s in(('L',1),('R',-1))];mlook(n,smile=.75,eye=1,browY=.4,lx=.35,ly=-.1)
        use(a,0,0,0,-PI/2+.62);pose(a,torso=(-.03-.10*w,0,0),head=(.08-.12*w,-.04,.03));fst(a,1.10,z0-.10,-PI/2+.62);hand(a,'R',lambda:T_(a,-.50,.30,.45)().lerp(T_(a,-.36,.66+.02*sin(t*31)*w,.72)(),ss(.4,.9,t)),(1,-.6,-.2));hand(a,'L',T_(a,.62,.14,.28),(.8,-1,-.2));mlook(a,eye=lerp(.95,1.34,w),brow=lerp(.1,-.9,w),browY=lerp(.3,1.2,w),smile=lerp(1.0,-.45,w),lx=-.35,ly=.1,mouth=max(.12*w*(t<1.6),mo(19,t)),nob=1 if w>0 else 0);rot(a['cape'],.10+.03*sin(t*2),0,0)
        for i,(J,x,z,y) in enumerate(C_):kneeler(J,x,z,y,t,i)
        v=max(0,t-1.45)/2.15;cam(t,1.45,lambda:LK((-.30+u*.45,2.25,Z+12.4-u*1.0),(.04,2.16,z0-.2),39,-.02+u*.03,focus=(.4,2.6,z0+.3),f=2.2),lambda:LK((-.05+v*.14,2.55,z0+6.3-v*.45),(.78,2.50,z0-.1),37,.02-.02*v,focus=(1.0,2.8,z0+.3),f=1.8))
    def tk(t):
        A,B_=n['armLH'].matrix_world.translation,n['armRH'].matrix_world.translation;lie(Cc,Matrix.Translation(A*.5+B_*.5+V((.10,-.02,-.24)))@Matrix.Scale(.95,4))
    LATE.append(tk);return f
# 10 ---- the smile goes out, and his shadow opens its eyes
def settle(J,k,A,B):
    """the last step of a walk: from the walking pose A to the standing pose B, the lifted foot is put down, nothing snaps"""
    if k>=1:return B()
    P=[J[n].rotation_euler for n in('torso','head')];p0=[tuple(q) for q in P];A();p1=[tuple(q) for q in P]
    fa={q[1]:q for q in J['_ik'] if q[0]=='l'};J['_ik']=[q for q in J['_ik'] if q[0]!='l'];r=J['root'];l0=r.location.copy();y0=tuple(r.rotation_euler)
    B();fb={q[1]:q for q in J['_ik'] if q[0]=='l'};J['_ik']=[q for q in J['_ik'] if q[0]!='l']
    r.location=l0.lerp(r.location.copy(),k);r.rotation_euler=[u+(v-u)*k for u,v in zip(y0,tuple(r.rotation_euler))]
    for q,u,v in zip(P,p0,p1):
        for i in range(3):q[i]=u[i]+(v[i]-u[i])*(1-k)
    for sd in'LR':
        a,b=fa[sd],fb[sd];p=[u+(v-u)*k for u,v in zip(a[2],b[2])];p[1]+=.05*math.sin(PI*k)*(sd=='R');foot(J,sd,tuple(p),a[3]+(b[3]-a[3])*k,a[4]*(1-k)+b[4]*k)
@shot(3.8)
def found():
    S=stairs2();Z=S['Z'];a=alden();sun(.55);dim(.7);C_=crowd((('rich','88',-2.2,Z+1.0,PI/2-.4),('maid','34',2.3,Z+1.2,-PI/2+.4)));[J['tag'].__setattr__('k',0) for J,*_ in C_];z0=Z+4.4;KEY(240,(-2.8,3.4,z0+5.6),(0,2.6,z0));rl((2.8,4.4,z0-2.6),(0,2.8,z0),380,(1,.72,.40),1).visible_glossy=False;vl=rl((.5,3.2,z0-2.2),(0,2.8,z0),0,(.6,.25,1),1);vl.visible_glossy=False
    sh=_rm('shw',0x120a1c,1);SH=empty();pos(SH,.92,.12,z0-1.65);[tb(w,h_,.10,sh,x,y,0,.10,SH) for w,h_,x,y in((1.5,2.2,0,1.1),(1.0,1.15,0,3.30),(.8,.7,0,2.95),(.55,1.6,-1.05,2.2),(.55,1.6,1.05,2.2),(1.9,1.2,0,2.5))];em=_rm('she',0x9a40ff,.4,emit=9);ey=[tb(.30,.075,.06,em,s*.24,3.42,.09,.01,SH,rz=s*.28) for s in(-1,1)];Q=blocky.Cubes(70,1.5,3.6,(0x3a1a5a,0x7a30ff,0x1a1024),6,.07,4)
    def f(t,u):
        w=ss(1.45,2.0,t);e=ss(3.55,3.75,t);g=ss(2.7,3.5,t);q0=ss(0,1.35,t);use(a,0,0,0,.10);pose(a,torso=(.06*w,.04,0),head=(.10+.12*w-.06*e,.06,.04*w));walk(a,-.16,z0-1.75,.03,1.75*(1-(1-min(t,1.4)/1.4)**1.6),L=.50,arms=0) if t<1.4 else settle(a,ss(1.4,1.74,t),lambda:walk(a,-.16,z0-1.75,.03,1.75,L=.50,arms=0),lambda:fst(a,-.10,z0,.10,lead=.12));hand(a,'R',lambda:(T_(a,-.78,1.55,.25)()+V((.12*sin(t*9),0,0))).lerp(T_(a,-.24,.50+.02*sin(t*33),.74)(),ss(1.2,1.8,t)),(1,-.7,-.3),wr=(.3,1,.2));hand(a,'L',T_(a,.62,.14,.28),(.8,-1,-.2));mlook(a,smile=lerp(1.1,-.55,w),eye=lerp(1,.80,w),brow=lerp(0,.75,w),browY=lerp(.3,-.1,w),ly=.55*w*(1-e),lx=-.1,mouth=mo(23,t,.36),nob=1);a['tag'].show(0,1.05*(1-.25*(sin(t*50)>.3)*(3.5<t<4.2)));rot(a['cape'],.08+.03*sin(t*2),0,0)
        SH.scale=(1,max(.01,1),max(.01,g));SH.rotation_mode='XYZ';hide(SH,g<.02);[hide(i,e<.05) for i in ey];vl.data.energy=210*e;Q.tick(t*.9,.45,.3 if g>.1 else -40,z0-1.4,1)
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);pose(J,head=(-.1,0,0),torso=(0,0,.05*sin(t*7+i)));fst(J,x,z,y);[hand(J,sd,T_(J,s*(.55),1.45+.1*sin(t*11+i),.3),(1,-.4,0)) for sd,s in(('L',1),('R',-1))];mlook(J,smile=1.1)
        v=(t-3.45)/2.55;cam(t,3.45,lambda:LK((.35-t*.05,2.40,z0+8.6-t*.42),(.10,2.46,z0-.5),39,.03-t*.012,focus=(-.1,2.75,z0+.4-1.4*(1-ss(0,1.35,t))),f=2.2),lambda:LK((.10+v*.12,2.05+v*.06,z0+7.9-v*.8),(.42,2.72,z0-.6),43,-.04+v*.04,focus=lerp3((-.1,2.75,z0+.4),(.55,3.3,z0-1.4),ss(3.6,4.0,t)*(1-ss(4.8,5.3,t))),f=2.0))
    return f
for k_,v_ in edl2.DUR.items():DURS[k_]=v_
KEYS=dict(slip1=3.3,slip2=1.2,bowls=2.3,tear=3.1,desk=.25,hush=1.5,nine=2.4,gap=.72,hero=1.6,cupback=2.2,found=2.9)
def main():
    o=sys.argv[1];os.makedirs(o,exist_ok=True);w,s,th=map(int,sys.argv[2].split(','))
    for a in sys.argv[3:]:
        i,_,q=a.partition(':');fr=[round(float(x)*30) for x in (q or str(KEYS[i])).split(',')]
        try:render(i,fr,o+'/%s_%03d.exr',w,s,th,skip='SKIP' in os.environ)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-900:],flush=True)
if __name__=='__main__':main()
