"""EP.7 sets: the long lane, five barricades, the gate of light, the stone giant in chains, the box that sends things back, five parcels."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep06')
from s6all import *
from world6 import *
from world5 import _rm
import math
SHOTS.clear();DURS.clear()
def ptx7(n,w,h,f,emit=0,rough=.8):return ptex('e7_'+n,w,h,f,emit,rough)
def aim(e,a,b,roll=0):
    """a limb: the empty sits at a and its -z (blender) axis runs to b. a, b blender vectors"""
    d=b-a;q=d.to_track_quat('-Z','Y');e.parent=None;e.matrix_world=Matrix.Translation(a)@q.to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
def bend(a,b,l1,l2,pole):
    """elbow between a and b"""
    d=b-a;L=min(d.length,(l1+l2)*.999);u=d.normalized();x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x));p=(pole-u*pole.dot(u));p=p.normalized() if p.length>1e-4 else V((0,0,1));return a+u*x+p*h
# ---------------------------------------------------------------- the gate of light
def glowpic():
    def d(dr):
        import numpy as np
        from PIL import Image
        y,x=np.mgrid[0:512,0:320].astype('f4');g=np.exp(-((x-160)/95)**2)*(.62+.38*np.exp(-((y-330)/210)**2));a=np.stack([255*np.clip(.80+.25*g,0,1),255*np.clip(.58+.44*g,0,1),255*np.clip(.30+.66*g,0,1)],-1);dr._image.paste(Image.fromarray(a.astype('u1')),(0,0))
    return d
class GateL:
    """two stone doors with light behind them. origin on the ground, faces +z. op 1 open, 0 shut"""
    def __init__(s,x=0,y=0,z=-16,sc=1,e=2.2,lit=900):
        G=s.G=empty();pos(G,x,y,z);G.scale=(sc,)*3;st=lift(pbr('gt7','medieval_blocks_03',1.5,0xb8b0d0,val=1.15,nor=1.7),0x6a60b0,.10);st2=lift(pbr('gt7b','rock_wall_10',1.8,0xa79fd0,val=1.25,mix=.4),0x6a60b0,.12);g=GD();w=pbr('gt7w','weathered_brown_planks',1.1,0xa88858,val=1.25);ru=_rm('ru7',0x58d8ff,.3,emit=2.2)
        for q in(-1,1):
            tb(1.5,7.6,1.9,st,q*3.15,3.8,0,.12,G);tb(1.9,.7,2.3,st2,q*3.15,.35,0,.12,G);tb(1.8,.55,2.2,st2,q*3.15,7.3,0,.1,G);[tb(.16,.55,.05,ru,q*3.15+(-.18 if i%2 else .18),1.7+i*1.15,.97,.02,G,0,0,(.5 if i%2 else -.5)) for i in range(5)];tb(.10,6.0,.06,g,q*2.45,3.8,.97,.02,G)
        for i in range(7):a=PI*(i+.5)/7;tb(1.55,1.35,1.9,st if i%2 else st2,3.05*math.cos(a),7.5+1.9*math.sin(a),.05*(i%2),.12,G,0,0,a-PI/2)   # every second stone stands proud: two faces in one plane render black
        o=prism(6,.62,.62,-.12,.12,g,0,0,G,.04);o.rotation_euler=(PI/2,0,0);o.location=(0,-1.0,9.45);o=prism(6,.40,.40,-.16,.16,ru,0,0,G,.04);o.rotation_euler=(PI/2,0,0);o.location=(0,-1.04,9.45)
        s.card=film.card(4.9,8.6,ptx7('glow',320,512,glowpic(),emit=e,rough=1),0,4.3,-.75,G);s.D=[]
        for q in(-1,1):
            L=empty(G);s.D.append((L,q));tb(2.42,8.2,.42,w,0,4.1,-.28,.05,L);[tb(2.46,.34,.50,st2,0,yy,-.28,.05,L) for yy in(.9,3.4,5.9)];tb(.16,8.2,.52,g,-q*1.14,4.1,-.28,.03,L);[tb(.10,.10,.10,g,x_,yy,.0,.02,L) for x_ in(-.8,0,.8) for yy in(.9,3.4,5.9)];o=ttube([(.26*math.cos(a),.26*math.sin(a),0) for a in[i*PI/8 for i in range(17)]],1,g,L,.06);pos(o,-q*.72,3.4,.06)
        for i in range(3):tb(6.4+1.2*(2-i),.26,1.5-.3*i,st2,0,.16+.26*i-.26,1.7-.55*i,.05,G)
        s.R=[rayc(x+x_,z+1.3,1.5,13,r_,'rg7%d'%i,0xffd89a,.34) for i,(x_,r_) in enumerate(((-.9,.05),(.2,-.04),(1.1,-.10)))]
        s.L=LT_(lit,(x,y+4.2*sc,z+1.6),(x,y+1.4,z+12),(1,.76,.44),2.4);s.e=lit;s.op(1)
    def op(s,k):
        for L,q in s.D:pos(L,q*(1.22+2.05*k),0,-.05)
        s.L.data.energy=s.e*(.10+.90*k);s.L.data.size=.5+2.2*k
        for i,r in enumerate(s.R):hide(r,k<.10);r.scale=(max(.05,k),1,1)
        return s
# ---------------------------------------------------------------- the long lane
CR=0xff8a20
def lane(seed=6,z1=9,z0=-44,w=3.5,amb=.50,bars=(-13,-18,-23,-28,-33),gate=1,back=0):
    """the same lane, seen the other way: stacks on both sides, five heaps across it, and at the end the gate"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.60,.62,1.0),cam=.01);L=protos();R=random.Random(seed);ln=z1-z0;zc=(z0+z1)/2;tb(30,1.0,ln+16,pbr('alf','cobblestone_floor_04',2.2,0xa89cc8,world=1,val=1.1,mix=.3,nor=1.6),0,-.5,zc,.05);cor=lift(pbr('alw','rock_wall_10',2.4,0x8a80c0,val=1.15,world=1,mix=.40),0x5a50a8,.16)
    for s_ in(-1,1):
        tb(4,30,ln+10,cor,s_*(w+3.3),13,zc,.4);P=[]
        for i in range(int(ln/1.45)):
            z=z1-.6-i*1.45;H=7 if z>-12 else 5 if z>-24 else 4
            for j in range(H):P.append((s_*(w+.15+.16*j+R.uniform(-.15,.15)),-.05+j*.92*(1+.0*j)+R.uniform(-.1,.1),z+R.uniform(-.3,.3)))
        for o in pile(L,P,seed+(s_>0),(.95,1.28),.16):o.rotation_euler[2]=-s_*PI/2+R.uniform(-.3,.3)
    if back:
        tb(2*w+6,30,3,cor,0,13,z1+2.6,.4);n_=[(-w+.5+1.05*i+R.uniform(-.15,.15),-.05+j*.95,z1+.8+.10*j+R.uniform(-.1,.1)) for j in range(8) for i in range(7)]
        for o in pile(L,n_,seed+4,(1.0,1.3),.1):o.rotation_euler=(R.uniform(-.1,.1),R.uniform(-.12,.12),PI+R.uniform(-.35,.35))
    sky6(0,z0-12);S=dict(L=L,bars=[]);S['gate']=GateL(0,0,z0+5) if gate else None
    for bz in bars:
        B=[]
        for j in range(4):
            for i in range(6-j%2):x=(i-2.5+.5*(j%2))*1.12+R.uniform(-.12,.12);o=inst(L[(i*5+j*3)%len(L)],x,-.05+j*.90,bz+R.uniform(-.25,.25),R.uniform(-.12,.12),R.uniform(-.5,.5),R.uniform(-.12,.12),R.uniform(1.0,1.25));B.append((o,x,-.05+j*.90,bz,R.uniform(-1,1),R.uniform(.7,1.4),R.uniform(-4,4)))
        S['bars'].append((bz,B))
    def smash(t,T):
        """T: the moment each heap is hit from +z. pieces fly away from the lens and to the sides, then lie still"""
        for (bz,B),t0 in zip(S['bars'],T):
            q=max(0,t-t0)
            for o,x,y,z,a,v,w_ in B:
                if t0<=-50:pos(o,0,-60,0);continue
                if q<=0:pos(o,x,y,z);continue
                X=x+(x*1.5+a*1.6)*min(q,1.3)*v;X=max(-w+.35,min(w-.35,X)) if q>.8 else X;Yy=max(-.02,y+(3.6+2.4*v)*q-9.5*q*q*.9);f=min(q,1.1);pos(o,X,Yy,z-(3.2+2*v)*f);rot(o,w_*f,w_*.7*f,a*2*f)
    S['smash']=smash;S['clear']=lambda:smash(0,[-5]*9);S['dust']=D_=blocky.Cubes(64,4.2,7,(0xffe2b0,0xa8d8ff,0xc8c0ff),seed,.045,2.0);S['tick']=lambda t,z=1,k=1:D_.tick(t*.7,0,-.2,z,k);return S
