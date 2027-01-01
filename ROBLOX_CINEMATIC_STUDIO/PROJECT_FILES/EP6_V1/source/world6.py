"""EP.6 sets: the mountain of things nobody came for, the name eaters, the wolf, the slope, the gap, the blind alley, the screen."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep05')
from world5 import *
from world4 import Jelly
from world5 import _rm
import math,bmesh
NMS=('ตาล','ขวัญ','ฟ้า','ใบบัว','ปอ','แก้ว','น้ำ','ไผ่','มะลิ','จันทร์','บัว','ส้ม')
def ptx6(n,w,h,f,emit=0,rough=.8):return ptex('e6_'+n,w,h,f,emit,rough)
def tagpic(name,k=0):
    def d(dr):dr.rectangle([0,0,420,230],fill='#eadcb8');dr.rectangle([8,8,412,222],outline='#8a5a2a',width=7);dr.ellipse([22,98,52,128],fill='#5a3a1a');ltext(dr,232,110,name,140,'#4a2410',300)
    return ptx6('tg%d'%(sum(ord(c)*(i+3) for i,c in enumerate(name))%99991),420,230,d,emit=.16)
def ntag(name,p=None,w=.62,string=1):
    """a paper name tag on a string. origin where the string is tied, the paper hangs down"""
    G=empty(p);tb(w+.03,w*.56+.03,.016,_rm('tgb6',0xc8b080,.9),0,-.26-w*.1,-.012,.006,G);film.card(w,w*.548,tagpic(name),0,-.26-w*.1,.002,G)
    if string:ttube([(0,0,0),(-.02,-.10,.02),(-w*.36,-.26-w*.1,.012)],1,_rm('str2',0x6a4420,.8),G,.011)
    return G
def baked(G,name='bk',deep=1):
    """many small parts become one mesh, so a hundred copies cost nothing"""
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();inv=G.matrix_world.inverted();bm=bmesh.new();bm.loops.layers.uv.new('UVMap');ms=[];L=[]
    def walk(o):
        for c in o.children:
            if c.type in('MESH','CURVE','FONT'):L.append(c)
            if deep:walk(c)
    walk(G)
    for c in L:
        me=bpy.data.meshes.new_from_object(c.evaluated_get(dg));me.transform(inv@c.matrix_world)
        if not me.uv_layers:me.uv_layers.new(name='UVMap')
        else:me.uv_layers[0].name='UVMap'
        mp=[]
        for m in(list(me.materials) or [None]):
            if m not in ms:ms.append(m)
            mp.append(ms.index(m))
        for q in me.polygons:q.material_index=mp[min(q.material_index,len(mp)-1)]
        bm.from_mesh(me);bpy.data.meshes.remove(me)
    d=bpy.data.meshes.new(name);bm.to_mesh(d);bm.free();[d.materials.append(m) for m in ms]
    for c in L:bpy.data.objects.remove(c)
    return d
def inst(d,x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1,p=None):
    o=bpy.data.objects.new('in',d);bpy.context.scene.collection.objects.link(o)
    if p is not None:o.parent=p
    pos(o,x,y,z);rot(o,rx,ry,rz);o.scale=(s,)*3;return o
def bear(G,m,m2=None):
    tball(.34,0,.35,0,m,G,(1,1.05,.92));tball(.28,0,.84,.02,m,G);[tball(.11,q*.21,1.06,0,m,G) for q in(-1,1)];[tball(.12,q*.37,.44,.08,m,G,(1.25,.8,.8)) for q in(-1,1)];[tball(.14,q*.20,.10,.22,m,G,(.85,.8,1.3)) for q in(-1,1)];b=_rm('bte',0x181018,.3);[tball(.040,q*.10,.89,.26,b,G) for q in(-1,1)];tball(.10,0,.78,.24,m2 or _rm('bsn',0xf0d8b0,.8),G,(1.1,.8,.7));tball(.035,0,.81,.34,b,G)
def brolly(c=0xd8483a,op=0,p=None):
    """umbrella. op 0 rolled, 1 open. origin at the middle of the stick, top is +y"""
    G=empty(p);w=pbr('brw','weathered_brown_planks',.5,0x8a5a34,val=1.2);prism(8,.028,.028,-.95,1.05,w,0,0,G,0);ttube([(0,-.95,0),(.02,-1.08,0),(.12,-1.12,0),(.20,-1.02,0)],1,w,G,.030);m=_rm('brc%x'%c,c,.6,emit=.10);m2=_rm('brc2%x'%c,tuple_mix(c,0xffffff,.55),.6,emit=.10);tball(.05,0,1.10,0,GD(),G)
    if op:
        n=8
        for i in range(n):
            a,b=i*2*PI/n,(i+1)*2*PI/n;P=[(r*math.cos(q),y,r*math.sin(q)) for r,y in((.03,1.06),(.72,.90),(1.25,.56),(1.48,.26)) for q in(a,b)];vs=P;fs=[(0,1,3,2),(2,3,5,4),(4,5,7,6)];o=msh(vs,fs,m if i%2 else m2,G,0);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03
            ttube([(0,.30,0),(.72*math.cos(a),.86,.72*math.sin(a)),(1.46*math.cos(a),.26,1.46*math.sin(a))],1,_rm('brr',0xc8ccd8,.4,metal=.6),G,.012)
    else:prism(8,.13,.05,-.35,.95,m,0,0,G,.01);prism(8,.14,.14,-.10,-.02,m2,0,0,G,.01)
    return G
def protos():
    """everything in the mountain, each with its paper name"""
    M={k:pbr('hp6'+k,t,.8,c,nor=1.4,val=1.15) for k,t,c in(('red','rough_linen',0xb85a4a),('lea','fabric_leather_02',0x9a6238),('blu','rough_linen',0x4a74b0),('wod','weathered_brown_planks',0xb88e5c),('bea','polar_fleece',0xd0a070),('grn','rough_linen',0x58946c),('yel','rough_linen',0xd8ae58),('crm','polar_fleece',0xf0e0c8),('pnk','polar_fleece',0xe8a0b0))};g=GD();dk=_rm('pks',0x4a3020,.7);wh=_rm('tgp',0xe8dcc0,.8,emit=.05);L=[];k=[0]
    def add(f,tx=.1,ty=.78,tz=.30,tg=1):
        G=empty();f(G)
        if tg:T=ntag(NMS[k[0]%len(NMS)],G);pos(T,tx,ty,tz);rot(T,-.12,.25*(-1)**k[0],.18*(-1)**k[0]);k[0]+=1
        d=baked(G,'pr%d'%len(L));bpy.data.objects.remove(G);L.append(d)
    def case(G,m,w=1.4,h=.95,d=.46):tb(w,h,d,m,0,h/2,0,.08,G);[tb(.09,h+.02,d+.03,dk,q*w*.29,h/2,0,.01,G) for q in(-1,1)];[tb(.14,.14,d+.05,g,q*(w/2-.07),y,0,.02,G) for q in(-1,1) for y in(.07,h-.07)];tb(.40,.07,.07,dk,0,h+.10,0,.02,G);[tb(.06,.12,.07,dk,q*.18,h+.05,0,.01,G) for q in(-1,1)];tb(.14,.12,.05,g,0,h*.62,d/2+.02,.01,G)
    def bag(G,m,m2):tb(.86,1.0,.42,m,0,.52,0,.13,G);tb(.62,.44,.16,m2,0,.34,.25,.06,G);tb(.90,.34,.46,m2,0,.86,.0,.10,G);[tb(.08,.40,.03,dk,q*.20,.74,.245,.01,G) for q in(-1,1)];[tb(.10,.08,.04,g,q*.20,.56,.26,.01,G) for q in(-1,1)];ttube([(-.12,1.0,0),(0,1.14,0),(.12,1.0,0)],1,dk,G,.03)
    def shoes(G,c,n=2):
        m=_rm('sho6%x'%c,c,.5)
        for q in((-1,1) if n==2 else (0,)):tb(.25,.15,.64,m,q*.20,.11,0,.06,G);tb(.25,.22,.30,m,q*.20,.22,-.17,.06,G);tb(.27,.05,.68,wh,q*.20,.03,0,.02,G);[tb(.14,.02,.04,wh,q*.20,.195,.02+.08*i,.005,G) for i in(0,1,2)]
    def box6(G,m,tp=0xe0d0a8):tb(1.0,.76,.80,m,0,.38,0,.03,G);tb(.13,.78,.82,_rm('tape6%x'%tp,tp,.6),0,.38,0,.005,G)
    def crate6(G):w=M['wod'];tb(.94,.80,.80,w,0,.42,0,.02,G);[tb(1.04,.12,.90,w,0,y,0,.02,G) for y in(.10,.74)];[tb(.12,.86,.90,w,q*.46,.42,0,.02,G) for q in(-1,1)]
    def books(G):
        for i,c in enumerate((0xb04a3a,0x3a6ab0,0x4a8a5a,0xd0a040)):o=empty(G);rot(o,0,.25*(-1)**i,0);tb(.82,.17,1.02,_rm('bk6%x'%c,c,.6),0,.09+.185*i,0,.02,o);tb(.78,.12,.98,wh,.035,.09+.185*i,0,.005,o)
    def hat6(G):m=pbr('straw','hay_thatch' if 0 else 'rough_linen',.3,0xe0c070,nor=2);prism(16,.62,.60,0,.05,m,0,0,G,.01);prism(14,.34,.28,.04,.34,m,0,0,G,.05);prism(14,.35,.34,.06,.14,_rm('hatb',0xc04a4a,.7),0,0,G,0)
    def ball6(G):tball(.42,0,.42,0,_rm('bl6',0xe8584a,.35),G);tball(.425,0,.42,0,_rm('bl6w',0xf4ecd8,.35),G,(1,.28,1))
    def chair6(G):w=M['wod'];tb(.90,.10,.86,w,0,.72,0,.02,G);[tb(.11,.72,.11,w,qx*.38,.36,qz*.36,.01,G) for qx in(-1,1) for qz in(-1,1)];[tb(.11,.95,.11,w,qx*.38,1.20,-.36,.01,G) for qx in(-1,1)];[tb(.74,.13,.07,w,0,y,-.36,.01,G) for y in(1.15,1.5)]
    def rabbit(G):bear(G,M['pnk'],_rm('bsn',0xf0d8b0,.8));[tball(.085,q*.11,1.30,0,M['pnk'],G,(1,2.9,.7)) for q in(-1,1)]
    def drum(G):prism(16,.50,.50,0,.60,_rm('dr6',0x3a7ac0,.5),0,0,G,.02);[prism(16,.53,.53,y,y+.08,g,0,0,G,.01) for y in(0,.54)];prism(16,.48,.48,.60,.63,wh,0,0,G,0)
    add(lambda G:case(G,M['lea']));add(lambda G:case(G,M['red'],1.05,.75,.38));add(lambda G:bag(G,M['blu'],M['blu']));add(lambda G:bag(G,M['grn'],M['yel']));add(lambda G:bear(G,M['bea']),.20,.55,.33);add(lambda G:bear(G,M['crm']),-.20,.55,.33);add(rabbit,.18,.55,.33);add(lambda G:box6(G,M['wod']),.15,.66,.43)
    add(crate6,.2,.80,.48);add(lambda G:shoes(G,0xd85a4a),.20,.34,.30);add(lambda G:shoes(G,0x4a8ad8),-.20,.34,.30);add(books,.2,.72,.56);add(hat6,.2,.18,.52);add(ball6,0,0,0,0);add(chair6,.2,.70,.48);add(drum,.1,.56,.54);add(lambda G:case(G,M['grn'],1.2,.85,.42));add(lambda G:(lambda b:(pos(b,0,.16,0),rot(b,0,0,PI/2)))(brolly(0x3a8ad0,0,G)),0,.30,.14)
    return L
def pile(L,P,seed=3,k=(.85,1.25),tilt=.45,keep=None):
    """P: list of (x,y,z). random things at those points"""
    R=random.Random(seed);B=[]
    for i,(x,y,z) in enumerate(P):
        o=inst(L[(i*7+R.randrange(3))%len(L)],x,y,z,R.uniform(-tilt,tilt),R.uniform(-.9,.9) if R.random()<.7 else R.uniform(0,6),R.uniform(-tilt,tilt),R.uniform(*k));B.append(o)
    return B
def cone_pts(cx,cz,r0,r1,y0,y1,n,seed,front=1):
    """points on the side of a hill"""
    R=random.Random(seed);P=[]
    for i in range(n):
        u=R.random()**.8;r=lerp(r0,r1,u);a=R.uniform(-.15,PI+.15) if front else R.uniform(0,2*PI);P.append((cx+r*math.cos(a),lerp(y0,y1,u)-.25,cz+r*math.sin(a)))
    return P
def sky6(dx=0,z=-26,e=1.0,far=1,dy=0):
    """violet night air with one soft shaft of light from the mouth of the abyss"""
    def d(dr):
        for y in range(512):
            yw=17.4+65-130*y/511;k=max(0,1-abs(yw+.8)/46)**2;c=tuple(int(a+(b-a)*max(0,k)) for a,b in zip((34,30,78),(124,112,200)));dr.line([0,y,512,y],fill=c)
    film.card(190,130,ptx6('sky',512,512,d,emit=e,rough=1),dx,17.4+dy,z)
    if far:ry=rayc(dx-1.5,z+9,9,34,.10,'ray6',0xc8d4ff,.22);ry2=rayc(dx+3.5,z+10,4,34,-.06,'ray6b',0xd8c8ff,.16)
def light6(k=1.0,key=560,px=-3.0,tz=0,ty=1.6,warm=1,fill=150):
    """cool moon from above left, violet rim, a little warm from his lantern"""
    a=KEY(key*k,(px,5.6,tz+9.5),(0,ty,tz));b=LAY(rl((3.6,5.2,tz-4.6),(0,ty,tz),560*k,(.60,.52,1),1.8));c=LAY(rl((2.6,2.8,tz+7),(0,ty,tz),fill*k,(.84,.88,1),1.8));return a,b,c
def top6(seed=4,n=110,hills=1,amb=.46,clear=1.55,slope=.10,fw=1.30):
    """the top of the mountain. he stands at the origin on soft things"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.56,.60,1.0),cam=.01);sky6();L=protos();R=random.Random(seed);mn=pbr('hpb6','rough_linen',1.3,0x8a80b8,world=1,val=1.15);prism(20,15,7.5,-3.4,-.16,mn,0,-.5,None,.3);P=[]
    while len(P)<n:
        a=R.uniform(0,2*PI);d=10.0*R.random()**.62;x,z=d*math.cos(a),d*.9*math.sin(a)
        if d<clear or(z>0 and abs(x)<fw*(1+.05*z)):continue
        P.append((x,-.10-slope*max(0,d-3)-.12*R.random(),z))
    S=dict(L=L,B=pile(L,P,seed));c=[]
    for a in range(9):x,z=clear*1.0*math.cos(a*.7+.3),clear*.9*math.sin(a*.7+.3)-.2;(z<.4 or abs(x)>fw) and c.append((x,-.30,z))
    S['B']+=pile(L,c,seed+5,(.7,.9),.25)
    if hills:
        hl=pbr('hpk6','rough_linen',1.6,0x6a62a8,val=1.0,world=1)
        for j,(cx,cz,r0,r1,y1,m_) in enumerate(((.8,-16,12,2.0,6.2,120),(-9,-13,7,1.2,3.6,56),(9.5,-13.5,7,1.2,4.0,56))):
            prism(18,r0,r1,-3,y1,hl,cx,cz,None,.3);pile(L,cone_pts(cx,cz,r0,r1,-3,y1,m_,seed+j),seed+9+j,(1.0,1.7),.4)
        rk=lift(pbr('hpr6','rock_wall_10',2.6,0x7a72b0,val=1.1,world=1,mix=.40),0x5a50a8,.14);[tb(R.uniform(4,6),R.uniform(13,20),4,rk,s*(12.5+R.uniform(0,3)+1.2*i),2,-9-5*i,.5,None,0,-s*.5,0,taper=(.8,.8)) for s in(-1,1) for i in range(3)];[crystals(s*(8.4+.6*i),-.6,-7.5-3*i,1.5+.3*i,(i+(s>0))%2,i*3+(s>0),-s*.4) for s in(-1,1) for i in range(2)]
    S['dust']=D_=blocky.Cubes(70,6.5,8,(0xc8c0ff,0xa8d8ff,0xffe2b0),seed,.045,2.5);S['tick']=lambda t,k=1:D_.tick(t*.8,0,-.5,1,k);return S
