"""EP.2, the shots between the key shots: scenes 1 to 3."""
from shots2 import *
import shots2 as S2
from sets9 import _rm
def arms(J,t=0,a=.58,y=.14,z=.28,wob=.0):
    [hand(J,sd,(lambda s=s:T_(J,s*a,y+wob*sin(t*2+s),z)()),(.8,-1,-.2)) for sd,s in(('L',1),('R',-1))]
def purple(*ns):
    for m in bpy.data.materials:
        if m.name.endswith('_dz') and m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='EMISSION':n.inputs[0].default_value=(.55,.12,1,1);n.inputs[1].default_value=6
# 0 ---- the hook: he turns, and it is right behind him
@shot(2.7)
def turn():
    S,pe,CR,ey_,ee=cracks();n=ren();m=mil();h=hat17();K9=SM.killer9();sun(.45);dim(.9);pe.default_value=.8;ee.default_value=1.7;P=slip(s=.9);KEY(210,(2.6,3.4,9.4),(.2,2.4,3));rim=rl((-3.6,5.0,-3.4),(-.3,2.6,.2),950,(.62,.30,1),1.2);fr=rl((-1.0,3.0,4.2),(-.4,2.7,.2),34,(.70,.55,1),.9);[setattr(l,'visible_glossy',False) for l in(rim,fr)];C=blocky.Cubes(70,1.9,3.6,(0xa050ff,0x6a30ff,0xe0b0ff),5,.045,5)
    def f(t,u):
        S['glow'](.18*(.8+.2*sin(t*23)),(.45,.10,1),.1);n['tag'].show(0,1);m['tag'].show(0,1);q=ss(.12,.48,t);C.tick(t*1.2,-.5,.2,-.4,1);w=ss(0,2.6,t);sk=ss(1.05,1.25,t)*(1-ss(1.9,2.2,t));ln=ss(1.35,2.35,t)
        use(n,0,0,0,-.30+.55*q);pose(n,torso=(.06+.05*q,-.10+.16*q,0),head=(-.04+.05*sk,-.75*(1-q)+.20*q+.13*math.sin((t-1.1)*12)*sk,.05*sin(t*2)-.05*q));fst(n,-1.00,2.75,-.30+.55*q);hand(n,'L',lambda:T_(n,.56,.30,.50)().lerp(V((.20,-3.45,1.55)),q),(.5,-1,-.1));hand(n,'R',lambda:T_(n,-.56,.24,.40)().lerp(T_(n,-.72,.62,.42)(),q),(.6,-1,-.2));mlook(n,eye=1.30,brow=-.85,browY=1.15,smile=-.45,lx=-.6+1.3*q-.75*ln,mouth=mo(1,t,.36),nob=1)
        h.parent=n['torso'];h.location=(-.42,-.52,-.12);h.rotation_mode='XYZ';h.rotation_euler=(.6,.2,0);h.scale=(.8,)*3
        b=ss(.3,.55,t);use(m,0,0,0,-.42);pose(m,torso=(-.05*b+.02*sin(t*2.6),.10*b,-.07*b),head=(-.04*b+.02*sin(t*2.3),-.22-.10*b+.12*ss(1.5,2.0,t),.10*b+.05*sin(t*1.8)));fst(m,1.32,2.35,-.42);arms(m,t);mlook(m,smile=.35-.3*b,eye=1+.15*b,browY=.4+.4*b,lx=-.4)
        pos(K9['root'],.12+.10*ln,.02+.03*sin(t*1.7),-1.5+1.75*w);rot(K9['root'],.04*w+.16*ln,0,.03*sin(t*1.5)-.05*ln);rot(K9['armR'],-.10,0,.05);rot(K9['elR'],-.3,0,0);rot(K9['armL'],-.45*w,0,-.10);rot(K9['elL'],-.5*w-.2,0,0);rot(K9['head'],.20,.18*ln,.06*sin(t*1.1)+.24*ln)
        LK((.30-u*.30,2.35,10.5-u*.7),(.02,2.52,1.2),44,-.03+.03*u,focus=lerp3((-.6,2.6,3.5),(-.1,2.9,.4),ss(1.5,2.1,t)),f=2.4)
    LATE.append(lambda t:lie(P,Matrix.Translation(K9['armLH'].matrix_world.translation+V((0,-.08,.06)))@Matrix.Rotation(.1,4,'X')));return f
# 1c ---- it comes apart; the stone goes black
@shot(2.1)
def vanish():
    S,pe,CR,ey_,ee=cracks();n=ren();m=mil();h=hat17();K9=SM.killer9();sun(.45);dim(.9);dz=dissolver(K9);purple();KEY(260,(-2.4,3.6,-1.2),(0,2.4,3));rim=rl((2.8,4.6,-2.8),(0,2.6,.6),800,(.62,.30,1),1.2);rl((1.6,2.6,4.6),(0,2.6,.6),130,(.75,.62,1),1).visible_glossy=False;rim.visible_glossy=False;bpy.context.scene.cycles.transparent_max_bounces=40;C=blocky.Cubes(150,1.0,3.4,(0xa050ff,0x5a28d0,0x1c1030,0xe0b0ff),7,.075,9);P=slip(s=.9);KA=[]
    def al(o):
        KA.append(o)
        for c in o.children:al(c)
    al(K9['root'])
    def f(t,u):
        k=ss(.25,1.55,t);dz(-.6+5.4*k);[hide(o,k>.97) for o in KA];fd=1-ss(1.40,2.05,t);S['glow'](.18*fd,(.45,.10,1),.1);pe.default_value=.8*fd;ee.default_value=1.7*fd;rim.data.energy=800*(1-.7*k);n['tag'].show(0,1);m['tag'].show(0,1)
        pos(K9['root'],.02,.02,.35);rot(K9['root'],0,.05,0);rot(K9['armR'],-.06,0,.06);rot(K9['armL'],-.06,0,-.06);rot(K9['elR'],-.2,0,0);rot(K9['elL'],-.2,0,0);rot(K9['head'],.12,.1,.10*k);C.tick(t*2.2,.02,.2+2.2*k if .15<t<1.8 else -40,.35,.9)
        use(n,0,0,0,PI-.62);pose(n,torso=(-.10*k+.02*sin(t*5),.06*k,0),head=(-.10-.16*k,.18+.10*sin(t*1.9),.03+.05*sin(t*2.7)));fst(n,-1.34,1.9,PI-.62);hand(n,'L',T_(n,.62,.36,.40),(.8,-1,-.2));hand(n,'R',T_(n,-.36,.52,.72),(.8,-1,-.2));mlook(n,eye=1.3,brow=-.8,browY=1.1,smile=-.4,nob=1);h.parent=n['torso'];h.location=(-.12,-.84,.24);h.rotation_mode='XYZ';h.rotation_euler=(.35,0,0);h.scale=(.86,)*3
        use(m,0,0,0,PI/2+.45);pose(m,head=(.02,-.55+.25*sin(t*2.2),.10));fst(m,1.46,1.95,-PI/2-.35);arms(m,t);mlook(m,eye=1.1,browY=.8,smile=.1,lx=-.5)
        LK((.25-u*.25,2.75,9.8-u*.5),(.04,2.42,.6),44,.02-.04*u,focus=(0,2.6,.8),f=3.0)
    LATE.append(lambda t:lie(P,h.matrix_world@Matrix.Translation((.16,-.44,.28))@Matrix.Rotation(-.2,4,'X')));return f
