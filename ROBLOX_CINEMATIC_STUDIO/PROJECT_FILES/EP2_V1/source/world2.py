"""EP.2 sets and people: porters' depot, guild hall, the broken first stair, the guild clerk, the girl with the lollipop, the hero. No digit one anywhere in town."""
import os
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v17')
import shots17
from shots17 import *
from town17 import *
import shots as SM
from PIL import ImageFont
KF=lambda s:ImageFont.truetype(FONT_,s)
WD=lambda:pbr('hwd','dark_wooden_planks',1.4,val=1.35)
def ptex(n,w,h,f,emit=0,rough=.7):
    """painted card texture kept in this episode's folder"""
    from PIL import Image,ImageDraw
    p=D+'ep02/tex_%s.png'%n
    im=Image.new('RGB',(w,h));f(ImageDraw.Draw(im));q=p+'.%d.png'%os.getpid();im.save(q);os.replace(q,p)
    m=bpy.data.materials.new('px'+n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);t.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if emit:t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
def ctext(d,x,y,s,size,fill,maxw=None):
    F=KF(size);b=d.textbbox((0,0),s,font=F)
    while maxw and b[2]-b[0]>maxw:size-=3;F=KF(size);b=d.textbbox((0,0),s,font=F)
    d.text((x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),s,font=F,fill=fill)
# ------------------------------------------------------------ props
def bowl(x,y,z,p=None,full=1,s=1):
    G=empty(p);pos(G,x,y,z);G.scale=(s,)*3;c=_rm('bwl',0xf2ead8,.35);b=_rm('bwb',0x2f5fa0,.4);prism(16,.10,.12,0,.05,c,0,0,G,.01);prism(16,.13,.27,.05,.21,c,0,0,G,.012);prism(16,.262,.274,.165,.195,b,0,0,G,.004)
    if full:R=random.Random(int(abs(x*7+z*13)*10)+3);multi([((R.uniform(-.17,.17),R.uniform(-.17,.17),.20+R.uniform(0,.08)),(.06,.045,.045)) for _ in range(70)],_rm('rice',0xfffaf0,.6),G,.012);tball(.2,0,.17,0,_rm('rice',0,0),G,(1,.55,1));multi([((.05,-.03,.315),(.10,.08,.03)),((-.05,.05,.31),(.07,.07,.03))],_rm('ume',0xd8433a,.5),G,.01)
    return G
def lantern(x,y,z,s=1,rope=1.6,e=9,key=70):
    G=empty();pos(G,x,y,z);G.scale=(s,)*3;wd=WD();L=lampm('dlamp',0xff9238,e);tb(.34,.46,.34,L,0,0,0,.05,G);tb(.46,.07,.46,wd,0,.27,0,.02,G);tb(.46,.07,.46,wd,0,-.27,0,.02,G);[tb(.05,.5,.05,wd,a*.19,0,b*.19,.01,G) for a in(-1,1) for b in(-1,1)];tb(.22,.10,.22,wd,0,.35,0,.02,G);ttube([(0,.4,0),(0,.4+rope,0)],1,_rm('rpe',0x8a6a3c,.9),G,.018)
    if key:l=rl((x,y-.35,z),(x,0,z),key,(1,.60,.28),.6);l.visible_glossy=False
    return G
def crate(x,y,z,q,ry=0,p=None):
    G=empty(p);pos(G,x,y,z);rot(G,0,ry,0);a=pbr('stw','weathered_brown_planks',1.4,val=1.2);b=WD();tb(q,q,q,a,0,q/2,0,.02,G)
    for k in(-1,1):
        tb(q*1.05,q*.13,q*1.05,b,0,q/2+k*q*.43,0,.015,G)
        for w in(-1,1):tb(q*.13,q*.86,q*.13,b,k*q*.475,q/2,w*q*.475,.012,G)
    return G
PCL=(0xc49a63,0xb0824c,0xd8b684,0x9a7a58)
def parcels(L,seed=1,p=None):
    """L: (x,y,z,w,h,d). brown boxes with string and a paper tag"""
    R=random.Random(seed);A=[[] for _ in PCL];S=[];Tg=[]
    for x,y,z,w,h,d in L:
        A[R.randrange(4)].append(((x,-z,y+h/2),(w,d,h)));S+=[((x,-z,y+h/2),(.035,d+.012,h+.012)),((x,-z,y+h/2),(w+.012,.035,h+.012))];Tg.append(((x+w*.24,-(z+d/2+.012),y+h*.62),(w*.30,.012,h*.26)))
    for a,c in zip(A,PCL):
        if a:multi(a,_rm('pcl%x'%c,c,.8),p,.02)
    multi(S,_rm('str',0x6e4a26,.9),p,.004);multi(Tg,_rm('ptg',0xf4ecd8,.85),p,.003)