# ---------------------------------------------------------------- the place of chains
def slabpic(dr):
    R=random.Random(7);dr.rectangle([0,0,1024,1024],fill='#9a92c4')
    for r,c in((500,'#8a82b8'),(470,'#a49ccc'),(330,'#8f87bc'),(306,'#a8a0d0'),(150,'#8a82b8'),(130,'#b0a8d8')):dr.ellipse([512-r,512-r,512+r,512+r],fill=c)
    for i in range(24):a=i*PI/12;dr.line([512+150*math.cos(a),512+150*math.sin(a),512+500*math.cos(a),512+500*math.sin(a)],fill='#7a72a8',width=6)
    for i in range(1400):x,y=R.randrange(1024),R.randrange(1024);q=R.randrange(2,9);dr.ellipse([x,y,x+q,y+q],fill=R.choice(('#a8a0d0','#8880b4','#b4acd8')))
class Chain:
    """iron links along a line. cut(k): every link falls"""
    def __init__(s,n=16,r=.24,c=0x6a7088):
        m=_rm('ch7%x'%c,c,.34,metal=.75,emit=.03);G=empty();P=[(r*math.cos(a)*.78,r*1.28*math.sin(a),0) for a in[i*PI/8 for i in range(17)]];ttube(P,1,m,G,r*.27);d=baked(G,'lk7');s.L=[inst(d) for _ in range(n)];R=random.Random(n);s.R=[(R.uniform(-2.4,2.4),R.uniform(-1,4),R.uniform(-2,2),R.uniform(-9,9)) for _ in range(n)];s.r=r
    def set(s,a,b,sag=.3,q=0,t=0,sh=0):
        """a, b: stage points. q: seconds since it broke"""
        a=V(a) if not isinstance(a,V) else a;b=V(b) if not isinstance(b,V) else b;n=len(s.L)
        def P(u):return a.lerp(b,u)+V((sh*.05*sin(t*40+u*9),-sag*4*u*(1-u),0))
        for i,(o,(vx,vy,vz,w)) in enumerate(zip(s.L,s.R)):
            p=P((i+.5)/n);d=(P((i+.9)/n)-P((i+.1)/n)).normalized();A,B=W(*p),W(*(p+d))
            if q>0:f=min(q,1.6);A=A+V((vx*f,-vz*f,vy*f-5.2*f*f));
            if q>0 and A.z<-.0:A.z=0
            Q=(W(*d)).to_track_quat('Z','Y').to_matrix().to_4x4();lie(o,Matrix.Translation(A)@Q@Matrix.Rotation((i%2)*PI/2+w*min(q,1.2),4,'Z')@Matrix.Rotation(w*.5*min(q,1.2),4,'X')@Matrix.Scale((p-P((i+1.5)/n)).length/(s.r*1.9) if q<=0 else .95,4))
