"""EP.1 full length: Stair Town. 18 new shots between 'who' and 'eye'. Silent acting: story told by faces, numbers and props."""
from town17 import *
from shots import LK,field,HEAD
from eng import *
IK=-.03
def sun(k,S={}):
    if 'o' not in S or S['o'][0].users==0:S['o']=[l for l in bpy.data.lights if l.type=='SUN'];S['e']=[l.energy for l in S['o']];S['b']=[x for x in bpy.context.scene.world.node_tree.nodes if x.type=='BACKGROUND'];S['mx']=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='MIX' and n.data_type=='FLOAT'];S['m0']=[(n.inputs[2].default_value,n.inputs[3].default_value) for n in S['mx']]
    for l,e in zip(S['o'],S['e']):l.energy=e*k
    for n,(a,b) in zip(S['mx'],S['m0']):n.inputs[2].default_value=a*(.25+.75*k);n.inputs[3].default_value=b*(.25+.75*k)
def ren():n=person(OUT['ren']);noscarf();n['tag']=Tag(n,['-0'],up=1.30,size=.60);return n
def mil():m=mila();m['tag']=Tag(m,['2'],up=1.42,size=.58);return m
def walkers(L):
    """L: (name, level, x0, z0, yaw, speed, phase)"""
    W_=[(folk(n,l),*r) for n,l,*r in L]
    def tk(t):
        for J,x,z,y,v,p in W_:use(J,0,0,0,y);pose(J,head=(.02,.12*sin(t*1.3+p),0));walk(J,x,z,y,v*(t+.3)+p*.2,L=.62*J['root'].scale[2],arms=.55);J['root'].location.z-=0;mlook(J,smile=.6,lx=.3*sin(t+p))
    return tk,W_
def petals(n=46,seed=4,R0=4.2):return blocky.Cubes(n,R0,5,(0xf7a8c4,0xfbd6e2),seed,.045,.4)
def handle(J,s,P,off=(0,0,0),r=(0,0,0),sc=1):
    """object rides in the palm of side s, set after contact solving"""
    def tk(t):P.parent=None;P.matrix_world=J['arm'+s+'H'].matrix_world@Matrix.Translation((off[0],-off[2],off[1]))@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[1],4,'Z')@Matrix.Rotation(r[2],4,'Y')@Matrix.Scale(sc,4)
    return tk
KEY=lambda e=260,p=(-3,3.6,7),q=(0,2.4,2):rl(p,q,e,(1,.88,.72),1.8)
# 1 ---- through the gate
@shot(2.7)
def gate():
    S=town();n=ren();m=mil();tk,_=walkers((('rich','88',-3.2,4.5,PI/2+.2,.9,0),('maid','34',3.6,1.5,-PI/2,.8,1),('kid','8',1.5,7.0,PI-.4,1.3,2),('guard','72',-2.6,-.5,.5,.5,3)));PT=petals();rl((0,4,21),(0,2,13),380,(.75,.85,1),3)
    def f(t,u):
        tk(t);PT.tick(t*.5,0,0,8,.8);d=1.75*t;use(m,0,0,0,PI);pose(m,head=(-.02,1.0*bump(.5,2.1,t),.05*sin(t*4)),torso=(.05,.32*bump(.5,2.1,t),0));walk(m,.62,14.2,PI+.05,d,arms=0);use(n,0,0,0,PI);pose(n,head=(-.22*ss(.2,.9,t),.25*sin(t*1.7),0));walk(n,-.62,15.2,PI-.03,d,arms=0)
        P=lambda:(m['torso'].matrix_world@V((-.98,.42,.30)));hand(m,'R',P,(1,-.7,-.4));hand(n,'R',lambda:P()+V((-.10,.12,-.02)),(.6,-1,-.2));hand(m,'L',T_(m,.95,.75+.10*sin(t*6),.45),(1,-.4,-.2));hand(n,'L',T_(n,.78,.10,.25+.18*sin(t*7)),(.6,-1,-.2));mlook(m,smile=1.1,browY=.4,mouth=.0);mlook(n)
        n['tag'].show(0,0);m['tag'].show(0,0);LK((.45-u*.3,1.9+u*.4,26.0-u*3.0),(0,3.75+.35*u,8),45,-.02+.02*u,focus=(0,2.4,12),f=5)
    return f
# 2 ---- numbers everywhere
@shot(2.7)
def nums():
    town();n=ren();m=mil();n['tag'].k=0;m['tag'].k=0;tk,_=walkers((('smith','56',-3.4,1.2,PI/2,1.0,0),('girl','29',2.6,-2.2,-PI/2,.9,1),('rich','88',3.5,-.55,-PI/2,1.15,0),('kid','8',-2.7,1.55,PI/2,1.15,3),('maid','34',-2.7,-3.6,.1,.7,4)));KEY(320,(-2.6,3.4,9.5),(0,2.4,4));PT=petals(30,6)
    def f(t,u):
        tk(t);PT.tick(t*.5,0,0,3,.8);d=.85*t;use(n,0,0,0,0);q=ss(.3,.8,t);r=ss(1.35,1.8,t);pose(n,torso=(.0,.22*q-.45*r,0),head=(-.24*q,.42*q-.95*r,.05*sin(t*2)));walk(n,-.55,2.4,0,d,arms=.4);mlook(n,eye=1.15,browY=1.0*q,brow=-.4,smile=.1,lx=.6*q-1.2*r,ly=-.7,mouth=.30*q)
        use(m,0,0,0,-.05);pose(m,torso=(0,-.15,0),head=(-.05,-.35,.06*sin(t*3)));walk(m,.95,1.9,0,d,arms=0);hand(m,'L',T_(m,.95,1.15+.06*sin(t*7),.70),(1,-.4,-.2));hand(m,'R',T_(m,-.6,.1,.3),(.6,-1,-.2));mlook(m,smile=1.0,browY=.3,lx=-.4)
        n['tag'].show(0,0);m['tag'].show(0,0);LK((-.45+u*.6,1.85,11.9-u*.9),(.16,2.72,2),39,.03-u*.03,focus=(-.5,2.6,3.0+.8*u),f=2.4)
    return f
# 3 ---- and his own
@shot(2.9)
def own():
    town(stone=0);n=ren();m=mil();tk,_=walkers((('smith','56',-4.2,-3.0,PI/2,.8,0),('girl','29',4.0,-4.5,-PI/2,.7,1)));KEY(300,(-2.4,3.8,7.5),(0,2.5,2));vl=rl((-.8,4.4,3.0),(-.8,2.4,2),0,(.6,.25,1),.6);PT=petals(24,8)
    def f(t,u):
        tk(t);PT.tick(t*.5,0,0,1,.8);q=ss(.25,.7,t);r=ss(1.55,1.95,t);fl_=(t>.75)*(1 if t>1.25 else (.35+.65*(sin(t*60)>0)));n['tag'].show(0,fl_*1.12);vl.data.energy=50*fl_*(.8+.2*sin(t*9));m['tag'].show(0,1)
        use(n,0,0,0,.10);pose(n,torso=(-.05*q,.05,0),head=(-.44*q+.34*r,.10*sin(t*2)+.45*r,.03));fst(n,-.86,2.0,.12);hand(n,'R',lambda:(T_(n,-.62,.12,.35)()).lerp(n['head'].matrix_world@V((-.62,-.35,1.12)),ss(.8,1.25,t)*(1-ss(1.9,2.4,t))),(1,-.3,0));mlook(n,eye=1.2-.25*r,brow=-.5-.3*r,browY=1.1*q-.6*r,smile=.0-.45*r,ly=-.9*q+.8*r,lx=.6*r,nob=t<1.6)
        s=ss(1.7,2.1,t);use(m,0,0,0,-.18);pose(m,torso=(.02,-.10,.03*s),head=(.02-.04*s,-.35+.15*s,.16*s+.04*sin(t*3)));fst(m,.98,1.75,-.2);[hand(m,sd,lambda sd=sd,w=w:(T_(m,w*.66,.12,.30)()).lerp(T_(m,w*1.0,.62,.42)(),s),(1,-.6,-.3)) for sd,w in(('L',1),('R',-1))];mlook(m,smile=.35+.4*s,brow=-.7*s,browY=.8*s,lx=-.6)
        LK((.25-u*.3,1.75+u*.2,10.3-u*.9),(.04,2.72,1.8),39,-.02,focus=(-.8,2.7,2.2),f=2.0)
    return f