def sack(x,z,s=1,c=0xb89a6a):
    m=pbr('sck','rough_linen',.8,c,nor=2);G=empty();pos(G,x,0,z);G.scale=(s,)*3;prism(9,.42,.50,0,.40,m,0,0,G,.10);prism(9,.50,.20,.40,.82,m,0,0,G,.10);prism(9,.10,.22,.84,1.02,m,0,0,G,.03);prism(9,.13,.13,.80,.86,_rm('rpe',0x8a6a3c,.9),0,0,G,.01);return G
def cup2(p=None):
    G=empty(p);g=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);g2=_rm('cgold2',0xb87a1e,.3,metal=1);prism(16,.24,.20,0,.05,g,0,0,G,.012);prism(16,.16,.06,.05,.15,g,0,0,G,.01);prism(12,.05,.05,.15,.34,g2,0,0,G,.01);prism(12,.09,.09,.22,.27,g,0,0,G,.01);prism(16,.08,.25,.34,.50,g,0,0,G,.012);prism(16,.25,.29,.50,.80,g,0,0,G,.012);prism(16,.30,.30,.76,.82,g2,0,0,G,.008);prism(16,.25,.25,.815,.822,_rm('wine',0x6a1626,.1),0,0,G,0)
    for i in range(6):a=i*PI/3;tb(.09,.11,.05,_rm('cgem%d'%(i%2),(0x3f8cff,0xff4060)[i%2],.1,emit=.6),.285*math.sin(a),.64,.285*math.cos(a),.015,G,ry=a)
    return G
def slip(p=None,s=1):
    """the undelivered note. rule 109: the name is only readable in the insert"""
    def dr(d):
        d.rectangle([0,0,420,560],fill='#efe6cf');d.rectangle([14,14,406,546],outline='#7a30d0',width=7);d.line([30,250,390,250],fill='#b9a88a',width=4);ctext(d,210,140,'ค้างส่ง',120,'#5a1fb0',350);ctext(d,210,300,'ผู้รับ',56,'#5a4a3a');ctext(d,210,410,'นที',150,'#1c1420',350)
        for i in range(14):d.rectangle([40+i*25,500,40+i*25+(6 if i%3 else 12),534],fill='#3a2a3a')
    G=empty(p);m=ptex('slip',420,560,dr,emit=.12);film.card(.42*s,.56*s,m,0,0,.006,G);tb(.42*s,.56*s,.008,_rm('slb',0xe6dcc4,.85),0,0,0,.001,G);return G