def plaza(seed=3,amb=.48,gz=-17,gate=1,back=0):
    """a round floor at the bottom of everything. hills of lost things around it, the gate behind"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.62,.64,1.0),cam=.01);sky6(0,-34);L=protos();R=random.Random(seed);fl=pbr('alf','cobblestone_floor_04',2.2,0xa89cc8,world=1,val=1.1,mix=.3,nor=1.6);tb(64,1.0,58,fl,0,-.56,-12,.05);o=prism(48,8.6,8.9,-.5,-.02,pbr('pl7e','medieval_blocks_03',1.6,0x9a90c0,val=1.15,nor=1.6),0,0,None,.06);sl=ptx7('slab',1024,1024,slabpic,rough=.8);cv=film.card(17.0,17.0,sl,0,-.008,0,None,-PI/2);S=dict(L=L,cv=cv)
    for i in range(16):a=i*PI/8+.2;tb(1.2,.34,.7,pbr('pl7c','medieval_blocks_03',1.2,0xb4acd8,val=1.1,nor=1.6),8.9*math.cos(a),.10,8.9*math.sin(a),.07,None,0,-a+PI/2)
    hl=pbr('hpk6','rough_linen',1.6,0x6a62a8,val=1.0,world=1)
    for j,(cx,cz,r0,r1,y1,m_) in enumerate(((-14.5,-12,8.5,1.6,6.5,92),(14.5,-12,8.5,1.6,7.2,92),(-13.5,1.5,5.5,1.1,3.0,44),(13.5,1.0,5.5,1.1,3.2,44))):prism(18,r0,r1,-1,y1,hl,cx,cz,None,.3);pile(L,cone_pts(cx,cz,r0,r1,-1,y1,m_,seed+j,0),seed+9+j,(1.0,1.6),.4)
    rk=lift(pbr('hpr6','rock_wall_10',2.6,0x7a72b0,val=1.1,world=1,mix=.40),0x5a50a8,.14);[tb(R.uniform(5,7),R.uniform(18,26),4,rk,s_*(9.5+5.0*i),6,gz-3-2*i,.5,None,0,-s_*.25,0,taper=(.85,.85)) for s_ in(-1,1) for i in range(3)];[crystals(s_*(7.0+1.5*i),0,-9.5-3*i,1.6+.3*i,(i+(s_>0))%2,i*3+(s_>0),-s_*.4) for s_ in(-1,1) for i in range(2)]
    if back:
        c=film.card(190,130,ptx6('sky',512,512,None) if 0 else bpy.data.materials.get('e6_sky') or [m for m in bpy.data.materials if 'e6_sky' in m.name][0],0,17.4,34,None,0,PI)
        for j,(cx,cz,r0,r1,y1,m_) in enumerate(((0,26,11,2.0,6.5,90),(-11,18,7.5,1.3,4.2,60),(11,18,7.5,1.3,4.8,60))):prism(18,r0,r1,-1,y1,hl,cx,cz,None,.3);R7=random.Random(seed+40+j);pile(L,[(cx+lerp(r0,r1,u)*math.cos(a_),lerp(-1,y1,u)-.25,cz+lerp(r0,r1,u)*math.sin(a_)) for u,a_ in[(R7.random()**.8,-R7.uniform(-.15,PI+.15)) for _ in range(m_)]],seed+50+j,(1.0,1.6),.4)
        [tb(R.uniform(5,7),R.uniform(18,26),4,lift(pbr('hpr6','rock_wall_10',2.6),0x5a50a8,.14),s_*(11+4.5*i),6,20+3*i,.5,None,0,s_*.25,0,taper=(.85,.85)) for s_ in(-1,1) for i in range(3)]
    S['gate']=GateL(0,0,gz,1.12,lit=1500) if gate else None;S['dust']=D_=blocky.Cubes(80,7.5,9,(0xffe2b0,0xa8d8ff,0xc8c0ff),seed,.05,2.3);S['tick']=lambda t,k=1:D_.tick(t*.8,0,-.3,0,k);return S
# ---------------------------------------------------------------- the stone giant
class Giant:
    """he sits on the floor in front of the gate. stone blocks, moss, two kind eyes under a heavy brow. iron on both wrists and round the neck"""
    def __init__(s,cuffs=1):
        st=s.st=lift(pbr('gi7','rock_wall_10',1.5,0xb0a8c8,val=1.25,mix=.35,nor=1.8),0x7a70b8,.12);s2=lift(pbr('gi7b','rock_wall_10',1.2,0x948cb8,val=1.15,mix=.35,nor=1.8),0x6a60a8,.10);ms=lift(pbr('gi7m','polar_fleece',.5,0x6fa868,nor=2,val=1.2),0x3a7a48,.10);dk=_rm('gi7d',0x1c1836,.7);ir=s.ir=_rm('gi7i',0x555a70,.36,metal=.75,emit=.03);g=GD();fl=[_rm('gf7%d'%i,c,.6,emit=.15) for i,c in enumerate((0xfff0a0,0xffb0c8,0xffffff))];R=random.Random(4)
        G=s.G=empty();B=s.B=empty(G);pos(B,0,1.5,0);tb(3.9,1.9,2.9,s2,0,.55,0,.30,B);T=s.T=empty(B);pos(T,0,1.3,0);tb(4.7,2.5,3.0,st,0,1.15,0,.38,T);tb(5.3,1.35,3.2,st,0,2.55,-.05,.36,T);tb(2.9,1.3,.5,s2,0,1.35,1.42,.20,T);[tb(.10,.9,.06,dk,x,1.3+y,1.69,.02,T,0,0,r) for x,y,r in((-.7,.1,.3),(.5,-.2,-.5),(.9,.5,.2))]
        for i in range(13):x=-2.3+i*.38;tb(R.uniform(.45,.75),R.uniform(.16,.34),R.uniform(1.0,2.2),ms,x,3.26,R.uniform(-.5,.3),.08,T);
        for i in range(7):x,z=R.uniform(-2.2,2.2),R.uniform(-.3,1.1);tb(.05,.36,.05,ms,x,3.5,z,.01,T);tb(.20,.07,.20,fl[i%3],x,3.70,z,.04,T,0,.4*i)
        H=s.H=empty(T);pos(H,0,3.35,.35);tb(3.05,2.5,2.6,st,0,1.25,0,.34,H);tb(3.15,.62,.55,s2,0,1.95,1.22,.16,H);tb(2.3,.78,.50,s2,0,.38,1.24,.18,H);tb(.55,.72,.46,s2,0,1.26,1.40,.12,H);[tb(.42,1.0,1.1,s2,q*1.62,1.25,-.1,.12,H) for q in(-1,1)]
        for i in range(12):tb(R.uniform(.5,.9),R.uniform(.22,.44),R.uniform(.7,1.5),ms,-1.35+i*.245,2.56,R.uniform(-.6,.6),.09,H)
        for i in range(4):x=(-.9,-.2,.5,1.1)[i];tb(.05,.42,.05,ms,x,2.9,.5-.3*i,.01,H);tb(.24,.08,.24,fl[i%3],x,3.13,.5-.3*i,.05,H,0,.4*i)
        s.E=[];ey=s.ey=_rm('gie7',0xffd070,.3,emit=3.2)
        for q in(-1,1):E_=empty(H);pos(E_,q*.72,1.32,1.30);tb(.74,.52,.10,dk,0,0,0,.10,E_);e=empty(E_);tb(.50,.38,.10,ey,0,0,.03,.08,e);p=empty(E_);tb(.27,.29,.10,dk,0,0,.065,.06,p);tb(.095,.095,.10,_rm('jew',0xffffff,.2,emit=1.2),.055,.065,.080,.03,p);ld=empty(E_);tb(.80,.36,.20,st,0,0,.06,.06,ld);s.E.append((e,p,ld,q))
        s.br=[empty(H) for _ in(0,1)];[tb(.98,.24,.42,s2,0,0,0,.08,b) for b in s.br];M=s.M=empty(H);pos(M,0,.44,1.49);tb(1.15,.13,.06,dk,0,0,0,.03,M);s.sm=[tb(.20,.13,.06,dk,q*.62,.06,0,.03,M,0,0,q*.55) for q in(-1,1)]
        for q in(-1,1):   # folded legs
            K=empty(G);pos(K,q*2.35,.75,1.35);rot(K,0,q*.55,0);tb(1.7,1.5,3.9,st,0,.15,0,.30,K);S_=empty(G);pos(S_,q*1.35,.55,3.05);rot(S_,0,-q*1.05,0);tb(1.45,1.15,2.9,s2,0,.05,0,.26,S_);tb(1.5,1.3,1.1,st,0,.1,1.5,.25,S_);[tb(.34,.32,.3,s2,x,-.25,2.05,.08,S_) for x in(-.5,-.16,.18,.52)]
        s.A={}
        for k,q in(('L',1),('R',-1)):
            U=empty();tb(1.45,1.45,2.9,st,0,0,0,.28,U);U.children[0].location=(0,0,-1.25);U.children[0].rotation_euler=(PI/2,0,0);sh=empty();tb(1.9,1.7,1.9,s2,0,0,0,.32,sh);[tb(R.uniform(.5,.9),.22,R.uniform(.5,1.1),ms,R.uniform(-.5,.5),.88,R.uniform(-.4,.4),.08,sh) for _ in range(4)]
            F=empty();o=tb(1.55,1.55,2.6,s2,0,0,0,.28,F);o.location=(0,0,-1.15);o.rotation_euler=(PI/2,0,0);o=tb(1.75,1.75,.8,st,0,0,0,.24,F);o.location=(0,0,-.55);o.rotation_euler=(PI/2,0,0)
            C=empty(F);o=tb(1.95,1.95,.62,ir,0,0,0,.10,C);o.location=(0,0,-1.95);o.rotation_euler=(PI/2,0,0);o=tb(.30,.42,.66,g,0,0,0,.05,C);o.location=(0,-1.0,-1.95);o.rotation_euler=(PI/2,0,0);o=ttube([(.30*math.cos(a),.30*math.sin(a),0) for a in[i*PI/8 for i in range(17)]],1,ir,C,.09);o.location=(q*1.15,0,-1.95);sc=[tb(.07,R.uniform(.5,1.0),.05,_rm('gis7',0xe8dcf4,.7,emit=.25),0,0,0,.02,F) for _ in range(6)]
            for i,o in enumerate(sc):o.location=(-.55+.22*i,-.79,-1.30-.16*(i%3));o.rotation_euler=(0,.5*(-1)**i,0)
            H1,H2,H3=(empty() for _ in range(3))                       # fist, palm, pointing
            o=tb(2.15,2.05,2.0,st,0,0,0,.34,H1);o.location=(0,0,-.95);o.rotation_euler=(PI/2,0,0);[(lambda o:(setattr(o,'location',(-.78+.52*i,-.55,-1.95)),))(tb(.48,.80,1.1,s2,0,0,0,.14,H1)) for i in range(4)];o=tb(.62,1.5,.62,s2,0,0,0,.16,H1);o.location=(-q*1.05,-.62,-1.0);o.rotation_euler=(0,0,.25*q)
            o=tb(2.2,.85,2.0,st,0,0,0,.26,H2);o.location=(0,0,-.95);[(lambda o:setattr(o,'location',(-.80+.53*i,-.05,-2.55+.14*abs(i-1.5))))(tb(.47,.55,1.5,s2,0,0,0,.14,H2)) for i in range(4)];o=tb(.55,.55,1.35,s2,0,0,0,.14,H2);o.location=(-q*1.35,0,-1.15);o.rotation_euler=(0,0,0)
            for o in list(H2.children):o.rotation_euler=(PI/2,0,0) if o is H2.children[0] and 0 else o.rotation_euler
            o=tb(2.0,1.9,1.9,st,0,0,0,.34,H3);o.location=(0,0,-.9);[(lambda o:setattr(o,'location',(-.25+.52*i,-.55,-1.75)))(tb(.46,.75,1.0,s2,0,0,0,.14,H3)) for i in range(3)];o=tb(.52,.52,2.3,s2,0,0,0,.14,H3);o.location=(-.76,-.30,-2.75);o.rotation_euler=(0,0,0)
            s.A[k]=dict(U=U,F=F,C=C,sh=sh,h=(H1,H2,H3),q=q)
        for P in(B,T,H,*[c for c in G.children if c is not B]):
            d=baked(P,'gi',0)
            if len(d.vertices):inst(d,p=P)
        for a in s.A.values():
            for P in(a['U'],a['sh'],a['F'],a['C'],*a['h']):
                d=baked(P,'gi',0)
                if len(d.vertices):inst(d,p=P)
        nk=s.nk=empty(T);pos(nk,0,3.28,.25);tb(3.0,.42,2.6,ir,0,0,0,.12,nk);s.J=dict(head=s.H)
        s.hL=s.hR=None;s.out=0;LATE.append(s.tk);s._h={}
    def set(s,x=0,y=0,z=-9,yaw=0,lean=0,twist=0,hd=(0,0,0),eye=1,lx=0,ly=0,brow=.1,smile=0,sc=1,bob=0,roll=0,cuffs=1):
        pos(s.G,x,y,z);rot(s.G,0,yaw,0);s.G.scale=(sc,)*3;pos(s.B,0,1.5+bob,0);rot(s.B,0,0,roll);rot(s.T,lean,twist,roll);rot(s.H,*hd);s.sc=sc
        for e,p,ld,q in s.E:pos(p,lx*.13,ly*.06,0);pos(ld,0,.20+.42*max(0,eye-.0)*.62-.20*(1-min(1,eye)),0);e.scale=(1,1,max(.04,min(1,eye)));p.scale=(1,1,max(.04,min(1,eye)))
        for b,q in zip(s.br,(-1,1)):pos(b,q*.74,1.86+.10*(eye-1),1.36);rot(b,0,0,-q*brow)
        for o,q in zip(s.sm,(-1,1)):o.location=(q*.62,0,.07*smile);o.rotation_euler=(0,-q*.6*smile,0)
        hide(s.nk,not cuffs)
        for a in s.A.values():hide(a['C'],not cuffs)
    AL=3.35
    def arm(s,k,p,kind=0,pole=(0,-.2,1),to=None,roll=0,sh=None,hs=1.35):
        """p stage point of the wrist. to: stage point the hand looks at"""
        s._h[k]=(p,kind,pole,to,roll,sh,hs)
    def tk(s,t):
        bpy.context.view_layer.update()
        for k,a in s.A.items():
            if k not in s._h:continue
            p,kind,pole,to,roll,sh,hs=s._h[k];c=s.sc;AL=s.AL;S0=s.T.matrix_world@V((a['q']*2.95,0,2.65)) if sh is None else W(*sh);P=W(*p);E_=bend(S0,P,AL*c,AL*c,W(*pole));aim(a['U'],S0,E_);aim(a['F'],E_,P);a['sh'].parent=None;a['sh'].matrix_world=Matrix.Translation(S0)@s.T.matrix_world.to_quaternion().to_matrix().to_4x4()
            d=E_+(P-E_).normalized()*AL*c;Z_=W(*to) if to is not None else d+(P-E_)
            for i,h in enumerate(a['h']):
                hide(h,i!=kind)
                if i==kind:aim(h,d,Z_,roll);h.scale=(c*hs,)*3
            a['sh'].scale=(c,)*3;a['U'].scale=(c,c,c*AL/2.55);a['F'].scale=(c*1.08,c*1.08,c*AL/2.45)
            a['P']=d;a['cuff']=a['F'].matrix_world@V((a['q']*1.45,0,-1.95))
# ---------------------------------------------------------------- what goes back to the sender
class LBox:
    """a parcel made of light. op 0 shut, 1 lid open"""
    def __init__(s,n=46,c=0xff9a2a,seed=3,p=None):
        G=s.G=empty(p);m=_rm('lb7%x'%c,0xf07008 if c==0xff9a2a else c,.45,emit=.30);m2=_rm('lb7e',0xfff0c8,.3,emit=1.9);tp=_rm('lb7t',0xfff6e4,.4,emit=1.1);tb(1.0,.06,1.0,m,0,-.47,0,.02,G)
        for q in(-1,1):tb(.06,.94,1.0,m,q*.47,0,0,.02,G);tb(.94,.94,.06,m,0,0,q*.47,.02,G)
        tb(.20,.95,.02,tp,0,0,.505,.005,G);film.card(.40,.20,ptx7('rt',400,200,lambda dr:(dr.rectangle([0,0,400,200],fill='#fff4dc'),dr.rectangle([8,8,392,192],outline='#d85a10',width=8),ltext(dr,200,98,'ส่งคืน',104,'#c04a08',350)),emit=.55),-.27,-.24,.512,G);s.core=tb(.86,.86,.86,m2,0,0,0,.05,G);s.F=[]
        for i in range(4):
            a=i*PI/2;e=empty(G);pos(e,.47*math.sin(a),.48,.47*math.cos(a));rot(e,0,a,0);f=empty(e);tb(.94,.045,.47,m,0,0,-.235,.015,f);s.F.append(f)
        s.Q=blocky.Cubes(n,.45,2.6,(0xff9a2a,0xffe0a0,0xffffff),seed,.055,6)
    def set(s,x,y,z,yaw=0,sc=1,op=0,t=0,tilt=0,roll=0,q=None):
        pos(s.G,x,y,z);rot(s.G,tilt,yaw,roll);s.G.scale=(max(.001,sc),)*3
        for f in s.F:rot(f,2.3*op,0,0)
        s.Q.tick(max(0,(t if q is None else q))*1.5,x,y+.2 if op>.05 else -60,z,1)
    def off(s):s.set(0,-60,0)
class Ring7:
    """rings of force that open from a point"""
    def __init__(s,n=3,c=0xffc060,e=2.4,r=.03):r=min(r,.03)*.42;m=_rm('rr7%x'%c,c,.35,emit=e);s.R=[ttube([(math.cos(a),math.sin(a),0) for a in[i*PI/20 for i in range(41)]],1,m,None,r) for _ in range(n)]
    def set(s,x,y,z,t,t0,d=.6,k=6,flat=0,gap=.10):
        for i,o in enumerate(s.R):q=(t-t0-i*gap)/d;on=0<q<1;hide(o,not on);e=1-(1-min(1,max(0,q)))**2.2;pos(o,x,y,z);o.rotation_euler=((0 if not flat else PI/2),0,0);o.rotation_euler=(PI/2 if flat else 0,0,0);o.scale=(.2+k*e,)*3
# ---------------------------------------------------------------- nine hundred pages
def termpic(dr):
    R=random.Random(2);dr.rectangle([0,0,512,2048],fill='#f4ead2');dr.rectangle([14,0,498,2048],outline='#e0a860',width=6);ltext(dr,256,70,'ข้อตกลง',92,'#d85a10',420)
    for i in range(46):
        y=150+i*41
        if i%9==8:dr.rectangle([60,y,230,y+16],fill='#d85a10');continue
        x=56
        while x<440:w=R.randrange(24,92);dr.rounded_rectangle([x,y,min(456,x+w),y+11],5,fill='#8a7a68');x+=w+14
class Scroll7:
    """a strip of paper that unrolls along the lane toward -z"""
    def __init__(s,w=1.7):
        s.w=w;tx=ptx7('term',512,2048,termpic,emit=.20,rough=.9);s.P=[]
        for i in range(8):e=empty();c=film.card(w,w*4,tx,0,0,0,e,-PI/2);s.P.append(e)
        pp=_rm('tr7',0xe8dcc0,.9,emit=.10);s.R=empty();o=prism(18,.5,.5,-w/2,w/2,pp,0,0,s.R,.02);o.rotation_euler=(0,PI/2,0);o=prism(10,.10,.10,-w/2-.14,w/2+.14,GD(),0,0,s.R,.02);o.rotation_euler=(0,PI/2,0)
    def set(s,x,z0,d,y=.03,top=None):
        """d: how far it has run. the sheet lies on the floor from z0 to z0-d"""
        h=s.w*4
        for i,e in enumerate(s.P):
            a=i*h;on=d>a;hide(e,not on)
            if on:l=min(h,d-a);pos(e,x,y+.004*i,z0-a-l/2);e.scale=(1,l/h,1);rot(e,0,0,0)
        r=max(.16,.62-.012*d);pos(s.R,x,y+r,z0-d);s.R.scale=(1,r/.5,r/.5);s.R.rotation_euler=(d/r,0,0)
# ---------------------------------------------------------------- the queue
def qcard(n,p=None):
    """a queue ticket"""
    def d(dr):dr.rectangle([0,0,300,380],fill='#fff4dc');dr.rectangle([10,10,290,370],outline='#ff7a14',width=10);ltext(dr,150,92,'คิว',92,'#ff6a00',240);ltext(dr,150,236,str(n),190,'#3a1c0a',250)
    G=empty(p);tb(.45,.57,.02,_rm('qb7',0xe0c890,.9),0,0,-.014,.01,G);film.card(.43,.545,ptx7('q%s'%n,300,380,d,emit=.28),0,0,.002,G);return G
def counter():
    """his trunk on its side becomes a counter with a sign. C.Z moves it, faces +z"""
    C=Case();Z_=C.Z=empty();C.G.parent=Z_;pos(C.G,0,0,0);rot(C.G,0,PI/2,0)
    def d(dr):dr.rectangle([0,0,1000,360],fill='#ff7a14');dr.rectangle([14,14,986,346],outline='#fff0d0',width=12);ltext(dr,500,170,'จุดรับของ',204,'#ffffff',900)
    S_=C.S=empty(Z_);pos(S_,0,.74,.90);tb(1.62,.62,.05,_rm('pks',0x4a3020,.7),0,0,0,.02,S_);film.card(1.52,.547,ptx7('sg',1000,360,d,emit=.38),0,0,.03,S_);b=empty(Z_);pos(b,.92,1.10,.25);prism(12,.17,.05,0,.12,GD(),0,0,b,.01);tball(.045,0,.15,0,GD(),b);C.bell=b;return C
def cards7(h,n,start=2):
    """every one of them holds a queue ticket over its head"""
    K=[k for k in range(2,40) if '1' not in str(k)];L=[]
    for i in range(n):c=qcard(K[i+start-2],h.L[i]['G']);pos(c,.10,2.05,.15);rot(c,0,0,.12*(-1)**i);c.scale=(1.25,)*3;L.append(c)
    return L
# ---------------------------------------------------------------- what the four of them gave him, and one more
def lblpic(nm,c):
    def d(dr):dr.rectangle([0,0,640,360],fill='#f4e8cc');dr.rectangle([12,12,628,348],outline=c,width=14);ltext(dr,320,86,'ผู้ส่ง',78,'#8a6a4a',400);ltext(dr,320,222,nm,150,'#3a1c0a',560)
    return d
FIVE=(('กอร์ก',0xc8803c,'#a85a1a',1.25),('เซเรน่า',0x6f86e8,'#3a4ac0',1.18),('ลิเวีย',0x78c89a,'#2a8a5a',1.12),('อัลเดน',0xf0c850,'#b8861a',1.30),('?',0x1c1830,'#c02a4a',2.9))
class Parcel7:
    """brown paper, a coloured ribbon, a label with the sender. the fifth one is black"""
    def __init__(s,i):
        nm,c,hx,w=FIVE[i];s.w=w;blk=i==4;G=s.G=empty();pa=pbr('pc7%d'%i,'rough_linen',.9,0xc89a68 if not blk else 0x2a2440,nor=1.3,val=1.2 if not blk else .9);rb=_rm('pr7%d'%i,c if not blk else 0xb0203c,.45,emit=.14 if not blk else .8);h=s.h=w*.72
        if blk:lift(pa,0x3a2a70,.10)
        tb(w,h,w*.9,pa,0,h/2,0,.05,G);tb(w*1.012,h*1.012,.16*min(1.5,w),rb,0,h/2,0,.01,G);tb(.16*min(1.5,w),h*1.012,w*.912,rb,0,h/2,0,.01,G)
        for q in(-1,1):o=ttube([(0,0,0),(q*.16,.17,.02),(q*.34,.12,.0),(q*.22,-.01,0),(0,0,0)],1,rb,G,.045);pos(o,0,h+.03,0);o.scale=(min(2,w),)*3
        lw=w*.62;L=empty(G);pos(L,w*.0,h*.50,w*.462);tb(lw+.05,lw*.5625+.05,.02,_rm('tgb6',0xc8b080,.9),0,0,0,.01,L);film.card(lw,lw*.5625,ptx7('lb%d'%i,640,360,lblpic(nm,hx),emit=.26 if not blk else .5),0,0,.014,L);s.B=G
        if blk:[tb(.26,.26,.05,rb,sx*(w/2-.10),h/2+sy*(h/2-.10),w*.452,.03,G) for sx in(-1,1) for sy in(-1,1)]
        s.h_=h
    def set(s,x,y,z,yaw=0,roll=0,tilt=0,sq=1,sc=1):pos(s.G,x,y,z);rot(s.G,tilt,yaw,roll);w=sc/math.sqrt(sq);s.G.scale=(w,w,sc*sq)
# ---------------------------------------------------------------- old promises
def oldbox(nm,w=.9,c=0xb88e5c,note='#ffe27a'):
    """a small box from his old world with a yellow note on it"""
    def d(dr):dr.rectangle([0,0,420,300],fill=note);dr.rectangle([0,0,420,46],fill='#f0c850');[ltext(dr,210,(172 if len(L_)<2 else 120+96*i_),x_,118 if len(L_)<2 else 84,'#4a3010',392) for L_ in[nm.split('/')] for i_,x_ in enumerate(L_)]
    G=empty();tb(w,w*.72,w*.8,pbr('ob7%x'%c,'weathered_brown_planks' if 0 else 'rough_linen',.9,c,nor=1.1,val=1.2),0,0,0,.03,G);tb(w*.14,w*.73,w*.81,_rm('tape6%x'%0xe0d0a8,0xe0d0a8,.6),0,0,0,.005,G);film.card(w*.84,w*.60,ptx7('ob%d'%(sum(ord(q)*(i+3) for i,q in enumerate(nm))%99991),420,300,d,emit=.34),0,-.0,w*.415,G);return G
class Shards:
    """the number breaks like glass, and the pieces come back as something else"""
    def __init__(s,n=54,seed=5):
        R=random.Random(seed);s.P=[];A=_rm('sh7',0xffc840,.2,emit=1.5);B=_rm('sh7b',0xfff2c0,.2,emit=1.9);C=_rm('sh7c',0xc8b0ff,.2,emit=1.5)
        for i in range(n):x=R.uniform(-.85,.85);o=tb(R.uniform(.07,.24),R.uniform(.07,.22),.035,(A,B,A,C)[i%4],0,0,0,.004,None,taper=(R.uniform(.1,.7),1));s.P.append((o,x,R.uniform(-.28,.28),x*1.8+R.uniform(-1.2,1.2),R.uniform(-.4,2.6),R.uniform(-.6,2.2),R.uniform(-7,7)))
    def set(s,c,q,back=0):
        """c blender centre. q seconds since it broke. back 0..1: pieces fly home"""
        for o,x,y,vx,vy,vz,w in s.P:
            if q<=0 or back>=1:lie(o,Matrix.Translation(V((0,0,-60))));continue
            e=1-math.exp(-q*3.2);p=V((x+vx*e,-.1-vz*e*.6,y+vy*e-.55*q*q));h=V((x*.45,0,y*.7));b=back*back*(3-2*back);p=p.lerp(h,b);a=w*e*(1-b);lie(o,Matrix.Translation(c+p)@Matrix.Rotation(a,4,'Y')@Matrix.Rotation(a*.7,4,'X')@Matrix.Scale(1-.45*b,4))
def crater(n=30,seed=3):
    """cracked slabs that jump up in a ring"""
    R=random.Random(seed);m=pbr('cr7','medieval_blocks_03',1.1,0xb0a8d4,val=1.15,nor=1.7);L=[]
    for i in range(n):a=i*2*PI/n+R.uniform(-.08,.08);r=R.uniform(1.7,3.9);o=tb(R.uniform(.40,.80),R.uniform(.22,.36),R.uniform(.35,.65),m,0,0,0,.05);L.append((o,a,r,R.uniform(.5,1.2)))
    dk=_rm('crk7',0x241c48,.9);K=[]
    for i in range(13):a=i*2*PI/13+R.uniform(-.1,.1);P=[(0,0,0)];[P.append((P[-1][0]+.62*math.cos(a+R.uniform(-.5,.5)),0,P[-1][2]+.62*math.sin(a+R.uniform(-.5,.5)))) for _ in range(8)];K.append(ttube(P,1,dk,None,.035))
    def st(x,z,q,k=1):
        e=1-math.exp(-max(0,q)*9)
        for o,a,r,v in L:
            if q<=0:pos(o,0,-60,0);continue
            pos(o,x+r*math.cos(a)*(.7+.3*e),max(-.1,.04+(.9*v*math.sin(min(PI,q*5))+.10*v*(q>PI/5))),z+r*math.sin(a)*(.7+.3*e));rot(o,.55*v*e,-a+PI/2,0,'YZX')
        for o in K:pos(o,x,.0 if q>0 else -60,z);o.scale=(max(.01,e*k),max(.01,e*k),1)
    return st
def light7(k=1.0,key=600,px=-3.0,tz=0,ty=1.8,warm=260,wz=-8,fill=170):
    """cool key, violet rim, and the warm light of the gate from behind"""
    a=light6(k,key,px,tz,ty,1,fill);b=LAY(rl((1.8,5.2,tz+wz),(0,ty,tz),warm,(1,.74,.42),1.8));return(*a,b)
class LR:
    """two sets of lights, one for the lens looking at the gate, one for the lens looking back"""
    def __init__(s,k=1.0,key=600,tz=0,ty=1.8,warm=260,rev=1,fill=170):
        s.F=[(o,o.data.energy) for o in light7(k,key,-3.0,tz,ty,warm,-8,fill)];s.R=[]
        if rev:s.R=[(o,o.data.energy) for o in(KEY(key*.95*k,(3.2,5.2,tz-9.5),(0,ty,tz)),LAY(rl((-3.6,5.2,tz+4.6),(0,ty,tz),560*k,(.60,.52,1),1.8)),LAY(rl((-.6,2.6,tz-9.0),(0,ty,tz),330*k,(1,.72,.40),2.2)))]
        s.on(1)
    def on(s,front,k=1,warm=1):
        for o,e in s.F:o.data.energy=e*k*(front>0)
        for o,e in s.R:o.data.energy=e*k*(front<=0)
        if s.F:s.F[-1][0].data.energy*=warm
        return s
class Claws7:
    """the four cuts of the claw, made of light"""
    def __init__(s,c=0xffb060):
        m=_rm('cw7',c,.3,emit=3.0);m2=_rm('cw7b',0xfff0d0,.3,emit=3.4);s.G=empty();[ttube([(-.72+.48*i+.35*math.sin(q*PI),1.15-2.3*q,.1+.55*math.sin(q*PI)) for q in[j/10 for j in range(11)]],1,m if i%2 else m2,s.G,.045) for i in range(4)]
    def set(s,x,y,z,sc=1,roll=0,yaw=0,on=1):pos(s.G,x,y if on else -60,z);rot(s.G,0,yaw,roll);s.G.scale=(max(.001,sc),)*3
def starpic(k,n=5):
    def d(dr):
        dr.rectangle([0,0,1000,420],fill='#fff6e2');dr.rectangle([12,12,988,408],outline='#ff7a14',width=14);ltext(dr,500,88,'คะแนนจากผู้รับ',92,'#c04a08',860)
        for i in range(n):
            cx,cy=500+(i-(n-1)/2)*178,268;P=[(cx+r*math.sin(a),cy-r*math.cos(a)) for j in range(10) for r,a in[((84 if j%2==0 else 38),j*PI/5)]];dr.polygon(P,fill='#ffb400' if i<k else '#cfc6b6',outline='#a86a00' if i<k else '#a89e8c')
    return d
def starcard(k,p=None,w=1.7):
    G=empty(p);tb(w+.08,w*.42+.08,.05,_rm('sc6',0xff7a14,.35,emit=.8),0,0,-.03,.03,G);film.card(w,w*.42,ptx7('st%d'%k,1000,420,starpic(k),emit=.42),0,0,.0,G);return G
def lawpic(dr):
    dr.rectangle([0,0,900,1160],fill='#fff6e2');dr.rectangle([12,12,888,1148],outline='#ff7a14',width=14);dr.rectangle([24,24,876,190],fill='#ff7a14');ltext(dr,450,104,'ฉบับย่อ',128,'#ffffff',700)
    def box(x,y,r=74):dr.rectangle([x-r,y-r,x+r,y+r],fill='#f0a040',outline='#8a4a10',width=8);dr.rectangle([x-14,y-r,x+14,y+r],fill='#fff0d0')
    def arr(x0,x1,y,c):s_=1 if x1>x0 else -1;dr.line([x0,y,x1-s_*50,y],fill=c,width=34);dr.polygon([(x1,y),(x1-s_*70,y-56),(x1-s_*70,y+56)],fill=c)
    def man(x,y):dr.rectangle([x-52,y-120,x+52,y-22],fill='#f0b890',outline='#7a4a2a',width=6);dr.rectangle([x-56,y-132,x+56,y-88],fill='#241c20');dr.rectangle([x-66,y-20,x+66,y+96],fill='#3f5a86',outline='#22304a',width=6);dr.rectangle([x-30,y-70,x-14,y-46],fill='#241c20');dr.rectangle([x+14,y-70,x+30,y-46],fill='#241c20')
    man(190,430);box(700,430);arr(590,300,430,'#3a7ac0');ltext(dr,450,590,'รับก่อน',118,'#245a9a',700);dr.line([60,672,840,672],fill='#e0c090',width=8);man(190,840);box(700,840);arr(300,590,840,'#e05a10');ltext(dr,450,1010,'แล้วส่งคืน',118,'#c04a08',780)
def lawcard(p=None,w=1.5):
    G=empty(p);h=w*1160/900;tb(w+.08,h+.08,.05,_rm('sc6',0xff7a14,.35,emit=.8),0,0,-.03,.03,G);film.card(w,h,ptx7('law',900,1160,lawpic,emit=.40),0,0,.0,G);return G
__all__=[k for k in globals() if not k.startswith('__')]
