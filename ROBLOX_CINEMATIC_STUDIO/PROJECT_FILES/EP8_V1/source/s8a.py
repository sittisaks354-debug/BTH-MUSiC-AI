"""EP.8 part 1: a door that opens once more, a box that bites, a demon king with a loose tooth."""
from h8 import *
def rens(k=1):return 1.0
def lam(k):return .34+.95*k            # how far the lid goes when he talks
def sparkle(seed,n=18,c=(0xffe9a0,0xffffff)):return blocky.Cubes(n,.7,.9,c,seed,.035,5)
# 1 --- shut, and he still carries all of it
@shot(3.2)
def stuck():
    S=plaza(gz=-17);L=LR(rev=0,warm=300,tz=-14);n,P=ren6();PC=[Parcel7(i) for i in range(5)];S['gate'].op(0);T=Tueng();DS=DUST(40,1.6,(0xd8d0f0,0xffffff),.06,4);GW=LT_(420,(2.8,4.6,-12.6),(0,2.4,-16.4),(.86,.90,1),1.6);WM=LT_(160,(-1.8,1.9,-13.6),(0,2.0,-16),(1,.66,.34),.7);SW=[droplet() for _ in range(5)]
    def f(t,u):
        A=t<1.25;v=max(0,t-1.25);S['tick'](t);tags(0,n);P.sway(t,.02,9);pu=.5+.5*sin(t*5.2);jt=.012*sin(t*43)*pu;use(n,0,0,0,PI);mo=mv(141,t,.62)
        pose(n,torso=(.52+.05*pu if A else .26,0,jt),head=(-.30 if A else -.12,(.20*sin(t*3)) if A else -.45-.15*ss(0,.3,v),.06*sin(t*3)));y=.58;sl=(t*1.15)%1
        
        if A:pos(n['root'],0,y-.16,-15.95);rot(n['root'],0,PI,0);FS=lambda q:q/.72 if q<.72 else 1-ss(.72,1,q);foot(n,'L',(-.27,y+.02+.10*bump(.72,1,sl),-15.45+.34*FS(sl)),PI,.35);foot(n,'R',(.27,y+.02+.10*bump(.72,1,(sl+.5)%1),-15.45+.34*FS((sl+.5)%1)),PI,.35);hand(n,'L',(-.50,y+1.62,-16.92),(1,-.2,0));hand(n,'R',(.50,y+1.50,-16.92),(1,-.2,0))
        else:fst(n,-.10,-16.0,PI-1.25,lead=.12,y=y);hand(n,'L',(.15,y+1.45+.02*sin(t*9),-16.95),(1,-.2,0));hand(n,'R',lambda:T_(n,-.60,.22,.45)(),(1,-.3,-.3))
        mlook(n,eye=(.35 if pu>.5 else .8) if A else 1.15,brow=-.1 if A else .0,browY=.2+.8*ss(0,.3,v),smile=-.3 if A else -.1,mouth=.22+.1*pu if A else .10,lx=.5*ss(0,.3,v),ly=.1,wet=.0)
        PC[4].set(-2.5,0,-13.6,.35,0,0,1,.82);DS.tick(t*2%1.2,0,.45,-15.2,1.1);T.set(1.02,3.30+.05*sin(t*3)+1.2*(1-ss(-.1,.25,v)) if not A else -60,-16.45,.95,.95,mo,1-.9*bump(1.3,1.42,v),.25*sin(t*6),.05*sin(t*3),0,(.5,1.5+.2*sin(t*8)),1+.05*sin(t*9)*(mo>0))
        sh=.02*pu*sin(t*50)
        cam(t,1.25,lambda:LK((1.75-t*.25+sh,1.55+.10*t,-9.0-t*.30),(-.35+sh,3.15,-16.4),55,-.05+.04*t,focus=(0,2.2,-15.6),f=9),lambda:LK((3.35-v*.18,2.62,-13.15-v*.10),(.34,2.80,-16.05),48,.04-.025*v,focus=(.4,2.5,-15.6),f=6))
    def sweat(t):   # beads fly off both sides of his head, never across the face
        bpy.context.view_layer.update();M=n['head'].matrix_world
        for i,o in enumerate(SW):q=(t*1.3+i*.37)%1;c=-1 if i%2 else 1;o.location=M@V((c*(.66+.55*q),.05,.72+.55*q-1.25*q*q));o.scale=(1.5*min(1,q*6)*min(1,(1-q)*5),)*3
    LATE.append(lambda t:stack(PC[:4],t,n,(-9,)*4));LATE.append(sweat);return f