# ---------------------------------------------------------------- the name eaters
RED=0xff2e1c
class Imp(Jelly):
    """a block of shadow with ears, two red eyes, a very wide mouth and a tongue for names"""
    def __init__(s,c=0x4a3f8e,ears=.46):
        Jelly.N+=1;s.n=Jelly.N;nm='%d'%s.n;G=s.G=empty();B=s.B=empty(G);m=s.m=lift(pbr('imp6','polar_fleece',.7,c,nor=1.5,val=1.0),0x3a2f88,.16);m2=_rm('imp6b',0x8a78d8,.75,emit=.10);dk=_rm('imp6d',0x1c1440,.6);cl=_rm('imp6c',0xe8e0ff,.4,emit=.35);s.A=[];s.Lg=[];s.Er=[];s.T=[]
        tb(.66,.54,.50,m,0,.44,0,.14,B);tb(.42,.36,.05,m2,0,.42,.245,.05,B);H=s.H=empty(B);pos(H,0,.66,.03);tb(.94,.70,.70,m,0,.32,0,.16,H);tb(.80,.24,.10,m2,0,.13,.325,.06,H);[prism(4,.10-.02*i,.01,.64,.90-.05*i,m,(i-1)*.17,-.05,H,.01) for i in range(3)]
        for q in(-1,1):A=empty(H);pos(A,q*.36,.60,-.02);prism(4,.17,.03,0,ears,m,0,0,A,.02);prism(4,.10,.02,.02,ears*.72,m2,0,.06,A,.01);s.Er.append((A,q))
        rd=_rm('impe',RED,.3,emit=5.0);s.eye=[]
        for q in(-1,1):E_=empty(H);pos(E_,q*.22,.40,.352);tb(.25,.20,.05,dk,0,0,-.004,.05,E_);e=empty(E_);tb(.19,.14,.05,rd,0,0,.016,.035,e);p=empty(E_);tb(.045,.115,.05,dk,0,0,.028,.01,p);tb(.03,.03,.05,_rm('jew',0xffffff,.2,emit=1.2),-.045,.032,.034,.005,p);s.eye.append((e,p,q))
        s.br=[(lambda o:(pos(o,q*.22,.535,.36),o)[1])(empty(H)) for q in(-1,1)];[tb(.26,.055,.06,dk,0,0,0,.015,b) for b in s.br]
        M=s.M=empty(H);pos(M,0,.15,.372);tb(.58,.22,.03,dk,0,0,0,.06,M);tb(.50,.15,.03,_rm('imm',0xa82a5a,.5,emit=.25),0,-.015,.006,.05,M);[prism(4,.045,.004,-.10,.0,cl,x,.016,M,0) for x in(-.20,-.07,.07,.20)];[prism(4,.004,.04,-.10,-.02,cl,x,.016,M,0) for x in()]
        for q in(-1,1):A=empty(B);pos(A,q*.37,.62,.04);tb(.17,.34,.18,m,0,-.15,0,.06,A);tb(.21,.14,.22,m,0,-.36,.02,.05,A);[prism(4,.03,.004,-.50,-.42,cl,x,.06,A,0) for x in(-.06,0,.06)];s.A.append((A,q))
        for q in(-1,1):A=empty(G);pos(A,q*.18,.26,0);tb(.21,.20,.24,m,0,-.08,0,.05,A);tb(.26,.11,.36,m,0,-.20,.06,.04,A);s.Lg.append((A,q))
        p=B
        for i in range(3):A=empty(p);pos(A,0,.28 if i==0 else 0,-.24 if i==0 else -.20);tb(.15-.03*i,.15-.03*i,.24,m if i<2 else m2,0,0,-.10,.04,A);s.T.append(A);p=A
        tg=s.tg=_rm('jtg',0xff5a86,.16,emit=.22);tg.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;s.seg=[tball(.5,0,0,0,tg) for _ in range(18)];s.tongue(None);s.after();s._tk=None
    def set(s,x,y,z,yaw=0,sc=1,sq=1,lean=0,roll=0,hd=(0,0,0),open=.3,eye=1,lx=0,ly=0,brow=.3,arm=(0,0),az=(.25,.25),leg=(0,0),ear=0,tail=0,t=0):
        w=1/math.sqrt(max(.2,sq));pos(s.G,x,y,z);rot(s.G,0,yaw,0);s.G.scale=(sc,)*3;s.B.scale=(w,w,sq);rot(s.B,lean,0,roll);rot(s.H,*hd)
        for e,p,q in s.eye:e.scale=(1,1,max(.04,eye));p.scale=(1,1,max(.04,min(1,eye)));pos(p,lx*.045,ly*.03,0)
        for b,q in zip(s.br,(-1,1)):pos(b,q*.22,.535+.05*(eye-1),.36);rot(b,0,0,-q*brow)
        s.M.scale=(1,1,max(.14,open*1.9))
        for (A,q),a,b in zip(s.A,arm,az):rot(A,-a,0,q*b,'XYZ')
        for (A,q),a in zip(s.Lg,leg):rot(A,-a,0,0)
        for A,q in s.Er:rot(A,-.1+.1*sin(t*5+q),0,-q*(.26+ear))
        for i,A in enumerate(s.T):rot(A,.30-.1*i,(.22+tail)*sin(t*6-i*.8),0)