# 4 ---- eighty-eight
def crowd(L):return [(folk(n,l),x,z,y) for n,l,x,z,y in L]
@shot(3.0)
def rich():
    S=town(gar=(9,-9.5));r=folk('rich');C_=crowd((('maid','34',-1.95,.9,PI-.35),('smith','56',2.0,.5,PI+.35),('kid','8',.95,1.5,PI+.15)));B=bigtxt('88',0,6.05,SZ+1.6,size=1.55);Q=blocky.Cubes(80,2.6,5.5,(0xffd060,0x8fe0ff,0xffffff),5,.07,5);A=magic(2.7);pos(A,0,.5,SZ);KEY(420,(-4,4.2,3),(0,2.4,-3))
    def f(t,u):
        g=ss(.35,.75,t);S['glow'](.5+1.2*g*(1+.10*sin(t*20)),(lerp(.1,1,g),lerp(.55,.72,g),lerp(1,.22,g)),1+3*g);B(ss(.7,.95,t)*(1+.25*bump(.7,1.2,t)));spin(A,t*.8);A.scale=(max(.01,g),)*3;Q.tick(t*1.5,0,.6 if g>.2 else -30,SZ,1.2)
        w=ss(1.15,1.6,t);yw=PI-(PI-.45)*w;use(r,0,0,0,yw);pose(r,torso=(.06*(1-w)-.10*w,0,.04*sin(t*5)*w),head=(-.06-.10*w,0,.06*sin(t*4)*w));fst(r,-.05,-2.55,yw);hand(r,'R',lambda:V((S['pad'][0]-.05,-S['pad'][2]-.10,S['pad'][1])).lerp(T_(r,-1.15,1.15+.05*sin(t*8),.25)(),w),(.8,-1,-.2));hand(r,'L',lambda:T_(r,.6,.1,.3)().lerp(T_(r,1.15,1.10+.05*sin(t*8+1),.25)(),w),(.8,-1,-.2));mlook(r,smile=1.2,brow=.1,browY=.5,mouth=.45*w,eye=.9)
        for i,(J,x,z,y) in enumerate(C_):
            c=ss(.85+.1*i,1.2+.1*i,t);use(J,0,0,0,y);pose(J,torso=(-.08*c,0,.06*sin(t*9+i)*c),head=(-.22,0,0));fst(J,x,z,y,y=.14*abs(sin(t*7+i))*c*(i==2))
            for sd,q in(('L',1),('R',-1)):hand(J,sd,lambda J=J,q=q,c=c,i=i:T_(J,q*.62,.05,.25)().lerp(T_(J,q*(.80+.10*sin(t*12+i)),1.75,.10)(),c),(.8,-.6,0))
            mlook(J,smile=1)
        LK((-.9+u*.9,1.75+u*.3,7.3-u*.7),(.0,3.30+.30*ss(.2,.5,u),-3.4),46,.03-u*.05,focus=(0,2.6,-2.6),f=3.2)
    return f
# 5 ---- the kid
@shot(2.2)
def boy():
    S=town(gar=(9,-9.5));k=folk('kid');C_=crowd((('maid','34',1.55,-1.9,-.9),('smith','56',2.5,-3.1,-1.2)));B=bigtxt('24',.0,5.6,SZ+1.5,size=1.3);Q=blocky.Cubes(50,2.2,5,(0x7ad8ff,0xffffff),7,.06,5);KEY(420,(-3.4,3.2,2.5),(0,1.6,-2.6))
    def f(t,u):
        g=ss(.2,.5,t);S['glow'](.5+.9*g,(.12,.62,1),1+3*g);B(ss(.4,.62,t)*(1+.25*bump(.4,.9,t)));Q.tick(t*1.4,0,.6 if g>.2 else -30,SZ,1.1);w=ss(.65,.95,t);yw=PI-(PI-.35)*w;j=.62*abs(sin((t-.95)*5.2))*(t>.95);use(k,0,0,0,yw);pose(k,torso=(-.10*w,0,.06*sin(t*10)*w),head=(-.10,0,.10*sin(t*8)*w));fst(k,-.05,-2.55+.45*w,yw,y=j)
        for sd,q in(('R',-1),('L',1)):hand(k,sd,lambda q=q:V((q*.16,-S['pad'][2]-.10,S['pad'][1]-.22)).lerp(T_(k,q*.85,1.55,.10)(),w),(.8,-1,0))
        mlook(k,smile=1.25,eye=1.15,browY=1.0,brow=-.2,mouth=.6*w)
        for i,(J,x,z,y) in enumerate(C_):
            c=.5+.5*sin(t*16+i);use(J,0,0,0,y);pose(J,torso=(.06,0,.03*sin(t*6+i)),head=(.10,.05,.05*sin(t*4)));fst(J,x,z,y);hand(J,'L',T_(J,.10+.16*c,.78,.72),(1,-.7,-.3));hand(J,'R',T_(J,-.10-.16*c,.78,.72),(1,-.7,-.3));mlook(J,smile=1.2,eye=.9,mouth=.25)
        LK((-1.7+u*.5,1.35,4.8-u*.5),(.25,2.85,-3.2),50,-.04+u*.04,focus=(0,1.7,-2.2),f=3)
    return f
# 6 ---- his turn
@shot(2.7)
def step():
    S=town();n=ren();m=mil();C_=crowd((('rich','88',2.35,2.9,-2.6),('girl','29',-1.95,3.5,2.6),('smith','56',-2.9,2.3,2.3),('guard','72',3.7,1.4,-2.3)));KEY(300,(2.6,3.8,-3.2),(0,2.4,2));rl((-2,2.5,-2.8),(0,2.4,2),120,(.35,.7,1),1)
    def f(t,u):
        S['glow'](.7);q=ss(.15,.55,t);p=.12*bump(.1,.6,t);d=1.05*ss(.2,2.0,t)*1.35;use(n,0,0,0,PI);pose(n,torso=(.05+.10*bump(.15,.6,t),.05*sin(t*3),0),head=(.02-.20*ss(.9,1.5,t),.18*bump(.6,1.2,t),.03*sin(t*3)))
        pass
        if t<2.0:walk(n,0,3.3,PI,d,L=.42,arms=.25,lift=.12)
        else:fst(n,0,3.3-d,PI,lead=.12)
        mlook(n,eye=1.15,brow=-.75,browY=.9,smile=-.25,ly=-.6*ss(.9,1.5,t),lx=.7*bump(.5,1.2,t),nob=1);hand(n,'R',T_(n,-.40,.42,.66),(.5,-1,-.2));hand(n,'L',T_(n,.34,.46,.70),(.5,-1,-.2))
        use(m,0,0,0,PI-.15);pose(m,torso=(.12*bump(.0,.6,t),0,0),head=(.02,-.05,.10*sin(t*3)));fst(m,.95,4.2,PI-.15);hand(m,'L',lambda:T_(m,.35,.70,.62)().lerp(T_(m,.50,.95+.05*sin(t*9),.60)(),q),(1,-.6,-.3));hand(m,'R',lambda:n['torso'].matrix_world@V((.30,.66,.72)) if t<.45 else T_(m,-.45,.95+.05*sin(t*9),.60)(),(1,-.6,-.3),k=1);mlook(m,smile=1.0,browY=.4,brow=-.3)
        for i,(J,x_,z_,y) in enumerate(C_):use(J,0,0,0,y);pose(J,torso=(.04,.05*sin(t+i),0),head=(.02,.10*sin(t*1.4+i),.06*sin(t*1.1+i)));fst(J,x_,z_,y);hand(J,'R',T_(J,-.20,.52,.52),(.9,-1,-.2));hand(J,'L',T_(J,.20,.42,.56),(.9,-1,-.2));mlook(J,smile=.1,brow=.35,eye=.9)
        LK((-.75+u*.4,2.0+u*.12,-3.35+u*.3),(.10,2.62,2.4),46,.03,focus=(0,2.5,3.0-d),f=2.4)
    return f
