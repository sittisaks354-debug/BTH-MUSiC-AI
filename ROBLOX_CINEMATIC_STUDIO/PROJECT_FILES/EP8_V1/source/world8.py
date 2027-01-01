"""EP.8 sets and people: Mochi the box that bites, his kingdom of sweet wrappers, a wall with three hundred years of stars, the sweeper that eats what has expired."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep07')
from s7all import *
from world7 import *
from world5 import _rm
import math
SHOTS.clear();DURS.clear()
def ptx8(n,w,h,f,emit=0,rough=.8):return ptex('e8_'+n,w,h,f,emit,rough)
def disc(r,d,m,x,y,z,p,n=20,bev=.02,sx=1,sy=1):
    """a round button that faces +z"""
    G=empty(p);pos(G,x,y,z);o=prism(n,r,r,-d/2,d/2,m,0,0,G,bev);o.rotation_euler=(PI/2,0,0);G.scale=(sx,1,sy);return G
# ---------------------------------------------------------------- Mochi
MW,MD,MH,LH=1.36,1.20,.74,.27
def mlabel(k):
    """0 dusty, 1 wiped: only two letters are left. 2 with the whole name"""
    def d(dr):
        R=random.Random(4);dr.rectangle([0,0,760,400],fill='#e4d2a8' if k else '#a89878');dr.rectangle([14,14,746,386],outline='#b0461e' if k else '#8a705a',width=14)
        for i in range(260 if k<2 else 90):x,y=R.randrange(760),R.randrange(400);r=R.randrange(3,16 if k else 26);dr.ellipse([x,y,x+r,y+r*.7],fill=R.choice(('#d6c298','#cdb88c','#dcc9a0') if k else ('#9a8a6c','#b0a080','#8f8064')))
        if k==2:ltext(dr,380,205,'โมจิ',230,'#5a1e0a',560)
        else:
            c='#5a1e0a' if k else '#7c6650';ltext(dr,262,222,'ม',230,c,200);ltext(dr,508,222,'จ',230,c,200)
            for x,y,w,h in((60,150,90,26),(66,226,70,20),(348,120,60,20),(356,262,52,18),(604,140,80,24),(618,250,66,20),(420,70,120,18)):dr.rounded_rectangle([x,y,x+w,y+h],9,fill='#c9b488' if k else '#98886a')
    return d
class Mochi:
    """a parcel that waited too long. everything is measured from the floor, he faces +z.
    op: how far the lid is up in radians. eyes live under the front edge of the lid"""
    def __init__(s,sc=1.0,lab=0,p=None):
        s.sc=sc;G=s.G=empty(p);B=s.B=empty(G);pa=lift(pbr('mo8','rough_linen',.8,0xd8904a,nor=1.3,val=1.25),0xc06a24,.10);pd=lift(pbr('mo8d','rough_linen',.8,0xa8622c,nor=1.3,val=1.15),0x8a4418,.10);tp=_rm('mo8t',0xf2e2b8,.5,emit=.12);inn=_rm('mo8i',0x3c1a66,.8,emit=.35);rp=pbr('rop5','fabric_leather_02',.25,0xc8a468,nor=2.2,val=1.25);w=s.wh=_rm('mo8w',0xfffbee,.35,emit=.28);dk=s.dk=_rm('mo8k',0x1c0f2c,.3)
        y0=.17;s.y0=y0
        for q in(-1,1):tb(MW,MH,.10,pa,0,y0+MH/2,q*(MD/2-.05),.035,B);tb(.10,MH,MD-.12,pa,q*(MW/2-.05),y0+MH/2,0,.035,B);tb(.03,MH-.06,MD-.16,inn,q*(MW/2-.115),y0+MH/2,0,0,B);tb(MW-.20,MH-.06,.03,inn,0,y0+MH/2,q*(MD/2-.115),0,B)
        tb(MW-.06,.10,MD-.06,pd,0,y0+.05,0,.02,B);tb(MW-.22,.03,MD-.22,inn,0,y0+.12,0,0,B);R=random.Random(8);s.dots=[tball(R.uniform(.016,.030),R.uniform(-.5,.5),y0+R.uniform(.18,.60),R.uniform(-.48,.30),_rm('mo8l%d'%(i%3),(0xffd070,0xfff0c0,0xffb0a0)[i%3],.3,emit=9),B) for i in range(16)]
        for q in(-1,1):tb(.24,.24,.24,pd,q*(MW/2-.07),y0+.07,MD/2-.07,.05,B);tb(.24,.24,.24,pd,q*(MW/2-.07),y0+.07,-MD/2+.07,.05,B)   # corners
        # rope: round the belly, with a knot
        x,z=MW/2+.025,MD/2+.025;ttube([(-x+.06,0,z),(x-.06,0,z),(x,0,z-.06),(x,0,-z+.06),(x-.06,0,-z),(-x+.06,0,-z),(-x,0,-z+.06),(-x,0,z-.06),(-x+.06,0,z)],1,rp,B,.036).location=(0,0,y0+.085);s.kn=empty(B);pos(s.kn,MW/2+.05,y0+.10,MD/2-.16);tball(.085,0,0,0,rp,s.kn,(1,.9,1.1));ttube([(.02,-.02,.02),(.07,-.10,.05),(.06,-.16,.09)],1,rp,s.kn,.03)
        # label
        s.L=[];
        for k in(0,1,2):e=empty(B);pos(e,-.02,y0+.425,MD/2+.022);rot(e,0,0,.03);tb(.86,.47,.02,_rm('tgb6',0xc8b080,.9),0,0,-.012,.008,e);film.card(.83,.437,ptx8('ml%d'%k,760,400,mlabel(k),emit=.16),0,0,.002,e);s.L.append(e)
        s.lab(lab)
        def st(dr):dr.rectangle([0,0,900,300],fill='#f6e6c4');dr.rectangle([12,12,888,288],outline='#d8281a',width=20);ltext(dr,450,140,'กำลังนำส่ง',168,'#d8281a',820)
        s.st=empty(B);pos(s.st,.14,y0+.155,MD/2+.075);rot(s.st,0,0,.07);film.card(.96,.32,ptx8('stamp',900,300,st,emit=.30),0,0,.004,s.st);s.st.scale=(.001,)*3
        # teeth on the rim
        s.T=[]
        for i,x in enumerate((-.50,-.25,0,.25,.50)):e=empty(B);pos(e,x,y0+MH+.01,MD/2-.075);tb(.19,.22,.11,w,0,.03,0,.05,e,taper=(.86,.9));s.T.append(e)
        s.tg=empty(B);pos(s.tg,0,y0+MH-.06,-.05);pk=_rm('mo8g',0xff6f8e,.45,emit=.18);tb(.52,.09,1.0,pk,0,0,.12,.04,s.tg);s.tip=empty(s.tg);pos(s.tip,0,.0,.60);tb(.52,.09,.42,pk,0,0,.17,.045,s.tip)
        # lid
        H=s.H=empty(B);pos(H,0,y0+MH,-MD/2+.02);tb(MW+.08,.10,MD+.06,pa,0,LH-.02,MD/2,.035,H);[tb(.09,LH,MD+.06,pa,q*(MW/2),LH/2,MD/2,.03,H) for q in(-1,1)];tb(MW+.08,LH,.09,pa,0,LH/2,MD+.0,.03,H);tb(MW+.08,LH,.09,pa,0,LH/2,0,.03,H);tb(MW-.10,.02,MD-.06,inn,0,LH-.09,MD/2,0,H);tb(.26,.012,MD+.08,tp,0,LH+.036,MD/2,0,H);tb(.26,LH*.72,.012,tp,0,LH*.62,MD+.052,0,H)
        [tb(.20,.30,.20,pd,q*(MW/2-.03),LH/2+.02,MD-.03,.05,H) for q in(-1,1)];[tb(.17,.25,.10,w,q*.56,-.07,MD-.09,.05,H,taper=(.9,.72)) for q in(-1,1)]
        s.E=[];s.red=[]
        for q in(-1,1):
            E=empty(H);pos(E,q*.27,-.13,MD-.10);disc(.215,.08,dk,0,0,0,E);e=empty(E);disc(.185,.08,w,0,0,.02,e);p=empty(e);disc(.105,.05,dk,0,0,.065,p);disc(.040,.04,_rm('jew',0xffffff,.2,emit=1.2),-.04,.045,.085,p,10,.01);r=empty(e);disc(.185,.08,_rm('mo8r',0xff3a2a,.3,emit=3.2),0,0,.024,r);disc(.055,.05,dk,0,0,.072,r);hide(r,True);s.red.append(r);s.E.append((E,e,p,q))
        s.br=[empty(H) for _ in(0,1)];[tb(.36,.085,.07,dk,0,0,0,.03,b) for b in s.br]
        bl=_rm('mo8b',0xff7a6a,.6,emit=.35);s.bl=[tb(.17,.085,.02,bl,q*.56,y0+.64,MD/2+.012,.01,B) for q in(-1,1)]
        s.cl=[ttube([(q*.30+.17*math.cos(a),LH*.30+.15*math.sin(a),MD+.07) for a in[PI*j/8 for j in range(9)]],1,dk,H,.030) for q in(-1,1)]   # happy closed eyes, on the front edge
        def fr(dr):dr.rectangle([0,0,500,260],fill='#f6e6c4');dr.rectangle([8,8,492,252],outline='#c04a1a',width=12);ltext(dr,250,120,'ระวังแตก',104,'#c04a1a',440)
        o=film.card(.62,.322,ptx8('frg',500,260,fr,emit=.10),.30,LH+.040,MD*.42,H,-PI/2);o=film.card(.62,.322,ptx8('frg',500,260,fr,emit=.10),.26,y0+.42,-MD/2-.012,B,0,PI)
        s.A=[];s.F=[]
        for q in(-1,1):
            a=empty(B);pos(a,q*(MW/2+.03),y0+.42,.16);tb(.20,.36,.22,pd,0,-.15,0,.06,a);tb(.27,.25,.28,pa,0,-.36,.02,.08,a);h=empty(a);pos(h,0,-.50,.02);s.A.append((a,q,h));f=empty(G);pos(f,q*.36,0,.08);tb(.36,.22,.52,pd,0,.11,.04,.06,f);s.F.append((f,q))
        s.tears=[s.drop(H) for _ in(0,1)];s.hi=0
    def drop(s,p):
        """a tear: round below, pointed above"""
        m=_rm('tea8',0x9fdcff,.10,emit=.9);e=empty(p);tball(.052,0,-.02,0,m,e,(1,1.15,.7));prism(10,.040,.003,.005,.105,m,0,0,e,0);hide(e,True);return e
    def lab(s,k):[hide(e,i!=k) for i,e in enumerate(s.L)]
    def stamp(s,k):s.st.scale=(max(.001,.82*k),)*3
    def set(s,x,y,z,yaw=0,op=.36,eye=1,lx=0,ly=0,brow=0,browY=0,blush=0,tilt=0,roll=0,sq=1,arm=(.15,.15),arx=(0,0),feet=(0,0),fl=(0,0),tong=0,hang=0,king=0,happy=0,tear=0,t=0,sc=None,el=1,bounce=0):
        """arm: out to the side, arx: forward. feet: swing, fl: lift. tong 0..1.3 comes out over the teeth, hang bends its tip down"""
        k=sc if sc is not None else s.sc;pos(s.G,x,y,z);rot(s.G,0,yaw,0);s.G.scale=(k,)*3;w=1/math.sqrt(max(.2,sq));s.B.scale=(w,w,sq);pos(s.B,0,bounce,0);rot(s.B,tilt,0,roll);rot(s.H,-op,0,0)
        for (E,e,p,q),r,c in zip(s.E,s.red,s.cl):
            hp=happy>.5;hide(E,hp);hide(c,not hp);rot(E,op*.86,0,0);pos(E,q*.27,-.13+.02*(op>.3),MD-.10);e.scale=(1,1,max(.06,min(1.15,eye)))
            if not hp:hide(r,king<.5);hide(p,king>=.5)
            pos(p,max(-1,min(1,lx))*.070,max(-1,min(1,ly))*.065,0)
        for b in s.br:hide(b,happy>.5)
        for b,q in zip(s.br,(-1,1)):pos(b,q*.30,LH*.52+.10*browY,MD+.075);rot(b,0,0,q*brow)
        for o in s.bl:hide(o,blush<.1);o.scale=(max(.1,blush),1,max(.1,blush))
        for (a,q,h),u,v in zip(s.A,arm,arx):rot(a,-v,0,q*u)
        for (f,q),u,l in zip(s.F,feet,fl):pos(f,q*.36,max(0,l),.08+u);rot(f,-.5*max(0,l)*2,0,0)
        g=max(0,tong);pos(s.tg,0,s.y0+MH-.05+.05*min(1,g),-.10+.40*g);rot(s.tip,.15+1.25*hang,0,0);hide(s.tg,False)
        for e,q in zip(s.tears,(-1,1)):on=tear>0;hide(e,not on);u=(t*.75+.5*(q>0))%1;pos(e,q*(.30+.02*q),-.30-.42*u*u,MD+.03);e.scale=(max(.01,tear*min(1,u*5+.3)),)*3;rot(e,op,0,0)
    def hand(s,i):return s.A[i][2].matrix_world.translation.copy()
    def mouth(s):return s.B.matrix_world@V((0,-.1,s.y0+MH+.12))
    def plain(s):
        """to everybody else he is a box with a label"""
        for o in(*[e[0] for e in s.E],*s.cl,*s.br,s.tg,*[a[0] for a in s.A]):hide(o,True)
    def awake(s):[hide(a[0],False) for a in s.A]
    def gap(s,on=1):hide(s.T[3],bool(on))
    def front(s,x=0,y=.5,z=.62):return s.B.matrix_world@V((x,-z,y))
def mo_talk(m,lo=.34,a=.62):return lo+a*m
# ---------------------------------------------------------------- his kingdom
def starpoly(r=1,d=.10):
    """a flat five pointed star, painted by hand: the points are not all the same"""
    R=random.Random(int(r*977));P=[]
    for j in range(10):a=j*PI/5;q=(r if j%2==0 else r*.42)*R.uniform(.90,1.10);P.append((q*math.sin(a),q*math.cos(a)))
    vs=[(x,y,z) for z in(d/2,-d/2) for x,y in P]+[(0,0,d*.9),(0,0,-d/2)];fs=[]
    for j in range(10):k=(j+1)%10;fs+=[(j,k,20),(10+k,10+j,21),(j,10+j,10+k,k)]
    return vs,fs
def stars8(n,w,h,y0,z,seed=3,cols=(0xfff2c0,0xffd870,0xbfe0ff),step=.62):
    """rows of little stars painted on the rock, as high as the eye goes"""
    R=random.Random(seed);D_=[]
    for i,c in enumerate(cols):
        e=empty();v,f=starpoly(.19+.0*i,.03);msh(v,f,_rm('sta8%d'%i,c,.7,emit=.75),e,0);D_.append(baked(e,'sta%d'%i));e.location=(0,0,-90)
    L=[];y=y0
    while y<y0+h:
        x=-w/2+R.uniform(0,step)
        while x<w/2:
            if R.random()>.06:L.append(inst(D_[R.choice((0,0,1,1,2))],x+R.uniform(-.10,.10),y+R.uniform(-.10,.10),z+.02,0,0,R.uniform(-.5,.5),R.uniform(.75,1.25)*(1+.0*y)))
            x+=step
        y+=step*.98
    return L
def face8(p,z,s=1,k=0):
    """two dots and a serious mouth, painted"""
    dk=_rm('ge8k',0x241430,.5);wh=_rm('ge8w',0xfffbee,.5,emit=.2)
    for q in(-1,1):disc(.085*s,.03,wh,q*.15*s,.05*s,z,p,14,.005);disc(.042*s,.03,dk,q*.15*s+.01*s,.05*s,z+.014,p,12,.005);tb(.17*s,.035*s,.03,dk,q*.15*s,.17*s,z,.008,p,0,0,-q*.30)
    tb(.20*s,.035*s,.03,dk,0,-.13*s,z,.008,p) if k%2==0 else tb(.10*s,.08*s,.03,dk,0,-.14*s,z,.02,p)
def general(i):
    """a stone with a painted face and a hat made of what was lying around. returns a mesh to copy"""
    G=empty();c=(0x9a92b8,0xa8a0c0,0x8a94b4,0xb09aa8,0x92a0a8)[i%5];st=lift(pbr('ge8%d'%(i%5),'rock_wall_10',.9,c,val=1.35,mix=.4,nor=1.3),0x7068a0,.14);w,h=(.72,.66,.84,.62,.76)[i%5],(.70,.86,.62,.94,.66)[i%5];tb(w,h,w*.86,st,0,h/2,0,.20,G,taper=(.84,.84));e=empty(G);pos(e,0,h*.50,0);face8(e,w*.425,w*1.12,i)
    k=i%5
    if k==0:prism(14,w*.40,w*.46,h-.03,h+.10,_rm('ge8a',0xd8382c,.35,metal=.4,emit=.06),0,0,G,.01);prism(14,w*.20,w*.34,h+.10,h+.17,_rm('ge8a2',0xf4e8d0,.5),0,0,G,.01)   # bottle cap
    elif k==1:prism(8,w*.30,w*.24,h-.04,h+.30,_rm('ge8b',0x3f6fd0,.5,emit=.05),0,0,G,.02);tb(w*.86,.05,w*.86,_rm('ge8b',0x3f6fd0,.5),0,h-.01,0,.02,G)                       # thimble
    elif k==2:[tb(.10,.34,.03,_rm('ge8c%d'%j,(0x58b060,0x78c868,0x4a9a58)[j],.7,emit=.05),(-.13,0,.13)[j],h+.13,0,.014,G,0,0,(.45,0,-.45)[j],taper=(.3,1)) for j in range(3)]    # leaves
    elif k==3:g=GD();prism(5,w*.34,w*.40,h-.03,h+.10,g,0,0,G,.01);[tball(.045,w*.36*math.cos(a),h+.14,w*.36*math.sin(a),g,G) for a in[j*2*PI/5 for j in range(5)]]                # crown
    else:prism(12,w*.10,w*.42,h+.24,h-.02,_rm('ge8d',0xe8b030,.6,emit=.06),0,0,G,.01)
    d=baked(G,'gen%d'%i);G.location=(0,0,-90);return d
def candy(c,p,x,y,z,s=1,rz=0):
    """a wrapped sweet"""
    e=empty(p);pos(e,x,y,z);rot(e,0,0,rz);e.scale=(s,)*3;m=_rm('ca8%x'%c,c,.22,emit=.14);w=_rm('ca8w',0xfff4e4,.3,emit=.14);o=prism(14,.17,.17,-.13,.13,m,0,0,e,.05);o.rotation_euler=(0,PI/2,0);o=prism(14,.174,.174,-.035,.035,w,0,0,e,.0);o.rotation_euler=(0,PI/2,0)
    for q in(-1,1):o=prism(8,.05,.16,0,.17,m,0,0,e,.0);o.rotation_euler=(0,q*PI/2,0);o.location=(q*.12,0,0)
    return e
CANDY=(0xff5a6e,0xffb030,0x58c8ff,0x8ce06a,0xc88cff)
def throne(x=0,z=-2.9,yaw=0):
    """a chair made of sweet wrappers"""
    G=empty();pos(G,x,0,z);rot(G,0,yaw,0);R=random.Random(3);M=[lift(pbr('th8%d'%i,'rough_linen',.6,c,nor=.9,val=1.35),c,.16) for i,c in enumerate(CANDY)]
    for j in range(3):
        for i in range(5):tb(.46,.34,1.5,M[(i+j*2)%5],-.92+i*.46,.17+j*.34,0,.06,G)
    for j in range(5):
        for i in range(5-(j==4)):tb(.46,.46,.34,M[(i*2+j)%5],-.92+i*.46+(.23 if j==4 else 0),1.20+j*.46,-.62,.07,G)
    for q in(-1,1):tb(.34,.60,1.4,M[2 if q<0 else 0],q*1.22,1.25,-.05,.08,G);candy(CANDY[(q+1)%5],G,q*1.22,1.70,.55,1.25,PI/2)
    for i in range(5):candy(CANDY[i],G,-.92+i*.46,3.28+.20*(i==2)+.08*(i%2),-.62,1.1,PI/2)
    return G
def sockline(a,b,n=7,sag=.5,seed=2,p=None):
    """socks that nobody came back for, used as flags"""
    G=empty(p);A,B_=V(a),V(b);P=[A.lerp(B_,i/16)+V((0,-4*sag*(i/16)*(1-i/16),0)) for i in range(17)];ttube([tuple(v) for v in P],1,_rm('str2',0x6a4420,.8),G,.016);S=[];C=(0xe8524a,0xf4c040,0x4aa8e0,0x70c060,0xb878e0,0xf08a3a)
    for i in range(n):
        u=(i+.5)/n;v=A.lerp(B_,u)+V((0,-4*sag*u*(1-u),0));e=empty(G);pos(e,*v);m=lift(pbr('so8%d'%(i%6),'rough_linen',.4,C[i%6],nor=1.4,val=1.35),C[i%6],.10);w=_rm('so8w',0xfff2e0,.8,emit=.06);tb(.24,.50,.13,m,0,-.28,0,.05,e);tb(.25,.09,.14,w,0,-.07,0,.03,e);tb(.25,.07,.14,w,0,-.34,0,.02,e);o=tb(.42,.21,.14,m,.10,-.55,0,.06,e);tb(.13,.215,.145,w,.27,-.55,0,.05,e);S.append(e)
    def tick(t):
        for i,e in enumerate(S):rot(e,.12*sin(t*2.1+i),.10*sin(t*1.3+i*2),.14*sin(t*2.6+i*1.7))
    return dict(G=G,S=S,tick=tick)
def jar(x,y,z,s=1,e=70,c=(1,.62,.28)):
    """a jam jar with a light in it"""
    G=empty();pos(G,x,y,z);G.scale=(s,)*3;prism(14,.20,.20,0,.40,lampm('ja8',0xffa040,7),0,0,G,.03);prism(14,.17,.17,.40,.47,GD(),0,0,G,.01);tb(.44,.07,.44,_rm('ja8w',0x6a4420,.8),0,-.03,0,.02,G);ttube([(-.17,.44,0),(-.15,.62,0),(.15,.62,0),(.17,.44,0)],1,GD(),G,.016)
    if e:LT_(e,(x,y+.3*s,z+.35),(x*.6,y,z+4),c,.45)
    return G
def signpic(txt,bg,fg,w=1000,h=340,sz=200,ol=None):
    def d(dr):
        R=random.Random(5);dr.rectangle([0,0,w,h],fill=bg)
        for i in range(70):y=R.randrange(h);x=R.randrange(w);dr.line([x,y,x+R.randrange(60,260),y+R.randrange(-3,3)],fill=ol or bg,width=3)
        dr.rectangle([14,14,w-14,h-14],outline=fg,width=10);ltext(dr,w/2,h*.48,txt,sz,fg,w-110)
    return d
def depositsign(x,z,yaw=0,lit=1):
    """a board on a post: somebody will keep your things"""
    G=empty();pos(G,x,0,z);rot(G,0,yaw,.03);wd=pbr('ds8','weathered_brown_planks',.9,0xa87848,val=1.3);tb(.20,3.0,.20,wd,0,1.5,-.08,.04,G);tb(2.15,.80,.12,wd,0,2.55,.05,.05,G);film.card(2.02,.687,ptx8('dep',1000,340,signpic('รับฝากของ','#e8c688','#5a2408',sz=210,ol='#d8b070'),emit=.30),0,2.55,.118,G);[tb(.09,.09,.06,GD(),q*.96,2.55+y,.125,.02,G) for q in(-1,1) for y in(-.28,.28)];l=lantern(x-1.25*math.cos(yaw),2.35,z+.25,.62,.6,8,0);tb(.9,.09,.09,wd,-.95,2.95,.05,.02,G)
    if lit:LT_(230*lit,(x-.9,3.4,z+1.7),(x+.1,.8,z+.6),(1,.68,.34),.7)
    return G
def nook(seed=5,amb=.50,wall=1,star=1,king=1,lamp=1,h=16,sign=0,tx=2.75,tz=-3.7,ty=-.42):
    """the alcove beside the gate. rock on three sides, open toward +z. he has lived here for three hundred years"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.62,.64,1.0),cam=.01);sky6(0,-30);L=protos();R=random.Random(seed);S=dict(L=L);fl=pbr('alf','cobblestone_floor_04',2.2,0xa89cc8,world=1,val=1.1,mix=.3,nor=1.6);tb(60,1.0,54,fl,0,-.55,-6,.05);rk=lift(pbr('nk8','rock_wall_10',3.2,0x8c82c4,val=1.15,world=1,mix=.45,nor=1.5),0x5a50a8,.14)
    if wall:tb(17,h+14,3,rk,0,(h+14)/2-.6,-6.6,.5)
    for q in(-1,1):
        for i in range(3):tb(3.4,h+8+3*i,3.6,rk,q*(5.6+.5*i+.3*(q>0)),(h+8)/2,-4.6+2.9*i,.5,None,0,q*(.28-.10*i),0,taper=(.9,.9))
    P=[]
    for q in(-1,1):
        for j in range(5):
            for i in range(6-j):P.append((q*(4.15+.20*j+R.uniform(-.2,.2)),-.05+j*.88+R.uniform(-.1,.1),-4.1+i*1.35+.5*j+R.uniform(-.3,.3)))
    for o in pile(L,P,seed,(.95,1.3),.25):o.rotation_euler[2]=-(1 if o.location.x>0 else -1)*PI/2+R.uniform(-.5,.5)
    if star:S['st']=stars8(0,10.6,h,2.9,-5.08)
    if king:
        S['th']=throne(tx,tz,ty);S['so']=[sockline((-4.6,4.7,-3.2),(.1,5.3,-4.3),6,.34,2),sockline((-.1,5.3,-4.3),(4.6,4.7,-3.2),6,.34,5)]
        D_=S['gd']=[general(i) for i in range(5)];S['ge']=[inst(D_[i],x,0,z,0,y_,0,sc_) for i,x,z,y_,sc_ in((0,-1.35,-3.5,.15,1.05),(1,-2.35,-3.3,.35,1.0),(3,-.35,-3.75,.05,1.0),(2,-3.25,-2.6,.55,1.0),(4,3.3,-1.7,-.6,.85),(1,3.9,-1.0,-.7,.8))]
    if lamp:jar(-3.55,1.72,-1.1,1.1,95);jar(3.6,1.66,-1.3,1.1,80);jar(-1.75,.02,-3.3,.9,34);jar(1.75,.02,-3.3,.9,34)
    if sign:S['sg']=depositsign(-1.55,-1.2,.10)
    S['dust']=Q=blocky.Cubes(70,5.5,7,(0xffe2b0,0xffd070,0xc8c0ff),seed,.045,2.2);S['tick']=lambda t,k=1:(Q.tick(t*.7,0,-.3,0,k),[l['tick'](t) for l in S.get('so',[])]);return S
