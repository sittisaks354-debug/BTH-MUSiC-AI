"""V13 stairs of the eight-floor block: own set, two people acting in one frame. Low-cost 3D that guides the finished picture and its motion."""
import sys;B_='/tmp/claude-0/s/924393148190/scratchpad/';sys.path[:0]=[B_+'v13',B_+'v12']
import roof as RF
from roof import *
import film7,film,film9,blocky,random
_rm=film7._rm
OUT['aunt']=dict(k='MM',shirt=0xe4588f,trim=0xffd6e2,pants=0x4c63a8,style='bun',hair=0x5e5862,skin=0xf0b48c,apron=0x8fd6c4,shoe=0x3aa0c8)
OUT['cust']=dict(k='CC',shirt=0xf2f2ec,pants=0x5c7a52,hair=0x3a2c26,style='side',skin=0xe0a06e,trim=0xc8d6b0,shoe=0x5a4638)
OUT['gran']=dict(k='KK',shirt=0x5aa0dc,pants=0x7a6248,hair=0xe2e2e6,style='side',skin=0xe8ac80,trim=0xf4f0e0,buttons=4)
OUT['girl']=dict(k='CM',shirt=0xffc93a,pants=0x3f4f8c,hair=0x3a2430,style='bun',skin=0xf4bb92,trim=0xfff0c0)
import real
real.CL['shirt']=('rough_linen',.46);real.CL['shirtD']=('rough_linen',.52)   # woven canvas like the chosen look, not felt
_bp=blocky.person
def bp(o):
    """cast matched to the chosen look: canvas-orange jacket, blue straps, small wedge nose"""
    o=dict(o);k=o.get('k')
    if k=='N':blocky.mat('pack',0x2f62a8,.8,bump=.3,bs=60);o.update(shirt=0xcf7029,trim=0xa4541f,pants=0x27426f)
    J=_bp(o);sk=o.get('skin',0xf0ad7c);nz=lambda c,q:max(0,int(c*q));c=(nz(sk>>16,.90)<<16)|(nz(sk>>8&255,.72)<<8)|nz(sk&255,.52)
    blocky.box((.105,.085,.115),(0,-.478,.315),_rm('nose'+str(k),c,.5),J['head'],.02,taper=(.30,.55));return J
blocky.person=bp
real.RNG['paint13']=(.10,.99)
def wallp(n,h,s=2.6):return pbr(n,'paint13',s,tint=h,world=1,nor=.7,rough=1.0)
def block(x,y,z,m,p=None,ry=0,s=.62):
    """one breeze block: square frame with a cross, light comes through it"""
    g=empty(p);pos(g,x,y,z);rot(g,0,ry,0);t=.075
    for a in(-1,1):tb(s,t,.22,m,0,a*(s/2-t/2),0,.012,g);tb(t,s,.22,m,a*(s/2-t/2),0,0,.012,g)
    tb(t*.9,s*1.18,.18,m,0,0,0,.01,g,rz=PI/4);tb(t*.9,s*1.18,.18,m,0,0,0,.01,g,rz=-PI/4);return g
def plant(x,y,z,h=.9,c=0x3f9a4a,pot=0xc8653a,p=None,seed=1):
    r=random.Random(seed);g=empty(p);pos(g,x,y,z);tb(.42,.36,.42,_rm('pot%x'%pot,pot,.7),0,.18,0,.05,g,taper=(1.2,1.2));m=_rm('lf%x'%c,c,.45)
    for i in range(13):
        a=r.random()*6.28;b=r.uniform(.25,.6);q=h*r.uniform(.6,1);ttube([(0,.34,0),(cos(a)*b*.35,.34+q*.6,sin(a)*b*.35),(cos(a)*b,.34+q*r.uniform(.7,1),sin(a)*b)],[.25,1,.05],m,g,.06)
    return g
