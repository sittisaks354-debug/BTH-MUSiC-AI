"""EP.6 third part: down the mountain on a trunk called boss."""
from s6b import *
from world5 import _rm
def surf(n,C,x,z,S,t,yaw=0,lean=0,cr=.7,y=0,dz=-.15,lead=.42,on=1):
    """he rides the trunk, knees soft"""
    Y=S['Y'];a=S['ang'];ride(n,C,x,z,Y,a,t,yaw,lean,y);b=Y(z)+y+1.06;s,c=math.sin(yaw),math.cos(yaw)
    if on:fst(n,x+dz*s,z+dz*c,yaw+.28,lead=lead,y=b+.02);r=n['root'].location;r.z-=.30*cr;r.x+=lean*-.5
    return b
def chase(S,h,w,t,z,wz=8.5,x=0,n=12,hz=4.6,sc=1.15,**k):
    """wolf and horde behind him on the same road"""
    Y=S['Y'];w.gallop(x,Y(z-wz),z-wz,-x*.04,t,sc=sc,f=1.9,gp=S['ang']*.75,**k) if w else None
    for i in range(n):r=i//6;c=(i%6-2.5)*1.25+.5*(r%2)+.2*sin(t*3+i);d=hz+1.9*r+.5*sin(t*2.2+i*1.7);h.set(i,c*(1.0 if r else 1.25),Y(z-d)-.05,z-d,-c*.04,t,1,1.05,.25)
def wind(seed=3,c=(0xc8c0ff,0xffe2b0,0xa8d8ff)):
    """paper that rushes past"""
    R=random.Random(seed);m=[_rm('wn%x'%q,q,.6,emit=.25) for q in c];L=[(tb(.20,.28,.012,m[i%3],0,0,0,.004),R.uniform(-4.2,4.2),R.uniform(.4,5.5),R.uniform(0,14),R.uniform(5,9),R.uniform(-3,3)) for i in range(26)]
    def f(t,z,Y):
        for o,x,y,p,v,r in L:q=(p+v*t)%14;zz=z+6.5-q;pos(o,x*(1+.1*abs(x)) if abs(x)>1.5 else x+2.2*(1 if x>0 else -1),Y(zz)+y,zz);rot(o,r*t,t*r*.7,r)
    return f
def speed(t,v0=7.5,a=1.2):return v0*t+.5*a*t*t
# 19 --- make way please
@shot(2.6)
def case():
    S=slope(seed=8);n,P=ren6();light6(1,620);C=Case();w=Wolf();h=Horde(12);WN=wind();DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);LN=LT_(0,(0,0,0),(0,1,0),(1,.62,.28),.35)
    def f(t,u):
        Y=S['Y'];z=-19+3.6*t+2.6*t*t;S['tick'](t,z);mo=1.35*mv(107,t,.60);j=ss(.50,.88,t);P.sway(t,.10,10);WN(t,z,Y);use(n,0,0,0,0);tags(1,n);C.roll(z*1.0);wb=.03*sin(t*23)
        if t<.88:
            d=z+19;pose(n,torso=(0,0,0),head=(-.10,.12*sin(t*6),0));run(n,0,-19-1.75*(1-j)-.1,0,d,L=.95,y=0,lean=.36*(1-j),arms=0);r=n['root'].location;zz=z-1.85*(1-j)-.15;r.z=Y(zz)+1.10*j+.85*math.sin(PI*j)*(t>.5)-.12;r.y=-zz;n['_ik'][:]=[] if 0 else n['_ik'];[foot(n,sd,(q*.26,Y(zz)+1.10*j+.85*math.sin(PI*j)*(t>.5)+.25*math.sin(PI*j)+.20*max(0,sin(d*3.3+q*1.5))*(1-j),zz+.4*q*(1-j)*sin(d*3.3)+.25*q*j),0,.2) for sd,q in(('L',1),('R',-1))] if t>.50 else None;ride(n,C,0,z,Y,S['ang'],t,0,wb)
            [hand(n,sd,lambda q=q:C.G.matrix_world@V((q*.55,1.16,.98)),(1,-.3,-.2)) for sd,q in(('L',1),('R',-1))] if t<.5 else both(n,.95,.75,.3)
        else:k=bump(.88,1.25,t);surf(n,C,0,z,S,t,0,wb,cr=.6+1.1*k);pose(n,torso=(.22+.15*k,0,wb*2),head=(-.16-.10*k,.10*sin(t*5),.0));both(n,1.05,.80+.12*sin(t*9),.25)
        mlook(n,eye=1.35,brow=-.3,browY=1.0,smile=-.1,mouth=max(mo,.12 if t>.5 else .05));chase(S,h,w,t,z,wz=10.5,x=.8,jaw=.5+.2*sin(t*9));DS.tick(t*1.5,0,Y(z-1.2),z-1.2,1)
        LK((1.0-.5*u,Y(z)+2.5-.2*u,z+8.6-.6*u),(.05,Y(z)+2.75,z-1.2),44,-.06+.07*u,focus=(0,Y(z)+2,z),f=5)
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)));LN.data.energy=46
    LATE.append(tk);return f