def revset(L,seed=41):
    """what lies behind the lens: open sky and hills of lost things, for the shots that look back"""
    film.card(190,130,[m for m in bpy.data.materials if 'e6_sky' in m.name][0],0,17.4,34,None,0,PI);hl=pbr('hpk6','rough_linen',1.6,0x6a62a8,val=1.0,world=1)
    for j,(cx,cz,r0,r1,y1,m_) in enumerate(((0,24,11,2.0,6.5,80),(-11,16,7.5,1.3,4.2,50),(11,16,7.5,1.3,4.8,50))):
        prism(18,r0,r1,-1,y1,hl,cx,cz,None,.3);R7=random.Random(seed+j);pile(L,[(cx+lerp(r0,r1,u)*math.cos(a_),lerp(-1,y1,u)-.25,cz+lerp(r0,r1,u)*math.sin(a_)) for u,a_ in[(R7.random()**.8,-R7.uniform(-.15,PI+.15)) for _ in range(m_)]],seed+9+j,(1.0,1.6),.4)
def gone(J):use(J,0,-60,0,0);pos(J['root'],0,-60,0);tags(0,J)
def headto(J,p,k=1):
    """move the whole body so that the middle of the head is at p (stage point)"""
    bpy.context.view_layer.update();h=J['head'].matrix_world@V((0,0,.45));J['root'].location+=(W(*p)-h)*k
