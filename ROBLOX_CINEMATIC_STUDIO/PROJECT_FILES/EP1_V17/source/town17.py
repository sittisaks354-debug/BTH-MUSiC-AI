"""Stair Town: timber houses, a gate, giant stairs to the castle, flags, lamps, a level stone, townsfolk with a number over the head. No digit one anywhere."""
from eng import *
import bmesh
FONT_='/tmp/claude-0/s/924393148190/scratchpad/ai/fonts/KanitX.ttf'
LAMPS=[]
def msh(vs,fs,m,p=None,bev=0,smooth=0):
    """vs in stage coords"""
    me=bpy.data.meshes.new('tw');me.from_pydata([(x,-z,y) for x,y,z in vs],[],fs);b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();me.materials.append(m);o=bpy.data.objects.new('tw',me);bpy.context.scene.collection.objects.link(o);o.parent=p
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2;q.limit_method='ANGLE'
    return o
def prism(n,r0,r1,y0,y1,m,x=0,z=0,p=None,bev=.03,a0=0):
    c=lambda r,y:[(x+r*math.cos(a0+2*PI*i/n),y,z+r*math.sin(a0+2*PI*i/n)) for i in range(n)]
    return msh(c(r0,y0)+c(max(r1,1e-3),y1),[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,p,bev)
def lampm(n,c,e):
    m=_rm(n,c,.4,emit=e)
    if (m,e) not in LAMPS:LAMPS.append((m,e))
    return m
def dim(k):
    for m,e in LAMPS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e*k
def house(x,z,ry,w=5.2,d=5,h1=3.2,h2=3.2,wall=0xe9d9b8,roof=0xa8482f,seed=1,sign=None):
    R=random.Random(seed);G=empty();pos(G,x,0,z);rot(G,0,ry,0);st=pbr('hst','medieval_blocks_03',2.2,val=1.15);pl=pbr('hpl%x'%wall,'white_plaster_02',2.6,wall,nor=1.4);wd=pbr('hwd','dark_wooden_planks',1.4,val=1.35);rf=pbr('hrf%x'%roof,'corrugated_iron_02',1.1,roof,nor=2.2);dk=pbr('hdr','weathered_brown_planks',1.5,val=1.1);W2=w+.6;D2=d+.6;y1=h1+h2;gl=lampm('hwin',0xffd08a,1.5)
    tb(w,h1,d,st,0,h1/2,0,.05,G);tb(W2,h2,D2,pl,0,h1+h2/2,0,.03,G);f=D2/2
    for q in(-1,-.34,.34,1):tb(.24,h2,.16,wd,q*(W2/2-.12),h1+h2/2,f+.03,.02,G)
    for y in(h1+.13,h1+h2*.36,y1-.1):tb(W2+.1,.24,.2,wd,0,y,f+.04,.02,G)
    for s in(-1,1):
        tb(.2,h2*.34,.14,wd,s*(W2*.41),h1+h2*.19,f+.02,.01,G,rz=s*.55)
        for q in(-1,0,1):tb(.16,h2,.22,wd,s*(W2/2+.03),h1+h2/2,q*(D2/2-.12),.02,G)
        for k in range(5):tb(.2,.26,.6,wd,-W2/2+.3+k*(W2-.6)/4,h1-.06,f-.1,.02,G)
    rh=W2*.46;ov=.55;a=math.atan2(rh,W2/2);L=math.hypot(rh,W2/2)+ov
    msh([(-W2/2,y1,f),(W2/2,y1,f),(0,y1+rh,f),(-W2/2,y1,-f),(W2/2,y1,-f),(0,y1+rh,-f)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],pl,G)
    for s in(-1,1):
        cx=s*(W2/4+ov*.5*math.cos(a));cy=y1+rh/2-ov*.5*math.sin(a)+.12
        tb(L,.16,D2+1.1,rf,cx,cy,0,.03,G,rz=-s*a)
        for k in range(6):e=-L/2+.18+k*(L-.2)/5.4;tb(.34,.10,D2+1.16,rf,cx+s*e*math.cos(a)*1,cy-e*math.sin(a)+.10,0,.03,G,rz=-s*a)
        tb(L,.30,.16,wd,cx,cy-.05,D2/2+.56,.02,G,rz=-s*a)
    tb(.36,.3,D2+1.2,wd,0,y1+rh+.22,0,.04,G);tb(.7,.8,.10,gl,0,y1+rh*.38,f+.02,.01,G);tb(.9,.12,.2,wd,0,y1+rh*.38-.45,f+.05,.02,G);tb(.08,.8,.14,wd,0,y1+rh*.38,f+.05,0,G)
    fl=[_rm('hfl%d'%i,c,.7) for i,c in enumerate((0xe85a6a,0xf2c640,0xf4f0f0,0xb070d0))];lf=_rm('hlf',0x4c8a3a,.8);sh=pbr('hsh%d'%(seed%3),'weathered_brown_planks',1.2,(0x3f6a8a,0x5a8a4a,0x9a4a3a)[seed%3])
    for s in(-1,1):
        X=s*W2*.335*.99;Y=h1+h2*.66;tb(1.0,1.1,.08,gl,X,Y,f+.0,.01,G);[tb(.09,1.1,.16,wd,X+q*.5,Y,f+.06,.01,G) for q in(-1,0,1)];tb(1.0,.08,.14,wd,X,Y,f+.06,.01,G)
        for q in(-1,1):tb(.36,1.14,.09,sh,X+q*.72,Y,f+.10,.02,G,ry=q*.25)
        tb(1.2,.26,.36,wd,X,Y-.72,f+.26,.03,G);multi([((X-.5+i*.125,-(f+.26+R.uniform(-.1,.1)),Y-.52+R.uniform(-.04,.08)),(.16,.16,.16)) for i in range(9)],lf,G,.02);[multi([((X-.5+i*.25+j*.06,-(f+.30+R.uniform(-.1,.12)),Y-.40+R.uniform(-.03,.08)),(.13,.13,.13)) for i in range(5)],fl[(seed+j)%4],G,.02) for j in range(2)]
    f1=d/2;dx=(-1 if seed%2 else 1)*w*.22;tb(1.5,2.5,.16,dk,dx,1.25,f1+.04,.03,G);[tb(.2,2.7,.3,wd,dx+q*.82,1.35,f1+.06,.03,G) for q in(-1,1)];tb(1.95,.26,.34,wd,dx,2.72,f1+.07,.03,G);tball(.07,dx+.5,1.2,f1+.16,_rm('hkn',0xe0b050,.3,metal=1),G);tb(1.8,.2,.7,st,dx,.1,f1+.3,.04,G)
    lx=-dx*.95;tb(1.2,1.2,.1,gl,lx,1.75,f1+.0,.01,G);[tb(.1,1.3,.18,wd,lx+q*.6,1.75,f1+.05,.01,G) for q in(-1,0,1)];[tb(1.3,.1,.18,wd,lx,1.75+q*.6,f1+.05,.01,G) for q in(-1,0,1)]
    L_=lampm('hlamp',0xffb050,7);tb(.08,.08,.6,wd,dx+1.1,2.9,f1+.3,.01,G);tb(.26,.34,.26,L_,dx+1.1,2.6,f1+.55,.03,G);tb(.34,.08,.34,wd,dx+1.1,2.81,f1+.55,.02,G)
    if sign:
        tb(.1,.1,1.3,wd,w*.44,h1+.35,f+.6,.01,G);m=signp(seed,sign);q=tb(1.15,.86,.09,wd,w*.44,h1-.25,f+.75,.03,G);q.rotation_mode='XYZ';q.rotation_euler=(0,0,PI/2)
        for s in(-1,1):film.card(1.0,.72,m,w*.44+s*.056,h1-.25,f+.75,G,ry=s*PI/2)
    return G
def signp(k,t):
    p=D+'v17/tex_sg%d.png'%k
    if not os.path.exists(p):
        from PIL import Image,ImageDraw
        im=Image.new('RGB',(420,300));_sg(ImageDraw.Draw(im),t);im.save(p+'.%d.png'%os.getpid());os.replace(p+'.%d.png'%os.getpid(),p)
    m=bpy.data.materials.new('tsg%d'%k);m.use_nodes=True;n=m.node_tree;i=n.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);n.links.new(i.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color']);return m
def _sg(d,t):
    from PIL import ImageFont
    F=ImageFont.truetype(FONT_,150);d.rectangle([0,0,420,300],fill='#5a3a20');d.rectangle([14,14,406,286],outline='#e8c070',width=8);b=d.textbbox((0,0),t,font=F)
    while b[2]-b[0]>360:F=ImageFont.truetype(FONT_,int(F.size*.9));b=d.textbbox((0,0),t,font=F)
    d.text(((420-b[2]-b[0])/2,(300-b[3]-b[1])/2),t,font=F,fill='#ffe2a0')
def tree(x,z,s=1,seed=1):
    R=random.Random(seed);bk=pbr('trk','weathered_brown_planks',1.0,val=.9);ttube([(x,0,z),(x+.12*s,1.6*s,z),(x-.1*s,2.8*s,z+.1),(x+.2*s,3.7*s,z)],[1,.8,.65,.4],bk,None,.30*s);[ttube([(x,2.3*s,z),(x+q*.7*s,3.1*s,z+w*.5*s),(x+q*1.2*s,3.6*s,z+w*.8*s)],[.6,.45,.2],bk,None,.26*s) for q,w in((-1,.5),(1,-.4),(.4,1))]
    ms=[_rm('sk%d'%i,c,.7) for i,c in enumerate((0xf7a8c4,0xfbc6d8,0xe8829f))]
    for i,m in enumerate(ms):
        B=[]
        for _ in range(int(90)):
            a,b=R.uniform(0,2*PI),R.uniform(-.8,1);r=R.uniform(.55,1)**.5*1.75*s;c=math.sqrt(max(0,1-b*b));q=R.uniform(.26,.52)*s;B.append(((x+r*c*math.cos(a),-(z+r*c*math.sin(a)),4.1*s+r*b*.72),(q,q,q*.8)))
        multi(B,m,None,.03)
def garland(a,b,seed=0,n=13,sag=.9):
    c=[_rm('gf%d'%i,k,.8) for i,k in enumerate((0xd8443a,0xf2c040,0x3f80c0,0xf2ece0,0x4a9a5a))];P=[tuple(lerp(a[k],b[k],i/n)-(sag*4*(i/n)*(1-i/n) if k==1 else 0) for k in range(3)) for i in range(n+1)];ttube(P,1,_rm('grp',0x3a2c22,.9),None,.022)
    for i in range(n):
        p,q=P[i],P[i+1];w=.36;u=V(q)-V(p);u.normalize();m=[(p[k]+q[k])/2 for k in range(3)];o=msh([(m[0]-u.x*w,m[1]-u.y*w,m[2]-u.z*w),(m[0]+u.x*w,m[1]+u.y*w,m[2]+u.z*w),(m[0],m[1]-.62,m[2]+.10*math.sin(i*2+seed))],[(0,1,2)],c[(i+seed)%5])
def stall(x,z,ry,c,seed):
    G=empty();pos(G,x,0,z);rot(G,0,ry,0);wd=pbr('hwd','dark_wooden_planks',1.4);R=random.Random(seed);tb(2.9,.9,1.1,pbr('stw','weathered_brown_planks',1.4,val=1.2),0,.45,0,.03,G);tb(3.1,.12,1.3,wd,0,.95,0,.02,G)
    for s in(-1,1):[tb(.12,2.9 if q<0 else 2.5,.12,wd,s*1.45,(2.9 if q<0 else 2.5)/2,q*.6,.02,G) for q in(-1,1)]
    for i in range(7):tb(3.3/7,.06,1.9,_rm('stA%x'%(c if i%2 else 0xf4eee0),c if i%2 else 0xf4eee0,.85),-1.65+(i+.5)*3.3/7,2.78,.12,.01,G,rx=.24)
    fr=[_rm('sf%d'%i,k,.45) for i,k in enumerate((0xe04a30,0xf0a020,0x78b040,0xa050b0))]
    for k in range(4):bx=-1.05+k*.7;tb(.62,.18,.8,pbr('stb','weathered_brown_planks',.9),bx,1.08,.08,.02,G);multi([((bx+R.uniform(-.22,.22),-(.08+R.uniform(-.3,.3)),1.24+R.uniform(0,.12)),(.17,.17,.16)) for _ in range(13)],fr[(k+seed)%4],G,.04)
def barrel(x,z,h=1):prism(12,.36*h,.36*h,0,1.0*h,pbr('brl','weathered_brown_planks',.8,val=1.1),x,z);[prism(12,.385*h,.385*h,y*h,(y+.07)*h,_rm('bri',0x4a4a52,.4,metal=.8),x,z) for y in(.14,.78)]
def town(stone=1,trees=1,gate=1,sun=3.2,trk=1,gar=(9,3.4,-9.5)):
    wetness(0);env('gruntowa-meadow-after',1.0,1.0,cam=.95);fl=pbr('tfl','cobblestone_floor_04',2.8,world=1,val=1.25);tb(60,.2,90,fl,0,-.1,-10,0)
    l=bpy.data.lights.new('s','SUN');l.energy=sun;l.color=(1,.9,.74);l.angle=.03;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(.85,.3,.6)
    P=[(-9.2,11,0xe9d9b8,0xa8482f,'โคม'),(9.2,11.5,0xd8c4a0,0x3f6a9a,'ยา'),(-9.4,4.2,0xf0e4cc,0x4a7a9a,'ขนมปัง'),(9.4,4.6,0xe6cfa6,0xb0583a,'กิลด์'),(-9.2,-2.8,0xe0c8a8,0x7a4a8a,'ตีดาบ'),(9.2,-2.4,0xf0e6d4,0x4a7a5a,'หนังสือ'),(-9.4,-9.6,0xead6b0,0xa8482f,None),(9.4,-9.4,0xe2ccaa,0x3f6a9a,None)]
    for i,(x,z,w,r,s) in enumerate(P):house(x,z,PI/2 if x<0 else -PI/2,5.4+(i%3)*.4,5.2,3.2,3.0+(i%2)*.5,w,r,i+1,s)
    st=pbr('tst','medieval_blocks_03',2.6,world=1,val=1.25);n0=len(bpy.data.objects)
    for k in range(26):tb(9-.03*k,.42,1.5,st,0,.2+k*.40,-14.5-k*1.15,.04)
    for s in(-1,1):
        for k in range(7):h=1.6+k*1.55;tb(1.3,h,1.3,st,s*5.2,h/2,-14.2-k*4.3,.06);tb(1.5,.25,1.5,st,s*5.2,h+.1,-14.2-k*4.3,.05);tb(.5,.6,.5,lampm('hlamp',0xffb050,7),s*5.2,h+.55,-14.2-k*4.3,.05)
    for i,(x,z,y,r,w) in enumerate(((-9.5,-19,2.0,0x3f6a9a,0xe9d9b8),(9.6,-20,2.4,0xa8482f,0xf0e4cc),(-10,-28,5.0,0x7a4a8a,0xe0c8a8),(10.2,-29,5.4,0x4a7a5a,0xead6b0),(-11,-38,8.4,0xa8482f,0xf0e6d4),(11.2,-39,8.8,0x3f6a9a,0xe2ccaa))):G=house(x,z,PI/2*(1 if x<0 else -1)*.75,5.2,5,3.2,3.2,w,r,i+11);G.location.z=y;tb(9,y+4,9,st,x,y/2-2,z,.1)
    a=set(bpy.data.objects);castle9()
    for o in set(bpy.data.objects)-a:
        if o.parent is None:o.location.z+=9
        for sl in o.material_slots:
            nd=sl.material and sl.material.node_tree and sl.material.node_tree.nodes.get('Principled BSDF')
            if nd and not nd.inputs['Base Color'].is_linked and max(nd.inputs['Base Color'].default_value[:3])<.03:sl.material=lampm('hdoor',0xffa040,1.6)
    for i,z in enumerate(gar):garland((-6.4,6.1+.4*(i%2),z),(6.4,6.4-.3*(i%2),z-.8),i)
    if trees:tree(-5.3,-6.6,1.05,3);tree(5.5,-7.2,1.15,5);tree(5.4,8.3,.9,7);tree(-5.5,7.6,.85,9)
    stall(-5.2,1.0,PI/2,0xd8443a,1);stall(5.2,1.2,-PI/2,0x3f80c0,2);[barrel(*q) for q in((-5.7,3.4),(-5.2,4.1,.85),(5.8,4.0),(5.6,-1.2),(-5.8,-1.6,.9))]
    if gate:
        for s in(-1,1):tb(4.6,8,1.8,st,s*4.7,4,16,.08);prism(8,1.0,.95,0,9.6,st,s*3.1,16.4,None,.05,PI/8);prism(8,1.4,.05,9.6,12.4,pbr('hrfa8482f','corrugated_iron_02',1.1,0xa8482f,nor=2.2),s*3.1,16.4,None,.03,PI/8);tb(.36,.55,.36,lampm('hlamp',0xffb050,7),s*2.35,3.6,17.5,.04)
        tb(7,1.9,1.7,st,0,7.0,16,.06);[tb(.8,.8,1.8,st,-3+i*1.5,8.3,16,.05) for i in range(5)];wd=pbr('hwd','dark_wooden_planks',1.4);[tb(.12,1.2,.12,wd,-2.0+i*.5,5.6,16.6,.02) for i in range(9)]
        ban=pbr('ban','rough_linen',.9,0x5a3f86,nor=2);[tb(1.1,3.0,.06,ban,s*1.2,6.0,17.0,.01) for s in()]
    return measure() if stone else None
# ---------------------------------------------------------------- the level stone
SZ=-4.6
def measure():
    st=pbr('tst','medieval_blocks_03',2.6,world=1);gd=_rm('mgd',0xc88a30,.5,metal=.35);S={}
    prism(8,3.0,2.9,0,.22,st,0,SZ,None,.04,PI/8);prism(8,2.35,2.25,.22,.44,st,0,SZ,None,.04,PI/8);prism(8,1.55,1.35,.44,.95,st,0,SZ,None,.05,PI/8)
    m=bpy.data.materials.new('crys');m.use_nodes=True;t=m.node_tree;L=t.links;N=t.nodes.new;b=t.nodes['Principled BSDF'];co=N('ShaderNodeTexCoord');v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.15;L.new(co.outputs['Object'],v.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=.16;r.inputs[3].default_value=.55;r.inputs[4].default_value=.06;L.new(v.outputs[0],r.inputs[0]);ns=N('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.2;L.new(co.outputs['Object'],ns.inputs['Vector']);a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';L.new(r.outputs[0],a.inputs[0]);a.inputs[1].default_value=1;L.new(ns.outputs[0],a.inputs[2]);g=N('ShaderNodeMath');g.operation='MULTIPLY';L.new(a.outputs[0],g.inputs[0]);g.inputs[1].default_value=1;L.new(g.outputs[0],b.inputs['Emission Strength'])
    b.inputs['Base Color'].default_value=(.02,.10,.17,1);b.inputs['Roughness'].default_value=.12;b.inputs['Coat Weight'].default_value=1;b.inputs['Emission Color'].default_value=(.10,.55,1,1)
    prism(6,.92,1.10,.95,3.7,m,0,SZ,None,.05,0);prism(6,1.10,.42,3.7,5.0,m,0,SZ,None,.05,0);prism(6,.42,.02,5.0,5.45,m,0,SZ,None,.03,0);prism(6,.99,1.01,1.12,1.28,gd,0,SZ,None,.02,0)
    for i,(an,r1,h_,tl) in enumerate(((.15,.40,2.0,.34),(1.05*PI-.2,.44,2.4,.30),(1.45*PI,.36,1.7,.4),(1.75*PI,.30,1.5,.45))):
        c=prism(5,r1*.8,r1,0,h_*.72,m,0,0,None,.03,i);c2=prism(5,r1,.02,h_*.72,h_,m,0,0,c,.03,i);c.location=(1.18*math.cos(an),-(SZ+1.18*math.sin(an)),.80);c.rotation_euler=(tl*math.sin(an),tl*math.cos(an),0)
    for i in range(6):a0=PI/6+i*PI/3;x,z=1.28*math.cos(a0),SZ+1.28*math.sin(a0);tb(.26,1.0,.30,st,x,1.2,z,.04,ry=-a0+PI/2,taper=(.6,.6)) if i!=1 else None
    face=SZ+.92*math.cos(PI/6)+.13;pd=_rm('mpad',0x0e2a40,.25);pd.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.3,.8,1,1)
    tb(.86,.96,.12,gd,0,2.02,face,.05,rx=-.09);tb(.70,.80,.14,pd,0,2.02,face+.012,.04,rx=-.09)
    S.update(m=b,g=g,pd=pd.node_tree.nodes['Principled BSDF'],pad=(0,2.02,face+.10),l=rl((0,2.8,SZ+2.4),(0,2.6,SZ+4),0,(.4,.75,1),1.4),up=rl((0,6.0,SZ),(0,0,SZ+.5),0,(.4,.75,1),2))
    def glow(k,c=(.10,.55,1),pad=0):
        g.inputs[1].default_value=k;b.inputs['Emission Color'].default_value=(*c,1);S['pd'].inputs['Emission Strength'].default_value=pad;S['pd'].inputs['Emission Color'].default_value=(*[min(1,q*1.4+.15) for q in c],1);b.inputs['Base Color'].default_value=(.02,.10,.17,1) if k>.1 and not S.get('dk') else (.015,.02,.03,1)
        for o,e in((S['l'],130),(S['up'],100)):o.data.energy=e*k;o.data.color=c
    for o in(S['l'],S['up']):o.visible_glossy=False
    S['glow']=glow;glow(.6);return S
# ---------------------------------------------------------------- numbers
def txt(s,c,size=.62,e=2.2,ol=1):
    G=empty();f=bpy.data.fonts.load(FONT_,check_existing=True)
    for k,(m,off,ext,dy) in enumerate(((_rm('nt%x'%c,c,.4,emit=e),0,.035,0),(_rm('ntb',0x0a0c18,.7),.022*size/.62,.02,.05))[:1+ol]):
        d=bpy.data.curves.new('num','FONT');d.body=s;d.font=f;d.size=size;d.align_x='CENTER';d.align_y='CENTER';d.extrude=ext;d.offset=off;d.resolution_u=4;d.materials.append(m);o=bpy.data.objects.new('num',d);bpy.context.scene.collection.objects.link(o);o.parent=G;o.rotation_euler=(PI/2,0,0);o.location=(0,dy,0);o.visible_shadow=False
    return G
def colr(s):
    v=abs(int(s));return 0xb060ff if s=='-0' else 0xff4a4a if v==0 else 0xf4f6ff if v<9 else 0x7ad8ff if v<50 else 0x7af0a0 if v<80 else 0xffc840
class Tag:
    """number floating over a head, always turned to the lens"""
    def __init__(s,J,vals,up=1.32,size=.62):
        s.J=J;s.T=[txt(v,colr(v),size) for v in vals];s.i=0;s.k=1;s.up=up;s.ph=len(LATE)*1.3;LATE.append(s.tk)
    def show(s,i,k=1):s.i=i;s.k=k
    def tk(s,t):
        M=s.J['head'].matrix_world;p=(M.translation if s.J else V())+V((0,0,s.up+.03*math.sin(t*2.1+s.ph)));c=rig.CAM.matrix_world.translation
        for i,G in enumerate(s.T):on=i==s.i and s.k>.02;hide(G,not on);G.location=p;G.rotation_euler=(0,0,math.atan2(c.x-p.x,-(c.y-p.y)));G.scale=(max(s.k,.01),)*3
def bigtxt(s,x,y,z,c=None,size=1.5,e=3):
    G=txt(s,c or colr(s),size,e);pos(G,x,y,z)
    def st(k,x_=0):
        hide(G,k<.02);G.scale=(max(k,.01),)*3;G.location.x=x+x_;c_=rig.CAM.matrix_world.translation if rig.CAM else None
        if c_:G.rotation_euler=(0,0,math.atan2(c_.x-G.location.x,-(c_.y-G.location.y)))
    return st
# ---------------------------------------------------------------- townsfolk
FO=dict(rich=dict(k='MC',hair=0x3a2415,style='side',shirt=0x8c2f3c,trim=0xd0a040,pants=0x33283a,belt=1,shoe=0x3a2418,eye=0x5a3a1c),
 maid=dict(k='NC',hair=0xd0a24a,style='bun',shirt=0x4a68a8,trim=0x2c3e68,pants=0x3a3f58,apron=0xf0e6d6,shoe=0x5a3f2e,eye=0x3a6aa0),
 smith=dict(k='CC',hair=0x3a2a22,style='messy',shirt=0x6a707e,trim=0x3f4450,pants=0x40362e,apron=0x7a4a2c,belt=1,shoe=0x33261e,skin=0xc98a5c,eye=0x3a2a1c),
 girl=dict(k='RC',hair=0x33203f,style='bun',shirt=0xb8608a,trim=0x7a3a5c,pants=0x54405e,shoe=0x5a3040,eye=0x6a3a8a),
 man=dict(k='KC',hair=0x9a5424,style='side',shirt=0x3f7d52,trim=0x28503a,pants=0x4a3f34,belt=1,buttons=1,shoe=0x4a3222,eye=0x3a6a3a),
 kid=dict(k='CN',hair=0x7a4a22,style='messy',shirt=0xd8a030,trim=0x9a6a1c,pants=0x3f5a86,shoe=0xb04a3a,eye=0x4a7a3a),
 guard=dict(k='RN',hair=0x5a5a66,style='messy',shirt=0x4a5a86,trim=0xc8a24a,pants=0x2f3448,belt=1,shoe=0x2a2430,skin=0xe0a070,eye=0x4a5a7a),
 bo=dict(k='KN',hair=0xe6e4de,style='side',shirt=0x86704c,trim=0x5c4a30,pants=0x4f4a40,belt=1,shoe=0x4a3626,skin=0xe8a87c,eye=0x5a4a3a))
SC=dict(rich=(1.13,1.13,1.0),kid=(.66,.66,.66),guard=(1.03,1.03,1.06),bo=(.96,.96,.94))
def folk(n,lv=None):
    blocky.OUT.update({n:FO[n]});J=person(FO[n]);J['n']=n;J['root'].scale=SC.get(n,(1,1,1))
    if n=='bo':
        for o in J['_hair']:o.scale=(1,1,.81)
        w=_rm('brd',0xeeece6,.8);H=J['head'];R=random.Random(2);multi([((x*.13,-.50-.03*(i%2),.10-.085*i-.03*abs(x)),(.15,.10,.17)) for i in range(3) for x in range(-3+i,4-i)],w,H,.03);multi([((q*.10,-.52,.255),(.17,.07,.07)) for q in(-1,1)],w,H,.025)
    if lv:J['tag']=Tag(J,[lv] if isinstance(lv,str) else lv,up=1.32 if n!='kid' else .95,size=.62 if n!='kid' else .5)
    return J
def fst(J,x,z,yaw,lead=.1,y=0):
    s=J['root'].scale[2];pos(J['root'],x,y-.03,z);rot(J['root'],0,yaw,0)
    w=.27*s
    for sd,q in(('R',-1),('L',1)):foot(J,sd,(x+q*w*math.cos(yaw)+lead*s*q*math.sin(yaw),y-.23*(1-s),z-q*w*math.sin(yaw)+lead*s*q*math.cos(yaw)),yaw)
def mlook(J,nob=0,**k):fc(J,None,J['_ph']*.61,nob,**{**dict(eye=1,smile=.4),**k})
def laugh(J,t,ph=0,k=1,point=None):
    """whole-body laugh: chest pumps, head thrown back, mouth never closes the same way twice"""
    h=sin(t*15+ph);a=.5+.5*sin(t*2.2+ph);pose(J,torso=((-.10+.14*a)*k+.045*h*k,.10*sin(t*1.7+ph),.05*sin(t*2.6+ph)),head=((-.20+.22*a)*k+.06*h*k,.08*sin(t*2+ph),.09*sin(t*2.3+ph)*k));mlook(J,eye=.2 if a>.55 else .85,smile=1.15,brow=-.35,browY=.7,mouth=(.55+.30*h)*k)
    if point:hand(J,'R',point,(.4,-1,-.2));hand(J,'L',T_(J,.16,.34+.02*h,.56),(.7,-1,-.2))
def T_(J,x,y,z,n='torso'):return lambda:J[n].matrix_world@V((x,-z,y))
def hat17():
    G=empty();fe=pbr('htf','polar_fleece',.4,0x7a5230,nor=2.4);bd=_rm('htb',0x2c4a6a,.7);prism(14,.66,.70,0,.07,fe,0,0,G,.03);prism(14,.46,.40,.05,.44,fe,0,0,G,.05);prism(14,.475,.465,.07,.17,bd,0,0,G,.01);tb(.05,.26,.10,_rm('htq',0xf4f0e0,.7),.44,.28,.05,.01,G,rz=-.3);return G
def dissolver(J):
    """turns a body to light from the soles up; returns set(height)"""
    V_=[];done={}
    def walk_(o):
        yield o
        for c in o.children:yield from walk_(c)
    for o in walk_(J['root']):
        if o.type not in('MESH','CURVE'):continue
        for i,m in enumerate(o.data.materials):
            if m is None or m.name.endswith('_dz'):continue
            if m.name not in done:
                q=m.copy();q.name=m.name+'_dz';t=q.node_tree;L=t.links;N=t.nodes.new;out=[x for x in t.nodes if x.type=='OUTPUT_MATERIAL'][0];src=out.inputs[0].links[0].from_socket;ge=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L.new(ge.outputs['Position'],sp.inputs[0]);ns=N('ShaderNodeTexVoronoi');ns.inputs['Scale'].default_value=7;L.new(ge.outputs['Position'],ns.inputs['Vector']);sc=N('ShaderNodeSeparateColor');L.new(ns.outputs['Color'],sc.inputs[0])
                a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';L.new(sc.outputs[0],a.inputs[0]);a.inputs[1].default_value=.55;L.new(sp.outputs[2],a.inputs[2]);h=N('ShaderNodeValue');h.outputs[0].default_value=-9;s=N('ShaderNodeMath');s.operation='SUBTRACT';L.new(a.outputs[0],s.inputs[0]);L.new(h.outputs[0],s.inputs[1]);g=N('ShaderNodeMath');g.operation='GREATER_THAN';L.new(s.outputs[0],g.inputs[0]);g.inputs[1].default_value=0;e=N('ShaderNodeMath');e.operation='LESS_THAN';L.new(s.outputs[0],e.inputs[0]);e.inputs[1].default_value=.13
                em=N('ShaderNodeEmission');em.inputs[0].default_value=(1,.72,.35,1);em.inputs[1].default_value=5;m1=N('ShaderNodeMixShader');L.new(e.outputs[0],m1.inputs[0]);L.new(src,m1.inputs[1]);L.new(em.outputs[0],m1.inputs[2]);tr=N('ShaderNodeBsdfTransparent');m2=N('ShaderNodeMixShader');L.new(g.outputs[0],m2.inputs[0]);L.new(tr.outputs[0],m2.inputs[1]);L.new(m1.outputs[0],m2.inputs[2]);L.new(m2.outputs[0],out.inputs[0]);done[m.name]=q;V_.append(h)
            o.data.materials[i]=done[m.name]
    def st(h):
        for v in V_:v.outputs[0].default_value=h
    return st
__all__=[k for k in globals() if not k.startswith('__')]
