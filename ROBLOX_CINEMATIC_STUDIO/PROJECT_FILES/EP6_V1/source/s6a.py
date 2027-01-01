"""EP.6 first part: a parcel is on its way, the mountain of names, and the thing that eats them."""
from h6 import *
from world5 import _rm
def sitn(n,t,back=.14,x=0,z=.55,**k):
    sitg(n,x,z,0,t,back=back);pose(n,torso=(-back*.7,0,0),head=(.05,0,0),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65)
def horde_hill(h,t,y=-1.0,down=0,ks=None,yaw=0):
    """the eaters sit on the hill behind him"""
    P=((-3.4,3.0,-11.5),(-1.7,4.7,-13.2),(.2,5.7,-14.2),(2.3,4.7,-13.0),(4.1,3.0,-11.6),(-4.6,1.0,-8.4),(4.8,1.1,-8.6),(-2.4,1.6,-9.0),(2.7,1.7,-9.2),(.6,3.0,-10.9),(-6.2,1.9,-11),(6.4,2.0,-11.2))
    for i,(x,yy,z) in enumerate(P[:len(h.L)]):h.set(i,x,yy+.05-down*1.3+.04*sin(t*2+i),z,-x*.06+yaw*(1 if i%2 else -1),t*.12,.15,1.25,.05*sin(t*1.7+i))
# 1 --- your parcel is on its way
@shot(3.6)
def parcel():
    S=top6();n,P=ren6(lan=0);light6(1.0,620);h=Horde(12);T=Tueng();OR=LT_(0,(.2,1.6,3.2),(0,1.9,.6),(1,.60,.24),.7);SP=blocky.Cubes(30,.6,1.2,(0xffb050,0xfff0d0),5,.03,5)
    def f(t,u):
        S['tick'](t);horde_hill(h,t);mo=mv(97,t,.55);A=t<1.80;v=max(0,t-1.80);P.sway(t,.03,4);OR.data.energy=62+8*sin(t*6);use(n,0,0,0,0);sitn(n,t);pose(n,torso=(.06,0,.02*sin(t*3)),head=(.10+.05*sin(t*2.2)-.10*ss(2.9,3.3,t),.08*sin(t*1.3),.07*sin(t*1.9)),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);both(n,.44,.34+.02*sin(t*3),.98);mlook(n,eye=1.25+.2*bump(2.0,2.9,t),brow=-.5,browY=.9+.3*ss(2.2,2.8,t),smile=-.15-.3*ss(2.4,3.0,t),mouth=.05+.16*ss(2.6,3.1,t),ly=-.7+.5*ss(2.9,3.3,t));tags(1,n);SP.tick(t*1.2,0,1.2,1.5,1)
        cam(t,1.80,lambda:LK((.36-t*.12,2.2,7.9-t*.42),(.0,2.02,.2),43,-.03+.02*t,focus=(0,1.9,1.1),f=3.6),lambda:LK((-.72+v*.14,1.72,5.5-v*.28),(.0,1.74,.6),38,.05-.03*v,focus=(0,1.5,1.4),f=2.8))
        def tk(tt=t):p=T_(n,0,.58+.05*sin(t*2.6),1.22)();T.set(p.x,p.z,-p.y,.12*sin(t*1.5),.86,mo,1-.9*bump(.55,.7,t)-.9*bump(3.2,3.34,t),.22*sin(t*6),.08*sin(t*2.4),-.10,(.7+.5*sin(t*8),.7+.5*sin(t*8)),1+.05*sin(t*9)*(mo>0))
        f.tk=tk
    LATE.append(lambda t:f.tk());return f