class Horde:
    """cheap copies of the name eaters: body, arms and legs still move"""
    def __init__(s,n,seed=5):
        i=Imp();i.set(0,0,0,open=.8,brow=.5,eye=1.1);[bpy.data.objects.remove(o) for o in i.seg];LATE.pop();arm=[baked(a[0],'hA') for a in i.A];leg=[baked(a[0],'hL') for a in i.Lg];pos(i.G,0,0,0);b=baked(i.G,'hB');R=random.Random(seed);s.L=[]
        for k in range(n):
            G=empty();o=inst(b,p=G);A=[inst(d,q*.37,.62,.04,p=G) for d,q in zip(arm,(-1,1))];L=[inst(d,q*.18,.26,0,p=G) for d,q in zip(leg,(-1,1))];s.L.append(dict(G=G,A=A,L=L,b=o,ph=R.uniform(0,6.28),sc=R.uniform(.82,1.25),v=R.uniform(.9,1.1)))
    def set(s,k,x,y,z,yaw=0,t=0,run=1,sc=None,tilt=0,roll=0,up=0):
        h=s.L[k];p=t*13*h['v']+h['ph'];hp=abs(sin(p))*.26*run;c=(sc or 1)*h['sc'];pos(h['G'],x,y+hp*c,z);rot(h['G'],.16*run+.10*sin(2*p)*run+tilt,yaw,.10*sin(p)*run+roll);h['G'].scale=(c,c,c*(1+.10*sin(2*p)*run))
        for o,q in zip(h['A'],(-1,1)):rot(o,-(.9*run+.7*sin(p+q)*run+2.2*up),0,q*(.3+.4*up),'XYZ')
        for o,q in zip(h['L'],(-1,1)):rot(o,-.95*q*sin(p)*run,0,0)
    def off(s,k):pos(s.L[k]['G'],0,-80,0)