class Five8:
    """the five parcels, put down beside the wall"""
    def __init__(s,x=-2.5,z=.2,yaw=.25):
        s.P=[Parcel7(i) for i in range(5)];s.home(x,z,yaw)
    def home(s,x=-2.5,z=.2,yaw=.25,on=(1,1,1,1,1)):
        y=-60 if not on[4] else 0;s.P[4].set(x,y,z,yaw,0,0,1,.62);y=s.P[4].h_*.62
        for i,(dx,dz,w) in enumerate(((.10,.05,.2),(-.12,0,-.12),(.08,.04,.1),(-.04,0,-.2))):
            p=s.P[i];p.set(x+dx,y if on[i] else -60,z+dz,yaw+w,0,0,1,.80);y+=p.h_*.80*(on[i]>0)
# ---------------------------------------------------------------- what he remembers
class Demon8:
    """the shadow he would like to have: horns, claws, a mouth as wide as the wall"""
    def __init__(s,z=-4.9):
        G=s.G=empty();pos(G,0,0,z);k=_rm('dmk8',0x140626,1.0,alpha=.72);s.z=z;B=s.B=empty(G);tb(3.0,1.7,.02,k,0,1.25,0,.06,B);H=s.H=empty(B);pos(H,-1.5,2.12,0);tb(3.1,.62,.02,k,1.5,.45,0,.06,H)
        for q,x in((-1,.55),(1,2.45)):msh([(x-.34,.70,0),(x+.34,.70,0),(x+q*.62,1.75,0)],[(0,1,2)],k,H,0)
        for i in range(5):msh([(-1.2+.6*i-.22,2.08,0),(-1.2+.6*i+.22,2.08,0),(-1.2+.6*i,2.52,0)],[(0,1,2)],k,B,0);msh([(.3+.6*i-.22,.16,0),(.3+.6*i+.22,.16,0),(.3+.6*i,-.26,0)],[(0,1,2)],k,H,0)
        s.A=[]
        for q in(-1,1):
            a=empty(B);pos(a,q*1.45,1.5,0);tb(.46,1.9,.02,k,0,.85,0,.08,a);[msh([(x-.14,1.75,0),(x+.14,1.75,0),(x*1.9,2.65,0)],[(0,1,2)],k,a,0) for x in(-.26,0,.26)];s.A.append((a,q))
        [setattr(o,'visible_shadow',False) for o in G.children_recursive]
    def set(s,x,y,sc,t,op=.5,arm=.5):
        pos(s.G,x,y,s.z);s.G.scale=(max(.001,sc),1,max(.001,sc));rot(s.H,0,0,op*.55)
        for a,q in s.A:rot(a,0,0,-q*(arm+.10*sin(t*5+q)))