# 2 --- who sent it
@shot(3.2)
def who():
    S=top6();n,P=ren6(lan=0);light6(1.0,620);h=Horde(8);T=Tueng();OR=LT_(0,(.2,1.6,3.4),(0,1.9,.6),(1,.60,.24),.7);w=Wolf()
    def f(t,u):
        S['tick'](t);A=t<1.55;v=max(0,t-1.55);horde_hill(h,t);P.sway(t,.03,4);OR.data.energy=60+8*sin(t*6);use(n,0,0,0,0);sitn(n,t);mo=1.3*mv(98,t,.56);pt=ss(1.70,1.95,t)
        pose(n,torso=(.10,0,.02*sin(t*3)),head=(.06-.14*bump(.1,1.4,t),.10*sin(t*1.3)+.12*pt,-.12*ss(.1,.4,t)+.05*pt),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);hand(n,'L',lambda:T_(n,.44,.34,.98)(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.44,.34,.98)().lerp(T_(n,-.62,.62,.90)(),bump(.15,1.35,t)),(1,-.5,-.2));mlook(n,eye=1.15+.3*pt,brow=-.45,browY=.9,smile=-.05-.3*pt,mouth=mo if A else .07,ly=-.55,lx=.1);tags(1,n)
        w.set(-.6,-1.2+1.0*ss(1.7,2.6,t),-21,.03,2.15,neck=(.1,0),hd=(.16+.04*sin(t*2),.06*sin(t*1.4),0),jaw=.12,eye=ss(2.15,2.4,t)*(1-.95*bump(2.85,2.97,t)),t=t,smoke=0);pos(w.G,-.6,-80,0) if A else None
        cam(t,1.55,lambda:LK((-.42+t*.08,2.25,5.7-t*.25),(.02,2.12,.5),39,.03-.02*t,focus=(0,2.1,1.0),f=2.6),lambda:LK((.34-v*.10,1.35,6.3-v*.25),(.10,2.85+.5*ss(0,1.2,v),-1),50,-.04+.02*v,focus=(0,1.6,1.3) if v<.55 else (0,4,-12),f=5))
        def tk():p=T_(n,0,.58+.05*sin(t*2.6),1.22)();T.set(p.x,p.z,-p.y,.12*sin(t*1.5)-.4*pt,.86,.0,1-.9*bump(1.15,1.3,t),.22*sin(t*6)+.5*pt*abs(sin(t*9)),.10*sin(t*2.4)-.18*pt,-.10,(.3+1.3*pt+.2*sin(t*12),.3+1.3*pt+.2*sin(t*12)))
        f.tk=tk
    LATE.append(lambda t:f.tk());return f
# 3 --- the small ones hide
@shot(2.6)
def howl():
    S=top6();n,P=ren6(lan=0);light6(1.0,620);h=Horde(12);T=Tueng();w=Wolf();om=_rm('hw6',0xb8a0ff,.35,emit=2.2);RG=[ttube([(math.cos(a),math.sin(a),0) for a in[i*PI/20 for i in range(41)]],1,om,None,.03) for _ in range(3)];BL=LT_(0,(0,16,-24),(0,8,-18),(.70,.60,1),3)
    def f(t,u):
        S['tick'](t,1+2*ss(.5,1,t));up=ss(.10,.50,t)*(1-ss(2.1,2.5,t));sh=.05*sin(t*53)*ss(.5,.6,t)*(1-ss(2.0,2.4,t));horde_hill(h,t,down=ss(.55,.85,t));P.sway(t,.06,9);BL.data.energy=1500*up;use(n,0,0,0,PI);sitn(n,t);rot(n['root'],0,PI+.18,0);pose(n,torso=(.16*up,0,sh),head=(-.20+.05*sin(t*2),.05,sh),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);q=ss(.55,.8,t);[hand(n,sd,lambda w_=w_:T_(n,w_*.62,.40,.45)().lerp(T_(n,w_*.74,1.42,.10)(),q),(1,-.1,-.5)) for sd,w_ in(('L',1),('R',-1))];tags(1,n)
        w.set(-.5-.5*up,3.2,-19,.62+.50*up,1.95,pitch=-.16*up,neck=(.15-.55*up,0),hd=(.10-.48*up,.0,.05*sin(t*3)),jaw=.62*up+.05*sin(t*31)*up,eye=1-.8*up,brow=0,t=t,legs=((.1,.15,0),(.05,.1,0),(-.05,.2,0),(.1,.1,0)),smoke=0)
        LK((1.15-.5*u,1.75+.2*u,9.2-.7*u),(-.1,4.35+.3*u,-6),50,-.05+.05*u,focus=(0,4,-10),f=8)
        pos(T.G,0,-50,0)
    def tk(t):   # the howl leaves the open mouth in rings
        bpy.context.view_layer.update();m=w.J.matrix_world@V((0,-1.5,.25))
        for j,o in enumerate(RG):
            q_=((t-.55)*.95+j/3)%1;on=.55<t<2.3 and (t-.55)*.95+j/3>=(1 if j else 0);hide(o,not on or q_>.90);o.location=m;o.scale=(.5+5.2*q_,)*3
    LATE.append(tk);return f
