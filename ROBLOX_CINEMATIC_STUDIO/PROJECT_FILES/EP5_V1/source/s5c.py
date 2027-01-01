"""EP.5 third part: the wish has a price, and nobody looks at him."""
from s5b import *
from s5b import _rm
WD=('ราคาของพร','คือผู้แบก')
def hallow(crew=1,cut=1,z=0,loose_=1,ring=1,pil=lambda x,z:1,rev=0):
    """the island of the wish, the golden ring behind, the loose stone in the middle"""
    S=depth5(far=-44,z1=-38,x0=11,warm=1,fl=0,rev=rev,z0=44 if rev else 14);H_=halo();_tk=S['tick'];S['tick']=lambda t,z=2,v=1.5:(_tk(t,z,v),H_(t));S['I']=isle(z,ring=ring,hole=1.55 if loose_ else 0,pil=pil);S['W']=S['I'].get('W');S['L']=loose(z) if loose_ else None
    if S['L']:
        for v,c in(('?',0xb060ff),('999',0xffc840)):
            T=txt(v,c,.72,3.4,0);T.parent=S['L'].G;pos(T,0,.40,1.24);T.rotation_euler=(0,0,0);S['L'].T.append(T);hide(T)
        def say(i):[hide(T,k!=i) for k,T in enumerate(S['L'].T)]
        S['say']=say
    return S
def cutend(J,side=0,ln=.55):
    """a piece of rope still tied to them, the end cut clean"""
    rp=pbr('rop5','fabric_leather_02',.25,0xc8a468,nor=2.2,val=1.25);w=_rm('cutw',0xf2e2b8,.7,emit=.35);T=J['torso'];G=empty(T);pos(G,side,.28,.40);ttube([(0,0,0),(.03,-ln*.4,.07),(0,-ln*.8,.05),(.02,-ln,.05)],1,rp,G,.045);o=prism(12,.047,.047,-.008,.008,w,0,0,G,0);pos(o,.02,-ln-.01,.05);return G
def knife(p=None):
    G=empty(p);st=_rm('kn5',0xcfd8e8,.18,metal=.9);h=_rm('pks',0x4a3020,.7);tb(.10,.30,.07,h,0,-.15,0,.02,G);tb(.18,.04,.09,GD(),0,.02,0,.01,G);tb(.085,.42,.022,st,0,.25,0,.004,G,taper=(.25,1));return G
def stand(J,x,z,yaw,t,y=0,i=0,lead=.1,**k):
    """somebody standing in a talk shot; never quite still"""
    use(J,0,0,0,yaw);pose(J,torso=(.015*sin(t*1.9+i),.02*sin(t*1.3+i),.012*sin(t*1.6+i)),head=(k.pop('hx',0)+.02*sin(t*2.3+i),k.pop('hy',0)+.03*sin(t*1.7+i),k.pop('hz',0)+.025*sin(t*1.5+i)));fst(J,x,z,yaw,lead=lead,y=y);mlook(J,**k)