# 7 ---- the stone goes wild
@shot(3.0)
def touch():
    S=town();n=ren();Rb=blocky.Ribbons(12,5.5,9,[0xa040ff,0x6a30ff,0xd0a0ff,0x40c8ff]);Q=blocky.Cubes(110,2.4,5,(0xb060ff,0xe0c0ff,0x7fd8ff),5,.06,6);A=magic(2.8);pos(A,0,.5,SZ);n['tag'].k=0;KEY(200,(-4.4,3.6,-2.0),(0,2.4,-2.4));fl_=rl((-1.2,2.9,-3.6),(0,2.5,-2.5),0,(.62,.35,1),1);C_=crowd((('girl','29',2.7,-1.3,-PI/2-.35),('rich','88',3.3,-3.6,-PI/2+.1)))
    def f(t,u):
        q=ss(.15,.70,t);g=ss(.85,1.9,t);sh=.05*g*sin(t*61);n['tag'].show(0,0);k=.5+.4*bump(.6,.9,t)+1.35*g*(1+.15*sin(t*31));S['glow'](k,(lerp(.10,.50,ss(.8,1.2,t)),lerp(.55,.12,ss(.8,1.2,t)),1),1+5*g);fl_.data.energy=130*g*(.85+.15*sin(t*37))
        use(n,0,0,0,PI-.12);pose(n,torso=(.10*q-.14*g+sh*.4,.08*q,.02*sin(t*30)*g),head=(-.04-.10*g+sh*.3,+.25+.42*ss(.9,1.3,t),.04));fst(n,-.02,-2.52+.0*g,PI-.12,lead=.14);trm=.02*sin(t*40)*(1-q)+.02*g*sin(t*53)
        hand(n,'R',lambda:T_(n,-.42,.40,.60)().lerp(V((S['pad'][0]-.04+trm,-S['pad'][2]-.10,S['pad'][1]+.02)),q),(.8,-1,-.2));hand(n,'L',lambda:T_(n,.42,.30,.55)().lerp(T_(n,.70,.12,.30)(),g),(.8,-.8,-.2));mlook(n,eye=1.05+.3*g,brow=-.6-.3*g,browY=.5+.9*g,smile=-.2,mouth=.6*g,nob=1)
        Rb.tick(max(0,t-.9)*1.7,0,.4 if t>.9 else -40,SZ,.95);Q.tick(t*(1+3*g),0,.5 if t>.85 else -40,SZ,1.6);spin(A,t*(1+5*g));A.scale=(max(.01,.35*q+.8*g),)*3
        for i,(J,x_,z_,y) in enumerate(C_):use(J,0,0,0,y);pose(J,torso=(-.18*g,0,0),head=(-.12*g,0,0));fst(J,x_,z_,y);[hand(J,sd,lambda J=J,w=w:T_(J,w*.6,.1,.3)().lerp(T_(J,w*.35,1.35,.62)(),g),(1,-.5,0)) for sd,w in(('L',1),('R',-1))];mlook(J,eye=1.3,browY=1.2,smile=-.4,mouth=.6*g)
        LK((-5.0+u*.5,2.0+u*.15,-4.1+u*.3),(.05,2.72+.30*ss(.35,.8,u),-2.95),46,.04-.06*u+.012*g*sin(t*43),focus=(-.1,2.6,-2.6),f=2.8)
    return f
# 8 ---- everything goes out
@shot(2.8)
def dark():
    S=town(gar=(9,-9.5));n=ren();n['tag'].k=0;C_=crowd((('maid','34',-1.75,2.2,PI-.3),('guard','72',1.85,2.0,PI+.3),('kid','8',-.75,3.0,PI-.1)));B=bigtxt('-0',0,5.55,SZ+1.5,size=1.15,e=2.6);vl=rl((0,5.2,SZ+2.6),(0,2,-2),0,(.6,.3,1),.8);vl.visible_glossy=False;key=KEY(240,(-3.4,4.2,6),(0,2.3,0));Q=blocky.Cubes(40,2.2,4,(0x6a5a8a,0x4a4060),5,.05,.6)
    def f(t,u):
        n['tag'].show(0,0);o=1-ss(.20,.34,t)+.55*bump(.34,.46,t)+.3*bump(.52,.60,t);S['glow'](1.7*o,(.5,.12,1),5*o);dim(max(.0,o if t<.7 else 0));sun(.30+.70*max(0,1-ss(.22,.7,t)));key.data.energy=lerp(240,95,ss(.25,.7,t));b=ss(1.30,1.42,t)*(1 if t>1.7 else .4+.6*(sin(t*70)>0));B(b);vl.data.energy=170*b;Q.tick(t*.4,0,.4 if t>.3 else -30,SZ,-.5)
        use(n,0,0,0,PI);pose(n,torso=(-.05,0,0),head=(-.05-.22*ss(1.4,1.9,t),.0,.0));fst(n,0,-2.52+.35*ss(.15,.4,t),PI);hand(n,'R',lambda:V((S['pad'][0]-.04,-S['pad'][2]-.10,S['pad'][1])).lerp(T_(n,-.50,.50,.60)(),ss(.2,.5,t)),(.8,-1,-.2));hand(n,'L',T_(n,.6,.12,.3),(.8,-1,-.2));mlook(n)
        for i,(J,x,z,y) in enumerate(C_):
            c=ss(1.75+.12*i,2.1+.12*i,t);use(J,0,0,0,y);pose(J,torso=(-.04,0,.02*sin(t*2+i)),head=(-.14+.05*c,(.55 if i==0 else -.6 if i==1 else .3)*c,.10*c));fst(J,x,z,y);[hand(J,sd,T_(J,w*.62,.08,.28),(.8,-1,-.2)) for sd,w in(('L',1),('R',-1))];mlook(J,eye=1.2,browY=1)
        LK((.05,2.35-u*.1,9.6-u*1.6),(0,3.45,-3.4),41,0,focus=(0,3.6,-3.4),f=3.5)
    return f