# 4 --- light
@shot(3.0)
def lamp():
    S=top6(hills=1);n,P=ren6(lan=0);light6(.62,560);h=Horde(8);L=lantern4(None,1.5);W1=LT_(0,(.0,2.2,3.4),(0,2.2,.5),(1,.62,.28),.35);W2_=LT_(0,(0,3.4,2.2),(0,2.6,-12),(1,.64,.30),.6);HL=LT_(0,(0,4,1),(0,3.0,-9),(1,.62,.28),.8);lm=lampm('lng',0xffbe62,6.5);SP=blocky.Cubes(30,.4,1.0,(0xffd070,0xfff0c0),4,.025,6)
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);S['tick'](t);horde_hill(h,t);on=ss(.72,.86,t)*(1-.55*bump(.90,1.02,t));P.sway(t,.04,5);use(n,0,0,0,0);tags(1,n);SP.tick(max(0,t-.70)*1.6,0,1.6 if t>.7 else -60,1.35,1)
        if A:
            sitn(n,t);tw=sin(t*16)*(1-ss(.62,.72,t));pose(n,torso=(.10,0,0),head=(.14-.10*ss(.9,1.3,t),.04,.08*sin(t*2)),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);hand(n,'L',lambda:T_(n,.36,.34,1.00)(),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.24+.03*tw,.50+.02*tw,1.02)().lerp(T_(n,-.30,.34,1.0)(),ss(.8,1.1,t)),(1,-.5,-.2));mlook(n,eye=.85+.45*on,brow=-.3+.2*on,browY=.5+.3*on,smile=-.1+.45*on,ly=-.7,mouth=.03+.08*on)
            LK((.34-t*.12,2.12,5.5-t*.30),(.0,1.98,.5),40,-.03+.02*t,focus=(0,1.8,1.3),f=2.8)
        else:
            use(n,0,0,0,PI-.35);pose(n,torso=(-.06,0,0),head=(-.28,.18*sin(v*1.6),0));fst(n,-.10,1.2,PI-.35,lead=.2);e=ss(0,.5,v);hand(n,'R',lambda:T_(n,-.55,.9,.7)().lerp(T_(n,-1.30,1.58+.02*sin(t*3),-.10)(),e),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.66,.06,.1)(),(1,-.4,-.3));mlook(n)
            LK((-1.55+v*.5,1.55+.25*v,8.8+.5*v),(.05,3.55+.25*v,-5),53,.04-.03*v,focus=(0,3.5,-8),f=8)
        g=.25+.9*on;lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.2+5.2*on;W1.data.energy=95*on*(1 if A else .5);W2_.data.energy=0;HL.data.energy=0 if A else 2600*ss(0,.7,v)*(1+.04*sin(t*21))
    def tk(t):
        a=n['armLH'].matrix_world.translation;b=n['armRH'].matrix_world.translation
        if t<1.45:M=Matrix.Translation(a+V((-.26,-.06,-.30)))@Matrix.Rotation(.05*sin(t*8),4,'Y')
        else:M=Matrix.Translation(b+V((.05,.02,-.98)))@Matrix.Rotation(.10*sin(t*3),4,'Y')
        lie(L,M);p=M.translation+V((0,0,.35))
        if t<1.45:put(W1,p+V((.1,-1.6,-.2)),p+V((0,1.2,.6)))
        else:put(W1,p+V((.9,-1.2,.5)),p+V((.2,1,-.6)))
    LATE.append(tk);return f