# 2a ---- the depot at dusk
@shot(3.2)
def dep0():
    depot();n=ren();m=mil();h=hat17();B=[bowl(s*.50,1.045,z) for z in(.45,-1.75,-2.75) for s in(-1,1)];bw=bowl(0,0,0);fe,L=seated((('man','62',-1.42,-1.25,PI/2),('smith','56',1.42,-3.00,-PI/2),('girl','29',-1.42,-3.12,PI/2),('maid','34',1.42,-1.10,-PI/2)));KEY(620,(-2.4,4.4,8.4),(0,1.8,1));tb(.60,.34,.60,_rm('pot',0x2c2a30,.35,metal=.6),0,1.21,-1.05,.10);PT=blocky.Cubes(34,3.4,5,(0xf7a8c4,0xfbd6e2),4,.05,.4)
    def f(t,u):
        fe(t);PT.tick(t*.5,0,.2,2.5,1);n['tag'].show(0,1);m['tag'].show(0,1);d=1.15*t;use(m,0,0,0,-PI/2+.72);pose(m,torso=(.02,0,0),head=(.04,-.05+.10*sin(t*2),.07*sin(t*4)));walk(m,2.35,2.55,-PI/2+.72,d*.42,L=.46,arms=0);[hand(m,sd,T_(m,s*.28,.52,.74),(1,-.7,-.3)) for sd,s in(('L',1),('R',-1))];mlook(m,smile=1.15,browY=.4,mouth=.12+.1*abs(sin(t*4)),lx=-.5)
        use(n,0,0,0,.40);pose(n,torso=(.04,0,0),head=(.10,.18*sin(t*1.2),.03));walk(n,-1.42,2.75,.40,d*.16,L=.42,arms=0);[hand(n,sd,T_(n,s*.48,.34,.74),(1,-.7,-.4)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.05,brow=-.45,browY=.6,smile=.0,lx=.4*sin(t*1.2));h.parent=n['torso'];h.location=(0,-.80,.26);h.rotation_mode='XYZ';h.rotation_euler=(.35,0,0);h.scale=(.88,)*3
        LK((.40-u*.5,3.45-u*.35,13.4-u*1.1),(.04,2.42,.0),49,-.02+u*.02,focus=(0,2.2,1.6),f=4.0)
    LATE.append(lambda t:lie(bw,Matrix.Translation(m['armRH'].matrix_world.translation*.5+m['armLH'].matrix_world.translation*.5+V((0,-.04,.02)))));return f
# 2b ---- she blames herself
@shot(3.0)
def wrong():
    depot();n=ren();m=mil();bw=bowl(0,0,0);[bowl(*q) for q in((-.5,1.045,.45),(.5,1.045,-1.75),(-.5,1.045,-1.75))];fe,L=seated((('man','62',-1.42,-1.32,PI/2),('girl','29',-1.42,-3.15,PI/2)));KEY(420,(-2.2,3.8,7.2),(.8,2.2,.4));rl((3.4,3.8,-1.6),(1.2,2.6,.2),170,(1,.62,.36),1).visible_glossy=False
    def f(t,u):
        fe(t);n['tag'].show(0,1);m['tag'].show(0,1);r=ss(.15,.4,t)*(1-ss(1.75,2.05,t));g=ss(2.0,2.4,t);up=ss(2.45,2.85,t);use(m,0,0,0,-.52);pose(m,torso=(.04+.16*g-.10*up,.0,0),head=(.02+.20*g,-.10,.16*r+.03*sin(t*3)));fst(m,1.30,.52,-.52);hand(m,'L',lambda:T_(m,.58,.16,.30)().lerp(m['head'].matrix_world@V((.62+.03*sin(t*22),-.02,.76)),r),(1,-.5,-.1));hand(m,'R',lambda:T_(m,-.40,.30,.60)().lerp(V((.52,.40,1.24)),g).lerp(T_(m,-.16,.50,.74)(),up),(1,-.6,-.2));mlook(m,smile=.85-.4*g,eye=1,browY=.7*r+.2,brow=-.15,lx=-.45+.2*g,ly=.6*g,mouth=mo(5,t))
        use(n,0,0,0,PI/2);pose(n,torso=(.08,-.05,0),head=(.02,-.06,.03*sin(t*2)));sit(n,-1.42,.55,PI/2-.10);[hand(n,sd,T_(n,s*.30,.26,.62),(1,-.6,-.3)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.05,brow=-.6,browY=.7,smile=-.15,lx=.6)
        LK((-.25+u*.35,2.75,8.0-u*.6),(.62,2.32,.2),41,.02-u*.03,focus=(1.2,2.6,.9),f=2.3)
    LATE.append(lambda t:lie(bw,Matrix.Translation(V((.50,-.44,1.045)).lerp(m['armRH'].matrix_world.translation+V((.12,-.04,-.02)),ss(2.38,2.5,t)))));return f
# 3b ---- he knows whose bowl it was
@shot(2.9)
def hatcu():
    depot(tz=-1.7);n=ren();m=mil();h=hat17();KEY(330,(-2.4,3.4,7.0),(-.5,2.4,1.8));rl((2.8,3.4,-.6),(-.4,2.6,1.6),170,(1,.60,.34),1).visible_glossy=False;[bowl(*q) for q in((.5,1.045,-1.3),(-.5,1.045,-2.2),(.5,1.045,-3.0))]
    def f(t,u):
        n['tag'].show(0,1);m['tag'].show(0,1);a=ss(.5,1.1,t);b=ss(1.9,2.4,t);use(n,0,0,0,.20);pose(n,torso=(.08,0,0),head=(.06+.24*a-.20*b,.20*(1-a)-.05*b,.04*sin(t*1.7)));fst(n,-.72,2.15,.20);[hand(n,sd,T_(n,s*.46,.44+.03*a,.78),(1,-.7,-.4)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.0,brow=-.95,browY=.8,smile=-.5,ly=.9*a-.8*b,lx=.5*(1-a),wet=1,nob=0);h.parent=n['torso'];h.location=(0,-.84,.30);h.rotation_mode='XYZ';h.rotation_euler=(.55,0,.05*sin(t*2));h.scale=(.90,)*3
        use(m,0,0,0,PI/2+.5);pose(m,torso=(.12,0,0),head=(.24,.05*sin(t*3),0));fst(m,1.22,.10,PI/2-.95);hand(m,'R',lambda:m['head'].matrix_world@V((-.30,-.58,.20+.05*sin(t*7))),(1,-.8,-.2));hand(m,'L',T_(m,.5,.3,.5),(1,-.6,-.2));mlook(m,eye=.6,brow=-.7,browY=.6,smile=-.2,ly=.6)
        LK((-.10-u*.30,2.42,8.3-u*.8),(-.36,2.42,1.7),36,-.02+.02*u,focus=(-.7,2.5,2.7),f=1.7)
    return f
# 3c ---- are you not afraid it runs out?  two cameras
@shot(5.5)
def fear():
    depot(tz=-1.7,lu=.95);n=ren();m=mil();h=hat17();KEY(400,(-2.6,3.8,7.4),(0,2.4,1.6));rl((3.6,3.6,-.6),(.6,2.8,1.4),180,(1,.62,.36),1).visible_glossy=False;[bowl(*q) for q in((.5,1.045,-1.3),(-.5,1.045,-2.2),(.5,1.045,-3.0))];vl=rl((1.2,4.4,2.6),(1.1,3.0,1.6),0,(.62,.25,1),.6);vl.visible_glossy=False
    def f(t,u):
        c=t>=1.95;bl=(4.72<t<4.84) or (4.98<t<5.08);n['tag'].show(0,1);m['tag'].show(0,0 if bl else 1);vl.data.energy=130*bump(4.65,5.3,t);use(n,0,0,0,.62);s=ss(4.85,5.05,t);pose(n,torso=(.05-.08*s,0,0),head=(.02-.08*s,.10,.05*sin(t*2)));fst(n,-1.06,2.0,.62);[hand(n,sd,T_(n,w*.50,.34,.74),(1,-.7,-.4)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.02+.32*s,brow=-.6-.3*s,browY=.7+.6*s,smile=-.05-.4*s,lx=.6,ly=-.7*s,mouth=mo(7,t),nob=1 if s>0 else 0);h.parent=n['torso'];h.location=(0,-.80,.28);h.rotation_mode='XYZ';h.rotation_euler=(.35,0,0);h.scale=(.86,)*3
        lk=ss(2.0,2.3,t)*(1-ss(2.95,3.3,t));use(m,0,0,0,-.48);pose(m,torso=(.03,0,.03*sin(t*2)),head=(.04-.34*lk,-.12,.05*sin(t*2.3)-.06*ss(3.3,3.8,t)));fst(m,1.06,1.75,-.48);hand(m,'L',lambda:T_(m,.56,.18,.30)().lerp(T_(m,.60,.78+.05*sin(t*6),.46)(),ss(3.2,3.6,t)*(1-ss(4.5,4.9,t))),(1,-.6,-.2));hand(m,'R',T_(m,-.40,.26,.56),(1,-.6,-.2));mlook(m,smile=.45+.4*ss(3.2,3.7,t),eye=1,browY=.5,brow=-.35,ly=-.9*lk,lx=-.45*(1-lk),mouth=mo(8,t),wet=t<2.6)
        v=(t-1.95)/3.55;cam(t,1.95,lambda:LK((.35-t*.10,2.45,10.2-t*.25),(.0,2.66,1.8),44,.02,focus=(-1.0,2.6,2.6),f=2.6),lambda:LK((-.05+v*.35,2.55,8.3-v*.6),(.70,2.86,1.7),39,-.02+.02*v,focus=(1.0,2.7,2.3),f=2.2))
    return f
# 3d ---- the empty seat
@shot(3.2)
def place():
    depot();n=ren();h=hat17();bw=bowl(.42,1.045,.62);[bowl(*q) for q in((.5,1.045,-1.0),(-.5,1.045,-1.6),(.5,1.045,-2.2))];KEY(330,(-1.6,3.6,6.4),(0,1.6,.6));rl((2.6,3.0,-1.0),(0,1.6,.5),170,(1,.60,.32),1).visible_glossy=False
    def f(t,u):
        n['tag'].show(0,1);q=ss(.25,1.05,t);w=ss(1.2,1.6,t);bk=ss(1.75,2.3,t);use(n,0,0,0,PI/2-.45);pose(n,torso=(.10+.26*q*(1-bk)+.05*bk,-.05,0),head=(.22-.02*bk,.10,.06*sin(t*1.6)));sit(n,-1.34,.95,PI/2-.45)
        HP=lambda:T_(n,0,.44,.84)().lerp(V((-.30,-.86,1.10)),q);[hand(n,sd,lambda s=s:HP().lerp(T_(n,s*.34,.24,.62)(),bk)+V((.10*s*(1-bk),.36*s*(1-bk),.05)),(1,-.6,-.3)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=.95,brow=-.95,browY=.75,smile=-.25+.45*ss(2.1,2.7,t),ly=.8,lx=.5,wet=1)
        LK((.70-u*.5,2.6-u*.15,7.0-u*.7),(-.52,1.95,.7),41,.02-.03*u,focus=(-.35,1.6,1.1),f=2.0)
    def tk(t):q=ss(.25,1.05,t);a=n['armLH'].matrix_world.translation*.5+n['armRH'].matrix_world.translation*.5;p=a.lerp(V((-.30,-.86,1.05)),ss(.9,1.05,t));lie(h,Matrix.Translation(p+V((0,0,-.02*(q<1))))@Matrix.Rotation(.35*(1-q),4,'X')@Matrix.Scale(.72,4))
    LATE.append(tk);return f
# 4a ---- the guild hall, next morning
@shot(2.7)
def gui0():
    HN=guild();n=ren();m=mil();C_=crowd((('smith','56',-3.0,2.2,PI/2-.4),('mage','72',-3.25,4.6,PI/2-.3),('arch','38',3.1,2.4,-PI/2-.2),('girl','29',1.7,.1,PI/2-.2),('guard','75',3.45,5.6,-PI/2-.5),('maid','34',-2.7,.2,PI-.3)));whut(C_[1][0]);p=pam();KEY(420,(-2.0,4.6,11.4),(0,2.4,4.6));DS=blocky.Cubes(40,3.5,6,(0xfff0c8,0xbfe4ff),5,.03,.6)
    def f(t,u):
        DS.tick(t*.4,0,1,5,1);rot(HN[0],0,0,1.2);rot(HN[1],0,0,-2.4-u*.1);n['tag'].show(0,1);m['tag'].show(0,1);use(p,0,0,0,.1);pose(p,torso=(.08,0,0),head=(.22,.05,0));fst(p,.2,-3.62,.1);arms(p);mlook(p,eye=.6,smile=-.2,ly=.7);d=.95*t
        use(m,0,0,0,.30);pose(m,torso=(-.04,.05*sin(t*3),0),head=(-.06,-.18+.15*sin(t*2),.10*sin(t*4)));walk(m,1.12,5.6,.10,-d,L=.40,arms=0);[hand(m,sd,lambda s=s:T_(m,s*.95,1.05+.08*sin(t*5+s),.42)(),(1,-.5,-.2)) for sd,s in(('L',1),('R',-1))];mlook(m,smile=1.25,eye=1.05,browY=.6,mouth=.2+.15*abs(sin(t*6)))
        use(n,0,0,0,PI-.15);pose(n,torso=(-.02,0,0),head=(-.20,.45*sin(t*1.3),.04));walk(n,-1.12,6.3,PI-.05,d,L=.46,arms=.35);mlook(n,eye=1.2,browY=.9,smile=.4)
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);pose(J,torso=(.04,.05*sin(t+i),0),head=(.03,.14*sin(t*1.4+i*2),.05*sin(t*2+i)));fst(J,x,z,y);hand(J,'R',lambda J=J,i=i:T_(J,-.42,.55+.14*sin(t*4+i),.55)(),(1,-.6,-.2));mlook(J,smile=.7,mouth=.2*abs(sin(t*5+i)))
        LK((.55-u*.5,2.7+u*.2,13.3-u*1.3),(.0,3.15,0),50,-.02+.03*u,focus=(0,2.6,4.6),f=5.0)
    return f
# 4b ---- lowest is... one, right?
@shot(2.6)
def say1():
    guild();n=ren();m=mil();p=pam();C_=crowd((('smith','56',.95,3.3,.3),('mage','72',-1.75,4.0,-.4),('rich','88',-.75,6.2,.6),('maid','34',-2.3,7.4,.2),('girl','29',2.5,7.6,-.4)));whut(C_[1][0]);[q[0]['tag'].__setattr__('k',0) for q in C_];KEY(330,(-2.2,4.2,-3.6),(0,2.3,-.6))
    def f(t,u):
        n['tag'].show(0,1);m['tag'].show(0,1);p['tag'].show(0,0);[J['tag'].show(0,0) for J,*_ in C_];a=ss(.75,1.05,t);use(n,0,0,0,PI+.10);pose(n,torso=(.03,.0,0),head=(-.06*(1-a)+.02,.10*sin(t*2),.12*sin(t*1.5)));fst(n,.10,-1.02,PI+.10);hand(n,'R',lambda:T_(n,-.50,.30,.55)().lerp(T_(n,-.64,1.16+.04*sin(t*8),.42)(),a),(1,-.6,-.2),wr=lambda:V((0,0,1)));hand(n,'L',T_(n,.56,.14,.30),(.8,-1,-.2));mlook(n,eye=1,smile=.55+.3*a,browY=.5+.3*a,brow=-.2,ly=-.5*(1-a),lx=.4*(1-a)-.2*a,mouth=mo(10,t))
        use(m,0,0,0,PI-.30);pose(m,torso=(.02,0,.03*sin(t*2)),head=(0,-.10,.08*sin(t*2.4)));fst(m,-1.34,-.50,PI-.30);arms(m,t);mlook(m,smile=.9-.9*ss(1.5,1.9,t),browY=.4+.5*ss(1.5,1.9,t),eye=1+.2*ss(1.5,1.9,t),lx=.4)
        use(p,0,0,0,.20);pose(p,torso=(.06,0,0),head=(.02,-.20,.04*sin(t*2)));fst(p,1.42,-3.55,.0);arms(p);mlook(p)
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);pose(J,head=(.02,.2*sin(t*1.5+i),0));fst(J,x,z,y);mlook(J,smile=.7,mouth=.2*abs(sin(t*5+i)))
        LK((-.10-u*.20,2.80,-5.75+u*.30),(-.36,2.50,-.6),51,.02-.02*u,focus=(.1,2.6,-1.3),f=2.4)
    return f
# 5b ---- steamed what? fish?
@shot(3.3)
def pamcu():
    guild();n=ren();p=pam();st=stamp();KEY(300,(-1.9,4.2,2.6),(.1,2.5,-3.2));n['tag'].k=0
    def f(t,u):
        n['tag'].show(0,0);p['tag'].show(0,1);a=ss(.2,.55,t);b=ss(1.0,1.35,t);use(p,0,0,0,-.12);pose(p,torso=(.10+.14*a,.0,0),head=(-.02-.06*a,-.10+.08*sin(t*2),.22*a-.40*b+.03*sin(t*5)));fst(p,.32,-3.62,-.12);hand(p,'L',lambda:V((.95,2.45,1.24)),(1,-.5,-.1));hand(p,'R',lambda:T_(p,-.80,1.02+.05*sin(t*7),.40)(),(1,-.5,-.2));mlook(p,eye=.80+.35*b,brow=.25-.6*b,browY=.2+.9*b,smile=-.25,lx=-.3,mouth=mo(11,t,.5),nob=1 if b>.2 else 0)
        use(n,0,0,0,PI-.25);pose(n,torso=(-.04*a,0,0),head=(.0,.14,.10*sin(t*3)));fst(n,-1.12,-1.05,PI-.25);arms(n,t);mlook(n,eye=1.2,browY=.9,smile=-.2)
        LK((1.05-u*.45,2.55,2.9-u*.5),(-.10,2.62,-3.2),37,-.02+.03*u,focus=(.3,2.7,-3.1),f=2.0)
    LATE.append(lambda t:lie(st,Matrix.Translation(p['armRH'].matrix_world.translation+V((0,-.02,-.10)))));return f
def nook():
    """behind the big pillar at the right of the hall"""
    guild();return 2.55,7.3
# 5c ---- never say a word that does not exist
@shot(3.2)
def drag():
    X,Z=nook();n=ren();m=mil();C_=crowd((('smith','56',-1.7,1.6,.3),('mage','72',-.2,.4,.2),('girl','29',-2.6,3.4,.5)));whut(C_[1][0]);KEY(330,(-.6,3.8,13.2),(X,2.4,Z));rl((X+2.6,4.2,Z-1.8),(X,2.8,Z),200,(.70,.86,1),1).visible_glossy=False
    def f(t,u):
        q=ss(0,.50,t);r=ss(.62,.95,t);[J['tag'].show(0,0) for J,*_ in C_];n['tag'].show(0,1);m['tag'].show(0,1);x0=X-.90-2.0*(1-q);w=(1-q);use(n,0,0,0,.42+.6*w);pose(n,torso=(-.10*w+.02,0,-.20*w),head=(-.05,.10,.12*w+.04*sin(t*2)));fst(n,x0,Z+.25,.42+.6*w,lead=.1+.25*sin(t*22)*w);arms(n,t,a=.62,y=.30*w+.16);mlook(n,eye=1.28,browY=1.1,brow=-.5,smile=-.1,lx=.6,nob=1)
        x1=X+.92-1.6*(1-q);use(m,0,0,0,-.62+1.6*w);pose(m,torso=(.10+.06*bump(1.0,2.6,t),0,.10*w),head=(.04+.03*sin(t*11)*(1.0<t<2.7),-.16+.10*sin(t*2.6),.05*sin(t*5)));fst(m,x1,Z-.05,-.62+1.6*w,lead=.1+.25*sin(t*22+1)*w);hand(m,'R',lambda:(n['head'].matrix_world@V((.02,-.70,.14))).lerp(T_(m,-.52,.34,.52)(),r),(1,-.6,-.2));hand(m,'L',lambda:T_(m,.56,.34,.50)().lerp(T_(m,.60,1.12+.07*sin(t*12),.52)(),r),(1,-.6,-.2),wr=lambda:V((0,0,1)));mlook(m,eye=1.12,brow=.55,browY=.1,smile=-.35,lx=-.45,mouth=mo(12,t,.5),nob=1 if t<1 else 0)
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);pose(J,torso=(.10,.2*sin(t+i),0),head=(.02,.35*sin(t*1.7+i*2),0));fst(J,x,z,y);mlook(J,eye=1.2,browY=.9,smile=-.1)
        LK((X-.9+u*.35,2.6,13.6-u*.4),(X+.02,2.66,Z),45,.03-.03*u,focus=(X,2.7,Z+.6),f=2.4)
    return f
# 5d ---- after nine comes twenty, silly
@shot(4.8)
def fingers():
    X,Z=nook();n=ren();m=mil();n['tag'].up=1.09;KEY(330,(-.4,3.8,13.2),(X,2.4,Z));rl((X+2.6,4.2,Z-1.8),(X,2.8,Z),200,(.70,.86,1),1).visible_glossy=False
    def f(t,u):
        n['tag'].show(0,1 if t<2.05 else 0);m['tag'].show(0,1);k=int(clamp(t/1.5)*4);use(n,0,0,0,.42);b=ss(4.0,4.4,t);pose(n,torso=(.05,0,0),head=(.16*(t<1.75)-.03,.16,.10*sin(t*3)));fst(n,X-.90,Z+.25,.42);hand(n,'R',lambda:T_(n,-.42,.70,.62)(),(1,-.7,-.2),wr=lambda:V((0,0,1)));hand(n,'L',lambda:T_(n,.06+.03*sin(t*9),.74+.05*abs(sin(t*6))*(t<1.8),.72)().lerp(T_(n,.5,.3,.5)(),ss(1.8,2.05,t)),(1,-.7,-.2));mlook(n,eye=1.05+.2*b,browY=.7,brow=-.45,smile=.05-.3*b,ly=.6*(t<1.4),lx=.5,mouth=mo(13,t),nob=0)
        g=ss(2.1,2.4,t);use(m,0,0,0,-.52);pose(m,torso=(-.10*g,0,.03*sin(t*3)),head=(-.10*g,-.10+.06*sin(t*3),.08*sin(t*3.4)));fst(m,X+.92,Z-.05,-.52);hand(m,'R',lambda:T_(m,-.56,.24,.40)().lerp(T_(m,-.66,1.08+.06*sin(t*8),.45)(),g),(1,-.6,-.2),wr=lambda:V((0,0,1)));hand(m,'L',T_(m,.62,.32,.18),(1.2,-.1,-.6));mlook(m,smile=.3+.85*g,eye=1.02-.12*g,browY=.4+.3*g,brow=-.1,lx=-.45,mouth=mo(14,t,.5))
        v=(t-2.05)/2.75;cam(t,2.05,lambda:LK((X-.35-t*.10,2.5,13.6-t*.2),(X+.02,2.66,Z),44,.02,focus=(X-.6,2.6,Z+.9),f=2.4),lambda:LK((X-.6+v*.3,2.62,12.8-v*.5),(X+.34,2.76,Z),40,-.02+.03*v,focus=(X+.7,2.7,Z+.5),f=2.1))
    return f
# 6b ---- the quest board: every number skips the same one
@shot(2.7)
def board():
    guild();n=ren();KEY(120,(-4.2,4.0,5.0),(-5.0,2.5,-.6))
    def f(t,u):
        n['tag'].show(0,1);q=ss(.1,1.7,t);tr=ss(1.75,2.05,t);use(n,0,0,0,PI-.35);pose(n,torso=(.02,.10-.25*tr,0),head=(-.06+.10*q*(1-tr),.12-.95*tr*0+.05*sin(t*4),.04));y=PI-.35+.0;fst(n,-4.12,.15,PI-.10);hand(n,'R',lambda:V((lerp(-4.95,-5.75,.5+.5*sin(t*4.2)),-.35,3.15-1.35*q)).lerp(T_(n,-.35,.62,.66)(),tr),(1,-.6,-.2),wr=lambda:V((0,1,.1)));hand(n,'L',T_(n,.56,.16,.30),(.8,-1,-.2));mlook(n,eye=1.2,browY=.9,brow=-.5,smile=-.3)
        e=ss(.0,2.3,t);LK((lerp(-5.75,-5.05,e),lerp(3.35,2.85,e),lerp(2.6,5.2,e)),(lerp(-5.62,-5.04,e),lerp(3.30,2.72,e),-.9),lerp(36,39,e),.04-.05*u,focus=(-5.3,2.8,-1.0),f=3.6)
    return f
# 6c ---- the clock: the hand jumps the scraped place
@shot(2.7)
def clock():
    HN=guild(((-2.7,5.3,2.2),(2.7,5.3,-.6)));n=ren();m=mil();KEY(260,(-2.4,3.6,6.6),(0,2.6,2.6));vl=rl((.66,6.9,-4.9),(.66,6.75,-6.1),0,(.62,.25,1),.5);vl.visible_glossy=False;Q=blocky.Cubes(46,.42,.5,(0xa050ff,0xd0a0ff,0xffffff),6,.045,5)
    def f(t,u):
        n['tag'].show(0,1);m['tag'].show(0,1);j=ss(1.28,1.36,t);a=-.30*(1-ss(.2,1.2,t))+.02;st=PI/6;h2=(-st*1.0+a) if 0 else 0;ang=lerp(0,.62*st,ss(.15,1.25,t)) if t<1.28 else lerp(.62*st,2*st,j)+.05*sin((t-1.36)*40)*math.exp(-(t-1.36)*9)*(t>1.36);rot(HN[1],0,0,-ang);rot(HN[0],0,0,-2*PI*.80);vl.data.energy=70*math.exp(-max(0,t-1.30)*3.5)*(t>1.27);Q.tick((t-1.28)*2.0,.68,6.85 if t>1.28 else -40,-5.7,1)
        use(n,0,0,0,PI-.55);pose(n,torso=(-.06,0,0),head=(-.30,.12,.03*sin(t*2)));fst(n,-.92,1.9,PI-.55);arms(n,t);mlook(n,eye=1.3,browY=1.0,smile=-.3);use(m,0,0,0,PI+.5);pose(m,torso=(0,0,0),head=(-.05,-.2,.06));fst(m,1.10,2.0,PI+.5);arms(m,t);mlook(m,smile=.7)
        k=ss(0,1.15,t);LK((.15*(1-k),lerp(3.05,4.75,k),lerp(8.6,1.2,k)-u*.4),(0,lerp(3.6,5.72,k),-6.0),lerp(46,34,k),.03-.04*u,focus=(0,5.7,-6.0),f=5.0)
    return f
# 6d ---- a porter's card
@shot(2.5)
def card():
    guild();n=ren();p=pam();st=stamp();KEY(300,(-2.0,4.6,1.0),(0,1.6,-2.4))
    def dr(d,ok=0):
        d.rectangle([0,0,640,420],fill='#f7ecd0');d.rectangle([12,12,628,408],outline='#c8962e',width=10);d.rectangle([24,24,616,104],fill='#34509a');ctext(d,320,62,'บัตรกิลด์',60,'#fff6dc');d.rectangle([44,130,204,330],fill='#cfe4f6',outline='#34509a',width=5);d.rectangle([84,170,164,250],fill='#e8b088');d.rectangle([76,150,172,186],fill='#4a2e1c');d.rectangle([70,250,178,328],fill='#3a4a5a');ctext(d,410,160,'เรน',84,'#2a1c14');ctext(d,410,250,'คนแบกของ',62,'#5a4030',370);ctext(d,410,344,'เลเวล -0',74,'#7a30d0',370)
    c0=ptex('card',640,420,dr);def_=lambda d:(dr(d),d.ellipse([452,20,628,196],outline='#d02a3a',width=13),ctext(d,540,108,'ผ่าน',70,'#d02a3a',140));c1=ptex('card2',640,420,def_);G0=empty();G1=empty();[film.card(.96,.63,c,0,0,.008,g) for c,g in((c0,G0),(c1,G1))];tb(.96,.63,.012,_rm('cbk',0xe0d2b0,.8),0,0,0,.004,G0);R=random.Random(4);D_=[(R.uniform(0,6.28),R.uniform(.5,1.3),R.uniform(.3,1)) for _ in range(12)];fl=[tb(.035,.035,.035,_rm('gpp%x'%0xf4ead0,0,0),0,0,0,0) for _ in D_]
    def f(t,u):
        n['tag'].show(0,0);p['tag'].show(0,0);y=ss(.0,.34,t)*(1-((clamp((t-.34)/.13))**2)) if t<.47 else ss(.85,1.2,t);g=ss(1.35,1.7,t);use(p,0,0,0,.05);pose(p,torso=(.18-.05*y,0,0),head=(.30,0,0));fst(p,.30,-3.62,.05);hand(p,'R',lambda:V((.36+.10*ss(.95,1.3,t),2.62+.2*ss(.95,1.3,t),1.52+.62*y)),(1,-.5,-.1));hand(p,'L',lambda:V((.98,2.66,1.24)),(1,-.5,-.1));mlook(p,eye=.8,smile=.1,ly=.8)
        use(n,0,0,0,PI);pose(n,torso=(.12,0,0),head=(.2,0,0));fst(n,-1.55,-1.05,PI-.55);hand(n,'R',lambda:T_(n,-.5,.3,.5)().lerp(V((-.50,2.26,1.20)).lerp(V((-.62,2.00,1.52)),ss(1.75,2.4,t)),g),(1,-.6,-.3));arms_=hand(n,'L',T_(n,.5,.2,.4),(1,-.6,-.3));mlook(n,eye=1.1,smile=.6)
        for (a,v,w),o in zip(D_,fl):q=t-.47;hide(o,not 0<=q<.5);pos(o,.30+math.cos(a)*v*q,1.2+w*2*q-4*q*q,-2.5+math.sin(a)*v*q);rot(o,q*9,a,0)
        LK((.05-u*.12,3.9-u*.15,-.35),(.04,1.25,-2.42),36,.02-.03*u,focus=(0,1.2,-2.4),f=4.0)
    def tk(t):
        g=ss(1.75,2.4,t);M=Matrix.Translation(V((.0,2.42,1.168)).lerp(V((-.10,2.15,1.60)),g))@Matrix.Rotation(-PI/2*(1-.35*g),4,'X')@Matrix.Rotation(.05-.04*g,4,'Y');lie(G0,M);lie(G1,M@Matrix.Translation((0,-.003,0)));hide(G1,t<.47);hide(G0,False);lie(st,Matrix.Translation(p['armRH'].matrix_world.translation+V((0,-.02,-.34))))
    LATE.append(tk);return f

# ================================================================ scenes 4 and 5: the central stair, evening
def rows(Z,k0=()):
    C_=crowd((('guard','75',-2.55,Z+2.0,PI),('maid','34',2.35,Z+2.0,PI),('man','62',-2.4,Z+4.2,PI),('girl','29',2.6,Z+4.0,PI),('smith','56',.35,Z+5.6,PI),('rich','88',-1.2,Z+6.2,PI)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];return C_
def cheer(J,x,z,y,t,i,k=1):
    b=abs(sin(t*6.5+i*1.3));use(J,0,0,0,y);pose(J,torso=(-.04,0,.06*sin(t*6.5+i)),head=(-.12,.08*sin(t*3+i),.05*sin(t*5+i)));fst(J,x,z,y,y=.10*b*k);[hand(J,sd,lambda s=s,p=p:T_(J,s*.66,1.36+.16*sin(t*9+i+p),.34)(),(1,-.5,-.1)) for sd,s,p in(('L',1,0),('R',-1,1.4))];mlook(J,smile=1.15,browY=.5,mouth=.30+.2*sin(t*8+i))
def yonder(Z):
    house(-6.5,Z+40,PI-.4,5.4,5,3.2,3.0,0xe9d9b8,0xa8482f,3);house(5.8,Z+42,PI+.4,5.4,5,3.2,3.4,0xd8c4a0,0x3f6a9a,4);house(-.6,Z+50,PI,6,5,3.4,3.4,0xf0e4cc,0x7a4a8a,6);tree(-1.9,Z+36,1.5,5);tree(2.4,Z+37,1.3,3)
# 7a ---- the counting song
@shot(2.9)
def st0():
    S=stairs2();Z=S['Z'];n=ren();m=mil();K=[(folk('kid2','7'),-1.27),(folk('kid','8'),.0),(folk('kid3','6'),1.25)];[setattr(J['tag'],'up',.90) for J,_ in K];yonder(Z);PT=blocky.Cubes(46,3.4,5,(0xf7a8c4,0xfbd6e2),4,.05,.4);KEY(700,(-3.4,4.6,Z-3.4),(0,1.6,Z+3.4));Q=blocky.Cubes(30,1.9,1.4,(0xa050ff,0xd0a0ff),6,.03,3)
    def f(t,u):
        PT.tick(t*.5,0,0,Z+3,.9);Q.tick(t,0,0,Z,.6);g=.75+.25*sin(t*4);S['gm'].default_value=4*g;[setattr(l.data,'energy',14*g) for l in S['l']];d=1.0*t
        for i,(J,x) in enumerate(K):
            h=abs(sin(t*6.8));z=Z+5.6-d;use(J,0,0,0,PI);pose(J,torso=(.02,0,.09*sin(t*6.8)),head=(-.08,.16*sin(t*2.2+i),.12*sin(t*6.8+.4)));fst(J,x,z,PI,lead=.10+.12*sin(t*6.8*1),y=.17*h);mlook(J,smile=1.2,browY=.6,mouth=mo(16,t-.03*i,.42))
        for i,(J,x) in enumerate(K):
            q=K[i+1][0] if i<2 else None;hand(J,'R',(lambda J=J,q=q:J['root'].matrix_world@V((-1.02,-.10,.74))) if q else T_(J,-.85,.75+.3*sin(t*6.8),.2),(.05,-1,-.35) if q else (.8,-.6,-.2));hand(J,'L',(lambda J=J:J['root'].matrix_world@V((1.02,-.10,.74))) if i>0 else T_(J,.85,.75+.3*sin(t*6.8),.2),(.05,-1,-.35) if i>0 else (.8,-.6,-.2))
        use(n,0,0,0,PI-.05);pose(n,torso=(.03,0,0),head=(.10,.05*sin(t*2),.03));walk(n,2.05,Z+8.4,PI,d*.9,L=.44,arms=.35);mlook(n,eye=1.05,browY=.5,smile=.2,ly=.5);n['tag'].show(0,1);use(m,0,0,0,PI+.05);pose(m,torso=(.02,0,.04*sin(t*4)),head=(.06,.12,.08*sin(t*4)));walk(m,-2.05,Z+8.3,PI,d*.9,L=.44,arms=.35);mlook(m,smile=1.1,browY=.3,ly=.5);m['tag'].show(0,1)
        LK((.5-u*.5,3.5+u*.15,Z-3.9-u*.35),(.02,1.80,Z+4.6),46.5,-.02+.03*u,focus=(0,1.7,Z+4.8-d),f=3.2)
    return f
# 7c ---- someone took it out
@shot(3.2)
def look():
    S=stairs2();Z=S['Z'];n=ren();m=mil();KEY(230,(-3.0,4.2,Z-2.6),(0,1.8,Z+1.8));up_=rl((-.3,.35,Z+.35),(-.4,1.8,Z+1.7),0,(.60,.26,1),.7);up_.visible_glossy=False;Q=blocky.Cubes(46,1.3,2.0,(0xa050ff,0xd0a0ff),6,.035,3);yonder(Z);T0=[(folk('kid2','7'),1.9,Z+6.4),(folk('kid','8'),2.8,Z+7.0)]
    def f(t,u):
        g=.75+.25*sin(t*5);r=ss(.35,.95,t);S['gm'].default_value=5*g+7*r*(.7+.3*sin(t*19));[setattr(l.data,'energy',16*g+14*r) for l in S['l']];up_.data.energy=46*(.4+.6*r)*(.85+.15*sin(t*17));Q.tick(t*1.1,-.35,0,Z+.1,.8)
        n['tag'].show(0,1 if t>1.3 else 0);m['tag'].show(0,1 if t>1.3 else 0);use(n,0,0,0,PI-.08);pose(n,torso=(.62*r-.42*ss(1.35,1.8,t),0,0),head=(.22-.30*ss(1.35,1.8,t),.06*sin(t*2),.04));kneel(n,-.42,Z+1.48,PI-.08,1);hand(n,'R',lambda:T_(n,-.35,.10,.75)().lerp(V((-.30,-(Z+.42),.26+.02*sin(t*21)*r)),r*(1-ss(1.5,1.9,t))),(1,-.6,-.3));hand(n,'L',lambda:n['root'].matrix_world@V((.42,-.62,1.02)),(1,-.6,-.3));mlook(n,eye=1.25,brow=-.75,browY=1.0,smile=-.35,ly=.9-.8*ss(1.35,1.8,t),lx=-.1,mouth=mo(17,t,.42),nob=1)
        use(m,0,0,0,PI+.35);pose(m,torso=(.10,0,0),head=(.16,.10,.12+.03*sin(t*2)));fst(m,1.16,Z+2.7,PI+.35);arms(m,t);mlook(m,smile=.15,browY=.8,brow=-.2,ly=.5,lx=.3)
        for i,(J,x,z) in enumerate(T0):J['tag'].show(0,0);use(J,0,0,0,PI);pose(J,torso=(0,0,.1*sin(t*7+i)));fst(J,x,z,PI,y=.14*abs(sin(t*7+i)));mlook(J,smile=1)
        v=(t-1.3)/1.9;cam(t,1.3,lambda:LK((1.25-t*.25,1.35,Z-1.15),(-.24,.16,Z+.42),40,.05,focus=(-.30,.25,Z+.45),f=2.6),lambda:LK((.75-v*.35,1.85+v*.1,Z-4.1-v*.1),(.10,1.95,Z+1.7),43,-.02+.02*v,focus=(-.42,1.9,Z+1.1),f=2.0))
    return f
# 8a ---- the horns: everyone goes down like a wave
@shot(2.7)
def horn():
    S=stairs2();Z=S['Z'];n=ren();m=mil();C_=crowd((('guard','75',-1.55,Z+2.6,PI),('maid','34',-2.5,Z+4.1,PI),('man','62',2.7,Z+4.6,PI),('girl','29',-1.0,Z+5.4,PI),('smith','56',1.5,Z+6.4,PI),('rich','88',-2.7,Z+6.9,PI)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];C_[2][0]['tag'].k=0;yonder(Z);KEY(900,(-3.6,5.2,Z-4.2),(0,1.8,Z+3.4));PT=blocky.Cubes(60,3.4,6,(0xffe08a,0xfff6d8,0xf7a8c4),4,.05,1)
    def f(t,u):
        PT.tick(t*.9,0,.4,Z+3.4,1);n['tag'].show(0,1);m['tag'].show(0,1)
        for i,(J,x,z,y) in enumerate(C_):
            k=ss(.35+.16*(z-Z-2.5)/1.2,.70+.16*(z-Z-2.5)/1.2,t);a=1-k
            use(J,0,0,0,y);pose(J,torso=(.22*k,0,0),head=(-.10*a+.22*k,.05*sin(t+i),0));kneel(J,x,z,y,k);hand(J,'R',lambda J=J,k=k,i=i:T_(J,-.66,1.30+.1*sin(t*9+i),.3)().lerp(T_(J,-.24,.36,.62)(),k),(1,-.6,-.3));hand(J,'L',T_(J,.40,.14,.50),(1,-.6,-.4));mlook(J,smile=1.0,browY=.5,ly=.5*k,mouth=mo(18,t,.55))
        k=ss(1.45,1.95,t);km=ss(.85,1.25,t);use(n,0,0,0,PI+.05);pose(n,torso=(.10*k-.04*(1-k),0,.10*ss(1.35,1.6,t)*(1-k)),head=(-.05,-.35+.7*ss(.1,.6,t)-.25*ss(1.0,1.4,t)+.1*k,.04));kneel(n,.35,Z+3.05,PI+.05,k);arms(n,t,a=.54);mlook(n,eye=1.2,browY=1.0,brow=-.4,smile=-.1,lx=.4,nob=1)
        use(m,0,0,0,PI-.12);pose(m,torso=(.12*km,0,-.06*km),head=(.02,.30*km*(1-k),.05));kneel(m,2.12,Z+3.2,PI-.12,km);hand(m,'R',lambda:T_(m,-.56,.2,.3)(),(1,-.6,-.2));hand(m,'L',lambda:T_(m,.56,.2,.3)(),(1,-.6,-.2));mlook(m,eye=1.15,browY=.8,smile=.1,lx=-.5 if t<2 else 0)
        if t>1.0:hand(m,'L' if 0 else 'R',lambda:T_(m,-.56,.2,.3)().lerp(n['elL'].matrix_world.translation+V((.05,.12,-.05)),ss(1.0,1.3,t)),(1,-.6,-.2))
        LK((-.75+u*.5,3.5-u*.3,Z-4.4-u*.2),(.30,1.95-.15*u,Z+3.4),55,.03-.04*u,focus=(.4,2.1,Z+3.0),f=3.6)
    return f
# 8c ---- he sees that face, and the cup leaves his hand
@shot(2.6)
def see():
    S=stairs2();Z=S['Z'];a=alden();Cc=cup2();KEY(170,(-4.2,6.4,Z+4.6),(0,3.2,Z-2.0));rm=rl((3.4,6.6,Z-6.0),(0,3.8,Z-2.0),260,(1,.86,.55),1.4);rm.visible_glossy=False;[hide(o) for o in bpy.data.objects if o.type=='MESH' and any(q.material and q.material.name.startswith('hdoor') for q in o.material_slots)];PT=blocky.Cubes(50,2.6,5,(0xffe08a,0xfff6d8,0xf7a8c4),4,.045,1);z0=Z-2.05;y0=1.22
    def f(t,u):
        PT.tick(t*.6*(1-.6*ss(.9,1.2,t)),0,1.5,z0,1);w=ss(.95,1.22,t);g=ss(.35,.95,t);a['tag'].show(0,1.15);use(a,0,0,0,0);pose(a,torso=(-.04-.05*w,.06*(1-w)*sin(t*4),0),head=(-.02+.20*g,.40*(1-g)-.24*g,.03));pos(a['root'],0,y0-.03,z0);foot(a,'R',(-.28,y0,z0+.05),0);foot(a,'L',(.28,y0,z0+.12),0)
        hand(a,'R',lambda:(T_(a,-.72,1.52,.30)()+V((.12*sin(t*9)*(1-w),0,0))).lerp(T_(a,-.62,.86,.50)(),ss(1.1,1.7,t)),(1,-.4,-.2));hand(a,'L',lambda:T_(a,.66,.30+.03*sin(t*30)*w,.66)(),(1,-.7,-.2));mlook(a,smile=lerp(1.15,-.45,w),eye=lerp(.95,1.36,w),browY=lerp(.3,1.2,w),brow=-.8*w,ly=.55*g,lx=-.25*g,mouth=.16+.10*w,nob=1 if w>0 else 0);rot(a['cape'],.12+.04*sin(t*3),0,0)
        LK((.42-u*.42,3.35-u*.05,Z+6.4-u*1.6),(.06,3.42,z0),36,.02-.04*u,focus=(0,3.7,z0+.5),f=2.2)
    def tk(t):
        q=t-1.42;p=a['armLH'].matrix_world.translation+V((.0,-.08,-.04))
        if q>0:p=p+V((.10*q,-.35*q,.5*q-4.2*q*q))
        lie(Cc,Matrix.Translation(p)@Matrix.Rotation(q*4.2 if q>0 else 0,4,'X')@Matrix.Scale(.86,4))
    LATE.append(tk);return f
# 8d ---- the cup comes down the steps to his knees
@shot(2.5)
def cupfall():
    S=stairs2();Z=S['Z'];n=ren();a=alden();Cc=cup2();KEY(420,(-3.6,4.8,Z+7.6),(0,1.4,Z+1.2));[hide(o) for o in bpy.data.objects if o.type=='MESH' and any(q.material and q.material.name.startswith('hdoor') for q in o.material_slots)]
    B=[(0,.05,1.62,Z-1.95),(.38,.22,1.26,Z-1.05-.35),(.76,.05,.86,Z-.75),(1.14,-.12,.24,Z+.55),(1.42,-.20,.24,Z+1.15),(1.66,-.26,.24,Z+1.45)]
    def f(t,u):
        n['tag'].show(0,1);a['tag'].show(0,1.1);use(a,0,0,0,0);pose(a,torso=(-.06,0,0),head=(.22,-.05,0));ay=1.62;pos(a['root'],.62,ay-.03,Z-3.2);foot(a,'R',(.34,ay,Z-3.15),0);foot(a,'L',(.90,ay,Z-3.10),0);hand(a,'L',T_(a,.55,.55,.70),(1,-.6,-.2));hand(a,'R',T_(a,-.58,.4,.5),(1,-.6,-.2));mlook(a,eye=1.3,browY=1.1,brow=-.6,smile=-.4,ly=.5,mouth=.15);rot(a['cape'],.1,0,0)
        g=ss(1.55,2.05,t);use(n,0,0,0,PI-.35);pose(n,torso=(.14+.16*g,0,0),head=(.20,.16,.03));kneel(n,-1.22,Z+2.55,PI-.35,1);hand(n,'R',lambda:T_(n,-.40,.20,.62)().lerp(V((-.24,-(Z+1.72),.46)),g),(1,-.6,-.3));hand(n,'L',T_(n,.42,.16,.56),(1,-.6,-.3));mlook(n,eye=1.15,browY=.8,smile=0,ly=.8)
        LK((1.15-u*.45,1.75-u*.15,Z+7.3-u*.9),(-.12,1.62-.32*u,Z-.2),42,-.03+.04*u,focus=lerp3((0,1.6,Z-1.4),(-.3,.8,Z+1.6),ss(.7,1.5,t)),f=2.8)
    def tk(t):
        r=0
        for (t0,x0,y0,z0),(t1,x1,y1,z1) in zip(B,B[1:]):
            if t0<=t<t1:q=(t-t0)/(t1-t0);p=V((lerp(x0,x1,q),-lerp(z0,z1,q),lerp(y0,y1,q)+(.34 if t1<1.2 else .10 if t1<1.5 else .02)*4*q*(1-q)))
        if t>=B[-1][0]:_,x,y,z=B[-1];p=V((x,-z,y))
        r=9.5*min(t,1.5)*(1 if t<1.14 else 1-.4*(min(t,1.5)-1.14));r=min(r,4.5*PI*0+PI*3.5) if t>1.3 else r
        lie(Cc,Matrix.Translation(p)@Matrix.Rotation(.35,4,'Z')@Matrix.Rotation(r,4,'X')@Matrix.Translation((0,0,-.40))@Matrix.Scale(.95,4))
    LATE.append(tk);return f
# 9b ---- Ren. I carry things
@shot(3.0)
def name():
    S=stairs2();Z=S['Z'];a=alden();n=ren();m=mil();z0=Z+2.7;C_=crowd((('man','62',-4.1,z0-.9,PI/2),('girl','29',3.3,z0-1.6,-PI/2),('smith','56',-3.9,z0-2.6,PI/2-.3)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];KEY(300,(-2.6,4.4,z0+5.6),(-.4,2.4,z0));Cc=cup2()
    def f(t,u):
        n['tag'].show(0,1);a['tag'].show(0,0);m['tag'].show(0,1);b=ss(.25,.6,t)*(1-ss(2.1,2.6,t));use(n,0,0,0,PI/2-.55);pose(n,torso=(.05+.34*b,0,0),head=(.02+.10*b-.12*ss(2.1,2.6,t),0,.04*sin(t*2)));fst(n,-1.12,z0,PI/2-.55);[hand(n,sd,T_(n,s*.50,.16,.42),(.8,-1,-.2)) for sd,s in(('L',1),('R',-1))];mlook(n,smile=.7,eye=1,browY=.4,ly=.3*b,mouth=mo(20,t))
        use(a,0,0,0,-PI/2+.10);pose(a,torso=(-.02,0,0),head=(.06,0,.03*sin(t*2)));fst(a,1.32,z0-.35,-PI/2+.10);hand(a,'R',T_(a,-.60,.16,.34),(1,-.6,-.2));hand(a,'L',T_(a,.34,.52,.66),(1,-.6,-.2));mlook(a,eye=1.2);rot(a['cape'],.10+.03*sin(t*2),0,0)
        use(m,0,0,0,PI/2+.2);pose(m,head=(.05,0,.05*sin(t*2)));kneel(m,-2.75,z0-1.9,PI/2-.2,1);arms(m,t);mlook(m,smile=.3,browY=.6)
        for i,(J,x,z,y) in enumerate(C_):kneeler(J,x,z,y,t,i)
        LK((1.75-u*.35,2.62,z0+7.6-u*.5),(-.10,2.20,z0),40,.02-.03*u,focus=(-1.0,2.6,z0+.3),f=2.4)
    LATE.append(lambda t:lie(Cc,Matrix.Translation(a['armLH'].matrix_world.translation+V((-.04,-.04,-.04)))@Matrix.Scale(.9,4)));return f
# 9c ---- he stares at the number far too long
@shot(2.5)
def stare():
    S=stairs2();Z=S['Z'];a=alden();n=ren();z0=Z+2.7;C_=crowd((('maid','34',2.9,z0-2.0,-PI/2+.3),('rich','88',3.7,z0+.8,-PI/2)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];KEY(230,(-3.0,4.6,z0+4.8),(.6,2.6,z0));rl((3.4,4.8,z0-2.4),(1,2.8,z0),160,(1,.80,.50),1.2).visible_glossy=False;vl=rl((-.2,4.0,z0+1.0),(1.1,2.9,z0),0,(.66,.40,1),.6);vl.visible_glossy=False
    def f(t,u):
        n['tag'].show(0,1.15);a['tag'].show(0,0);w=ss(.2,.7,t);vl.data.energy=60*w;use(n,0,0,0,PI/2+.15);pose(n,torso=(.04,0,0),head=(.02,-.05,.03*sin(t*2)));fst(n,-.92,z0+.35,PI/2+.15);arms(n,t);mlook(n,smile=.5)
        use(a,0,0,0,-PI/2+.70);pose(a,torso=(-.05-.05*w,0,0),head=(.06-.26*w,-.10,.03));fst(a,1.16,z0-.35,-PI/2+.70);hand(a,'R',lambda:T_(a,-.58,.18+.016*sin(t*34)*w,.36)(),(1,-.6,-.2));hand(a,'L',T_(a,.62,.16,.30),(.8,-1,-.2));mlook(a,eye=1.05+.28*w,brow=-.75*w,browY=.4+.7*w,smile=.5-.95*w,ly=-.85*w,lx=-.45,mouth=.06,nob=1);rot(a['cape'],.09+.03*sin(t*2),0,0)
        for i,(J,x,z,y) in enumerate(C_):kneeler(J,x,z,y,t,i)
        LK((-1.6+u*.35,2.75,z0+7.0-u*.8),(.14,2.72,z0-.2),44,-.03+.03*u,focus=lerp3((-.9,3.7,z0+.4),(1.1,2.9,z0),ss(.5,1.1,t)),f=2.2)
    return f
# 9d ---- the offer
@shot(4.6)
def offer():
    S=stairs2();Z=S['Z'];a=alden();n=ren();z0=Z+2.7;C_=crowd((('maid','34',-2.75,z0-1.5,PI/2-.2),('man','62',2.95,z0-1.6,-PI/2+.2),('girl','29',3.3,z0+.2,-PI/2),('guard','75',-3.2,z0+.2,PI/2)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];KEY(270,(-3.2,4.8,z0+6.4),(0,2.4,z0));rl((3.8,4.6,z0-2.6),(.4,2.8,z0),170,(1,.80,.50),1.2).visible_glossy=False
    def f(t,u):
        n['tag'].show(0,1);a['tag'].show(0,1.05);g=ss(.05,.5,t);l=ss(2.45,2.95,t);use(a,0,0,0,-.10-.35*l);pose(a,torso=(.02+.05*l,0,.03*sin(t*2.2)),head=(-.02+.04*l,.30*sin(t*1.3)*(1-l)*g-.42*l,.05*sin(t*2)-.10*l));fst(a,.98,z0-.05,-.10-.35*l);hand(a,'R',lambda:T_(a,-.60,.3,.4)().lerp(V((.06,-(z0+.78),1.62+.025*sin(t*2.1))),g),(1,-.6,-.3));hand(a,'L',lambda:T_(a,.80,.92+.07*sin(t*5),.42)().lerp(T_(a,.52,.40,.62)(),l),(1,-.5,-.2));mlook(a,smile=1.05-.45*l,eye=.98,browY=.35+.3*l,brow=-.30*l,lx=-.5*l,mouth=mo(21,t,.5));rot(a['cape'],.09+.03*sin(t*2),0,0)
        s=ss(3.0,3.35,t);use(n,0,0,0,.18);pose(n,torso=(.03,0,-.03*g),head=(.0,.22-.10*s,.04*sin(t*2)));fst(n,-.98,z0,.18);arms(n,t,a=.54);mlook(n,eye=1.05+.25*s,smile=.5-.6*s,browY=.5+.5*s,brow=-.4*s,lx=.55*(1-s),nob=1 if s>0 else 0)
        for i,(J,x,z,y) in enumerate(C_):kneeler(J,x,z,y,t,i)
        v=(t-2.55)/2.05;cam(t,2.55,lambda:LK((-.35+t*.12,2.45,z0+8.6-t*.25),(.04,2.36,z0-.2),42,-.02,focus=(.7,2.7,z0+.4),f=2.6),lambda:LK((-.45+v*.2,2.60,z0+7.5-v*.4),(.03,2.46,z0),42,.03-.02*v,focus=(.9,2.8,z0+.4),f=2.0))
    return f
# 9e ---- that sentence. he has heard it before
@shot(2.7)
def dejavu():
    S=stairs2();Z=S['Z'];a=alden();n=ren();z0=Z+2.7;KEY(300,(-2.8,4.0,z0+5.6),(-.8,2.5,z0));vl=rl((-3.2,3.2,z0-1.4),(-.9,2.6,z0),0,(.62,.30,1),1);vl.visible_glossy=False;Q=blocky.Cubes(40,1.5,3.2,(0xa050ff,0xd0a0ff),6,.035,3)
    def f(t,u):
        s=ss(.1,.9,t);sun(1-.45*s);vl.data.energy=420*s;Q.tick(t*.7,-.9,.4 if s>.2 else -40,z0-.6,1);n['tag'].show(0,1);a['tag'].show(0,0);use(n,0,0,0,.10);pose(n,torso=(-.02,0,0),head=(.02+.05*sin(t*1.1),.05+.08*sin(t*1.6),.04));fst(n,-.98,z0,.10);arms(n,t,a=.54);mlook(n,eye=1.28-.12*ss(1.7,2.2,t),brow=-.65,browY=.95,smile=-.25,lx=.35*sin(t*2.2),ly=.1,mouth=.05,nob=1)
        use(a,0,0,0,-.10);pose(a,torso=(.02,0,0),head=(-.02,-.2,0));fst(a,.98,z0-.05,-.10);hand(a,'R',lambda:V((-.02,-(z0+.80),1.70+.025*sin(t*2.1))),(1,-.6,-.3));hand(a,'L',T_(a,.5,.4,.6),(1,-.5,-.2));mlook(a,smile=1.05,eye=.95,lx=-.4);rot(a['cape'],.09,0,0)
        LK((-.95+u*.25,2.45,z0+7.0-u*1.5),(-.72,2.44,z0),35,.03-.05*u,focus=(-.95,2.7,z0+.5),f=1.6)
    return f
# 9f ---- I'll take it
@shot(2.6)
def take():
    S=stairs2();Z=S['Z'];a=alden();n=ren();z0=Z+2.7;C_=crowd((('maid','34',-2.6,z0-1.9,.35),('man','62',2.7,z0-2.0,-.35),('girl','29',-1.75,z0-3.1,.2),('smith','56',1.85,z0-3.2,0)));[J['tag'].__setattr__('up',1.15) for J,*_ in C_];KEY(280,(-3.2,4.8,z0+6.4),(0,2.4,z0));rl((3.8,4.6,z0-2.6),(.4,2.8,z0),170,(1,.80,.50),1.2).visible_glossy=False;PT=blocky.Cubes(130,3.2,6,(0xffe08a,0xfff6d8,0xf7a8c4,0xfbd6e2),4,.055,1.5)
    def f(t,u):
        c=ss(.95,1.35,t);PT.tick(t*1.1,0,.2 if t>.95 else -40,z0-.6,1);n['tag'].show(0,1);a['tag'].show(0,1.05);g=ss(.25,.65,t);sh=.07*sin((t-.8)*13)*math.exp(-max(0,t-.8)*1.6)*(t>.8);use(n,0,0,0,PI/2-.52);pose(n,torso=(.06,0,0),head=(.0-.03*sin(t*8)*c,-.34,.05*sin(t*2.4)));fst(n,-.72,z0,PI/2-.52);hand(n,'R',lambda:T_(n,-.4,.3,.6)().lerp(V((.02,-(z0+.46),1.52+sh)),g),(1,-.6,-.3));hand(n,'L',T_(n,.54,.16,.30),(.8,-1,-.2));mlook(n,smile=.55+.55*g,eye=1,browY=.45,lx=.7,mouth=mo(22,t,.42))
        use(a,0,0,0,-PI/2+.52);pose(a,torso=(.04,0,0),head=(.04,.24,-.03*sin(t*2)));fst(a,.84,z0-.05,-PI/2+.52);hand(a,'R',lambda:T_(a,-.4,.3,.6)().lerp(V((.10,-(z0+.40),1.52+sh)),g),(1,-.6,-.3));hand(a,'L',T_(a,.60,.16,.30),(.8,-1,-.2));mlook(a,smile=1.05,eye=.85,browY=.3,lx=-.65);rot(a['cape'],.10+.03*sin(t*2),0,0)
        for i,(J,x,z,y) in enumerate(C_):cheer(J,x,z,y,t,i) if t>.95 else kneeler(J,x,z,y,t,i,1-ss(.6,.95,t))
        LK((.45-u*.45,2.40+u*.12,z0+9.0-u*.6),(.0,2.24,z0-.2),43,.02-.03*u,focus=(-.2,2.6,z0+.4),f=2.8)
    return f
# 9g ---- the only one who does not smile
@shot(3.0)
def sleeve():
    S=stairs2();Z=S['Z'];n=ren();m=mil();a=alden();z0=Z+2.7;C_=crowd((('man','62',2.5,z0-1.4,-.5),('girl','29',-2.6,z0-2.2,.3),('smith','56',.35,z0-2.7,0)));KEY(360,(-2.8,4.2,z0+5.8),(-.3,2.4,z0));rl((3.6,4.2,z0-1.6),(0,2.7,z0),220,(1,.78,.48),1).visible_glossy=False;PT=blocky.Cubes(80,3.0,6,(0xffe08a,0xfff6d8,0xf7a8c4),4,.05,1.5)
    def f(t,u):
        PT.tick(t*.9,0,.2,z0-1.2,1);[J['tag'].show(0,0) for J,*_ in C_];g=ss(.25,.6,t);n['tag'].show(0,1);m['tag'].show(0,1);a['tag'].show(0,0);use(m,0,0,0,.18);pose(m,torso=(.04+.03*g,0,0),head=(.02,.26,.04*sin(t*1.6)));fst(m,-.98,z0+.35,.18);hand(m,'L',lambda:T_(m,.55,.2,.3)().lerp(n['elR'].matrix_world.translation+V((-.10,-.16,-.12)),g),(1,-.6,-.2));hand(m,'R',T_(m,-.36,.40,.62),(1,-.6,-.2));mlook(m,smile=-.55,eye=1.08,brow=-.75+.0,browY=.35,lx=.75*ss(.8,1.2,t),ly=0,mouth=.03,nob=1)
        use(n,0,0,0,.34);pose(n,torso=(.0,-.10*g,.05*g),head=(-.02,.36-.90*ss(.7,1.15,t),.05*sin(t*2)));fst(n,.92,z0-.15,.34);hand(n,'R',lambda:T_(n,-.62,.22,.22)(),(1,-.6,-.2));hand(n,'L',T_(n,.54,.16,.30),(.8,-1,-.2));mlook(n,smile=.75-.55*ss(1.0,1.6,t),eye=1.02,browY=.5,lx=.4-.9*ss(.7,1.15,t))
        for i,(J,x,z,y) in enumerate(C_):cheer(J,x,z,y,t,i)
        use(a,0,0,0,PI);pos(a['root'],0,-30,0)
        LK((-.55+u*.35,2.50,z0+8.0-u*1.0),(-.08,2.36,z0),40,-.02+.03*u,focus=(-.95,2.6,z0+.8),f=2.0)
    return f
for k_,v_ in edl2.DUR.items():DURS[k_]=v_
S2.KEYS.update(turn=1.3,vanish=.9,dep0=1.4,wrong=1.2,hatcu=1.5,fear=1.0,place=2.4,gui0=1.2,say1=1.3,pamcu=1.8,drag=1.6,fingers=1.2,board=1.0,clock=1.5,card=1.4,st0=1.4,look=2.2,horn=1.4,see=1.5,cupfall=1.0,name=1.3,stare=1.4,offer=1.5,dejavu=1.4,take=1.4,sleeve=1.6)
# ---- numbers in the crowd that would cover each other or be cut by the frame edge are left out (tagcheck.py)
TAGOFF=dict(dep0=(2,3,4),wrong=(2,3),gui0=(2,4,5,7),hush=(6,),nine=(4,),horn=(2,7),cupback=(2,3),stare=(2,),name=(2,),take=(2,4,5))
def _quiet(fn,ix):
    def w():
        f=fn();TG=[q.__self__ for q in LATE if type(getattr(q,'__self__',None)).__name__=='Tag']
        for i in ix:TG[i].show=lambda *a:None;TG[i].k=0
        return f
    return w
for _s,_ix in TAGOFF.items():SHOTS[_s]=_quiet(SHOTS[_s],_ix)
if __name__=='__main__':S2.main()
