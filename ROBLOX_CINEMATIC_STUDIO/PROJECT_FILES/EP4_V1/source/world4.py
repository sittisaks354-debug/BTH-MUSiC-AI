"""EP.4 sets and props: the mushroom forest, the number-eating jellies, the porter's tower, the stone door and the wall of packs."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep03')
from world3 import *
import math
_gk=gork
def gork(*a,**k):
    """the same Gork, with skin and beard that do not mirror the big front lamp"""
    J=_gk(*a,**k)
    for n,ro,sp,co in(('skinGK',.66,.18,0),('hairGK',.60,.22,.03)):
        m=bpy.data.materials.get(n)
        if m:b=m.node_tree.nodes['Principled BSDF'].inputs;b['Roughness'].default_value=ro;b['Specular IOR Level'].default_value=sp;b['Coat Weight'].default_value=co
    return J
def ptx4(n,w,h,f,emit=0,rough=.7):return ptex('e4_'+n,w,h,f,emit,rough)
def em(m,k):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=k
ROCK=lambda:pbr('crk','rock_wall_10',3.6,0x93a6bc,val=1.45,world=1,mix=.45)
ROCK2=lambda:pbr('crk2','mossy_rock',2.4,0xa8c4b4,val=1.5,world=1,mix=.30)
def lathe(prof,n,m,p=None,a0=0,sq=2.0,cap=(1,1),smooth=0,bev=0):
    """surface of revolution from (radius, height) pairs; sq>2 makes the section squarer"""
    vs=[];fs=[]
    for r,y in prof:
        for i in range(n):
            a=a0+2*PI*i/n;c,s=math.cos(a),math.sin(a);k=(abs(c)**sq+abs(s)**sq)**(-1/sq);vs.append((r*k*c,y,r*k*s))
    N=len(prof)
    for j in range(N-1):fs+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    if cap[0]:fs.append(tuple(range(n)))
    if cap[1]:fs.append(tuple(range(N*n-1,(N-1)*n-1,-1)))
    o=msh(vs,fs,m,p,bev)
    if smooth:o.data.polygons.foreach_set('use_smooth',[len(f)==4 for f in fs])
    return o
# ---------------------------------------------------------------- mushrooms
CAPC=((0x2fa8b8,0x8ff4ff),(0x7a5ad0,0xd0b0ff),(0x3f86d8,0xa8dcff),(0xd07a3a,0xffd28a),(0x2f9a7a,0x9affd0))
SHR=[]
class Shroom:
    """stem, skirt, faceted cap, glowing gills and spots. set(k) is its own dimmer"""
    def __init__(s,x,z,h=4,r=1.6,c=0,seed=1,lit=0,p=None,y=0,lean=0,g=1.0):
        R=random.Random(seed*7+3);s.id='%d_%d'%(len(SHR),c);SHR.append(s);s.x,s.z,s.h,s.r=x,z,h,r;G=s.G=empty(p);pos(G,x,y,z);rot(G,0,R.uniform(0,6),lean);col,gl=CAPC[c]
        s.m=_rm('shg'+s.id,gl,.4,emit=3.0*g);s.ms=_rm('shs'+s.id,gl,.35,emit=1.5*g);s.e=(3.0*g,1.5*g);s.mc=_rm('shc'+s.id,col,.42,emit=.10);st=pbr('stm','white_plaster_02',1.4,0xe6dcc8,nor=1.2);rs=.10*r+.045*h
        lathe([(rs*1.55,0),(rs*1.15,h*.10),(rs*.92,h*.45),(rs*.82,h*.80),(rs*1.0,h*.99)],10,st,G,bev=.01);lathe([(rs*1.9,h*.70),(rs*1.5,h*.755),(rs*.85,h*.80)],10,_rm('skt',0xf4ecd8,.6),G,cap=(0,0))
        C=s.C=empty(G);pos(C,0,h,0);lathe([(r*.98,-.02*r),(r*1.05,.07*r),(r*1.0,.22*r),(r*.84,.40*r),(r*.58,.55*r),(r*.28,.635*r),(r*.05,.66*r)],14,s.mc,C,bev=.012*r,cap=(0,1))
        lathe([(r*.97,-.015*r),(r*.30,.04*r)],14,s.m,C,cap=(0,0));rb=_rm('shr',0xf0e8d8,.6);multi([((r*.62*math.cos(a),r*.62*math.sin(a),-.01*r),(r*.66*abs(math.cos(a))+.02,r*.66*abs(math.sin(a))+.02,.03*r)) for a in()] or [((0,0,.02*r),(.01,.01,.01))],rb,C)
        for i in range(18):a=i*PI/9;tb(r*.64,.055*r,.018*r,rb,r*.64*math.cos(a),-.022*r,r*.64*math.sin(a),0,C,ry=-a)
        for i in range(9):
            a=i*2.4+seed;q=(.92,.78,.50,.90,.66,.30,.95,.72,.42)[i];yy=.66*(1-q**2.6)+.02;o=tball(r*(.075+.055*((i*5)%3)),r*q*math.cos(a),r*(yy*.93+.02),r*q*math.sin(a),s.ms,C,(1,.55,1))
        s.l=LAY(rl((x,y+h-.10*r,z),(x,y,z),0,tuple(((gl>>q&255)/255)**1.6 for q in(16,8,0)),r*1.5)) if lit else None;s.le=lit
        if s.l:s.l.data.energy=lit
    def set(s,k):
        em(s.m,s.e[0]*k);em(s.ms,s.e[1]*k);em(s.mc,.10*k);q=min(1,max(0,k))**.6   # when it goes out the colour dies too
        for m,lo in((s.m,.10),(s.ms,.16),(s.mc,.13)):
            i=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'];c=m.get('c0')
            if c is None:c=m['c0']=list(i.default_value)
            g=(c[0]+c[1]+c[2])/3;i.default_value=tuple(lerp(lo*(.35*c[a]+.65*g*(.7,.9,1.4)[a]),c[a],q) for a in range(3))+(1,)
        if s.l:s.l.data.energy=s.le*k
def sprig(x,z,n=6,c=0,seed=1,s=1,p=None,y=0):
    """a little family of glowing caps"""
    R=random.Random(seed);G=empty(p);pos(G,x,y,z);col,gl=CAPC[c];st=_rm('spst',0xe8dcc8,.7);m=_rm('spg%d'%c,gl,.4,emit=1.7);mc=_rm('spc%d'%c,col,.45,emit=.35)
    for i in range(n):a=R.uniform(0,6.28);d=R.uniform(.05,.55)*s;h=R.uniform(.16,.55)*s;r=R.uniform(.09,.20)*s;q=empty(G);pos(q,d*math.cos(a),0,d*math.sin(a));rot(q,R.uniform(-.2,.2),0,R.uniform(-.2,.2));prism(7,r*.28,r*.22,0,h,st,0,0,q,.0);lathe([(r,h),(r*1.05,h+.10*r),(r*.72,h+.55*r),(r*.1,h+.8*r)],9,mc,q,cap=(0,1));lathe([(r*.97,h),(r*.25,h+.03)],9,m,q,cap=(0,0))
    return G
def rocks(L,seed=3,m=None):
    R=random.Random(seed);B=[]
    for x,z,s in L:
        for _ in range(5):a=R.uniform(0,6.28);d=R.uniform(0,.7)*s;q=R.uniform(.45,1.0)*s;o=tb(q*1.3,q,q*1.1,m or ROCK2(),x+d*math.cos(a),q*.28,z+d*math.sin(a),.10*q,None,R.uniform(-.4,.4),R.uniform(0,3),R.uniform(-.4,.4),taper=(.72,.72))
def tufts(n,box,seed=5,c=(0x2f9a8a,0x58c8a8,0x2a7a90)):
    R=random.Random(seed)
    for ci,col in enumerate(c):
        vs=[];fs=[]
        for _ in range(n//len(c)):
            x,z=R.uniform(*box[0]),R.uniform(*box[1])
            if abs(x)<2.0 and R.random()<.93:continue
            for _ in range(6):a=R.uniform(0,6.28);h=R.uniform(.18,.52);l=R.uniform(.05,.25);w=.030;k=len(vs);px,pz=x+R.uniform(-.14,.14),z+R.uniform(-.14,.14);vs+=[(px-w*math.sin(a),0,pz+w*math.cos(a)),(px+w*math.sin(a),0,pz-w*math.cos(a)),(px+l*math.cos(a),h,pz+l*math.sin(a))];fs.append((k,k+1,k+2))
        me=bpy.data.meshes.new('tuf');me.from_pydata([(x,-z,y) for x,y,z in vs],[],fs);me.materials.append(_rm('tuf%d'%ci,col,.7,emit=.10));link(bpy.data.objects.new('tuf',me))
def fargrad():
    """the glow at the end of the cave: painted mist with the outlines of giant caps"""
    def d(dr):
        for y in range(1024):
            k=y/1023;a=(14,34,58);b=(62,160,188);c=(150,232,222);q=max(0,k-.30)/.44 if k<.74 else 1;w=max(0,(k-.74)/.26);col=tuple(int((a[i]+(b[i]-a[i])*q**1.3)*(1-w)+c[i]*w) for i in range(3));dr.line([0,y,1024,y],fill=col)
        R=random.Random(6)
        for lay,(cc,n) in enumerate((((56,142,168),9),((44,112,146),7),((34,86,122),6))):
            for i in range(n):x=(i+R.uniform(.1,.9))*1024/n;h=R.uniform(.20,.46)*(1.05-.12*lay);r=R.uniform(34,80)*(1+.2*lay);y=1024*(1-h);dr.rectangle([x-r*.13,y,x+r*.13,1024],fill=cc);dr.pieslice([x-r,y-r*.72,x+r,y+r*.72],180,360,fill=cc);dr.rectangle([x-r,y-2,x+r,y+r*.07],fill=tuple(min(255,v+46) for v in cc))
    return ptx4('far',1024,1024,d,emit=1.0,rough=1)
def soft(name,al,c,e):
    """light in the air: glows with colour c where the picture is white, see-through where it is black"""
    import numpy as np,cv2
    m=bpy.data.materials.get('sf'+name)
    if m:return m
    P=D+'ep04/tex_sf_%s.png'%name;q=P+'.%d.png'%os.getpid();cv2.imwrite(q,(np.clip(al,0,1)*65535).astype('u2'));os.replace(q,P);m=bpy.data.materials.new('sf'+name);m.use_nodes=True;t=m.node_tree;o=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(P);i.image.colorspace_settings.name='Non-Color';i.extension='EXTEND';E_=t.nodes.new('ShaderNodeEmission');E_.inputs[0].default_value=(*[((c>>q_&255)/255)**2.2 for q_ in(16,8,0)],1);E_.inputs[1].default_value=e;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');L=t.links.new;L(i.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(E_.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);return m
def rayimg():
    import numpy as np
    y,x=np.mgrid[0:256,0:128];u=(x-63.5)/63.5;v=y/255;w=.42+.5*v;a=np.clip(1-(np.abs(u)/w),0,1)**1.3*(1-v)**.9*np.clip(v*9,0,1);return a*(.8+.2*np.sin(u*9+1)**2)
def mistimg():
    import numpy as np
    y,x=np.mgrid[0:256,0:256];v=1-y/255;return np.clip(1-v,0,1)**1.8*(.75+.25*np.sin(x/256*6.28*2+1.3)*np.sin(v*5+.4))*np.clip(x/24,0,1)*np.clip((255-x)/24,0,1)
def rayc(x,z,w,h,rz,name='ray',c=0xbff0ff,e=.30):
    G=empty();pos(G,x,h/2-.3,z);rot(G,0,0,rz);o=film.card(w,h,soft(name,rayimg(),c,e),0,0,0,G);o.visible_shadow=False;o.visible_diffuse=False;return G
def mist(z,w=46,h=13,e=.5,c=0x7fd8e0,name='mist'):o=film.card(w,h,soft(name,mistimg(),c,e),0,h/2-.1,z);o.visible_shadow=False;o.visible_diffuse=False;return o
def forest(rows=((8.5,),(4.5,),(0.5,),(-4,),(-9,),(-15,),(-22,)),amb=.42,lit=1,far=1,near=1,seed=2,ray=1,shaft=520):
    """path along z, caps on both sides in rows that can be put out one by one. returns dict(rows=[[Shroom]], dim=f(z))"""
    SHR.clear();wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.62,.86,1.0),cam=.02)
    fl=pbr('cfl','mossy_rock',3.0,0x86a89c,world=1,val=.86,mix=.14,nor=1.8);tb(60,.2,90,fl,0,-.1,-14,0);lg=pbr('clg','leafy_grass',2.6,0x7ab09a,world=1,val=.82,mix=.16,nor=1.8);RG=random.Random(seed+9);[prism(11,RG.uniform(1.0,2.3),RG.uniform(.8,1.9),0,.035+.01*(i%3),lg,RG.choice((-1,1))*RG.uniform(2.4,6.4),14-i*1.7,None,.01,i) for i in range(24)];pa=pbr('cpt','cobblestone_floor_04',2.0,0xc8d0cc,world=1,val=1.15,mix=.15,nor=1.3);R=random.Random(seed)
    for i in range(46):z=15-i*1.25;tb(R.uniform(1.0,1.9),.10,R.uniform(.8,1.2),pa,R.uniform(-1.35,1.35)+.35*sin(z*.25),.015+.01*(i%3),z,.05,None,0,R.uniform(-.5,.5),0)
    rk=ROCK()
    for s in(-1,1):
        for i in range(15):z=16-i*4.0;w=R.uniform(3.2,5.2);h=R.uniform(10,15);tb(w,h,4.8,rk,s*(11.8+R.uniform(-.9,1.6)),h/2-.5,z,.5,None,R.uniform(-.06,.06),R.uniform(-.25,.25),s*R.uniform(.0,.10),taper=(.8,.85))
        for i in range(11):z=14-i*4.6;q=R.uniform(1.0,2.2);tb(q*1.6,q*1.5,q*1.5,rk,s*R.uniform(8.0,9.6),q*.45,z,.22*q,None,R.uniform(-.3,.3),R.uniform(0,3),R.uniform(-.3,.3),taper=(.7,.75))
    tb(44,.6,90,_rm('ceil',0x1c3a58,.95,emit=.20),0,22,-14,0);RC=random.Random(8);[tb(q*1.5,q*2.4,q*1.4,rk,RC.uniform(-10,10),21.4-q*.6,RC.uniform(-34,6),.3*q,None,RC.uniform(-.1,.1),RC.uniform(0,3),RC.uniform(-.1,.1),taper=(1.5,1.5)) for q in[RC.uniform(1.2,3.0) for _ in range(34)]]
    if far:
        film.card(60,40,fargrad(),0,15.5,-46);[mist(z,e=e_) for z,e_ in((-13,.10),(-20,.20),(-31,.36))]
    S={'rows':[],'all':SHR};k=0
    for ri,zz in enumerate(rows):
        row=[]
        for s in(-1,1):
            for j in range(2 if ri<4 else 3):
                z=zz[0]+R.uniform(-1.1,1.1)-j*.9;x=s*(3.9+j*2.35+R.uniform(-.25,.5));big=j>0 or ri>4;h=R.uniform(2.1,3.4) if not big else R.uniform(4.4,8.2);r=R.uniform(.95,1.45) if not big else R.uniform(1.8,3.0);x=s*max(abs(x),2.3+r*.95);c=(0,1,2,0,3,4,1,2)[k%8];row.append(Shroom(x,z,h,r,c,k+seed,lit=(26*r if (lit and j==0 and ri<5) else 0),lean=-s*.05));k+=1
        S['rows'].append(row)
    for i in range(24):s=-1 if i%2 else 1;sprig(s*R.uniform(1.95,3.6),13-i*1.45,5+i%4,(3,0,1,4)[i%4],i+seed,R.uniform(.7,1.25))
    rocks([(s*R.uniform(2.9,6.5),12-i*3.1+s,R.uniform(.45,.95)) for i in range(11) for s in(-1,1)],seed);tufts(330,((-8,8),(-26,13)),seed)
    vn=_rm('vin',0x2a5a4a,.8);tp=_rm('vtp',0xffdc8a,.4,emit=5)
    for i in range(26):x=R.uniform(-8,8);z=R.uniform(-26,6);L=R.uniform(2,7) if abs(x)>2.6 else R.uniform(1,3.4);ttube([(x,21.0,z),(x+.2,21-(L+4)*.5,z),(x,17.0-L,z)],1,vn,None,.035);tball(.11,x,16.9-L,z,tp)
    if ray:[rayc(x,z,w,20,r,e=e_) for x,z,w,r,e_ in((-5.4,-7,5,.16,.34),(3.8,-12,6,-.20,.30),(-1.5,-19,7,.10,.34),(6.6,-4,4,-.14,.26))]
    S['L']=[LAY(rl((-2.5,14.5,-4),(0,1,1),shaft,(.66,.88,1),4.0,6.0)),LAY(rl((1.5,9.5,-16),(0,1.5,-6),shaft*1.2,(.55,.86,1),5.0,3.0))];S['Le']=[shaft,shaft*1.2]
    S['sp']=blocky.Cubes(70,7.0,6.5,(0xaef4ff,0xffe2a0,0xd0b0ff),seed,.040,7)
    S['tick']=lambda t,z=2:S['sp'].tick(t*.45,0,.2,z,.45)
    fm=next((m for m in bpy.data.materials if 'e4_far' in m.name),None);S['far']=fm;S['mist']=[m for m in bpy.data.materials if m.name.startswith('sfmist')]
    def dim(z0,w=3.0,k0=.03):
        """the dark comes from the far end: everything beyond z0 is out"""
        for q in SHR:q.set(lerp(k0,1,ss(z0,z0+w,q.z)))
        k=lerp(.10,1,ss(-46,-24,-46+(-z0-10)*0 if 0 else -z0-50))
        b=fm and fm.node_tree.nodes.get('Principled BSDF')
        q=1-ss(-34,-14,z0);wb=next((n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'),None)
        if wb:S['w0']=S.get('w0',wb.inputs[1].default_value);wb.inputs[1].default_value=S['w0']*lerp(.50,1,1-ss(-26,8,z0))
        if b:b.inputs['Emission Strength'].default_value=lerp(.07,1,q)
        for l,e in zip(S['L'],S['Le']):l.data.energy=e*lerp(.22,1,q)
        for m in bpy.data.materials:
            if m.name.startswith(('sfray','sfmist')):
                n=next(x for x in m.node_tree.nodes if x.type=='EMISSION');n['e0']=n.get('e0',n.inputs[1].default_value);n.inputs[1].default_value=n['e0']*lerp(.10,1,q)
    S['dim']=dim;return S
# ---------------------------------------------------------------- the jellies that eat numbers
class Jelly:
    """a wobbling pudding with a mushroom for a hat, stubby arms and a very long tongue. unit size: one metre high"""
    N=0
    def __init__(s,c=0xff6fa8,king=0,hat=3,alpha=.60,emit=.13):
        Jelly.N+=1;s.n=Jelly.N;G=s.G=empty();s.B=empty(G);s.king=king;nm='%d'%s.n
        m=s.m=_rm('jl'+nm,c,.07,emit=emit,alpha=alpha);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.03
        P=[(.50,0),(.60,.03),(.645,.10),(.645,.20),(.62,.34),(.585,.50),(.55,.66),(.515,.80),(.46,.90),(.36,.965),(.20,1.0)];s.body=lathe(P,40,m,s.B,sq=3.6,smooth=1);s.P=P
        w=_rm('jl2'+nm,tuple_mix(c,0xffffff,.45),.15,emit=.25,alpha=.50);R=random.Random(s.n+2);s.bub=[tball(R.uniform(.018,.045),R.uniform(-.38,.38),R.uniform(.1,.85),R.uniform(-.30,.34),w,s.B) for _ in range(9 if not king else 16)]
        lathe([(.655,.055),(.672,.085),(.655,.115)],40,_rm('jl3'+nm,tuple_mix(c,0x8a1a6a,.30),.10,emit=.10,alpha=.55),s.B,sq=3.6,smooth=1,cap=(0,0))
        bk=_rm('jeb',0x1c0c28,.12);wh=_rm('jew',0xffffff,.2,emit=1.2);s.F=empty(s.B);fy=.80 if king else .60;s.fy=fy;ez=s.wd(fy)-.005;s.ez=ez;s.eye=[]
        for q in(-1,1):
            E_=empty(s.F);pos(E_,q*.205,fy,ez);tb(.150,.205,.07,bk,0,0,0,.06,E_);I=empty(E_);tb(.060,.075,.03,wh,-.028,.048,.036,.02,I);tb(.030,.034,.03,wh,.034,-.045,.036,.01,I);s.eye.append((E_,I))
        s.brow=[tb(.17,.042,.05,_rm('jbr'+nm,tuple_mix(c,0x5a0a4a,.62),.4),q*.21,fy+.155,ez+.01,.018,s.F) for q in(-1,1)];ck=_rm('jck'+nm,tuple_mix(c,0xff3a6a,.55),.5,emit=.25);[tb(.11,.055,.03,ck,q*.345,fy-.135,ez-.012,.025,s.F) for q in(-1,1)]
        s.my=fy-(.185 if king else .20);s.mz=s.wd(s.my)-.01;M=s.M=empty(s.F);pos(M,0,s.my,s.mz);md=_rm('jmo',0x4a0a2a,.5);lp=_rm('jlp'+nm,tuple_mix(c,0x7a1050,.5),.2);tb(.34,.24,.05,lp,0,-.02,-.004,.10,M);tb(.29,.19,.06,md,0,-.02,.006,.085,M);tg=s.tg=_rm('jtg',0xff4a6e,.16,emit=.16);tg.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;s.tb_=tb(.17,.075,.05,tg,0,-.075,.022,.035,M);[tb(.045,.05,.03,wh,q*.085,.055,.03,.012,M) for q in(-1,1)]
        H=s.H=empty(s.B);pos(H,0,.97,0);col,gl=CAPC[hat];s.hm=_rm('jhc'+nm,0xf08a3c if hat==3 else col,.4,emit=.12);r=.50;lathe([(.13,-.05),(.11,.10)],10,_rm('spst',0xe8dcc8,.7),H,cap=(0,0));lathe([(r,.07),(r*1.06,.11),(r*.98,.20),(r*.74,.31),(r*.40,.39),(r*.05,.41)],12,s.hm,H,bev=.01);hs=_rm('jhs',0xfff2d0,.4,emit=.7);[tball(.055+.02*(i%2),r*q*math.cos(i*2.1+.9),.09+.33*(1-q**2.4),r*q*math.sin(i*2.1+.9),hs,H,(1,.5,1)) for i,q in enumerate((.92,.60,.90,.30,.78,.95))]
        s.ar=[]
        for q in(-1,1):A=empty(s.B);pos(A,q*.60,.36,.10);tb(.20,.13,.14,m,q*.08,0,0,.055,A);A2=empty(A);pos(A2,q*.17,0,0);tb(.17,.12,.13,m,q*.06,0,0,.05,A2);tball(.075,q*.15,0,0,m,A2);s.ar.append((A,A2,q))
        s.ft=[tb(.24,.10,.26,_rm('jl3'+nm,0,0),q*.28,.035,.36,.045,G) for q in(-1,1)]
        s.seg=[tball(.5,0,0,0,tg) for _ in range(26)];s.tip=None;s.tongue(None)
    def wd(s,y):
        P=s.P
        for (r0,y0),(r1,y1) in zip(P,P[1:]):
            if y0<=y<=y1:return r0+(r1-r0)*(y-y0)/(y1-y0)
        return .3
    def set(s,x,y,z,yaw=0,sc=1,sq=1,lean=0,roll=0,open=.12,wide=1,eye=1,lx=0,ly=0,brow=0,browY=0,arm=(.2,.2),hat=0,sway=0):
        w=1/math.sqrt(max(.2,sq));pos(s.G,x,y,z);rot(s.G,0,yaw,0);s.G.scale=(sc,)*3;s.B.scale=(w,w,sq);rot(s.B,lean,0,roll);rot(s.H,0,0,hat);s.H.scale=(1/w,1/w,1/sq)
        for E_,I in s.eye:E_.scale=(1,1,max(.06,eye));pos(I,lx*.020,ly*.03,0)
        for o,q in zip(s.brow,(-1,1)):pos(o,q*.21,s.fy+.155+.05*browY+.02*(eye-1),s.ez+.01);rot(o,0,0,q*brow*.5)
        s.M.scale=(wide,1,max(.10,open*3.0));pos(s.M,0,s.my-.03*open,s.mz)
        for (A,A2,q),a in zip(s.ar,arm):rot(A,0,0,q*a);rot(A2,0,0,q*a*.8)
    def tongue(s,tip=None,k=1,w=.085,sag=.25,tt=0,base=None):
        """tip: stage point. tongue runs from the mouth to lerp(mouth,tip,k)"""
        if tip is None or k<.02:[hide(o) for o in s.seg];s.tip=None;return
        def tk(tt=tt):
            a=s.M.matrix_world.translation.copy();T=tip() if callable(tip) else tip;b=T if isinstance(T,V) else W(*T);b=a.lerp(b,k);d=(b-a).length;u=s.G.scale[0]
            f=(s.G.matrix_world.to_3x3()@V((0,-1,0))).normalized();c1=a+f*min(d*.45,1.2*u)+V((0,0,-.02*d));c2=b.lerp(a,.30)+V((0,0,-sag*d+.10*d*sin(tt*6)))
            n=len(s.seg)
            for i,o in enumerate(s.seg):
                q=i/(n-1);p=a*(1-q)**3+c1*3*q*(1-q)**2+c2*3*q*q*(1-q)+b*q**3;p+=V((.03*u*sin(q*9+tt*9),0,.02*u*sin(q*7-tt*8)));hide(o,False);o.parent=None;r=w*u*(1.15-.25*q+.35*max(0,(q-.86)/.14));o.location=p;L=max(r*1.1,d/(n-1)*1.5);dv=(b-a).normalized() if i in(0,) else (p-s._l);s._l=p
                o.rotation_mode='QUATERNION';o.rotation_quaternion=(dv.to_track_quat('X','Z') if dv.length>1e-5 else (1,0,0,0));o.scale=(L*1.15,r*2.1,r*1.15)
            s.tip=b
        s._tk=tk
    def after(s):
        """call from LATE: places the tongue once the mouth is where it belongs"""
        def g(t):
            if getattr(s,'_tk',None):bpy.context.view_layer.update();s._tk()
        LATE.append(g)
    def lick(s,tip,k=1,**kw):
        if tip is None or k<.02:s._tk=None;[hide(o) for o in s.seg]
        else:s.tongue(tip,k,**kw)
def tuple_mix(a,b,k):return sum(int((a>>q&255)*(1-k)+(b>>q&255)*k)<<q for q in(16,8,0))
def retag(J,vals,up=None):
    o=J['tag'];o.show(0,0);o.J=J;u=o.up if up is None else up;LATE.remove(o.tk);[hide(G) for G in o.T];J['tag']=Tag(J,vals,up=u,size=.62);return J['tag']
def flask(p=None,s=1,name='ต้น'):
    """a porter's water bottle with the owner's name burnt into the leather"""
    G=empty(p);G.scale=(s,)*3;le=pbr('flk','fabric_leather_02',.6,0x8a5a34,nor=1.5,val=1.2);g=GD();o=prism(18,.34,.34,-.11,.11,le,0,0,G,.05);o.rotation_euler=(PI/2,0,0);o=prism(18,.355,.355,-.02,.02,_rm('pks',0x4a3020,.7),0,0,G,.01);o.rotation_euler=(PI/2,0,0);prism(10,.09,.08,.30,.46,g,0,0,G,.01);C=empty(G);pos(C,0,.46,0);prism(10,.10,.09,0,.12,_rm('crk4',0xb88a58,.9),0,0,C,.01)
    def d(dr):dr.rectangle([0,0,360,220],fill='#e0c896');dr.rectangle([8,8,352,212],outline='#7a4a22',width=7);ltext(dr,180,104,name,150,'#4a2410',300)
    film.card(.42,.257,ptx4('flk_'+str(len(name)),360,220,d,emit=.14),0,-.02,.125,G);return G,C
class Num:
    """numbers that stand free in the air and always face the lens"""
    def __init__(s,vals,size=1.2,c=None):
        s.T=[txt(v,(c if c is not None else 0xb060ff if '?' in v else colr(v)),size) for v in vals];s.on=None;LATE.append(s.tk);[hide(G) for G in s.T]
    def at(s,i,x,y,z,k=1,rz=0):s.on=(i,x,y,z,k,rz)
    def off(s):s.on=None
    def tk(s,t):
        for i,G in enumerate(s.T):
            v=s.on is not None and s.on[0]==i and s.on[4]>.02;hide(G,not v)
            if v:_,x,y,z,k,rz=s.on;c=rig.CAM.matrix_world.translation;G.location=(x,-z,y);G.rotation_mode='XYZ';G.rotation_euler=(0,rz,math.atan2(c.x-x,-(c.y+z)));G.scale=(k,)*3
def digits(n=18,seed=4,size=.75,cols=(0xffc840,0xffc840,0xb060ff,0x7af0a0)):
    R=random.Random(seed);return [txt(R.choice('234689'),cols[i%len(cols)],size*R.uniform(.7,1.2)) for i in range(n)]
# ---------------------------------------------------------------- what the porter carries
def anvil(p=None):
    G=empty(p);m=_rm('anv',0x50545f,.38,metal=.8);m2=_rm('anv2',0x7a8090,.28,metal=.85);tb(1.05,.16,.52,m,0,.08,0,.03,G);tb(.50,.26,.34,m,0,.28,0,.04,G);tb(1.10,.24,.46,m2,0,.52,0,.03,G);o=prism(8,.19,.03,0,.62,m2,0,0,G,.02);o.rotation_euler=(0,PI/2,0);o.location=(.52,0,.53);return G
def bedroll(p,x,y,z,c,L=1.25,r=.23):
    G=empty(p);pos(G,x,y,z);a=prism(14,r,r,-L/2,L/2,pbr('bdr%x'%c,'rough_linen',.7,c,nor=1.6),0,0,G,.03);b=[prism(14,r*1.05,r*1.05,q*L*.30-.04,q*L*.30+.04,_rm('pks',0x4a3020,.7),0,0,G,.01) for q in(-1,1)];e=[prism(14,r*.55,r*.55,q*(L/2+.006)-.004,q*(L/2+.006)+.004,_rm('bdre',0xe8dcc0,.8),0,0,G,0) for q in(-1,1)];[setattr(o,'rotation_euler',(0,PI/2,0)) for o in[a,*b,*e]];return G
def packbox(p,c=0x8a6238,s=1):
    """the porter's own pack: canvas, two pockets, straps, a patch"""
    G=empty(p);G.scale=(s,)*3;m=pbr('pkb%x'%c,'rough_linen',.8,c,nor=1.8);dk=_rm('pks',0x4a3020,.7);tb(1.16,1.34,.66,m,0,.67,0,.10,G);tb(1.22,.42,.74,pbr('pkb2','rough_linen',.8,tuple_mix(c,0x2a1808,.25),nor=1.8),0,1.22,0,.08,G);[tb(.44,.46,.16,m,q*.27,.38,-.38,.05,G) for q in(-1,1)];[tb(.48,.14,.19,pbr('pkb2','rough_linen',.8),q*.27,.58,-.38,.04,G) for q in(-1,1)];[tb(.10,1.38,.05,dk,q*.30,.68,-.345 if 0 else -.35,.01,G) for q in()];[tb(.09,.09,.05,GD(),q*.27,.50,-.49,.01,G) for q in(-1,1)]
    [tb(.10,.66,.05,dk,q*.36,1.02,-.385,.01,G) for q in(-1,1)];[tb(.13,.10,.06,GD(),q*.36,.84,-.40,.01,G) for q in(-1,1)];[tb(.42,.66,.16,m,q*.62,.40,.02,.05,G,ry=PI/2) for q in(-1,1)];return G