# 20 --- the whole mountain is after him
@shot(3.2)
def slide():
    S=slope(seed=9,z0=-44,z1=18);n,P=ren6();light6(1,620);C=Case();w=Wolf();h=Horde(18);WN=wind(5);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35)
    def f(t,u):
        Y=S['Y'];A=t<1.60;v=max(0,t-1.60);z=-20+speed(t,7.0);x=.45*sin(t*2.6);S['tick'](t,z);P.sway(t,.12,11);WN(t,z,Y);use(n,0,0,0,0);tags(1,n);C.roll(z);ln=-.10*math.cos(t*2.6)+.02*sin(t*31);lb=ss(.15,.45,v)*(1-ss(1.25,1.5,v));yw=.10*math.cos(t*2.6);hop=.35*bump(.55,.95,t)
        surf(n,C,x,z,S,t,yw,ln,cr=.75-.5*hop,y=hop);pose(n,torso=(.24,0,ln*1.5),head=(-.14-.06*lb,.80*lb+.08*sin(t*5),-.05));both(n,1.02,.85+.14*sin(t*10),.20);mlook(n,eye=1.45,brow=-.7,browY=1.2,smile=-.40,mouth=.14+.14*ss(.5,.7,v)*(1-ss(1.2,1.4,v))+.03*sin(t*12),lx=.9*lb)
        sn=ss(.62,.74,v);chase(S,h,w,t,z,wz=(8.6 if A else 7.9-1.0*ss(.1,.6,v)+.6*ss(.8,1.3,v)),x=(.6 if A else 1.30),n=18,jaw=(.35+.25*sin(t*8)) if A else .75*(1-sn)+.05);DS.tick(t*1.5,x,Y(z-1.2),z-1.2,1)
        cam(t,1.60,lambda:LK((-1.8+t*.5,Y(z)+2.2,z+10.6-t*.5),(.15,Y(z)+3.5,z-2.5),48,.07-.06*t,focus=(0,Y(z)+2,z),f=7),lambda:LK((-.55+v*.25,Y(z)+2.55,z+6.5-v*.25),(.35,Y(z)+3.75,z-1),46,-.06+.05*v,focus=(x,Y(z)+3,z),f=4.5))
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
# 21 --- keep left, keep right
@shot(3.0)
def lean():
    S=slope(seed=10,z0=-46,z1=20,w=3.8);n,P=ren6();light6(1,620);C=Case();h=Horde(12);WN=wind(6);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);L=S['L'];Y=S['Y'];T0=(.95,1.75,2.50);Z=lambda t:-20+speed(t,7.5);OB=[]
    for i,(t0,k,s) in enumerate(zip(T0,(7,5,0),(2.6,2.5,2.4))):z=Z(t0);o=inst(L[k%len(L)],((-1)**(i+1))*-.95,Y(z)-.1,z,S['ang'],.25*(-1)**i,0,s);OB.append((o,z,((-1)**(i+1))*-.95))
    WV=lambda t:sum(((-1)**i)*-1.35*bump(a-.62,a+.50,t) for i,a in enumerate(T0))
    def f(t,u):
        A=t<1.55;v=max(0,t-1.55);z=Z(t);x=WV(t);dx=(WV(t+.03)-WV(t-.03))/.06;S['tick'](t,z);P.sway(t,.14,11);WN(t,z,Y);mo=1.35*mv(108,t,.60);use(n,0,0,0,0);tags(1,n);C.roll(z);ln=-.16*max(-1.6,min(1.6,dx*.45));yw=.10*max(-2,min(2,dx*.45));surf(n,C,x,z,S,t,yw,ln,cr=.9);pose(n,torso=(.22,0,ln*2.2),head=(-.14,.10*sin(t*4),-ln*1.2));q=max(-1,min(1,dx*.5));hand(n,'L',lambda:T_(n,1.05,.85+.55*q,.25)(),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-1.05,.85-.55*q,.25)(),(1,-.3,-.2));mlook(n,eye=1.35,brow=-.2,browY=.9,smile=.05,mouth=max(mo,.13),lx=.5*q)
        for i in range(12):
            r=i//6;c=(i%6-2.5)*1.30+.3*sin(t*3+i);d=4.4+1.8*r+.5*sin(t*2.2+i);zz=z-d;up=0;tl=.25
            for o,oz,ox in OB:
                e=zz-oz
                if abs(c-ox)<.95 and e>-1.0:k=min(1.6,(e+1.0)*.25);up=2.6*k-1.9*k*k;tl=.25-3.2*k;c+=.9*k*(1 if c>ox else -1);zz=oz-1.0+(e+1.0)*.55
            h.set(i,c,Y(zz)-.05+max(0,up),zz,-c*.04,t,.9,1.05,tl)
        for o,oz,ox in OB:k=bump(oz+4.3,oz+6.2,z) ;rot(o,S['ang']-.15*k,.25,.20*k*sin(t*20))
        DS.tick(t*1.5,x,Y(z-1.2),z-1.2,1)
        cam(t,1.55,lambda:LK((.25-t*.15,Y(z)+2.75,z+9.3-t*.5),(.0,Y(z)+2.05,z-1),47,-.04+.05*t,focus=(0,Y(z)+2,z),f=6),lambda:LK((-2.2+v*.5,Y(z)+2.3,z+7.8-v*.3),(.10,Y(z)+2.1,z-.8),46,.07-.05*v,focus=(x,Y(z)+2,z),f=5))
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
# 22 --- the shoe wants to fly
@shot(2.8)
def lost():
    S=slope(seed=9,z0=-44,z1=18);n,P=ren6();light6(1,620);C=Case();w=Wolf();h=Horde(10);WN=wind(7);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);SH,T=shoe6();Y=S['Y'];Z=lambda t:-20+speed(t,7.2);T1=1.95
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);z=Z(t);x=.25*sin(t*2.6);S['tick'](t,z);P.sway(t,.12,11);WN(t,z,Y);use(n,0,0,0,0);C.roll(z);b=bump(.12,.42,t);ld=ss(T1,T1+.07,t);dn=ss(2.25,2.5,t);surf(n,C,x,z,S,t,0,.02*sin(t*31),cr=.6+.5*b+.3*bump(T1,T1+.25,t),y=.28*bump(.10,.40,t));up=ss(.42,.60,t)*(1-ld);pose(n,torso=(.16-.16*up,0,.06*sin(t*9)*up),head=(-.10-.34*up+.10*ld-.04*dn,.10*sin(t*6)*up,.10*up-.10*ld));tags(1 if t<.5 else 0,n)
        hand(n,'L',lambda:T_(n,.95,.80,.25)().lerp(T_(n,.48+.15*sin(t*9),2.15,.35)(),up),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-.95,.80,.25)().lerp(T_(n,-.48+.15*sin(t*9),2.15,.35)(),up),(1,-.3,-.2));mlook(n,eye=1.5-.35*ld,brow=-.8+.8*ld,browY=1.4-.9*ld,smile=-.4+.9*dn,mouth=.06+.20*up*(1-ld)+.05*dn,ly=.9*up+.5*ld*(1-dn),nob=1);chase(S,h,w,t,z,wz=10.5,x=.8,n=10,jaw=.5+.2*sin(t*9));DS.tick(t*1.5,x,Y(z-1.2),z-1.2,1)
        cam(t,1.45,lambda:LK((.9-t*.35,Y(z)+2.5,z+8.3-t*.4),(.05,Y(z)+3.55,z-.8),45,-.05+.05*t,focus=(0,Y(z)+2.8,z),f=5),lambda:LK((-.35+v*.15,Y(z)+3.25,z+6.2-v*.35),(.02,Y(z)+3.55,z-.4),40,.04-.04*v,focus=(0,Y(z)+3.1,z),f=3.5))
    def tk(t):
        H=n['head'].matrix_world;top=H@V((0,-.02,1.02));pk=P.R.matrix_world@V((.30,-.1,1.45))
        if t<.30:M=Matrix.Translation(pk)@Matrix.Rotation(.3,4,'X')
        elif t<T1:q=(t-.30)/(T1-.30);p=pk.lerp(top,q)+V((.25*math.sin(PI*q),0,2.1*4*q*(1-q)*.62));M=Matrix.Translation(p)@Matrix.Rotation(-.15+6.283*q*1.0,4,'X')@Matrix.Rotation(.8*(1-q),4,'Z')
        else:e=t-T1;M=H@Matrix.Translation((0,-.10,1.16+.10*abs(math.sin(e*14))*math.exp(-e*7)))@Matrix.Rotation(.55,4,'Z')@Matrix.Rotation(.10*math.exp(-e*5)*sin(e*20)-.05,4,'X')
        lie(SH,M@Matrix.Scale(.95,4));rot(T,-.1,.0,.5*sin(t*9));pos(T,.10,.34,.0)
    LATE.append(tk);return f