def down(J,a=.66,y=.08,z=.22,i=0,t=0):[hand(J,sd,lambda q=q:T_(J,q*a,y+.015*sin(t*2+i),z)(),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))]
def crewkey(z=4,e=430):return kk(e*1.38,-3.0,5.0,z+5,fill=250,rc=(1,.76,.42))
# 17 --- four pieces delivered, none broken
@shot(3.2)
def done():
    S=hallow();n=ren();P=Pack5(n);g=gork(shield=0);s=serena();l=livia();a=alden3();staffs(s);[belt(J) for J in(n,s,l,g)];crewkey(4.2);CF=blocky.Cubes(60,3.4,5,(0xffe2a0,0xfff6d8,0xc8b0ff),6,.05,4)
    def f(t,u):
        S['tick'](t,1);S['W']['set'](t,1);S['L'].set(.0,k=1+.2*sin(t*3));A=t<1.75;v=max(0,t-1.75);P.sway(t,.05,6);CF.tick(t,0,1,2,1.2);sa=ss(.10,.30,t)*(1-ss(1.50,1.72,t));br=abs(sin(t*7));tags(1,n);tags(0 if A else 1,l,a);tags(0,g,s)
        use(n,0,0,0,0);pose(n,torso=(-.04+.02*br,0,.03*sin(t*6)*(1-sa)),head=(-.05-.10*ss(2.0,2.3,t),.10*sin(t*2)*(1-sa),.05+.06*sin(t*6)*(t>1.7)));fst(n,-.15 if A else .0,4.6,0,lead=.08);H=lambda x,y,z:n['head'].matrix_world@V((x,-z,y));hand(n,'R',lambda:T_(n,-.66,.10,.20)().lerp(H(-.74,.40,.34),sa).lerp(T_(n,-.55,.92+.06*br,.60)(),ss(1.7,2.0,t)),(-1,-.1,-.3));hand(n,'L',lambda:T_(n,.66,.08,.18)().lerp(T_(n,.55,.92+.06*br,.60)(),ss(1.7,2.0,t)),(1,-.5,-.2));mlook(n,eye=1.0-.85*ss(1.95,2.1,t),brow=.1,browY=.7,smile=1.1,mouth=max(1.35*mv(80,t,.60),.55*ss(1.9,2.1,t)*(.7+.3*br)))
        for i,(J,x,z,y) in enumerate(((g,1.75,2.9,-.25),(s,-1.95,2.7,.25),(l,-3.6,1.55,.1),(a,3.6,1.35,-.1)) if A else ((g,3.25,2.3,-.35),(s,-3.2,2.3,.35),(l,-1.58,2.9,.1),(a,1.58,2.9,-.1))):
            L_=ss(1.70+.07*i,1.95+.07*i,t);b=abs(sin(t*8+i*1.3));use(J,0,0,0,y);pose(J,torso=(.02-.16*L_+.10*L_*b if J is not a else .02,0,.05*sin(t*4+i)*L_),head=(-.02-.14*L_+.06*b*L_,(.16 if x<0 else -.16)*(1-.5*L_),.07*sin(t*5+i)*L_));fst(J,x,z,y);[hand(J,sd,lambda J=J,q=q:T_(J,q*.64,.15,.35)().lerp(T_(J,q*.30,.62+.05*b,.50)() if J is not g else T_(J,q*.62,.50+.06*b,.40)(),L_ if J is not s or q>0 else 0),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))]
            mlook(J,eye=lerp(1.0,.12 if J is not a else .6,L_),brow=-.1,browY=.6,smile=.3+.8*L_,mouth=(.08+.55*L_*(.6+.4*b)) if J is not a else .04)
        hand(s,'R',lambda:T_(s,-.70,.52,.44)(),(-1,-.6,-.2));skirtk(s,t);skirtk(l,t)
        cam(t,1.75,lambda:LK((-.34+t*.12,2.15,11.5-t*.35),(-.05,2.48,4.4),40,-.03+.03*t,focus=(-.1,2.4,5.2),f=3.0),lambda:LK((.28-v*.18,2.75,15.0-v*.6),(0,2.42,3.0),41,.03-.03*v,focus=(0,2.4,4.2),f=5))
    return f
# 18 --- the price
@shot(3.2)
def price():
    S=hallow();W_=S['W'];n=ren();P=Pack5(n);g=gork(shield=0);s=serena();l=livia();a=alden3();staffs(s);crewkey(4.2,380);K1=KEY(260,(-3,5,2),(0,3,-4));T1,m1=tablet('e5prc',[(WD[0],315,210,'#ffe9b8'),(WD[1],575,270,'#ffb648')]);Q=blocky.Cubes(60,2.9,5.6,(0xffe2a0,0xfff6d8),6,.055,9);RG=LT_(0,(0,3.5,-4.2),(0,1.8,4),(1,.80,.42),2.5)
    def f(t,u):
        S['tick'](t,1);A=t<1.60;v=max(0,t-1.60);sp=ss(.15,.9,t);W_['set'](t+1.6*t*t*.5,1+.5*sp,.35);S['L'].set(0,k=1+.6*sp);k=ss(.55,1.0,t);pos(T1,0,lerp(13.5,8.3,k)+.35*bump(.9,1.2,t)*0+.05*sin(t*2.2),-6.3);rot(T1,.04*sin(t*1.9),0,.02*sin(t*1.5)+.10*(1-k));em(m1,.3+4.6*ss(.85,1.15,t)+.5*sin(t*6));Q.tick(t*(.6+sp),0,.8,-5.2,1);RG.data.energy=420*sp;P.sway(t,.03,4)
        if A:
            for i,(J,x,z,y) in enumerate(((n,-.25,4.3,PI),(g,2.05,3.2,PI-.3),(s,-2.2,3.3,PI+.3))):stand(J,x,z,y,t,i=i,hx=-.10*ss(.2,.7,t));down(J,i=i,t=t)
            stand(l,-3.2,1.6,PI+.6,t);stand(a,3.2,1.4,PI-.6,t);down(l);down(a);tags(1,n);tags(0,g,s,l,a)
        else:
            stand(n,.02,4.6,0,t,hx=-.10,hy=.05,eye=1.25,brow=-.2,browY=.9,smile=.35*(1-ss(2.3,2.7,t)),mouth=.16,ly=.35);down(n,t=t);lk=ss(2.0,2.35,t)
            for i,(J,x,z,y,hy) in enumerate(((g,1.75,3.0,-.2,-.4),(s,-1.8,2.9,.2,.4),(l,-3.1,2.0,.3,.3),(a,3.1,1.9,-.3,-.3))):stand(J,x,z,y,t,i=i,hy=hy*0,hx=.22*lk,eye=.9-.25*lk,brow=-.5*lk,browY=.5,smile=.1-.5*lk,ly=-.8*lk,lx=(.5 if x>0 else -.5)*lk);down(J,i=i,t=t)
            tags(1,n);tags(0,l,a,g,s)
        hand(s,'R',lambda:T_(s,-.70,.52,.44)(),(-1,-.6,-.2));skirtk(s,t);skirtk(l,t)
        cam(t,1.60,lambda:LK((.5-t*.25,2.05+.10*t,12.6-t*.7),(.0,4.55+.2*t,-3),48,-.03+.03*t,focus=(0,6.0,-5),f=7),lambda:LK((.22-v*.14,2.20,11.4-v*.4),(.02,2.50,4.3),39,.03-.03*v,focus=(0,2.4,5.2),f=2.8))
    return f
