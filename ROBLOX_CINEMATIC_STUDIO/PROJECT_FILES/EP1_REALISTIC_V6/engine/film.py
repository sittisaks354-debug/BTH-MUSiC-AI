import sys,json,os,time
from rig import *
from blocky import *
import perf
from perf import person,mkkiller,pose,use,squash,bump,stride,beam,banner,TICK
def look(*a,**k):return perf.look(*a,now=NOW,**k)
_ball=tball
_rt=Rain.tick
def _tick(s,*q,**k):
    if not perf.REPLAY:_rt(s,*q,**k)
Rain.tick=_tick
def clump(r,sc,n,seed,k=.62):
    R=random.Random(seed);L=[((0,0,0),(1.5*r*sc[0],1.5*r*sc[2],1.5*r*sc[1]))]
    for i in range(n):
        a=R.uniform(0,2*PI);b=R.uniform(-.9,1);q=math.sqrt(max(0,1-b*b));e=r*k*R.uniform(.6,1.15);L.append(((r*sc[0]*.8*q*math.cos(a),r*sc[2]*.8*q*math.sin(a),r*sc[1]*.75*b),(e*max(.5,sc[0]**.5),e*max(.5,sc[2]**.5),e*max(.4,sc[1]**.5))))
    return L
def tball(r,x,y,z,m,p=None,sc=(1,1,1)):
    n=m.name.split('.')[0]
    if n in('leaf','lf0','lf1','cloud'):o=multi(clump(r,sc,9 if n!='cloud' else 6,int(abs(x*7+y*13+z*3)*10)),m,p,bev=.04*r)
    elif n=='gr':o=multi([((0,0,0),(1.7*sc[0],1.5*sc[2],1.5*sc[1])),((.3,.2,0),(1.4*sc[0],1.85*sc[2],1.4*sc[1])),((-.4,-.1,.05),(1.95*sc[0],1.1*sc[2],1.3*sc[1]))],m,p,bev=.06)
    elif n in('rk0','rk1'):o=multi([((0,0,0),(1.6*sc[0],1.4*sc[2],1.3*sc[1])),((.15,-.2,.1),(1.3*sc[0],1.75*sc[2],1.1*sc[1]))],m,p,bev=.06)
    elif n in('pt','steam','bread','lant','redl') or n[:2]=='fr':o=multi([((0,0,0),(1.7*r*sc[0],1.7*r*sc[2],1.7*r*sc[1]))],m,p,bev=.12*r)
    else:return _ball(r,x,y,z,m,p,sc)
    o.location=(x,-z,y);return o
TM=json.load(open('timing.json'));SH={s['id']:s for s in TM['shots']}
lerp=lambda a,b,u:a+(b-a)*u
clamp=lambda x,a=0,b=1:min(b,max(a,x))
def ss(a,b,x):x=clamp((x-a)/(b-a));return x*x*(3-2*x)
rnd=lambda n:(math.sin(n*127.1+311.7)*43758.5453)%1
sin,cos=math.sin,math.cos
NOW=0
def amp(w):
    for l in TM['lines']:
        if l['who']==w and l['t']<=NOW<l['t']+l['dur']:
            e=l['env'];return e[min(len(e)-1,int((NOW-l['t'])*24))]
    return 0
def fc(J,who=None,seed=0,nob=0,**k):
    b=.08 if ((NOW+seed)%2.9)<.14 and not nob else 1
    k.setdefault('mouth',amp(who) if who else 0);k['eye']=min(k.get('eye',1),9 if b==1 else b);J['F'].draw(**k)
FL=[.8,5.4,68.6,71.4,83.2,86.1,103.6,112.6,113.1,123.2,127.9,128.6,131.6,137.4]
def flash():
    m=0
    for f in FL:
        d=NOW-f
        if 0<=d<.7:m=max(m,math.exp(-d*6))
    return m
# ---------- props ----------
def scooter():
    G=empty();r=mat('scR',0xd8392c,.2,.9);k=mat('scK',0x1c1e26,.55);st=mat('scS',0xb6bcc8,.2,metal=1);W=[]
    for z in(-1.0,1.1):
        w=empty(G);pos(w,0,.4,z);t=tube([(0,.29*cos(a),.29*sin(a)) for a in[i*PI/4 for i in range(8)]],1,k,w,.12,cyc=True);ball(.2,(0,0,0),st,w,(.4,1,1));[box((.1,.05,.42),(0,0,0),st,w,.01,rot=(i*PI/3,0,0)) for i in range(3)];W.append(w)
        tb(.34,.12,.62,r,0,.78,z,.05,G)
    tb(.56,.14,1.2,k,0,.5,.2,.05,G);tb(.62,.6,1.2,r,0,.82,-.72,.2,G);tb(.52,.17,1.05,mat('seat',0x2a2220,.6),0,1.16,-.68,.08,G);tb(.64,1.15,.16,r,0,.98,.82,.08,G,rx=-.22);tb(1.05,.08,.08,k,0,1.68,.66,.03,G);tb(.42,.32,.3,r,0,1.6,.76,.1,G)
    for s in(-1,1):tb(.2,.1,.1,k,s*.5,1.68,.66,.04,G);ttube([(s*.4,1.7,.66),(s*.5,1.95,.7)],1,st,G,.015);tball(.1,s*.53,2.0,.7,st,G,(1.2,.8,.3))
    tball(.14,0,1.6,.9,mat('hlamp',0xfff0c0,.2,emit=14),G,(1,1,.5));tb(.34,.1,.06,mat('tail',0xff2418,.3,emit=7),0,.95,-1.33,.02,G);return G,W
LBL=None
def parcel():
    global LBL
    G=empty();br=mat('card',0xb07a44,.8,bump=.2,bs=30);b2=mat('card2',0xc48c52,.8,bump=.2,bs=30);tb(.8,.04,.7,br,0,.02,0,0,G)
    for s in(-1,1):tb(.04,.5,.7,br,s*.38,.25,0,.01,G);tb(.8,.5,.04,br,0,.25,s*.33,.01,G)
    F=[]
    for s in(-1,1):f=empty(G);pos(f,s*.4,.5,0);tb(.4,.03,.7,b2,-s*.2,0,0,.008,f);F.append(f)
    tp=tb(.12,.014,.72,mat('tape',0xe6cf9c,.25,.4),0,.52,0,0,G)
    def dr(im,d,f):
        d.rectangle([0,0,640,420],fill='#f8f5ec');d.text((44,24),'ผู้รับ',font=f(56),fill='#444');d.text((40,90),'นที',font=f(170),fill='#111')
        for i in range(58):d.rectangle([44+i*9.4,320,44+i*9.4+1+rnd(i)*6,392],fill='#111')
    LBL=LBL or painted('label',640,420,dr);card(.52,.34,LBL,0,.26,.353,G)
    def op(u):rot(F[0],0,0,u*2.2);rot(F[1],0,0,-u*2.2);hide(tp,u>.02)
    G['x']=1;return G,op
def phoneobj(tex=None):
    G=empty();tb(.36,.68,.05,mat('ph',0x14161e,.2,1),0,0,0,.03,G);card(.32,.62,tex or mat('scr',0xb4d8ff,.3,emit=3),0,0,.028,G);tball(.02,.1,.26,-.03,mat('lens',0x3a4a6a,.05,1),G);return G
def _circ():
    p='/tmp/claude-0/s/924393148190/scratchpad/v5/circle.png'
    if os.path.exists(p):return p
    from PIL import Image,ImageDraw,ImageFilter,ImageChops
    S=2048;c=S/2;im=Image.new('L',(S,S));d=ImageDraw.Draw(im);R=c*.93;P=lambda r,a:(c+R*r*cos(a),c+R*r*sin(a));r=random.Random(4)
    for q,w in((1,9),(.965,4),(.8,7),(.775,3),(.62,5),(.34,7),(.31,3)):d.ellipse([c-R*q,c-R*q,c+R*q,c+R*q],outline=255,width=w)
    for k in(0,1):
        T=[P(.775,i*2*PI/3+k*PI/3) for i in range(3)];d.line(T+T[:2],fill=255,width=6);T=[P(.62,i*2*PI/3+k*PI/3+.26) for i in range(3)];d.line(T+T[:2],fill=170,width=3)
    for i in range(6):x,y=P(.775,i*PI/3);d.ellipse([x-52,y-52,x+52,y+52],fill=0,outline=255,width=6);d.ellipse([x-20,y-20,x+20,y+20],outline=255,width=5)
    for i in range(36):
        a=i*PI/18;b=[(r.uniform(-.045,.045),.83+j*.036) for j in range(4)];d.line([P(q,a+o) for o,q in b],fill=255,width=7);d.line([P(.85,a+.05),P(.92,a+.05)],fill=200,width=5)
    for i in range(72):d.line([P(.965,i*PI/36),P(1,i*PI/36)],fill=255,width=4)
    g=ImageChops.add(im,ImageChops.add(im.filter(ImageFilter.GaussianBlur(9)),im.filter(ImageFilter.GaussianBlur(30)).point(lambda v:int(v*.9))));g.save(p);return p