# 5 --- every one has a name
@shot(2.8)
def names():
    S=top6(seed=7);n,P=ren6(lan=0);light6(.80,560);L=lantern4(None,1.25);lampm('lng',0xffbe62,6.5);W1=LT_(150,(.9,2.4,3.4),(0,2.0,.5),(1,.62,.28),.35);TG=[];B=empty();bear(B,pbr('hp6bea','polar_fleece',.8,0xd0a070,nor=1.4,val=1.15));q=ntag('ตาล',B,.66);pos(q,-.02,.55,.34)
    for i,(nm,x,y,z) in enumerate((('ขวัญ',-.92,2.62,3.0),('ฟ้า',.95,2.78,2.5),('ใบบัว',-.15,3.36,1.6))):T_6=ntag(nm,None,.84);pos(T_6,x,y,z);TG.append((T_6,x,y,z));ttube([(x,y,z),(x+.05,y+1.6,z-.1)],1,_rm('str2',0x6a4420,.8),None,.012)
    def f(t,u):
        A=t<1.40;v=max(0,t-1.40);S['tick'](t);P.sway(t,.04,5);mo=1.3*mv(99,t,.56);use(n,0,0,0,0);tags(1,n)
        sitn(n,t);pose(n,torso=(.06,0,0),head=(-.16*(1-ss(.9,1.5,t))+.10*ss(.95,1.5,t),-.35*sin(t*3.0)*(1-ss(.8,1.2,t)),.05*sin(t*2)),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65)
        hand(n,'R',lambda:T_(n,-.90,1.25-.55*ss(.7,1.2,t)+.06*sin(t*3),.72)(),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.50,.40+.05*sin(t*2.2),.96)(),(1,-.5,-.2));mlook(n,eye=1.15,brow=-.45,browY=1.0,smile=-.05-.2*ss(1.2,1.9,t),mouth=mo,ly=.5*(1-ss(.8,1.1,t))-.55*ss(1.0,1.5,t),lx=-.6*sin(t*3)*(1-ss(.8,1.2,t)),wet=.5*ss(1.3,2.2,t))
        for i,(g,x,y,z) in enumerate(TG):rot(g,.06*sin(t*2+i),.30*sin(t*1.6+i*2),.10*sin(t*2.2+i))
        cam(t,1.40,lambda:LK((.25-t*.18,2.35,7.0-t*.32),(.0,2.36,.5),41,-.03+.02*t,focus=(0,2.2,1.8),f=4.5),lambda:LK((-.50+v*.12,2.02,5.0-v*.20),(.04,1.98,.5),37,.03-.02*v,focus=(0,1.95,1.1),f=3.0))
        [hide(g,t>=1.40) for g,*_ in TG]
    def tk(t):
        b=n['armRH'].matrix_world.translation;M=Matrix.Translation(b+V((0,-.05,-.86)))@Matrix.Rotation(.10*sin(t*3),4,'Y');lie(L,M);p=M.translation;put(W1,p+V((.5,-1.3,.5)),p+V((.9,1,.3)));a=n['armLH'].matrix_world.translation;lie(B,Matrix.Translation(a+V((-.30,-.14,-.78)))@Matrix.Rotation(-.15+.06*sin(t*2),4,'X')@Matrix.Rotation(.10*sin(t*1.7),4,'Y')@Matrix.Scale(.92,4))
    LATE.append(tk);return f
# 6 --- the counting song trips over its first note
class MBox:
    def __init__(s):
        G=s.G=empty();w=pbr('mb6','weathered_brown_planks',.6,0xa8683c,val=1.3);g=GD();tb(.96,.46,.70,w,0,.23,0,.04,G);[tb(1.0,.06,.74,g,0,y,0,.015,G) for y in(.04,.44)];tb(.84,.02,.58,_rm('mbv',0x8a2a4a,.8),0,.475,0,.01,G);s.Lid=empty(G);pos(s.Lid,0,.47,-.35);tb(.96,.08,.70,w,0,.04,.35,.03,s.Lid);tb(.50,.02,.30,_rm('mbm',0xd8e8ff,.12,metal=.9),0,-.005,.35,.01,s.Lid)
        s.D=empty(G);pos(s.D,0,.48,0);prism(10,.15,.13,0,.05,g,0,0,s.D,.01);c=_rm('mbd',0xf8e0d0,.5,emit=.2);tb(.17,.17,.15,c,0,.47,0,.04,s.D);tb(.19,.07,.17,_rm('mbh',0x7a4a2a,.6),0,.55,-.01,.03,s.D);prism(10,.17,.05,.10,.36,_rm('mbk',0xff9ab0,.6,emit=.15),0,0,s.D,.01);[tb(.04,.18,.04,c,q*.10,.36,0,.01,s.D,0,0,q*.9) for q in(-1,1)];s.K=empty(G);pos(s.K,.50,.24,0);tb(.16,.04,.04,g,.07,0,0,.01,s.K);tb(.04,.18,.04,g,.14,.08,0,.01,s.K);tball(.045,.14,.18,0,_rm('mbr',0xd84a4a,.4),s.K);T=ntag('ฝน',G,.46);pos(T,-.30,.36,.36);s.T=T
    def tick(s,t,op=1):rot(s.Lid,-1.9*op,0,0);rot(s.D,0,t*2.6,0);rot(s.K,t*5,0,0);pos(s.D,0,.48+.02*abs(sin(t*6)),0);rot(s.T,0,0,.08*sin(t*3))
def noteob(c,e=.75):
    G=empty();m=_rm('nt%x'%c,c,.35,emit=e);tball(.095,0,0,0,m,G,(1.25,.85,.6));tb(.032,.42,.03,m,.10,.21,0,.005,G);tb(.17,.05,.03,m,.17,.37,0,.01,G,0,0,-.5);return G