# 19 --- he does not charge for that
@shot(3.6)
def fee():
    S=hallow();n=ren();P=Pack5(n);belt(n);g=gork(shield=0);s=serena();l=livia();staffs(s);crewkey(4.2);EXT=LT_(70,(0,2.6,8.6),(0,2.5,5),(1,.84,.62),.8)
    def f(t,u):
        S['tick'](t,1);S['W']['set'](t,1.1);S['L'].set(0,k=1);A=t<1.90;v=max(0,t-1.90);P.sway(t,.04,5);nd=ss(.30,.5,t);wv=ss(1.0,1.25,t)*(1-ss(2.45,2.75,t));fd=ss(2.75,3.25,t)
        use(n,0,0,0,0);pose(n,torso=(.03+.03*sin(t*3),.03*sin(t*4),.04*sin(t*3.4)),head=(-.03+.08*bump(.28,.62,t),.12*sin(t*5)*wv+.12*fd,.08*sin(t*3)*(1-fd)));fst(n,0,4.6,0,lead=.1);hand(n,'R',lambda:T_(n,-.66,.10,.20)().lerp(T_(n,-.30,.94,.66)(),bump(.12,.95,t)).lerp(T_(n,-.50+.14*sin(t*10),.92,.74)(),wv),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.66,.08,.18)().lerp(T_(n,.50+.14*sin(t*10),.92,.74)(),wv).lerp(T_(n,.45,.55,.50)(),fd),(1,-.5,-.2))
        mlook(n,eye=1.05-.55*bump(.9,1.9,t)*.6+.15*fd,brow=-.1-.5*fd,browY=.6+.3*fd,smile=1.0-.85*fd,mouth=1.35*mv(82,t,.58),lx=.9*fd*sin(t*5),ly=-.05)
        for i,(J,x,z,y,hy) in enumerate(((g,1.75,3.0,-.2,.35),(s,-1.8,2.9,.2,-.35),(l,-.62,1.5,.1,-.2))):stand(J,x,z,y,t,i=i,hx=.16,hy=hy*ss(.4+.3*i,1.0+.3*i,t),eye=.75,brow=-.45,browY=.4,smile=-.4,ly=-.7,lx=(.7 if x>0 else -.7));down(J,i=i,t=t)
        hand(s,'R',lambda:T_(s,-.70,.52,.44)(),(-1,-.6,-.2));both(l,.14,.55,.52);skirtk(s,t);skirtk(l,t);tags(1,n);tags(0,g,s);tags(0,l)
        cam(t,1.90,lambda:LK((.24-t*.10,2.25,10.9-t*.28),(.0,2.55,4.5),37,-.02+.02*t,focus=(0,2.5,5.2),f=2.4),lambda:LK((-.30+v*.16,2.25,12.7-v*.45),(.02,2.42,3.8),40,.03-.03*v,focus=(0,2.4,4.8),f=3.6))
    return f