def magic(r,e=9):
    G=empty();m=bpy.data.materials.get('mag')
    if not m:
        m=bpy.data.materials.new('mag');m.use_nodes=True;t=m.node_tree;L=t.links;t.nodes.clear();N=t.nodes.new;i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(_circ());i.image.colorspace_settings.name='Non-Color';e1=N('ShaderNodeEmission');e1.inputs[1].default_value=3.2;q=N('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(.01,.12,1,1);q.color_ramp.elements[1].color=(.35,.85,1,1);L.new(i.outputs[0],q.inputs[0]);L.new(q.outputs[0],e1.inputs[0]);tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L.new(i.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(e1.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N('ShaderNodeOutputMaterial').inputs[0])
    o=card(2*r,2*r,m,0,0,0,G);o.rotation_mode='XYZ';o.rotation_euler=(PI/2,0,0);return G
def spin(G,a):G.rotation_mode='XYZ';G.rotation_euler=(0,0,a)
# ---------- sets ----------
def signm(n,t,c,w=640,h=190):
    def dr(im,d,f):d.rectangle([0,0,w,h],fill='#120f1a');d.rectangle([10,10,w-10,h-10],outline=c,width=9);s=100;bb=d.textbbox((0,0),t,font=f(s));d.text(((w-bb[2]+bb[0])/2-bb[0],(h-bb[3]+bb[1])/2-bb[1]),t,font=f(s),fill=c)
    return painted('sg'+n,w,h,dr,emit=4)
def street(dusk):
    sky(0x3a2a90 if dusk else 0x141668,0xff8a70 if dusk else 0x7a50c0,.75 if dusk else .55);tb(150,.2,9.4,brick('road',0x85809a,0x726d8a,0x3e3a52,floor=1,bw=1.7,bh=.85,wetness=1),10,-.1,0,0);R1=random.Random(4)
    for s in(-1,1):tb(150,.3,3.4,brick('pave',0x9a90b4,0x857ca4,0x4a4468,floor=1,bw=1.1,bh=.6),10,.1,s*6.3,.03)
    for i in range(38):tb(2,.012,.16,mat('ln',0xd8d6c4,.6),-62+i*4,.01,0,0)
    B=[brick('fb%d'%i,c,c-0x0c0c0c,c-0x2c2828,bw=1.2,bh=.5) for i,c in enumerate([0xa0584c,0x5a6aa8,0xa88a58,0x7458a4,0x4a8a84])];W=[mat('win%d'%i,c,.4,emit=e) for i,(c,e) in enumerate([(0xffb35a,4),(0xffd9a0,3),(0x7ab8ff,2.5)])];dkw=mat('wdk',0x10141f,.15,.6)
    T=[('a','ก๋วยเตี๋ยว','#ff5a4a',0xff5a4a),('b','ซักผ้า','#4ad8ff',0x4ad8ff),('c','คาราโอเกะ','#ff5ad0',0xff5ad0),('d','ร้านยา','#5aff8a',0x5aff8a),('e','ข้าวต้ม','#ffc24a',0xffc24a)];M={}
    for s in(-1,1):
        for i in range(15):
            x=-58+i*8.6;w=8.2;h=R1.uniform(9,24);tb(w,h,5,B[(i*2+(s>0))%5],x,h/2,s*10.6,.06);z=s*8.08
            for a in range(4):
                for k in range(int((h-4.6)/2.2)):tb(1.1,1.35,.06,W[R1.randrange(3)] if R1.random()<.5 else dkw,x-2.9+a*1.95,5.6+k*2.2,z,.02);
            for k in range(int((h-4.6)/2.2)):tb(w,.14,.3,B[(i+1)%5],x,4.6+k*2.2,z,.03)
            n=T[(i+(s>0)*2)%5];tb(6.6,2.7,.08,mat('sf%d'%(i%3),[0xffc56a,0xffe2b0,0x9fd4ff][i%3],.5,emit=2.2),x,1.65,z,0)
            for a in range(5):tb(.12,2.8,.16,mat('frm',0x2a2430,.5),x-3.3+a*1.65,1.65,z-s*.04,.01)
            aw=mat('aws%d'%(i%4),[0xd8402f,0x2f8f6a,0xe0a030,0x3a6fc0][i%4],.7);tb(7,.08,1.5,aw,x,3.25,z-s*.7,.03,rx=s*.3)
            if n[0] not in M:M[n[0]]=signm(n[0],n[1],n[2])
            tb(3.5,1.12,.16,mat('sgb',0x18151f,.5),x,4.15,z-s*.12,.03);card(3.4,1.02,M[n[0]],x,4.15,z-s*.22,ry=0 if s<0 else PI)
    L=[];lo=mat('lampOff',0x3a3c48,.5)
    for i in range(14):
        for s in(-1,1):
            x=-54+i*9+(4.5 if s>0 else 0);tb(.13,5.6,.13,mat('pole',0x2c303c,.5),x,2.9,s*4.95,.03);tb(.1,.1,1.1,mat('pole',0,0),x,5.65,s*4.5,.03);m=bpy.data.materials.new('lm');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'].inputs;b['Emission Color'].default_value=hexc(0xffcf8a);b['Emission Strength'].default_value=12;tb(.5,.12,.36,m,x,5.58,s*4.05,.04);l=tarea((x,5.4,s*4),(x,0,s*3),110,(1,.72,.42),.8);L.append((x,b,l))
    return L
def hall():
    sky(0x40382c,0x40382c,.35);w=mat('wa',0xd8c49c,.85,bump=.15,bs=10);w2=mat('wb',0x5f9484,.6,.2);tr=mat('trim',0x6b4426,.5,.2)
    fl=[mat('t%d'%i,c,.25,.4) for i,c in enumerate([0xb9a78a,0x97836a])]
    for i in range(12):
        for k in range(9):tb(1,.1,1,fl[(i+k)%2],-5.5+i,-.05,-.1+k,.015)
    for s in(-1,1):tb(7,5,.3,w,s*4.55,2.5,0,.01);tb(7,1.4,.36,w2,s*4.55,.7,0,.02);tb(7,.1,.42,tr,s*4.55,1.42,0,.02);tb(.18,3.65,.44,tr,s*1.0,1.8,0,.03)
    tb(2.1,1.5,.3,w,0,4.3,0,.01);tb(2.2,.18,.44,tr,0,3.58,0,.03);D=empty();pos(D,-.92,0,.05);tb(1.84,3.46,.12,mat('door',0xa8602f,.45,.3,bump=.2,bs=5),.92,1.75,0,.03,D)
    for y in(.9,2.4):tb(1.3,1.1,.05,mat('door2',0x8f4f26,.45,.3),.92,y,.06,.04,D)
    tball(.09,1.66,1.7,.13,mat('brass',0xe0b050,.2,metal=1),D);card(.7,.21,signm('404','404','#ffe39a'),.92,3.15,.08,D)
    tb(7,5,.1,mat('in',0xe0a860,.8),0,2.5,-3.8,0);tb(6,.05,4,mat('inf',0xa87848,.5,.2),0,-.01,-2,0);tb(1.8,1.0,.8,mat('sofa',0x4f6fa0,.8,bump=.3),1.0,.5,-3.0,.15);tb(1.8,.9,.3,mat('sofa',0,0),1.0,1.2,-3.4,.12);tb(1.2,.9,.06,mat('pic',0x6ac0b0,.6),-.8,2.9,-3.72,.03)
    tb(14,.2,9,mat('ceil',0xcabfa8,.9),0,5.05,4,0);tb(14,5,.2,w,0,2.5,8.3,0);tb(1.8,.1,.4,mat('tubeL',0xfff0d0,.4,emit=9),0,4.88,2.6,.03);tb(.8,.55,.3,mat('mail',0xc23a30,.35,.5),-2.6,2.4,.3,.05);tball(.34,-3.1,.95,.8,mat('leaf',0x3f9a4a,.6),None,(1,1.5,1));tb(.5,.6,.5,mat('potp',0xd87a4a,.6),-3.1,.3,.8,.08)
    tarea((0,4.8,2.8),(0,0,2.4),260,(1,.86,.66),2.4,1);tarea((0,3.4,-1.6),(0,1.5,1),150,(1,.7,.4),1.5);tarea((5,3,6),(0,1.8,1.5),200,(1,.92,.82),3);return D
def shop():
    sky(0x1c1c74,0x7a52c4,.7);tb(60,.2,40,brick('road',0x85809a,0x726d8a,0x3e3a52,floor=1,bw=1.7,bh=.85,wetness=1),0,-.1,14,0);wood=mat('wood',0x7a4626,.5,.15,bump=.4,bs=6);wall=brick('wallS',0xa85a44,0x96503e,0x5a2e2a);tb(10,.32,3.4,brick('step',0xa79ab8,0x9488a8,0x584e70,floor=1,bw=1.6,bh=.8),0,.16,-.6,.05)
    tb(10,1.0,.3,wood,0,.8,-2.05,.03);tb(10,3.2,.3,wall,0,5.3,-2.05,.02)
    for x in(-4.6,-2.3,0,2.3,4.6):tb(.16,2.6,.26,wood,x,2.5,-1.95,.03)
    tb(10,2.7,.1,mat('backS',0xe0a050,.8,emit=.25),0,2.5,-3.4,0);R1=random.Random(8);cols=[0xe23f34,0xf2b632,0x3a8fd8,0x47b05a,0xf4ead6,0xe77fae,0x8a5ac8]
    for h in range(3):
        tb(9.6,.07,.7,wood,0,1.45+h*.85,-2.95,.01);x=-4.6;k=0
        while x<4.5:
            q=R1.uniform(.18,.34);H=R1.uniform(.28,.6);c=cols[R1.randrange(7)]
            if R1.random()<.35:tube([(x+q/2,2.8,1.49+h*.85),(x+q/2,2.8,1.49+h*.85+H*.7),(x+q/2,2.8,1.49+h*.85+H)],[1,1,.45],mat('gb%x'%c,c,.12,.8),None,q*.45)
            else:tb(q,H,.3,mat('g%x'%c,c,.4,.4),x+q/2,1.49+h*.85+H/2,-2.8,.04);tb(q*.8,H*.35,.02,mat('gl',0xfaf4e6,.6),x+q/2,1.49+h*.85+H*.5,-2.64,.005)
            x+=q+R1.uniform(.03,.08);k+=1
    for i in range(20):m=mat('aw%d'%(i%2),0xe0382a if i%2 else 0xf7efe0,.7,bump=.2,bs=40);tb(.5,.05,2.2,m,-4.75+i*.5,4.25,-.95,.02,rx=.34);tb(.5,.36,.05,m,-4.75+i*.5,3.74,.1,.02)
    for x in(-3.0,2.7):tball(.3,x,3.05,-.55,mat('lant',0xff7a2a,.5,emit=4.5),None,(1,1.2,1));tb(.16,.1,.16,wood,x,3.45,-.55,.02);tb(.16,.1,.16,wood,x,2.68,-.55,.02);tarea((x,2.9,-.3),(x*.3,1.4,.6),60,(1,.58,.28),.6)
    tb(2.3,.5,.85,wood,0,.57,-.35-.35,.06);card(4,1.2,signm('shop','ของชำ ป้าแดง','#ffd27a',800,240),0,5.4,-1.86)
    for i,(x,c) in enumerate([(-2.0,0xd8432f),(2.0,0x3f8f52)]):
        tb(.9,.5,.66,mat('cr%d'%i,c,.5,.3),x,.58,-.75,.04)
        for j in range(8):tball(.13,x-.3+.2*(j%4),.9,-.6-.28*(j//4),mat('fr%d'%i,0xffa22a if i else 0x6cc24a,.4,.4))
    city(0,-42,40,3,12,0,3,10,26);tarea((0,4.3,-2.6),(0,1.5,-1.6),150,(1,.74,.44),7,1);tarea((0,3.5,-.4),(0,1.4,.6),20,(1,.74,.48),3.2,1.2);tarea((5,4.5,7),(0,1.7,0),230,(.5,.62,1),3)
    return tarea((-3.5,3.2,6.5),(0,1.8,0),330,(1,.8,.66),3)
def kitchen():
    sky(0x5a4430,0x5a4430,.4);tb(12,7,.2,mat('kw',0xf0cf98,.85,bump=.1,bs=12),0,3.5,-3,0);wd=mat('kwood',0x9a6034,.5,.2,bump=.3,bs=5)
    for i in range(14):
        for k in range(3):tb(.8,.5,.04,mat('tl%d'%((i+k)%2),[0xf7ecd6,0xa8d4c4][(i+k)%2],.2,.6),-5.4+i*.83,1.7+k*.53,-2.88,.03)
    tb(2.3,1.9,.06,mat('nite',0x223a6e,.3,emit=.8),1.5,4.2,-2.88,.01);[tb(a,b,.14,wd,x,y,-2.82,.02) for a,b,x,y in((2.5,.14,1.5,5.2),(2.5,.14,1.5,3.2),(.14,2.1,.3,4.2),(.14,2.1,2.7,4.2),(.09,2,1.5,4.2),(2.4,.09,1.5,4.2))]
    for s in(-1,1):tb(.55,2.2,.12,mat('curt',0xe8705a,.9,bump=.4,bs=12),1.5+s*1.25,4.2,-2.7,.06)
    tb(3,.12,.7,wd,-1.7,3.5,-2.6,.02);R1=random.Random(2)
    for i in range(7):c=[0xd8604a,0xf0e2c0,0x5a9a6a,0xe0a030][i%4];tube([(-2.95+i*.42,2.6,3.57),(-2.95+i*.42,2.6,3.57+R1.uniform(.3,.5))],1,mat('jar%d'%(i%4),c,.2,.7),None,.15)
    tb(6,.2,1.9,mat('tab',0xa86a3c,.35,.4,bump=.2,bs=5),0,1.2,1.5,.06);st=mat('potm',0xc8ccd4,.18,metal=1);tube([(.62,-1.55,1.3),(.62,-1.55,1.34),(.62,-1.55,1.78)],[1,1,1],st,None,.5,res=10)
    tball(.45,.62,1.79,1.55,mat('soup',0xf0dc98,.12,.8),None,(1,.08,1))
    for i in range(7):tball(.1,.62+cos(i*1.3)*.26*(i%2+.4),1.83,1.55+sin(i*1.3)*.26*(i%2+.4),mat('sp%d'%(i%3),[0x4aa844,0xfcf8ea,0xe8904a][i%3],.4,.4),None,(1,.45,1))
    for s in(-1,1):ttube([(.62+s*.5,1.62,1.45),(.62+s*.66,1.65,1.55),(.62+s*.5,1.62,1.65)],1,st,None,.035)
    tball(.3,-1.2,1.38,1.9,mat('bowl',0xf6f2ea,.2,.8),None,(1,.45,1));tball(.24,-1.2,1.47,1.9,mat('rice',0xffffff,.8,bump=1,bs=60),None,(1,.55,1))
    tarea((-1.5,5.5,3),(0,1.6,0),340,(1,.8,.55),2.4);tarea((3,4,5),(0,2,0),200,(1,.88,.74),3);tarea((-3,3.5,-1.8),(0,2.3,0),90,(1,.7,.4),1.5)
    return [tball(.12,0,0,0,mat('steam',0xfff6ea,1,emit=.25,alpha=.09)) for _ in range(9)]
def roof():
    B=sky(0x1c1c78,0x9a62d8,.85);tb(18,.2,18,brick('roof',0x8f8aa6,0x7c7796,0x45405e,floor=1,bw=2.0,bh=1.0,wetness=1),0,-.1,0,0);tb(18,40,18,mat('bodyR',0x39415a,.8),0,-20.3,0,0);cn=brick('conc',0x9a96b2,0x87839f,0x524d6c,bw=1.1,bh=.5)
    for s in(-1,1):tb(.5,.6,18,cn,s*8.75,.3,0,.05)
    tb(18,.6,.5,cn,0,.3,-8.75,.05);tb(18,.28,.5,cn,0,.14,8.75,.05)
    for s in(-1,1):tb(1.4,4.4,3.4,cn,s*1.95,2.2,-7,.05)
    tb(5.6,.5,3.8,cn,0,4.6,-7,.05);tb(2.6,4.2,.2,mat('blk',0x05060a,.9),0,2.1,-8.2,0);D=empty();pos(D,-1.22,0,-5.3);tb(2.4,4.1,.14,cloth('rdoor',0x8a4428,.7),1.2,2.08,0,.03,D);[tb(.05,3.9,.02,mat('dgap',0x2a1410,.9),.3+i*.45,2.08,s*.075,0,D) for i in range(5) for s in(-1,1)];[tb(2.42,.3,.2,mat('iron',0x3a3a4c,.4,metal=.7),1.2,y,0,.02,D) for y in(.6,3.5)];tball(.1,2.1,2,.14,mat('scS',0xb6bcc8,.2,metal=1),D)
    tb(.6,.26,.24,mat('dl',0xffa24a,.4,emit=12),0,4.75,-4.98,.04);tarea((0,4.5,-4.6),(0,0,-2.6),170,(1,.6,.3),.8);ac=mat('ac',0x8a94a8,.5,.2)
    for y,z in((.6,-4.6),(1.75,-4.6)):tb(1.9,1.05,1.3,ac,5.6,y,z,.08);[tb(1.5,.05,.05,mat('blk',0,0),5.6,y-.3+i*.2,z+.67,0) for i in range(4)]
    tube([(-5.8,5.4,1.2),(-5.8,5.4,3.6)],1,mat('tank',0x9aa6b8,.35,.3,metal=.4),None,1.2,res=10);[tb(.16,1.3,.16,cn,-5.8+a*.8,.65,-5.4+b*.8,.02) for a in(-1,1) for b in(-1,1)]
    tb(.1,5,.1,cn,-7.6,2.5,-1,.02);tball(.12,-7.6,5.1,-1,mat('redl',0xff3020,.4,emit=20));ring(48);below(-40)
    def mo(im,d,q):
        d.rectangle([0,0,512,512],fill='#ffe9c4')
        for i in range(24):k=10+rnd(i)*34;a,b=rnd(i*3)*512,rnd(i*7)*512;d.rounded_rectangle([a-k,b-k,a+k,b+k],8,fill='#f2cf9c')
    mm=painted('moonr',512,512,mo,emit=1.5);K=48;d=bpy.data.meshes.new('mo');d.from_pydata([(11*cos(2*PI*i/K),0,11*sin(2*PI*i/K)) for i in range(K)],[],[tuple(range(K))]);u=d.uv_layers.new();[setattr(l,'uv',(.5+.5*cos(2*PI*i/K),.5+.5*sin(2*PI*i/K))) for i,l in enumerate(u.data)];d.materials.append(mm);o=link(bpy.data.objects.new('mo',d));pos(o,-13,44,-110)
    bu=mat('bulb',0xffb040,.4,emit=9);wi=mat('wire',0x1a1630,.7)
    for (xa,za,xb,zb) in((-8.4,-8.4,-1.9,-5.4),(8.4,-8.4,1.9,-5.4),(-8.4,-8.4,-8.4,8.4),(8.4,-8.4,8.4,8.4),(-8.4,8.4,8.4,8.4)):
        L=math.hypot(xb-xa,zb-za);n=int(L/1.1);P=[]
        for i in range(n+1):q=i/n;y=4.7-1.0*4*q*(1-q);P.append((lerp(xa,xb,q),y,lerp(za,zb,q)))
        ttube(P,1,wi,None,.018);[tb(.17,.22,.17,bu,x,y-.16,z,.03) for x,y,z in P[1:-1]]
    for x,z in((-8.4,-8.4),(8.4,-8.4),(-8.4,8.4),(8.4,8.4)):tb(.14,4.8,.14,wi,x,2.4,z,.03)
    wo=cloth('crate',0x9a6238);
    for x,y,z,q in((-3.9,.5,-6.6,1),(-3.7,1.35,-6.7,.7),(4.0,.45,-3.2,.9),(-7.6,.5,4.5,1),(7.5,.5,1.5,1)):tb(q,q,q,wo,x,y,z,.04,ry=x);tb(q*1.04,.1,q*1.04,cloth('crate2',0x6a3f24),x,y+q*.3,z,.02,ry=x);tb(q*1.04,.1,q*1.04,cloth('crate2',0),x,y-q*.3,z,.02,ry=x)
    b=tarea((-6,9,7),(0,1.5,1),900,(.6,.6,1),4);c=tarea((5,7,-8),(0,1.5,2),800,(.75,.4,1),4);fl=tarea((0,16,8),(0,0,0),0,(.75,.85,1),8);return dict(D=D,B=B,key=b,rim=c,fl=fl)
def bldmats():return [mat('win%d'%i,c,.4,emit=e) for i,(c,e) in enumerate([(0xffb35a,4),(0xffd9a0,3),(0x7ab8ff,2.5),(0xff6fae,3)])],[mat('bl%d'%i,c,.7) for i,c in enumerate([0x2c365a,0x382f58,0x24405a])]
def tower(x,z,w,d,h,y0,sd,ang=0,top=False,sp=1.5):
    W,B=bldmats();r=random.Random(sd);G=empty();pos(G,x,y0,z);rot(G,0,ang,0);tb(w,h,d,B[sd%3],0,h/2,0,0,G);vs=[];fs=[];mi=[]
    for (ax,off,L) in((0,d/2+.03,w),(0,-d/2-.03,w),(1,w/2+.03,d),(1,-w/2-.03,d)):
        for a in range(int(L/sp)):
            for k in range(int(h/(sp*1.25))):
                if r.random()<.45:
                    u=-L/2+.3+a*sp;v=.6+k*sp*1.25;q=len(vs);W2=sp*.55;H2=sp*.72;P=[(u,v),(u+W2,v),(u+W2,v+H2),(u,v+H2)];vs+=[((p,-off,v2) if ax==0 else (off,-p,v2)) for p,v2 in P];fs.append((q,q+1,q+2,q+3));mi.append(r.choice([0,0,1,1,2,3]))
    m=bpy.data.meshes.new('w');m.from_pydata(vs,[],fs);[m.materials.append(i) for i in W];m.polygons.foreach_set('material_index',mi);link(bpy.data.objects.new('w',m),G)
    if top:tb(w+.4,.5,d+.4,B[(sd+1)%3],0,h,0,.05,G);tb(2,1.5,2,B[(sd+2)%3],r.uniform(-2,2),h+.7,r.uniform(-2,2),.05,G)
def ring(R0,n=30):
    for i in range(n):a=i/n*2*PI+rnd(i)*.1;r=R0+rnd(i+3)*28;h=36+rnd(i+7)*32;tower(cos(a)*r,sin(a)*r,8+rnd(i)*6,8,h,-40,i,ang=PI/2-a+PI)
def below(y):
    tb(320,.2,320,mat('gnd',0x141a2c,.6),0,y-.1,0,0);rd=mat('rdg',0xc07a34,.6,emit=.35);car=[mat('car0',0xfff0c8,.4,emit=14),mat('car1',0xff3a28,.4,emit=10)];r=random.Random(6)
    for i in range(-5,6):tb(3,.05,320,rd,i*19,y+.03,0,0);tb(320,.05,3,rd,0,y+.03,i*19,0)
    for i in range(170):k=r.random()<.5;l=r.randint(-3,3)*19;o=r.uniform(-65,65);c=r.randrange(2);tb(.5,.3,.9,car[c],l+(.7 if c else -.7) if k else o,y+.3,o if k else l+(.7 if c else -.7),0)
    for a in range(-4,4):
        for b in range(-4,4):
            x,z=a*19+9.5,b*19+9.5
            if math.hypot(x,z)<14 and y<-1:continue
            tower(x,z,12,12,5+rnd(a*9+b*3+50)*(13 if y<-1 else 15),y,a*7+b+90,top=True,sp=1.8)
def fallset():
    sky(0x2a2a90,0x8a5ad0,.6);below(0);return tarea((-4,72,6),(0,60,0),0,(.6,.7,1),3)
def voidset():
    sky(0x0a0628,0x1c0c50,1);pm=mat('pt',0x4ab4ff,.4,emit=5);A=magic(6);C=magic(10,5);pos(C,0,-2,0);tb(80,.1,80,mat('mirror',0x060a16,.08,1),0,-2.6,0,0);P=[tball(.012+rnd(i)*.022,0,0,0,pm) for i in range(60)];tarea((0,.3,.5),(0,3,0),260,(.25,.65,1),4);tarea((-4,6,6),(0,2.5,0),260,(.6,.85,1),3);tarea((4,5,-5),(0,2.5,0),300,(.35,.6,1),2);return A,C,P
def vtick(S,t,k):
    A,C,P=S;s=max(.001,k*.75);A.scale=(s,s,s);C.scale=(max(.001,k),)*3;spin(A,-t*.35);spin(C,t*.2)
    for i,p in enumerate(P):pos(p,(rnd(i)-.5)*13,((rnd(i+9)*14+t*(.6+rnd(i)))%14)-3,(rnd(i+5)-.5)*11)
def soul(J,t):pose(J,armL=(-.25,0,.5+sin(t)*.08),armR=(-.25,0,-.5-sin(t)*.08),legL=(.12,0,.06),legR=(.25,0,-.06))
def skyset():
    sky(0x2f86e0,0xbfe6ff,1.0);D={};wt=mat('cloud',0xffffff,.9,sss=.2,emit=.35)
    def moon(n,c,c2,r,x,y,z):
        def dr(im,d,f):
            d.rectangle([0,0,512,512],fill=c)
            for i in range(26):q=8+rnd(i+r)*34;a,b=rnd(i*3+r)*512,rnd(i*7+r)*512;d.ellipse([a-q,b-q,a+q,b+q],fill=c2)
        m=painted(n,512,512,dr,emit=.75);d=bpy.data.meshes.new('mo');k=48;d.from_pydata([(r*cos(2*PI*i/k),0,r*sin(2*PI*i/k)) for i in range(k)],[],[tuple(range(k))]);u=d.uv_layers.new();[setattr(l,'uv',(.5+.5*cos(2*PI*i/k),.5+.5*sin(2*PI*i/k))) for i,l in enumerate(u.data)];d.materials.append(m);o=link(bpy.data.objects.new('mo',d));pos(o,x,y,z);o.rotation_euler=(.8,0,0)
    moon('m1','#fff4dc','#ecdcc0',15,-17,102,-100);moon('m2','#ffc4dc','#ee9ec0',8,16,127,-100);D['isl']=[]
    def isl(x,y,z,s,k):
        G=empty();gr=mat('gr',0x62c24a,.8,bump=.5,bs=6);rk=[mat('rk0',0x9a8068,.85,bump=.6,bs=2),mat('rk1',0x826a58,.85,bump=.6,bs=2)]
        tball(1,0,0,0,gr,G,(4,.8,3.4))
        for j in range(5):tball(1,rnd(j+k)*.8-.4,-1.0-j*1.15,rnd(j+k+4)*.6-.3,rk[j%2],G,(3.7-j*.68,1.1,3.1-j*.56))
        for j in range(6):tx,tz=-2.7+j*1.05,rnd(j+k)*3.2-1.6;ttube([(tx,.4,tz),(tx,1.8,tz)],[1,.7],mat('trk',0x7a5230,.8),G,.16);[tball(.75-q*.17,tx,2.0+q*.6,tz,mat('lf%d'%(j%2),[0x3f9f48,0x6cc04a][j%2],.8,bump=.6,bs=5),G) for q in range(3)]
        if k==1:
            st=mat('cas',0xf0eaf8,.7);rf=mat('casr',0x7a4fc8,.4,.4)
            for cx,h in((1.4,4.4),(.3,3.2),(2.4,3.0)):ttube([(cx,.4,.4),(cx,h,.4)],1,st,G,.5);ttube([(cx,h-.1,.4),(cx,h+1.7,.4)],[1,.02],rf,G,.72);tball(.13,cx,h-.7,.9,mat('cw',0xffd070,.4,emit=3),G,(1,1.5,.5))
        ttube([(-1.7,.3,3.0),(-1.7,-.4,3.5),(-1.7,-9,3.6)],[1,1,.6],mat('wfall',0xd8f4ff,.2,emit=.5,alpha=.7),G,.35);pos(G,x,y,z);G.scale=(s,)*3;D['isl'].append((G,y))
    isl(6,34,-46,1.6,1);isl(-9,48,-62,1.7,2);isl(7,74,-88,1.5,3);r=random.Random(5)
    for i in range(13):
        x,y=-44+r.random()*88,22+r.random()*95
        for j in range(6):q=r.uniform(2.5,5.5);tball(q,x+j*3.4-8,y+r.uniform(-1,1),-98-r.random()*5,wt,None,(1.2,.8,.7))
    G=empty();K=mat('drg',0x5a2f7c,.45,.4,bump=.5,bs=4);wm=mat('drw',0xa05ad0,.5,.2);be=mat('drb',0xe8b060,.5);tball(1,0,0,0,K,G,(.8,.75,2.2));tball(1,0,-.18,.1,be,G,(.62,.65,1.9));ttube([(0,.1,1.6),(0,.6,2.8),(0,.9,3.6)],[1,.8,.8],K,G,.42);tball(1,0,1.0,4.0,K,G,(.5,.42,.85));ttube([(0,0,-1.7),(.3,-.1,-3.4),(-.2,.2,-5.4)],[1,.55,.05],K,G,.55)
    for s in(-1,1):ttube([(s*.2,1.3,3.6),(s*.35,1.8,3.0)],[1,.05],be,G,.12)
    D['w']=[]
    for s in(-1,1):
        w=empty(G);pos(w,s*.5,.3,.3);d=bpy.data.meshes.new('wg');P=[(0,1.3),(2.6,2.0),(6.6,.3),(5.2,-.9),(4.2,-1.9),(2.9,-1.5),(1.8,-2.2),(0,-1.4)];d.from_pydata([(s*a,-b,0) for a,b in P],[],[tuple(range(8))]);d.materials.append(wm);o=link(bpy.data.objects.new('wg',d),w);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.1
        for p in((2.6,2.0),(4.2,-1.9),(1.8,-2.2)):ttube([(0,.06,.6),(s*2.6,.08,1.95)] if p[0]==2.6 else [(s*2.6,.08,1.95),(s*p[0],.05,p[1])],[1,.5],K,w,.13)
        ttube([(s*2.6,.08,1.95),(s*6.6,.05,.3)],[1,.2],K,w,.13);D['w'].append((w,s))
    D['d']=G;l=bpy.data.lights.new('s','SUN');l.energy=3.6;l.color=(1,.93,.8);l.angle=.05;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(.75,.35,.3);return D
# ---------- shots: each returns f(t,u) ----------
def fallpose(J,t,k=1):pose(J,armL=(-2.5+sin(t*3)*.12*k,0,.75),armR=(-2.7+cos(t*2.6)*.14*k,0,-.7),legL=(-.5+sin(t*2.4)*.15,0,.12),legR=(-.25-sin(t*2.1)*.15,0,-.1),head=(-.16,0,0))
def falling(phone):
    fallset();n=person(OUT['nt']);r=Rain(420,6,(-6,5),10);k=empty();l=tarea((-2.5,4,-4.5),(0,0,-2),330,(.72,.8,1),2.5);l2=tarea((3,1,1),(0,0,-2),220,(1,.6,.35),2);l.parent=l2.parent=k
    def tex(im,d,f):
        d.rectangle([0,0,320,620],fill='#ffdf9e');d.ellipse([112,96,208,192],fill='#1d1824');d.rounded_rectangle([88,170,232,320],30,fill='#1d1824');d.rounded_rectangle([98,202,222,322],26,fill='#f0b48c');d.ellipse([122,236,146,272],fill='#1a1014');d.ellipse([174,236,198,272],fill='#1a1014');d.arc([136,266,184,302],20,160,fill='#4a1018',width=5);d.rounded_rectangle([78,322,242,430],20,fill='#f3d877');f1=f(64);b=d.textbbox((0,0),'แม่',font=f1);d.text((160-(b[0]+b[2])/2,440),'แม่',font=f1,fill='#333');d.ellipse([130,540,190,600],fill='#38c060')
    ph=phoneobj(painted('mom',320,620,tex,emit=2.2)) if phone else None
    if phone:pl=tarea((-.3,2.2,-1.2),(0,.5,-2.3),14,(1,.85,.6),.5);pl.parent=k
    def f(t,u):
        if not phone:
            y=62-t*4;use(n,0,y,0);rot(n['root'],-PI/2,0,sin(t)*.06);fallpose(n,t);fc(n,eye=1.35,browY=1.3,brow=-.5,mouth=.4,nob=1);look((.15,y+4.6-u*.8,-2.1),(0,y,-2.1),46,-.16+u*.2,(0,0,-1),(0,y+.55,-2.3),3);r.tick(t*.6,-9,0,y-4,-2)
        else:
            y=46-t*3;use(n,.35,y,.2);rot(n['root'],-PI/2,0,.1);fallpose(n,t);rot(n['armR'],-1.9-ss(.4,2,t)*.5,0,.1);fc(n,'นที',eye=.95,brow=-1.1,wet=1,smile=-.6,nob=1,lx=-.8);pos(ph,-.66,y+1.35,-1.0);rot(ph,-PI/2+.15+sin(t)*.1,0,.3+t*.16);ph.scale=(1.5,)*3;look((-.05,y+5.6-u*.7,-2.0),(-.05,y,-2.0),46,.1-u*.12,(0,0,-1),(0,y+.55,-2.3),3.2);r.tick(t*.35,-9,0,y-4,-2)
        pos(k,0,y,0)
    return f
def s1():return falling(0)
def s29():return falling(1)
def s2():
    S=voidset();hide(S[0]);hide(S[1])
    def f(t,u):
        look((0,2,14-u),(0,2,0),50,f=None)
        for i,s in enumerate(S[2]):pos(s,(rnd(i)-.5)*12,((rnd(i+9)*20+t*1.5)%20)-10,(rnd(i+5)-.5)*8)
    return f
def rider(x0,v,box_):
    sc,W=scooter();n=person(OUT['ride']);hl=tarea((0,1.6,0),(1,1.2,0),0,(1,.9,.65),.3);hl.data.energy=130;P=parcel()[0] if box_ else None
    def f(t):
        x=x0+t*v;pos(sc,x,sin(t*22)*.012,0);rot(sc,0,PI/2,0)
        for w in W:w.rotation_euler=(t*14,0,0)
        use(n,x-.5,.3+sin(t*22+1)*.02,0,PI/2);pose(n,legL=(-1.35,0,.12),legR=(-1.35,0,-.12),armL=(-1.2,0,-.08),armR=(-1.2,0,.08),torso=(.14,0,0));pos(hl,x+1.1,1.6,0)
        if P:pos(P,x-1.62,1.26,0);rot(P,0,PI/2,0);P.scale=(.7,)*3
        return x
    return n,f
def s3():
    street(1);n,g=rider(-14,4.2,0);r=Rain(420,8,(-3,5));k=tarea((0,0,0),(0,-.4,-1),330,(1,.78,.62),3)
    def f(t,u):
        x=g(t);fc(n,smile=.7);pos(k,x+3,4,5);rot(k,0,0,0);k.rotation_euler=(V((x,0,1.8))-k.location).to_track_quat('-Z','Y').to_euler();look((x+2.6-u*.9,2.3,6.0),(x+.25,1.75,0),50,focus=(x-.3,2.3,.3),f=2);r.tick(t,15,x)
    return f
def s14():
    L=street(0);n,g=rider(-30,6,1);r=Rain(520,6,(-6,6));k=tarea((0,0,0),(1,-.5,0),190,(.6,.72,1),2.5)
    def f(t,u):
        x=g(t);fc(n);pos(k,x-4,4.6,2);k.rotation_euler=(V((x,0,1.6))-k.location).to_track_quat('-Z','Y').to_euler();look((x-6.8+u*.6,3.2,.9),(x+3,1.95,0),50,focus=(x-1,2,0),f=4);r.tick(t,15,x-2)
        for lx,b,l in L:on=lx>x+7;b['Emission Strength'].default_value=12 if on else 0;l.data.energy=110 if on else 0
    return f
def s4():
    D=hall();n=person(OUT['nt']);c=person(OUT['cus']);P,_=parcel();rot(D,0,-1.75,0)
    def f(t,u):
        use(n,-.75,0,2.7,PI+.12);pose(n,armL=(-1.0,0,0),armR=(-1.0,0,0),head=(.12,0,0));a=amp('ลูกค้า');use(c,.1,a*.03,.05,-.1);pose(c,armR=(-1.5-a*.18,0,.05),armL=(-.2,0,.25),head=(.05+a*.08,-.08,0),torso=(.06+a*.05,0,0));c['armR'].rotation_euler[0]+=.45*bump(-.1,.35,t)-.25*bump(.3,.6,t)-.2*bump(1.6,1.95,t)-.2*bump(2.5,2.85,t);fc(c,'ลูกค้า',brow=1.3,smile=-.8);pos(P,-.68,1.45,1.8);rot(P,0,PI,0);P.scale=(.8,)*3;look((1.35-u*.15,3.1,6.3-u*.5),(-.05,1.95,0),38,focus=(.1,2.5,.4),f=2)
    return f
def s5():
    D=hall();n=person(OUT['nt']);tarea((4.2,1.6,2.4),(.2,2.1,1.9),95,(1,.9,.78),1.2)
    def f(t,u):
        rot(D,0,-1.75*(1-ss(.1,.32,t)),0);b=.6*(ss(.35,.8,t)-ss(2.7,3.2,t)*.7);use(n,0,0,2.0,PI-.75);pose(n,torso=(b*.75-.12*bump(0,.42,t),0,0),armL=(-b*.5,0,0),armR=(-b*.5,0,0),head=(b*.1,0,0));fc(n,'นที',brow=-1,smile=-.6,eye=.1 if b>.55 else .85);k=sin(t*90)*.05*(.6-t) if .3<t<.6 else 0;look((4.6-u*.35,1.75+k,.1+u*.1),(-.1,1.65+k,1.7),52,focus=(.3,2.4,1.8),f=2.4)
    return f
def awn():
    k=shop();n=person(OUT['nt']);r=Rain(520,5,(.6,4.4));return k,n,r
def sit(n,yaw=0):use(n,0,-.2,-.42,yaw);pose(n,legL=(-1.32,0,.1),legR=(-1.32,0,-.1))
def inhand(n,o,arm='armR',p=(0,0,0),r=(0,0,0)):o.parent=n[arm+'H'];pos(o,*p);rot(o,*r)
def s6():
    k,n,r=awn();ph=phoneobj();inhand(n,ph,'armR',(0,.0,.06),(1.45,PI,0));g=tarea((-.35,2.3,1.2),(0,2.5,0),0,(.6,.8,1),.4)
    def f(t,u):q=ss(.5,1.1,t);sit(n,.12);rot(n['armR'],-1.3*q-.25,-.25*q,.15*q);rot(n['head'],.1,-.14*q,0);fc(n,smile=.95 if q>.5 else -.3,brow=-.2 if q>.5 else -.7,lx=-.4,ly=.3,eye=.95);g.data.energy=6*q;look((1.0,2.6,7.0-u*.8),(0,1.8,-.4),42,focus=(0,2.4,.2),f=1.8);r.tick(t)
    return f
def s7():
    k,n,r=awn();ph=phoneobj();inhand(n,ph,'armR',(0,0,.06),(1.45,PI,0));b=empty();tball(.22,0,.02,.05,mat('bread',0xdb9a4c,.6,sss=.1,bump=.3,bs=12),b,(1,.8,1.3));inhand(n,b,'armL')
    def f(t,u):
        sit(n,.05);g=2.4<t<4;rot(n['armR'],-1.35,-.3,.15);rot(n['armL'],.7,0,.4);n['torso'].rotation_euler[1]=sin(t*34)*.02 if g else 0;fc(n,'นที',**(dict(smile=-.2,brow=-1,lx=.8,eye=1.1,ly=.6) if g else dict(smile=1.1,brow=-.5,eye=.95,lx=-.3)));look((1.9,2.7,4.9-u*.4),(.2,1.75,-.35),42,focus=(.2,2.4,.1),f=1.8);r.tick(t)
    return f
def s8():
    S=kitchen();m=person(OUT['mom'])
    def f(t,u):
        use(m,-.3,-.1,0,.05);a=amp('แม่');pose(m,torso=(.03*sin(t*1.2),0,.04*sin(t*.9)),head=(a*.08,sin(t*1.3)*.08,sin(t*1.7)*.05),armL=(-.75,0,-.1),armR=(-.35-ss(2.2,2.8,t),0,.1));fc(m,'แม่',1,smile=.9,brow=.4 if t<2.2 else -.4,eye=.98);look((.1,2.75,6.0-u*.4),(.05,2.15,0),44,focus=(-.3,2.5,.4),f=2.4)
        for i,p in enumerate(S):q=(t*.35+i/9)%1;pos(p,.62+sin(q*5+i)*.16,1.9+q*1.4,1.5);s=(.6+q*1.6)*sin(q*PI)+.01;p.scale=(s,s,s*1.3)
    return f
def s9():
    k,n,r=awn();ph=phoneobj();inhand(n,ph,'armR',(0,0,.06),(1.45,PI,0));g=tarea((-.3,1.9,1.5),(0,2.5,0),7,(.6,.8,1),.4)
    def f(t,u):sit(n);rot(n['armR'],-1.2,-.3,.12);rot(n['head'],.02+.1*ss(3.2,4.4,t),0,.05+.05*sin(t*1.4));n['torso'].rotation_euler[0]=.05*(bump(1.2,1.7,t)+bump(3.4,3.8,t));fc(n,'นที',smile=.8,brow=-.7,wet=1,lx=-.2,ly=.35);look((-.5,2.75,4.6-u*.6),(0,2.2,-.4),38,focus=(0,2.4,.1),f=1.6);r.tick(t)
    return f
def s10():
    sky(0x3a3040,0x3a3040,.4);tb(14,.2,16,mat('desk',0x5e4030,.5,.2,bump=.4,bs=4),0,-.1,0,0);tb(3.15,.14,4.15,mat('cover',0x8a3a2a,.5,.2,bump=.4,bs=20),0,.08,0,.05)
    def dr(im,d,f):
        d.rectangle([0,0,1160,1560],fill='#f6edd6');[d.line([0,y,1160,y],fill='#cbd6e2',width=3) for y in range(170,1560,88)];ink='#39343c';d.text((90,66),'ซื้อเครื่องซักผ้า',font=f(96),fill=ink);d.text((90,190),'ให้แม่',font=f(96),fill=ink)
        for i in range(3):d.rounded_rectangle([286+i,400+i,860-i,1060-i],24,outline=ink,width=10)
        d.line([286,528,860,528],fill=ink,width=10);d.ellipse([380,610,766,996],outline=ink,width=11);d.ellipse([430,660,716,946],outline=ink,width=9);d.arc([452,740,573,860],180,360,fill=ink,width=9);d.arc([573,740,694,860],0,180,fill=ink,width=9);d.ellipse([336,438,392,494],outline=ink,width=9);d.rectangle([640,440,812,490],outline=ink,width=9)
        c='#dc4048';d.ellipse([890,262,972,344],fill=c);d.ellipse([958,262,1040,344],fill=c);d.polygon([(898,322),(1032,322),(965,420)],fill=c);d.text((90,1180),'เก็บแล้ว 8,600 บาท',font=f(80),fill=ink);d.text((90,1290),'ขาดอีก 400 บาท',font=f(80),fill='#c03a34')
    q=card(2.9,3.9,painted('note',1160,1560,dr),0,.17,0);rot(q,-PI/2,0,0)
    for i in range(14):ttube([(-1.55,.12,-1.85+i*.285),(-1.62,.28,-1.85+i*.285),(-1.42,.2,-1.85+i*.285)],1,mat('scS',0xb6bcc8,.2,metal=1),None,.025)
    jk=mat('shirtN',0xf0640f,.62,bump=.35,bs=25);sk=mat('skinN',0xf3b98e,.42,.12,.22);wh=mat('refl',0xf2f3ee,.3,.4)
    for s in(-1,1):tb(.8,.7,2.4,jk,s*1.72,.5,2.95,.2);tb(.84,.74,.16,wh,s*1.71,.5,2.35,.05);tb(.62,.5,.7,sk,s*1.6,.45,1.45,.2);tb(.26,.26,.44,sk,s*1.22,.42,1.4,.11)
    pn=ttube([(1.15,.75,.95),(.55,.24,.35)],[1,1],mat('pen',0xf2b632,.3,.5),None,.05);ttube([(.55,.24,.35),(.47,.18,.27)],[1,.05],mat('pent',0xe8c49a,.6),None,.05);dp=tball(.12,-.8,.19,1.2,mat('drop',0xd0e8ff,.02,1,trans=.9),None,(1,.35,1));tarea((-4,7,-2),(0,0,0),420,(1,.8,.55),1.6);tarea((4,6,5),(0,0,.5),130,(.6,.72,1),3)
    def f(t,u):s=ss(3,3.15,t)*(1+ss(3.1,3.5,t)*.4)+.001;dp.scale=(s,s,s*.35);look((0,8.4-u*1.1,.35),(0,0,.35),46,.05-u*.04,(0,0,-1),(0,.17,.2),6)
    return f
def s11():
    sky(0x2f8fe0,0x9fd4f4,.7);tb(30,.2,16,mat('lawn',0x7acb5a,.8,bump=.6,bs=8),0,-.1,-2,0);R1=random.Random(3)
    for i in range(9):tb(2,3+rnd(i)*4,1.6,mat('kb%d'%(i%4),[0xf5b26a,0xf08a78,0xf7d98a,0x8ac8d8][i%4],.7),-8.5+i*2.1,1.6,-7,.08)
    for x in(-2.6,2.9):ttube([(x,0,-3.5),(x,2.2,-3.5)],[1,.7],mat('trk',0x7a5230,.8),None,.2);[tball(.95-q*.15,x+rnd(q)*.6-.3,2.5+q*.55,-3.5,mat('lf0',0x3f9f48,.8,bump=.6,bs=5)) for q in range(4)]
    k=person(OUT['kan']);pk=mat('pantsK',0,0)
    for n in('armL','armR'):[hide(o) for o in k[n+'P']]
    for s in(-1,1):box((.34,.5,.24),(s*.56,-.02,.1),pk,k['torso'],.08)
    l=bpy.data.lights.new('s','SUN');l.energy=2.3;l.color=(1,.9,.75);l.angle=.1;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(.75,-.45,0);tarea((3,3,6),(0,2,0),70,(1,.95,.9),3)
    def act(t):a=amp('กันต์');use(k,0,0,0,.14+.05*sin(t*1.3));pose(k,armL=(.12,0,-.1),armR=(.12,0,.1),torso=(.05+.05*a,0,.03*sin(t*1.6)),head=(.03+.1*a,-.1+.12*sin(t*1.1),.07+.06*sin(t*1.7)));fc(k,'กันต์',smile=1.1,brow=-.2 if t<2.4 else .35,browY=.5*bump(1.4,2.6,t))
    return lambda t,u:(act(t),look((.3,2.1,6.2),(0,1.75,0),42,focus=(0,2.4,.4),f=2))
def s12():
    k,n,r=awn();ph=phoneobj();inhand(n,ph,'armR',(.08,.14,-.05),(0,1.2,0))
    def f(t,u):
        j=ss(.3,.6,t);use(n,0,lerp(-.2,.33,j)+sin(clamp((t-.3)/.45)*PI)*.42,lerp(-.42,.65,j));pose(n,legL=(-1.32*(1-j),0,.08),legR=(-1.32*(1-j),0,-.08),armR=(-2.5,0,.02),armL=(-.6*j-1.1*bump(.3,1.1,t),0,.5*j+.5*bump(.3,1.1,t)),torso=(.38*bump(-.1,.36,t)+.2*bump(.7,1.05,t),0,0));squash(n,.13*bump(.05,.34,t)-.09*bump(.34,.72,t)+.15*bump(.72,1.0,t));fc(n,'นที',eye=1.3,browY=1.4,brow=-.3,smile=.3,nob=1);look((.5,2.7,6.9-u*.5),(0,2.0,.5),42,focus=(0,2.6,1.1),f=1.8);r.tick(t)
    return f
def s13():
    k,n,r=awn();ph=phoneobj();inhand(n,ph,'armR',(.08,.14,-.05),(0,1.2,0));sc,_=scooter();pos(sc,2.2,0,1.6);rot(sc,0,.5,0);P,_=parcel();pos(P,1.85,1.24,.98);rot(P,0,.5,0);P.scale=(.75,)*3;L=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT']
    def f(t,u):
        q=ss(2,5,t);use(n,-.35,.33,.4,.4);pose(n,armR=(-2.5,0,.02),armL=(-.05,0,.06));fc(n,smile=lerp(.9,.3,q),lx=.5)
        for o,e in L:
            if o is not k:o.data.energy=e*lerp(1,.45,q)
        k.data.color=(lerp(1,.35,q),lerp(.8,.5,q),lerp(.66,1,q));k.data.energy=lerp(330,360,q);look((lerp(1.3,.6,u),lerp(2.7,2.9,u),lerp(6.8,4.8,ss(0,6,t))),(lerp(.55,-.2,ss(0,6,t)),2.0,.4),42,focus=(-.3,2.6,.8),f=2);r.tick(t)
    return f
def s15():
    sky(0x1c1c78,0x9a62d8,.85);tb(80,.2,60,brick('road',0x85809a,0x726d8a,0x3e3a52,floor=1,bw=1.7,bh=.85,wetness=1),0,-.1,8,0);G=brick('ruinw',0x8f8ea8,0x7e7d98,0x38386a,bw=1.3,bh=.6);tb(8.8,24,8,G,0,12,-7,.08);dk=mat('hole',0x05070d,.4,.5);fr=mat('rfr',0x78839c,.8,bump=.5,bs=4);pl=mat('plank',0x7a5a3a,.8,bump=.5,bs=6);R1=random.Random(3)
    for a in range(5):
        for k in range(9):
            if k==0 and a in(1,2,3):continue
            x,y=-3.4+a*1.7,1.8+k*2.45;tb(1.15,1.6,.1,dk,x,y,-2.97,.01);tb(1.35,.14,.3,fr,x,y-.87,-2.9,.03)
            if R1.random()<.3:[tb(1.5,.18,.06,pl,x,y+q*.35,-2.86,.02,rz=R1.uniform(-.25,.25)) for q in(-1,.6)]
            elif R1.random()<.25:tb(1.0,1.5,.02,mat('faint',0x5a78c0,.3,emit=.25),x,y,-2.9,0)
    tb(3.2,4,.3,mat('blk',0x05060a,.9),0,2,-2.95,0);[tb(.5,4.3,.9,fr,s*1.9,2.15,-2.6,.05) for s in(-1,1)];tb(4.8,.5,1.7,fr,0,4.5,-2.3,.05)
    for i in range(16):
        if not 5<i<10:x=-7.4+i;tb(.1,2.4,.1,mat('fen',0x20242f,.4,metal=.6),x,1.2,2.6,.02)
    for s in(-1,1):tb(5.4,.09,.09,mat('fen',0,0),s*4.7,2.15,2.6,.02)
    tb(1.7,.62,.08,mat('sgb',0x18151f,.5),2.9,1.9,2.72,.02);card(1.6,.5,signm('no','ห้ามเข้า','#ff5a4a'),2.9,1.9,2.78)
    for i in range(14):tb(.3+rnd(i)*.7,.25+rnd(i+4)*.4,.5,fr,-6+i*.95,.12,.4+rnd(i+9)*2.0,.06,ry=rnd(i)*3)
    for i,x in enumerate((-17,-11.5,11.5,17,23,-23)):tower(x,-20,7,6,12+rnd(i)*12,0,i)
    B1=[bolt(3.6,-30,34,6,5,.12),bolt(-5.4,-30,34,8,9,.12)];n=person(OUT['nt']);P,_=parcel();r=Rain(620,7,(-3,9),10);tarea((-6,9,9),(0,2,2),700,(.6,.72,1),4);tarea((5,3,-1),(.2,1.5,4),180,(1,.6,.35),1.5);fl=tarea((0,18,10),(0,6,-3),0,(.75,.85,1),8)
    def f(t,u):
        z=5.0-1.17*ss(-.3,1.35,t)+1.17*ss(-.3,1.35,0)*(1-ss(0,1.35,t));use(n,.35,0,z,PI);pose(n,armL=(-.95,0,0),armR=(-.95,0,0),head=(-.38*ss(1.2,1.7,t),0,0))
        stride(n,5.0-z,1.17,.34)
        pos(P,.35,1.45,z-.85);rot(P,0,PI,0);P.scale=(.8,)*3;q=flash();hide(B1[0],not(q>.35 and NOW<70.5));hide(B1[1],not(q>.35 and NOW>70.5));fl.data.energy=4500*q;look((-1.0,.9,12.4-u*.7),(.1,5.0+u*1.4,-3),64,f=None);r.tick(t)
    return f
def s16():
    sky(0x141440,0x141440,.45);w=brick('sw',0x8480b0,0x7470a2,0x44406e);s=mat('st',0x9098a8,.7,bump=.4,bs=5);[tb(4,.36,.8,s,0,i*.36,-i*.7,.03) for i in range(24)]
    for k in(-1,1):
        tb(.3,26,32,w,k*2.15,6,-6,0);ttube([(k*1.85,1.2+.18,.3),(k*1.85,1.2+22*.36,-15.4)],1,mat('rail',0x8a4a30,.4,.3),None,.05)
        for i in range(8):tb(.02,.4+rnd(i+k)*1.1,.5+rnd(i+3+k)*1.4,mat('stn',0x5c6478,.9),k*1.99,2+i*1.0+rnd(i),-i*2,.0)
    tb(4,14,.3,w,0,14,-16.5,0);m=mat('lampS',0xfff0c8,.4,emit=16);tb(.8,.12,.3,m,0,8.2,-7.2,.03);L=tarea((0,8.0,-7.0),(0,2.5,-3.5),700,(1,.86,.62),.8);tarea((1,9,8),(0,5,-4),650,(.55,.68,1),3);n=person(OUT['nt']);P,_=parcel();em=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    def f(t,u):
        q=1 if rnd(int(t*11))>.36 else .15;L.data.energy=700*q;em.default_value=16*q;z=-2-t*1.55*1.05;y=(-z/.7)*.36+.18;use(n,0,y,z,PI);pose(n,armL=(-.95,0,0),armR=(-.95,0,0));stride(n,-2-z,99,.6,step=.7);n['torso'].rotation_euler[0]+=.1;pos(P,0,y+1.45,z-.85);P.scale=(.8,)*3;look((1.0,y+2.6,z+5.0),(0,y+1.7,z-1.5),50,sin(t*2)*.02,focus=(0,y+2,z),f=2.8)
    return f
def rf(z0=-5,z1=4,n=520,sx=5):
    n=n//2
    S=roof();S['rain']=Rain(n,sx,(z0,z1));rot(S['D'],0,-1.9,0)
    def b():q=flash();S['fl'].data.energy=5200*q;S['B'].inputs[1].default_value=.8+1.6*q
    S['f']=b;return S
def hold2(n,P,x,y,z,ry=0,s=.8):pos(P,x,y,z);rot(P,0,ry,0);P.scale=(s,)*3
def s17():
    S=rf(-4,2.4);n=person(OUT['nt']);P,_=parcel();tarea((1.5,3.4,1.5),(0,2,-4),120,(1,.82,.62),1.5)
    def f(t,u):
        S['f']();rot(S['D'],0,-1.95*ss(.25,.75,t),0);w=ss(.8,1.7,t);z=lerp(-6.7,-3.9,w);a=sin(ss(2.2,4.6,t)*PI*2);use(n,0,0,z);pose(n,armL=(-.95,0,0),armR=(-.95,0,0),head=(0,a*.5,0))
        stride(n,2.8*w,2.8,.46)
        fc(n,'นที',brow=-.6,smile=.5,lx=a*.8);hold2(n,P,0,1.45,z+.85);look((.7,2.3,3.0-u*.5),(0,1.9,-4.4),42,focus=(0,2.4,z+.5),f=2.4);S['rain'].tick(t)
    return f
def s18():
    S=rf(-6,11,620,8);n=person(OUT['nt']);P,_=parcel()
    def f(t,u):
        S['f']();z=lerp(-1.2,1.6,ss(0,3,t));use(n,0,0,z);pose(n,armL=(-.95,0,0),armR=(-.95,0,0),head=(0,sin(t*1.6)*.6,0))
        stride(n,z+1.2,2.8,.42)
        fc(n,'นที',brow=-.8,smile=-.2);hold2(n,P,0,1.45,z+.85);look((6.0-u,9.5+u*1.2,12.2),(0,.6,-.6),48,-.03,f=None);S['rain'].tick(t,y=4)
    return f
def s19():
    S=rf(1.9,3.6,120,2);n=person(OUT['nt']);P,_=parcel();th=empty();sk=mat('skinN',0xf3b98e,.42);tb(.24,.5,.2,sk,0,0,0,.09,th);tball(.09,0,.16,.09,mat('nail',0xffd8c0,.3,.4),th,(1,1.1,.3));tarea((.8,2.6,4),(0,1.4,1.6),26,(1,.95,.82),.6)
    def f(t,u):S['f']();k=ss(.3,1.5,t);use(n,0,-.42,.62);pose(n,armL=(-1.15,0,0),armR=(-1.1,0,0));fc(n,'นที',brow=-.6,ly=.9,smile=-.3);hold2(n,P,0,1.2,1.5,0,1);pos(th,lerp(-.42,.45,k),1.38+sin(k*9)*.03,1.96);rot(th,-.15,0,.12);look((.12-u*.1,1.75,4.4-u*.95),(0,1.47,1.6),33,.02,focus=(0,1.46,1.85),f=2.2);S['rain'].tick(t)
    return f
def s20():
    S=rf(2.4,4.4,160,2.5);n=person(OUT['nt']);tarea((0,1.2,3.6),(0,2.5,2),32,(1,.92,.78),.6)
    def f(t,u):S['f']();k=ss(.2,1.2,t);use(n,0,0,1.6);pose(n,armL=(-.95,0,0),armR=(-.95,0,0),head=(.12*(1-k)+.12*bump(.1,.45,t),0,0),torso=(-.1*ss(.3,.55,t),0,0));squash(n,.06*bump(.1,.4,t)-.04*bump(.35,.7,t));fc(n,'นที',eye=lerp(.95,1.35,k),browY=k*1.3,brow=-.8,smile=-.9,ly=1-k,nob=1);look((-.2,2.45,5.6-u),(0,2.42,1.6),34,-.03,focus=(0,2.5,2.1),f=1.8);S['rain'].tick(t)
    return f
def mglight(E):
    m=bpy.data.materials['mag'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];m.default_value=E
def s21():
    S=rf(-3,2,300);n=person(OUT['nt']);P,op=parcel();M=magic(1,14);M2=magic(1,14);gl=tarea((0,1.4,2.5),(0,2.6,1.9),0,(.25,.7,1),.5)
    def f(t,u):
        S['f']();o=ss(.3,1,t);g=ss(1.2,1.9,t);use(n,0,0,1.55);pose(n,armL=(-1.2,0,.12-o*.2),armR=(-1.2,0,-.12+o*.2),torso=(.1*bump(0,.6,t)-.2*bump(1.2,2.0,t)-.05*ss(1.3,1.6,t),0,0),head=(.3-.22*ss(1.25,1.5,t),0,0));squash(n,.08*bump(1.15,1.45,t)-.05*bump(1.4,1.8,t));fc(n,'นที',ly=1,eye=1.15,brow=-.6,smile=-.4);hold2(n,P,0,1.1,2.5,0,1);op(o);s=.33*g+.001;M.scale=(s,s,s);pos(M,0,1.17,2.5);spin(M,-t*1.4);s=1.3*ss(1.6,2.6,t)+.001;M2.scale=(s,s,s);pos(M2,0,1.75+g*.1,2.5);spin(M2,t*.8);gl.data.energy=13*g;look((.4,3.9-u*.2,6.6-u*.6),(0,1.8,1.9),42,.04,focus=(0,2.4,2.1),f=2.4);S['rain'].tick(t)
    return f
def s22():
    S=rf(-4,6);n=person(OUT['nt']);K=mkkiller();P,op=parcel();op(1);tarea((.75,1.6,3.6),(.75,2.6,3.0),26,(.25,.7,1),.5);tarea((-3.5,4.5,-3),(-1,2,0),420,(.6,.75,1),2)
    def f(t,u):S['f']();use(n,.8,0,2.6);pose(n,armL=(-1.1,0,0),armR=(-1.1,0,0),head=(.35,0,0));fc(n,ly=1,brow=-.6,smile=-.5);hold2(n,P,.8,1.25,3.5);pos(K['root'],-1.0,0,.2);rot(K['root'],0,.12,0);hide(K['root'],NOW<103.6);hide(K['smile']);look((.55,2.3,9.0-u*.7),(-.1,1.85,0),38,focus=(.8,2.4,3),f=3.4);S['rain'].tick(t)
    return f
def s23():
    S=rf(-1.4,6,360);n=person(OUT['nt']);P,op=parcel();op(1);tarea((1.3,.7,2.6),(.3,2.2,3.2),40,(.25,.7,1),.5);tarea((-2,3,-2),(.3,2.2,3),90,(.8,.86,1),2)
    def f(t,u):
        S['f']();w=ss(.25,.7,t);use(n,.2,0,2.8+ss(.6,1.1,t)*.5,PI*w-.22*bump(0,.3,t));pose(n,head=(0,.75*bump(.12,.62,t),0),armL=(-1.1+w*.5,0,.35*w),armR=(-1.1+w*.4,0,-.35*w),torso=(-.1*w-.2*bump(.55,1.2,t),0,0));squash(n,.1*bump(.02,.3,t)+.08*bump(.6,.95,t));fc(n,'นที',eye=1.35,browY=1.2,brow=-.9,smile=-.9,nob=1);q=clamp((t-.25)/.55);hold2(n,P,.2+q*1.0,max(0,1.3*(1-q*q)),3.6-q*1.1,q*1.2);look((-.7,2.2,-2.5+u*.5),(.35,1.85,3.1),42,.04,focus=(.2,2.4,2.8),f=2.2);S['rain'].tick(t)
    return f
def kmove(K,x,z,t,a=.3,ry=0):pos(K['root'],x,abs(sin(t*4))*.05,z);rot(K['root'],0,ry,sin(t*4)*.015)
def s24():
    S=rf(-5,3.6);K=mkkiller();tarea((-2.6,4.5,-5),(0,2,-1),520,(.6,.75,1),2);tarea((2.6,1.6,3.4),(0,2,-1),90,(.45,.6,1),2)
    def f(t,u):S['f']();z=-3+t*.62;kmove(K,0,z,t);rot(K['armL'],sin(t*4)*.18,0,.04);rot(K['armR'],-sin(t*4)*.18*(1-ss(2,2.6,t))+.25*bump(1.9,2.5,t)-.8*ss(2.4,2.9,t),0,-.1);rot(K['head'],.1-.12*ss(3.4,4.2,t),0,.1*ss(3.4,4.4,t));look((.55,.7,5.0-u*.2),(0,2.05,-1),50,.05,focus=(0,2.5,z),f=2.8);S['rain'].tick(t)
    return f
def s25():
    S=rf(1,12,560,8);K=mkkiller();n=person(OUT['nt']);tarea((-3,5,1),(0,1.5,5),420,(.6,.75,1),2);tarea((6,2.5,10),(0,1.8,7),180,(1,.62,.4),2)
    def f(t,u):
        S['f']();b=ss(.2,2.6,t);use(n,0,0,lerp(5.2,8.0,b),PI);pose(n,armL=(-1.5+sin(t*9)*.1,0,.3),armR=(-1.5-sin(t*9)*.1,0,-.3),torso=(-.1,0,0))
        stride(n,-2.8*b,2.8,.44)
        if t>2.45:k=math.exp(-(t-2.45)*.7);rot(n['root'],.16*bump(2.45,3.1,t)+sin((t-2.6)*6)*.05*k,PI,0);n['armL'].rotation_euler[1]+=.9*bump(2.45,3.6,t);n['armR'].rotation_euler[1]-=.9*bump(2.5,3.5,t)
        fc(n,'นที',eye=1.3,brow=-1.1,browY=1,smile=-1,nob=1);kmove(K,0,lerp(2.6,5.2,u),t);rot(K['armR'],-.35*u,0,0);look((10.8-u*.6,3.4,7.6),(0,1.6,6.0+u*.5),59,-.05,focus=(0,2,7),f=5);S['rain'].tick(t)
    return f
def s26():
    S=rf(4.9,7.6,240,3);K=mkkiller();tarea((-2.4,4.6,3.2),(0,2.8,4.6),260,(.6,.75,1),1.5);tarea((2.4,2.4,7.6),(0,2.7,4.6),50,(.5,.64,1),1.5)
    def f(t,u):S['f']();pos(K['root'],0,0,4.6);rot(K['head'],.12-ss(2,4,t)*.1,0,sin(t*.8)*.03);hide(K['smile'],t<1.7);v=bpy.data.materials['smile'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];v.default_value=1.1*ss(1.6,2.8,t);look((.3,2.6,9.0-u*1.2),(0,2.75,4.6),36,focus=(0,2.8,5),f=2.2);S['rain'].tick(t)
    return f
def s27():
    S=rf(3,7.6,260,3);K=mkkiller();tarea((.8,3.6,8.0),(-.7,2.1,5.6),75,(.85,.92,1),1);tarea((-3,3,4),(-.7,2.1,5.6),200,(.5,.65,1),1.5)
    def f(t,u):S['f']();p=ss(.9,3.4,t);pos(K['root'],0,0,lerp(3.95,4.7,p));rot(K['root'],.1*p,0,0);rot(K['armR'],-1.45,0,0);rot(K['armL'],.2,0,0);look((.15,3.1,7.9),(-.88,2.12,5.6),41,.06,focus=(-.72,2.2,lerp(5.15,5.95,p)),f=3);S['rain'].tick(t*.12)
    return f
def s28():
    S=rf(7,14,420,5);K=mkkiller();n=person(OUT['nt']);k=tarea((2,3,3),(0,0,0),300,(1,.75,.5),2);r=S['rain']
    def f(t,u):S['f']();y=-1.5-t*4.4;z=11.2+t*.35;use(n,0,y,z);rot(n['root'],-1.15-t*.06,PI,0,'YXZ');fallpose(n,t);rot(n['armR'],-1.7,0,0);fc(n,eye=1.35,brow=-1,browY=1.2,nob=1,mouth=.35);pos(K['root'],-1.15,0,8.45);rot(K['head'],.5,0,0);rot(K['armR'],-.9*(1-ss(.5,1.5,t)),0,0);pos(k,2,y+4,z+1);k.rotation_euler=(V((0,-z,y))-k.location).to_track_quat('-Z','Y').to_euler();look((.9,9.8,6.9),(-.15,-2.6-t*2.2,11.4+t*.2),54,.06,focus=(0,y,z),f=8);r.tick(t*.6,15,0,2)
    return f
def s30():
    sky(0,0,0);p=tball(.05,0,0,0,mat('pt',0x7ad0ff,.4,emit=10))
    def f(t,u):pos(p,sin(t*.7)*.5,-1+t*.45,0);look((0,0,9),(0,0,0),50,f=None)
    return f
def s31():
    S=voidset();n=person(OUT['nt'])
    def f(t,u):vtick(S,t,ss(.2,1.6,t));use(n,0,1.2+sin(t)*.12,0,t*.12);soul(n,t);fc(n,eye=.1,smile=0);look((0,lerp(9.5,6.6,ss(0,6,t)),lerp(13,10.5,u)),(0,1.5,0),52,lerp(.12,-.04,u),f=None)
    return f
def s32():
    S=voidset();n=person(OUT['nt'])
    def f(t,u):vtick(S,t,1);use(n,0,1.2+sin(t)*.12,0,-.08);soul(n,t);rot(n['head'],0,sin(t*1.5)*.45,0);fc(n,'นที',eye=1.15,brow=-.8,browY=.6,smile=-.4,lx=sin(t*1.5)*.8);look((.3,3.9,8.6-u*.5),(0,3.6,0),46,focus=(0,3.6,.4),f=3)
    return f
def s33():
    S=voidset();return lambda t,u:(vtick(S,t,1),look((0,2.5,12),(0,2.5,0),50,f=None))
def s34():
    sky(0x9fd8ff,0xffffff,1.0);tb(20,.2,20,mat('lawn2',0x4fa83c,.85,bump=.8,bs=5),0,-.42,-2,0);n=person(OUT['ren']);r=random.Random(4);G=[]
    for i in range(420):
        x,z=r.uniform(-2.4,2.4),r.uniform(-4.8,.3)
        if abs(x)<.72 and z>-3.0:continue
        h=r.uniform(.3,.62);G.append((ttube([(0,0,0),(r.uniform(-.1,.1),h*.6,r.uniform(-.1,.1)),(r.uniform(-.25,.25),h,r.uniform(-.2,.2))],[1,.8,.03],mat('bl%d'%(i%3),[0x58b63f,0x74cc4a,0x3f9a38][i%3],.6),None,.035),i));pos(G[-1][0],x,-.34,z)
    for i in range(16):
        s=1 if i%2 else -1;x,z=s*r.uniform(.85,1.7),r.uniform(-4.2,-.6)
        for k in range(5):tball(.05,x+cos(k*1.256)*.07,.26,z+sin(k*1.256)*.07,mat('pet%d'%(i%2),[0xffffff,0xffa8cc][i%2],.6),None,(1,.4,1))
        tball(.045,x,.28,z,mat('pc',0xffc830,.6),None,(1,.6,1))
    l=bpy.data.lights.new('s','SUN');l.energy=3.0;l.color=(1,.92,.76);l.angle=.12;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(.55,-.5,0)
    def f(t,u):
        use(n,0,0,0);rot(n['root'],-PI/2,0,0);e=0 if t<1.5 else ss(1.5,1.62,t)*1.3-ss(1.75,1.85,t)*.9+ss(1.95,2.1,t)*.7;n['F'].draw(eye=max(.05,e),smile=-.1,brow=-.4,browY=.8 if e>.5 else 0,mouth=.25 if t>1.6 else 0);look((0,4.2-u*.75,-2.5),(0,.4,-2.5),36,.06,(0,0,-1),(0,.5,-2.5),2.4)
        for g,i in G[::3]:g.rotation_euler[1]=sin(t*2+i)*.12
    return f
def s35():
    D=skyset()
    def f(t,u):
        for k,(i,y) in enumerate(D['isl']):i.location.z=y+sin(t*.8+k)*.6
        d=D['d'];pos(d,lerp(30,-26,ss(-.6,5.2,t)),lerp(50,63,u),-46);rot(d,.1,-PI/2+.75,-.35);d.scale=(2.5,)*3
        for w,s in D['w']:rot(w,0,0,s*sin(t*6)*.55)
        a=lerp(.62,.86,ss(0,5,t));look((0,1,0),(0,1+sin(a)*10,-cos(a)*10),54,.03,f=None)
    return f
PET=(0xffa8cc,0xffd0e4,0xff8ab8)
class Ribbons:
    def __init__(s,*a,**k):s.g=empty()
    def tick(s,*a,**k):pass
def fxs(sid):
    P=[]
    if sid in(1,28,29):
        c=Cubes(60,3.2,7,(0x8fd8ff,0xc09aff,0xffe08a) if sid!=29 else (0xffd070,0xffe8b0,0xffb0c8),emit=3.5,size=.06);P.append(lambda t:c.tick(t,0,{1:62-t*4,29:46-t*3,28:-1.5-t*4.4}[sid]-3,{28:11.2}.get(sid,-2),1.6))
    if sid in(3,4,5,8):
        c=Cubes(26,2.6,4,(0xffd070,0xffe8b0),emit=2.2,size=.03);P.append(lambda t:c.tick(t,-14+t*4.2 if sid==3 else 0,.4,.5,.3))
    if sid==11:
        c=Cubes(46,3,5,PET,emit=.5,size=.07);P.append(lambda t:c.tick(-t,0,0,.5,.7))
    if sid==21:
        b=Ribbons(8,4.6,3,(0x0a90ff,0x6a18ff,0x08e8b0,0xf020b0));c=Cubes(70,2.0,5,(0x7ae0ff,0xb08aff,0xffffff),emit=5,size=.06);hide(b.g)
        def f(t):on=t>1.25;hide(b.g,not on);b.tick(max(0,t-1.25)*1.1,0,.5,.1,.95);k=ss(1.3,2.2,t);[setattr(o[0],'scale',(k,k,k)) for o in c.L];c.tick(t,0,.3,2.2,1.4)
        P.append(f)
    if sid in(22,24,25,26):
        c=Cubes(46,1.5,4,(0x9a4aff,0xd060ff,0x5a30d0),emit=3.5,size=.06,seed=5);b=Ribbons(4,3.2,6,(0x6a10ff,0xa010ff))
        def f(t):
            u=t/SH[sid]['dur'];x,z={22:(-1,.2),24:(0,-3+t*.62),25:(0,lerp(2.6,5.2,u)),26:(0,4.2)}[sid];q=NOW>=103.6;[hide(o[0],not q) for o in c.L];hide(b.g,not q or sid in(22,26));c.tick(t,x,0,z,.9);b.tick(1+t*.5 if sid!=26 else t*.6,x,0,z,.85)
        P.append(f)
    if sid in(31,32,33):
        b=Ribbons(12 if sid!=32 else 8,7,7);c=Cubes(110,4.5,8,(0xffe08a,0x8fe8ff,0xd09aff,0xff9ad0),emit=4,size=.08)
        def f(t):b.tick(t*.75 if sid==31 else 1.0+t*.1,0,-.6,0,{31:1.35,32:1.9,33:2}[sid]);c.tick(t,0,-2,0,1.2 if sid!=33 else 2)
        P.append(f)
    if sid in(34,35):
        c=Cubes(40 if sid==34 else 60,1.6 if sid==34 else 4,3 if sid==34 else 8,PET,emit=.6,size=.05 if sid==34 else .09)
        P.append((lambda t:c.tick(-t*.5,0,.8,-2.5,.6)) if sid==34 else (lambda t:c.tick(-t,0,1,-7,.8)))
    return P
def line(a,b,sag,n,seed,cols,y=0,w=(.7,1.0)):
    R=random.Random(seed);P=[tuple(lerp(a[k],b[k],i/12)-(sag*4*(i/12)*(1-i/12) if k==1 else 0) for k in range(3)) for i in range(13)];ttube(P,1,mat('wire',0x1a1630,.7),None,.018);ang=-math.atan2(b[2]-a[2],b[0]-a[0])
    for i in range(n):q=(i+.5)/n;c=cols[i%len(cols)];s=R.uniform(.85,1.15);banner(lerp(a[0],b[0],q),lerp(a[1],b[1],q)-sag*4*q*(1-q),lerp(a[2],b[2],q),w[0]*s,w[1]*s,cloth('fl%x'%c,c,.35),None,ang,R.random()*6,.1,0)
FC=(0xe8553c,0xf2b632,0x3f8fd0,0xf4ead6,0x7a4fc8)
def dress(sid):
    wd=cloth('crate',0x9a6238);ir=mat('iron',0x3a3a4c,.4,metal=.7)
    if sid in(3,14):
        for i in range(5):line((-22+i*13,8.2,-8),(-19+i*13,8.2,8),1.3,7,i,FC,w=(.95,1.15))
        for i in range(14):
            for s in(-1,1):x=-54+i*9+(4.5 if s>0 else 0);beam((x,5.5,s*4.05),(x,.05,s*3.9),.28,1.9,(1,.62,.28),.22) if sid==3 or i>5 else None
        for i in range(12):x=-30+i*5.3;s=1 if i%2 else -1;tb(.8,.8,.8,wd,x,.62,s*7.1,.05,ry=i);tb(.55,.55,.55,wd,x+.2,1.3,s*7.15,.04,ry=i*2)
    if sid in(6,7,9,12,13):
        for x in(-3.0,2.7):beam((x,2.7,-.5),(x*.9,.35,-.1),.25,1.1,(1,.5,.18),.3)
        for x,y,q in((-3.7,.72,.8),(-3.6,1.38,.5),(3.6,.72,.8),(3.0,.58,.5)):tb(q,q,q,wd,x,y,-.2,.05,ry=x)
        for x in(-4.3,4.2):tball(.42,x,.95,.35,mat('leaf',0x3f9a4a,.6),None,(1,1.3,1));tb(.5,.5,.5,mat('potp',0xd87a4a,.6),x,.5,.35,.06)
    if sid==8:
        beam((1.5,4.3,-2.7),(-.6,1.3,.6),.9,1.5,(.35,.5,1),.18)
        for i in range(6):o=empty();pos(o,-3.0+i*.55,5.3,-1.2);tb(.03,.5,.03,ir,0,-.2,0,0,o);tb(.26,.3,.08,mat('pan%d'%(i%3),[0xc8743a,0x4a4a58,0xe0b060][i%3],.3,metal=.6),0,-.55,0,.04,o);TICK.append(lambda t,o=o,i=i:rot(o,0,0,.05*sin(t*1.6+i)))
    if sid==11:line((-5,5.2,-2.6),(5,5.2,-2.6),.8,11,2,FC,w=(.5,.6))
    if sid==16:
        beam((0,8.1,-7.0),(0,2.6,-5.2),.3,1.6,(1,.8,.5),.12);pp=mat('pipe',0x9a5a3a,.4,.2,metal=.5)
        for s in(-1,1):
            ttube([(s*1.93,9.6,2),(s*1.93,9.6,-15)],1,pp,None,.09);ttube([(s*1.9,10.1,2),(s*1.9,10.1,-15)],1,ir,None,.06)
            for i in range(4):
                z=-1.2-i*3.2;y=(-z/.7)*.36+2.7
                if (i+(s>0))%2:tb(.05,1.5,1.0,mat('nwin',0x7a6aff,.4,emit=2.2),s*1.99,y+.7,z,.02);[tb(.09,1.62,.09,wd,s*1.97,y+.7,z+q*.5,.01) for q in(-1,0,1)];tb(.09,.09,1.1,wd,s*1.97,y+.7,z,.01);beam((s*1.95,y+.7,z),(-s*1.2,y-2.2,z+.4),.5,.8,(.45,.35,1),.13);tarea((s*1.8,y+.7,z),(-s,y-2,z),60,(.5,.42,1),.8)
                else:tb(.03,.85,.62,cloth('pos%d'%i,[0xd8b060,0xb0563c,0x5a8a9a,0xc8a0b0][i],.8),s*1.985,y,z,.0,rx=.08*(i-1.5));tb(.035,.12,.4,mat('posd',0x3a2a2a,.8),s*1.98,y+.2,z,0,rx=.08*(i-1.5))
    if sid in(15,):
        for x in(-3.9,3.9):banner(x,13.5,-2.7,1.5,4.2,cloth('ruinfl',0x7a3a4a,.8),None,0,x,.3,.0)
        beam((.05,4.3,-1.9),(.2,.05,.8),.3,1.7,(1,.55,.25),.3);tb(.4,.16,.3,mat('dl',0xffa24a,.4,emit=12),0,4.2,-1.6,.03)
        for x,y,z,q in((-3.2,.4,-1.6,.8),(-3.0,1.05,-1.7,.5),(3.4,.4,-1.4,.8),(4.2,.35,-.8,.7)):tb(q,q,q,wd,x,y,z,.05,ry=x*2)
    if 17<=sid<=27:
        beam((0,4.6,-4.7),(0,.05,-3.4),.3,2.1,(1,.52,.2),.3 if sid!=17 else .07);line((-8.4,4.6,-2.5),(-1.9,4.6,-5.4),.7,6,3,(0xf4ead6,0xe8703c,0x5a7ac8,0xf2c652),w=(.75,.95));line((1.9,4.6,-5.4),(8.4,4.6,-1.5),.7,5,4,(0x7a4fc8,0xf4ead6,0xe8553c),w=(.75,.95))
        for x,z in((-8.2,1.5),(8.2,3.8)):tb(.12,4.2,.12,ir,x,2.1,z,.02);banner(x,4.1,z,1.6,1.0,cloth('rf',0xc83a4a,.4),None,0 if x<0 else PI,x,.22,0,1)
    if sid==35:
        D=[o for o in bpy.data.objects if o.name.startswith('mo')]
        for i,(x,y,z) in enumerate(((-1.75,5.6,-3.2),(1.7,5.9,-3.4))):
            ttube([(x*1.7,y-3,z),(x*1.3,y-.6,z),(x*.9,y+.8,z-.4)],[1,.8,.4],mat('trk',0x7a5230,.8),None,.16);[tball(.62-q*.1,x*(1.25-q*.16),y+.1+q*.34,z-.1*q,mat('lf%d'%(q%2),[0x3f9f48,0x6cc04a][q%2],.8,bump=.6,bs=5)) for q in range(4)]
        wh=mat('bird',0x2c3a6a,.7)
        for i in range(9):
            g=empty();W=[]
            for s in(-1,1):w=empty(g);tb(1.3,.08,.5,wh,s*.65,0,0,.02,w);W.append((w,s))
            tb(.3,.25,1.0,wh,0,0,0,.05,g)
            def tk(t,g=g,W=W,i=i):pos(g,-20+i*2.6+t*2.6,104+abs(i-4)*1.6+sin(t*1.3+i)*.5,-70);rot(g,0,-1.0,0);[rot(w,0,0,s*sin(t*9+i)*.6) for w,s in W]
            TICK.append(tk)
        sh=empty();tb(5,1.2,1.8,wd,0,0,0,.2,sh);tb(5.4,.3,2.0,cloth('crate2',0x6a3f24),0,.65,0,.05,sh);o=multi([((0,0,4.2),(7,2.6,2.6)),((0,0,4.2),(5.4,3.1,3.1)),((0,0,4.2),(8.2,1.7,1.7))],cloth('ball',0xe8553c,.3),sh,.1);[ttube([(x,.7,z),(x*1.1,3.2,z)],1,mat('wire',0x1a1630,.7),sh,.05) for x in(-2,2) for z in(-.8,.8)];[tb(.12,3.2,3.2,mat('gold',0xe8b040,.3,metal=1),x,4.2,0,.05,sh) for x in(-1.6,1.6)];sh.scale=(1.3,)*3;TICK.append(lambda t:(pos(sh,9-t*.9,84+sin(t*.9)*.5,-62),rot(sh,0,.35,sin(t*.8)*.04)))
        banner(3.9,6.6,.4,1.6,1.0,cloth('cfl',0xf2b632,.3),None,0,1,.2,0,1)
def run(sid,frames,w,spp,th,out):
    global NOW,CAM
    import rig;rig.CAM=None;perf.CH.clear();TICK.clear();global LBL;LBL=None
    s=reset();s.cycles.max_bounces=4;s.cycles.denoising_prefilter='FAST';s.cycles.denoising_quality='BALANCED';s.cycles.samples=spp;s.render.resolution_x=w;s.render.resolution_y=round(w*16/9);s.render.threads_mode='FIXED';s.render.threads=th;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.view_settings.exposure=.12
    s.view_settings.look='AgX - Medium High Contrast';f=globals()['s%d'%sid]();dress(sid);fx=fxs(sid);RL=None if sid in(2,10,19,27,30,33,35) else [area((0,0,0),(0,0,-1),e,c,z) for e,c,z in((150,(1,.5,.22),1.2),(170,(.45,.35,1),1.4),(85,(1,.86,.72),1.8))];S=SH[sid];n=0
    for k in frames:
        p=out%k
        if os.path.exists(p):continue
        T0=k/30 if isinstance(k,int) else k;t=T0-S['start'];t0=time.time();perf.perform(f,t,S['dur'],lambda q:globals().__setitem__('NOW',S['start']+q));NOW=T0;[q(t) for q in fx]
        if RL:
            F=rig.FOC;d=(F-rig.EYE);tp=abs(d.normalized().z)>.8;d=V((0,1,0)) if tp else V((d.x,d.y,0)).normalized();sx=V((-d.y,d.x,0))
            for l,o in zip(RL,(d*1.5+sx*1.9+V((0,0,1.3)),d*1.4-sx*2.0+V((0,0,.9)),d*-2.6+sx*1.3+V((0,0,1.5)))):l.location=F+o;l.rotation_euler=(-o).to_track_quat('-Z','Y').to_euler()
        s.render.filepath=p[:-4]+'_tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(p[:-4]+'_tmp.jpg',p);n+=1
        if n<5 or n%12==0:print('OK',sid,k,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        os.makedirs('st',exist_ok=True)
        for a in sys.argv[3].split(','):
            i=int(a.split(':')[0]);q=float(a.split(':')[1]) if ':' in a else .55
            try:run(i,[SH[i]['start']+SH[i]['dur']*q],int(sys.argv[2]),6,int(sys.argv[4]) if len(sys.argv)>4 else 1,'st/%02d'%i+'_%06.2f.jpg')
            except Exception as e:import traceback;print('ERR',i,traceback.format_exc()[-500:],flush=True)