# ---------------------------------------------------------------- the wolf
class Wolf:
    """a shadow wolf as tall as a house. unit: shoulder 3.3 high. faces +z"""
    def __init__(s,c=0x3a3178):
        G=s.G=empty();B=s.B=empty(G);m=lift(pbr('wf6','polar_fleece',1.0,c,nor=1.8,val=1.0),0x342a84,.15);m2=lift(pbr('wf6b','polar_fleece',.8,0x8f80e0,nor=1.8,val=1.1),0x6a5ad0,.12);dk=_rm('wf6d',0x181038,.5);cl=_rm('wf6c',0xece4ff,.35,emit=.45);rd=_rm('impe',RED,.3,emit=5.0);R=random.Random(3);H0=3.25;s.H0=H0
        tb(2.1,1.9,2.0,m,0,.15,1.0,.34,B);tb(1.6,1.5,1.9,m,0,.10,-.7,.28,B);tb(1.85,1.7,1.4,m,0,.02,-1.9,.30,B)
        for j,(z,w) in enumerate(((1.95,2.25),(1.55,2.45),(1.1,2.3))):
            for i in range(9):a=-.35+i*(PI+.7)/8;tb(.62,.95,.30,m2 if (i+j)%3 else m,w*.50*math.cos(a),.25+w*.46*math.sin(a),z,.10,B,-.30,0,-(a-PI/2)*-1*-1)
        [prism(4,.30,.03,0,.75-.05*i,m2 if i%2 else m,0,0,(lambda e:(pos(e,0,1.02-.03*i,.7-.62*i),rot(e,-.55,0,0),e)[2])(empty(B)),.03) for i in range(6)]
        N=s.N=empty(B);pos(N,0,.75,1.75);tb(1.35,1.25,1.5,m,0,.35,.35,.26,N,-.45);H=s.H=empty(N);pos(H,0,1.05,1.05);tb(1.75,1.35,1.45,m,0,.12,.10,.28,H);tb(1.05,.66,1.30,m,0,-.12,1.25,.18,H);tb(.80,.30,1.05,m2,0,.20,1.15,.10,H);tb(.46,.30,.24,dk,0,.13,1.93,.08,H)
        [tb(.34,.95,.95,m2,q*.90,-.18,-.10,.10,H,0,-q*.25,q*.25) for q in(-1,1)];[tb(.30,.60,.60,m2,q*.98,-.50,-.30,.08,H,0,-q*.3,q*.4) for q in(-1,1)]
        s.Er=[];s.eye=[]
        for q in(-1,1):A=empty(H);pos(A,q*.60,.72,-.15);prism(4,.40,.05,0,1.05,m,0,0,A,.05);prism(4,.24,.03,.05,.78,m2,0,.14,A,.03);s.Er.append((A,q))
        for q in(-1,1):E_=empty(H);pos(E_,q*.50,.30,.84);rot(E_,0,0,-q*.30);tb(.44,.28,.08,dk,0,0,0,.05,E_);e=empty(E_);tb(.36,.19,.08,rd,0,0,.02,.04,e);p=empty(E_);tb(.07,.17,.08,dk,0,0,.04,.01,p);s.eye.append((e,p,q))
        s.br=[empty(H) for _ in(0,1)];[(tb(.56,.14,.20,m,0,0,0,.05,b),pos(b,q*.50,.50,.86)) for b,q in zip(s.br,(-1,1))]
        mm=_rm('wfm',0xb02a58,.5,emit=.35);tb(.86,.08,1.15,mm,0,-.44,1.20,.03,H);[prism(4,.085,.008,-.80 if i==0 else -.66,-.44,cl,q*.40,1.72-.26*i,H,0) for q in(-1,1) for i in range(4)];[prism(4,.06,.006,-.62,-.44,cl,x,1.84,H,0) for x in(-.18,0,.18)]
        J=s.J=empty(H);pos(J,0,-.46,.45);tb(.92,.26,1.36,m,0,-.16,.70,.10,J);tb(.72,.06,1.10,mm,0,-.02,.66,.02,J);tb(.44,.10,1.05,_rm('jtg',0xff5a86,.16,emit=.22),0,.06,.66,.05,J);[prism(4,.008,.075,.0,.26,cl,q*.38,1.22-.28*i,J,0) for q in(-1,1) for i in range(4)];[tb(.24,.50,.30,m2,q*.30,-.42,.10-.0,.06,J,.3) for q in(-1,0,1)]
        s.Lg=[]
        for fx,z,b in((-1,1.15,0),(1,1.15,0),(-1,-1.95,1),(1,-1.95,1)):
            U=empty(B);pos(U,fx*.82,-.15,z);tb(.74,1.65,.86+.15*b,m,0,-.66,0,.18,U);K=empty(U);pos(K,0,-1.40,0);tb(.56,1.45,.60,m,0,-.62,0,.14,K);tb(.62,.50,.66,m2,0,-.20,0,.10,K);P=empty(K);pos(P,0,-1.28,0);tb(.90,.44,1.15,m,0,-.18,.20,.14,P);[prism(4,.10,.012,0,.42,cl,0,0,(lambda e:(pos(e,x,-.24,.72),rot(e,PI/2+.45,0,0,'XYZ'),e)[2])(empty(P)),.01) for x in(-.30,-.10,.10,.30)];s.Lg.append((U,K,P))
        s.T=[];p=B
        for i in range(4):A=empty(p);pos(A,0,.45 if i==0 else 0,-2.5 if i==0 else -.78);tb(.62+.14*(i in(1,2)),.62+.14*(i in(1,2)),.95,m if i<3 else m2,0,0,-.38,.18,A);s.T.append(A);p=A
        for P in(B,N,H,J,*[q for l in s.Lg for q in l],*s.T,*[a[0] for a in s.Er]):
            d=baked(P,'wf',0)
            if len(d.vertices):inst(d,p=P)
        s.sm=blocky.Cubes(46,2.4,4.5,(0x6a58c8,0x3a2f88,0x9a88f0),7,.13,.6);s.sm.tick(0,0,-90,0)
    def set(s,x,y,z,yaw=0,sc=1.9,bob=0,pitch=0,roll=0,neck=(0,0),hd=(0,0,0),jaw=0,eye=1,lx=0,ly=0,brow=.2,legs=((0,0,0),)*4,tail=(.3,0),ear=0,t=0,smoke=1,gp=0):
        pos(s.G,x,y,z);rot(s.G,gp,yaw,0,'XYZ');s.G.scale=(sc,)*3;pos(s.B,0,s.H0+bob,0);rot(s.B,pitch,0,roll);rot(s.N,neck[0],neck[1],0);rot(s.H,*hd);rot(s.J,jaw,0,0)
        for e,p,q in s.eye:e.scale=(1,1,max(.04,eye));p.scale=(1,1,max(.04,min(1,eye)));pos(p,lx*.10,ly*.04,0)
        for b,q in zip(s.br,(-1,1)):pos(b,q*.50,.52+.08*(eye-1),.86);rot(b,0,0,-q*(.25+brow))
        for (U,K,P),l in zip(s.Lg,legs):a,b,c=l[:3];rot(U,-a,0,l[3] if len(l)>3 else 0,'XYZ');rot(K,b,0,0);rot(P,-c,0,0)
        for A,q in s.Er:rot(A,.1-ear*.9+.05*sin(t*4+q),0,-q*(.20+.3*ear))
        for i,A in enumerate(s.T):rot(A,tail[0]*(.6 if i else 1),.16*sin(t*3-i*.8)+tail[1],0)
        s.sm.tick(t*1.2,x-math.sin(yaw)*1.5*sc*0,y+s.H0*sc*.9 if smoke else -90,z-1.2*sc,1)
    def gallop(s,x,y,z,yaw,t,sc=1.9,f=2.3,**k):
        """bounding run. f: bounds per second"""
        p=2*PI*f*t;a=sin(p);b=sin(p-.5);c=sin(p+PI*.82);d=sin(p+PI*.82-.45);k.setdefault('neck',(.20-.12*sin(p+.6),0));k.setdefault('hd',(-.10+.12*sin(p+.9),0,0));L=[(.95*q+.15,.55-.55*math.cos(p+w),.2*q) for q,w in((a,0),(b,-.5),(c,PI*.82),(d,PI*.82-.45))];s.set(x,y,z,yaw,sc,bob=.22*abs(sin(p*.5+.4))+.10,pitch=.11*sin(p+PI*.35)+k.pop('pitch',0),legs=L,tail=(-.05+.18*sin(p),0),ear=.7,t=t,**k)
    def prowl(s,x,y,z,yaw,t,sc=1.9,f=.75,**k):
        p=2*PI*f*t;L=[(.42*sin(p+w),max(0,.55*math.cos(p+w)),-.2*sin(p+w)) for w in(0,PI,PI*1.5,PI*.5)];k.setdefault('neck',(.35,0));s.set(x,y,z,yaw,sc,bob=-.15+.05*sin(2*p),pitch=.05,legs=L,t=t,**k)