# 20 --- every rope is cut
@shot(3.6)
def trail():
    S=hallow(rev=1);KEY(300,(3,5,-6),(0,1.5,2));n=ren();P=Pack5(n);belt(n);g=gork(shield=0);s=serena();l=livia();staffs(s);[belt(J) for J in(g,s,l)];crewkey(4.2);KN=knife();rp=pbr('rop5','fabric_leather_02',.25,0xc8a468,nor=2.2,val=1.25);cw=_rm('cutw',0xf2e2b8,.7,emit=.35);ENDS=[]
    for i,(x1,z1,x2) in enumerate(((-.62,6.35,-1.5),(-.16,6.85,.3),(.42,6.45,1.55),(.86,5.9,2.2))):
        P_=[(.05*(i-1.5),1.18,5.05),(.25*(x1),.55,5.35),(x1*.6,.05,5.75),(x1,.05,z1),(x1+.14*(1 if i%2 else -1),.05,z1+.34)];ttube(P_,1,rp,None,.048);o=prism(12,.055,.055,-.012,.012,cw,0,0,None,0);a,b=P_[-2],P_[-1];dr=V(W(*b))-V(W(*a));lie(o,Matrix.Translation(W(*b)+dr.normalized()*.01)@dr.to_track_quat('Z','Y').to_matrix().to_4x4())
    KL=LT_(0,(1.5,1.4,-.4),(1.6,1.0,1.4),(1,.92,.72),.3);GLN=tball(.03,0,0,0,_rm('gln',0xffffff,.2,emit=14))
    def f(t,u):
        S['tick'](t,1);S['W']['set'](t,1);S['L'].set(0,k=1);A=t<1.90;v=max(0,t-1.90);P.sway(t,.03,4);lo=ss(.15,.5,t);stand(n,0,4.6,0,t,hx=.34*lo,eye=1.0,brow=-.4,browY=.7,smile=.5-.6*ss(.7,1.2,t),ly=-.9*lo);hand(n,'L',lambda:T_(n,.66,.08,.18)().lerp(T_(n,.20,.12,.66)(),lo),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.66,.10,.20)().lerp(T_(n,-.20,.02,.70)(),lo),(1,-.5,-.2))
        if A:
            for i,(J,x,z,y) in enumerate(((g,1.9,2.9,-.2),(s,-1.9,2.8,.2),(l,-.62,1.5,.1))):stand(J,x,z,y,t,i=i,hx=.16,eye=.7,brow=-.5,smile=-.4,ly=-.8);down(J,i=i,t=t)
            tags(1,n);tags(0,g,s,l)
        else:
            use(s,0,-40,0,0);use(l,0,-40,0,0);stand(g,.35,2.6,0,t,i=1,hx=.02,eye=.6,brow=-.4,smile=-.3);hd=ss(2.55,2.95,t);hand(g,'L',lambda:T_(g,.66,.2,-.1)(),(1,-.3,-.9));hand(g,'R',lambda:T_(g,-.02+.05*hd,.16+.10*hd,-.62)(),(-1,-.1,-1));tags(0,n,g,s,l)
        hand(s,'R',lambda:T_(s,-.70,.52,.44)(),(-1,-.6,-.2));both(l,.14,.55,.52) if A else None;skirtk(s,t);skirtk(l,t);KL.data.energy=0 if A else 60
        w=ss(.55,1.75,t);e=ss(0,1,v/1.7);cam(t,1.90,lambda:LK((.45-.35*w,2.10-.15*w,11.4-1.2*w),(.02+.1*w,2.25-2.05*w,4.9+1.75*w),38-7*w,-.03+.05*w,focus=(0,2.0-1.8*w,5.2+1.2*w),f=3.0),lambda:LK((-1.5+1.0*e,1.80-.15*e,-4.2+.5*e),(.35,1.65-.25*e,2.2),40-4*e,.04-.04*e,focus=(.3,1.3,1.7),f=3.0))
    def tk(t):
        h=g['armRH'].matrix_world;M=h@Matrix.Translation(V((0,-.02,-.12)))@Matrix.Rotation(PI,4,'X')@Matrix.Scale(1.25,4);p=g['armRH'].matrix_world.translation;M=Matrix.Translation(p+V((.10,.20,.0)))@Matrix.Rotation(1.15,4,'Y')@Matrix.Scale(1.45,4);lie(KN,M);q=max(0,1-abs(t-2.75)/.22);lie(GLN,Matrix.Translation(M@V((0,.03,.40)))@Matrix.Scale(max(.001,q*1.2),4));hide(KN,t<1.9)
    LATE.append(tk);return f