class Shadow8:
    """a shadow play on the wall: a man in the rain puts his cloak round a parcel and walks away. everything black on a warm patch of light, x,y in wall units"""
    def __init__(s,z=-5.0,w=8.4,h=6.2,y=3.9):
        s.z=z;G=s.G=empty();pos(G,0,0,z)
        d=bpy.data.lights.new('shl','SPOT');d.energy=34000;d.color=(1,.40,.07);d.spot_size=.86;d.spot_blend=.28;d.shadow_soft_size=.05;o=s.sp=bpy.data.objects.new('shl',d);bpy.context.scene.collection.objects.link(o);o.location=W(0,y-.2,z+9.5);o.rotation_mode='QUATERNION';o.rotation_quaternion=(W(0,y,z)-o.location).to_track_quat('-Z','Y');d.use_shadow=False
        k=s.k=_rm('shk8',0x07030c,1.0);k2=_rm('shk8b',0x1c0c22,1.0)
        def P(p):return lambda a,b,x,y_,r=.02,rz=0,tp=None:tb(a,b,.02,k,x,y_,0,r,p,0,0,rz,**(dict(taper=tp) if tp else {}))
        M=s.M=empty(G);q=P(M);q(.78,.74,0,2.86,.10);q(.90,.22,0,3.26,.05);q(1.3,.10,0,3.16,.03);q(1.02,1.30,0,1.86,.06);s.LG=[]   # head with a hat, body
        for x in(-.25,.25):e=empty(M);pos(e,x,1.25,0);P(e)(.36,1.25,0,-.62);s.LG.append(e)
        s.AR=[]
        for x in(-.50,.50):e=empty(M);pos(e,x,2.34,.03);P(e)(.30,1.15,0,-.50);s.AR.append(e)
        C=s.C=empty(G);o=msh([(-.62,0,.04),(.62,0,.04),(1.02,-1.95,.04),(-1.02,-1.95,.04)],[(0,1,2,3)],k2,C,0)
        B=s.B=empty(G);P(B)(1.10,.86,0,.43,.03);P(B)(1.24,.16,0,.90,.03);tb(.14,.90,.02,k2,0,.45,.02,0,B)
        s.rn=[tb(.028,.46,.012,_rm('shr8',0xfff0c8,1,emit=.5),0,0,.06,0,G,0,0,-.22) for _ in range(54)];R=random.Random(7);s.rp=[(R.uniform(-w*.44,w*.44),R.uniform(0,1),R.uniform(1.0,1.5)) for _ in s.rn];s.h,s.y=h,y
        P(G)(w*.90,.10,0,y-h/2+.28,0)
    def set(s,t,man=(0,1),walk=0,arms=(0,0),cloak=None,box=(1.6,0),wave=0,rain=1,sc=.92):
        """man x and facing, cloak (x,y,width) when it is no longer on his shoulders"""
        g=s.y-s.h/2+.33;x,f_=man;pos(s.M,x,g+.06*abs(sin(walk*PI))*(walk!=0),.02);s.M.scale=(sc*f_,sc,sc)
        for e,q in zip(s.LG,(-1,1)):rot(e,0,0,q*.42*sin(walk*PI))
        rot(s.AR[0],0,0,arms[0]);rot(s.AR[1],0,0,arms[1]+wave)
        if cloak is None:pos(s.C,x,g+2.42*sc,.06);s.C.scale=(sc,1,sc)
        else:pos(s.C,cloak[0],g+cloak[1],.10);s.C.scale=(cloak[2],1,cloak[3])
        pos(s.B,box[0],g+box[1],.05);s.B.scale=(sc,1,sc)
        for o,(x0,p,v) in zip(s.rn,s.rp):
            u=(p+t*v)%1;pos(o,x0-.22*(u*s.h),s.y+s.h/2-.3-u*(s.h-.6),.07);hide(o,not rain)