# 23 --- the road is finished
def gorge(end=0,side=0,seed=9):
    """the cliff where the road stops. mist far below"""
    S=slope(seed=seed,z0=-34,z1=end,end=end,w=3.0);m=pbr('glw','rock_wall_10',2.6,0x8a80c0,val=1.2,world=1,mix=.40);tb(30,26,4,lift(m,0x5a50a8,.14),0,S['Y'](end)-13.3,end-2.0,.3);R=random.Random(4);L=S['L'];ye=S['Y'](end);lm=lift(pbr('glw2','rock_wall_10',1.6,0xa098d8,val=1.2,world=1,mix=.35),0x6a5ab8,.14)
    for i in range(26):x=R.uniform(-8,8);y=ye-.9-i*.42;w_=R.uniform(.8,2.6);tb(w_,R.uniform(.25,.6),R.uniform(.5,1.3),lm,x,y,end+.05,.10,None,0,R.uniform(-.2,.2),R.uniform(-.12,.12));i%2==0 and abs(x)>.9 and inst(L[R.randrange(len(L))],x+R.uniform(-.2,.2),y+.2,end+.35,0,R.uniform(-.5,.5),R.uniform(-.15,.15),R.uniform(.7,.95))
    rp=pbr('rop5','fabric_leather_02',.25,0xc8a468,nor=2.2,val=1.25);[ttube([(x,ye+.1,end-.4),(x+.05,ye-.05,end+.12),(x+.02,ye-1.6,end+.25),(x+.12,ye-2.8-.5*k,end+.22)],1,rp,None,.035) for k,x in enumerate((-2.5,1.9,3.1))]
    fog=blocky.Cubes(40,9,5,(0x8078d8,0xa8a0f0,0xc8c0ff),6,.30,.4);o=S['tick'];yb=S['Y'](end)-9
    S['tick']=lambda t,z=0,k=1:(o(t,z,k),fog.tick(t*.25,0,yb,end+6,1));return S