# 21 --- heavy things must be dropped
@shot(3.2)
def thud():
    S=hallow();n=ren();P=Pack5(n);g=gork(shield=0);belt(g);cutend(g);AN=anvil();crewkey(4.6);T0=.42;DS=DUST(50,7,(0xe8dcc8,0xffe8b8,0xd8c8b8),.11,5);CR=[];st=_rm('crkd',0x2a2438,.9);R=random.Random(4)
    for i in range(7):
        a=i*.9+.2;p=[(1.15+(.45+.28*k)*math.cos(a+.12*math.sin(k*2+i)),.012,6.3+(.40+.24*k)*math.sin(a+.12*math.sin(k*2+i))) for k in range(4)];CR.append(ttube(p,1,st,None,.018))
    def f(t,u):
        S['tick'](t,2);S['W']['set'](t,1);S['L'].set(0,k=1);fl=min(1,max(0,(t-T0)/.20));hit=T0+.20;sk=.07*math.exp(-max(0,t-hit)*7)*sin(t*70)*(t>hit);P.sway(t,.04+.1*math.exp(-max(0,t-hit)*3)*(t>hit),9);[hide(c,t<hit) for c in CR];DS.tick(max(0,t-hit)*1.5,1.15,.05 if t>hit else -60,6.3,1.3)
        dr=ss(.20,T0,t);use(g,0,0,0,.18);pose(g,torso=(.04+.20*bump(.3,1.0,t),0,.03*sin(t*2)),head=(.06+.24*ss(.9,1.3,t)+.03*sin(t*5)*(t>.8)*mv(83,t),.30*ss(1.0,1.4,t)-.05*sin(t*1.7),-.05));fst(g,.78,5.15,.18,lead=.12);hand(g,'L',lambda:T_(g,.50,1.0-.35*dr,.70)().lerp(T_(g,.72,.15,.30)(),ss(T0,.9,t)),(1,-.5,-.2));hand(g,'R',lambda:T_(g,-.20,.95-.35*dr,.70)().lerp(T_(g,-.72,.10,.28)(),ss(T0,.9,t)),(1,-.5,-.2));mlook(g,eye=.80-.2*ss(1,1.4,t),brow=-.55,browY=.35,smile=-.55,mouth=1.3*mv(83,t,.56),lx=.75*ss(.9,1.3,t),ly=-.65*ss(.9,1.3,t))
        ju=.16*bump(hit,hit+.22,t);stand(n,-1.35,4.0,.35,t,y=ju,hx=-.05,hy=.15,eye=1.1+.45*bump(hit,hit+.5,t),brow=-.45,browY=.8,smile=.1-.45*ss(1.2,2.0,t),mouth=.06+.22*bump(hit,hit+.5,t),lx=.5);down(n,t=t);tags(1,g,n)
        LK((-.25+.35*u,2.25+sk*.5,13.0-1.1*u),(.10,2.28+sk,5.1),40,-.03+.04*u,focus=(.5,2.3,5.9),f=3.0)
    def tk(t):
        a=g['armLH'].matrix_world.translation;b=g['armRH'].matrix_world.translation;M=(a+b)/2+V((0,-.16,-.10));q=max(0,t-T0);y=M.z
        if q>0:y=max(.0,tk.y-.5*26*q*q);x,z=tk.x,tk.z
        else:tk.y=y;tk.x,tk.z=M.x,-M.y;x,z=M.x,-M.y
        e=min(1,q/.2);lie(AN,Matrix.Translation(W(lerp(x,1.15,e),y if y>.0 else 0,lerp(z,6.3,e)))@Matrix.Rotation(.25+.3*e,4,'Z')@Matrix.Rotation(.10*bump(T0+.2,T0+.45,t),4,'Y'))
    tk.y=1.8;tk.x,tk.z=.8,5.9;LATE.append(tk);return f
# 22 --- do not cry
@shot(2.8)
def back():
    S=hallow();n=ren();P=Pack5(n);s=serena();belt(s);cutend(s);staffs(s);crewkey(4.6);TR=[]
    def f(t,u):
        S['tick'](t,2);S['W']['set'](t,1);S['L'].set(0,k=1);P.sway(t,.03,4);tu=ss(.0,.42,t);yw=lerp(PI-.5,.05,tu) ;sh=.016*sin(t*27)*(.4+.6*bump(.5,2.6,t))
        use(s,0,0,0,yw);pose(s,torso=(.02+sh,0,sh),head=(.12+.10*ss(1.6,2.2,t)+sh*2,.20*(1-tu)-.10*ss(1.7,2.2,t),.05+sh));fst(s,.62,6.0,yw,lead=.06);hand(s,'R',lambda:T_(s,-.98,.50+sh*3,.34)(),(-1,-.6,-.2));hand(s,'L',lambda:T_(s,.66,.10,.20)().lerp(T_(s,-.20,.60+sh*3,.66)(),ss(.5,.9,t)),(1,-.5,-.2));mlook(s,eye=.85-.40*ss(1.6,2.1,t),brow=-.65,browY=.6,smile=-.60+.08*sin(t*13),mouth=1.25*mv(84,t,.52),lx=-.35,ly=-.35-.35*ss(1.5,2.1,t),wet=.7);skirtk(s,t,.06*(1-tu))
        rc_=ss(.55,.85,t)*(1-ss(1.5,1.9,t));stand(n,-1.50,3.0,.25,t,hx=-.02+.1*ss(1.6,2.1,t),hy=.12,eye=1.1,brow=-.6,browY=.9,smile=-.1,mouth=.07+.10*rc_,lx=.5,ly=-.1);hand(n,'L',lambda:T_(n,.66,.1,.2)().lerp(T_(n,.52,.82,.95)(),rc_),(1,-.5,-.2));hand(n,'R',T_(n,-.66,.10,.20),(1,-.5,-.2));tags(1,s,n)
        LK((-.10-.25*u,2.35,12.9-1.0*u),(.02,2.50,5.2),38,.03-.04*u,focus=(.55,2.5,6.6),f=2.4)
    return f