# ------------------------------------------------------------ depot
def depot(out=1,tz=0,lu=0):
    wetness(0);env('gruntowa-meadow-after',.55,1.0,cam=.80,tint=(1.15,.66,.66));wd=WD();st=pbr('tst','medieval_blocks_03',2.6,world=1,val=1.0);pl=pbr('dpl','white_plaster_02',2.6,0xd9b98c,nor=1.4,world=1);fl=pbr('dfl','weathered_brown_planks',2.4,world=1,val=1.05);tb(60,.2,60,pbr('tfl','cobblestone_floor_04',2.8,world=1,val=1.0),0,-.14,-30,0);tb(10.4,.2,17,fl,0,-.1,.5,0)
    for s in(-1,1):
        tb(.5,1.5,17,st,s*5.1,.75,.5,.05);tb(.3,5.2,17,pl,s*5.1,4.1,.5,.02);[tb(.36,6.6,.36,wd,s*4.88,3.3,z,.03) for z in(-6.6,-3.4,-.2,3.0,6.2)];tb(.3,.32,17,wd,s*4.86,3.1,.5,.03);tb(.3,.36,17,wd,s*4.86,5.6,.5,.03)
        tb(3.1,1.5,.5,st,s*3.65,.75,-7.2,.05);tb(3.1,5.2,.3,pl,s*3.65,4.1,-7.2,.02);tb(.40,4.7,.5,wd,s*2.12,2.35,-7.1,.03);tb(3.0,.24,.4,wd,s*3.6,3.1,-7.1,.02)
        G=empty();pos(G,s*2.2,0,-6.9);rot(G,0,-s*1.35,0);tb(2.0,4.3,.14,pbr('hdr','weathered_brown_planks',1.5,val=1.1),s*1.0,2.18,0,.03,G);[tb(1.95,.2,.2,wd,s*1.0,y,.02,.02,G) for y in(.7,2.2,3.7)]
        tb(6.4,.12,17,pbr('drf','dark_wooden_planks',2,val=.6),s*2.9,7.35,.5,.02,rz=-s*.42)
    tb(4.6,1.9,.3,pl,0,5.75,-7.2,.02);tb(10,2.2,.3,pbr('drf','dark_wooden_planks',2,val=.6),0,7.7,-7.3,.02);tb(5.0,.42,.55,wd,0,4.6,-7.05,.04)
    for z in(-6.2,-3.0,.2,3.4,6.6):tb(10,.36,.34,wd,0,5.75,z,.03);tb(.28,2.0,.28,wd,0,6.8,z,.03);[tb(.22,1.5,.22,wd,q*4.2,5.1,z,.02,rz=q*.75) for q in(-1,1)]
    R=random.Random(4);L=[]
    for s in(-1,1):
        zz=(-5.8,3.6) if s<0 else (-5.8,-2.2);n=int((zz[1]-zz[0])/.62)
        for y in(.35,1.35,2.35,3.35):
            tb(.95,.09,zz[1]-zz[0]+.3,wd,s*4.35,y,sum(zz)/2,.015)
            z=zz[0]
            while z<zz[1]-.3:
                w=R.uniform(.38,.72);h=R.uniform(.28,.72)
                if R.random()>.14:L.append((s*4.30+R.uniform(-.05,.05),y+.045,z+w/2,R.uniform(.45,.7),h,w*.92))
                z+=w+R.uniform(.03,.10)
        for z in zz:tb(.12,3.9,.95,wd,s*4.35,1.95,z,.015) if 0 else [tb(.12,3.7,.12,wd,s*(4.35+q*.42),1.85,z,.01) for q in(-1,1)]
    parcels(L,3)
    for q in((3.9,0,-.7,.95,.2),(4.1,0,.5,.8,-.2),(3.95,.95,-.6,.7,.5),(-3.4,0,-5.4,.9,.15),(-3.3,.9,-5.4,.66,.6)):crate(*q)
    barrel(3.5,-3.3);barrel(4.2,1.7,.95);sack(3.2,-4.6,1.0);sack(3.5,-5.5,1.15);sack(-3.3,4.2,1.05);sack(4.0,2.7,.9)
    # hat pegs: five names, one peg with nothing on it and a plate worn blank
    tb(2.6,.16,.14,wd,3.62,2.62,-6.92,.02)
    for i in range(5):
        x=2.62+i*.50;tb(.07,.07,.22,wd,x,2.66,-6.78,.01);tb(.40,.17,.03,_rm('npl%d'%(i==2),0xe9dcc0 if i!=2 else 0xa89c86,.8),x,2.38,-6.90,.008)
        if i!=2:h=hat17();h.scale=(.42,)*3;pos(h,x,2.60,-6.58);rot(h,1.25,0,0)
    if out:
        house(-3.0,-20,.35,5.0,5,3.0,3.0,0xe9d9b8,0xa8482f,3);house(2.8,-21,-.3,5.0,5,3.0,3.2,0xd8c4a0,0x3f6a9a,4);house(-.2,-30,0,5.4,5,3.2,3.4,0xf0e4cc,0x7a4a8a,6);tree(-2.7,-13,1.05,3);tree(2.9,-13.5,1.1,5);[lantern(x,2.7,-10.5,1,.0,9,0) or tb(.12,3.4,.12,wd,x+.42,1.7,-10.5,.02) for x in(-1.3,1.5)]
        l=bpy.data.lights.new('s','SUN');l.energy=1.6;l.color=(1,.55,.36);l.angle=.05;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(1.05,.25,2.5)
    tw=pbr('dtw','wood_table_worn',1.8,val=1.15);[tb(.56,.13,5.8,tw,x,.98,-.6+tz,.02) for x in(-.58,0,.58)];[tb(.16,.92,.16,wd,a*.68,.46,z+tz,.02) for a in(-1,1) for z in(-3.2,-.6,2.0)];tb(1.5,.12,.12,wd,0,.84,-3.2+tz,.02);tb(1.5,.12,.12,wd,0,.84,2.0+tz,.02)
    tb(.52,.10,5.6,tw,-1.42,.56,-.6+tz,.02);[tb(.42,.5,.12,wd,-1.42,.26,z+tz,.02) for z in(-3.0,-.6,1.8)];tb(.52,.10,3.1,tw,1.42,.56,-2.05+tz,.02);[tb(.42,.5,.12,wd,1.42,.26,z+tz,.02) for z in(-3.2,-.9)]
    for q in((-2.3,4.35+lu,-4.6),(2.2,4.2,-2.4),(-2.35,4.3,.7),(2.3,4.4,3.0)):lantern(*q,1.05,1.3,9,135)
    lantern(0,1.33,-.75+tz,.62,0,9,0)
    return tw
def sit(J,x,z,yaw,seat=.61,fwd=.46,hip=None):
    use(J,x,seat-.94*J['root'].scale[2],z,yaw);s,c=math.sin(yaw),math.cos(yaw);k=J['root'].scale[2]
    for sd,w in(('R',-1),('L',1)):foot(J,sd,(x+w*.27*k*c+fwd*s,0,z-w*.27*k*s+fwd*c),yaw)
# ------------------------------------------------------------ guild hall
def clockface(d):
    d.rectangle([0,0,700,700],fill='#16243c');d.ellipse([10,10,690,690],fill='#dff2ff',outline='#e0a838',width=26);d.ellipse([60,60,640,640],outline='#9cc4e6',width=5)
    for i,s in enumerate(('24','','2','3','4','5','6','7','8','9','20','22')):
        a=i*PI/6;x,y=350+248*math.sin(a),350-248*math.cos(a)
        if s:ctext(d,x,y,s,84,'#1c2c50')
        else:   # the place where something was scraped off
            R=random.Random(6)
            d.ellipse([x-52,y-46,x+52,y+46],fill='#a890d8')
            for _ in range(34):q=R.uniform(-46,36);r=R.uniform(-32,42);d.line([x+q,y+r,x+q+R.uniform(10,30),y+r-R.uniform(10,26)],fill=R.choice(('#6a34b8','#f4f0ff','#8a50d0')),width=6)