@shot(2.4)
def end():
    S=gorge(0);n,P=ren6();light6(1,620);C=Case();w=Wolf();h=Horde(12);WN=wind(8);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);Y=S['Y'];LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);TE=1.62
    def f(t,u):
        z=-13.2+7.0*t+.7*t*t;z_=min(z,-.6)+max(0,z+.6)*.80;e=max(0,t-TE);y=(Y(-.6)-Y(z_)) if z_>-.6 else 0;y+=(1.1*e-2.6*e*e);S['tick'](t,z_);P.sway(t,.12,11);WN(t,min(z_,-6),Y);mo=1.4*mv(109,t,.62);use(n,0,0,0,0);tags(1,n);C.roll(z);br=ss(.55,.8,t);surf(n,C,0,z_,S,t,0,.02*sin(t*31),cr=.75,y=y);C.G.rotation_euler;pose(n,torso=(.20-.42*br,0,.04*sin(t*17)*br),head=(-.10+.10*br,.10*sin(t*6)*(1-br),0));hand(n,'L',lambda:T_(n,.95,.80,.25)().lerp(T_(n,1.15,1.35+.25*sin(t*18),.10)(),br),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-.95,.80,.25)().lerp(T_(n,-1.15,1.35-.25*sin(t*18),.10)(),br),(1,-.3,-.2));mlook(n,eye=1.3+.35*br,brow=-.5-.3*br,browY=1.0+.4*br,smile=-.4,mouth=max(mo,.10+.10*br),ly=-.4*br);chase(S,h,w,t,min(z_,0),wz=9.5,x=.9,n=12,jaw=.5+.2*sin(t*9));DS.tick(t*1.5,0,Y(min(z_,0)-1.2),min(z_,0)-1.2,1)
        LK((1.5-.7*u,-1.4+.5*u,11.2+1.2*u),(.1,lerp(3.2,1.9,ss(.9,1.7,t)),-3),50,-.09+.08*u,focus=(0,Y(z_)+1.8,z_),f=7)
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
# 24 --- an umbrella
@shot(3.2)
def glide():
    S=gorge(0);n,P=ren6();light6(1.05,640,tz=5);C=Case();w=Wolf();h=Horde(12);Y=S['Y'];B0=baked_b(.10);B1=baked_b(1);LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);SP=blocky.Cubes(40,1.2,3.0,(0xffe08a,0xffffff,0xff9ab0),3,.05,6)
    def f(t,u):
        A=t<1.45;v=max(0,t-1.45);op=ss(.42,.60,t);z=3.2+2.6*t;yc=-.9-1.9*t*(t<.5)-.95*(t>=.5)+.9*ss(.5,1.1,t)+.10*sin(t*2.4)+.25*v;S['tick'](t,0);P.sway(t,.10,6);mo=1.35*mv(110,t,.60);sw=.10*sin(t*2.2);use(n,0,0,0,0);tags(1 if t<.40 else 0,n)
        pos(C.G,0,yc-1.06,z);rot(C.G,.05*sin(t*2),.15*sin(t*1.3),sw*.8);C.roll(t*2);fst(n,0,z-.1,.10,lead=.35,y=yc);n['root'].location.z-=.16;jo=ss(1.5,1.9,t);pose(n,torso=(.02,0,sw),head=(-.22*(1-jo)*op+.04,.22*sin(t*1.9)*jo,-sw));hand(n,'R',lambda:T_(n,-.30,.95,.72)().lerp(T_(n,-.80,1.42,.42)(),op),(1,-.4,-.3));hand(n,'L',lambda:T_(n,.95,.85,.25)().lerp(T_(n,1.12,1.10+.18*sin(t*4),.10)(),jo),(1,-.3,-.2));mlook(n,eye=1.5-.25*jo,brow=-.7+.5*jo,browY=1.3-.4*jo,smile=-.35+.95*jo,mouth=max(mo,.10*(1-jo)),ly=.5*(1-jo)*op)
        SP.tick(max(0,t-.45)*1.2,0,yc+3.6 if t>.45 else -60,z,1);chase(S,h,None,t,-.2,n=12,hz=1.2);[h.set(i,(i-2.5)*1.1,-.1,-.9,0,t,.25,1.05,.25) for i in range(6)];w.set(.6,Y(-6.5),-6.5,0,1.15,neck=(.45,0),hd=(.30,.1*sin(t*2),0),jaw=.35+.2*sin(t*7),t=t)
        cam(t,1.45,lambda:LK((1.7-t*.5,yc+1.5,z+10.6-t*.5),(.0,yc+2.55,z-1),47,-.05+.05*t,focus=(0,yc+2,z),f=6),lambda:LK((-.7+v*.25,yc+1.9,z+7.4-v*.35),(-.05,yc+2.75,z-.5),44,.04-.03*v,focus=(0,yc+2,z),f=4.5))
    def tk(t):
        b=n['armRH'].matrix_world.translation;k=ss(.42,.56,t);M=Matrix.Translation(b+V((0,-.04,0)))@Matrix.Rotation(.07*sin(t*2.2)+.10,4,'Y')@Matrix.Rotation(-.16,4,'X')@Matrix.Translation(V((0,0,.80 if t>.42 else .58)));lie(B0,M@Matrix.Scale(.001 if k>.5 else 1,4));lie(B1,M@Matrix.Scale((.45+.55*k+.10*bump(.56,.85,t)) if k>.5 else .001,4));p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