# ---------------------------------------------------------------- the suitcase that becomes a sledge
class Case:
    """an old travelling trunk on four wheels. origin on the ground, faces +z"""
    def __init__(s):
        G=s.G=empty();le=pbr('cs6','fabric_leather_02',.7,0xa8683a,nor=1.6,val=1.25);dk=_rm('pks',0x4a3020,.7);g=GD();B=s.B=empty(G);pos(B,0,.34,0);tb(1.70,.74,2.35,le,0,.37,0,.12,B);[tb(1.76,.78,.14,dk,0,.37,q*.62,.02,B) for q in(-1,1)];[tb(.26,.26,.26,g,qx*.76,qy*.27+.37,qz*1.08,.05,B) for qx in(-1,1) for qy in(-1,1) for qz in(-1,1)];tb(1.72,.05,2.37,_rm('csl',0x6a3a1c,.6),0,.50,0,.01,B)
        [tb(.22,.16,.06,g,q*.45,.50,1.20,.02,B) for q in(-1,1)];ttube([(-.30,.60,1.18),(-.28,.62,1.42),(.28,.62,1.42),(.30,.60,1.18)],1,dk,B,.05)
        for i,(c,x,y,r) in enumerate(((0xe8b83c,-.50,.24,.2),(0x4ab0c8,.52,.22,-.25),(0xd85a5a,.05,.20,.08))):
            e=empty(B);pos(e,x,y,1.186);rot(e,0,0,r);tb(.34,.24,.012,_rm('stk%x'%c,c,.6,emit=.08),0,0,0,.02,e)
        s.W=[]
        for qx in(-1,1):
            for qz in(-1,1):
                W_=empty(G);pos(W_,qx*.70,.20,qz*.78);o=prism(14,.20,.20,-.09,.09,_rm('whl',0x2a2430,.6),0,0,W_,.02);o.rotation_euler=(0,PI/2,0);o=prism(14,.10,.10,-.11,.11,g,0,0,W_,.01);o.rotation_euler=(0,PI/2,0);[tb(.02+.19,.05,.30,g,0,0,0,.01,W_,a) for a in(0,PI/2)];tb(.10,.22,.10,dk,qx*.02,.16,0,.02,empty(G) if 0 else s.G).location=(qx*.70,-qz*.78,.34);s.W.append(W_)
        s.tg=ntag('ลูกพี่',s.B,.60);pos(s.tg,.60,.62,1.25);rot(s.tg,-.1,-.15,0)
    def roll(s,d,off=-1):
        for i,w in enumerate(s.W):
            if i!=off:rot(w,d/.20,0,0)