# 2 --- somebody will keep your things
@shot(2.8)
def place():
    S=nook(sign=1,king=0);revset(S['L']);L=LR(rev=1,tz=0);m=Mochi();n,P=ren6();PC=[Parcel7(i) for i in range(5)];SP=sparkle(3,26);W1=LT_(0,(-.8,2.2,.6),(0,2.2,3.6),(1,.72,.40),1.0);HL=LT_(300,(.2,4.0,-.2),(.1,.5,-1.2),(1,.78,.46),.5)
    def f(t,u):
        A=t<1.25;v=max(0,t-1.25);L.on(A,1 if A else 1.05);S['tick'](t,-1 if A else 3);P.sway(t,.03,6);mo=1.3*mv(142,t,.60);tags(0,n);use(n,0,0,0,PI);W1.data.energy=170*(not A);HL.data.energy=300*A
        pk=bump(.55,.95,t);m.set(.35,0,-1.3,-.12,op=.10*pk,eye=1,lx=.9*sin(t*9),arm=(-.12,-.12),sq=1+.02*pk);m.plain()
        if A:pose(n,torso=(.26,0,.02*sin(t*5)),head=(-.22,.12,.0));fst(n,1.75,2.7-.35*t,PI,lead=.18+.05*sin(t*6));both(n,.60,.35,.42);mlook(n)
        else:up=ss(.05,.25,v);pose(n,torso=(.20-.06*up,0,.02*sin(t*5)),head=(-.22,.05,.06*sin(t*6)));fst(n,0,3.2,PI,lead=.18);hand(n,'L',lambda:T_(n,.60,.35,.42)().lerp(T_(n,.44,.66,.80)(),up),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-.60,.35,.42)().lerp(T_(n,-.44,.66,.80)(),up),(1,-.3,-.2));mlook(n,eye=1.30,brow=.1,browY=1.2,smile=.9,mouth=max(mo,.06),ly=-.15);SP.tick(.2+v*1.2,0,2.5,2.4,1)
        if A:SP.tick(0,0,-60,0,1)
        PC[4].set((2.9 if A else -1.9),0,3.2,(0 if A else PI)+.2,0,0,1,.82)
        cam(t,1.25,lambda:LK((-.62+t*.22,1.85,9.9-t*.7),(-.16,1.75,-1),46,-.03+.03*t,focus=(.2,1.0,-1.1),f=7),lambda:LK((-.30+v*.16,2.05,-1.6+v*.30),(.0,2.75,3.2),42,.04-.03*v,focus=(0,2.2,2.8),f=4.5))
    LATE.append(lambda t:stack(PC[:4],t,n,(-9,)*4));return f
# 3 --- excuse me
@shot(2.4)
def open_():
    S=nook(sign=1,king=0);L=light8(tz=.3);F5=Five8(-2.75,-.6,.35);m=Mochi();n,P=ren6();G_=LT_(0,(.55,.6,.1),(.1,1.9,.5),(1,.70,.62),.35)
    def f(t,u):
        S['tick'](t);P.sway(t,.03,6);tags(0,n);op=ss(.35,1.05,t);q=ss(1.25,2.3,t);mo=1.3*mv(143,t,.60);use(n,0,0,0,1.1);pose(n,torso=(.16+.55*q,0,.02*sin(t*4)),head=(.12+.10*q,-.30*(1-q),.04*sin(t*5)));fst(n,-1.0,.62,1.05,lead=.14)
        m.set(.55,0,.0,-.16,op=.02+1.15*op,eye=.0,arm=(-.1,-.1),tong=-.3,brow=0,sq=1+.03*bump(1.3,1.7,t));m.plain()
        mlook(n,eye=1.05-.9*bump(.9,1.02,t),brow=.05,browY=.4,smile=.5,mouth=max(mo,.04),lx=.35,ly=-.5);f.op=op;G_.data.energy=70*op
        LK((1.15-t*.22,1.75+.16*t,5.0-t*.30),(-.36+.06*t,1.45,.2),48,-.04+.03*t,focus=(-.3,1.6,.6),f=5)
    def tk(t):pass
    def lidhand(_=0):return m.H.matrix_world@V((-.50,-MD-.06,.04))
    _f=f
    def g(t,u):_f(t,u);hand(n,'L',lidhand,(1,.1,-.3));hand(n,'R',lambda:T_(n,-.55,.30,.55)(),(1,-.3,-.2))
    return g