@shot(3.0)
def music():
    S=top6(seed=7);n,P=ren6(lan=0);light6(.85,580);M=MBox();W1=LT_(130,(1.2,2.0,3.6),(0,2.0,.5),(1,.66,.34),.4);NT=[noteob(c) for c in(0xffc860,0x8fe0ff,0xffa0c0,0xa8f0b0,0xd0a8ff)];BN=noteob(0x9a90c8,.30)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);S['tick'](t);P.sway(t,.04,5);use(n,0,0,0,0);tags(1,n);pz=ss(1.75,2.05,t);sitn(n,t);pose(n,torso=(.05,0,.03*sin(t*2.6)),head=(.14-.05*pz,.0,.10*sin(t*2.6)*(1-pz)-.20*pz),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);both(n,.54,-.20,1.00);mlook(n,eye=.95+.35*pz,brow=-.3-.3*pz,browY=.5+.5*pz,smile=.55-.65*pz,ly=-.75,mouth=.03+.06*pz);M.tick(t,ss(.0,.35,t+.25))
        cam(t,1.60,lambda:LK((.45-t*.16,2.35,5.4-t*.26),(.02,1.80,.8),38,-.03+.02*t,focus=(0,1.6,1.5),f=3.0),lambda:LK((-.40+v*.12,2.20,5.4-v*.25),(.02,2.15,.6),38,.03-.02*v,focus=(0,2.05,1.1),f=2.8))
    def tk(t):
        a=n['armLH'].matrix_world.translation;b=n['armRH'].matrix_world.translation;c=(a+b)/2;lie(M.G,Matrix.Translation(c+V((0,-.06,-.02)))@Matrix.Rotation(.10,4,'X')@Matrix.Rotation(.04*sin(t*2.6),4,'Y')@Matrix.Scale(.92,4))
        for i,o in enumerate(NT):
            q=((t+.9)*.60-i*.155)%1.0;k=ss(0,.12,q)*(1-ss(.80,1,q));s_=(-1)**i;p=c+V((s_*(.62+.62*q)+.08*sin(t*4+i),.10+.3*q,.60+2.1*q));lie(o,Matrix.Translation(p)@Matrix.Rotation(.3*sin(t*3+i),4,'Y')@Matrix.Scale(max(.001,k*.95),4))
        q=(t-1.62)/.9;on=0<q<1;hide(BN,not on);p=c+V((-.62-.40*q,-.25,.75+1.0*q-2.6*q*q));lie(BN,Matrix.Translation(p)@Matrix.Rotation(-1.5*max(0,q),4,'Y')@Matrix.Scale(1.05,4))
    LATE.append(tk);return f
# 7 --- something licks the name away
class Teddy:
    """the bear whose name is eaten. it can fall to dust, part by part"""
    def __init__(s,name=('ต','า','ล'),xs=(-.17,.015,.155)):
        G=s.G=empty();m=pbr('hp6bea','polar_fleece',.8,0xd0a070,nor=1.4,val=1.15);b=_rm('bte',0x181018,.3);c=_rm('bsn',0xf0d8b0,.8);s.P=[]
        def part(x,y,z,f):e=empty(G);pos(e,x,y,z);f(e);s.P.append((e,(x,y,z)))
        part(0,.35,0,lambda e:tball(.36,0,0,0,m,e,(1,1.05,.92)));part(0,.88,.02,lambda e:(tball(.31,0,0,0,m,e),[tball(.12,q*.23,.24,-.02,m,e) for q in(-1,1)],[tball(.044,q*.11,.05,.27,b,e) for q in(-1,1)],tball(.115,0,-.07,.25,c,e,(1.1,.8,.7)),tball(.040,0,-.03,.345,b,e)))
        for q in(-1,1):part(q*.40,.48,.10,lambda e:tball(.13,0,0,0,m,e,(1.3,.8,.8)));part(q*.21,.11,.26,lambda e:tball(.15,0,0,0,m,e,(.85,.8,1.3)))
        T=s.T=empty(G);tb(.83,.47,.016,_rm('tgb6',0xc8b080,.9),0,-.30,-.012,.006,T);tb(.79,.43,.016,_rm('tgf6',0xeadcb8,.85,emit=.14),0,-.30,0,.004,T);ttube([(0,0,0),(-.02,-.06,.02),(-.32,-.28,.014)],1,_rm('str2',0x6a4420,.8),T,.012);s.L=[]
        for ch,x in zip(name,xs):
            d=bpy.data.curves.new('tl','FONT');d.body=ch;d.font=bpy.data.fonts.load('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',check_existing=True);d.size=.40;d.align_x='CENTER';d.extrude=.006;d.materials.append(_rm('tgi',0x4a2410,.7));o=bpy.data.objects.new('tl',d);bpy.context.scene.collection.objects.link(o);e=empty(T);pos(e,x+.05,-.42,.016);o.parent=e;o.rotation_euler=(PI/2,0,0);s.L.append(e)
    def lick(s,k):
        """k 0..3: how many letters are gone"""
        for i,e in enumerate(s.L):q=max(0,min(1,k-i));e.scale=(1-.85*q,1,max(.001,1-q));hide(e,q>.97)
    def crumble(s,q,t=0):
        for i,(e,(x,y,z)) in enumerate(s.P):k=max(0,min(1,q*2.0-i*.17));pos(e,x+.05*sin(t*40+i)*k*(1-k),y-.55*k*k*y,z);e.scale=(max(.001,1-k),)*3
        rot(s.T,0,0,-.9*q);pos(s.T,.02,.60-.50*q*q,.36)