# ---------------------------------------------------------------- what comes for things that have expired
def hazard(dr):
    dr.rectangle([0,0,1024,128],fill='#f4b020')
    for i in range(-2,12):x=i*110;dr.polygon([(x,128),(x+64,128),(x+150,0),(x+86,0)],fill='#2a2030')
class Sweeper:
    """a street sweeper as tall as a building, with the face of somebody who only does his job. front at z=0, faces +z"""
    def __init__(s,sc=1.0):
        s.sc=sc;G=s.G=empty();B=s.B=empty(G);og=lift(pbr('sw8','rough_linen' if 0 else 'fabric_leather_02',1.6,0xe8762a,val=1.45,mix=.25,nor=.5),0xc04a10,.14);gy=pbr('sw8g','medieval_blocks_03',2.4,0x8a86a8,val=1.1,mix=.3,nor=.7);ir=_rm('sw8i',0x4a4c62,.38,metal=.7,emit=.04);dk=_rm('sw8d',0x1a1226,.8);st=_rm('sw8t',0xc8ccd8,.30,metal=.75,emit=.05);hz=ptx8('haz',1024,128,hazard,emit=.20);R=random.Random(3)
        tb(8.6,4.3,9.0,og,0,7.0,-4.9,.35,B);tb(8.6,4.0,6.0,og,0,3.1,-6.6,.3,B);[tb(1.02,3.9,2.7,og,q*3.76,3.05,-2.45,.10,B) for q in(-1,1)];tb(8.9,.5,9.2,ir,0,4.85,-4.9,.1,B);tb(8.6,1.15,1.6,og,0,5.35,-.75,.25,B);[tb(1.15,3.3,1.9,og,q*3.78,3.15,-.9,.22,B) for q in(-1,1)];tb(8.9,1.1,2.3,ir,0,1.05,-.7,.2,B);film.card(8.2,.85,hz,0,1.05,.47,B);film.card(8.0,.62,hz,0,5.40,.07,B)
        tb(6.5,3.6,.3,dk,0,3.0,-3.4,.0,B);s.gl=_rm('sw8m',0xff5a20,.6,emit=.5);tb(6.2,3.3,.1,s.gl,0,3.0,-3.2,0,B);[tb(.3,3.6,2.4,dk,q*3.1,3.0,-2.2,0,B) for q in(-1,1)];tb(6.3,.2,2.3,dk,0,1.12,-2.15,0,B)
        s.R=[]
        for j,(y,z) in enumerate(((4.15,-1.05),(1.85,-.95))):
            e=empty(B);pos(e,0,y,z);o=prism(10,.66,.66,-3.1,3.1,ir,0,0,e,.05);o.rotation_euler=(0,PI/2,0)
            for i in range(8):
                for a in range(5):q=a*2*PI/5+(i%2)*PI/5+j*.3;f=empty(e);pos(f,-2.72+.777*i,0,0);rot(f,q,0,0);tb(.50,.52,.46,st,0,.82,0,.07,f,taper=(.55,.55))
            s.R.append(e)
            for f in[e]:
                d=baked(f,'rol%d'%j)
                if len(d.vertices):inst(d,p=f)
        s.E=[]
        for q in(-1,1):
            E=empty(B);pos(E,q*2.25,7.25,-.38);disc(1.12,.30,ir,0,0,0,E,24,.05);disc(.92,.20,_rm('sw8e',0xff4a30,.3,emit=2.6),0,0,.12,E,24,.04);p=empty(E);disc(.40,.16,dk,0,0,.22,p,18,.03);disc(.13,.14,_rm('jew',0xffffff,.2,emit=1.2),-.15,.16,.28,p,10,.01);ld=empty(E);tb(2.2,1.25,.36,og,0,.0,.14,.12,ld);s.E.append((p,ld,q))
        def sg(txt,bg):return ptx8('swz%d'%(sum(ord(c)*(i+3) for i,c in enumerate(txt))%99991),1200,240,signpic(txt,bg,'#fff2d8',1200,240,150,bg),emit=.55)
        s.S=[]
        for k,(tx,bg) in enumerate((('เก็บของหมดอายุ','#8a1e14'),('ไม่พบสิ่งกีดขวาง','#1e7a4a'),('กำลังนำส่ง ห้ามแตะ','#b06a10'),('ขออภัยครับ','#2a5ab0'))):e=empty(B);pos(e,0,10.25,-.60);tb(5.9,1.30,.16,ir,0,0,-.10,.05,e);film.card(5.7,1.14,sg(tx,bg),0,0,.0,e);s.S.append(e)
        s.sign(0);s.bc=empty(B);pos(s.bc,0,9.25,-4.2);prism(14,.75,.55,0,.9,_rm('sw8b',0xffa020,.25,emit=3.5),0,0,s.bc,.1);tb(.2,1.0,1.25,ir,0,.45,.45,.05,s.bc)
        [tb(.5,2.4,.5,ir,q*3.2,10.2,-6.5,.1,B) for q in(-1,1)]
        s.W=[]
        for q in(-1,1):
            for z in(-2.4,-5.0,-7.6):e=empty(G);pos(e,q*4.35,1.25,z);o=prism(16,1.25,1.25,-.42,.42,dk,0,0,e,.12);o.rotation_euler=(0,PI/2,0);[tb(.90,.28,.28,ir,0,1.15*math.cos(a),1.15*math.sin(a),.05,e,a,0,0) for a in[i*PI/4 for i in range(8)]];o=prism(8,.5,.5,-.46,.46,og,0,0,e,.05);o.rotation_euler=(0,PI/2,0);s.W.append(e)
        s.BR=[]
        for q in(-1,1):e=empty(G);pos(e,q*3.5,.35,1.15);prism(12,1.05,.55,-.05,.32,ir,0,0,e,.04);[tb(.16,.45,.62,_rm('sw8y',0xf4d060,.9),1.18*math.cos(a),-.10,1.18*math.sin(a),.03,e,0,-a+PI/2,0) for a in[i*PI/9 for i in range(18)]];s.BR.append((e,q))
        # the trunk
        s.P=[empty() for _ in range(11)];[prism(12,.60,.60,-.55,.55,ir if i%2 else og,0,0,e,.10) for i,e in enumerate(s.P)];s.N=empty();prism(16,1.45,.62,-1.25,.35,og,0,0,s.N,.08);prism(16,1.52,1.52,-1.45,-1.20,ir,0,0,s.N,.06);prism(16,1.25,1.25,-1.43,-1.36,dk,0,0,s.N,0)
        s.LD=[LT_(0,(q*2.25,7.2,.4),(q*1.0,1.0,11),(1,.34,.22),.6) for q in(-1,1)];s.sc_=_rm('sw8s',0xff4030,.3,emit=.5,alpha=.07);s.SC=empty();tb(9,.03,13,s.sc_,0,0,6.5,0,s.SC);[setattr(o,'visible_shadow',False) for o in s.SC.children];s.BRr=tb(5.2,.07,.07,_rm('sw8q',0xff6040,.3,emit=5),0,-60,0,.03);s.BRr.visible_shadow=False;s.bar(None);s.pipe((0,60,0),(0,61,0),(0,62,0),(0,63,0))
    def sign(s,k):[hide(e,i!=k) for i,e in enumerate(s.S)]
    def bar(s,y,z=0,x=0,w=1):
        """the line of light that reads what is in the way"""
        pos(s.BRr,x,-60 if y is None else y,z);s.BRr.scale=(w,1,1)
    def set(s,x,z,yaw=0,t=0,roll=0,bob=.05,lid=.25,lx=0,ly=-.5,brow=.25,spin=1,tilt=0,lights=1,scan=None,y=0,sc=None):
        """lid 0 open .. 1 shut. brow>0 cross, <0 sorry. spin turns the teeth, scan -1..1 height of the red sheet"""
        c=sc or s.sc;pos(s.G,x,y,z);rot(s.G,0,yaw,0);s.G.scale=(c,)*3;pos(s.B,0,bob*abs(sin(t*13)),0);rot(s.B,tilt,0,.006*sin(t*17))
        for e,d in zip(s.R,(1,-1)):rot(e,d*spin,0,0)
        for p,ld,q in s.E:pos(p,lx*.38,ly*.38,0);pos(ld,0,1.55-1.25*lid,0);rot(ld,0,0,q*brow)
        for e in s.W:rot(e,roll,0,0)
        for e,q in s.BR:rot(e,0,q*spin*1.4,0)
        rot(s.bc,0,t*7,0);M=Matrix.Translation(W(x,y,z))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(c,4);s.M=M
        for o,q in zip(s.LD,(-1,1)):o.data.energy=620*lights*c*c;o.location=M@V((q*2.25,-.6,7.2));d=(M@V((q*1.2+lx*3,-11,1.2+ly)))-o.location;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('-Z','Y')
        if scan is None:pos(s.SC,0,-60,0)
        else:s.SC.matrix_world=M@Matrix.Translation(V((0,-.6,6.6)))@Matrix.Rotation(.30+.22*scan,4,'X')@Matrix.Identity(4)
    def pipe(s,a,b,c,d):
        """a bent pipe through four stage points, the funnel at the last"""
        a,b,c,d=[V(W(*q)) for q in(a,b,c,d)];B=lambda u:a*(1-u)**3+b*3*u*(1-u)**2+c*3*u*u*(1-u)+d*u**3;n=len(s.P);k=s.sc
        for i,e in enumerate(s.P):
            u=(i+.2)/n;p=B(u);T_=(B(min(1,u+.02))-B(max(0,u-.02)));ln=(B((i+1)/n)-B(i/n)).length;e.matrix_world=Matrix.Translation(p)@T_.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal(V((k,k,ln/.95,1)))
        T_=(B(1)-B(.96));s.N.matrix_world=Matrix.Translation(d)@(-T_).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Scale(k,4)