# 23 --- what did I do wrong
@shot(4.4)
def wrong():
    S=hallow();n=ren();P=Pack5(n);belt(n);g=gork(shield=0);s=serena();l=livia();staffs(s);crewkey(4.6,390);FL=LT_(60,(1.2,2.2,8.4),(0,2.5,5),(1,.84,.62),.7)
    def f(t,u):
        S['tick'](t,2);S['W']['set'](t,1);S['L'].set(0,k=1);A=t<2.32;v=max(0,t-2.32);P.sway(t,.03,4);k=ss(1.9,2.6,t)
        use(n,0,0,0,0);pose(n,torso=(.04+.06*k,.05*sin(t*1.8),.03*sin(t*2)),head=(.03+.08*k,(.22*sin(t*1.9+.4))*(1-k)+.03*sin(t*2),.07*k+.03*sin(t*2.6)));fst(n,0,4.9,0,lead=.1+.20*ss(2.5,3.0,t));hand(n,'R',lambda:T_(n,-.50,.48,.50)().lerp(T_(n,-.42,.66+.03*sin(t*8),.74)(),ss(2.4,2.8,t)),(1,-.5,-.2));hand(n,'L',lambda:T_(n,.50,.48,.50)().lerp(T_(n,.20,.84,.62)(),ss(2.9,3.3,t)),(1,-.5,-.2))
        mlook(n,eye=1.15,brow=-1.0,browY=.9,smile=-.25+.65*bump(2.4,4.4,t),mouth=max(1.3*mv(85,t,.55),1.3*mv(86,t,.55)),lx=.8*sin(t*1.9+.4)*(1-k),ly=-.05,wet=.5+.5*k)
        for i,(J,x,z,y) in enumerate(((g,1.85,2.9,PI-.6),(s,-1.85,2.7,PI+.5),(l,-.72,1.3,.1))):stand(J,x,z,y,t,i=i,hx=.20,eye=.6,brow=-.7,smile=-.5,ly=-.9);down(J,i=i,t=t)
        both(l,.14,.55,.52);hand(s,'R',lambda:T_(s,-.70,.52,.44)(),(-1,-.6,-.2));skirtk(s,t);skirtk(l,t);tags(1,n);tags(0,g,s);tags(0,l)
        cam(t,2.32,lambda:LK((.36-t*.14,2.30,12.5-t*.42),(.0,2.45,4.4),40,-.03+.02*t,focus=(0,2.5,5.5),f=3.2),lambda:LK((-.18+v*.07,2.36,9.9-v*.26),(.0,2.64,4.9),35,.02-.02*v,focus=(0,2.6,5.5),f=2.0))
    return f
# 24 --- half a step
@shot(2.6)
def half():
    S=hallow();l=livia();belt(l);cutend(l);n=ren();P=Pack5(n);g=gork(shield=0);crewkey(4.6);_m=_rm('tear5',0xaedcff,.03,emit=.45,alpha=.85);from s4b import tear;TR=[tear(.045,_m) for _ in range(2)]
    def f(t,u):
        S['tick'](t,2);S['W']['set'](t,1);S['L'].set(0,k=1);P.sway(t,.03,4);go=ss(.20,.62,t);bk=ss(1.35,1.75,t);e=go*(1-bk);tr=.012*sin(t*25);use(l,0,0,0,-.28);pose(l,torso=(.03+.10*e-.05*bk,0,tr),head=(-.02+.28*bk,-.10*(1-bk)+.20*bk,.05+tr));fst(l,1.05-.22*e,4.9+.42*e,-.28,lead=.05+.34*e)
        hand(l,'R',lambda:T_(l,-.14,.56,.54)().lerp(T_(l,-.34,.86+tr*2,1.12)(),e).lerp(T_(l,-.10,.74+tr,.50)(),bk),(1,-.6,-.2));hand(l,'L',lambda:T_(l,.14,.56,.54)().lerp(T_(l,.10,.68+tr,.54)(),bk),(1,-.6,-.2));mlook(l,eye=1.15-.95*ss(1.5,1.8,t),brow=-1.0,browY=.95,smile=-.5,mouth=.16*bump(.5,1.4,t),lx=-.6,ly=-.1,wet=1);skirtk(l,t,.05*e)
        hp=ss(.45,.75,t);stand(n,-1.15,4.5,.50,t,hy=.12,hx=-.03+.12*bk,eye=1.2,brow=-.6+.3*hp*(1-bk),browY=.9,smile=-.1+.6*hp*(1-bk)-.25*bk,mouth=.06+.12*hp*(1-bk),lx=.55);hand(n,'L',lambda:T_(n,.62,.15,.25)().lerp(T_(n,.40,.82,.98)(),ss(.55,.95,t)).lerp(T_(n,.50,.40,.5)(),ss(1.9,2.3,t)),(1,-.5,-.2));hand(n,'R',T_(n,-.66,.10,.20),(1,-.5,-.2));use(g,0,0,0,PI-.3);stand(g,2.95,2.4,PI-.4,t,hx=.2);down(g,t=t);tags(1,l,n);tags(0,g)
        LK((.20-.30*u,2.30,12.5-.9*u),(-.02,2.40,4.8),39,-.03+.04*u,focus=(.2,2.5,5.7),f=2.8)
    def tk(t):
        H=l['head'].matrix_world
        for i,o in enumerate(TR):
            q=(t*.9+i*.5)%1.15;hide(o,q>1 or t<.25);p=H@V(((-1,1)[i]*.21,-.54,-.02-.33*min(1,q/.6)))
            if q>.6:p=p+V((0,-.03,-5*(q-.6)**2))
            lie(o,Matrix.Translation(p)@Matrix.Scale(ss(0,.18,q),4))
    LATE.append(tk);return f