def baked_b(op):
    G=empty();brolly(0xe0483a,op,G);return G
# 25 --- it rains small monsters
@shot(2.6)
def rain():
    S=gorge(0);light6(1.05,640,tz=3);w=Wolf();h=Horde(20);Y=S['Y'];R=random.Random(5);PP=[(R.uniform(-3.6,3.6),.05+i*.078+R.uniform(-.03,.03),R.uniform(1.6,3.4),R.uniform(-3,3)) for i in range(20)];MF=LT_(500,(-4,7,8),(0,4,0),(.74,.70,1),2.5);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.12,6);TL=1.25
    def f(t,u):
        S['tick'](t,0);q=max(0,t-TL);k=min(1,q/1.15)
        for i,(x,t0,vz,r) in enumerate(PP):
            e=t-t0-.35;h.set(i,x+(.2*r*e if e>0 else 0),(Y(-3.5+3.5*min(1,max(0,t-t0)/.35)) -.05 if e<=0 else 1.6*e-5.2*e*e),(-3.5+3.5*min(1,max(0,(t-t0)/.35)) if e<=0 else vz*e),.2*r*max(0,e),t+i,1 if e<=0 else .25,1.1,.25 if e<=0 else 2.2*e,r*max(0,e)*.8,min(1,max(0,e)*3))
        L=((1.25,.2,0),(1.05,.35,0),(-1.0,.35,.2),(-1.15,.2,.2));cr=ss(.95,1.2,t)*(1-ss(1.25,1.4,t))
        if t<TL:w.gallop(.5,Y(-9+6.6*min(1,t/TL))-.3*cr,-9+6.6*t/TL,0,t,sc=1.2,f=1.9,gp=.18,jaw=.5)
        else:w.set(.5-.3*k,.5+3.0*k-1.0*k*k,-2.4+11.5*k,.0,1.2,pitch=-.32+.45*k,neck=(.10,0),hd=(.06,0,0),jaw=.72,eye=1.15,legs=L,ear=1,tail=(.2,.1),t=t)
        DS.tick(max(0,t-TL)*1.4,.5,.6 if t>TL else -60,-1.8,1.5)
        LK((1.5-.9*u,-.55-.3*u,12.8),(.1,3.1+2.0*ss(1.3,2.2,t),-2),54,-.07+.08*u,focus=(0,2,0),f=9)
    return f