def stair(doorc=0x2f8f97,floor='3',seed=1,items=1,sky_=1):
    wetness(0);env('unfinished_office',.55,1.1,cam=.5,tint=(1.0,1.03,1.08));r=random.Random(seed)
    fl=pbr('sfl','terrazzo13',2.1,world=1,val=.92,wet=.35);hi=wallp('whi',0xf4ecd8);lo=wallp('wlo',0x86c9b8);bd=_rm('wbd',0x2f6f66,.6);st=pbr('sst','terrazzo13',2.6,world=1,val=.74,wet=.15);ns=_rm('nose',0xe8b93c,.5);ir=pbr('srl','green_metal_rust',1.2,tint=0x3b7fae,val=1.1);cb=wallp('wcb',0xf0dcb8,1.6)
    tb(9.6,.24,7.4,fl,0,-.12,1.0,0)
    # back wall with a flat door, wall stops where the flight goes up
    X0,X1,Z=-4.6,1.05,-2.5;dx,dw,dh=-1.75,1.75,3.35
    for a,b in((X0,dx-dw/2),(dx+dw/2,X1)):tb(b-a,1.75,.24,lo,(a+b)/2,.875,Z,0);tb(b-a,2.05,.24,hi,(a+b)/2,2.775,Z,0);tb(b-a,.09,.27,bd,(a+b)/2,1.78,Z,.01)
    tb(dw,.45,.24,hi,dx,dh+.225,Z,0);fr=_rm('dfr',0xf0f0ea,.5);[tb(.13,dh+.1,.34,fr,dx+s*(dw/2),dh/2,Z,.02) for s in(-1,1)];tb(dw+.13,.13,.34,fr,dx,dh,Z,.02)
    # room behind the door, bright and lived in
    tb(3.2,4,.1,_rm('rmw',0xffe9c0,.8),dx,1.9,Z-2.6,0);tb(.1,4,2.6,_rm('rmw',0,0),dx-1.5,1.9,Z-1.3,0);tb(.1,4,2.6,_rm('rmw',0,0),dx+1.5,1.9,Z-1.3,0);tb(3.2,.1,2.7,_rm('rmf',0xb98a5a,.6),dx,.0,Z-1.3,0);tb(1.3,.9,.6,_rm('cab',0x9a5a3a,.6),dx-.6,.45,Z-2.1,.03);tb(1.0,.62,.08,_rm('tv',0x2a3040,.3,emit=.25),dx-.6,1.28,Z-2.1,.03);rl((dx,3.4,Z-1.2),(dx,0,Z-1.2),46,(1,.86,.66),1.2)
    D_=empty();pos(D_,dx-dw/2+.05,0,Z+.02);dm=_rm('dlf%x'%doorc,doorc,.45);tb(dw-.12,dh-.06,.1,dm,dw/2-.05,dh/2,0,.02,D_);[tb(dw-.62,.95,.05,_rm('dl2%x'%doorc,max(0,doorc-0x101410),.5),dw/2-.05,y,.05,.02,D_) for y in(.85,2.35)];tball(.07,dw-.3,1.55,.12,_rm('knob',0xe6c25a,.25,metal=1),D_)
    def dr(im,d,f):
        d.rectangle([0,0,300,300],fill='#1f5f9a');d.rectangle([10,10,290,290],outline='white',width=8);b=d.textbbox((0,0),floor,font=f(200));d.text((150-(b[0]+b[2])/2,150-(b[1]+b[3])/2),floor,font=f(200),fill='white')
    card(.62,.62,painted('flr'+floor,300,300,dr),-.25,3.1,Z+.14)
    # things people keep outside their door
    if items:
        rk=_rm('rack',0xb0713c,.6);[tb(1.15,.06,.42,rk,-3.6,y,Z+.42,.01) for y in(.12,.5,.88)];[tb(.06,.95,.42,rk,-3.6+s*.57,.47,Z+.42,.01) for s in(-1,1)]
        for i in range(8):c=(0xe85a4a,0x3f7ad0,0xf2f2ee,0x3a3a44,0xf0b030)[r.randrange(5)];tb(.2,.13,.34,_rm('sh%x'%c,c,.5),-4.0+(i%4)*.27,.22+(i//4)*.38,Z+.44,.04)
        plant(-4.15,0,Z+1.35,1.2,seed=seed);plant(-3.6,.91,Z+.42,.5,0x63b04a,0xf0f0ea,seed=seed+3);plant(.55,0,Z+.5,1.0,0x4fae5a,0x3f7ad0,seed=seed+5)
        tb(.42,.62,.2,_rm('mtr',0xd9dde0,.4),.45,2.55,Z+.2,.03);tball(.13,.45,2.62,Z+.31,_rm('mtg',0x9fc4d8,.1),None,(1,1,.4));tb(.2,.62,.2,_rm('ext',0xe03a2c,.3,.6),-.35,1.15,Z+.24,.08)
        wi=_rm('ln',0xf4f4f4,.5);ttube([(-4.5,3.75,-.6),(-2,3.55,-.7),(.9,3.75,-.8)],1,wi,None,.012);[tb(.62,.78,.03,_rm('cl%x'%c,c,.85),x,3.25,-.66,.01,rz=q) for x,c,q in((-4.1,0xff8a5a,.03),(-3.35,0xf6f6f2,-.02),(-2.6,0x7ab8f0,.02))]
    # flight up on the right, side wall of breeze blocks with sky behind
    n=12;sh,sd=.3167,.40;z0=.35
    for i in range(n):tb(2.35,sh*(i+1),sd,st,2.35,sh*(i+1)/2,z0-sd*(i+.5),.012);tb(2.35,.035,.07,ns,2.35,sh*(i+1)+.004,z0-sd*i-.03,.006)
    H=n*sh;Zt=z0-n*sd;tb(9.6,.3,3.6,fl,0,H-.15,Zt-1.8,0);tb(X1-X0,.3,abs(Zt-Z)+.3,fl,(X0+X1)/2,H-.15,(Zt+Z)/2+.10,0);tb(X1-X0+.1,.34,.08,bd,(X0+X1)/2,H-.15,Z+.26,.01);tb(9.6,5,.2,hi,0,H+2.4,Zt-2.6,0);tb(9.6,1.6,.22,lo,0,H+.8,Zt-2.59,0)
    tb(.24,H,abs(Zt-Z)+.1,lo,X1+.02,H/2,(Z+Zt)/2,0)
    for x in(1.16,):
        P0=(x,.95,z0);P1=(x,H+.95,Zt);ttube([P0,P1],1,ir,None,.05);ttube([(x,.5,z0),(x,H+.5,Zt)],1,ir,None,.028)
        for i in range(n):ttube([(x,sh*(i+1),z0-sd*(i+.5)),(x,sh*(i+1)+.86,z0-sd*(i+.5))],1,ir,None,.024)
    ze=Z+.12;ttube([(X0,H+1.0,ze),(1.10,H+1.0,ze),(1.10,H+1.0,Zt)],1,ir,None,.05);ttube([(X0,H+.5,ze),(1.10,H+.5,ze)],1,ir,None,.028);[ttube([(X0+.38*i,H,ze),(X0+.38*i,H+1,ze)],1,ir,None,.024) for i in range(16)]
    # ceiling lamp and one more line of washing up there
    tb(1.5,.10,.30,_rm('tube',0xffffff,.3,emit=2.2),-1.6,H+3.6,Z-1.2,.03)
    tb(.24,1.1,9,lo,3.66,.55,-1.4,0);tb(.26,.09,9,bd,3.66,1.12,-1.4,.01)
    [block(3.66,1.48+j*.63,2.7-i*.63,cb,ry=PI/2) for i in range(14) for j in range(6)];tb(.24,3.4,9,hi,3.66,6.9,-1.4,0)
    [block(-4.62,1.48+j*.63,3.6-i*.63,cb,ry=PI/2) for i in range(10) for j in range(4)];tb(.24,1.1,7,lo,-4.62,.55,.8,0);tb(.24,3,7,hi,-4.62,5.4,.8,0)
    if sky_:
        def sk(im,d,f):
            for y in range(400):q=y/400;d.line([0,y,640,y],fill=(int(92+110*q),int(170+60*q),int(238+8*q)))
            R=random.Random(4)
            for _ in range(26):x,y,s=R.randrange(640),R.randrange(90,330),R.randrange(26,70);[d.ellipse([x+k*s*.55-s,y-s*.32,x+k*s*.55+s,y+s*.32],fill=(250,250,252)) for k in(-1,0,1)]
        m=painted('skyd',640,400,sk,emit=1.5);card(22,14,m,8.8,4,-2,ry=-PI/2);card(22,14,m,-9.8,4,-1,ry=PI/2)
    # light: sun through the blocks, wide soft daylight from the camera side so faces keep their own colour
    rl((9.5,8.2,2.0),(-1,1.2,-1.6),2600,(1,.90,.74),.5);rl((-1.5,4.6,7.4),(0,1.9,-1),420,(1,.985,.96),4.0);rl((-6.5,4,1),(0,2,-1),150,(.80,.90,1),2.5);rl((2.3,H+3.4,Zt-1),(2.2,H,Zt-.5),190,(1,.95,.86),1.6)
    return dict(door=D_,H=H,Zt=Zt,sh=sh,sd=sd,z0=z0,dx=dx)
def cbox(w,h,d,c,p,x,y,z,ry=0,rz=0,tape=0xe6cf9a,mark=1):
    g=empty(p);pos(g,x,y,z);rot(g,0,ry,rz);m=pbr('kr%x'%c,'rough_linen',1.4,tint=c,nor=.5) if 0 else _rm('kr%x'%c,c,.85);tb(w,h,d,m,0,h/2,0,.018,g);tb(w*.16,h+.012,d+.012,_rm('tp%x'%tape,tape,.4),0,h/2,0,.004,g)
    if mark:tb(w*.34,h*.42,.01,_rm('lbw',0xf6f4ec,.7),w*.24,h*.55,d/2+.006,.002,g)
    return g
def pile(n,k):
    """boxes and things that neighbours add; k = how many are on it"""
    G=empty();G.parent=n['torso'];G.location=(0,-1.02,.30);G.rotation_mode='XYZ';L=[]
    L.append(cbox(1.02,.52,.78,0xc08a52,G,0,0,0));L.append(cbox(.88,.44,.70,0xd19a5e,G,.05,.52,0,.10));L.append(cbox(.96,.38,.72,0xb67c46,G,-.05,.96,0,-.08));L.append(cbox(.70,.40,.62,0x5f9fd8,G,.06,1.34,0,.16,tape=0xf4f4f0));L.append(cbox(.84,.34,.66,0xc89055,G,-.02,1.74,0,-.12))
    f=empty(G);pos(f,.02,2.08,0);wf=_rm('fanw',0xf2f4f6,.35);tb(.42,.07,.42,wf,0,.035,0,.03,f);tb(.08,.42,.08,wf,0,.26,0,.02,f);ttube([(.36*cos(a),.72+.36*sin(a),0) for a in[i*PI/8 for i in range(17)]],1,wf,f,.028);fb=empty(f);pos(fb,0,.72,0);[tb(.13,.32,.02,_rm('fanb',0x62c8e8,.3),0,.17,0,.04,empty(fb,rot=(0,i*2*PI/3,0))) for i in range(3)];tball(.07,0,.72,.03,wf,f)
    L.append(f);[hide(o,i>=k) for i,o in enumerate(L)];return G,L,fb
def carry(n,G,sway=0,lean=0):G.rotation_euler=(-.03+lean,sway,0)
CA=dict(armL=(-1.02,0,-.10),armR=(-1.02,0,.10))
def lift():
    """floor 1: the customer leans over the rail above and shouts, the courier looks up with one box"""
    S=stair(0x2f8f97,'1',1);n=person(OUT['nt']);G,L,fb=pile(n,1);c=person(OUT['cust']);rl((-.6,6.6,.6),(-1.5,4.9,-2.9),260,(1,.97,.92),1.2);H,Zt=S['H'],S['Zt']
    def f(t,u):
        a=ss(.15,.45,t);use(c,-1.25,H,-3.02,.05);pt=bump(.5,1.5,t);nod=.10*sin(t*9)*(t<2.2);pose(c,torso=(.42*a+.05*pt,.05,0),head=(.30+nod,.10,.05*sin(t*5)),armL=(-1.35,0,-.25),armR=K(t,(0,(-1.3,0,.25)),(.45,(-1.3,0,.25)),(.8,(-1.95,.2,.35)),(1.5,(-1.9,-.1,.30)),(2.0,(-1.3,0,.25))))
        fc(c,'cust',1.2,brow=.9,browY=-.1,smile=-.8,ly=.85,lx=.25,eye=.95);q=ss(-.2,.35,t);use(n,.62-.35*q,0,1.05,-1.50);stride(n,.35*q,.35,.3);pose(n,**CA,torso=(-.08,0,0),head=(-.42*ss(.0,.5,t),-.10,.03*sin(t*2)));fc(n,eye=1.12,browY=.6,smile=.1,ly=-.6);carry(n,G)
        look((-1.95+u*.2,1.15+u*.10,6.0-u*.3),(-.18,2.90,-1.2),57,-.05+u*.02,focus=(-.6,4.0,-1.6),f=9)
    return f
def smile1():
    """answer with a nod: customer's elbow and head stay in the picture"""
    S=stair(0x2f8f97,'1',1);n=person(OUT['nt']);G,L,fb=pile(n,1);c=person(OUT['cust']);rl((2.6,3.6,3.4),(0,2.4,0),130,(1,.98,.95),1.6)
    def f(t,u):
        d=bump(.25,.85,t);use(n,.15,0,.2,-.16);pose(n,**CA,torso=(.10*d,0,0),head=(-.18+.34*d,.06,.04*sin(t*3)));fc(n,'nt',eye=1.05-.45*ss(.35,.6,t)*(t<1.1),brow=-.25,browY=.35,smile=1.25,nob=1);carry(n,G,.01*sin(t*4))
        hide(c['root'])
        look((-.55+u*.15,2.75-u*.05,5.2-u*.45),(.15,2.32,.2),37,-.03+.02*u,focus=(.15,2.6,.6),f=2.2)
    return f
def add(who,doorc,floor,seed,k0,side=1,hold=None):
    """a door flies open, somebody drops one more thing on the pile"""
    def mk():
        S=stair(doorc,floor,seed);n=person(OUT['nt']);G,L,fb=pile(n,k0+1);c=person(OUT[who]);rl((-3.4,3.4,2.6),(-1,2.3,-1),140,(1,.98,.94),1.4)
        y1=[.52,.96,1.34,1.74,2.08][k0-1] if k0 else 0
        def f(t,u):
            o=ss(-.15,.18,t);rot(S['door'],0,-1.9*o,0);w=ss(-.3,.35,t)-ss(.95,1.4,t)*0;x=lerp(2.2,.38,ss(-.45,.35,t))+ss(.95,1.6,t)*1.5;ry=lerp(-1.2,-.30,ss(.05,.4,t))+1.7*ss(.92,1.3,t);use(n,x,0,-.55,ry);v=abs(lerp(2.2,.38,ss(-.45,.35,t))-2.2)+ss(.95,1.6,t)*1.5;stride(n,v,3.6,.55)
            hit=math.exp(-max(0,t-.62)*7)*(t>.62);pose(n,**CA,torso=(.10*hit,0,.10*hit),head=(-.05+.22*hit,-.10,.06*hit));fc(n,eye=1.18 if t>.55 else 1,brow=-.6,browY=.7,smile=.9 if t<.6 else .35,grit=0,wet=0,nob=1);J=n['body'];J.location.z-=.10*hit;carry(n,G,.10*hit*sin(t*30)+.02*sin(t*8),0)
            use(c,-1.75+.55*ss(-.1,.35,t),0,-1.75+.75*ss(-.1,.35,t),.80);p=ss(.30,.60,t);pose(c,torso=(.10+.16*p,0,0),head=(-.12,.10,.05*sin(t*7)),armL=(-1.2-1.15*p+.9*ss(.8,1.1,t),0,-.1),armR=(-1.2-1.15*p+.9*ss(.8,1.1,t),0,.1));fc(c,brow=-.5,browY=.5,smile=1.3,eye=1.05,mouth=.45*(sin(t*17)>0)*(t<1.1))
            it=L[k0];d=1-ss(.36,.62,t);yb=[0,.52,.96,1.34,1.74,2.08][k0];it.location=(it.location.x if t<0 else [0,.05,-.05,.06,-.02,.02][k0]-1.0*d,.9*d*0,yb+1.0*d*(1.2-.2*d));fb.rotation_euler=(0,t*14,0)
            look((-1.35*side+u*.25,1.70+k0*.12,5.6-u*.5),(-.28,2.05+k0*.13,-.9),46,.05*side-.03*u,focus=(-.1,2.3,-.5),f=5)
        return f
    return mk
add3=add('gran',0xd8603a,'3',7,1);add5=add('girl',0xf0c23a,'5',11,2);add7=add('cust',0x5a62b8,'7',15,3)
def auntie():
    """floor 8: she pushes two trash bags into his hands, he is almost hidden behind the pile"""
    S=stair(0xd9517f,'8',21);rot(S['door'],0,-1.9,0);n=person(OUT['nt']);G,L,fb=pile(n,6);c=person(OUT['aunt']);bg=_rm('bag',0x1c1d24,.22,.5);rl((-3.0,3.6,3.2),(-.6,2.3,0),170,(1,.98,.94),1.5)
    B=[]
    for s in(-1,1):b=multi([((0,0,-.36),(.62,.56,.62)),((.02,.02,-.40),(.56,.62,.54)),((0,0,-.02),(.16,.16,.22)),((.05,0,.12),(.26,.06,.12))],bg,None,.13);B.append(b)
    def f(t,u):
        p=ss(.25,.75,t);r=ss(1.35,1.7,t);k=math.exp(-max(0,t-.72)*5)*(t>.72);use(n,.62+.06*k,0,.35,-.18);pose(n,armL=(-1.02,-.35,.05),armR=(-.75-.25*p+.12*k,.25,-.10),torso=(-.06*k-.02,.0,.08+.05*k),head=(.02,-.30+.10*ss(1.5,1.9,t),-.02));fc(n,eye=1.2-.35*r,brow=-1,browY=1,smile=-.1+1.0*r,lx=-.8+.8*r,ly=.1,nob=1);G.location=(.66,-.80,.26);carry(n,G,-.06+.05*sin(t*6)*(.4+k),-.04*k);fb.rotation_euler=(0,t*9,0)
        z=lerp(-2.1,-1.25,p);x=-1.55;use(c,x,0,z,.42);la=abs(sin(t*9))*.05;pose(c,torso=(.05+.20*p-.12*r,0,.03*sin(t*4)),head=(-.08+la-.10*r,-.10,.10*sin(t*4.5)),armL=(-.75-.45*p,0,-.05),armR=(-.75-.45*p,0,.05));fc(c,'aunt',brow=-.6,browY=.6,smile=1.4,eye=.95 if t<1.5 else .2,mouth=.5*abs(sin(t*13))*(t<2.0))
        for b,s in zip(B,(-1,1)):a=.42;d=.55+.60*p;hx=x+sin(a)*d+cos(a)*s*.40;hz=z+cos(a)*d-sin(a)*s*.40;pos(b,hx,1.10+.20*p+.03*sin(t*7+s),hz);rot(b,.12*sin(t*6+s),a,.10*sin(t*5+s))
        look((-2.5+u*.25,1.75+u*.05,6.0-u*.6),(.02,2.12,-.3),46,-.04+u*.03,focus=(.4,2.5,.6),f=5.6)
    return f
def tower8():
    """he looks out from the side of a pile taller than himself, tired smile, sweat"""
    S=stair(0xd9517f,'8',21);n=person(OUT['nt']);G,L,fb=pile(n,6);rl((2.6,3.0,3.4),(.3,2.4,0),120,(1,.98,.95),1.5);sw=[tball(.03,0,0,0,_rm('swt',0xdff2ff,.05,trans=.8),None,(1,1.6,1)) for _ in range(5)]
    def f(t,u):
        w=.07*sin(t*3.1);use(n,-.05+.05*sin(t*3.1),0,.1,-.30);pose(n,**CA,torso=(-.04,0,w),head=(.04,.48-.1*sin(t*2),-.26-.04*sin(t*3)));e=ss(.55,.8,t);fc(n,'nt',eye=1.1-.5*e*(t<1.2),brow=-1.0,browY=.8,smile=.2+.9*e,lx=.2,nob=1);n['body'].location.z-=.02*abs(sin(t*6));carry(n,G,-w*1.6+.03*sin(t*5),.02*sin(t*4));fb.rotation_euler=(0,t*9,0)
        for i,o in enumerate(sw):q=(t*1.1+rnd(i))%1;pos(o,.42+.18*rnd(i+3),2.95-q*.9,.75+.1*rnd(i+5))
        look((.75-u*.25,2.35,5.0-u*.55),(.02,2.72,.1),44,.05-u*.04,focus=(.2,2.7,.5),f=2.8)
    return f
DUR=dict(lift=2.6,smile1=1.4,add3=1.5,add5=1.5,add7=1.5,auntie=2.6,tower8=1.9);ORDER=list(DUR)
film7.DUR.update(DUR)
for k in ORDER:film7.FN[k]=globals()[k]
_o=RF._o
if __name__=='__main__':
    # stair.py width samples outdir threads shot:t0,t1 | shot:start/step
    w,spp,out,th=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);film7.RATE=24
    def su(*a):
        s=_o(*a);s.render.use_persistent_data=True;s.render.image_settings.quality=95;s.render.resolution_y=round(w*832/480);return s
    film7.setup=su;out=B_+'ep60/v13/b3d/'+out;os.makedirs(out,exist_ok=True)
    for a in sys.argv[5:]:
        i,q=a.split(':');N=round(DUR[i]*24)
        fr=[round(float(x)*24) for x in q.split(',')] if '/' not in q else list(range(int(q.split('/')[0]),N,int(q.split('/')[1])))
        try:film7.run(i,fr,w,spp,th,out+'/%s_%03d.jpg',0)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-1500:],flush=True)