# 9 ---- laughter
@shot(3.1)
def haha():
    S=town(gar=(-9.5,));S['glow'](.03,(.5,.12,1),0);dim(.7);sun(.9);C_=crowd((('rich','88',-.98,2.1,.12),('girl','29',1.10,1.8,-.15),('smith','56',-2.35,.3,.3),('guard','72',2.55,.1,-.3),('kid','8',.16,3.0,.0)));KEY(420,(-2.8,3.2,8),(0,2.5,2))
    def f(t,u):
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);k=ss(.08*i,.3+.08*i,t);laugh(J,t,i*1.9,k,(lambda i=i,x=x,z=z:V((x*.72,-(z+1.30),1.92+.05*sin(t*15+i))) ) if i in(0,3) else None);fst(J,x,z,y);[hand(J,sd,T_(J,w*.18,.40+.02*sin(t*15+i),.55),(.9,-1,-.2)) for sd,w in(('L',1),('R',-1))] if i in(1,2) else None;i==4 and [hand(J,sd,T_(J,w*.30,.2+.08*sin(t*15),.6),(.9,-1,-.2)) for sd,w in(('L',1),('R',-1))]
        if t<1.6:LK((.25-u*.5,1.95,10.9-u*.8),(.05,2.52,1.6),41,.06-.03*u,focus=(0,2.6,2.2),f=3.6)
        else:LK((-.55+(u-.5)*.6,2.05,7.4-(u-.5)*.9),(-.62,2.66,2.0),35,-.08+.05*u,focus=(-.7,2.6,2.4),f=2.4)
    return f
# 10 ---- he shrinks
@shot(2.8)
def shame():
    S=town();S['glow'](.03,(.5,.12,1),0);n=ren();C_=crowd((('smith',None,-1.72,2.3,PI-.35),('girl',None,1.80,2.1,PI+.35)));KEY(300,(-2.6,3.6,5.6),(0,2.5,-1.4));rl((2.4,2.4,-3.4),(0,2.5,-1.5),30,(.55,.40,1),1);dim(.55);sun(.72)
    def f(t,u):
        q=ss(.9,1.7,t);n['tag'].show(0,1);use(n,0,0,0,0);pose(n,torso=(.05+.20*q,.10*sin(t*1.4)*(1-q),0),head=(.0+.34*q,.42*bump(.0,.7,t)-.42*bump(.55,1.3,t),.03));fst(n,0,-1.55,0);[hand(n,sd,lambda w=w:T_(n,w*.66,.16-.06*q,.22+.10*q)(),(.7,-1,-.2)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.05-.30*q,brow=-.85,browY=.8-.3*q,smile=-.55,lx=.9*bump(.0,.7,t)-.9*bump(.55,1.3,t),ly=.9*q,wet=t>1.9)
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);laugh(J,t,i*2.2);fst(J,x,z,y);[hand(J,sd,T_(J,w*.3,.4,.55),(.9,-1,-.2)) for sd,w in(('L',1),('R',-1))]
        LK((.35-u*.3,2.05+u*.05,4.5-u*1.35),(0,2.62-.16*q,-1.5),36,.02-u*.02,focus=(0,2.6-.1*q,-1.2),f=1.7)
    return f