# ---------------------------------------------------------------- paper and light
def jobpic(k):
    """0 new job, 1 name line empty, 2 name written"""
    def d(dr):
        dr.rectangle([0,0,900,1100],fill='#fff6e2');dr.rectangle([0,0,900,210],fill='#ff7a14');ltext(dr,450,112,'งานใหม่' if k==0 else 'ชื่อพัสดุ',140,'#ffffff',800)
        if k==0:
            for y,a,b in((350,'ผู้รับ','อ่านไม่ออก'),(570,'ค่าส่ง','0 บาท')):dr.rounded_rectangle([50,y-90,850,y+100],34,fill='#ecdcb8');ltext(dr,190,y+4,a,84,'#a8683a',230);ltext(dr,580,y+4,b,112,'#3a1c0a',500)
            dr.rounded_rectangle([130,760,770,980],60,fill='#ff6a00');ltext(dr,450,868,'รับงานนี้',150,'#ffffff',580)
        else:
            dr.line([110,760,790,760],fill='#b89a70',width=14)
            if k==2:ltext(dr,450,590,'โมจิ',330,'#c03a08',700)
            else:[dr.ellipse([x-42,578,x+42,662],fill='#ff7a14') for x in(290,450,610)]
    return d
class Job8:
    def __init__(s,w=1.35):
        s.G=empty();h=w*1100/900;tb(w+.10,h+.10,.07,_rm('sc6',0xff7a14,.35,emit=.8),0,0,-.04,.05,s.G);s.C=[film.card(w,h,ptx8('jobb%d'%k,900,1100,jobpic(k),emit=.42),0,0,.002*k,s.G) for k in range(3)]
    def set(s,k,x,y,z,yaw=0,sc=1,tilt=0,roll=0):[hide(c,i!=k) for i,c in enumerate(s.C)];pos(s.G,x,y,z);rot(s.G,tilt,yaw,roll);s.G.scale=(max(.001,sc),)*3