# 25 --- it cannot read him
@shot(2.6)
def noread():
    S=hallow(pil=lambda x,z:1);L=S['L'];n=ren();P=Pack5(n);belt(n);crewkey(0,390);RL=LT_(0,(0,.25,1.9),(0,1.6,0),(1,.20,.12),.8);DS=DUST(36,5,(0xe8dcc8,0xffb8a0),.07,4);g=gork(shield=0);l=livia()
    def f(t,u):
        S['tick'](t,-2);r=ss(.15,.35,t);S['W']['set'](t,1,);vb=.045*sin(t*59)*r*(1-ss(1.75,1.95,t));fk=sin(t*29+sin(t*7)*3)>-.1;on=.3<t<1.7;L.set(vb*.6,vb*.25,vb*.3,red=r*(1-ss(1.9,2.15,t)),k=(1.0+.5*fk) if t<1.9 else 1-.7*ss(1.9,2.2,t),crack=.35<t<1.95);S['say'](0 if on and fk else None);RL.data.energy=180*r*(1-ss(1.85,2.1,t));DS.tick(t*1.4,0,.05 if t>.25 else -60,0,1.6);P.sway(t,.05+.10*r,13)
        use(n,0,0,0,0);pose(n,torso=(.05+.05*r,0,vb*1.2),head=(.12+.16*ss(.25,.5,t)-.22*ss(1.95,2.3,t),.05*sin(t*3),-vb));fst(n,0,0,0,lead=.05,y=vb*.6);[hand(n,sd,lambda q=q:T_(n,q*.66,.10,.20)().lerp(T_(n,q*.98,.85+.05*sin(t*15+q),.25)(),r*(1-ss(2.0,2.4,t))),(1,-.5,-.2)) for sd,q in(('L',1),('R',-1))];mlook(n,eye=1.45-.2*ss(2,2.3,t),brow=-.6,browY=1.1,smile=-.4,mouth=.30*r*(1-ss(1.9,2.3,t))+.05,ly=-.9*ss(.25,.45,t)*(1-ss(1.95,2.3,t)));tags(1,n)
        for i,(J,x,z,y) in enumerate(((g,3.1,-1.9,-.7),(l,-3.1,-2.0,.7))):stand(J,x,z,y,t,i=i,hx=.1,eye=1.1,brow=-.6,smile=-.4,ly=-.5);down(J,i=i,t=t)
        skirtk(l,t);tags(0,g,l)
        LK((.55-.45*u,1.10+.35*u,8.2-.7*u),(.0,1.45+.15*u,0),43,-.06+.07*u,focus=(0,1.2,.8),f=3.0)
    return f