# 26 --- a little farther, boss
def flat6(seed=14,ang=.055):return slope(ang=ang,seed=seed,z0=-36,z1=16,w=3.3)
@shot(3.2)
def wheel():
    S=flat6();n,P=ren6();light6(1,620);C=Case();w=Wolf();WN=wind(9);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);Y=S['Y'];SP=blocky.Cubes(30,.5,2.2,(0xffc040,0xffffff),3,.045,6);Z=lambda t:-12+4.6*t;LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);h=Horde(6)
    def f(t,u):
        A=t<1.60;v=max(0,t-1.60);z=Z(t);S['tick'](t,z);P.sway(t,.10,9);WN(t*.7,z,Y);mo=1.3*mv(111,t,.58);use(n,0,0,0,0);tags(1,n);off=t>.62;C.roll(z,3 if off else -1);wb=.05*sin(t*19)*off;tl=.13*ss(.62,.74,t)+wb
        if off:q=t-.62;pos(C.W[3],.70+2.0*q,.20+abs(1.5*math.sin(q*4.4))*math.exp(-q*1.0),.78+1.7*q);rot(C.W[3],q*12,.5*q,-.9*q)
        SP.tick(max(0,t-.62)*1.6,.8,Y(z)+.25 if off and t<2.2 else -60,z+.8,1);hop=.25*bump(.55,.85,t);bt=ss(1.15,1.45,t);surf(n,C,0,z,S,t,0,-tl,cr=.4+.9*bt,y=hop);pt=abs(sin(t*9))*bt*(1-ss(2.5,2.7,t));pose(n,torso=(.10+.46*bt,-.25*bt,0),head=(-.05-.18*bt,.25*bt,.06*sin(t*5)));hand(n,'L',lambda:T_(n,.95,.80,.25)().lerp(C.G.matrix_world@V((.55,-.62,1.16+.16*pt)),bt),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-.95,.90+.1*sin(t*9),.10)(),(1,-.3,-.2));mlook(n,eye=1.35-.25*bt,brow=-.5,browY=1.1,smile=-.3+.65*bt,mouth=max(mo,.10*(1-bt)),ly=-.6*ss(.6,.8,t),lx=.3*ss(.6,.8,t))
        ld=ss(.0,.35,v);w.gallop(1.75,Y(z-9.5)+2.2*(1-ld),z-9.5+.6*v,0,t,sc=1.15,f=1.8,jaw=.45) if not A else pos(w.G,0,-80,0);DS.tick(t*1.5,0,Y(z-1.2),z-1.2,1);[h.off(i) for i in range(6)]
        cam(t,1.60,lambda:LK((2.1-t*.3,Y(z)+1.35,z+7.9-t*.3),(.20,Y(z)+1.75,z),45,-.07+.05*t,focus=(0,Y(z)+1.6,z),f=5),lambda:LK((-.65+v*.25,Y(z)+1.95,z+7.2-v*.3),(.15,Y(z)+2.55,z-1),44,.05-.04*v,focus=(0,Y(z)+2,z),f=4.5))
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
# 27 --- it is over there
@shot(3.0)
def decoy():
    S=flat6(15);n,P=ren6();light6(1,620);C=Case();w=Wolf();h=Horde(12);DS=DUST(36,5,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.10,6);Y=S['Y'];L=S['L'];BX=inst(L[7%len(L)],s=.62);Z=lambda t:-9+3.6*t;Q=Num(['?'],1.3,0xb060ff)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);z=Z(t) if A else Z(1.5);S['tick'](t,z);P.sway(t,.10,9);mo=1.35*mv(112,t,.60);use(n,0,0,0,0);C.roll(z,3);pos(C.W[3],0,-60,0);wi=ss(.15,.50,t);th=ss(.62,.76,t)
        if A:tags(1,n);surf(n,C,0,z,S,t,0,-.12+.04*sin(t*17),cr=.5);pose(n,torso=(.05-.16*wi+.30*th,-.55*wi+1.05*th,0),head=(-.05,.35*wi-.45*th,0));hand(n,'R',lambda:T_(n,-1.0,.50,.70)().lerp(T_(n,-.90,1.50,-.20)(),wi).lerp(T_(n,.20,.72,1.12)(),th),(1,-.3,-.2));hand(n,'L',lambda:T_(n,.90,.80,.35)(),(1,-.3,-.2));mlook(n,eye=1.2,brow=.35,browY=.6,smile=.35,mouth=max(mo,.05),lx=.8*th-.3);chase(S,h,w,t,z,wz=10.5,x=-.8,n=12,hz=5.6,jaw=.4);Q.off()
        else:
            pos(n['root'],0,-60,0);use(n,0,-60,0,0);tags(0,n);pos(C.G,0,-60,0);lk=ss(.05,.35,v);bk=ss(.95,1.2,v);z0=-9.5
            for i in range(12):r=i//6;c=(i%6-2.5)*1.2+.4*(r%2);h.set(i,c+4.5*ss(.10,1.3,v)*(.7+.06*i),Y(-4)-.05,-3.2-1.5*r,1.45*lk,t,.3+.7*lk,1.05,.1)
            w.set(-.3,Y(-9),z0,.10+.10*lk,1.20,neck=(.30,.55*lk*(1-bk)),hd=(.25+.05*sin(t*16)*lk*(1-bk),.35*lk*(1-bk),.18*bk),jaw=.18,lx=.8*lk*(1-bk),t=t,legs=((.1,.1,0),(.2,.1,0),(-.05,.15,0),(.05,.1,0)));k=ss(.35,.5,v)*(1-ss(.95,1.05,v));Q.at(0,1.4,9.3+.1*sin(t*4),-5.5,k,.1*sin(t*3)) if k>.02 else Q.off()
        DS.tick(t*1.5,0,Y(z-1.2) if A else -60,z-1.2,1)
        cam(t,1.50,lambda:LK((-.8+t*.3,Y(z)+2.35,z+8.0-t*.3),(.05,Y(z)+2.7,z-1),45,.05-.05*t,focus=(0,Y(z)+2,z),f=5),lambda:LK((.9-v*.35,1.5,6.2-v*.3),(.45,4.3,-6),52,-.04+.04*v,focus=(0,3,-5),f=8))
    def tk(t):
        if t<.68:b=n['armRH'].matrix_world.translation;lie(BX,Matrix.Translation(b+V((.05,-.02,.10)))@Matrix.Rotation(.3*sin(t*5),4,'Z')@Matrix.Scale(.62,4))
        else:
            q=t-.68;z=-9+3.6*.68
            if t<1.5:lie(BX,Matrix.Translation(W(.2+4.6*q,Y(z)+3.9+3.8*q-3.6*q*q,z+1.0+1.5*q))@Matrix.Rotation(7*q,4,'X')@Matrix.Rotation(4*q,4,'Y')@Matrix.Scale(.62,4))
            else:e=q-.82;lie(BX,Matrix.Translation(W(-2.0+4.2*e,5.6+1.8*e-4.2*e*e,-.6))@Matrix.Rotation(7*q,4,'X')@Matrix.Rotation(4*q,4,'Y')@Matrix.Scale(.72,4)) if 5.6+1.8*e-4.2*e*e>0 else lie(BX,Matrix.Translation(W(-2.0+4.2*e,0,-.6))@Matrix.Scale(.72,4))
    LATE.append(tk);return f
