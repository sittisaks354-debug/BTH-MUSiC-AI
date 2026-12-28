"""v7 production design: an old hotel roof above the city, the Hall of Souls, a scarred killer, a second girl."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v8')
import film7 as F7
from film7 import *
import film7,random,math,bpy,lib,real
_rm=getattr(film7,"_rm",None) or real._mat
R_=random.Random
def K(t,*ks):
    """acting curve: (time,value) poses joined with slow-in/slow-out"""
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:
            q=ss(a,b,t);return tuple(i+(j-i)*q for i,j in zip(x,y)) if isinstance(x,tuple) else x+(y-x)*q
    return ks[-1][1]
def facade(x,z,w,d,top,sd,depth=70,lit=.38):
    """city block with real floors: recessed windows, sills, cornice, roof plant"""
    r=R_(sd);wl=pbr('fc%d'%(sd%4),['concrete_wall_008','worn_brick_wall','worn_plaster_wall','concrete_wall_006'][sd%4],5,val=[.45,.4,.5,.38][sd%4],world=1);h=26;W=[_rm('fw%d'%i,c,.4,emit=e) for i,(c,e) in enumerate([(0xffb35a,3.4),(0xffd9a0,2.4),(0x8ec4ff,1.8)])];dk=_rm('fdk',0x0a0f18,.12,.4)
    tb(w,depth,d,wl,x,top-depth/2,z,.05);n=int(w/1.9);A=[[],[],[],[]];S=[]
    for f in range(int(h/2.7)):
        y=top-1.9-f*2.7
        for i in range(n):
            u=x-w/2+(i+.5)*w/n;k=3 if r.random()>lit else r.randrange(3);A[k].append(((u,-(z+d/2+.02),y),(w/n*.56,.05,1.45)));S.append(((u,-(z+d/2+.08),y-.8),(w/n*.7,.2,.12)))
        S.append(((x,-(z+d/2+.05),y+1.12),(w,.14,.16)))
    for k,L in enumerate(A):
        if L:multi(L,(W+[dk])[k])
    multi(S,wl);tb(w+.5,.5,d+.5,wl,x,top+.1,z,.04);tb(w*.3,1.8,d*.4,wl,x+r.uniform(-.2,.2)*w,top+1,z,.04);tb(.08,4+r.random()*3,.08,_rm('wire',0x050506,.5),x+r.uniform(-.3,.3)*w,top+3,z,0)
def city9(seed=1):
    r=R_(seed)
    for i in range(9):facade(-34+i*8.4+r.uniform(-1,1),-26-r.random()*5,7.2+r.random()*1.6,8,r.uniform(-3.5,6),i+seed)
    for i in range(8):facade(-46+i*13+r.uniform(-2,2),-52-r.random()*8,10,8,r.uniform(5,19),i+20+seed)
    bokeh(260,((-60,60),(-12,8),(-95,-70)),5,e=16,r=(.14,.3));tb(300,.2,60,_rm('stglow',0x140c06,.5,emit=.3),0,-40,-30,0)
NEON=[]
def neon():
    """hotel sign on a steel frame at the edge of the roof"""
    ir=pbr('rir','green_metal_rust',1.2,wet=.4);bk=pbr('nbk','corrugated_iron_02',1.6,wet=.5,val=.4)
    tb(7.6,2.0,.12,bk,1.6,4.75,-7.7,.02);[tb(.12,6.4,.12,ir,x,2.6,-7.85,.01) for x in(-1.9,.6,2.9,5.1)];[ttube([(x,.2,-9.3),(x,4.8,-7.9)],1,ir,None,.05) for x in(-1.9,5.1)]
    for y in(3.7,5.8):tb(7.8,.1,.2,ir,1.6,y,-7.7,.01)
    def dr(im,d,f):
        s=250;b=d.textbbox((0,0),'โรงแรมจันทรา',font=f(s))
        while b[2]-b[0]>1360:s-=8;b=d.textbbox((0,0),'โรงแรมจันทรา',font=f(s))
        d.rectangle([0,0,1480,390],fill='#08060c');d.text(((1480-b[2]-b[0])/2,(390-b[3]-b[1])/2),'โรงแรมจันทรา',font=f(s),fill='#ff3f7a',stroke_width=2,stroke_fill='#ff9ab8');d.rectangle([14,14,1466,376],outline='#36d2ff',width=9)
    card(7.4,1.9,painted('neon',1480,390,dr,emit=3.2),1.6,4.75,-7.62)
    a=rl((1.6,4.3,-7.0),(1.0,0,-3),420,(1,.16,.36),6,1);b=rl((1.6,5.9,-6.9),(1,2,0),120,(.15,.65,1),6,.5)
    c=rl((1.6,4.6,-8.1),(1.6,2,-12),160,(1,.16,.36),6,1)
    return a,b,c
def roof9(city=1):
    wetness(1);env('rooftop_59f',.10,3.6,RC,cam=.05)
    fl=pbr('rfl','concrete_floor_worn_001',2.6,puddle=.62,world=1,val=.85);cw=pbr('rcw','worn_plaster_wall',2.8,wet=.4,val=.55,world=1);br=pbr('rbr','worn_brick_wall',2.2,wet=.4,val=.6,world=1);cp=pbr('rcp','concrete_wall_006',2,wet=.6,val=.65,world=1);ir=pbr('rir','green_metal_rust',1.2,wet=.4);dr=pbr('rdr','rusty_metal_shutter',2.4,wet=.4,val=.8);rm_=pbr('rrm','rusty_metal_02',2,wet=.4,tint=0x7d8b93)
    tb(20,.3,17,fl,0,-.15,1.2,0);tb(20,60,17,br,0,-30.4,1.2,0)
    # parapet: brick wall, piers and coping stones
    tb(20,.82,.36,br,0,.41,-7.1,.01)
    for i in range(14):tb(1.38,.16,.62,cp,-9.1+i*1.4,.90,-7.1,.03,rz=R_(i).uniform(-.008,.008))
    for i in range(6):tb(.62,1.0,.52,br,-9+i*3.6,.5,-7.06,.01)
    for s in(-1,1):tb(.36,.82,17,br,s*9.8,.41,1.2,.01);[tb(.62,.16,1.38,cp,s*9.8,.9,-6+i*1.4,.03) for i in range(12)]
    # stair house: brick quoins, cornice, lintel, barred window, real door leaf
    x0,x1,z0,z1=-9.6,-4.4,-6.4,-1.2;tb(5.2,4.4,.3,cw,-7,2.2,z1,.01);tb(5.2,4.4,.3,cw,-7,2.2,z0,.01)
    tb(.3,4.4,1.5,cw,x1,2.2,-5.65,.01);tb(.3,4.4,1.5,cw,x1,2.2,-1.95,.01);tb(.3,1.1,2.3,cw,x1,3.85,-3.8,.01);tb(5.9,.24,5.9,cp,-7,4.5,-3.8,.03);tb(5.5,.2,5.5,cp,-7,4.28,-3.8,.03);tb(4.6,.08,4.6,rm_,-7,4.66,-3.8,.02)
    for z in(z0-.02,z1+.02):
        for i in range(9):tb(.42 if i%2 else .6,.44,.42 if i%2 else .6,cp,x1-.02,.25+i*.48,z,.02)
    tb(4.6,4.2,4.4,_rm('blk',0x030405,.9),-7.4,2.0,-3.8,0);stg=rl((-6.0,3.2,-3.8),(-4.6,1,-3.8),26,(1,.72,.4),1)
    for z in(-4.98,-2.62):tb(.42,3.35,.2,ir,x1,1.68,z,.02)
    tb(.5,.22,2.6,ir,x1,3.4,-3.8,.02);tb(1.5,.07,2.9,rm_,x1+.75,3.78,-3.8,.01,rz=-.14);[ttube([(x1+.1,3.2,z),(x1+1.3,3.68,z)],1,ir,None,.035) for z in(-5.0,-2.6)]
    D_=empty();pos(D_,x1+.05,0,-4.88);tb(.1,3.25,2.18,dr,0,1.65,1.09,.01,D_);[tb(.16,.12,2.18,ir,0,y,1.09,.01,D_) for y in(.5,1.7,2.9)];tb(.2,.34,.08,_rm('hdl',0xb0b4bc,.3,metal=1),.09,1.6,1.98,.02,D_)
    tb(.24,.2,.44,_rm('cage',0x222222,.4,metal=1),x1+.3,3.18,-3.8,.03);tb(.2,.1,.34,_rm('dl',0xffa24a,.4,emit=26),x1+.3,3.06,-3.8,.03);dl=rl((x1+.45,2.95,-3.8),(-2.4,0,-3.4),170,(1,.55,.24),.4)
    tb(1.3,1.1,.1,_rm('nite',0x0a1322,.08,emit=.35),-7,2.6,z1+.17,.01);[tb(.05,1.2,.08,ir,-7.6+i*.24,2.6,z1+.26,.005) for i in range(6)];tb(1.7,.14,.34,cp,-7,1.95,z1+.2,.02)
    # water tower: legs, cross braces, hooped timber tank, cone, ladder
    wx,wz=6.4,-4.9;wd=pbr('rwd','weathered_brown_planks',1.4,wet=.5,val=.8)
    for a in(-1,1):
        for b in(-1,1):ttube([(wx+a*1.25,0,wz+b*1.25),(wx+a*1.0,2.9,wz+b*1.0)],1,ir,None,.1)
        ttube([(wx-1.25,.2,wz+a*1.25),(wx+1.0,2.8,wz+a*1.0)],1,ir,None,.045);ttube([(wx+1.25,.2,wz+a*1.25),(wx-1.0,2.8,wz+a*1.0)],1,ir,None,.045)
    tb(3.0,.16,3.0,ir,wx,2.95,wz,.02)
    for i in range(20):a=i/20*2*PI;tb(.44,2.7,.12,wd,wx+cos(a)*1.32,4.4,wz+sin(a)*1.32,.02,ry=PI/2-a)
    for y in(3.4,4.3,5.3):ttube([(wx+cos(i/24*2*PI)*1.41,y,wz+sin(i/24*2*PI)*1.41) for i in range(25)],1,ir,None,.04)
    ttube([(wx,5.7,wz),(wx,6.9,wz)],[1,.03],rm_,None,1.6)
    for q in(-.2,.2):ttube([(wx+q-1.5,0,wz+1.5),(wx+q-1.0,5.6,wz+1.38)],1,ir,None,.03)
    for i in range(13):tb(.4,.04,.04,ir,wx-1.5+i*.038,.4+i*.4,wz+1.5-i*.01,0)
    # air plant, ducts, cables, dishes, planters
    ac=pbr('rac','rusty_metal_02',2,wet=.4,tint=0x9aa0a4)
    for x,y,z in((8.4,.72,-.6),(8.4,.72,1.8),(8.4,1.95,.6)):
        tb(1.4,1.1,1.9,ac,x,y,z,.04);[tb(.03,.03,1.6,ir,x-.72,y-.42+i*.12,z,0) for i in range(8)];tb(1.2,.2,1.6,ir,x,.1,z,.01)
    for i in range(7):tb(.66,.62,1.02,ac,4.9,.62,-2.4+i*1.04,.015);tb(.74,.7,.07,ir,4.9,.62,-1.88+i*1.04,.01)
    for y in(.18,.36):ttube([(-9.4,y,-6.75),(3.0,y,-6.75),(3.0,y,-2)],1,ir,None,.055)
    wi=_rm('wire',0x050506,.5)
    for a,b_ in(((-4.6,4.7,-1.2),(6.4,6.4,-4.9)),((-9.4,4.7,-6.4),(-2,5.9,-7.7)),((5.2,5.9,-7.7),(9.8,3.8,6)),((-4.5,4.7,-1.3),(9.8,3.6,7))):
        P=[(lerp(a[0],b_[0],q/10),lerp(a[1],b_[1],q/10)-3.4*(q/10)*(1-q/10)*.6,lerp(a[2],b_[2],q/10)) for q in range(11)];ttube(P,1,wi,None,.022)
    for x,z in((-3.4,-6.2),(3.6,-6.1)):tb(1.5,.5,.6,cp,x,.25,z,.04);[ttube([(x-.6+i*.17,.45,z),(x-.6+i*.17+rnd(i)*.3-.15,.9+rnd(i+2)*.5,z+rnd(i+5)*.4-.2)],[1,.1],_rm('weed',0x2c4a26,.7),None,.03) for i in range(8)]
    for x,z,q in((-4.0,1.6,.9),(-4.3,2.6,.7),(2.8,-5.2,.6)):tb(q,q,q,wd,x,q/2,z,.02,ry=x);[tb(q*1.05,.08,q*1.05,pbr('rw2','dark_wooden_planks',1.2,wet=.4),x,q/2+k*q*.4,z,.01,ry=x) for k in(-1,1)]
    N_=neon()
    if city:city9()
    fz=rl((-3,17,8),(0,0,-3),0,(.7,.82,1),5);mo=rl((-9,9,7),(0,1,-4),900,(.42,.6,1),4)
    base=[x.data.energy for x in N_]
    def tk(t):
        q=fl9();fz.data.energy=15000*q;k=.55 if (t*3.1)%2.7<.09 else 1
        for l,e in zip(N_,base):l.data.energy=e*k
    return dict(tick=tk,door=D_,dl=dl,stair=stg,moon=mo)
FLT9={}
def fl9():
    m=0
    for f in FLT9.get(film7.SID,[]):
        d=film7.NOWT-f
        if 0<=d<.9:m=max(m,math.exp(-d*4.2)*min(1,.35+d/.08))
    return m
def killer9():
    """same hooded silhouette, now with weight: wet leather, fur mantle, scarred iron, torn cape"""
    pbr('coat','fabric_leather_02',.75,0x24222c,nor=3.2,wet=.35,rough=.8);pbr('coat2','polar_fleece',.5,0x2c2934,nor=3,rough=1.1)
    J=mkkiller();smallring(J);G=J['root'];ir=pbr('kir','rusty_metal_02',.8,tint=0x6a6c78,metal=.7,rough=.6,nor=1.6);le=pbr('kle','brown_leather',.5,tint=0x3a2a2c);rn=_rm('rune',0x9a3cff,.4,emit=3.2);sv=bpy.data.materials['silver'];cp=pbr('kcape','rough_linen',.8,0x1c1a22,nor=3)
    for s,n in((-1,'armR'),(1,'armL')):
        a=J[n]
        for i in range(3):blocky.box((.74-i*.05,.76-i*.05,.15),(s*.03,0,.24-i*.15),ir,a,.035,rot=(0,s*-.12,0))
        for q in(-1,1):blocky.box((.07,.07,.12),(s*.2,q*.22,.35),sv,a,.02,taper=(.2,.2))
        blocky.box((.62,.64,.1),(0,0,-.5),le,a,.02);[blocky.box((.05,.03,.05),(-.2+i*.13,-.33,-.5),sv,a,.01) for i in range(4)]
    M=[]
    for i in range(9):a=-PI*.05+i*PI*1.1/8-PI*.05;M.append(((math.cos(a)*.62,-.02+math.sin(a)*.42,1.98),(.3,.3,.3)))
    multi(M,bpy.data.materials['coat2'],G)
    for i in range(12):ttube([(-.42+i*.076,1.82-.26*math.sin(i/11*PI),.40),(-.39+i*.076,1.82-.26*math.sin((i+.7)/11*PI),.42)],1,sv,G,.026)
    for i,(x,z) in enumerate(((-.34,.95),(-.3,.62),(.34,.9),(.3,.52))):blocky.box((.03,.02,.22),(x,-.40,z),rn,G,.004,rot=(0,(i%2-.5)*.7,0))
    J['cape']=[perf.banner(-.46+i*.23,2.05,-.46-(i%2)*.03,.27,1.95+.18*rnd(i*3),cp,G,ph=i*.9,amp=.22) for i in range(5)]
    return J
def hall():
    """Hall of Souls: broken cathedral avenue over black water, a clock-gate at the end"""
    wetness(0);env('drachenfels_cellar',.03,0,(.3,.5,1),cam=.002);st=pbr('hst','medieval_blocks_03',2.4,world=1,val=.7);st2=pbr('hs2','rock_wall_10',2,val=.7);gd=_rm('hgold',0xc8a050,.28,metal=1)
    tb(90,.1,120,pbr('hfl','monastery_stone_floor',3,world=1,puddle=1.6,val=.25),0,-2.6,-20,0);r=R_(8)
    for i in range(7):
        z=3-i*5.4;br=i in(1,4)
        for s in(-1,1):
            x=s*5.2;tb(1.9,.7,1.9,st,x,-2.2,z,.06);tb(1.5,.3,1.5,st,x,-1.75,z,.05);H=9.4 if not(br and s>0) else 5.2+r.random()*2
            tb(1.05,H,1.05,st,x,-1.6+H/2,z,.03);[tb(.28,H,.28,st,x+a*.55,-1.6+H/2,z+b*.55,.03) for a in(-1,1) for b in(-1,1)]
            if H>9:
                tb(1.6,.3,1.6,gd,x,7.75,z,.04);tb(1.9,.5,1.9,st,x,8.1,z,.05)
                n=10
                for k in range(n):   # pointed arch, one stone at a time
                    if br and k>5:continue
                    a=PI*(k+.5)/n/2;X=s*(5.2-5.2*(1-math.cos(a)));Y=8.3+5.6*math.sin(a);tb(1.05,.95,1.1,st,X,Y,z,.05,rz=-s*(PI/2-a)*.86 if 0 else s*a*.9)
            tb(.5,.8,.5,st,x-s*.95,.9,z,.04);tb(.2,.34,.2,_rm('sl',0x66ccff,.4,emit=16),x-s*.95,1.5,z,.03)
    FL=[]
    for i in range(34):o=tb(r.uniform(.3,1.5),r.uniform(.25,.8),r.uniform(.3,1.2),st2,r.uniform(-9,9),r.uniform(-1,11),r.uniform(-26,-2),.05,rx=r.random()*3,ry=r.random()*3);FL.append((o,o.location.z,r.uniform(.3,1),r.random()*6))
    for i in range(9):tb(4.4-i*.1,.32,1.2,st,0,-2.4+i*.32,-24-i*1.2,.04)
    G=empty();pos(G,0,6.3,-37);A=magic(6.4);A.parent=G;A.rotation_euler=(PI/2,0,0)
    for i in range(60):a=i/60*2*PI;tb(.8,1.0,1.4,st if i%5 else gd,cos(a)*7.4,sin(a)*7.4,0,.05,G,rz=a+PI/2)
    hs=[tb(.35,q,.2,gd,0,q/2,.5,.03,empty(G)) for q in(5.4,3.6)]
    rl((0,9,-20),(0,1,2),900,(.25,.62,1),8);rl((0,13,-4),(0,0,-1),500,(.5,.45,1),3);rl((-4,5,6),(0,1.5,0),420,(.6,.78,1),2)
    def tk(t):
        for o,z,v,p in FL:o.location.z=z+.35*math.sin(t*v+p);o.rotation_euler[2]+=0
        A.rotation_euler=(PI/2,t*.12,0)
        for h,v in zip(hs,(-1.6,-.35)):h.parent.rotation_euler[1]=t*v
    return dict(tick=tk,gate=G)