# 26 --- somebody has to let go
@shot(3.6)
def voice():
    S=hallow();W_=S['W'];T1,m1=tablet('e5let',[('ต้องมีคน',315,210,'#ffe0b0'),('ปล่อยมือ',575,270,'#ff8a4a')]);n=ren();P=Pack5(n);g=gork(shield=0);s=serena();l=livia();a=alden3();staffs(s);KX=crewkey(4.4);K1=KEY(260,(-3,5,2),(0,3,-4));Q=blocky.Cubes(60,2.9,5.6,(0xffb070,0xfff0c8),8,.055,9)
    def f(t,u):
        S['tick'](t,1);A=t<2.10;v=max(0,t-2.10);W_['set'](t*2.2,1.35+.2*sin(t*9),.6);S['L'].set(0,k=1);S['say'](None);pos(T1,0,8.3+.05*sin(t*2.2),-6.3);rot(T1,.04*sin(t*1.9),0,.02*sin(t*1.5));em(m1,.3+4.8*ss(.15,.5,t)+.5*sin(t*6));Q.tick(t*1.2,0,.8,-5.2,1);P.sway(t,.03,4)
        if A:
            stand(n,-.10,.2,PI,t,hx=-.12);down(n,t=t)
            for i,(J,x,z,y) in enumerate(((g,2.3,1.6,PI-.5),(s,-2.35,1.7,PI+.5),(l,-3.3,.2,PI+.8),(a,1.75,4.4,PI-.1))):stand(J,x,z,y,t,i=i,hx=-.08);down(J,i=i,t=t)
            tags(1,n,a);tags(0,g,s,l)
        else:
            use(n,0,-40,0,0);tr=lambda i:ss(2.25+.13*i,2.60+.13*i,t)
            for i,(J,x,z,y,h1) in enumerate(((g,2.35,4.4,-.55,-.75),(s,-2.2,4.5,.55,.75),(l,-40,2.7,.3,.5))):k_=tr(i);stand(J,x,z,y*.4,t,i=i,hy=h1*k_,hx=.02,eye=1.0,brow=-.5,browY=.6,smile=-.4,lx=-(.9 if x>0 else -.9)*k_);down(J,i=i,t=t)
            d=ss(2.75,3.3,t);stand(a,.05,3.7,0,t,hx=.10*d,eye=.95-.35*d,brow=-.5*d,browY=.45,smile=.05-.3*d,ly=-.7*d);down(a,t=t);tags(1,a);tags(0,g,s,l,n)
        hand(s,'R',lambda:T_(s,-.74,.46,.40)(),(-1,-.6,-.2));skirtk(s,t);skirtk(l,t)
        cam(t,2.10,lambda:LK((.45-t*.18,2.05+.1*t,13.2-t*.55),(.0,4.65,-3),48,.03-.02*t,focus=(0,6.0,-5),f=7),lambda:LK((.18-v*.12,2.35,12.9-v*.75),(.05,2.52,4.0),41,-.03+.03*v,focus=(.05,2.5,4.3),f=3.2))
    return f
# 27 --- the only hand he trusts
@shot(3.4)
def take():
    S=hallow();n=ren();P=Pack5(n);belt(n);a=alden3();crewkey(1.0,400);WG=LT_(70,(-.4,1.6,4.2),(0,1.9,1.4),(1,.80,.5),.7);M_=lambda t:W(.08,1.50+.01*sin(t*2),2.15)
    def f(t,u):
        S['tick'](t,0);S['W']['set'](t,1);S['L'].set(0,k=1);A=t<1.80;v=max(0,t-1.80);P.sway(t,.03,4);d=min(1.0,1.15*t);ex=ss(.85,1.25,t);tk_=ss(1.35,1.68,t)
        use(a,0,0,0,-.75);pose(a,torso=(.05+.05*ex,0,.02*sin(t*2)),head=(.04-.05*ss(1.9,2.3,t),.06+.03*sin(t*2),-.03));
        def W0():walk(a,2.02,1.05,-.82,d,L=.50,arms=.0)
        def S0():fst(a,1.20,1.62,-.75,lead=.18)
        k=ss(.85,1.15,t);settle(a,k,W0,S0)
        hand(a,'R',lambda:T_(a,-.66,.10,.20)().lerp(V(M_(t))+V((.17,0,.0)),ex),(1,-.5,-.2));hand(a,'L',T_(a,.66,.10,.20),(1,-.5,-.2));mlook(a,eye=.85-.10*ss(2,2.5,t),brow=-.45,browY=.5,smile=.45-.35*ss(2.0,2.6,t),lx=-.5,ly=-.05-.3*ss(2.2,2.7,t))
        use(n,0,0,0,.60);pose(n,torso=(.04,0,.02*sin(t*2)),head=(-.03,.15*(1-tk_)-.02,.06*ss(1.7,2.1,t)+.03*sin(t*2.4)));fst(n,-.98,1.25,.60,lead=.12);hand(n,'L',lambda:T_(n,.50,.40,.45)().lerp(V(M_(t))+V((-.17,0,.0)),tk_),(1,-.5,-.2));hand(n,'R',lambda:T_(n,-.50,.42,.50)().lerp(T_(n,-.62,.14,.25)(),ss(1.7,2.1,t)),(1,-.5,-.2));mlook(n,eye=1.2-.35*ss(1.5,2.0,t),brow=-.85+.6*ss(1.0,1.7,t),browY=.9-.2*ss(1.2,1.8,t),smile=-.2+1.1*ss(1.1,1.8,t),mouth=.06+.10*bump(1.3,2.1,t),lx=.5,wet=.8);tags(1,a,n)
        cam(t,1.80,lambda:LK((-.25+t*.14,2.25,10.0-t*.5),(.18,2.32,1.0),41,-.02+.02*t,focus=(.1,2.3,2.0),f=3.2),lambda:LK((.14-v*.05,2.15,7.9-v*.30),(.10,2.10,1.4),43,.03-.03*v,focus=(0,1.9,2.0),f=2.6))
    return f