SHOTS['open']=SHOTS.pop('open');DURS['open']=DURS.pop('open')
def bitten(n,m,t,k,up=0,w=13):
    """his head is inside. k: how hard he struggles, up 0 standing .. 1 hanging in the air"""
    a=lerp(1.02,1.50,up);use(n,0,0,0,PI/2);rot(n['root'],a*up,PI/2,0,'YXZ');pose(n,torso=(.95*(1-up)+.06*sin(t*w)*k,.10*sin(t*w*.7)*k,.08*sin(t*w*.9)*k),head=(.15,0,0),legL=(-.10-.55*sin(t*w)*k*up,0,.12),knL=.35+.45*max(0,sin(t*w))*k,legR=(-.10+.55*sin(t*w)*k*up,0,-.12),knR=.35+.45*max(0,-sin(t*w))*k)
    hand(n,'L',lambda:T_(n,.95+.15*sin(t*w*1.1+1),.75+.55*sin(t*w+1)*k,.25+.35*sin(t*w*.8+2)*k)(),(1,-.1,-.3));hand(n,'R',lambda:T_(n,-1.02-.12*sin(t*w*1.1),.50+.30*sin(t*w)*k,-.80+.22*sin(t*w*.9)*k)(),(1,-.1,-.3))
    mlook(n)
# 4 --- it was not a box
@shot(2.6)
def chomp():
    S=nook(sign=1,king=0);L=light8(tz=.3);F5=Five8(-2.95,-1.3,.35);m=Mochi();n,P=ren6();DS=DUST(40,1.8,(0xffe2b0,0xffffff),.07,5);R_=Ring7(2,0xfff2d0,1.8,.02);HT=.36
    def f(t,u):
        A=t<1.0;v=max(0,t-1.0);S['tick'](t);P.sway(t,.14*(t>HT),15);tags(0,n);b=math.exp(-7*max(0,t-HT))*(t>HT);k=ss(HT,HT+.15,t)
        if A:
            m.set(.62,0,0,-.95,op=1.25*(1-ss(HT-.10,HT,t)**2)+.26*(t>HT)+.10*abs(sin(t*18))*k,eye=1.1*(t>HT),brow=.5,sq=1-.18*b*math.cos(t*30),arm=(.5*k,.5*k),arx=(.9*k,.9*k),tong=-.3,t=t)
            bitten(n,m,t,k,0);fst(n,-.9,.1,PI/2,lead=.16)
        else:
            up=ss(0,.30,v);m.set(.62,0,0,-1.15,op=.30+.10*abs(sin(t*17)),eye=1.0-.9*bump(.8,.92,v),brow=.55,lx=-.3,sq=1+.07*sin(t*26),tilt=-.10,arm=(.9,.9),arx=(1.3+.4*sin(t*9),1.3-.4*sin(t*9)),feet=(.16*sin(t*13),-.16*sin(t*13)),fl=(.12*max(0,sin(t*13)),.12*max(0,-sin(t*13))),tong=-.3,t=t,bounce=.05*abs(sin(t*13)),roll=.05*sin(t*13))
            bitten(n,m,t,1,up)
        if t<HT:m.plain()
        else:m.awake()
        bpy.context.view_layer.update();p=m.mouth();headto(n,(p.x,p.z+.10,-p.y+.0),1 if t>.22 else ss(0,.22,t));f.k=k
        R_.set(.2,1.35,.9,t,HT,.45,2.6);DS.tick(max(0,t-HT)*1.8,.2,1.0 if t>HT else -60,.3,1);sh=shk(t,HT,.13)
        cam(t,1.0,lambda:LK((1.75-t*.3+sh*.6,2.05+sh,5.4-t*.4),(-.20+sh*.5,1.30,.1),47,-.05+.03*t,focus=(.2,1.2,.3),f=6),lambda:LK((-.95+v*.28,1.5+.05*sin(v*7),6.0-v*.45),(-.22,1.30,.0),50,.07-.05*v,focus=(0,1.3,.2),f=7))
    return f