def stool(x,y,z,L=None,i=8,s=1.1,ry=.2):return inst(protos()[i] if L is None else L[i],x,y,z,0,ry,0,s)
@shot(3.0)
def lick():
    S=top6(seed=9);n,P=ren6(lan=0);light6(.95,620);W1=LT_(150,(-1.4,2.0,4.0),(-.4,1.9,.5),(1,.66,.34),.4);M=MBox();stool(.92,-.15,1.9,S['L'],8,1.15,-.15);I=Imp();B=Teddy();RE=LT_(90,(2.4,2.6,3.6),(1.1,1.8,1.4),(1,.25,.18),.5)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](t);P.sway(t,.04,5);M.tick(t);no=ss(.95,1.2,t);use(n,0,0,0,0);tags(1 if A else 0,n);sitn(n,t,x=-.95,z=.35);rot(n['root'],0,.25,0);pose(n,torso=(.05,0,0),head=(.12-.10*no,.0+.42*no,.05*sin(t*2)),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);both(n,.54,.02,.98);mlook(n,eye=.95+.5*no,brow=-.3-.4*no,browY=.5+.7*no,smile=.35-.7*no,ly=-.75*(1-no),lx=.9*no,mouth=.03+.15*no)
        pos(B.G,.72,.80,2.05);rot(B.G,0,.10,0);B.crumble(0,t);r=ss(.10,.50,t);B.lick(3.2*max(0,min(1,(t-1.72)/.95)));pos(B.T,.02,.60,.36);rot(B.T,-.10,0,.05*sin(t*5))
        I.set(1.50+.05*sin(t*3),-.9+1.66*r,1.75,-.45,.95,sq=1+.06*sin(t*8),lean=.20,hd=(.22+.05*sin(t*9),-.20,.12*sin(t*5)),open=.9,eye=.75+.2*sin(t*4),brow=.1,arm=(1.5,1.3),ear=.2*sin(t*6),t=t)
        cy=(t*1.9)%1;I.lick(lambda:B.T.matrix_world@V((lerp(-.38,.38,min(1,max(0,(t-1.62)/1.05)) if not A else .5+.3*sin(t*6)),-.07,-.30+.10*sin(t*14))),ss(.55,.80,t),w=.075,sag=.30,tt=t)
        cam(t,1.50,lambda:LK((.45-t*.16,2.25,7.9-t*.32),(.20,1.85,.9),45,-.02+.02*t,focus=(.4,1.7,1.6),f=4.5),lambda:LK((.62+v*.10,1.75,5.9-v*.15),(1.02,1.48,2.0),36,.04-.03*v,focus=(1,1.25,2.3),f=4))
    def tk(t):
        c=(n['armLH'].matrix_world.translation+n['armRH'].matrix_world.translation)/2;lie(M.G,Matrix.Translation(c+V((0,-.06,-.02)))@Matrix.Rotation(.25,4,'Z')@Matrix.Rotation(.10,4,'X')@Matrix.Scale(.92,4))
    LATE.append(tk);return f