# 11 ---- she steps in
@shot(2.9)
def shield():
    S=town();S['glow'](.03,(.5,.12,1),0);n=ren();m=mil();C_=crowd((('rich',None,-1.95,3.5,PI-.35),('guard',None,2.05,3.3,PI+.35)));KEY(380,(-2.8,3.4,6.4),(0,2.4,.2));dim(.7);sun(.85)
    def f(t,u):
        n['tag'].show(0,1);m['tag'].show(0,1);a=ss(.05,.42,t);st=bump(.95,1.25,t);use(n,0,0,0,.05);pose(n,torso=(.24-.18*ss(.7,1.2,t),0,0),head=(.34-.42*ss(.7,1.2,t),.25*ss(.7,1.2,t),0));fst(n,-1.22,-1.5,.05);[hand(n,sd,T_(n,w*.62,.12,.30),(.7,-1,-.2)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=lerp(.8,1.2,ss(.7,1.2,t)),brow=-.7,browY=.9,smile=-.25,lx=.6,ly=.3-.3*u,wet=1)
        x=lerp(2.5,.42,a);y=.32*math.sin(PI*clamp((t-.05)/.37));use(m,0,0,0,-.05);pose(m,torso=(.10+.12*st,-.35*(1-a)+.08*sin(t*7)*a,.05*st),head=(.08+.10*st,.10*sin(t*5)*a,-.05*st));fst(m,x,.35,-.05+.5*(1-a),lead=.12,y=y)
        [hand(m,sd,lambda w=w:T_(m,w*.6,.15,.3)().lerp(T_(m,w*1.28,.40+.03*sin(t*11+w),.30)(),ss(.18,.5,t)),(.5,-1,-.4),wr=(w*.3,.9,.4)) for sd,w in(('L',1),('R',-1))];mlook(m,eye=1.1,brow=1.15,browY=-.1,smile=-.7,grit=t>.55,nob=1)
        for i,(J,x_,z_,y_) in enumerate(C_):
            b=ss(.55,1.0,t);use(J,0,0,0,y_)
            if t<.55:laugh(J,t,i*2)
            pose(J,torso=(-.16*b,0,0),head=(-.04,0,0)) if t>=.55 else None;fst(J,x_,z_+.25*b,y_);[hand(J,sd,T_(J,w*.45,.45+.35*b,.62),(.9,-1,-.2)) for sd,w in(('L',1),('R',-1))];mlook(J,eye=1.2,smile=-.2)
        LK((-.30+u*.25,1.95,8.2-u*.9),(-.12,2.36,-.2),41,-.03+.02*u,focus=(.4,2.5,.8),f=2.5)
    return f
# 12 ---- half a loaf
@shot(3.4)
def bread():
    town(stone=0);wd=pbr('hwd','dark_wooden_planks',1.4);tb(4.2,.16,1.0,wd,0,.50,2.0,.04);[tb(.2,.46,.8,wd,q*1.6,.23,2.0,.03) for q in(-1,1)];tree(-2.6,-1.2,1.05,21);tree(3.0,-2.2,1.1,23);n=ren();m=mil();KEY(340,(-2.4,3.4,7.6),(0,2,2));PT=petals(60,9,3.6);cr=pbr('brc','leather_white',.5,0xc98a44,nor=1.5);cm=_rm('brm',0xf6e4bc,.85);H=[]
    for q in(-1,1):G=empty();o=tb(.34,.27,.31,cr,q*.17,0,0,.10,G);o2=tb(.05,.21,.25,cm,q*.015,0,0,.02,G);[tb(.05,.03,.26,cm,q*(.14+k*.12),.135,0,.01,G,ry=.4) for k in range(2)];H.append(G)
    def f(t,u):
        PT.tick(t*.55,0,0,1.6,.8);n['tag'].show(0,.8);m['tag'].show(0,.8);s=ss(.55,.80,t);g=ss(1.05,1.55,t);k=ss(1.65,2.0,t);e=ss(2.25,2.7,t)
        for J,x,yw in((n,-.96,.30),(m,.96,-.34)):
            use(J,x,-.36,1.85,yw)
            for sd,w in(('R',-1),('L',1)):foot(J,sd,(x+w*.26+.55*math.sin(yw),0,2.95),yw*.6)
        pose(n,torso=(.16-.10*k+.02*sin(t*2),.12,0),head=(.24-.18*k+.10*e,.18+.30*bump(.9,2.4,t),.03+.05*sin(t*2)));pose(m,torso=(.10+.08*g,-.10-.12*g,0),head=(.14-.10*g,-.25-.22*g,.05*sin(t*2.6)))
        c=T_(m,0,.42,.72);sp=.11+.10*s
        hand(m,'L',lambda:c()+(m['torso'].matrix_world.to_3x3()@V((sp+.10,0,0))),(1,-.8,-.2));gv=lambda:(c()+(m['torso'].matrix_world.to_3x3()@V((-sp-.10,0,0)))).lerp(V((-.08,-2.98,1.36)),g*(1-k)).lerp(T_(m,-.30,.30,.62)(),k);hand(m,'R',gv,(1,-.8,-.2))
        hand(n,'L',lambda:T_(n,.32,.26,.55)().lerp(V((-.26,-3.02,1.26)),ss(1.15,1.6,t)*(1-k)).lerp(T_(n,.14,.50+.32*e,.66)(),k),(1,-.8,-.2));hand(n,'R',lambda:T_(n,-.32,.24,.52)().lerp(T_(n,-.16,.46+.32*e,.66)(),k),(1,-.8,-.2))
        fc(n,eye=lerp(.85,1.0,g),brow=-.75,browY=.6+.3*g,smile=lerp(-.35,.95,k),lx=.5*g*(1-e),ly=.6-.5*g+.5*e,wet=t>1.9);fc(m,smile=.45+.45*k,brow=-.3,browY=.4,lx=-.5*g,ly=.6*(1-g))
        LK((.30-u*.25,2.15,10.6-u*1.1),(0,2.02,2.0),36,.0,focus=(0,2.2,2.6),f=2.2)
    def tk(t):
        s=ss(.55,.80,t);k=ss(1.62,1.72,t)
        for i,(G,J,sd,q) in enumerate(((H[0],m,'R',-1),(H[1],m,'L',1))):
            if i==0 and k>0:A_,B_=n['armLH'].matrix_world.translation,n['armRH'].matrix_world.translation;p=m['armRH'].matrix_world.translation.lerp((A_*.5+B_*.5) if t>2.0 else A_,k)+V((0,-.06,.10))
            else:p=J['arm'+sd+'H'].matrix_world.translation+m['torso'].matrix_world.to_3x3()@V((-q*(.14-.02*s),-.04,.12))
            G.rotation_mode='XYZ';G.location=p;G.rotation_euler=(.1,0,-.34+(q*.25*s if i else -.35*s+.5*k))
    LATE.append(tk);return f
# 13 ---- the old man who waves
def bohat(b):
    h=hat17();h['on']=1
    def tk(t):
        if h['on']:h.matrix_world=b['head'].matrix_world@Matrix.Translation((0,.02,.93))@Matrix.Scale(1.25,4)
    LATE.append(tk);return h
@shot(2.5)
def bo1():
    town(stone=0);n=ren();n['tag'].k=0;b=folk('bo',['2','0']);bohat(b);KEY(330,(-2.4,3.6,4.6),(.6,2.4,-1));tk,_=walkers((('maid','34',-3.6,-5.0,PI/2,.8,0),('man','62',4.0,-6.5,-PI/2,.7,1)))
    def f(t,u):
        tk(t);n['tag'].show(0,0);w=ss(.2,.55,t);use(b,0,0,0,-.22);pose(b,torso=(.05+.10*bump(1.4,2.2,t),.05*sin(t*2),.05*sin(t*3)*w),head=(.02+.14*bump(1.4,2.2,t),-.05,.10*sin(t*2.6)*w));fst(b,.98,-1.0,-.22);hand(b,'R',lambda:T_(b,-.6,.12,.3)().lerp(T_(b,-1.00+.16*sin(t*10),2.05,.25)(),w),(1,-.3,-.2));hand(b,'L',T_(b,.34,.42,.60),(.8,-1,-.2));mlook(b,smile=1.1,eye=.95 if (t%1.7)>.15 else .1,brow=-.45,browY=.5,lx=-.3);x=t>1.5 and sin(t*47)>.2;b['tag'].show(0,(.35 if x else 1))
        use(n,0,0,0,PI-.35);pose(n,torso=(.04,0,0),head=(.02,-.10,0));fst(n,-1.22,1.7,PI-.42);hand(n,'L',T_(n,.6,.06,.22),(.8,-1,-.2));hand(n,'R',T_(n,-.6,.08,.2),(.8,-1,-.2));mlook(n)
        LK((-.10+u*.25,2.75,8.0-u*.6),(.12,2.60,-1),38,-.02,focus=(.7,2.5,-.8),f=2.0)
    return f
# 14 ---- and is gone
@shot(3.0)
def bo2():
    town(stone=0);bpy.context.scene.cycles.transparent_max_bounces=40;b=folk('bo',['2','0']);h=bohat(b);D_=dissolver(b);Q=blocky.Cubes(150,.75,3.4,(0xffd890,0xffffff,0xffb060),5,.055,7);KEY(300,(-1.8,3.6,3.4),(.7,2.4,-1));gl=rl((.72,1.2,.9),(.72,1.6,-1),0,(1,.72,.35),.8);tk,_=walkers((('girl','29',-3.0,-6.2,-PI/2,.5,0),('man','62',3.0,-6.6,PI/2,.7,1)))
    def f(t,u):
        tk(t);a=ss(.15,.5,t);z=ss(1.05,2.35,t);b['tag'].show(0 if t<.62 and not(.35<t<.45) else 1,(1+.35*bump(.62,.9,t))*(1-ss(1.7,2.0,t)) if not(.45<t<.55) else .3)
        use(b,0,0,0,-.10);pose(b,torso=(.04+.10*a-.12*z,0,.02*sin(t*3)),head=(.05+.34*a-.50*ss(1.3,1.8,t),.15*bump(.4,1.2,t),.04));fst(b,.72,-1.0,-.10);[hand(b,sd,lambda w=w:T_(b,w*.6,.12,.3)().lerp(T_(b,w*.40,.55+.10*z+.02*sin(t*22),.70)(),a),(.8,-1,-.2),wr=(w*.1,.5,1)) for sd,w in(('L',1),('R',-1))];mlook(b,eye=1.15,brow=-.9,browY=1.0,smile=-.3+.9*ss(1.35,1.75,t),ly=.9*a-1.0*ss(1.3,1.7,t),lx=-.2,nob=1)
        H_=lerp(-.7,3.3,z) if t>1.05 else -9;D_(H_-.28);gl.data.energy=70*bump(.9,2.8,t);Q.tick(t*1.0,.72,(-.2+H_*.35) if 1.1<t<2.95 else -40,-1.0,1.5)
        h['on']=int(t<2.18);
        def drop():
            if t<2.18:return
            q=t-2.18;m0=b['head'].matrix_world@Matrix.Translation((0,.02,.93));p=m0.translation;h.matrix_world=Matrix.Translation((p.x+.10*q,p.y,p.z-5.2*q*q))@m0.to_quaternion().to_matrix().to_4x4()@Matrix.Rotation(.5*q,4,'X')@Matrix.Rotation(-.7*q,4,'Y')@Matrix.Scale(1.25*m0.to_scale()[0],4)
        DR[0]=drop
        hide(b['root'],z>.985)
        LK((.05+u*.35,2.35,5.6-u*.9),(.60,2.45-.25*ss(.75,1,u),-1),40,.02*u,focus=(.7,2.5,-.8),f=2.2)
    DR=[None];LATE.append(lambda t:DR[0] and DR[0]());return f
# 15 ---- the hat
def kneel(J,x,z,yaw,k):
    pos(J['root'],x,-.03-.50*k,z);rot(J['root'],0,yaw,0);s,c=math.sin(yaw),math.cos(yaw)
    foot(J,'R',(x-.28*c+.42*s*k,0,z+.28*s+.42*c*k),yaw);foot(J,'L',(x+.28*c-.42*s*k,.10*k,z-.28*s-.42*c*k),yaw,1.0*k)
@shot(3.0)
def hat():
    town(stone=0);n=ren();m=mil();h=hat17();KEY(330,(-2.6,3.2,4.4),(0,1.6,-.6));tk,_=walkers((('maid','34',-3.8,-6.0,PI/2,.8,0),('man','62',4.2,-7.0,-PI/2,.8,1)));Q=blocky.Cubes(26,.8,2.6,(0xffd890,0xffffff),5,.04,6)
    def f(t,u):
        tk(t);n['tag'].show(0,1 if t<.9 else 0);Q.tick(t*.8,.1,.1 if t<2.0 else .1+3*(t-2.0),.35,1.0);d=3.0*ss(.05,1.05,t)*1.0;k=ss(.95,1.30,t);r=ss(1.35,1.62,t);up=ss(1.75,2.3,t);use(n,0,0,0,0);pose(n,torso=(.30*k+.30*r-.42*up,0,0),head=(.12+.12*k-.05*up,0,.04*sin(t*3)))
        if t<1.0:walk(n,.06,-3.35,0,d,L=.72,arms=.7)
        else:kneel(n,.06,-.35,0,k)
        HP=lambda:V((.08,-.42,.10)).lerp(T_(n,0,.52,.80)(),up);[hand(n,sd,lambda w=w:T_(n,w*.6,.1,.3)().lerp(HP()+V((w*.60,.05,.06)),r),(1,-.5,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.25,brow=-.95,browY=1.2-.3*up,smile=-.5,mouth=.35*(1-up)+.1,ly=.9,nob=1)
        use(m,0,0,0,-.1);pose(m,torso=(.02,-.05,.03),head=(.02,-.15,.22*ss(1.6,2.0,t)));fst(m,1.98,-3.25,-.38);hand(m,'R',T_(m,-.3,.42,.6),(1,-.8,-.2));hand(m,'L',lambda:T_(m,.6,.1,.3)().lerp(m['head'].matrix_world@V((.40,-.52,.12)),ss(1.5,1.9,t)),(1,-.8,-.2));mlook(m,smile=.05,browY=.9,brow=-.2,lx=-.5);m['tag'].show(0,1)
        b=abs(math.cos(min(t,.62)/.62*2.5*PI))*math.exp(-t*4.5)*.75 if t<.62 else 0
        def ride():p=HP();h.matrix_world=Matrix.Translation(V((.08+.05*sin(t*9)*math.exp(-t*4),-.42,.02+b)).lerp(p+V((0,.0,-.10)),max(r*.02,up)))@Matrix.Rotation(.35*sin(t*13)*math.exp(-t*3.6)+.25*up,4,'X')@Matrix.Rotation(.3*sin(t*11+1)*math.exp(-t*3.6),4,'Y')@Matrix.Scale(.91,4)
        RD_[0]=ride
        LK((-.75+u*.45,.62+.95*ss(.35,.8,u),5.0-u*.5),(.10,1.05+.42*ss(.35,.8,u),-.6),43,.03-u*.03,focus=lerp3((.08,.2,.4),(.05,1.8,-.1),ss(.7,1.2,t)),f=2.0)
    RD_=[None];LATE.append(lambda t:RD_[0] and RD_[0]());return f
# 16 ---- nobody else remembers
@shot(2.7)
def alls():
    S=town(gar=(-9.5,));S['glow'](.03,(.5,.12,1),0);n=ren();m=mil();h=hat17();tk,_=walkers((('rich','88',-3.4,-2.45,PI/2,1.5,0),('girl','29',3.6,-.6,-PI/2,1.4,1),('smith','56',-3.9,4.4,PI/2,2.9,0),('man','62',3.6,-3.4,-PI/2-.2,.35,3)));KEY(320,(-2.6,3.6,7.4),(0,2.4,1.4))
    def f(t,u):
        tk(t);n['tag'].show(0,1);m['tag'].show(0,1);q=ss(.35,.8,t);r=ss(1.3,1.75,t);use(n,0,0,0,.05);pose(n,torso=(.02,.35*q-.70*r,0),head=(-.02,.55*q-1.15*r,.04));fst(n,-.72,1.6,.05);[hand(n,sd,lambda w=w:T_(n,w*.56,.42,.74)(),(1,-.7,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.22,brow=-.9,browY=1.1,smile=-.45,lx=.8*q-1.6*r,mouth=.3*bump(.5,1.4,t),nob=1);h.parent=n['torso'];h.location=(0,-.80,.30);h.rotation_mode='XYZ';h.rotation_euler=(.35,0,0);h.scale=(.91,)*3
        s=ss(.9,1.3,t);use(m,0,0,0,-.45);pose(m,torso=(.02,0,.04*s),head=(.02,-.05,.20*s));fst(m,1.12,1.2,-.45);[hand(m,sd,lambda w=w:T_(m,w*.6,.12,.3)().lerp(T_(m,w*.95,.62,.45)(),s*(1-ss(2.1,2.5,t)*.6)),(1,-.6,-.3)) for sd,w in(('L',1),('R',-1))];mlook(m,smile=.15,browY=1.0,brow=-.35,eye=1.1,lx=-.5)
        LK((.9-u*1.6,2.0,10.4-u*.9),(.12,2.46,1.4),40,.02*sin(u*3),focus=(-.6,2.5,1.9),f=2.0)
    return f
# 17 ---- the stone remembers
@shot(2.6)
def crack():
    S=town();S['dk']=1;fz=S['pad'][2]+.075;P=_rm('pal',0x7a30ff,.4,emit=0);pe=P.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];tb(.36,.36,.02,P,-.04,2.04,fz-.012,.05,rx=-.09);R=random.Random(5);CR=[];cm=_rm('crk',0xa040ff,.4,emit=2.4);dk=_rm('crd',0x05030a,.9)
    for i in range(11):
        a=i*2*PI/11+R.uniform(-.2,.2);p=[-.04+.17*math.cos(a),2.04+.17*math.sin(a)];L_=R.randint(6,10);seg=[]
        for k in range(L_):
            st=R.uniform(.09,.22);a2=a+R.uniform(-.75,.75);q=[p[0]+st*math.cos(a2),p[1]+st*math.sin(a2)];w=.030*(1-k/L_)+.006
            def zz(x,y):return fz+.012 if abs(x)<.35 and abs(y-2.02)<.40 else (fz+.035 if abs(x)<.45 and abs(y-2.02)<.50 else SZ+(.92+(y-.95)*.0655)*math.cos(PI/6)*1.0+.012)
            c=[(p[0]+q[0])/2,(p[1]+q[1])/2];o=tb(st*1.12,w,.012,cm,c[0],c[1],zz(*c),0,rz=a2);seg.append(o)
            if k in(2,4):
                a3=a2+R.choice((-1,1))*.9;s3=R.uniform(.08,.20);o=tb(s3,w*.55,.012,cm,q[0]+s3*.45*math.cos(a3),q[1]+s3*.45*math.sin(a3),zz(q[0],q[1]),0,rz=a3);seg.append(o)
            p=q
        CR.append((seg,R.uniform(0,.35)))
    ey_=[prism(3,.15,.15,0,.02,_rm('eyk',0x9040ff,.4,emit=0),0,0) for q in(-1,1)];[(setattr(o,'location',(q*.24,-(SZ+.94),3.10)),setattr(o,'rotation_euler',(PI/2,-q*.26,0)),setattr(o,'scale',(1.0,.24,1))) for o,q in zip(ey_,(-1,1))];ey=ey_;ee=bpy.data.materials['eyk'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];Q=blocky.Cubes(50,1.3,3.5,(0xa050ff,0x4a3a5a),5,.04,4);l=rl((0,2.4,SZ+3.0),(0,2.3,SZ),0,(.6,.25,1),1);l.visible_glossy=False;key=KEY(150,(-3,3.6,1),(0,2.4,SZ));key.visible_glossy=False
    def f(t,u):
        dim(.35);sun(.42);q=ss(.35,.8,t);g=ss(.75,1.8,t);S['glow'](.03+.16*g*(.8+.2*sin(t*23)),(.45,.10,1),.1);pe.default_value=.8*q*(.8+.2*sin(t*17));l.data.energy=22*g+14*q;ee.default_value=1.7*ss(1.75,2.0,t)*(.0 if 2.12<t<2.17 else 1);Q.tick(t,0,.8 if g>.05 else -30,SZ+.6,.8)
        for i in ey:hide(i,t<1.75)
        for sg,d in CR:[hide(o,t<.70+d+j*.085) for j,o in enumerate(sg)]
        LK((.75-u*.6,2.25,.45-u*.75),(0,2.35+.25*ss(.5,.9,u),SZ+.9),38,.05-.05*u,focus=(0,2.2,fz),f=2.2)
    return f
# 18 ---- somebody remembers
@shot(3.1)
def rest():
    field(4200);castle9();n=ren();m=mil();n['tag'].k=0;m['tag'].k=0;h=hat17();wd=pbr('hwd','dark_wooden_planks',1.4);px,pz=-.15,.95;tb(.30,1.62,.30,wd,px,.81,pz,.03,ry=.2);tb(1.5,.20,.14,wd,px,1.15,pz+.2,.03,rz=.05);[tb(.24,1.2,.24,wd,px+q,.6,pz-.3*abs(q),.03,ry=q) for q in(-1.9,1.9)];[tb(1.9,.16,.12,wd,px+q*.95,y,pz-.28,.02,rz=.03*q) for q in(-1,1) for y in(.5,.92)];rl((-3,3.6,5.5),(0,2.2,.8),250,(1,.86,.66),1.8);rl((3,3,-2.5),(0,2.4,0),300,(.7,.85,1),1);PT=blocky.Cubes(36,2.6,3,(0xfff0c0,0xffffff),3,.024,1)
    def f(t,u):
        PT.tick(t*.4,0,.6,0,.6);n['tag'].show(0,0);m['tag'].show(0,0);q=ss(.25,.95,t);r=ss(1.1,1.4,t);b=ss(1.5,2.0,t);use(n,0,0,0,.65);pose(n,torso=(.08+.12*q-.10*r+.16*b,.05,0),head=(.16+.12*b,.10,.03));fst(n,-1.35,.15,.72)
        top=V((px,-pz,1.62));HP=lambda:T_(n,0,.50,.80)().lerp(top+V((0,0,.02)),q);h.parent=None;[hand(n,sd,lambda w=w:(HP()+V((.40,.12,-.10) if w>0 else (-.26,-.34,-.16))).lerp(T_(n,w*.30,.30,.62)(),r),(1,-.7,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1-.45*b*(t<2.7),brow=-.8,browY=.5,smile=-.1+.25*b,ly=.7,lx=.3,nob=0)
        LATEH[0]=lambda:Matrix.Translation(HP())@Matrix.Rotation(.12*(1-q),4,'X')@Matrix.Scale(.91,4)
        use(m,0,0,0,-.55);pose(m,torso=(.03+.12*ss(1.8,2.3,t),0,0),head=(.10+.14*ss(1.8,2.3,t),-.10,.06*sin(t*2)));fst(m,1.45,.35,-.62);hand(m,'R',T_(m,-.16,.36,.60),(1,-.8,-.2));hand(m,'L',T_(m,.16,.32,.63),(1,-.8,-.2));mlook(m,smile=.1,brow=-.5,browY=.6,lx=-.4,ly=.5)
        LK((.55-u*.7,1.95,9.2-u*.9),(.03,2.10,.5),40,.02-u*.02,focus=(-.3,1.9,.9),f=2.4)
    LATEH=[None];LATE.append(lambda t:LATEH[0] and setattr(h,'matrix_world',LATEH[0]()));return f
# ================= V18: the call on one screen, and an ending that stays in the town
import shots as _S
def _border(y0,y1):
    r=bpy.context.scene.render;r.use_border=True;r.use_crop_to_border=True;r.border_min_x=0;r.border_max_x=1;r.border_min_y=1-y1/1920;r.border_max_y=1-y0/1920
def _lisn(t0,sad):
    n,K_,ph=_S.shop15();_S.carry(ph,n,'R',HEAD(n,.0,.5,.6));_border(560,1520)
    def f(t,u):
        w=t+t0;g=ss(2.0,2.5,t)*sad;_S.sitdown(n,.22-.1*sad);nod=bump(1.2,1.7,t)+bump(1.75,2.2,t)
        pose(n,torso=(.03+.10*g,0,.04*sin(w*2)),head=(.02+.10*nod+.20*g,-.10+.06*sin(w*1.3),.08*sin(w*1.9)*(1-g)))
        for s,z in(('R',-1),('L',1)):foot(n,s,(z*.27+.04,.32,.18),z*.12+.1,-.18*abs(sin(w*3))*(z>0)*(1-g))
        hand(n,'R',(-.46,2.02+.03*sin(w*3),.60),(.9,-.8,0),wr=(.1,1,.3));hand(n,'L',_S.T(n,.24-.1*g,.40+.04*sin(w*2),.60),(1,-.5,-.6),wr=lambda:V((-.8,-.3,0)))
        fc(n,None,smile=1.1-1.0*g,brow=-.35-.5*g,browY=.4,eye=1.05-.15*g,lx=-.35+.2*g,ly=.1+.5*g,nob=0);LK((2.2-u*.35,1.75+u*.08,5.2-u*.3),(.02,2.15,-.3),38,-.03,focus=(.05,2.55,.1),f=1.4)
    return f
@shot(2.42)
def lisn1():return _lisn(0,0)
@shot(3.42)
def lisn2():return _lisn(4,1)
@shot(3.25)
def lism():
    f0=_S.mom1();_border(330,1290)
    def f(t,u):
        f0(t+2.42,.6+u*.35)
    return f
@shot(3.8)
def why():
    S=town(gar=(-9.5,));S['dk']=1;S['glow'](.03,(.5,.12,1),0);n=ren();m=mil();h=hat17();KEY(300,(-2.4,3.4,7.4),(0,2.4,1.6));tl=rl((0,3.9,2.6),(0,2.8,1.6),0,(.62,.42,1),.7);PT=petals(30,9,3.4)
    def f(t,u):
        PT.tick(t,0,.6,1.0,.5);q=ss(.1,.5,t);r=ss(1.55,2.05,t);k=1+.10*r*abs(sin(t*9))*(t<2.7);n['tag'].show(0,k);m['tag'].show(0,1);tl.data.energy=26*r
        use(n,0,0,0,.10);pose(n,torso=(.10-.16*r,.05,0),head=(.34*q-.62*r,-.05+.10*r,.05*sin(t*1.6)));fst(n,-.42,1.7,.10);[hand(n,sd,lambda w=w:T_(n,w*.56,.40+.10*r,.74)(),(1,-.7,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=.86+.42*r,brow=-.9,browY=.5+.8*r,smile=-.45,lx=.05,ly=.8-1.7*r,mouth=.30*bump(1.9,3.0,t),nob=1 if t>1.4 else 0)
        h.parent=n['torso'];h.location=(0,-.80,.34+.10*r);h.rotation_mode='XYZ';h.rotation_euler=(.35-.2*r,0,0);h.scale=(.91,)*3
        use(m,0,0,0,-.40);pose(m,torso=(.02,0,.03*sin(t*1.5)),head=(.04-.06*r,-.20-.15*r,.06*sin(t*1.4)));fst(m,1.30,.7,-.40);[hand(m,sd,T_(m,w*.6,.14,.32),(1,-.6,-.3)) for sd,w in(('L',1),('R',-1))];mlook(m,smile=.0,browY=.8,brow=-.5,eye=1.05,lx=-.6,ly=-.5*r)
        LK((.55-u*.5,2.05-.25*r,8.2-u*1.0),(.05,2.55+.42*r,1.4),38,.02-.03*u,focus=(-.4,2.6,1.9),f=1.8)
    return f

def cracks():
    S=town(gar=(-9.5,));S['dk']=1;fz=S['pad'][2]+.075;P=_rm('pal',0x7a30ff,.4,emit=0);pe=P.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];tb(.36,.36,.02,P,-.04,2.04,fz-.012,.05,rx=-.09);R=random.Random(5);CR=[];cm=_rm('crk',0xa040ff,.4,emit=2.4);dk=_rm('crd',0x05030a,.9)
    for i in range(11):
        a=i*2*PI/11+R.uniform(-.2,.2);p=[-.04+.17*math.cos(a),2.04+.17*math.sin(a)];L_=R.randint(6,10);seg=[]
        for k in range(L_):
            st=R.uniform(.09,.22);a2=a+R.uniform(-.75,.75);q=[p[0]+st*math.cos(a2),p[1]+st*math.sin(a2)];w=.030*(1-k/L_)+.006
            def zz(x,y):return fz+.012 if abs(x)<.35 and abs(y-2.02)<.40 else (fz+.035 if abs(x)<.45 and abs(y-2.02)<.50 else SZ+(.92+(y-.95)*.0655)*math.cos(PI/6)*1.0+.012)
            c=[(p[0]+q[0])/2,(p[1]+q[1])/2];o=tb(st*1.12,w,.012,cm,c[0],c[1],zz(*c),0,rz=a2);seg.append(o)
            if k in(2,4):
                a3=a2+R.choice((-1,1))*.9;s3=R.uniform(.08,.20);o=tb(s3,w*.55,.012,cm,q[0]+s3*.45*math.cos(a3),q[1]+s3*.45*math.sin(a3),zz(q[0],q[1]),0,rz=a3);seg.append(o)
            p=q
        CR.append((seg,R.uniform(0,.35)))
    ey_=[prism(3,.15,.15,0,.02,_rm('eyk',0x9040ff,.4,emit=0),0,0) for q in(-1,1)];[(setattr(o,'location',(q*.24,-(SZ+.94),3.10)),setattr(o,'rotation_euler',(PI/2,-q*.26,0)),setattr(o,'scale',(1.0,.24,1))) for o,q in zip(ey_,(-1,1))];ey=ey_;ee=bpy.data.materials['eyk'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    return S,pe,CR,ey_,ee

@shot(3.8)
def eye2():
    """the closing hook, in the town square: the cracked stone, and the hood steps out in front of it"""
    S,pe,CR,ey_,ee=cracks();n=ren();m=mil();h=hat17();K9=_S.killer9();dz=2.4
    rim=rl((2.8,5.2,-8.5+dz),(0,2.4,-5+dz),0,(.62,.30,1),1.2);fr_=rl((-1.6,2.6,-1.6+dz),(.05,2.5,-5+dz),0,(.70,.55,1),.7);red=rl((-.5,2.0,-3.3+dz),(-.4,2.2,-4.6+dz),0,(1,.12,.08),.3);rl((-2.6,3.4,5.0+dz),(0,2.3,dz),150,(1,.86,.72),1.6);rl((2.6,3.2,4.6+dz),(.8,2.2,dz),80,(.75,.85,1),1.2);C=blocky.Cubes(70,1.7,3.0,(0xa050ff,0x6a30ff,0xe0b0ff),5,.04,5);pe.default_value=.8;ee.default_value=1.7;rim.visible_glossy=False;fr_.visible_glossy=False
    def f(t,u):
        d=ss(.75,1.45,t);sun(1-.55*d);dim(.6+.4*d);S['glow'](.18*(.8+.2*sin(t*23)),(.45,.10,1),.1);n['tag'].show(0,1);m['tag'].show(0,1);a=ss(1.0,1.5,t);rim.data.energy=1500*a;fr_.data.energy=130*a;red.data.energy=45*a*(.7+.3*sin(t*11))
        r=ss(1.55,1.95,t);use(n,0,0,0,.62);pose(n,torso=(.02-.08*r,.10*r,.02*sin(t*2)),head=(.03-.05*r,-.05+.10*sin(t*1.7)*(1-r)+.55*r,.05*sin(t*2)));fst(n,-1.06,1.0+dz,.62);[hand(n,sd,lambda w=w:T_(n,w*.54,.34+.06*r,.74)(),(1,-.7,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.0+.36*r,brow=-.5-.4*r,browY=.3+.9*r,smile=.10-.8*r,lx=.5-1.2*r,nob=1 if t>1.4 else 0)
        h.parent=n['torso'];h.location=(0,-.80,.28);h.rotation_mode='XYZ';h.rotation_euler=(.35,0,0);h.scale=(.91,)*3
        b=1-ss(.9,1.4,t);use(m,0,0,0,-.60);pose(m,torso=(.04,0,.05*sin(t*2.4)*b),head=(.02+.05*sin(t*5)*b,-.05,.07*sin(t*2.6)*b));fst(m,1.14,.8+dz,-.60);hand(m,'L',T_(m,.52,.42+.12*sin(t*5)*b,.74),(.6,-1,-.2));hand(m,'R',T_(m,-.30,.40,.60),(.6,-1,-.2));mlook(m,smile=.5-.6*(1-b),brow=-.3-.5*(1-b),browY=.5,lx=-.3,nob=0)
        w=ss(.95,2.5,t);g_=ss(1.55,2.15,t);pos(K9['root'],.04,.02+.04*abs(sin(t*4))*(t<2.3)-4.2*(1-ss(.78,1.22,t)),-3.0+2.1*w);rot(K9['root'],0,0,.03*sin(t*4));rot(K9['armR'],-1.15*g_-.05,0,.12*g_);rot(K9['elR'],-.3-1.0*g_,0,0);rot(K9['armL'],.1*sin(t*4),0,.12);rot(K9['elL'],-.3,0,0);rot(K9['head'],.14+.10*A_('ฆาตกร'),.0,.06*g_+.03*sin(t*1.6));C.tick(t*1.2,.05,.2 if a>.1 else -40,-1.6,1)
        v=ss(1.25,1.7,t);LK((.10-.10*u,2.05,8.9+dz-u*.9),(.05,2.42+.05*u,-1+dz),38,.02-u*.04,focus=lerp3((-1.0,2.6,1.4+dz),(.05,2.6,-.9),v),f=2.2)
    return f
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True);w,s,th=map(int,sys.argv[2].split(','))
    for a in sys.argv[3:]:
        i,q=a.split(':');fr=[round(float(x)*30) for x in q.split(',')]
        try:render(i,fr,o+'/%s_%03d.exr',w,s,th,skip='SKIP' in os.environ)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-900:],flush=True)