def slope(ang=.24,n=64,w=3.4,seed=8,z0=-40,z1=16,wall=1,amb=.46,end=None):
    """a run down the side of the mountain. the road falls toward the camera (+z). y=0 at z=0. returns Y(z)"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.56,.60,1.0),cam=.01);sky6(0,z0-14,1.0,dy=-z0*math.tan(ang)-2);L=protos();R=random.Random(seed);T=math.tan(ang);Y=lambda z:-T*z;zz=end if end is not None else z1;ln=(zz-z0)/math.cos(ang);zc=(zz+z0)/2;mn=pbr('hpb6','rough_linen',1.3,0x8a80b8,world=1,val=1.15);G=empty();pos(G,0,Y(zc),zc);rot(G,ang,0,0,'XYZ');tb(w*2+9,2.0,ln,mn,0,-1.02,0,.2,G);P=[]
    N_=int(ln/2.4)
    for i in range(N_):z=z0+1.2+i*(zz-z0-1)/N_;o=empty();pos(o,R.uniform(-.25,.25),Y(z)+.01,z);rot(o,ang,R.uniform(-.05,.05),0,'XYZ');c=(0xb07078,0x6f86b8,0xc2a070,0x6c9a88,0x967ab4,0xb88a5c)[(i*5+i//6)%6];w_=w*1.70+R.uniform(-.3,.3);rp=pbr('rdc%x'%c,'rough_linen',.8,c,nor=1.8,val=1.25);cr=_rm('rdw',0xe8dcc8,.8);tb(w_,.07,2.30,rp,0,0,0,.03,o);[tb(w_+.01,.075,.10,cr,0,0,q*.86,.01,o) for q in(-1,1)];[tb(.10,.075,1.6,cr,q*w_*.44,0,0,.01,o) for q in(-1,1)];[tb(.07,.05,.16,cr,-w_/2+.15+k*(w_-.3)/13,0,q*1.20,.01,o) for q in(-1,1) for k in range(14)]
    for i in range(n):
        for s_ in(-1,1):z=z0+(i+R.random())*(zz-z0-.6)/n;q=R.random();x=s_*(w+.15+4.6*q*q);P.append((x,Y(z)-.25+max(0,abs(x)-w)*.52*wall,z))
    B=pile(L,P,seed,(.95,1.55),.4)
    for o in B:o.rotation_euler[0]+=ang*.6
    S=dict(L=L,Y=Y,ang=ang,B=B);S['dust']=D_=blocky.Cubes(60,6.0,9,(0xc8c0ff,0xa8d8ff,0xffe2b0),seed,.05,2.5);S['tick']=lambda t,z=0,k=1:D_.tick(t*.9,0,Y(z)-1,z,k);return S
def ride(J,C,x,z,Y,ang,t,yaw=0,lean=0,y=0,sit_=1):
    """trunk on the slope with him on top"""
    pos(C.G,x,Y(z)+y,z);rot(C.G,ang,yaw,lean,'YZX')
# ---------------------------------------------------------------- the blind alley
def alley(seed=6,ln=13,w=3.3,amb=.50,back=1,open_=1):
    """a lane between two cliffs of stacked things. dead wall at z=-4.5, the mouth toward +z"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.60,.62,1.0),cam=.01);L=protos();R=random.Random(seed);mn=pbr('hpb6','rough_linen',1.3,0x8a80b8,world=1,val=1.15);tb(26,1.0,ln+14,pbr('alf','cobblestone_floor_04',2.2,0xa89cc8,world=1,val=1.1,mix=.3,nor=1.6),0,-.5,4,.05);cor=lift(pbr('alw','rock_wall_10',2.4,0x8a80c0,val=1.15,world=1,mix=.40),0x5a50a8,.16)
    for s_ in(-1,1):
        tb(4,34,ln+10,cor,s_*(w+2.9),15,3.5,.4)
        P=[]
        for j in range(11):
            for i in range(9):P.append((s_*(w+.15+.14*j+R.uniform(-.15,.15)),-.05+j*.92+R.uniform(-.1,.1),-4+i*1.5+R.uniform(-.3,.3)))
        for o in pile(L,P,seed+(s_>0),(.95,1.25),.16):o.rotation_euler[2]=-s_*PI/2*-1*-1+R.uniform(-.3,.3)
    bk=[]
    if back:
        n0=set(bpy.data.objects);tb(2*w+6,34,3,cor,0,15,-7.0,.4);P=[(-w+.5+1.05*i+R.uniform(-.15,.15),-.05+j*.95,-5.1-.10*j+R.uniform(-.1,.1)) for j in range(13) for i in range(7)];[setattr(o,'rotation_euler',(R.uniform(-.1,.1),R.uniform(-.12,.12),R.uniform(-.35,.35))) for o in pile(L,P,seed+4,(1.0,1.3),.1)];bk=[o for o in bpy.data.objects if o not in n0]
    if back!=1:sky6(0,-24)
    S=dict(L=L);S['bk']=lambda on:[hide(o,not on) for o in bk];S['dust']=D_=blocky.Cubes(54,4.0,7,(0xc8c0ff,0xa8d8ff,0xffe2b0),seed,.045,2.0);S['tick']=lambda t,k=1:D_.tick(t*.7,0,-.2,1,k);return S