def quests(d):
    d.rectangle([0,0,900,1100],fill='#7a5432');R=random.Random(8)
    for i in range(0,900,60):d.line([i,0,i+R.randint(-6,6),1100],fill='#6a4526',width=4)
    for i,(t,n,c) in enumerate((('หาแมว','5','#f6ecd2'),('ยกหิน','24','#efe2c0'),('ล่าสไลม์','36','#f4e6d8'),('คุ้มกัน','58','#e8dcc0'),('เก็บเห็ด','8','#f6ecd2'),('ปราบมังกร','99','#f2d6c4'))):
        x,y=60+(i%2)*410+R.randint(-14,14),50+(i//2)*345+R.randint(-12,12);d.rectangle([x+8,y+10,x+378,y+320],fill='#4e3218');d.rectangle([x,y,x+370,y+310],fill=c);ctext(d,x+185,y+90,t,92,'#4a2a1a',330);d.line([x+40,y+160,x+330,y+160],fill='#b89a70',width=5);ctext(d,x+185,y+230,n,120,'#b03a2a');d.ellipse([x+172,y+4,x+198,y+30],fill='#d8443a')
def crystal(x,y,z,s=1,e=3.5,c=0x74c8ff):
    m=lampm('gcr%x'%c,c,e);G=empty();pos(G,x,y,z);G.scale=(s,)*3;g=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);prism(12,.62,.62,-.04,.06,g,0,0,G,.02);prism(12,.30,.30,.30,.38,g,0,0,G,.02)
    for i in range(6):
        a=i*PI/3;G2=empty(G);pos(G2,.55*math.cos(a),0,.55*math.sin(a));prism(5,.02,.12,-.62,-.30,m,0,0,G2,.01);prism(5,.12,.05,-.30,.16,m,0,0,G2,.01)
    prism(6,.02,.20,-1.05,-.50,m,0,0,G,.01);prism(6,.20,.08,-.50,.30,m,0,0,G,.01);ttube([(0,.3,0),(0,3,0)],1,_rm('rpe2',0xb08a3a,.5),G,.02);return G