# 5 --- bigger on the inside
@shot(3.0)
def inside():
    B=belly();L=light8(.8,tz=0,warm=0);n=ren();belt(n);R=random.Random(4);inn=_rm('mo8i2',0x42206e,.75,emit=.20);w=_rm('mo8w',0xfffbee,.35,emit=.28);LP=(0xffd070,0xfff0c0,0xffa860);FR=[(inst(B['D'][i%3],0,0,0,0,0,0,R.uniform(.028,.060)),R.uniform(1.9,7.5),R.uniform(0,2*PI),R.uniform(1.2,12.5),R.uniform(.05,.14)*(1 if i%2 else -1)) for i in range(190)]
    tb(40,18,.8,inn,0,1.55-9,.55,.3);tb(40,20,.8,inn,0,3.62+10,.30,.3);[tb(18,6,.8,inn,q*(1.72+9),2.6,.4,.3) for q in(-1,1)];film.card(8,5,_rm('ou8',0x9fa8ff,1,emit=.9),0,2.6,-4.5)
    for i in range(7):x=-1.5+.5*i;tb(.40,.46,.30,w,x,1.62,.62,.12,None,taper=(.84,.9));tb(.40,.50,.30,w,x,3.50,.42,.12,None,taper=(.9,.72))
    GL=LT_(0,(.5,.9,3.6),(0,2.4,0),(1,.74,.42),1.0);G2=LT_(0,(-1.5,4.6,3.4),(0,2.4,0),(.78,.66,1),1.2)
    def f(t,u):
        A=t<1.15;v=max(0,t-1.15);B['tick'](t);mo=1.35*mv(144,t,.62);tags(0,n);use(n,0,0,0,0);pose(n,torso=(.20,0,.02*sin(t*3)),head=(-.16-.10*sin(t*1.6),.40*sin(t*1.5+.4),.05*sin(t*2)));pos(n['root'],0,.30,-.20);both(n,.62,.58,.62,(1,-.6,-.3));mlook(n,eye=1.3-1.1*bump(1.55,1.67,v),brow=.05,browY=1.1,smile=.45,mouth=max(mo,.12 if A else .05),lx=.5*sin(t*1.5+.4),ly=.45)
        for o,r,a,z,s_ in FR:q=a+s_*t;k=1 if not A else 1;pos(o,r*math.cos(q),2.5+.8*r*math.sin(q)+.1*sin(t*2+a*4),z if A else z*.35+.4);hide(o,(not A) and abs(r*math.cos(q))<1.0 and z*.35+.4>1.0)
        GL.data.energy=90 if A else 120;G2.data.energy=120
        cam(t,1.15,lambda:LK((-.9+t*.35,2.0,11.5-t*2.3),(.0,2.7,0),50,-.06+.05*t,focus=(0,2.6,0),f=12),lambda:LK((.34-v*.18,2.25,4.9-v*.35),(.0,2.58,0),42,.05-.035*v,focus=(0,2.5,.3),f=4.5))
    return f