# ---------------------------------------------------------------- the app
class Tueng:
    """the voice of the app: an orange parcel with a face. one unit = .66 wide"""
    def __init__(s,p=None):
        G=s.G=empty(p);B=s.B=empty(G);om=_rm('tu6',0xff6a0c,.35,emit=.55);o2=_rm('tu6b',0xff9a40,.4,emit=.6);wh=_rm('tu6w',0xfff4e0,.35,emit=1.1);dk=_rm('tu6d',0x4a1c08,.35);pk=_rm('tu6p',0xff5a5a,.5,emit=.5)
        tb(.70,.56,.48,om,0,0,0,.08,B);tb(.15,.03,.49,wh,0,.275,0,.01,B);tb(.15,.13,.03,wh,0,.215,.236,.01,B);tb(.15,.57,.03,wh,0,0,-.236,.01,B);s.F=[]
        for q in(-1,1):A=empty(B);pos(A,q*.33,.26,0);tb(.26,.035,.44,o2,q*.12,0,0,.015,A);s.F.append((A,q))
        s.E=[]
        for q in(-1,1):E_=empty(B);pos(E_,q*.155,.015,.240);tb(.085,.140,.03,dk,0,0,0,.03,E_);tb(.030,.040,.03,wh,-.014,.034,.008,.01,E_);s.E.append(E_);tb(.085,.045,.02,pk,q*.255,-.085,.240,.015,B)
        s.sad=0;s.bw=[tb(.13,.028,.02,dk,q*.155,.135,.246,.008,B,0,0,-q*.38) for q in(-1,1)];[hide(o,True) for o in s.bw]
        M=s.M=empty(B);pos(M,0,-.125,.242);tb(.16,.10,.03,dk,0,0,0,.035,M);tb(.085,.035,.03,pk,0,-.026,.006,.012,M);s.sm=ttube([(-.075,-.10,.245),(-.03,-.128,.252),(.03,-.128,.252),(.075,-.10,.245)],1,dk,B,.013);s.H=[]
        for q in(-1,1):A=empty(B);pos(A,q*.36,-.10,.05);tb(.13,.085,.10,o2,q*.05,0,0,.035,A);s.H.append((A,q))
    def set(s,x,y,z,yaw=0,sc=1,mouth=0,eye=1,flap=0,tilt=0,nod=0,hand=(0,0),sq=1):
        pos(s.G,x,y,z);rot(s.G,nod,yaw,tilt);s.G.scale=(sc,)*3;s.B.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq);hide(s.sm,mouth>.10);hide(s.M,mouth<=.10);s.M.scale=(1,1,max(.25,min(1.5,mouth*2.2)))
        for E_ in s.E:E_.scale=(1,1,max(.10,eye))
        [hide(o,not s.sad) for o in s.bw];s.sm.scale=(1,1,-1 if s.sad else 1);s.sm.location.z=-.234 if s.sad else 0
        for A,q in s.F:rot(A,0,0,q*(.45+flap))
        for (A,q),a in zip(s.H,hand):rot(A,0,0,q*a)