# 8 --- without its name it is nothing
@shot(2.4)
def eat():
    S=top6(seed=9);n,P=ren6(lan=0);light6(.95,620);W1=LT_(150,(-1.4,2.0,4.0),(-.4,1.9,.5),(1,.66,.34),.4);stool(.92,-.15,1.9,S['L'],8,1.15,-.15);I=Imp();B=Teddy();RE=LT_(70,(2.4,2.6,3.6),(1.1,1.8,1.4),(1,.25,.18),.5);DD=blocky.Cubes(70,.55,2.2,(0xd0a070,0xf0d8b0,0xa87848),3,.06,2.5)
    def f(t,u):
        S['tick'](t);P.sway(t,.04,5);mo=1.35*mv(100,t,.58);use(n,0,0,0,0);tags(1,n);sitn(n,t,x=-.95,z=.35);rot(n['root'],0,.25,0);ri=ss(.1,.5,t);pose(n,torso=(-.05+.14*ri,0,.02*sin(t*19)*ri),head=(-.02,.36,.04*sin(t*2)),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);hand(n,'L',lambda:T_(n,.56,.40,.90)().lerp(T_(n,.66,.90,.92)(),ri),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.50,.30,.80)(),(1,-.5,-.2));mlook(n,eye=1.55,brow=-.7,browY=1.3,smile=-.45,mouth=max(mo,.10),lx=.85)
        q=ss(.15,1.15,t);pos(B.G,.72,.80,2.05);rot(B.G,0,.10,.10*sin(t*30)*(1-q)*ss(0,.1,t));B.lick(3);B.crumble(q,t);DD.tick(max(0,t-.15)*1.1,.72,.75 if t>.15 else -60,2.05,1)
        gp=ss(.9,1.2,t);I.set(1.55,.78,1.75,-.45+.15*sin(t*2),.95,sq=1+.10*sin(t*9)*gp,hd=(-.15*gp,0,.10*sin(t*7)),open=.25+.6*abs(sin(t*9))*(1-gp),eye=.9-.75*gp,brow=-.3*gp,arm=(1.2*gp+.3,1.2*gp+.3),az=(.2-.5*gp,.2-.5*gp),ear=.3*sin(t*8),t=t)
        LK((.52-.36*u,2.15,7.8-.8*u),(.17,1.95,.9),45,-.02+.04*u,focus=(.0,1.9,1.4),f=4)
    return f
# 9 --- it cannot see him
@shot(2.8)
def blind():
    S=top6(seed=9);n,P=ren6(lan=0);light6(1.0,620);W1=LT_(130,(-1.4,2.0,4.4),(-.4,1.9,.5),(1,.66,.34),.4);stool(1.12,-.15,1.15,S['L'],8,1.25,-.25);I=Imp();Q=Num(['?'],.85,0xb060ff)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](t);P.sway(t,.03,5);use(n,0,0,0,0);tags(1,n);sitn(n,t,x=-.62,z=.35);rot(n['root'],0,.55,0);sn=sin(t*17)*.5+.5;hb=ss(.15,.35,t);pt=bump(1.62,1.86,t)+bump(1.90,2.14,t);gone=ss(2.25,2.55,t);pose(n,torso=(-.10,0,.01*sin(t*33)),head=(-.10-.06*pt,.05,.06-.05*pt),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);both(n,.46,.50,.80);mlook(n,eye=1.5-.3*pt,brow=-.8,browY=1.3,smile=-.35+.25*gone,mouth=.02,lx=.75 if A else .2,nob=1)
        y0=1.00;x,z=1.06,1.25;I.set(x-.30*ss(.1,.5,t)*(1-gone)+.9*gone,y0+1.1*bump(2.25,2.75,t)-.9*ss(2.5,2.75,t),z,-1.05+.5*gone,.98,sq=1+.05*sn,lean=.22*hb-.1*pt,hd=(-.06+.12*sn*hb*(1-pt),.20*sin(t*3.1)*(1 if A else .3),.22*sin(t*2.3)),open=.12+.1*sn,eye=1.0-.25*sn+.3*pt,brow=-.25,arm=(.5+1.5*pt,.3),ear=.35*sn,lx=.3*sin(t*5),t=t)
        k=ss(.55,.72,t)*(1-ss(2.3,2.45,t));Q.at(0,1.05+.05*sin(t*3),3.28+.05*sin(t*4),1.15,k,.1*sin(t*3)) if k>.02 else Q.off()
        cam(t,1.50,lambda:LK((.25-t*.10,2.25,7.2-t*.30),(.16,2.12,.8),43,-.02+.02*t,focus=(0,2.0,1.1),f=4),lambda:LK((-.25+v*.10,2.2,6.0-v*.10),(.14,2.12,.9),40,.03-.02*v,focus=(-.3,2.1,1.1),f=3.5))
    return f