def guild(cr=((0,5.0,2.6),(0,5.2,8.4))):
    wetness(0);env('gruntowa-meadow-after',.55,1.0,cam=1.0);wd=WD();st=pbr('gst','medieval_blocks_03',2.4,0xe8dcc8,val=1.25,world=1,mix=.35);pl=pbr('gpl','white_plaster_02',2.6,0xf0dfc0,nor=1.2,world=1);fl=pbr('gfl','monastery_stone_floor',3.2,world=1,val=1.35);g=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);wp=pbr('gwp','wood_table_worn',1.6,val=1.1);tb(14.4,.2,22,fl,0,-.1,3,0);cl=pbr('gcl','rough_linen',1.2,0x5a3f96,nor=1.6);tb(2.9,.03,14,cl,0,.015,6.4,.005);[tb(.12,.035,14,_rm('gtr',0xe0a838,.6),s*1.36,.018,6.4,.003) for s in(-1,1)]
    gl=lampm('gwin',0xc4e8ff,2.6);sk=lampm('gwin2',0x8fd0ff,2.0)
    for s in(-1,1):
        tb(.5,1.3,22,st,s*7.1,.65,3,.05);tb(.3,7.4,22,pl,s*7.1,5,3,.02)
        for z in(-4.6,-.6,3.4,7.4,11.4):
            tb(.4,8,.4,wd,s*6.88,4,z+2,.03);tb(.12,3.6,1.7,gl,s*6.95,3.7,z,.02);[tb(.2,.36,.7,sk,s*6.95,5.65,z+q*.42,.02,rx=q*.5) for q in(-1,1)];[tb(.2,3.8,.09,wd,s*6.86,3.7,z+q,.01) for q in(-.88,0,.88)];[tb(.2,.09,1.8,wd,s*6.86,y,z,.01) for y in(1.9,2.8,3.7,4.6,5.5)];tb(.5,.18,2.1,st,s*6.8,1.8,z,.03)
    for z in(1.6,5.8,10):
        for s in(-1,1):
            x=s*3.9;prism(12,.62,.56,0,.34,st,x,z,None,.04);prism(12,.42,.38,.34,5.3,st,x,z,None,.03);prism(12,.45,.45,.55,.66,g,x,z,None,.01);prism(12,.43,.43,4.6,4.7,g,x,z,None,.01);prism(12,.40,.70,5.3,5.8,st,x,z,None,.04);[tb(.24,1.6,.24,wd,x+q*.75,6.0,z,.02,rz=-q*.75) for q in(-1,1)]
            bn=pbr('gbn','rough_linen',.9,0x3f66b0,nor=2);tb(.70,1.9,.04,bn,x,3.55,z+.47,.01);tb(.80,.08,.10,wd,x,4.52,z+.47,.01);prism(3,.42,.42,-.02,.02,bn,0,0,None,.005).__setattr__('location',(x,-(z+.47),2.56)) if 0 else None;[tb(.165,.11+.11*i,.05,g,x-.16+i*.16,2.82+.055*i,z+.50,.004) for i in range(3)]
        tb(14,.5,.46,wd,0,6.45,z,.04)
    tb(14,.3,22,pbr('drf','dark_wooden_planks',2,val=.75),0,8.3,3,.02);[tb(.4,.4,22,wd,x,7.9,3,.03) for x in(-4.6,-1.5,1.5,4.6)]
    # back wall: pigeonholes full of papers, and the clock
    tb(14.4,8.6,.4,pl,0,4.3,-6.6,.03);W0=8.2;y0,y1=.9,4.1;tb(W0+.3,y1-y0+.2,.12,pbr('gcb','dark_wooden_planks',1.2,val=.7),0,(y0+y1)/2,-6.32,.01);nx,ny=11,5
    for i in range(nx+1):tb(.09,y1-y0+.2,.62,wp,-W0/2+i*W0/nx,(y0+y1)/2,-6.05,.012)
    for j in range(ny+1):tb(W0+.2,.09,.62,wp,0,y0+j*(y1-y0)/ny,-6.05,.012)
    R=random.Random(3);P_=[[] for _ in range(4)]
    for i in range(nx):
        for j in range(ny):
            cx=-W0/2+(i+.5)*W0/nx;cy=y0+j*(y1-y0)/ny+.05
            for k in range(R.randint(1,4)):P_[R.randrange(4)].append(((cx+R.uniform(-.05,.05),6.02+R.uniform(-.1,.06),cy+.05+k*.085),(.52,.44,.065)))
    for q,c in zip(P_,(0xf4ead0,0xe6d4b0,0xd8e4f0,0xf0cfc0)):multi(q,_rm('gpp%x'%c,c,.85),None,.008)
    tb(W0+.8,.26,.9,wd,0,4.32,-6.0,.04);[tb(.34,3.6,.8,wd,s*(W0/2+.26),2.5,-6.0,.04) for s in(-1,1)]
    prism(28,1.30,1.30,0,.16,g,0,0,None,.03).__setattr__('rotation_euler',(PI/2,0,0));o=bpy.context.scene.collection.objects[-1];pos(o,0,5.75,-6.25);cm=ptex('clock',700,700,clockface,emit=.9);me=film.card(2.28,2.28,cm,0,5.75,-6.075)
    HN=[empty(),empty()];[pos(h,0,5.75,-6.05) for h in HN];nv=_rm('chn',0x22305a,.3);tb(.10,.62,.03,nv,0,.27,0,.02,HN[0]);tb(.07,.90,.03,nv,0,.40,.03,.02,HN[1]);rot(HN[0],0,0,1.2);rot(HN[1],0,0,-2.4);prism(10,.10,.10,0,.08,g,0,0,None,.01).__setattr__('rotation_euler',(PI/2,0,0));pos(bpy.context.scene.collection.objects[-1],0,5.75,-6.04)
    # counter
    CZ=-2.6;tb(7.4,1.02,.9,wp,0,.51,CZ,.03);tb(7.8,.13,1.25,wd,0,1.08,CZ,.03);tb(7.5,.18,1.0,wd,0,.09,CZ,.02);tb(7.45,.05,.96,g,0,.985,CZ,.01)
    for i in range(6):tb(1.0,.62,.05,pbr('gcp','dark_wooden_planks',1.0,val=1.2),-3.05+i*1.22,.55,CZ+.46,.02);tb(.10,.80,.07,wd,-3.66+i*1.22,.55,CZ+.47,.01)
    for x,n in((-2.7,9),(-2.2,14),(2.0,18),(2.6,7)):multi([((x+R.uniform(-.03,.03),-(CZ-.05+R.uniform(-.03,.03)),1.16+k*.028),(.46,.60,.024)) for k in range(n)],_rm('gpp%x'%0xf4ead0,0,0),None,.004)
    tb(.34,.06,.34,_rm('inkp',0x7a1f2a,.5),.75,1.17,CZ+.12,.02);prism(14,.17,.10,1.145,1.30,g,3.2,CZ+.1,None,.02);tball(.05,3.2,1.33,CZ+.1,g)
    prism(10,.22,.14,1.145,1.28,g,-1.55,CZ+.05,None,.02);tball(.27,-1.55,1.52,CZ+.05,lampm('orb',0x7fd4ff,1.6))
    bd=ptex('quests',900,1100,quests);tb(2.5,3.0,.14,wd,-5.35,2.55,-1.2,.03,ry=.42);film.card(2.24,2.74,bd,-5.35+.08*math.sin(.42),2.55,-1.2+.08,None,ry=.42);[tb(.16,1.2,.16,wd,-5.35+q*1.0*math.cos(.42),.6,-1.2-q*math.sin(.42),.02) for q in(-1,1)]
    # front wall with an open door
    for s in(-1,1):tb(5.4,8.6,.5,pl,s*4.6,4.3,14,.03);tb(.5,5.2,.7,wd,s*2.0,2.6,13.9,.04)
    tb(4.4,3.6,.5,pl,0,6.9,14,.03);tb(4.8,.5,.8,wd,0,5.2,13.9,.04);tb(40,.2,40,pbr('tfl','cobblestone_floor_04',2.8,world=1,val=1.25),0,-.12,34,0);house(-7,23,PI-.6,5.4,5,3.2,3.0,0xe9d9b8,0xa8482f,3);house(7,24,PI+.6,5.4,5,3.2,3.2,0xd8c4a0,0x3f6a9a,4);tree(0.6,27,1.3,5)
    [crystal(*q,.9) for q in cr]
    for z in(-3.6,1.4,6.4,11):l=rl((-6.6,4.6,z),(0,1.4,z+.4),240,(.80,.92,1),2.2,3.2);l.visible_glossy=False
    for z in(-2,5):l=rl((6.2,4.4,z),(0,1.4,z),150,(1,.80,.55),2.0,2.0);l.visible_glossy=False
    l=rl((0,7.4,-3.2),(0,1.5,-4.4),170,(1,.88,.68),2.0);l.visible_glossy=False
    return HN