class Expired:
    """a red ticket that pops out: it expires today"""
    def __init__(s,w=1.7):s.G=empty();tb(w+.10,w*.34+.10,.07,_rm('ex8',0xa01810,.35,emit=.9),0,0,-.04,.04,s.G);film.card(w,w*.34,ptx8('exp',1000,340,signpic('หมดอายุวันนี้','#d8281e','#fff2d8',sz=170,ol='#d8281e'),emit=.75),0,0,.0,s.G)
    def set(s,x,y,z,yaw=0,sc=1,roll=0,tilt=0):pos(s.G,x,y,z);rot(s.G,tilt,yaw,roll);s.G.scale=(max(.001,sc),)*3
class Stamp8:
    """a big rubber stamp"""
    def __init__(s):
        G=s.G=empty();wd=pbr('stp8','weathered_brown_planks',.6,0xb07038,val=1.35);tb(1.5,.28,.78,wd,0,.18,0,.06,G);tb(1.44,.08,.72,_rm('stp8r',0xd8281a,.5,emit=.25),0,.0,0,.02,G);prism(14,.17,.13,.30,.80,wd,0,0,G,.03);tball(.27,0,.98,0,wd,G);prism(14,.19,.19,.34,.42,GD(),0,0,G,.01)
    def set(s,x,y,z,rx=0,ry=0,rz=0,sc=1):pos(s.G,x,y,z);rot(s.G,rx,ry,rz);s.G.scale=(sc,)*3
def droplet():
    m=_rm('tea8',0x9fdcff,.10,emit=.9);e=empty();tball(.052,0,-.02,0,m,e,(1,1.15,.7));prism(10,.040,.003,.005,.105,m,0,0,e,0);return e