# 10 --- not this one
@shot(2.8)
def pack():
    S=top6(seed=9);n,P=ren6(lan=0);light6(1.0,620);W1=LT_(130,(-1.4,2.0,4.4),(-.4,1.9,.5),(1,.66,.34),.4);I=Imp();F,C=flask(None,1.15,'ต้น')
    def f(t,u):
        A=t<1.25;v=max(0,t-1.25);S['tick'](t);P.sway(t,.03,5);use(n,0,0,0,0);tags(1,n);mo=1.35*mv(101,t,.60)
        if A:
            sitn(n,t,x=-.35,z=.35);rot(n['root'],0,-.25,0);no=ss(.65,.9,t);pose(n,torso=(-.05,0,0),head=(-.05,.35*no,.05),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);both(n,.46,.50,.80);mlook(n,eye=1.1+.5*no,brow=-.6,browY=1.2,smile=-.2,mouth=.05+.1*no,lx=.95*no,ly=-.3*no);r=ss(.0,.4,t);I.set(1.85-.15*r,-.1,1.5,-.75,1.0,sq=1+.05*sin(t*9),lean=.25,hd=(-.02,0,.1*sin(t*5)),open=1,eye=.9,brow=.1,arm=(.9,1.1),ear=.2*sin(t*6),t=t);I.lick(lambda:V(W(.58,1.22+.07*sin(t*13),1.24)),ss(.25,.7,t),w=.08,sag=.18,tt=t)
        else:
            sn=ss(0,.14,v);sitn(n,t,x=-.55,z=.55);rot(n['root'],0,.05,0);pose(n,torso=(.08*sn,-.12*sn,-.06*sn),head=(.02-.08*sn,.22*(1-sn)+.08,-.05),legL=(-1.30,0,.24),knL=.45,legR=(-1.20,0,-.26),knR=.65);both(n,.30,.24,.90);mlook(n,eye=1.45,brow=.55,browY=.5,smile=-.35,mouth=max(mo,.05),lx=.5);j=bump(.10,.62,v);I.lick(None);I.set(1.25+.35*ss(.1,.6,v),-.1+1.35*j,.95,-.7,1.0,sq=1+.25*j,hd=(-.25*j,0,.25*sin(t*20)*j),open=1,eye=1.5,brow=-.5,arm=(2.4*ss(.08,.25,v),2.4*ss(.08,.25,v)),az=(.9,.9),leg=(.6*j,-.6*j),ear=.9*j,t=t)
        cam(t,1.25,lambda:LK((.75-t*.14,1.95,6.6-t*.28),(.42,1.62,.8),40,-.02+.02*t,focus=(.6,1.5,1.3),f=3.5),lambda:LK((.10-v*.10,2.05,6.9-v*.28),(.24,2.05,.8),43,.03-.03*v,focus=(-.3,2.0,1.3),f=3.5))
    def tk(t):
        if t<1.25:p=P.R.matrix_world@V((.60,-.10,.55));lie(F,Matrix.Translation(W(.52,1.30+.02*sin(t*5),1.05))@Matrix.Rotation(.10*sin(t*6),4,'Y')@Matrix.Scale(1.15,4))
        else:c=(n['armLH'].matrix_world.translation+n['armRH'].matrix_world.translation)/2;lie(F,Matrix.Translation(c+V((0,-.10,.10)))@Matrix.Rotation(.06*sin(t*25)*(t<1.9),4,'Y')@Matrix.Scale(1.15,4))
    LATE.append(tk);return f
# 11 --- all of them
@shot(2.4)
def all():
    S=top6(seed=9);n,P=ren6(lan=1);light6(.95,620);h=Horde(20);RE=LT_(0,(0,6,2),(0,2.6,-9),(1,.20,.14),2.0);HL=LT_(900,(0,4,2.4),(0,2.0,-8),(1,.62,.28),.8);RF=LT_(0,(.5,2.4,-3),(0,2.0,1.6),(1,.25,.18),1.0);R=random.Random(4);PP=[]
    for i in range(20):
        if i<12:a=(i%6-2.5);PP.append((a*1.55+R.uniform(-.3,.3),(.35 if i<6 else 1.5)+R.uniform(-.1,.2),(-4.6 if i<6 else -7.4)+R.uniform(-.3,.3)))
        else:a=(i-12-3.5);PP.append((a*1.35+R.uniform(-.3,.3),3.4+1.5*(1-abs(a)/4),-11.6))
    def f(t,u):
        S['tick'](t);P.sway(t,.04,5);use(n,0,0,0,PI+.25);pose(n,torso=(.02,0,0),head=(-.08,-.30*bump(.9,1.9,t),.0));bk=.45*ss(1.5,2.1,t);fst(n,-.15,1.5+bk,PI+.25,lead=.15);both(n,.30,.5,.7);mlook(n);tags(1,n)
        for i,(x,y,z) in enumerate(PP):k=ss(.30+.045*((i*7)%20),.46+.045*((i*7)%20),t);h.set(i,x,y+.35*bump(.30+.045*((i*7)%20),.60+.045*((i*7)%20),t),z,lerp(PI*(1 if i%2 else -1)*.95,-x*.07,k),t*.2+i,.12,1.15 if i<12 else 1.3)
        r=ss(.3,1.3,t);RE.data.energy=520*r;RF.data.energy=0
        LK((.55-.5*u,2.55+.15*u,8.6+.5*u),(.0,2.75+.25*u,-3),48,-.04+.05*u,focus=(0,2.4,-4),f=7)
    return f