EV=float(os.environ.get('EV','.5'))   # how far the evening has gone: 1 = the pale afternoon of the first tests
# ------------------------------------------------------------ central stair with its first step gone
def stairs2(evening=1):
    town(stone=0,gar=(-9.5,));st=pbr('tst','medieval_blocks_03',2.6,world=1);s0=[o for o in bpy.data.objects if o.type=='MESH' and o.parent is None and abs(o.location.y-14.5)<.05 and abs(o.location.z-.2)<.03 and abs(o.location.x)<.01];[hide(o) for o in s0];Z=-14.0
    dk=_rm('pit',0x07050c,.95);tb(4.0,.02,1.42,dk,0,.004,Z-.02,0);tb(3.7,.40,.03,_rm('pit2',0x1a1024,.9),0,.20,Z-.64,0);R=random.Random(12);gm=_rm('gap',0xa040ff,.4,emit=5);B=[];C_=[]
    for s in(-1,1):   # broken ends still stand at the walls
        x=4.45
        for w,h in((1.45,.42),(.52,.40),(.42,.35),(.34,.25),(.26,.14)):tb(w,h,1.35-.2*R.random(),st,s*(x-w/2),h/2,Z-.02+R.uniform(-.06,.06),.04,ry=R.uniform(-.06,.06));x-=w
    for _ in range(26):q=R.uniform(.05,.17);B.append(((R.uniform(-1.9,1.9),-(Z+R.uniform(-.5,1.0)),q*.4),(q*1.4,q,q)))
    multi(B,st,None,.02);pts=[(-2.0,0)]
    while pts[-1][0]<1.9:pts.append((pts[-1][0]+R.uniform(.18,.42),R.uniform(-.24,.24)))
    for a,b in zip(pts,pts[1:]):
        L_=math.hypot(b[0]-a[0],b[1]-a[1]);an=math.atan2(-(b[1]-a[1]),b[0]-a[0]);tb(L_*1.1,.02,R.uniform(.06,.10),gm,(a[0]+b[0])/2,.02,Z+(a[1]+b[1])/2,0,ry=an)
        if R.random()<.6:s_=R.uniform(.2,.42);a2=an+R.choice((-1,1))*R.uniform(.7,1.2);tb(s_,.02,.032,gm,b[0]+s_/2*math.cos(a2),.02,Z+b[1]-s_/2*math.sin(a2),0,ry=a2)
    gl=[rl((x,.25,Z+.05),(x,2,Z+.05),16,(.62,.28,1),.9) for x in(-1.8,0,1.8)];[setattr(l,'visible_glossy',False) for l in gl]
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value*=1
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type=='MIX' and n.data_type=='FLOAT':n.inputs[2].default_value*=.78*EV;n.inputs[3].default_value*=.86*(.35+.65*EV)
    if evening:
        for l in bpy.data.lights:
            if l.type=='SUN':l.color=(1,.70,.38) if EV<.9 else (1,.74,.44);l.energy=3.5 if EV<.9 else 2.7
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.data.type=='SUN':o.rotation_euler=(1.05,.30,.75)
        for n in bpy.context.scene.world.node_tree.nodes:
            if n.type=='MIX' and n.data_type=='RGBA':n.inputs[7].default_value=(1.12,.92,.74,1)
    return dict(gm=gm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],l=gl,Z=Z)