class Wind:
    """thin pale streaks that are pulled along a curve into a mouth"""
    def __init__(s,n=26,seed=4,c=0xe8ecff):
        m=_rm('wnd8',c,1,emit=.55,alpha=.45);R=random.Random(seed);s.O=[tb(.022,.022,1.0,m,0,-60,0,0) for _ in range(n)];s.q=[(R.random(),R.uniform(0,2*PI),R.uniform(.5,1),R.uniform(1.0,1.7)) for _ in range(n)];[setattr(o,'visible_shadow',False) for o in s.O]
    def set(s,t,a,b,r0=3.0,r1=.5,k=1,sp=1.3):
        a,b=V(W(*a)),V(W(*b));ax=(b-a).normalized();u=ax.orthogonal().normalized();v=ax.cross(u)
        for o,(p,g,rr,vv) in zip(s.O,s.q):
            q=(p+t*sp*vv)%1;P=lambda q:a.lerp(b,q)+(u*math.cos(g+2.2*q)+v*math.sin(g+2.2*q))*lerp(r0*rr,r1*rr,q**.6)
            if k<=0:pos(o,0,-60,0);continue
            x=P(q);y=P(min(1,q+.05));d=y-x;ln=max(.05,d.length*2.2*k);o.matrix_world=Matrix.Translation(x)@d.to_track_quat('Y','Z').to_matrix().to_4x4()@Matrix.Diagonal(V((1,ln*math.sin(PI*min(1,q*1.05)),1,1)))
def crumb(seed=2,w=.62):
    """half a loaf that somebody kind gave him, wrapped in a cloth"""
    G=empty();br=lift(pbr('br8','rough_linen',.5,0xd89a4e,nor=1.2,val=1.35),0xb06a20,.10);cr=_rm('br8c',0xfff0cc,.85,emit=.10);tb(w,w*.58,w*.72,br,0,0,0,.14,G);tb(.03,w*.50,w*.62,cr,-w*.49,0,0,.012,G);[tb(.035,.02,w*.52,_rm('br8k',0x8a4a18,.8),-w*.18+i*w*.24,w*.285,0,.006,G,0,.35,0) for i in range(3)];return G
def steam(n=14,c=0xffffff):
    """two puffs that come out of his ears"""
    m=_rm('stm8',c,1,emit=.5);P=[tb(.17,.17,.17,m,0,-60,0,.06) for _ in range(n)]
    def tick(t,x,y,z,w=.75,k=1,sc=1):
        for i,o in enumerate(P):
            u=(t*1.9+i/n*2)%1 if k else 1;q=1 if i%2 else -1;s_=sc*(.35+1.0*u)*(1-u)*2.0*k
            if s_<.02:pos(o,0,-60,0);continue
            pos(o,x+q*(w+.75*u)*sc,y+(.30*u+.05*sin(i*3))*sc,z+.08*sin(i*5));rot(o,u*3+i,u*2,i);o.scale=(s_,)*3
    return tick
def belly(seed=7,n=365):
    """the inside of him. much bigger than the outside, dark like a night with very small lights in it"""
    wetness(0);env('gruntowa-meadow-after',.34,1.0,tint=(.66,.52,1.0),cam=.01)
    def d(dr):
        import numpy as np
        from PIL import Image
        y,x=np.mgrid[0:512,0:512].astype('f4')/512;g=np.exp(-((x-.5)/.42)**2-((y-.62)/.45)**2);a=np.stack([26+86*g,14+40*g,62+120*g],-1);dr._image.paste(Image.fromarray(a.astype('u1')),(0,0))
    film.card(190,150,ptx8('bel',512,512,d,emit=.95,rough=1),0,4,-60);R=random.Random(seed);G=empty();D_=[]
    for i,c in enumerate((0xffd070,0xfff0c0,0xffa860)):e=empty();tball(1,0,0,0,_rm('be8%d'%i,c,.3,emit=7),e);D_.append(baked(e,'bl%d'%i));e.location=(0,0,-90)
    L=[]
    for i in range(n):z=-4-R.random()**1.5*46;r=(R.uniform(.5,1)**.5)*(4+abs(z)*.55);a=R.uniform(0,2*PI);L.append((inst(D_[i%3],0,0,0,0,0,0,R.uniform(.035,.075)*(1+abs(z)*.035)),r,a,z,R.uniform(.03,.10)*(1 if i%2 else -1)))
    def tick(t):
        for o,r,a,z,v in L:q=a+v*t;pos(o,r*math.cos(q),2.2+.72*r*math.sin(q)+.12*sin(t*2+a*5),z)
    return dict(tick=tick,D=D_)
NINE=('โบ','ต้น','พลอย','โชค','อิน','ก้อง','ฝน','นุ่น','เมฆ')
def ninetags(p=None,w=.50,n=9,r=.55):
    """nine paper names on one string"""
    G=empty(p);L=[]
    for i in range(n):e=empty(G);u=(i-(n-1)/2)/((n-1)/2);pos(e,u*r,-.10*(1-u*u),.02*(i%3));g=ntag(NINE[i],e,w);L.append((e,u));
    ttube([(u*r,-.10*(1-u*u),0) for u in[-1+j/6 for j in range(13)]],1,_rm('str2',0x6a4420,.8),G,.014)
    def tick(t,a=.10):
        for i,(e,u) in enumerate(L):rot(e,.05*sin(t*2+i),0,-.55*u*0+u*.30+a*sin(t*2.6+i*1.1))
    return G,tick
def ninefall(p=None,w=.44):
    """the same nine names on a string that hangs down, two by two, so that a tall picture can read them"""
    G=empty(p);L=[];Q=[(0,-.16)]+[(q*.245,-.16-.235*(i//2+1)+(.06 if q>0 else 0)) for i,q in enumerate((-1,1)*4)]
    for i,(x,y) in enumerate(Q):e=empty(G);pos(e,x*.4,y+.10,.02*(i%3));h=empty(e);pos(h,x*.6,-.10,0);ntag(NINE[i],h,w);L.append(e)
    ttube([(0,0,0),(.03,-.3,-.01),(-.03,-.6,-.01),(.02,-.9,-.01),(0,-1.15,-.01)],1,_rm('str2',0x6a4420,.8),G,.014)
    def tick(t,a=.10):
        for i,e in enumerate(L):rot(e,.05*sin(t*2+i),0,a*sin(t*2.2+i*.35))
    return G,tick
def hill8(L,cx=0,cz=-17,r=9,h=5.5,seed=61,n=90):
    """a hill of lost things that can be taken away again"""
    G=[prism(18,r,1.8,-1,h,pbr('hpk6','rough_linen',1.6,0x6a62a8,val=1.0,world=1),cx,cz,None,.3)];R7=random.Random(seed);G+=pile(L,[(cx+lerp(r,1.8,u)*math.cos(a_),lerp(-1,h,u)-.25,cz+lerp(r,1.8,u)*math.sin(a_)) for u,a_ in[(R7.random()**.8,R7.uniform(-.15,PI+.15)) for _ in range(n)]],seed+9,(1.0,1.6),.4);return lambda on:[hide(o,not on) for o in G]
def light8(k=1.0,key=620,tz=0,ty=1.6,warm=300,px=-3.2,fill=180):
    """cool key from the left of the lens, violet rim, warm lamps behind"""
    a=light6(k,key,px,tz,ty,1,fill);b=LAY(rl((3.6,2.6,tz-1.4),(0,ty*.8,tz),warm*k,(1,.66,.34),1.2));return(*a,b)
__all__=[k for k in globals() if not k.startswith('__')]