def appdraw(mode):
    def d(dr):
        dr.rectangle([0,0,1200,1500],fill='#cfc3ac');dr.rectangle([0,0,1200,250],fill='#ff7a14');ltext(dr,600,118,'ถึงมือ',190,'#ffffff',800)
        ltext(dr,600,345,'พัสดุใหม่',118,'#ff6a00',900)
        for y,a,b in((480,'ผู้ส่ง','หมาป่าเงา'),(650,'สินค้า','กรงเล็บถึงตาย'),(820,'ผู้รับ','เรน')):dr.rounded_rectangle([70,y-66,1130,y+84],36,fill='#c2a884');ltext(dr,220,y+2,a,74,'#a8683a',240);ltext(dr,720,y+2,b,104,'#3a1c0a',760)
    return ptx6('app%d'%mode,1200,1500,d,emit=.34,rough=.75)
class Screen:
    """the round-cornered orange screen that opens when time stops. 3.0 x 3.75, origin in the middle"""
    def __init__(s):
        G=s.G=empty();or_=_rm('sc6',0xff7a14,.35,emit=.8);tb(3.22,4.0,.16,or_,0,0,-.10,.22,G);film.card(3.0,3.75,appdraw(0),0,0,.0,G);s.glow=G
        def b1(dr):dr.rectangle([0,0,1000,300],fill='#ff6a00');ltext(dr,500,140,'ส่งคืน',210,'#ffffff',900)
        def b2(dr):dr.rectangle([0,0,1000,300],fill='#b0a8a0');ltext(dr,500,140,'เซ็นรับ',150,'#f4f0ec',620)
        B=s.B=empty(G);pos(B,-.72,-1.16,.10);tb(1.42,.66,.16,_rm('sc6o',0xff6a00,.35,emit=1.0),0,0,-.05,.10,B);film.card(1.30,.39,ptx6('bt1',1000,300,b1,emit=.9),0,0,.035,B)
        C=s.C=empty(G);pos(C,.80,-1.16,.06);tb(1.22,.56,.12,_rm('sc6g',0xb0a8a0,.5,emit=.35),0,0,-.05,.08,C);film.card(1.10,.33,ptx6('bt2',1000,300,b2,emit=.55),0,0,.015,C);pd=_rm('pdl',0x6a625c,.5);K=empty(C);pos(K,.50,.28,.05);tb(.20,.17,.06,pd,0,0,0,.02,K);ttube([(-.06,.06,0),(-.06,.16,0),(.06,.16,0),(.06,.06,0)],1,pd,K,.018)
    def set(s,x,y,z,yaw=0,sc=1,press=0,pulse=0,tilt=0):
        pos(s.G,x,y,z);rot(s.G,tilt,yaw,0);s.G.scale=(max(.001,sc),)*3;pos(s.B,-.72,-1.16,.10-.10*press);s.B.scale=(1+.05*pulse,)*3
__all__=[k for k in globals() if not k.startswith('__')]