# ------------------------------------------------------------ people
FO.update(pam=dict(k='JP',hair=0x3b2350,style='bun',shirt=0xa23a50,trim=0xe0ae48,pants=0x3a2b3c,belt=1,shoe=0x2c1c24,skin=0xe9a880,eye=0x5a2a5a),
 omy=dict(k='OY',hair=0xf07aa6,style='bun',shirt=0xffd45e,trim=0xff8fb4,pants=0xf6f0ea,shoe=0xe0506a,skin=0xf6bb92,eye=0x2f8ac0),
 ald=dict(k='AL',hair=0xf2cf74,style='side',shirt=0xf2f3f8,trim=0xe6b440,pants=0x34406e,shoe=0xe8eaf2,skin=0xf3b98e,eye=0x2f74d0),
 mage=dict(k='MG',hair=0xe8e4f2,style='side',shirt=0x56409a,trim=0xc8a040,pants=0x382c58,belt=1,shoe=0x3a2a44,eye=0x7a4ac0),
 arch=dict(k='AR',hair=0xb8642c,style='messy',shirt=0x4c7a3c,trim=0x7a4a24,pants=0x5a4630,belt=1,shoe=0x4a3020,eye=0x3f7a34),
 kid2=dict(k='K2',hair=0x2a2430,style='messy',shirt=0x3f8fc8,trim=0x235f8c,pants=0x7a5a3a,shoe=0x8a3a2a,eye=0x3a3a5a),
 kid3=dict(k='K3',hair=0xc85a2a,style='bun',shirt=0xe86a7a,trim=0xa83a4a,pants=0x5a4a7a,shoe=0x4a3a6a,eye=0x3a7a5a))
SC.update(pam=(1.10,1.10,.97),omy=(.60,.60,.60),kid2=(.64,.64,.64),kid3=(.60,.60,.60),ald=(1.05,1.05,1.07))
def bx(w,h,d,m,p,x=0,y=0,z=0,r=.02,**k):return tb(w,h,d,m,x,y,z,r,p,**k)
def pam():
    J=folk('pam','47');H=J['head'];g=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);hr=_rm('pen',0xe8b050,.5)
    for s in(-1,1):   # square glasses on a chain
        for a,b,w,h in((0,.145,.36,.032),(0,-.145,.36,.032),(-.175,0,.032,.30),(.175,0,.032,.30)):bx(w,h,.03,g,H,s*.225+a,.44+b,.515,.006)
        bx(.03,.03,.42,g,H,s*.505,.47,.30,.005)
    bx(.10,.03,.03,g,H,0,.47,.52,.006)
    for q,rz in((-.06,.5),(.10,-.35)):bx(.045,.62,.045,hr,H,q,1.42,-.24,.008,rz=rz)
    T=J['torso'];bx(.70,.10,.60,_rm('pcol',0xfff4e2,.8),T,0,1.0,.02,.03,rx=.05);bx(.26,.20,.05,g,T,-.27,.74,.285,.02);ctext_=ptex('pam',260,200,lambda d:(d.rectangle([0,0,260,200],fill='#f0c050'),ctext(d,130,96,'ปั๊ม',120,'#5a2030',230)));film.card(.23,.17,ctext_,-.27,.74,.313,T)
    return J
def stamp(p=None):
    G=empty(p);w=pbr('stmw','dark_wooden_planks',.5,0x8a3a2a);g=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);tb(.36,.12,.30,w,0,.06,0,.02,G);tb(.38,.035,.32,g,0,.13,0,.01,G);prism(12,.05,.05,.14,.36,w,0,0,G,.01);tball(.10,0,.41,0,w,G);return G
def omyim():
    J=folk('omy','9');H=J['head'];hr=_rm('ohr',0xf07aa6,.5);rb=_rm('orb_',0xffffff,.6)
    for s in(-1,1):tball(.27,s*.60,.98,-.05,hr,H,(1,1,1));bx(.10,.26,.20,_rm('orbn',0x5ad0e0,.6),H,s*.46,.88,-.02,.03)
    bk=J['body'];sk=pbr('osk','rough_linen',.7,0xff8fb4,nor=1.2);bx(1.34,.66,1.22,sk,bk,0,.74,0,.04,taper=(.80,.52));bx(1.38,.08,1.26,rb,bk,0,.44,0,.02);[bx(.10,.60,.03,rb,bk,q*.34,.76,.50,.008,rx=-.40) for q in(-1,0,1)];bx(.30,.18,.05,_rm('orbn',0,0),J['torso'],0,.86,.29,.03)
    def dr(d):
        d.rectangle([0,0,500,500],fill='#ff5a8a');c=('#ff4f86','#fff6fa','#ffb43c','#fff6fa')
        for r in range(250,0,-3):
            for k in range(4):a=r*1.9+k*90;d.pieslice([250-r,250-r,250+r,250+r],a,a+90,fill=c[k])
    G=empty();m=ptex('lol',500,500,dr,emit=.15,rough=.2);prism(24,.30,.30,-.05,.05,_rm('lolr',0xff6a98,.2),0,0,G,.03).__setattr__('rotation_euler',(PI/2,0,0))
    n=24;me=bpy.data.meshes.new('ld');me.from_pydata([(.285*math.cos(2*PI*i/n),-.056,.285*math.sin(2*PI*i/n)) for i in range(n)],[],[tuple(range(n))]);u=me.uv_layers.new();[setattr(l,'uv',(.5+.48*math.cos(2*PI*i/n),.5+.48*math.sin(2*PI*i/n))) for i,l in enumerate(u.data)];me.materials.append(m);o=bpy.data.objects.new('ld',me);bpy.context.scene.collection.objects.link(o);o.parent=G
    tb(.045,.72,.045,_rm('stk_',0xfffaf0,.6),0,-.62,-.0,.01,G);J['lol']=G;return J