def straps(n):
    dk=_rm('pks',0x4a3020,.7);T=n['torso'];[bx(.12,.10,.66,dk,T,q*.34,1.02,0,.02) for q in(-1,1)];[bx(.12,.72,.05,dk,T,q*.34,.66,.29,.01) for q in(-1,1)];bx(.56,.08,.05,dk,T,0,.62,.30,.01);bx(.14,.11,.06,GD(),T,0,.62,.315,.01)
def lantern4(p=None,s=1):
    G0=empty(p);G=empty(G0);G.scale=(s,)*3;g=_rm('lnb',0x5a4028,.4,metal=.7);prism(8,.17,.17,0,.06,g,0,0,G,.01);prism(8,.13,.13,.06,.34,lampm('lng',0xffbe62,6.5),0,0,G,.0);[tb(.025,.30,.025,g,.145*math.cos(a),.20,.145*math.sin(a),0,G) for a in[i*PI/2+PI/4 for i in range(4)]];prism(8,.18,.05,.34,.45,g,0,0,G,.01);ttube([(-.08,.45,0),(0,.60,0),(.08,.45,0)],1,g,G,.014);return G0
class Tower:
    """everything five heroes did not want to carry. four storeys that sway one after another"""
    def __init__(s,J):
        T=J['torso'];straps(J);s.J=J;s.R=empty(T);pos(s.R,0,-.02,-.70);packbox(s.R);s.L=[s.R];h=[1.42,.98,.92,.62];wd=pbr('twc','weathered_brown_planks',.9,val=1.25);g=GD();p=s.R
        for q in h:e=empty(p);pos(e,0,q,0);s.L.append(e);p=e
        A=s.L[1];tb(1.34,.78,.92,wd,0,.43,0,.03,A);[tb(1.40,.10,.98,pbr('hwd','dark_wooden_planks',1.4),0,y,0,.02,A) for y in(.10,.76)];[tb(.10,.80,.98,pbr('hwd','dark_wooden_planks',1.4),q*.62,.43,0,.02,A) for q in(-1,1)];tb(.30,.30,.03,_rm('crs',0xd8503a,.6),0,.43,.48,.01,A,rz=PI/4)
        B=s.L[2];o=prism(14,.40,.40,-.70,.70,pbr('brl','weathered_brown_planks',.8,val=1.1),0,0,B,.03);o.rotation_euler=(0,PI/2,0);o.location=(0,0,.44);
        for q in(-.5,0,.5):o=prism(14,.425,.425,q-.05,q+.05,_rm('bri',0x4a4a52,.4,metal=.8),0,0,B,.01);o.rotation_euler=(0,PI/2,0);o.location=(0,0,.44)
        C=s.L[3];bedroll(C,0,.26,.24,0x3f6a9a);bedroll(C,0,.26,-.24,0xa8442f);bedroll(C,0,.62,0,0x4a7a4a,1.1,.20)
        s.anv=anvil();s.an0=s.L[4]
        s.sw=[];gr=_rm('gir',0x565c6a,.34,metal=.75);rp=_rm('rpe',0xb08a50,.9)
        for L_,x,y,z,k in((s.L[1],.86,.62,.1,'pan'),(s.L[1],-.88,.60,0,'cup'),(s.L[2],.95,.55,0,'rope'),(s.L[0],-.80,.95,.05,'lan')):
            e=empty(L_);pos(e,x,y,z);s.sw.append(e);tb(.05,.05,.26,gr,0,0,0,.01,e,ry=PI/2)
            if k=='pan':ttube([(0,0,0),(0,-.45,0)],1,gr,e,.03);o=prism(14,.26,.28,-.04,.05,gr,0,0,e,.01);o.rotation_euler=(0,PI/2,0);o.location=(0,0,-.68)
            if k=='cup':ttube([(0,0,0),(0,-.25,0)],1,rp,e,.02);prism(12,.15,.20,-.62,-.25,_rm('cop',0xc8693a,.28,metal=.75),0,0,e,.01)
            if k=='rope':[(lambda o:(setattr(o,'location',(0,0,-.30))))(ttube([(.0,.28*math.cos(a)*1,.28*math.sin(a)) for a in[i*PI/8 for i in range(17)]],1,rp,e,.045)) for _ in range(1)]
            if k=='lan':s.lan=lantern4(e);pos(s.lan,0,-.62,0)
    def sway(s,t,a=.05,w=5,tilt=0,anv=1,bob=0,sq=0):
        for i,e in enumerate(s.L[1:]):e.scale=(1+sq*.3,1+sq*.3,1-sq);rot(e,bob*sin(t*w*2+i),0,a*(.6+.25*i)*sin(t*w-i*.55)+tilt*.35)
        for i,e in enumerate(s.sw):rot(e,.25*sin(t*w*1.1+i*2)*(a/.05)*.5,0,.16*sin(t*w*.9+i)*(a/.05)*.6)
        if anv:s.anv.parent=s.an0;s.anv.location=(0,0,.20);s.anv.rotation_euler=(0,0,0);s.anv.scale=(1,1,1)
