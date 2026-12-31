"""EP.2 V2: a box, an address nobody can read, and a town whose clock jumps from twenty to nine."""
from shots3 import *
import shots2 as S2,edl5,mouth
from sets9 import _rm
from shots import grip,boxhands
import math
_V={}
def mv(k,t,a=.46):
    if k not in _V:_V[k]=mouth.track(D+f'ep02/vf/{k}.wav')
    i=(t-edl5.AT[k][1]+.03)*40;e=_V[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
LAY=lambda l,v=False:setattr(l,'visible_glossy',v) or l
# ---------------------------------------------------------------- the black parcel
def scrape(d,x,y,r,seed=6):
    """the same purple wound that is on the clock face"""
    R=random.Random(seed);d.ellipse([x-r*1.15,y-r,x+r*1.15,y+r],fill='#a890d8')
    for _ in range(40):q=R.uniform(-1,.8)*r;w=R.uniform(-.75,.9)*r;d.line([x+q,y+w,x+q+R.uniform(.25,.65)*r,y+w-R.uniform(.25,.6)*r],fill=R.choice(('#6a34b8','#f4f0ff','#8a50d0')),width=max(5,int(r*.13)))
def pbox(s=1):
    G=empty();dk=_rm('pbx',0x2a2146,.42);ed=_rm('pbe',0x9a4cff,.4,emit=4.5);gd=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);tb(.96*s,.78*s,.84*s,dk,0,0,0,.05,G);tb(.07*s,.80*s,.86*s,ed,0,0,0,.01,G);tb(.98*s,.06*s,.86*s,ed,0,.13*s,0,.01,G)
    [tb(.20*s,.20*s,.20*s,gd,a*.41*s,b*.32*s,c*.35*s,.025,G) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    def dr(d):d.rectangle([0,0,300,220],fill='#efe6cf');d.rectangle([8,8,292,212],outline='#d02a3a',width=9);ctext(d,150,104,'ด่วน',120,'#d02a3a',260)
    film.card(.36*s,.26*s,ptex('rush',300,220,dr,emit=.15),-.25*s,-.12*s,.432*s,G);return G
def slipb(red=0,s=1):
    """the back of the note"""
    def dr(d):
        d.rectangle([0,0,520,640],fill='#efe6cf');d.rectangle([14,14,506,626],outline='#7a30d0',width=8);ctext(d,260,86,'ส่งกล่องนี้ถึง',66,'#5a4a3a',440);ctext(d,190,208,'บันไดขั้นที่',84,'#1c1420',300);scrape(d,424,204,56);d.line([40,300,480,300],fill='#b9a88a',width=4);ctext(d,260,376,'ก่อนระฆังเย็นเงียบ',70,'#5a1fb0',440)
        if red:d.rectangle([34,452,486,600],fill='#c8202e');ctext(d,260,524,'ไม่ทัน = มิล่าหาย',88,'#fff4e0',420)
    G=empty();m=ptex('slipb%d'%red,520,640,dr,emit=.14);film.card(.52*s,.64*s,m,0,0,.006,G);tb(.52*s,.64*s,.008,_rm('slb',0xe6dcc4,.85),0,0,0,.001,G);return G
# ---------------------------------------------------------------- the slime
SK=1.2
class Slime:
    def __init__(s,lv='36'):
        G=s.G=empty();m=_rm('slm',0x2fc07c,.09,emit=.05);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=1;b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(.2,.6,.3)
        o=tb(2.70,2.20,2.50,m,0,1.12,0,.40,G);[setattr(q,'segments',5) for q in o.modifiers if q.type=='BEVEL']
        lt=_rm('slm2',0x9af5c8,.2,emit=.5);tb(.62,.20,.05,lt,-.62,1.92,1.17,.02,G,rx=-.35);tb(.20,.20,.05,lt,-.12,1.95,1.16,.02,G,rx=-.35)
        R=random.Random(3);multi([((math.cos(a)*R.uniform(1.25,1.5),math.sin(a)*R.uniform(1.15,1.4),.10),(R.uniform(.3,.6),R.uniform(.3,.6),R.uniform(.18,.34))) for a in[i*PI/9 for i in range(18)]],m,G,.07)
        w=_rm('slw',0xf8fff8,.2,emit=.12);dk=_rm('sld',0x0c2018,.12);gl=_rm('slg',0xffffff,.2,emit=2.5);s.I=[];s.L=[]
        for q in(-1,1):
            tb(.66,.80,.10,w,q*.56,1.38,1.235,.05,G);I=empty(G);tb(.36,.54,.05,dk,0,0,0,.03,I);tb(.12,.14,.03,gl,-.07,.13,.035,.01,I);tb(.07,.07,.03,gl,.08,-.14,.035,.01,I);s.I.append((I,q));L=empty(G);pos(L,q*.56,1.80,1.255);tb(.74,.86,.13,m,0,-.43,0,.05,L);s.L.append(L)
        s.M=empty(G);pos(s.M,0,.72,1.25);tb(.90,.60,.06,_rm('slk',0x10301f,.5),0,0,0,.06,s.M);s.T=empty(G);pos(s.T,.05,.60,1.30);tb(.42,.40,.08,_rm('slt',0xf07a90,.35),0,0,0,.08,s.T);s.k=empty(G);pos(s.k,0,2.30,0);s.J=dict(head=s.k);s.tag=Tag(s.J,[lv],up=.62,size=.95)
    def set(s,x,y,z,yaw=0,h=1,look=(0,0),lid=0,mouth=.12,tongue=0,lean=0,roll=0):
        pos(s.G,x,y,z);rot(s.G,lean,yaw,roll);w=h**-.5;s.G.scale=(w*SK,w*SK,h*SK)
        for I,q in s.I:pos(I,q*.56+.14*look[0],1.38+.12*look[1],1.30)
        for L in s.L:hide(L,lid<.03);L.scale=(1,1,max(.02,lid))
        s.M.scale=(1,1,max(.05,mouth));hide(s.T,tongue<.03);s.T.scale=(1,1,max(.02,tongue))
def wob(t,t0,a=.4,w=17,k=4.2):
    """height of a jelly after a blow at t0: flat, tall, less flat..."""
    q=t-t0;return 1 if q<0 else 1-a*math.cos(w*q)*math.exp(-k*q)
# ---------------------------------------------------------------- running, and a rider on the back
def run(J,x0,z0,yaw,d,L=1.0,y=0,lean=.24,arms=1.0):
    dx,dz=math.sin(yaw),math.cos(yaw);ph=d/(2*L);k_=J['root'].scale[2];pos(J['root'],x0+dx*d,y-.13+.085*math.cos(4*PI*(ph-.43)),z0+dz*d);rot(J['root'],0,yaw,0)
    for s,q,o in(('R',-1,0),('L',1,.5)):
        f=ph+o;k=math.floor(f);r=f-k;c0=(k+.18-o)*2*L
        if r<.36:c=c0;h=0;pt=.65*max(0,(r-.22)/.14)**1.4
        else:e=(r-.36)/.64;w=e*e*(3-2*e);c=c0+2*L*w;h=.46*math.sin(PI*e**.85)**.9;pt=.65+.55*math.sin(PI*min(1,e/.6))-1.0*max(0,e-.45)/.55 if e<1 else 0
        foot(J,s,(x0+dx*c+q*.22*dz,y+h,z0+dz*c-q*.22*dx),yaw,pt)
    sw=math.sin(2*PI*ph+.3);J['torso'].rotation_euler[2]+=.16*sw;J['head'].rotation_euler[2]-=.14*sw;J['torso'].rotation_euler[0]+=lean;J['head'].rotation_euler[0]-=lean*.85
    if arms:
        for s,q in(('L',1),('R',-1)):J['arm'+s].rotation_euler[0]+=q*sw*arms;J['el'+s].rotation_euler[0]=-1.25
    return x0+dx*d,z0+dz*d
def ride(m,n,t,fl=0,up=0,**k):
    """Mila on his back, arms over his shoulders"""
    m['root'].parent=n['torso'];use(m,0,-.52+up+.03*sin(t*13)*(1-fl),-.70,0);pose(m,torso=(.10,.05*sin(t*7),.05*sin(t*9)),head=(-.06+.08*sin(t*8)*fl,.12*sin(t*3),.10+.05*sin(t*6)),legL=(-1.15+.22*sin(t*9)*fl,0,.42),knL=1.35+.3*sin(t*11)*fl,legR=(-1.15-.22*sin(t*9)*fl,0,-.42),knR=1.35-.3*sin(t*10)*fl)
    for sd,s in(('L',1),('R',-1)):hand(m,sd,lambda s=s:n['torso'].matrix_world@V((s*.40,-.33,.80)),(1,-.35,-.1))
    mlook(m,**k)
def boxon(n,B,z=.86,y=.30):grip(n,B,z,y);boxhands(n,z-.08,y,.66)
def eve(k=1.0):sun(k);dim(1.0)
DUST=lambda n=60,seed=4,c=(0xd8c4a0,0xb8a484,0xf0e4cc),s=.09,sp=6:blocky.Cubes(n,1.8,2.2,c,seed,s,sp)
# 1 ---- out of the guild and down the street, straight at us
@shot(2.4)
def burst():
    S=stairs2();Z=S['Z'];yonder(Z);n=ren();m=mil();B=pbox();C_=crowd((('man','62',-2.75,4.4,PI/2),('maid','34',2.7,2.4,-PI/2),('smith','56',-3.1,-.6,PI/2),('girl','29',2.9,-2.0,-PI/2),('kid','8',-2.5,1.6,PI/2)));KY=KEY(900,(-3.4,4.4,-4.5),(0,2.0,3));PT=blocky.Cubes(60,3.4,5,(0xf7a8c4,0xfbd6e2),4,.05,3);rimp=LAY(rl((2.6,4.2,13),(0,2,6),500,(1,.72,.42),1.2))
    def f(t,u):
        d=4.3*(t+.15);z=8.2-d;PT.tick(t,0,0,z,1);pos(KY,-3.4,4.4,z-7.5);pos(rimp,2.6,4.2,z+6);n['tag'].show(0,1);m['tag'].show(0,1)
        use(n,0,0,0,PI);pose(n,head=(.04,.10*sin(t*3),0));run(n,-.50,8.2,PI,d,arms=0);boxon(n,B);mlook(n,eye=1.12,brow=.45,browY=.3,smile=-.05,mouth=.28+.10*sin(t*11),nob=1)
        use(m,0,0,0,PI);pose(m,head=(.02,.22+.1*sin(t*4),.05*sin(t*8)));run(m,1.02,9.9,PI,d*1.02,L=.94,arms=1.0);mlook(m,eye=1.2,browY=1.0,brow=-.5,smile=-.1,mouth=.34+.12*sin(t*9),lx=-.4)
        for i,(J,x,z0,y) in enumerate(C_):
            q=z-z0;a=ss(3.0,1.2,q) if 0 else 1-clamp((q-1.2)/2.2);s=-1 if x<0 else 1;hp=.55*math.sin(PI*clamp(a))*(a<1);yw=y+(PI if 0 else 0);use(J,0,0,0,yw);pose(J,torso=(-.30*a,0,.10*s*a),head=(-.16*a,(.5 if s<0 else -.5)*a,.06*sin(t*7+i)));fst(J,x+s*.75*a,z0,yw,y=hp);[hand(J,sd,lambda J=J,w=w,a=a:T_(J,w*.6,.2,.35)().lerp(T_(J,w*.95,1.25,.25)(),a),(1,-.4,-.2)) for sd,w in(('L',1),('R',-1))];mlook(J,eye=1+.35*a,browY=.4+.9*a,smile=.4-.5*a,mouth=.45*a)
        LK((.65-u*.75,1.35+.05*sin(t*22),z-8.4+u*.9),(.08,1.92,z),40,.05-.08*u,focus=(-.4,2.3,z),f=2.8)
    return f
# 2 ---- thirty-six levels of jelly, between them and the stairs
@shot(2.8)
def slam():
    S=stairs2();Z=S['Z'];n=ren();m=mil();B=pbox();SL=Slime();C_=crowd((('man','62',-2.9,-3.6,PI/2),('girl','29',3.0,-3.2,-PI/2),('kid','8',-2.3,-7.2,PI/2)));KEY(520,(-4.4,5.6,3.6),(0,1.6,-3));LAY(rl((3.4,6.2,-11.5),(0,2.0,-5.5),700,(1,.74,.44),1.6));Q=DUST(110,4,s=.11,sp=9);T0=.86;PR=[crate(x,0,z,q,ry) for x,z,q,ry in((-2.6,-5.0,.8,.3),(2.7,-5.4,.7,-.4),(2.2,-7.4,.6,.8),(-2.2,-2.2,.55,.1))]
    def f(t,u):
        z=-5.6;fall=clamp(t/T0);SL.set(0,15*(1-fall**2) if t<T0 else 0,z,.05*sin(t*5),h=1.32-.1*fall if t<T0 else wob(t,T0,.55,15,3.2),look=(0,-.6 if t<T0 else .2),lid=.0 if t<1.7 else .85*bump(1.7,1.95,t),mouth=.6 if t<T0+.4 else .15);SL.tag.show(0,1 if t>1.25 else 0)
        q=t-T0;Q.tick(max(0,q)*1.6,0,.1 if q>0 else -60,z,1.6)
        for i,o in enumerate(PR):p=q-.03*i;y=max(0,(3.4-.4*i)*p-5.2*p*p) if p>0 else 0;o.location.z=y;rot(o,1.4*y*(i%2-.5),(.3,-.4,.8,.1)[i]+y*.8,.9*y*(.5-i%2))
        TS=.55;dm=3.1*TS;zr=1.6;k=ss(TS,TS+.42,t)
        for J,x,zz,yw in((n,-1.62,zr,PI),(m,1.66,zr+.7,PI)):
            use(J,0,0,0,PI);jolt=.16*bump(T0,T0+.30,t);pose(J,torso=(-.18*k*(1-.5*ss(1.6,2.2,t)),0,0),head=(-.16*k-.08*sin(t*4)*k,.05*sin(t*3),.04*sin(t*5)))
            A=lambda J=J,x=x,zz=zz:run(J,x,zz,PI,3.1*min(t,TS),arms=0);BB=lambda J=J,x=x,zz=zz:fst(J,x,zz-dm-.12,PI,lead=.24,y=jolt)
            A() if t<TS else settle(J,k,A,BB)
        boxon(n,B);arms(m,t,a=.54,y=.04+.03*sin(t*17)*k,z=.08);mlook(n,eye=1.3,browY=1.1);mlook(m,eye=1.3,browY=1.1);n['tag'].show(0,0);m['tag'].show(0,0)
        for i,(J,x,z0,y) in enumerate(C_):
            a=ss(T0-.35+.05*i,T0+.5,t);s=-1 if x<0 else 1;use(J,0,0,0,y);pose(J,torso=(-.34*a,0,.1*s),head=(-.2*a,0,0));fst(J,x+s*.7*a,z0,y,y=.5*math.sin(PI*a));[hand(J,sd,lambda J=J,w=w,a=a:T_(J,w*.6,.2,.35)().lerp(T_(J,w*.95,1.3,.2)(),a),(1,-.4,-.2)) for sd,w in(('L',1),('R',-1))];mlook(J,eye=1.35,browY=1.2,smile=-.4,mouth=.5*a);J['tag'].show(0,0)
        LK((.35-u*.3,3.25,9.2-u*1.5),(.02,1.75+.55*(1-ss(.3,T0,t)),-3.6),44,-.03+.05*u,focus=(0,1.8,-3.8),f=4.0)
    return f
# 3 ---- it only has eyes for a number
@shot(2.2)
def eyes():
    S=stairs2();Z=S['Z'];n=ren();m=mil();B=pbox();SL=Slime();KEY(620,(-4.0,4.6,2.8),(0,1.8,-4.4));LAY(rl((3.6,5.0,-9),(0,2.0,-5.5),600,(1,.74,.44),1.4))
    def f(t,u):
        w=ss(.62,.78,t);l=(lerp(.9*sin(t*5.5),.78,w),lerp(.2,-.45,w));hp=abs(sin((t-1.55)*7))*.35*(1.55<t<2.0);SL.set(-.62,hp,-5.9+.8*ss(1.55,2.0,t),.22,h=(1+.05*sin(t*6))*(1+.18*ss(0,.20,hp))-.16*bump(1.38,1.6,t),look=l,lid=.42*(1-ss(.55,.70,t)),mouth=.14+.75*ss(.85,1.05,t),tongue=ss(.95,1.15,t)*(.8+.2*sin(t*14)));SL.tag.show(0,1)
        n['tag'].show(0,0);m['tag'].show(0,1.25*(1+.10*sin(t*13)*w));use(m,0,0,0,PI-.10);pose(m,torso=(-.12*w,0,.02*sin(t*21)*w),head=(-.12,.06,.03*sin(t*19)*w));fst(m,1.68,-2.05,PI-.10);arms(m,t,a=.52,y=.02,z=.06);mlook(m)
        use(n,0,0,0,PI+.15);pose(n,torso=(-.06,0,0),head=(-.06,-.30*w,0));fst(n,-3.0,-1.1,PI+.15);boxon(n,B);mlook(n)
        LK((.30-u*.25,2.15,6.4-u*.9),(.42,2.22,-3.6),41,.03-.03*u,focus=(0,1.9,-4.4),f=2.4)
    return f
# 4 ---- he does the only thing he knows: he stands in the way
@shot(2.8)
def guard():
    S=stairs2();Z=S['Z'];yonder(Z);n=ren();m=mil();B=pbox();SL=Slime();KEY(620,(4.8,4.8,1.6),(0,2.0,-1.0));LAY(rl((-3.4,4.8,-3.6),(0,2.2,-.9),620,(1,.72,.42),1.2));Q=DUST(60,8,c=(0x9af5c8,0x35c884),s=.10,sp=6)
    def f(t,u):
        TS=1.42;q=clamp(t/TS);hh=abs(math.sin(PI*2*q))*1.15*(q<1);z=lerp(-8.2,-2.72,q);air=hh>.05
        lean=.20*bump(TS-.02,TS+.5,t)-.06*bump(TS+.4,TS+.9,t);SL.set(.05,hh,z,0,h=lerp(.80,1.15,ss(0,.45,hh)) if q<1 else lerp(.80,wob(t,TS,.34,14,3.4),ss(TS,TS+.08,t)),look=(0,0),lean=lean,mouth=.5);SL.tag.show(0,0);Q.tick(max(0,t-TS)*1.5,0,.2 if t>TS else -60,-1.5,1.2)
        k=ss(.42,.86,t);b=ss(TS-.05,TS+.12,t);use(n,0,0,0,PI-.10);use(n,0,0,0,PI-.42*k);pose(n,torso=(-.10*k-.12*b*(1-ss(TS+.5,TS+1.1,t)),0,0),head=(.10*b-.04,0,.03*sin(t*30)*b*(1-ss(TS+.6,TS+1.2,t))));fst(n,lerp(-1.75,-.02,k),-.62+.22*b,PI-.42*k,lead=.12+.2*sin(t*20)*(0<k<1));[hand(n,sd,lambda s=s:T_(n,s*.48,.34,.60)().lerp(T_(n,s*1.12,.86,.14)(),k),(1,-.4,-.3)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=lerp(1.2,.06,ss(TS-.10,TS+.02,t)),brow=.7,browY=-.1,smile=-.5,mouth=.22*b,nob=1)
        use(m,0,0,0,PI);pose(m,torso=(-.10-.10*k,0,0),head=(-.05,.05,.05*sin(t*25)));fst(m,-.55,.62,PI-.40);[hand(m,sd,lambda s=s:m['head'].matrix_world@V((s*.62,-.36,.10)),(1,-.6,-.2)) for sd,s in(('L',1),('R',-1))];mlook(m,eye=1.35,browY=1.3,brow=-.8,smile=-.6,mouth=.4,lx=-.2);n['tag'].show(0,1);m['tag'].show(0,1)
        pos(B,-1.75,.39,-.95);rot(B,0,.3,0)
        LK((5.75-u*.35,2.10+.04*sin(t*20)*(t<TS),-1.10+u*.1),(0,1.98,-1.02),50,-.05+.06*u,focus=(0,2.3,-.7),f=3.4)
    return f
# 5 ---- nobody home
@shot(4.0)
def blind():
    S=stairs2();Z=S['Z'];n=ren();m=mil();SL=Slime();n['tag'].up=1.16;KEY(620,(-3.4,4.6,4.6),(0,2.0,-2.4));LAY(rl((3.8,4.8,-6.5),(.4,2.0,-2.6),560,(1,.74,.44),1.4));qm=bigtxt('?',1.60,3.55,-2.6,0xfff0c0,1.35,3)
    def f(t,u):
        p=ss(3.02,3.14,t)*(1-ss(3.36,3.55,t));a=ss(.35,.6,t)*(1-ss(.95,1.15,t));c=ss(1.10,1.32,t)*(1-ss(1.75,1.95,t));bl=bump(.70,.84,t)+bump(1.42,1.56,t)+bump(3.12,3.42,t)
        lx=(-.95*a+.95*c)*(t<2)+(t>=2)*(.55*sin((t-2.0)*2.4));SL.set(1.72-.10*ss(.3,1.4,t),0,-2.75,-PI/2+1.02,h=1+.03*sin(t*4)-.10*p+(.09*math.sin((t-3.2)*24)*math.exp(-(t-3.2)*4) if t>3.2 else 0),look=(lx,.55*a-.1+.35*(t>2.0)),lid=min(1,.28*(t<2)+bl),mouth=.12+.12*c,lean=.10*bump(.3,1.6,t),roll=.10*sin(t*2.3)-.10*p);SL.tag.show(0,1 if t<1.15 else 0);qm(ss(1.15,1.35,t)*(1-ss(2.6,2.8,t))*(1+.06*sin(t*8)))
        op=ss(1.30,1.44,t);dn=ss(1.55,1.95,t);wv=ss(2.05,2.25,t)*(1-ss(2.80,2.98,t));pk=ss(2.90,3.10,t);use(n,0,0,0,PI/2-.80);pose(n,torso=(-.10*(1-op)+.10*wv,0,0),head=(-.05*(1-op)+.04*sin(t*3)*op,.10*op,.10*op*sin(t*2.4)));fst(n,-1.02,-2.05,PI/2-.80);mlook(n,eye=lerp(.05,1.22,op),brow=-.35*op+.4*(1-op),browY=.9*op,smile=-.45+.80*ss(2.3,2.9,t),lx=.45*op,mouth=.18*bump(1.35,1.8,t)+.25*bump(3.15,3.8,t))
        face=lambda y,o=0:SL.G.matrix_world@V((o,-1.36,y))
        hand(n,'R',lambda:T_(n,-1.10,.86,.14)().lerp(T_(n,-.50,.24,.40)(),dn),(1,-.4,-.3));hand(n,'L',lambda:T_(n,1.10,.86,.14)().lerp(T_(n,.52,.40,.50)(),dn).lerp(face(1.45,-.3)+V((-.42+.02*sin(t*3),-.10,.16*sin(t*15))),wv).lerp(face(.98,-.55)+V((-.30+.28*p,.02,0)),pk*(1-ss(3.5,3.8,t))),(1,-.5,-.2))
        use(m,0,0,0,.55);pose(m,torso=(.05,0,0),head=(-.02,.10,.06*sin(t*3)));fst(m,-2.10,-4.3,.40);[hand(m,sd,lambda s=s:T_(m,s*.44,.95,.55)().lerp(T_(m,s*.60,.20,.30)(),ss(2.0,2.4,t)),(1,-.6,-.2)) for sd,s in(('L',1),('R',-1))];mlook(m,eye=1.28,browY=1.1,brow=-.4,smile=-.1,lx=.5,mouth=.05+.42*ss(1.5,1.8,t));n['tag'].show(0,1);m['tag'].show(0,0)
        v=max(0,t-2.0)/2.0;cam(t,2.0,lambda:LK((-.05+t*.12,2.15,7.7-t*.35),(.14,2.12,-2.5),40,-.02+.02*t,focus=(-.2,2.2,-2.2),f=2.6),lambda:LK((-.75+v*.28,2.50,4.4-v*.30),(-.12,2.16,-2.4),41,.03-.05*v,focus=(-.2,2.3,-1.9),f=2.4))
    return f
# 6 ---- twenty, and then...
@shot(2.4)
def tick():
    S=stairs2();Z=S['Z'];n=ren();m=mil();m['tag'].k=0;SL=Slime();KEY(420,(-2.6,3.8,3.6),(0,2.5,-2));LAY(rl((2.8,4.2,-5),(0,2.7,-2),420,(1,.72,.42),1));rd=LAY(rl((1.6,3.2,2.4),(0,2.6,-1.8),0,(1,.16,.12),1))
    def f(t,u):
        a=ss(1.15,1.24,t);b=ss(.35,.65,t);rd.data.energy=150*a*(.7+.3*math.cos((t-1.15)*9));use(n,0,0,0,.05);pose(n,torso=(.02-.10*a,.06*b,0),head=(-.02-.10*a+.03*sin(t*26)*a,-.22*(1-b)+.26*b*(1-a),.08*b*(1-a)));fst(n,-.05,-2.0,.05);arms(n,t,a=.60,y=.20+.40*a,z=.40);mlook(n,eye=lerp(1.0,1.48,a),brow=lerp(-.2,-.95,a),browY=lerp(.5,1.45,a),smile=lerp(.65,-.7,a),lx=-.4*(1-b)+.5*b*(1-a),ly=-.5*b*(1-a),mouth=.42*a*(1-.3*ss(1.6,2.2,t)),nob=1 if a>0 else 0);n['tag'].show(0,1)
        SL.set(2.35,0,-4.9,-.5,h=1+.04*sin(t*4),look=(sin(t*2),.3),lid=.2);SL.tag.show(0,0);use(m,0,0,0,.3);pose(m,head=(-.1,.1,.05*sin(t*3)));fst(m,-2.35,-3.6,.3);arms(m,t);mlook(m,eye=1.1,browY=.7,smile=.3)
        LK((.12-u*.1,2.62,3.5-u*.35-.55*a),(0,2.62,-2.0),39,.02-.06*a,focus=(0,2.75,-1.5),f=1.9)
    return f
# 7 ---- a level thirty-six trampoline
@shot(2.8)
def bounce():
    S=stairs2();Z=S['Z'];n=ren();m=mil();B=pbox();SL=Slime();KEY(760,(5.0,5.0,4.0),(0,2.0,-3.6));LAY(rl((-3.8,5.6,-9.0),(0,2.6,-5),600,(1,.74,.44),1.5));Q=DUST(80,4,c=(0x9af5c8,0x35c884,0xffffff),s=.10,sp=8);T1,T2,T3=.86,1.32,1.92
    def f(t,u):
        z1=-1.55;sz=-5.0;dr=5.0;h=1+.03*sin(t*5) if t<T2 else lerp(1,.40,ss(T2,T2+.34,t)) if t<T3-.12 else lerp(.40,1.55,ss(T3-.12,T3+.10,t)) if t<T3+.10 else 1+.55*math.cos((t-T3-.10)*13)*math.exp(-(t-T3-.10)*3)
        SL.set(0,.5*math.sin(PI*clamp((t-T3)/.5))*(t>T3),sz,PI-.62,h=h,look=(.6*sin(t*3),.4) if t<T2 else (0,.95),lid=.2 if t<T2 else 0,mouth=.12 if t<T2 else .75);SL.tag.show(0,0);top=2.18*SK*h
        use(n,0,0,0,PI)
        if t<T1:pose(n);run(n,-.10,z1+dr*T1,PI,dr*t,arms=0,lean=.30);w=0;air=0
        else:
            air=t<T2 or t>T3
            if t<T2:q=(t-T1)/(T2-T1);y=lerp(0,2.18*SK,q)+1.05*math.sin(PI*q);z=lerp(z1,sz+.1,q);cr=.25+.3*q
            elif t<=T3:y=top;z=sz+.1;cr=lerp(.35,1.0,ss(T2,T2+.3,t))*(1-ss(T3-.10,T3,t))
            else:q=t-T3;h3=lerp(.40,1.55,ss(T3-.12,T3+.10,T3));y=2.18*SK*(h3+(1.5-h3)*ss(0,.16,q))+13.5*q-4.5*q*q;z=sz+.1-3.2*q;cr=.15+.5*ss(0,.4,q)
            pose(n,torso=(.24*cr+.05,0,0),head=(-.30 if t>T3 else -.05,0,0),legL=(-.95*cr,0,.10),knL=1.7*cr,legR=(-(.95 if t<=T3 and t>=T2 else .35)*cr,0,-.10),knR=1.7*cr);ys=.52*(1-math.cos(min(1.4,.95*cr)))*.9;pos(n['root'],-.10,y-.10-(.34*cr if T2<=t<=T3 else .1*cr),z)
        boxon(n,B);mlook(n);ride(m,n,t,fl=1 if t>T1 and air else 0,eye=1.45,browY=1.3,brow=-.7,smile=-.5,mouth=.75 if t>T3 else .35);n['tag'].show(0,0);m['tag'].show(0,1);Q.tick(max(0,t-T3)*1.8,0,1.6 if t>T3 else -60,sz,1.4)
        up=ss(T3-.02,T3+.55,t);LK((2.75-u*.4,1.90,7.4-u*1.1),(-.02,2.40+3.6*up,-3.8),43,-.04+.08*u,focus=(0,2.4,-4.4),f=4.0)
    return f
# 8 ---- over the roofs
@shot(3.4)
def fly():
    S=stairs2();Z=S['Z'];yonder(Z);n=ren();m=mil();B=pbox();SL=Slime();KY=KEY(900,(-3.6,12.5,-14),(0,9.2,-8));rm=LAY(rl((3.2,12.0,-3.0),(0,9.4,-8),900,(1,.70,.40),1.4));PT=blocky.Cubes(110,4.2,6,(0xf7a8c4,0xfbd6e2,0xffe9b0),4,.06,3);W2=blocky.Cubes(50,3.6,7,(0xffffff,0xfff0d0),9,.035,9)
    def f(t,u):
        y=8.35+1.15*math.sin(PI*clamp(.18+.72*u));z=-6.4-3.4*u;PT.tick(t*.9,0,y-2.6,z-1.0,1);W2.tick(t*1.6,0,y-3.2,z-.5,1);pos(KY,-3.6,y+3.4,z-6.5);pos(rm,3.2,y+3.0,z+5);SL.set(.2,0,-5.0,PI,h=1+.12*sin(t*9),look=(0,.9),mouth=.6);SL.tag.show(0,0)
        use(n,0,0,0,PI);rot(n['root'],.10+.10*sin(t*1.6),PI,.10*sin(t*1.9));pos(n['root'],.0,y-.9,z);pose(n,torso=(.16,.05*sin(t*2),.04*sin(t*3)),head=(-.12,.10*sin(t*2.2),.06*sin(t*3)),legL=(-.75+.55*sin(t*7),0,.12),knL=.95+.45*sin(t*7+1),legR=(-.75-.55*sin(t*7),0,-.12),knR=.95-.45*sin(t*7+1));boxon(n,B);mlook(n,eye=1.25,brow=.35,browY=.5,smile=.25,ly=.35,mouth=.42+.12*sin(t*9))
        ride(m,n,t,fl=1,up=.34,eye=.10 if t<1.55 else 1.42,browY=1.2,brow=-.7 if t<1.7 else -.2,smile=lerp(-.6,1.0,ss(1.7,2.1,t)),mouth=.80 if t<1.5 else .55+.2*sin(t*8))
        q=ss(1.75,2.15,t);hand(m,'R',lambda:(n['torso'].matrix_world@V((-.40,-.33,.80))).lerp(m['torso'].matrix_world@V((-.95,-.15,1.62+.1*sin(t*9))),q),(1,-.35,-.1));n['tag'].show(0,0);m['tag'].show(0,1)
        LK((1.25-u*1.9,y+1.75,z-6.6),(.02,y+.74,z),36,-.10+.20*u,focus=(0,y+.8,z),f=5.0)
    return f
# ---------------------------------------------------------------- scene 1: what the note really says
def mil2():m=mila();m['tag']=Tag(m,['2','0'],up=1.42,size=.62);return m
def count(m,t,a,b,base=1.0):
    """her number slips to zero and back, slower than two flashes a second for the frame, the digit alone jumps"""
    z=a<t<b and math.sin((t-a)*21)>-.1;m['tag'].show(1 if z else 0,base*(1.25 if z else 1))
def tears(m,t,a):
    """two drops, one on each cheek, riding on the face"""
    return None
@shot(3.0)
def flip():
    S,pe,CR,ey_,ee=cracks();S['glow'](0,(.45,.10,1),0);pe.default_value=0;ee.default_value=0;sun(.60);dim(.85);n=ren();m=mil();h=hat17();A_=slip(s=2.2);B0=slipb(0,1.95);B1=slipb(1,1.95);KEY(300,(-2.4,4.4,6.0),(.2,2.2,1.0));vl=LAY(rl((.3,2.3,2.0),(.3,2.2,.7),0,(.65,.30,1),.7));Q=blocky.Cubes(40,.7,1.0,(0xff4a5a,0xa050ff),6,.03,4)
    def f(t,u):
        e=ss(1.42,1.55,t);n['tag'].show(0,0);m['tag'].show(0,0);use(n,0,0,0,PI-.06);pose(n,torso=(.10,0,0),head=(.24,.04*sin(t*2),.03));fst(n,1.30,2.2,PI-.06);hand(n,'R',lambda:P_(t).translation+V((.40,-.02,-.78)),(1,-.9,-.2),wr=lambda:V((-.4,.2,1)));hand(n,'L',T_(n,.5,.1,.1),(1,-.6,-.3));mlook(n);h.parent=None;pos(h,0,-20,0);vl.data.energy=26*e*(.7+.3*math.exp(-(t-1.5)*3) if t>1.5 else 1);Q.tick(max(0,t-1.45)*1.6,.15,1.5 if e>0 else -60,.8,1)
        use(m,0,0,0,.18);pose(m,torso=(0,0,.05*sin(t*2.4)),head=(-.04,.12*sin(t*1.6),.08*sin(t*2.4)));fst(m,-1.02,-1.2,.10);arms(m,t);mlook(m,smile=1.0,browY=.5)
        LK((.05+u*.12,2.95,4.75-u*.40),(.02,2.30,.6),37,.02-.02*u,focus=(.15,2.2,.85),f=3.6)
    def P_(t):
        k=ss(.42,.80,t);return Matrix.Translation(V((.10,-.86,2.16+.02*sin(t*3))))@Matrix.Rotation(.10*sin(t*2)-.05,4,'Y')@Matrix.Rotation(-.36,4,'X')@Matrix.Rotation(PI*k,4,'Z')
    def tk(t):
        M=P_(t);bk=M@Matrix.Rotation(PI,4,'Z');lie(A_,M);j=1+.05*math.exp(-abs(t-1.5)*14);lie(B0,bk@Matrix.Translation((0,.004,0))@Matrix.Rotation(0,4,'Z'));lie(B1,bk@Matrix.Translation((0,.004,0))@Matrix.Scale(j,4));hide(A_,t>.62);hide(B0,not .60<t<=1.46);hide(B1,t<=1.46)
    LATE.append(tk);return f
@shot(2.6)
def fade2():
    S,pe,CR,ey_,ee=cracks();S['glow'](0,(.45,.10,1),0);pe.default_value=0;ee.default_value=0;sun(.60);dim(.85);n=ren();m=mil2();dz=dissolver(dict(root=m['wrR']));purple();bpy.context.scene.cycles.transparent_max_bounces=30;KEY(330,(-2.6,4.0,7.4),(0,2.4,2.4));LAY(rl((2.8,4.4,-1.0),(0,2.6,2.2),420,(.80,.70,1),1.2));Q=blocky.Cubes(70,.42,.9,(0xa050ff,0x6a30ff,0xe0b0ff),5,.045,4)
    def f(t,u):
        k=ss(.62,1.12,t)*(1-ss(1.42,1.80,t));lk=ss(1.62,1.9,t);use(m,0,0,0,.16);pose(m,torso=(0,.04,.05*sin(t*3)),head=(-.03+.10*lk,-.12-.42*lk,.10*sin(t*3)*(1-lk)+.10*lk));fst(m,.12,2.3,.10);hand(m,'R',lambda:T_(m,-.94,1.24+.10*sin(t*8)*(1-lk),.40)().lerp(T_(m,-.62,1.02,.70)(),lk),(1,-.5,-.2),wr=lambda:V((0,0,1)));hand(m,'L',T_(m,.58,.16,.30),(.8,-1,-.2));mlook(m,smile=1.15-.75*lk,browY=.4+.4*lk,brow=-.1,eye=1,lx=.4*(1-lk)-.7*lk,ly=-.1,mouth=.12*(1-lk))
        H=m['armRH'].matrix_world.translation;dz(H.z-.75+1.35*k if k>.01 else -9);Q.tick(t*1.6,H.x,H.z-.35 if .7<t<1.8 else -60,-H.y,1);count(m,t,.70,1.62,1.1);n['tag'].show(0,0)
        e=ss(.80,1.05,t);use(n,0,0,0,-.30);pose(n,torso=(-.06*e+.04,-.05,0),head=(-.04-.10*e,-.22,.04*sin(t*17)*e));fst(n,1.62,.7,-.30);[hand(n,sd,lambda s=s:T_(n,s*.34,.50,.66)(),(1,-.6,-.3)) for sd,s in(('L',1),('R',-1))];mlook(n,eye=1.05+.40*e,brow=-.4-.55*e,browY=.6+.8*e,smile=-.2-.45*e,lx=-.6,ly=-.35*e,mouth=.30*e,nob=1 if e>0 else 0)
        LK((.35-u*.30,2.45,9.6-u*.7),(.14,2.62,2.0),41,-.02+.03*u,focus=(-.3,2.7,2.7),f=3.0)
    return f
# ---------------------------------------------------------------- fifty-six cannot, less than zero can
def sitg(J,x,z,yaw,t,back=.30,k=1):
    """sitting on the ground, legs forward"""
    s=J['root'].scale[2];use(J,x,-.68*s*k,z,yaw);pose(J,torso=(-back,0,.03*sin(t*3)),head=(back*.6,0,0),legL=(-1.42*k,0,.20),knL=.18,legR=(-1.36*k,0,-.22),knR=.30);[hand(J,sd,lambda w=w:J['root'].matrix_world@V((w*.72,.42,.80)),(1,.2,-.6)) for sd,w in(('L',1),('R',-1))]
@shot(4.2)
def lift():
    S,pe,CR,ey_,ee=cracks();S['glow'](0,(.45,.10,1),0);pe.default_value=0;ee.default_value=0;sun(.62);dim(.85);n=ren();m=mil();s_=folk('smith','56');B=pbox();C_=crowd((('man','62',-2.55,-.6,.5),('girl','29',2.55,-.9,-.5)));KEY(420,(-3.2,4.4,8.4),(0,1.9,2.0));LAY(rl((3.4,4.4,-1.4),(0,2.0,1.6),420,(.85,.80,1),1.2));Q=DUST(40,3,s=.07,sp=5);sw=[tb(.07,.16,.05,_rm('swt',0x9fdcff,.1,emit=.6),0,0,0,.02) for _ in range(5)]
    def f(t,u):
        T1=1.50;z0=1.7;[J['tag'].show(0,0) for J,*_ in C_];st=t<T1;sh=.035*sin(t*47)*(.35<t<T1);n['tag'].show(0,1 if t>2.3 else 0);m['tag'].show(0,0);s_['tag'].show(0,1 if t<2.3 else 0)
        if t<T1:
            p=ss(.10,.40,t);use(s_,0,0,0,0);pose(s_,torso=(.92*p+.10*sin(t*9)*p-.06,.03*sin(t*31)*p,0),head=(-.55*p,.05*sin(t*37)*p,.06*sin(t*13)));fst(s_,sh,z0-1.02,0,lead=.05);s_['root'].location.z-=.16*p;[hand(s_,sd,lambda w=w:T_(s_,w*.6,.3,.4)().lerp(V((w*.52+sh,-(z0+.06),.46)),p),(1,-.4,-.4)) for sd,w in(('L',1),('R',-1))];mlook(s_,eye=.35 if t>.45 else 1,brow=.95,browY=-.3,smile=-.6,mouth=.35,nob=1)
        else:
            q=ss(T1,T1+.30,t);c2=float(t>=2.3-1e-6);sitg(s_,-1.45*c2,lerp(z0-1.02,z0-2.0,q)+.35*c2,.55*c2,t,back=.30,k=q);sl=1-ss(T1,T1+.17,t);s_['torso'].rotation_euler[0]+=1.16*sl;s_['head'].rotation_euler[0]-=.70*sl;s_['root'].location.z-=.16*sl;[hand(s_,sd,lambda w=w:V((w*.52,-(z0+.06),.46)).lerp(s_['root'].matrix_world@V((w*.72,.42,.80)),1-sl),(1,-.4,-.4)) for sd,w in(('L',1),('R',-1)) if sl>0];s_['root'].location.z+=.30*math.sin(PI*q)+.10*bump(T1+.30,T1+.48,t);mlook(s_,eye=1.35 if t>2.9 else 1.0,browY=1.2 if t>2.9 else .2,brow=-.3,smile=-.4,mouth=.2+.35*ss(2.9,3.1,t),lx=.5*(t>2.3))
        for i,o in enumerate(sw):q=(t*1.9+i*.21)%1;H=s_['head'].matrix_world.translation;hide(o,not .5<t<T1);pos(o,H.x+(-1)**i*(.35+.55*q),H.z+.55+.55*q-.8*q*q,-H.y+.1)
        Q.tick(max(0,t-T1-.25)*1.5,0,.05 if t>T1+.25 else -60,z0-1.9,1)
        g=ss(2.40,2.70,t);l=ss(2.86,3.16,t);by=lerp(.39,1.50,l)+.03*sin(t*5)*l
        if t<2.3-1e-6:use(n,0,0,0,-.2);pose(n,torso=(.05,0,0),head=(.12,.1,.04));fst(n,1.75,.9,-.5);arms(n,t);mlook(n,eye=1.05,brow=-.5,browY=.7,smile=-.2,lx=-.5,ly=.4)
        else:
            use(n,0,0,0,.0);bd=g*(1-l);pose(n,torso=(.95*bd-.05*l,0,0),head=(-.35*bd+.02,.10*sin(t*2)*l+.16*ss(3.5,3.8,t),.05*l*sin(t*2.6)));fst(n,.10,z0-.92,0,lead=.05);n['root'].location.z-=.16*bd;[hand(n,sd,lambda w=w:V((.10+w*.54,-(z0+.02),by+.06)),(1,-.7,-.3),k=ss(2.35,2.62,t)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.05,brow=-.2,browY=.4+.4*l,smile=.15+.35*l,lx=-.45*ss(3.4,3.6,t),ly=.6*bd)
        pos(B,.10*(t>=2.3-1e-6)+sh*.4*(t<T1),by,z0+.02);rot(B,0,.03*sin(t*49)*(.35<t<T1),0)
        use(m,0,0,0,.35);pose(m,torso=(.03,0,0),head=(.05*(1-l)-.03,.16,.10*sin(t*2)));fst(m,-1.62 if t<2.29 else 1.62,.75 if t<2.29 else .45,.5 if t<2.29 else -.5);arms(m,t);mlook(m,smile=.55-.5*l,eye=1+.3*l,browY=.4+.9*l,lx=.5 if t<2.3 else -.5,ly=.3*(1-l),mouth=.5*ss(3.0,3.2,t))
        for i,(J,x,z,y) in enumerate(C_):use(J,0,0,0,y);pose(J,torso=(.03,0,.03*sin(t*2+i)),head=(.05,.1*sin(t+i),0));fst(J,x,z,y);mlook(J,eye=1+.3*l,browY=.4+.8*l,mouth=.45*l,smile=.3)
        v=max(0,t-2.3)/1.9;cam(t,2.3,lambda:LK((.45-t*.12,1.95,9.4-t*.25),(.06,1.95,1.0),42,.02,focus=(0,1.6,1.2),f=4.0),lambda:LK((-.50+v*.35,2.05,8.6-v*.7),(.04,2.12,.9),41,-.03+.04*v,focus=(0,2.4,1.2),f=3.4))
    return f
@shot(2.4)
def gui1():
    HN=guild();n=ren();m=mil();B=pbox();C_=crowd((('smith','56',-3.0,2.2,PI/2-.4),('mage','72',-3.25,4.6,PI/2-.3),('arch','38',3.1,2.4,-PI/2-.2),('girl','29',1.7,.1,PI/2-.2),('guard','75',3.45,5.6,-PI/2-.5),('maid','34',-2.7,.2,PI-.3)));whut(C_[1][0]);p=pam();KEY(420,(-2.0,4.6,11.4),(0,2.4,4.6));DS=blocky.Cubes(40,3.5,6,(0xfff0c8,0xbfe4ff),5,.03,.6);[C_[i][0]['tag'].__setattr__('k',0) for i in(1,3,4,5)]
    def f(t,u):
        DS.tick(t*.4,0,1,5,1);rot(HN[0],0,0,1.2);rot(HN[1],0,0,-2.4-u*.1);n['tag'].show(0,1);m['tag'].show(0,1);use(p,0,0,0,.1);pose(p,torso=(.08,0,0),head=(.10,.05,0));fst(p,.2,-3.62,.1);arms(p);mlook(p,eye=1.1,browY=.6,smile=-.2);p['tag'].show(0,0);d=1.5*t
        use(m,0,0,0,PI+.1);pose(m,torso=(.04,.05*sin(t*3),0),head=(-.02,.30*sin(t*2.4),.08*sin(t*4)));walk(m,1.12,7.4,PI,d,L=.52,arms=.6);mlook(m)
        use(n,0,0,0,PI-.05);pose(n,torso=(-.02,0,0),head=(-.06,.30*sin(t*1.9),.04));walk(n,-.92,7.0,PI-.03,d,L=.52,arms=0);boxon(n,B);mlook(n,eye=1.2,browY=.9)
        for i,(J,x,z,y) in enumerate(C_):a=ss(.35+.1*i,.8+.1*i,t);use(J,0,0,0,y);pose(J,torso=(.04-.06*a,.05*sin(t+i),0),head=(.03,(.35 if x<0 else -.35)*a,.05*sin(t*2+i)));fst(J,x,z,y);arms(J,t);mlook(J,eye=1+.25*a,browY=.3+.8*a,smile=.5-.5*a,mouth=.3*a);J['tag'].show(0,0) if i in(1,3,4,5) else None
        LK((.45-u*.45,2.85+u*.15,13.6-u*1.7),(.0,2.95,0),48,-.02+.03*u,focus=(0,2.6,4.6),f=5.0)
    return f
# ---------------------------------------------------------------- the clock and the note have the same wound
@shot(3.6)
def solve():
    HN=guild(((-3.2,5.3,2.2),(3.2,5.3,-.6)));n=ren();m=mil();P=slipb(1,1.0);KEY(330,(-2.4,4.0,5.8),(0,2.7,1.4));fk=LAY(rl((2.4,4.2,-3.4),(0,2.6,.6),300,(1,.86,.66),1.4));vl=LAY(rl((.66,6.9,-4.9),(.66,6.75,-6.1),0,(.62,.25,1),.5));Q=blocky.Cubes(40,.36,.5,(0xa050ff,0xd0a0ff,0xffffff),6,.04,4)
    def f(t,u):
        rot(HN[1],0,0,-2*PI/12*2.0-.03*t);rot(HN[0],0,0,-2*PI*.80);g=ss(.75,1.05,t)*(t<1.75);vl.data.energy=46*g*(.75+.25*sin(t*11));Q.tick(t*1.2,.66,6.75 if .8<t<1.75 else -60,-5.8,1);n['tag'].show(0,0 if t<1.75 else 1);m['tag'].show(0,0 if t<1.75 else 1)
        if t<1.75:
            use(n,0,0,0,PI-.10);pose(n,torso=(-.05,0,0),head=(-.26,-.12,.05));fst(n,-.92,1.9,PI-.10);r=ss(.0,.38,t);hand(n,'R',lambda:T_(n,-.55,.6,.6)().lerp(V((.02,-.98,3.38+.01*sin(t*5))),r),(1,-.7,-.2),wr=lambda:V((0,.3,1)));hand(n,'L',T_(n,.56,.14,.30),(.8,-1,-.2));mlook(n);use(m,0,0,0,PI);pose(m);fst(m,3.2,3.0,PI);arms(m,t);mlook(m)
            LK((.62-t*.10,2.95,5.6-t*.25),(.24,3.92,-1.4),39,.0,focus=lerp3((.05,3.6,.95),(.3,5.7,-6.0),ss(.72,1.02,t)),f=2.2)
        else:
            a=ss(2.12,2.26,t);b=ss(2.92,3.15,t);use(n,0,0,0,PI+.10-.5*b);pose(n,torso=(.05-.10*a,-.10*b,0),head=(.02-.12*a+.05*b,.10*sin(t*2)*(1-a)-.55*b,.10*(1-a)));fst(n,.05,1.0,PI+.10);hand(n,'R',lambda:T_(n,-.46,.40,.62)().lerp(T_(n,-.66,.92,.52)(),a),(1,-.6,-.2));hand(n,'L',lambda:T_(n,.52,.20,.36)().lerp(T_(n,.62,.60,.50)(),a),(.8,-1,-.2));mlook(n,eye=lerp(.92,1.42,a),brow=lerp(.35,-.35,a),browY=lerp(-.1,1.35,a),smile=lerp(-.25,.45,a),lx=-.3*(1-a)-.5*b,ly=.5*(1-a),mouth=.34*a*(1-ss(2.6,2.9,t)),nob=1)
            use(m,0,0,0,PI-.35);pose(m,torso=(.02,0,0),head=(0,-.25,.10*sin(t*2)));fst(m,-1.28,1.9,PI-.35);arms(m,t);mlook(m,smile=.3,browY=.8,brow=-.3,eye=1.08,lx=.6)
            v=(t-1.75)/1.85;LK((.18-v*.25,2.72,-4.3-v*.45*0+.55*a),(-.20,2.62,1.0),40,.03-.05*a,focus=(.05,2.7,.6),f=2.0)
    def tk(t):c=n['armRH'].matrix_world.translation;lie(P,Matrix.Translation(c+(V((.10,-.17,.30)) if t<1.75 else V((.0,.14,.22))))@Matrix.Rotation(-.10 if t<1.75 else PI-.1,4,'Z')@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(1.25 if t<1.75 else .9,4))
    LATE.append(tk);return f
# ================================================================ the last nine seconds
def prone(J,x,y,z,yaw=PI,t=0,p=1.42,kick=0):
    """stretched out, belly down, head toward yaw"""
    use(J,x,y,z,yaw);rot(J['root'],p*math.cos(yaw),yaw,0);pose(J,torso=(-.10,0,.04*sin(t*3)),head=(-.98,0,.03*sin(t*4)),legL=(.12+.25*sin(t*10)*kick,0,.10),knL=.20+.25*kick,legR=(.10-.25*sin(t*10)*kick,0,-.10),knR=.16+.25*kick,anL=.7,anR=.7)
def beds(S,t,k=1):S['gm'].default_value=(5+1.2*sin(t*5))*k;[setattr(l.data,'energy',18*k) for l in S['l']]
# 9 ---- down again, and the box runs away from him
@shot(2.4)
def skid():
    S=stairs2();Z=S['Z'];yonder(Z);n=ren();m=mil();B=pbox();KEY(820,(-3.4,4.8,Z-3.2),(0,1.4,Z+4));LAY(rl((3.4,4.6,Z+10),(0,1.8,Z+5),420,(1,.72,.42),1.4));Q=DUST(90,4,s=.09,sp=8);PT=blocky.Cubes(40,3.4,5,(0xf7a8c4,0xfbd6e2),4,.05,2)
    def f(t,u):
        T1=.42;beds(S,t);PT.tick(t,0,0,Z+3,1);q=clamp(t/T1);z0=Z+8.6;Q.tick(max(0,t-T1)*1.5,-.2,.05 if t>T1 else -60,Z+6.6,1.3)
        if t<T1:
            use(n,0,0,0,PI);pose(n,torso=(.10,0,0),head=(-.1,0,0),legL=(-.5,0,.1),knL=.8,legR=(-.2,0,-.1),knR=.6);pos(n['root'],-.45,5.2*(1-q*q)+.0,lerp(z0,Z+7.0,q));boxon(n,B);ride(m,n,t,fl=1,eye=1.4,browY=1.2,smile=-.4,mouth=.7)
        else:
            e=t-T1;g=ss(0,.42,e);sl=1-(1-clamp(e/1.35))**2.4;zz=lerp(Z+7.0,Z+6.4,sl);m['root'].parent=None;ld=ss(0,.26,e)
            prone(n,-.45,.28*g+.55*math.sin(PI*g)*(1-g),zz+.0,PI,t,p=lerp(.12,1.44,g));mlook(n,eye=1.30,brow=-.6,browY=1.0,smile=-.45,mouth=.5*bump(.5,1.5,t)+.2,ly=.1,nob=1)
            bq=clamp(e/1.45);bz=lerp(Z+5.9,Z+1.32,1-(1-bq)**2.1);by=.39+abs(math.sin(PI*bq*3.2))*1.05*(1-bq)**1.6;pp=B.parent;B.parent=None;B.scale=(1,1,1);tw=(1-bq)**1.5;pos(B,lerp(-.45,-.12+.15*bq,ld),lerp(1.45,by,ld),lerp(Z+6.2,bz,ld));rot(B,-2*PI*(1-(1-bq)**1.5),(.5-.5*bq)*ld,.8*math.sin(PI*bq)*tw)
            [hand(n,sd,lambda w=w:V((-.45-w*.78,-(zz-2.75-.25*g),.24+.10*abs(sin(t*9)))),(1,.1,.6),k=ss(.05,.35,e)) for sd,w in(('L',1),('R',-1))]
            sitg(m,lerp(-.45,1.25+.35*sl,ld),lerp(Z+7.7,lerp(Z+7.2,Z+6.2,sl),ld),PI-.35*ld+1.0*(1-sl)*ld,t,back=.18,k=1);m['root'].location.z+=1.0*(1-ld)+.55*math.sin(PI*g)*(1-g);mlook(m,eye=1.25,browY=1.0,brow=-.4,smile=-.2,mouth=.35,lx=.2)
        n['tag'].show(0,1 if t>1.0 else 0);m['tag'].show(0,1 if t>1.0 else 0)
        LK((.55-u*.35,2.45,Z-3.9-u*.2),(.10,1.05+1.9*(1-ss(.12,.55,t)),Z+4.6),38,.04-.06*u,focus=(0,1.0,Z+3.4),f=4.0)
    return f
# 10 ---- three
@shot(3.2)
def fadem():
    S=stairs2();Z=S['Z'];n=ren();m=mil2();B=pbox();dz=dissolver(m);purple();bpy.context.scene.cycles.transparent_max_bounces=40;z0=Z+6.2;KEY(420,(-3.0,4.2,z0+5.6),(0,2.4,z0));rm=LAY(rl((2.8,4.4,z0-3.0),(.2,2.4,z0),620,(.66,.36,1),1.3));Q=blocky.Cubes(150,.75,2.4,(0xa050ff,0x6a30ff,0xe0b0ff,0xffc080),7,.075,5);td=[tb(.055,.085,.04,_rm('tdr',0xbfe8ff,.05,emit=.9),0,0,0,.02) for _ in range(4)]
    def f(t,u):
        beds(S,t);k=ss(.15,2.9,t);h=lerp(-.35,1.55,k)+.10*sin(t*3.2);dz(h);Q.tick(t*1.7,.55,max(0,h-.5),z0,1);count(m,t,.25,3.2,1.15)
        lk=ss(.15,.45,t)*(1-ss(.62,.85,t));wp=ss(.75,1.1,t);use(m,0,0,0,-.10);pose(m,torso=(.02+.14*lk,.03*sin(t*2),.03*sin(t*2.4)),head=(.34*lk-.05*wp,-.06+.10*sin(t*1.3),.08*wp+.02*sin(t*9)));fst(m,.55,z0,-.10);hand(m,'R',lambda:T_(m,-.52,.44,.60)().lerp(T_(m,-.44,.86+.03*sin(t*9),.62)(),wp),(1,-.6,-.2),wr=lambda:V((0,0,1)));hand(m,'L',lambda:T_(m,.52,.44,.60)().lerp(m['head'].matrix_world@V((.66,-.30,.06))+V((0,0,.02*sin(t*8))),wp),(1,-.7,-.2));mlook(m,eye=1.10+.12*wp,brow=-.55-.45*wp,browY=.6+.5*wp,smile=lerp(.2,-.60,wp),ly=.8*lk-.1*wp,wet=1,mouth=mv(6,t,.44),nob=1 if t>.7 else 0)
        H=m['head'].matrix_world
        for i,o in enumerate(td):q=(t-.80-i*.52)/.95;s=(-1,1)[i%2];hide(o,not 0<=q<1);p=H@V((s*(.27+.02*q),-.545,.22-.62*q*q));o.location=p
        r=ss(.5,1.0,t);use(n,0,0,0,.35);pose(n,torso=(.40-.25*r,0,0),head=(-.30+.1*r,.10,0));kneel(n,-1.15,z0-2.1,.35,1);[hand(n,sd,lambda w=w:T_(n,w*.5,.2,.4)().lerp(T_(n,w*.42,.62+.05*sin(t*6),.95)(),r*(w<0) if w<0 else 0),(1,-.6,-.3)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=1.35,brow=-.95,browY=1.2,smile=-.6,mouth=.4*r,lx=.4,nob=1);n['tag'].show(0,0);pos(B,-.10,.39,Z+1.32)
        LK((.05+u*.22,2.45,z0+6.6-u*1.1),(.28,2.42,z0-.6),41,.03-.05*u,focus=(.5,2.7,z0+.4),f=2.4)
    return f
# 11 ---- two
def leap(n,B,Z,e,t):
    """e 0..1: from the last step to a flat dive that pushes the box over the edge"""
    zz=lerp(Z+5.35,Z+3.75,e);y=.30*ss(0,.25,e)+.62*math.sin(PI*.65*e);prone(n,-.02,y,zz,PI,t*(1 if e<1 else 0),p=lerp(.30,1.36,ss(0,.42,e)),kick=.6*(1-e));bz=lerp(Z+1.32,Z+.20,ss(.42,1,e));by=.39+.16*math.sin(PI*.5*ss(.62,1,e));B.parent=None;B.scale=(1,1,1);pos(B,.0,by,bz);rot(B,-.10*ss(.6,1,e),0,.03);[hand(n,sd,lambda w=w:V((-w*.52,-(bz+.50),by-.02)),(1,.2,.5),k=ss(.10,.45,e)) for sd,w in(('L',1),('R',-1))]
@shot(2.4)
def dive():
    S=stairs2();Z=S['Z'];n=ren();m=mil2();B=pbox();yonder(Z);KEY(620,(-4.2,4.4,Z-2.0),(0,1.2,Z+2.4));LAY(rl((3.6,4.4,Z+7),(0,1.4,Z+2.5),520,(1,.72,.42),1.4));dz=dissolver(m);purple();bpy.context.scene.cycles.transparent_max_bounces=40;Q=DUST(50,4,s=.06,sp=5);C=blocky.Cubes(80,1.0,2.4,(0xa050ff,0x6a30ff,0xe0b0ff),7,.06,5)
    def f(t,u):
        beds(S,t,1.4);T1=.62;dz(1.62+.05*sin(t*4));C.tick(t*1.4,1.62,1.0,Z+6.4,1);Q.tick(max(0,t-T1)*1.2,0,.05 if t>T1 else -60,Z+5.0,1)
        if t<T1:use(n,0,0,0,PI);pose(n,torso=(.20,0,0),head=(-.1,0,0));run(n,-.02,Z+7.9,PI,4.3*t,arms=1.0,lean=.42);pos(B,0,.39,Z+1.32);rot(B,.05*sin(t*22),0,.03)
        else:e=1-(1-clamp((t-T1)/1.70))**1.7;leap(n,B,Z,e,t)
        mlook(n,eye=1.15,brow=.6,browY=.2,smile=-.35,mouth=.55,nob=1);n['tag'].show(0,0);use(m,0,0,0,PI-.2);pose(m,torso=(.02,0,0),head=(-.05,0,.06));fst(m,1.62,Z+6.5,PI-.15);arms(m,t);mlook(m,eye=1.2,brow=-.7,browY=1.0,smile=-.5,wet=1);count(m,t,0,9,1.1)
        LK((-2.7+u*.5,2.35,Z-3.4+u*.3),(-.05,1.30,Z+2.9),36,-.05+.07*u,focus=(0,1.1,Z+2.2),f=4.0)
    return f
# 12 ---- the second this town does not have
@shot(3.0)
def one():
    S=stairs2();Z=S['Z'];n=ren();n['tag'].up=1.05;m=mil2();B=pbox();yonder(Z);KY=KEY(560,(-3.6,4.6,Z-2.8),(0,1.4,Z+1.6));LAY(rl((3.6,4.4,Z+7),(0,1.4,Z+2.5),420,(.72,.52,1),1.4));vl=LAY(rl((0,.5,Z-.4),(0,1.5,Z+1.4),0,(.74,.42,1),1.2));dz=dissolver(m);purple();bpy.context.scene.cycles.transparent_max_bounces=40;C=blocky.Cubes(110,2.4,3.0,(0xa050ff,0xe0b0ff,0xffffff),7,.06,5);D2=DUST(40,4,s=.06,sp=5)
    def f(t,u):
        T=.75;b=ss(1.30,1.55,t);beds(S,T,1.4+2.4*b);vl.data.energy=120*b;dz(1.66);C.tick(1.1,0,.1,Z+1.6,1);D2.tick(.8,0,.05,Z+5,1);leap(n,B,Z,1,T);n['head'].rotation_euler[0]+=.06*ss(.7,1.2,t);n['head'].rotation_euler[2]+=.10*ss(.7,1.2,t);mlook(n,eye=lerp(1.15,1.32,ss(.7,1.0,t)),brow=lerp(.6,-.15,ss(.8,1.2,t)),browY=lerp(.2,.8,ss(.8,1.2,t)),smile=-.15+.35*ss(1.8,2.2,t),lx=-.5*ss(.7,1.0,t),mouth=.44*ss(1.36,1.50,t)*(1-ss(1.72,1.98,t)) if t>.5 else .55*(1-ss(.1,.5,t)),nob=1);n['tag'].show(0,1.05*ss(.5,.8,t))
        use(m,0,0,0,PI-.2);pose(m,torso=(.02,0,0),head=(-.05,0,.06));fst(m,1.62,Z+6.5,PI-.15);arms(m,T);mlook(m,eye=1.2,brow=-.7,browY=1.0,smile=-.5,wet=1);m['tag'].show(0,1.1)
        a=ss(0,1.25,t);an=lerp(-.50,-.14,a)+.05*u;R_=lerp(5.4,4.5,a)-.35*ss(1.2,3.0,t);tx,tz=0,Z+1.15;LK((tx+R_*math.sin(an),lerp(2.75,2.45,a),tz-R_*math.cos(an)),(tx-.02,lerp(1.25,1.22,a),tz),lerp(36,37,a),-.05+.05*a,focus=(0,1.35,Z+1.1),f=3.0)
    return f
# 13 ---- the first step
def firststep(Z):
    """the missing step, whole again: stone with light in its edges"""
    G=empty();pos(G,0,0,Z);m=pbr('tst','medieval_blocks_03',2.6,world=1);g=_rm('fst1',0xffd27a,.4,emit=6);tb(8.9,.42,1.46,m,0,.21,-.02,.03,G);tb(8.96,.05,.05,g,0,.415,.715,.01,G);[tb(.05,.42,.05,g,s*4.45,.21,.715,.01,G) for s in(-1,1)];[tb(.035,.34,.02,g,x,.20,.72,.004,G) for x in(-2.6,-.9,1.1,2.9)];return G,g.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
@shot(3.6)
def deliver():
    S=stairs2();Z=S['Z'];n=ren();m=mil2();B=pbox();yonder(Z);a=alden();Cc=cup2();F1,fe_=firststep(Z);KA=KEY(620,(-3.8,4.8,Z-3.4),(0,1.0,Z+2.0));KB=KEY(0,(-4.6,5.4,Z+8.5),(0,2.0,Z-1));gd=LAY(rl((0,1.4,Z+1.0),(0,.3,Z),0,(1,.80,.42),2.6));dz=dissolver(m);bpy.context.scene.cycles.transparent_max_bounces=40;Q=blocky.Cubes(140,2.4,3.4,(0xffd060,0xfff2c0,0xe0b0ff),5,.07,9);Q2=blocky.Cubes(120,3.6,1.8,(0xffd060,0xb070ff,0xfff2c0),8,.09,4)
    def f(t,u):
        T1=.24;hit_=t>=T1;up=ss(T1,T1+.34,t);gone=ss(3.15,3.55,t);beds(S,t,1.4*(1-up)+gone);v0=t<1.9;KA.data.energy=620 if v0 else 0;KB.data.energy=0 if v0 else 900
        F1.scale=(1,1,1);hide(F1,not (T1<t<3.49));F1.location.z=lerp(-.42,0,up)+.05*math.sin(PI*clamp((t-T1-.2)/.35))*(t>T1+.2);pu=math.exp(-max(0,t-T1)*2.2);fe_.default_value=3.2+12*pu+2.0*sin(t*9)*.5;gd.data.energy=(130+420*pu)*up*(1-gone)
        by=lerp(.55,.42+.39,ss(T1-.02,T1+.34,t)) if hit_ else lerp(.55,.30,(t/T1)**2);hide(B,t>.74);B.parent=None;s_=1-ss(.44,.72,t);pos(B,0,by+.35*ss(.44,.72,t),Z+.10);rot(B,0,2.4*ss(.44,.72,t),.03);B.scale=(max(.02,s_),)*3
        Q.tick(max(0,t-T1)*1.3,0,.25 if hit_ else -60,Z+.1,1.2);Q2.tick(max(0,t-3.13)*1.5,0,.25 if t>3.13 else -60,Z,1.0)
        q=ss(T1-.1,T1+.35,t);prone(n,-.02,lerp(.86,.40,q),Z+3.72,PI,t,p=lerp(1.36,1.46,q));n['head'].rotation_euler[0]+=.10*bump(T1+.1,T1+.5,t);[hand(n,sd,lambda w=w:V((-w*.78,-(Z+1.0),lerp(.55,.24,q))),(1,.2,.5)) for sd,w in(('L',1),('R',-1))];mlook(n,eye=lerp(1.25,.95,ss(.5,.9,t)),brow=lerp(.4,-.2,ss(.4,.8,t)),browY=.6,smile=lerp(-.2,1.05,ss(.45,.85,t)),mouth=mv(24,t,.62) if t>.45 else .4,nob=1);n['tag'].show(0,1 if v0 else 0)
        k=ss(.55,1.35,t);dz(lerp(1.62,-1.2,k));use(m,0,0,0,PI-.2);pose(m,torso=(.02,0,0),head=(-.05+.2*k,0,.06));fst(m,1.62,Z+6.5,PI-.15);arms(m,t);mlook(m,eye=1.2,browY=1.0,smile=-.2+.5*k);m['tag'].show(0,(1.1+.5*bump(1.0,1.4,t)) if v0 else 0)
        zc=Z-9.9;yc=.21+.40*8+.20;hp=0;use(a,0,0,0,0);pose(a,torso=(-.08,0,0),head=(.16,0,0));fst(a,.15,zc,0,y=yc);hand(a,'L',T_(a,.60,.40,.60),(1,-.7,-.2));hand(a,'R',T_(a,-.5,.2,.3),(1,-.7,-.2));mlook(a,eye=1.4,brow=-.8,browY=1.2,smile=-.4);a['tag'].show(0,1.5 if not v0 else 0);[hide(o,v0) for o in ()]
        if v0:LK((.95-t*.25,2.75,Z-4.1-t*.15),(.04,.92,Z+1.35),38,-.04+.04*t,focus=(0,1.2,Z+1.0),f=3.4)
        else:w=(t-1.9)/1.9;LK((-.35+w*.25,2.55+w*.35,Z+11.6-w*1.4),(.04,2.95,Z-3.0),40,.02-.02*w,focus=(0,1.6,Z-1.0),f=6.0)
    LATE.append(lambda t:lie(Cc,Matrix.Translation(a['armLH'].matrix_world.translation+V((.0,-.06,-.02)))@Matrix.Scale(.92,4)));return f
# 14 ---- two, and staying two
@shot(2.6)
def saved():
    S=stairs2();Z=S['Z'];n=ren();m=mil();z0=Z+3.2;yonder(Z);KEY(660,(-3.6,4.8,Z-3.4),(0,1.6,z0));LAY(rl((3.4,4.6,Z+9),(0,1.8,z0),480,(1,.72,.42),1.4));PT=blocky.Cubes(70,3.2,5,(0xf7a8c4,0xfbd6e2,0xffe08a),4,.055,2)
    def f(t,u):
        beds(S,t);PT.tick(t,0,0,z0,1);a=ss(0,.62,t);b=ss(1.30,1.42,t)*(1-ss(1.55,1.75,t));lf=ss(1.5,1.75,t);n['tag'].show(0,1);m['tag'].show(0,1.0+.45*bump(.35,.85,t))
        sitg(n,-.72,z0+.20,PI-.18,t,back=.22);n['torso'].rotation_euler[0]+=.26*b+.04*sin(t*19)*lf;n['head'].rotation_euler[2]+=.12*lf;mlook(n,eye=lerp(1.0,.35,lf*(sin(t*3)>-.3)),browY=.6,brow=-.2,smile=lerp(.5,1.2,lf),mouth=.18*(1-lf)*abs(sin(t*6))+lf*(.42+.14*sin(t*17)),lx=-.3)
        d=2.1*a;use(m,0,0,0,PI);pose(m,torso=(.10+.20*b,-.20*b,0),head=(.12,.15+.15*b,.06*sin(t*4)))
        if t<.62:walk(m,.98,z0+2.4,PI,d,L=.62,arms=.6)
        else:
            q=ss(.62,.98,t);settle(m,q,lambda:walk(m,.98,z0+2.4,PI,2.1,L=.62,arms=0),lambda:fst(m,.98,z0+.18,PI-.05+.30,lead=.10));hand(m,'L',T_(m,.56,.14,.24),(.8,-1,-.2));up=ss(.95,1.22,t);hand(m,'R',lambda:T_(m,-.5,.2,.3)().lerp(T_(m,-.55,1.35,.30)(),up).lerp(n['torso'].matrix_world@V((-.48,-.02,1.10)),b).lerp(T_(m,-.40,.62,.62)(),lf),(1,-.5,-.2))
        mlook(m,eye=1.05 if t<1.8 else .55,brow=lerp(-.4,.35,ss(.9,1.1,t))*(1-lf),browY=.5,smile=lerp(-.1,1.15,lf),lx=.45,ly=.5,mouth=lf*(.36+.14*sin(t*15+1)))
        LK((.45-u*.4,2.0,Z-3.4-u*.3),(.08,1.72,z0),42,-.02+.03*u,focus=(0,1.7,z0),f=3.2)
    return f
S2.KEYS.update(burst=1.0,slam=1.5,eyes=1.2,guard=1.6,blind=1.0,tick=1.5,bounce=1.5,fly=1.7,flip=2.2,fade2=1.1,lift=1.2,gui1=1.2,solve=2.6,skid=1.2,fadem=1.6,dive=1.3,one=1.5,deliver=.8,saved=1.4)
for k_,v_ in edl5.DUR.items():DURS[k_]=v_
if __name__=='__main__':S2.main()