def alden(lv='999'):
    J=folk('ald',lv);w=_rm('aplt',0xf4f6fc,.22,metal=.35);g=_rm('cgold',0xffc648,.25,metal=.85,emit=.06);gv=_rm('aglv',0xfafbff,.45);cb=pbr('acp','rough_linen',1.0,0x2f55b8,nor=1.4);ci=_rm('aci',0xf0c050,.6);T,H=J['torso'],J['head'];gm=_rm('agem',0x3fa0ff,.08,emit=1.6)
    bx(1.10,.62,.62,w,T,0,.72,0,.05);bx(.98,.10,.66,g,T,0,.42,0,.02);bx(.12,.66,.05,g,T,0,.74,.315,.015);[bx(.40,.40,.05,w,T,s*.28,.78,.315,.05) for s in(-1,1)];[bx(.44,.05,.06,g,T,s*.28,.57,.32,.01) for s in(-1,1)];bx(.24,.24,.06,g,T,0,.84,.335,.04,rz=PI/4);bx(.15,.15,.08,gm,T,0,.84,.35,.02,rz=PI/4);bx(.78,.16,.66,g,T,0,1.04,0,.04)
    bx(1.12,.16,.60,_rm('abl',0x5a3a24,.6),T,0,.10,0,.02);bx(.26,.20,.08,g,T,0,.10,.30,.03);[bx(.30,.40,.07,w,T,s*.32,-.12,.36,.03,rx=-.12) for s in(-1,1)];[bx(.32,.05,.08,g,T,s*.32,-.30,.385,.01,rx=-.12) for s in(-1,1)]
    for s,q in(('L',1),('R',-1)):
        a=J['arm'+s];bx(.72,.26,.72,w,a,q*.08,.18,0,.08,rz=-q*.10);bx(.76,.06,.76,g,a,q*.08,.05,0,.02,rz=-q*.10);bx(.60,.18,.62,w,a,q*.05,-.06,0,.05,rz=-q*.05);bx(.22,.12,.40,g,a,q*.10,.34,0,.03)
        e=J['el'+s];bx(.54,.05,.57,g,e,0,-.17,0,.01);bx(.55,.13,.58,w,e,0,-.085,0,.03);W=J['wr'+s];bx(.505,.27,.525,gv,W,0,-.145,-.0,.05);bx(.30,.10,.05,g,W,0,-.10,.27,.02)
        k=J['kn'+s];bx(.54,.30,.10,w,k,0,-.10,.27,.03);bx(.56,.05,.12,g,k,0,.06,.27,.01);bx(.56,.05,.12,g,k,0,-.26,.27,.01)
    def al(o):
        yield o
        for c in o.children:yield from al(c)
    for s in'LR':
        for o in al(J['arm'+s]):
            if o.type in('MESH','CURVE'):
                for i,m in enumerate(o.data.materials):
                    if m and m.name.startswith('skinAL'):o.data.materials[i]=gv
    C=empty(T);pos(C,0,1.02,-.34);C.rotation_mode='XYZ';J['cape']=C
    for i in range(7):x=-.54+i*.18;bx(.185,1.80,.045,cb,C,x,-.90,-.03*(i%2),.01);bx(.186,.09,.055,ci,C,x,-1.77,-.03*(i%2),.008)
    [prism(10,.12,.12,0,.07,g,0,0,None,.02) for _ in()]
    bx(1.10,.08,1.02,g,H,0,.735,-.01,.015);bx(.20,.22,.07,g,H,0,.80,.52,.03,rz=PI/4);bx(.11,.11,.09,gm,H,0,.80,.535,.015,rz=PI/4)
    return J
def whut(J):
    m=pbr('whf','rough_linen',.8,0x3f2f7a,nor=1.4);G=empty(J['head']);prism(14,.95,.98,0,.06,m,0,0,G,.02);prism(14,.60,.34,.05,.55,m,0,0,G,.04);prism(12,.34,.12,.55,.95,m,.0,0,G,.03);prism(14,.615,.60,.07,.17,_rm('cgold',0xffc648,.25,metal=.85,emit=.06),0,0,G,.01);pos(G,0,.90,-.02);rot(G,-.10,0,.06);return J
def lie(P,m):P.parent=None;P.matrix_world=m
__all__=[k for k in globals() if not k.startswith('__')]