# 28 --- a hard left
@shot(2.6)
def turn():
    S=alley(seed=6,back=0);n,P=ren6();light6(1,620);C=Case();DS=[DUST(40,5+i,(0xd8d0f0,0xb8b0d8,0xf0e8ff),.12,6) for i in range(2)];SP=blocky.Cubes(50,.7,2.6,(0xffb030,0xfff0b0,0xff7a20),3,.045,6);S_=dict(Y=lambda z:0,ang=0);LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);h=Horde(8)
    def f(t,u):
        S['tick'](t);e=ss(.0,1.75,t);z=-10.5+13.0*(1-(1-min(1,t/1.9))**2.0);x=-1.9*(1-ss(.0,.75,t))+.5*bump(.7,1.9,t);yw=.35+1.35*ss(.35,.95,t)+.15*bump(1.3,1.9,t);P.sway(t,.14,11);use(n,0,0,0,0);tags(1,n);C.roll(z*2);pos(C.W[3],0,-60,0);st=ss(1.60,1.9,t);surf(n,C,x,z,S_,t,yw,.16*ss(.3,.7,t)*(1-st)+.05*sin(t*19)*(1-st),cr=1.1-.5*st);rot(n['root'],0,yw-.9*ss(.35,.95,t),0);pose(n,torso=(.18,-.2,.30*ss(.3,.7,t)*(1-st)-.10*bump(1.7,2.2,t)),head=(-.10,.05,-.10*(1-st)));hand(n,'L',lambda:T_(n,1.05,1.05,.2)(),(1,-.3,-.2));hand(n,'R',lambda:T_(n,-.95,.45,.35)(),(1,-.3,-.2));mlook(n,eye=1.4,brow=.1,browY=.7,smile=-.15+.5*st,mouth=.14*(1-st)+.05)
        go=ss(.3,.5,t)*(1-ss(1.6,1.9,t));SP.tick(t*1.4,x-.6*math.cos(yw),.12 if go>.1 else -60,z+.6*math.sin(yw),1);[Q.tick(t*1.2-.25*i,x-.5*i,.0,z-1.0-.8*i,1) for i,Q in enumerate(DS)];[h.set(i,-2.6+1.3*(i%4)-4*(1-ss(.4,1.3,t-.04*i)),0,-13.0-1.6*(i//4)+2.2*t,.5,t,1,1.05,.2) for i in range(8)]
        LK((1.3-.9*u,1.25+.55*u,10.3-.9*u),(lerp(-.8,.1,ss(0,.9,t)),2.05,-1),48,-.10+.11*ss(0,1.8,t),focus=(x,1.8,z),f=6)
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
# 29 --- a wall of things nobody came for
@shot(3.0)
def dead():
    S=alley(seed=6,back=1);n,P=ren6();light6(1,600);C=Case();LN=LT_(46,(0,0,0),(0,1,0),(1,.62,.28),.35);WL=LT_(420,(-.5,7,5),(0,3.8,-5),(.80,.74,1),2.4);OR=LT_(120,(.8,2.6,4.6),(0,2.1,1.2),(1,.66,.34),.4)
    def f(t,u):
        A=t<1.50;v=max(0,t-1.50);S['tick'](t);P.sway(t,.05,6);mo=1.35*mv(113,t,.60);use(n,0,0,0,0);tags(1,n)
        if A:z=2.9-1.5*ss(0,.8,t);use(n,0,0,0,PI);k=ss(.55,1.2,t);pose(n,torso=(-.02-.06*k,0,0),head=(-.05-.42*k,.22*sin(t*3)*(1-k),0));fst(n,0,z,PI,lead=.30*(1-.4*ss(.5,.9,t)));settle_=0;both(n,.62,.25+.1*ss(.9,1.1,t),.30);mlook(n,mouth=mo)
        else:tr=ss(.25,.55,v);use(n,0,0,0,0);y0=.0;pose(n,torso=(.03,.0+.25*tr,.02*sin(t*3)),head=(-.05+.04*tr,-.12+.55*tr*(1-.2*ss(.9,1.2,v)),.05));fst(n,0,1.4,0,lead=.15);both(n,.60,.30+.15*tr,.50);mlook(n,eye=1.3+.2*tr,brow=-.5,browY=1.1,smile=-.3,mouth=max(mo,.05+.05*tr),lx=.85*tr)
        OR.data.energy=0 if A else 120;pos(C.G,1.75,0,.6);rot(C.G,0,-.6,-.06);pos(C.W[3],0,-60,0)
        cam(t,1.50,lambda:LK((.75-t*.3,1.35+.1*t,10.2-t*.55),(.0,3.2+.75*ss(.4,1.3,t),-2),50,-.04+.04*t,focus=(0,3,-2),f=8),lambda:LK((-.42+v*.14,2.2,5.9-v*.25),(.03,2.18,1.0),39,.03-.03*v,focus=(0,2.2,1.7),f=3))
    def tk(t):p=P.lan.matrix_world.translation;put(LN,p+V((.1,-.5,.1)),p+V((.9,.3,-.1)))
    LATE.append(tk);return f