# 6 --- ptoo
@shot(2.4)
def spit():
    S=nook(sign=1,king=0);L=light8(tz=.3);F5=Five8(-2.95,-1.3,.35);m=Mochi();n,P=ren6();DS=DUST(46,2.0,(0xbfe8ff,0xffffff),.06,5);D2=DUST(40,2.0,(0xd8d0f0,0xffffff),.09,6);R_=Ring7(2,0xfff2d0,1.8,.02);HT=.42;LD=1.28
    def f(t,u):
        A=t<1.10;v=max(0,t-1.10);S['tick'](t);P.sway(t,.10,12);tags(0,n);q=max(0,t-HT);b=math.exp(-6*q)*(q>0);pf=ss(0,HT-.06,t)*(t<HT)
        if A:
            m.set(.75,0,0,-.95,op=.16+1.0*ss(HT-.05,HT+.04,t)-.45*ss(HT+.3,HT+.6,t),eye=.45 if t<HT else 1.1,brow=.5,sq=1+.20*pf-.22*b*math.cos(q*18),tilt=-.16*pf+.22*b,arm=(.5,.5),arx=(.6,.6),tong=.9*b,hang=.3,t=t,blush=pf)
            bitten(n,m,t,1,1,16)
            if t<HT:p=m.mouth();headto(n,(p.x,p.z+.10,-p.y))
            else:p=m.mouth();headto(n,(p.x-5.2*q,p.z+.1+2.2*q-2.4*q*q,-p.y+1.7*q));
        else:
            lv=max(0,t-LD);d=max(0,1-v/.18);bo=.16*abs(sin(min(PI,lv*11)))*(lv>0)*math.exp(-3*lv);sitg(n,-.55,1.3,.15,t,.28);n['root'].location.z+=1.9*d*d+bo;n['root'].location.y-=0;rot(n['head'],.10*math.exp(-4*lv)*cos8(lv*16),.10*sin(t*3),.16*math.exp(-3*lv)*sin(lv*14));mlook(n,eye=1.35-1.1*bump(.55,.66,v)-1.1*bump(.75,.86,v),brow=-.1,browY=1.2,smile=-.1,mouth=.30-.2*ss(.3,.6,v),lx=.5*ss(.6,.9,v),ly=-.05)
            m.set(.95,0,-.9,-.35,op=.34+.14*abs(sin(t*9))*(v<.7),eye=1,brow=.55,lx=-.4,arm=(.3,.3),tong=.75*(1-ss(.5,.8,v)),hang=.6,t=t,tilt=-.05)
        DS.tick(q*1.9,-.1-1.8*q,1.2 if q>0 and A else -60,.6,1);D2.tick(max(0,t-LD)*2,-.55,.05 if t>LD else -60,1.3,1.1);R_.set(.1,1.2,.8,t,HT,.45,2.4);sh=shk(t,HT,.08)+shk(t,LD,.12)
        cam(t,1.10,lambda:LK((.35-t*.55+sh,1.6+sh,6.3+t*.2),(.20-t*.9,1.35,.1),49,.05-.04*t,focus=(.1,1.3,.3),f=7),lambda:LK((.50-v*.16+sh*.5,1.15+sh,6.3-v*.45),(.22,1.35,.2),45,-.04+.03*v,focus=(-.3,1.2,1.0),f=5.5))
    return f
cos8=math.cos
def sits(n,t,x=-.95,z=1.0,yaw=.55,back=.16):
    """he sits on the floor, face to face with the box"""
    sitg(n,x,z,yaw,t,back)
# 7 --- I am the king of the bottom of everything
@shot(3.4)
def king():
    S=nook(tx=-60);L=light8(.62,tz=.3);LE=[(o,o.data.energy) for o in L];m=Mochi();n,P=ren6();UP=LT_(0,(-1.15,.22,1.5),(.9,1.8,-4.0),(1,.42,.22),.06);RD=LT_(0,(.2,.3,2.6),(.3,1.2,-.8),(1,.30,.22),.5);DS=DUST(50,2.2,(0xffb060,0xffffff),.07,5);R_=Ring7(3,0xff8040,1.6,.02);DM=Demon8()
    def f(t,u):
        A=t<1.05;v=max(0,t-1.05);S['tick'](t);tags(0,n);mo=mv(145,t,.62);g=ss(.15,.95,t);sits(n,t,-1.25,2.2,2.55);rot(n['head'],-.10-.18*g,.08*sin(t*2),.0);mlook(n)
        if not A:gone(n)
        k=1.0+.20*g+.06*sin(t*3);m.set(.35,.0,-1.2,-.05,op=.30+.28*g+.85*mo+.05*sin(t*23)*g,eye=1.05,king=1 if t>.42 else 0,brow=.62,lx=-.2,arm=(lerp(.2,2.1,g),lerp(.2,2.1,g)),arx=(.3*sin(t*5),-.3*sin(t*5)),sc=k,tilt=-.10*g,roll=.05*sin(t*2.6),t=t,bounce=.10*g,tong=.5*g,hang=.35)
        [setattr(o.data,'energy',e*(1 if A else .62)) for o,e in LE];UP.data.energy=(420 if not A else 300)*g*(1+.10*sin(t*31));RD.data.energy=110*g;DM.set(.55,.1,(1.0+.75*g+.05*sin(t*4))*ss(.25,.6,t),t,.35+.9*mo,.55);DS.tick(t*1.3,.35,.1,-.8,1.2);R_.set(.35,.06,-1.2,t,.95,.9,5.5,flat=1)
        cam(t,1.05,lambda:LK((-1.9+t*.25,1.75,6.7-t*.35),(-.25,1.95,-1.5),48,-.05+.03*t,focus=(.2,1.1,-.6),f=6),lambda:LK((.02+v*.10,.72+.05*v,4.9-v*.50),(.18,2.25+.08*v,-2),53,.07-.045*v,focus=(.3,1.3,-.5),f=7))
    return f