class Pack4:
    """after the jelly: his own pack, two blankets and the lantern"""
    def __init__(s,J,lan=1):
        straps(J);s.R=empty(J['torso']);pos(s.R,0,-.02,-.70);packbox(s.R);s.T=empty(s.R);pos(s.T,0,1.44,0);bedroll(s.T,0,.24,0,0x3f6a9a,1.3,.25);s.e=None
        if lan:s.e=empty(s.R);pos(s.e,-.74,1.05,.1);s.lan=lantern4(s.e);pos(s.lan,0,-.62,0)
    def sway(s,t,a=.05,w=6):
        rot(s.T,0,0,a*.6*sin(t*w))
        if s.e:rot(s.e,.3*sin(t*w*.9),0,.2*sin(t*w*1.1))
def goo(n=14,seed=3,c=0xff6fa8,p=None,R0=.5,s=.10):
    """leftovers of jelly stuck on people and floor"""
    R=random.Random(seed);m=_rm('goo',c,.07,emit=.15,alpha=.78);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;G=empty(p);G['o']=1;L=[tball(s*R.uniform(.5,1.5),R0*R.uniform(-1,1),0,R0*R.uniform(-1,1),m,G,(1,.45,1)) for _ in range(n)];return G
def staffs(s,pit=0):LATE.append(lambda t:lie(s['staff'],Matrix.Translation(s['armRH'].matrix_world.translation)))
# ---------------------------------------------------------------- in front of the stone door
NM=('โบ','ต้น','พลอย','โชค','อิน','ก้อง','ฝน','นุ่น','เมฆ')
def ltext(d,x,y,s,size,fill,maxw):
    from PIL import ImageFont
    p='/usr/share/fonts/opentype/tlwg/Loma-Bold.otf';F=ImageFont.truetype(p,size);b=d.textbbox((0,0),s,font=F)
    while b[2]-b[0]>maxw:size-=3;F=ImageFont.truetype(p,size);b=d.textbbox((0,0),s,font=F)
    d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),s,font=F,fill=fill,stroke_width=max(1,size//45),stroke_fill=fill)
PKC=(0x7a4a40,0x4a6478,0x66704a,0x7a6240,0x5c5678,0x466a62,0x744858,0x505c68,0x6e563e)
def onepack(i,p=None,cross=1,s=1.18):
    G=empty(p);G.scale=(s,)*3;m=pbr('pq%d'%i,'rough_linen',.7,PKC[i],nor=1.7,val=1.15);dk=_rm('pks',0x4a3020,.7);tb(.62,.78,.34,m,0,-.62,0,.08,G);fp=empty(G);pos(fp,0,-.16,-.16);tb(.64,.30,.38,m,0,-.14,.18,.07,fp);tb(.34,.26,.10,m,0,-.80,.20,.03,G);tb(.10,.10,.06,GD(),0,-.20,.38,.01,fp);[tb(.07,.70,.03,dk,q*.22,-.50,.185,.01,G) for q in(-1,1)];ttube([(-.12,-.18,0),(0,.05,-.02),(.12,-.18,0)],1,dk,G,.03)
    def dq(d,s_=NM[i]):
        d.rectangle([0,0,300,150],fill='#d8c49a');d.rectangle([6,6,294,144],outline='#8a5a2a',width=5);ltext(d,150,72,s_,104,'#4a3420',250)
        if cross:d.line([20,96,280,52],fill='#8a2418',width=8)
    film.card(.46,.23,ptx4('pkn%d%d'%(i,cross),300,150,dq,emit=.12),0,-.555,.262,G);G['flap']=1;return G,fp
def packwall():
    """the same wall the viewer saw at the end of EP.3: nine packs, one free hook with his name. origin on the floor, faces +z"""
    G=empty();wl=pbr('pws','medieval_blocks_03',2.6,0xd8d4d8,val=1.15,mix=.35);tb(5.6,9.4,.4,wl,0,4.5,0,.02,G);bm=pbr('chw','dark_wooden_planks',1.0,val=1.5);YR=(5.30,3.86,2.42);S={'G':G,'PK':[]}
    [tb(4.6,.24,.24,bm,0,y+.13,.30,.03,G) for y in YR];tb(1.5,.22,.24,bm,0,1.13,.30,.03,G);[tb(.62,9.4,.5,wl,q*2.35,4.5,.25,.05,G) for q in(-1,1)];[tb(.70,.10,.60,GD(),q*2.35,y,.25,.02,G) for q in(-1,1) for y in(.45,6.35)];SB=empty(G);pos(SB,0,6.28,.34);tb(2.3,.74,.14,bm,0,0,0,.05,SB);[tb(.10,.80,.18,GD(),q*1.10,0,0,.02,SB) for q in(-1,1)]
    def ds(d):d.rectangle([0,0,900,280],fill='#4a2a14');[d.line([0,y,900,y+6],fill='#5c3719',width=4) for y in range(20,280,34)];ltext(d,454,146,'ผู้แบก',210,'#1c0c04',820);ltext(d,450,140,'ผู้แบก',210,'#ffd98a',820)
    film.card(1.96,.61,ptx4('sgbk',900,280,ds,emit=.22),0,0,.075,SB)
    for i,(x,y) in enumerate([(-1.18+1.18*i,y-.02) for y in YR for i in range(3)]+[(0,.98)]):
        tb(.07,.09,.26,GD(),x,y+.06,.50,.015,G)
        if i<9:g,fp=onepack(i,G);pos(g,x,y,.62);S['PK'].append((g,fp))
    def dn(d):d.rectangle([0,0,360,200],fill='#e8d4a8');d.rectangle([8,8,352,192],outline='#8a5a2a',width=7);ltext(d,180,94,'เรน',150,'#5a2a10',300)
    T=S['TAG']=empty(G);pos(T,0,.70,.68);film.card(.66,.37,ptx4('hkren',360,200,dn,emit=.25),0,-.18,0,T);ttube([(-.16,0,0),(0,.30,-.05),(.16,0,0)],1,_rm('str2',0x6a4420,.8),T,.018);S['c']=candle(.70,.80,.30,y=.36,p=G);tb(.56,.36,.56,bm,.74,.18,.80,.03,G)
    def tick(t,a=1):
        for i,(g,fp) in enumerate(S['PK']):rot(g,0,0,.035*a*sin(t*1.7+i*1.3))
        rot(T,.05*sin(t*1.6),.30*sin(t*1.9),.10*sin(t*2.3));S['c'](.40,1,t)
    S['tick']=tick;return S
GDZ=-9.0
def glyph(word):
    """the sentence on the door: two holes that only he can read"""
    def d(dr):
        dr.rectangle([0,0,1200,900],fill='#000000');c='#b88cff';ltext(dr,600,150,'ผู้แบก',190,c,1000)
        if word:ltext(dr,360,410,'หนึ่ง',190,'#fff2c0',420);ltext(dr,860,410,'คน',190,c,420);ltext(dr,300,690,'แลก',150,c,300);ltext(dr,660,690,'หนึ่ง',170,'#fff2c0',330);ltext(dr,980,690,'ทาง',150,c,260)
        else:
            for x,y in((360,410),(660,690)):dr.rounded_rectangle([x-150,y-84,x+150,y+84],30,outline='#6a5a9a',width=10);[dr.line([x-120+i*48,y+60,x-84+i*48,y-60],fill='#4a3f70',width=8) for i in range(6)]
            ltext(dr,860,410,'คน',190,c,420);ltext(dr,300,690,'แลก',150,c,300);ltext(dr,980,690,'ทาง',150,c,260)
    return d
def litcard(w,h,name,draw,e=3.0,p=None):
    """only the drawn strokes glow, the black part is see-through"""
    from PIL import Image,ImageDraw
    P=D+'ep04/tex_%s.png'%name;im=Image.new('RGB',(1200,900));draw(ImageDraw.Draw(im));q=P+'.%d.png'%os.getpid();im.save(q);os.replace(q,P);m=bpy.data.materials.new('lit'+name);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(P);g=t.nodes.new('ShaderNodeSeparateColor');mx=t.nodes.new('ShaderNodeMath');mx.operation='MAXIMUM';L=t.links.new;L(i.outputs[0],g.inputs[0]);L(g.outputs[0],mx.inputs[0]);L(g.outputs[2],mx.inputs[1]);a=t.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';a.use_clamp=True;a.inputs[1].default_value=1.6;L(mx.outputs[0],a.inputs[0]);L(a.outputs[0],b.inputs['Alpha']);L(i.outputs[0],b.inputs['Emission Color']);b.inputs['Base Color'].default_value=(.02,.01,.05,1);b.inputs['Emission Strength'].default_value=e;o=film.card(w,h,m,0,0,0,p);return o,m
def beyond(vm):
    """what waits behind the door: a stone bridge over nothing, rope rails, violet mist far below"""
    def d(dr):
        for y in range(1024):k=y/1023;a=(34,22,74);b=(150,104,232);c=(228,204,255);q=min(1,k/.58);w=max(0,1-abs(k-.60)/.20);e=max(0,(k-.66)/.34);col=tuple(int(((a[i]+(b[i]-a[i])*q**1.5)*(1-w*.8)+c[i]*w*.8)*(1-.62*e)) for i in range(3));dr.line([0,y,1024,y],fill=col)
        R=random.Random(3)
        for lay,cc in enumerate(((112,84,190),(74,54,142),(48,34,104))):
            for q in(-1,1):
                P=[(512+q*512*1.02,0)];x0=512+q*(150+70*lay)
                for i in range(12):P.append((x0+q*R.uniform(0,70)+q*8*abs(i-6)*(1.2),i*1024/11))
                P.append((512+q*512*1.02,1024));dr.polygon(P,fill=cc)
    m=ptx4('bey',1024,1024,d,emit=1.0,rough=1);b=m.node_tree.nodes['Principled BSDF'];G=empty();film.card(26,26,m,0,5.2,GDZ-27,G);st=pbr('brg','medieval_blocks_03',1.6,0xb0a0c8,val=1.1,nor=1.6);R=random.Random(6);rp=_rm('rpe2',0x9a7a58,.9)
    for i in range(20):tb(R.uniform(2.3,2.7),.34,1.02,st,R.uniform(-.06,.06),-.20+.19*i+R.uniform(-.03,.03),GDZ-1.9-i*1.12,.05,G,R.uniform(-.02,.02),R.uniform(-.04,.04),0)
    for q in(-1,1):
        for i in range(8):prism(6,.11,.09,.49*i-.2,.49*i+1.25,rp,q*1.25,GDZ-1.9-i*2.9,G,.01);tball(.13,q*1.25,.49*i+1.32,GDZ-1.9-i*2.9,_rm('brl4',0xffc070,.3,emit=4),G);ttube([(q*1.25,.49*i+1.15,GDZ-1.9-i*2.9),(q*1.27,.49*i+1.10,GDZ-3.35-i*2.9),(q*1.25,.49*i+1.64,GDZ-4.8-i*2.9)],1,rp,G,.035)
    ag=_rm('fdr2',0xa888f0,.3,emit=.60);[tb(.35,3.4,.4,_rm('fds3',0x3c2c74,.9),q*1.35,3.4+1.7,GDZ-25,.05,G) for q in(-1,1)];tb(3.3,.4,.45,_rm('fds3',0,0),0,8.6,GDZ-25,.05,G);tb(2.3,3.3,.1,ag,0,6.75,GDZ-25.1,0,G)
    vm.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.0;S_=b;return G
def gate(wall=1,amb=.40,lit=1):
    """the hall before the door: stone floor, pillars, violet flames. the packs hang on the left wall"""
    wetness(0);env('gruntowa-meadow-after',amb,1.0,tint=(.90,.88,1.0),cam=.02);S={};st=pbr('gst','medieval_blocks_03',2.8,0xbcb6c2,val=1.15,world=1,mix=.42);st2=pbr('gs2','medieval_blocks_03',1.9,0xd4cbd0,val=1.20,world=1,mix=.40);fl=pbr('gfl','cobblestone_floor_04',2.8,0xc4bcc4,world=1,val=1.15,mix=.22,nor=1.5);g=GD();sl=pbr('gsl','rock_wall_10',3.0,0xa89cc8,val=1.35,mix=.45)
    tb(26,.2,40,fl,0,-.1,0,0)
    for s in(-1,1):tb(.8,22,34,st,s*8.4,11,0,.05);[(prism(8,.95,.85,0,13.4,st2,s*6.2,z,None,.05,PI/8),prism(8,1.25,1.05,0,.8,st2,s*6.2,z,None,.05,PI/8),prism(8,1.0,1.0,.8,.95,g,s*6.2,z,None,.02,PI/8),prism(8,1.0,1.0,7.6,7.75,g,s*6.2,z,None,.02,PI/8)) for z in(-6.5,-.5,5.5,11.5)]
    [tb(10.2,24,.8,st,q*8.1,12,GDZ-.9,.03) for q in(-1,1)];tb(6.1,14.2,.8,st,0,16.9,GDZ-.9,.03);tb(26,.6,40,_rm('ceil',0x2a2c52,.95,emit=.12),0,20,0,0);[tb(18,.9,1.0,st2,0,13.6,z,.1) for z in(-6.5,-.5,5.5)];[rayc(x,z,w,17,r,'ray2',0xc8c0ff,e_) for x,z,w,r,e_ in((-4.6,-5.5,4.5,.16,.20),(4.2,-3.0,5,-.18,.18))];mist(-7.6,20,5,.10,0xb8a0ff,'mist2')
    fr=pbr('gs2','medieval_blocks_03',1.9);[tb(1.1,10.4,1.5,fr,s*3.55,5.2,GDZ,.08) for s in(-1,1)];tb(8.6,1.5,1.7,fr,0,10.7,GDZ,.10);[tb(1.2,.14,1.6,g,s*3.55,y,GDZ,.02) for s in(-1,1) for y in(1.1,8.9)];tb(8.7,.16,1.8,g,0,10.0,GDZ,.02)
    S['L']=[]
    for q in(-1,1):
        G=empty();pos(G,q*1.52,0,GDZ+.1);tb(3.02,10,.7,sl,0,5,0,.06,G);S['L'].append((G,q));[tb(2.7,.10,.10,_rm('gln',0x3a3054,.7),0,y,.36,.01,G) for y in(.7,9.3)];[tb(.10,8.6,.10,_rm('gln',0,0),x,5,.36,.01,G) for x in(-1.35,1.35)]
        for r,w in((2.45,.10),(2.05,.06)):
            P=[(-q*1.52+r*math.cos(a),6.3+r*math.sin(a),.37) for a in[(-PI/2 if q>0 else PI/2)+i*PI/16 for i in range(17)]];P=[(max(-1.45,min(1.45,x)),y,z) for x,y,z in P];ttube(P,1,_rm('grg',0x9a6aff,.3,emit=1.4),G,w)
        for i in range(6):a=(-PI/2 if q>0 else PI/2)+(i+.5)*PI/6;x,y=-q*1.52+2.25*math.cos(a),6.3+2.25*math.sin(a);tb(.16,.26,.08,_rm('grg',0,0),x,y,.38,.02,G,rz=a)
    S['ring']=_rm('grg',0,0);S['txt']=[]
    for w_ in(0,1):E_=empty();pos(E_,0,6.3,GDZ+.50);o,m=litcard(4.0,3.0,'dr%d'%w_,glyph(w_),2.6,E_);S['txt'].append((E_,m))
    hide(S['txt'][1][0]);vm=S['vm']=_rm('gvm',0xa070ff,.5,emit=0);S['beyond']=beyond(vm);S['bl']=LAY(rl((0,4.5,GDZ+.9),(0,2,GDZ+9),0,(.66,.42,1),4.5,7.5));S['fl']=[]
    for s in(-1,1):
        for z in(-5.2,2.6):
            wm=z>0;VF=_rm('wfl',0xffa03c,.4,emit=5) if wm else _rm('vfl',0x9a60ff,.4,emit=5);VF2=_rm('wfl2',0xfff0c0,.4,emit=9) if wm else _rm('vfl2',0xf0dcff,.4,emit=9);G=empty();pos(G,s*4.55,0,z);prism(8,.42,.30,0,.35,fr,0,0,G,.03);prism(8,.12,.12,.35,1.9,_rm('gir2',0x3a3e4a,.4,metal=.7),0,0,G,.01);prism(10,.24,.52,1.9,2.3,_rm('gir',0x565c6a,.34,metal=.75),0,0,G,.02);F=empty(G);pos(F,0,2.28,0);prism(7,.34,.40,0,.28,VF,0,0,F,0);prism(7,.40,.03,.28,1.15,VF,0,0,F,0);prism(7,.20,.24,.05,.25,VF2,0,0,F,0);prism(7,.24,.02,.25,.75,VF2,0,0,F,0);S['fl'].append((F,s*z));S.setdefault('FG',[]).append(G);lit and LAY(rl((s*3.9,3.1,z+.4),(0,1.5,z+1),95 if wm else 62,(1,.66,.32) if wm else (.70,.46,1),.8))
    for s in(-1,1):tb(.06,4.6,1.5,pbr('gbn','rough_linen',.9,0x5a3f96,nor=1.8),s*7.92,6.0,2.6,.01);tb(.10,.12,1.7,g,s*7.90,8.32,2.6,.02)
    if wall:S['W']=packwall();pos(S['W']['G'],-7.7,0,-3.5);rot(S['W']['G'],0,PI/2,0)
    LAY(rl((2.5,13.5,4),(0,1,2),460,(.70,.82,1),4,5));S['sp']=blocky.Cubes(50,6,6,(0xc8a8ff,0xffe2a0),5,.035,6);R=random.Random(9)
    [tb(R.uniform(.3,.9),R.uniform(.25,.6),R.uniform(.3,.8),st2,R.choice((-1,1))*R.uniform(4.8,7.4),.2,R.uniform(-8,10),.07,None,R.uniform(-.4,.4),R.uniform(0,3),0) for _ in range(16)];[sprig(R.choice((-1,1))*R.uniform(4.6,7.3),R.uniform(-7.5,9),5,(1,0)[i%2],i+3,.9) for i in range(9)]
    def tick(t,z=2):
        for F,p in S['fl']:F.scale=(1+.10*sin(t*9+p),1+.10*sin(t*8+p),1+.20*sin(t*11+p*2)+.08*sin(t*19+p))
        S['sp'].tick(t*.5,0,.1,z,.5);S.get('W') and S['W']['tick'](t)
    def set_(op=0,word=0,tx=1,ring=1.4,glow=0):
        for G,q in S['L']:pos(G,q*(1.52+2.6*op),0,GDZ+.1-.02)
        for i,(E_,m) in enumerate(S['txt']):hide(E_,i!=word or tx<.02);m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*tx
        em(S['ring'],ring);em(vm,1.15*glow);S['bl'].data.energy=620*glow
    S['tick']=tick;S['set']=set_;set_();return S
__all__=[k for k in globals() if not k.startswith('__')]