# 8 --- and then his voice broke
@shot(2.8)
def voice():
    S=nook();L=light8(tz=.3);m=Mochi();n,P=ren6();UP=LT_(0,(.25,.30,5.4),(.3,2.0,-3.0),(1,.42,.26),.14);SP=sparkle(5,10)
    def f(t,u):
        A=t<1.65;v=max(0,t-1.65);S['tick'](t);tags(0,n);mo=mv(146,t,.62);br=ss(.62,.78,t);hd=ss(1.28,1.45,t)
        if A:gone(n);m.set(.25,0,-.6,-.06,op=.40+.95*mo,eye=1.0+.25*br-.3*hd,king=0 if t>.68 else 1,brow=lerp(.6,-.35,br),browY=.9*br,lx=lerp(-.2,.7*sin(t*9)*(1-hd)-.6*hd,br),ly=-.3*hd,arm=(lerp(2.0,.30,br),lerp(2.0,.30,br)),arx=(lerp(0,2.35*hd,br),lerp(0,2.35*hd,br)),sc=lerp(1.18,1.0,ss(.62,.9,t)),blush=hd,sq=1-.10*bump(.64,.86,t),t=t,tong=-.2)
        else:sits(n,t,-.25,.9,.10);rot(n['head'],-.06,.10*sin(t*2),.24*ss(.35,.6,v));mlook(n,eye=1.15-1.05*bump(.10,.22,v)-1.05*bump(.30,.42,v),brow=.0,browY=.9,smile=.05,mouth=0,lx=.15);m.set(.25,-60,-.6)
        UP.data.energy=2200*(1-br)*A
        cam(t,1.65,lambda:LK((.02+t*.10,.95+.08*t,4.3-t*.32),(.22,1.12+.14*(1-br),-.6),43,.05-.04*t,focus=(.25,1.0,.0),f=5),lambda:LK((.10-v*.14,1.28,4.9-v*.34),(-.22,1.42,.9),40,-.04+.03*v,focus=(-.25,1.4,1.2),f=4.5))
    return f
# 9 --- tick
@shot(2.8)
def tooth():
    S=nook();L=light8(tz=.3);m=Mochi();n,P=ren6();TT=empty();tb(.19,.22,.11,_rm('mo8w',0xfffbee,.35,emit=.28),0,.03,0,.05,TT,taper=(.86,.9));DS=DUST(12,.5,(0xffffff,0xffe2b0),.03,4);R_=Ring7(1,0xffffff,1.6,.02);P0=.62
    def f(t,u):
        A=t<1.35;v=max(0,t-1.35);S['tick'](t);tags(0,n);mo=1.3*mv(147,t,.60);w=.5*sin(t*34)*ss(.05,.5,t)*(t<P0);q=max(0,t-P0);m.gap(1)
        if A:
            gone(n);m.set(0,0,0,-.10,op=.34,eye=1.1,brow=-.2,browY=.5*ss(.6,.8,t),lx=.35,ly=-.9*ss(.2,.5,t),arm=(.3,.3),tong=-.2,t=t,tilt=.10*ss(P0,P0+.3,t));p=m.B.matrix_world@V((.25,-(MD/2-.075),m.y0+MH+.01));x,y,z=p.x,p.z,-p.y
            if t<P0:pos(TT,x,y,z);rot(TT,0,0,w)
            else:
                z2=z+.85*q;y2=y+1.1*q-4.9*q*q*1.1;fl=.06
                if y2<fl:h=q-.58;y2=fl+.17*abs(sin(min(PI,max(0,h)*9)))*(h<.36)
                pos(TT,x+.20*min(q,.8),y2,z2 if q<.9 else z+.76);rot(TT,7*min(q,.62),0,5*min(q,.62)+.0)
        else:
            sits(n,t,-.66,1.0,.62);up=ss(.05,.32,v);hand(n,'L',lambda:n['root'].matrix_world@V((.72,-.42+0*up,.80)) if 0 else T_(n,.62,.25,.62)().lerp(T_(n,.50,.50,1.02)(),up),(1,-.3,-.3));hand(n,'R',lambda:T_(n,-.55,.15,.55)(),(1,-.3,-.3));rot(n['head'],-.02,.12,.08*sin(t*3));mlook(n,eye=1.1-.9*bump(.9,1.02,v),brow=-.15,browY=.6,smile=.35,mouth=max(mo,.03),lx=.45,ly=-.10);m.set(.95,0,-.15,-.50,op=.36,eye=1.15,brow=-.45,browY=.7,lx=-.75,ly=.05,arm=(.5,.5),arx=(.5+.3*sin(t*14),.5-.3*sin(t*14)),blush=.9,t=t,tong=-.2,sq=1+.02*sin(t*9))
        f.A=A;DS.tick(max(0,q-.58)*2,.25,.05 if q>.58 and A else -60,1.35,1);R_.set(.3,.06,1.35,t,P0+.58,.5,.7,flat=1)
        cam(t,1.35,lambda:LK((.30-t*.10,1.20-.10*ss(.6,1.1,t),3.9-t*.20),(.10,1.0-.34*ss(P0,1.15,t),.3),38,-.03+.02*t,focus=(.15,.9,.6),f=4),lambda:LK((.46-v*.20,1.50,6.2-v*.32),(.12,1.24,.3),45,.04-.03*v,focus=(-.2,1.2,1.1),f=5))
    def tk(t):
        if f.A:return
        h=n['armLH'].matrix_world;bpy.context.view_layer.update();p=n['armLH'].matrix_world.translation;pos(TT,p.x,p.z+.30,-p.y+.04);rot(TT,0,t*1.2,.10*sin(t*5))
    LATE.append(tk);return f
# 10 --- why are you not afraid
@shot(2.6)
def fear():
    S=nook();L=light8(tz=.3);m=Mochi();m.gap();n,P=ren6();DS=DUST(18,1.0,(0xd8d0f0,0xffffff),.05,4);ST=steam(12)
    def f(t,u):
        A=t<1.55;v=max(0,t-1.55);S['tick'](t);tags(0,n);mo=mv(148,t,.62);j=abs(sin(t*9.5))
        if A:gone(n);m.set(.05,0,-.1,-.05,op=.40+.95*mo,eye=1.15,brow=.55,browY=.3,lx=-.1,arm=(1.2+.8*sin(t*19),1.2-.8*sin(t*19)),arx=(.4,.4),bounce=.26*j,fl=(.20*j,.20*j),sq=1+.10*(j-.5),t=t,tilt=.10,tong=-.1);DS.tick((t*3.0)%1,.05,0,.3,1);ST(t,.05,1.30,-.3,.75,.8*ss(.3,.6,t))
        else:sits(n,t,-.20,.9,.08);hand(n,'R',lambda:T_(n,-.16,.98,.72)(),(1,-.5,-.3));rot(n['head'],-.16,.14,.14);mlook(n,eye=1.0-.9*bump(.45,.57,v),brow=-.05,browY=.8,smile=.15,mouth=0,lx=.5*sin(v*2.5+.6),ly=.7);m.set(0,-60,0);DS.tick(0,0,-60,0,1);ST(0,0,-60,0,1,0)
        cam(t,1.55,lambda:LK((.28-t*.14,.95,4.25-t*.25),(.05,1.05+.05*j,-.1),44,.05-.04*t,focus=(.05,1.0,.5),f=5),lambda:LK((.12-v*.12,1.32,4.8-v*.34),(-.18,1.46,.9),40,-.04+.03*v,focus=(-.2,1.4,1.2),f=4.5))
    return f
