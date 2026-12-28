"""V8 world: painted anime sky, photo-textured block architecture, weather."""
from move8 import *
X8='/tmp/claude-0/s/924393148190/scratchpad/v8/'
def tex(n,t,sc=2.,tint=None,val=1.,sat=1.,wet=0.,puddle=0.,rough=1.,nor=1.,mixf=.75):
    """box-mapped photo texture in world space, optionally painted over"""
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;tr=m.node_tree;L=tr.links.new;N=tr.nodes.new;b=tr.nodes['Principled BSDF'];I=b.inputs;g=N('ShaderNodeNewGeometry');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/sc,)*3;L(g.outputs['Position'],mp.inputs[0])
    def im(k,d):
        p=glob.glob(X8+'tx/'+t+k+'.*')
        if not p:return None
        i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(p[0],check_existing=True);i.projection='BOX';i.projection_blend=.15;L(mp.outputs[0],i.inputs[0])
        if d:i.image.colorspace_settings.name='Non-Color'
        return i.outputs[0]
    c=im('_diff',0) or im('_col',0);h=N('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L(c,h.inputs['Color']);col=h.outputs[0]
    if tint is not None:
        w=N('ShaderNodeRGBToBW');L(col,w.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=.4;r.inputs[3].default_value=.45;r.inputs[4].default_value=1.25;L(w.outputs[0],r.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[6].default_value=rgb(tint);L(r.outputs[0],x.inputs[7]);y=N('ShaderNodeMix');y.data_type='RGBA';y.inputs[0].default_value=mixf;L(col,y.inputs[6]);L(x.outputs[2],y.inputs[7]);col=y.outputs[2]
    nm=N('ShaderNodeNormalMap');nm.inputs[0].default_value=nor;q=im('_nor_gl',1)
    if q:L(q,nm.inputs[1]);L(nm.outputs[0],I['Normal'])
    ro=im('_rough',1);k=N('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=rough*(1-.45*wet);
    if ro:L(ro,k.inputs[0]);R_=k.outputs[0]
    I['Coat Weight'].default_value=wet*.7;I['Coat Roughness'].default_value=.12
    if puddle:
        z=N('ShaderNodeTexNoise');z.inputs['Scale'].default_value=.45;z.inputs['Detail'].default_value=4;L(g.outputs['Position'],z.inputs['Vector']);s=N('ShaderNodeMapRange');s.interpolation_type='SMOOTHSTEP';s.inputs[1].default_value=.60-puddle*.25;s.inputs[2].default_value=.70-puddle*.25;L(z.outputs[0],s.inputs[0]);y=N('ShaderNodeMix');y.data_type='RGBA';y.blend_type='MULTIPLY';L(s.outputs[0],y.inputs[0]);L(col,y.inputs[6]);y.inputs[7].default_value=(.35,.36,.4,1);col=y.outputs[2];f=N('ShaderNodeMix');f.data_type='FLOAT';L(s.outputs[0],f.inputs[0]);L(R_,f.inputs[2]);f.inputs[3].default_value=.04;R_=f.outputs[0]
        rp=N('ShaderNodeTexNoise');rp.noise_dimensions='4D';rp.name='ripple';rp.inputs['Scale'].default_value=7;L(g.outputs['Position'],rp.inputs['Vector']);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.06;bp.inputs['Distance'].default_value=.03;L(rp.outputs[0],bp.inputs['Height']);vx=N('ShaderNodeMix');vx.data_type='VECTOR';L(s.outputs[0],vx.inputs[0]);L(nm.outputs[0],vx.inputs[4]);L(bp.outputs[0],vx.inputs[5]);L(vx.outputs[1],I['Normal'])
    L(col,I['Base Color']);L(R_,I['Roughness']);return m
def bx(sz,loc,m,r=.03,rot=(0,0,0),tp=(1,1),par=None):
    o=boxm(sz,m,r,tp);o.location=loc;o.rotation_euler=rot
    if par:o.parent=par
    return o
def grp():e=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(e);return e
def dup(e,loc,rot=0,sc=(1,1,1)):
    n=grp();n.location=loc;n.rotation_euler=(0,0,rot);n.scale=sc
    for o in e.children:q=o.copy();bpy.context.collection.objects.link(q);q.parent=n
    return n
def animesky(top,mid,low,cloud=0xffffff,shade=0xb8c4e0,amount=.5,strength=1.,camk=1.,seed=0.,sun=None):
    """cel-painted sky: three-colour gradient with big soft cumulus"""
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;L=t.links.new;N=t.nodes.new;b=t.nodes['Background'];g=N('ShaderNodeTexCoord');x=N('ShaderNodeSeparateXYZ');L(g.outputs['Generated'],x.inputs[0]);r=N('ShaderNodeValToRGB');L(x.outputs[2],r.inputs[0]);e=r.color_ramp.elements;e[0].position=0.;e[0].color=rgb(low);e[1].position=.55;e[1].color=rgb(top);q=e.new(.16);q.color=rgb(mid);col=r.outputs[0]
    if amount:
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.5,1.5,4.2);mp.inputs['Location'].default_value=(seed,seed*.7,0);L(g.outputs['Generated'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.7;n.inputs['Detail'].default_value=6;n.inputs['Roughness'].default_value=.52;L(mp.outputs[0],n.inputs['Vector']);s=N('ShaderNodeMapRange');s.interpolation_type='SMOOTHSTEP';s.inputs[1].default_value=.62-.18*amount;s.inputs[2].default_value=.69-.18*amount;L(n.outputs[0],s.inputs[0])
        m2=N('ShaderNodeMapping');m2.inputs['Location'].default_value=(0,0,-.07);L(mp.outputs[0],m2.inputs[0]);n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.7;n2.inputs['Detail'].default_value=3;L(m2.outputs[0],n2.inputs['Vector']);d=N('ShaderNodeMapRange');d.inputs[1].default_value=.45;d.inputs[2].default_value=.68;L(n2.outputs[0],d.inputs[0]);cm=N('ShaderNodeMix');cm.data_type='RGBA';L(d.outputs[0],cm.inputs[0]);cm.inputs[6].default_value=rgb(cloud);cm.inputs[7].default_value=rgb(shade);h=N('ShaderNodeMapRange');h.inputs[1].default_value=.0;h.inputs[2].default_value=.10;L(x.outputs[2],h.inputs[0]);k=N('ShaderNodeMath');k.operation='MULTIPLY';L(s.outputs[0],k.inputs[0]);L(h.outputs[0],k.inputs[1]);y=N('ShaderNodeMix');y.data_type='RGBA';L(k.outputs[0],y.inputs[0]);L(col,y.inputs[6]);L(cm.outputs[2],y.inputs[7]);col=y.outputs[2]
    L(col,b.inputs[0]);lp=N('ShaderNodeLightPath');f=N('ShaderNodeMix');f.data_type='FLOAT';L(lp.outputs['Is Camera Ray'],f.inputs[0]);f.inputs[2].default_value=strength;f.inputs[3].default_value=strength*camk;L(f.outputs[0],b.inputs[1])
def sun(az,el,e,col,ang=.02):
    d=bpy.data.lights.new('s','SUN');d.energy=e;d.color=col;d.angle=ang;o=bpy.data.objects.new('s',d);bpy.context.collection.objects.link(o);v=V((cos(el)*cos(az),cos(el)*sin(az),sin(el)));o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return o
def area(loc,to,e,col,size=2.):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.color=col;d.size=size;o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def point(loc,e,col,r=.1):d=bpy.data.lights.new('p','POINT');d.energy=e;d.color=col;d.shadow_soft_size=r;o=bpy.data.objects.new('p',d);bpy.context.collection.objects.link(o);o.location=loc;return o
def glow(n,h,e):return mat(n,h,emit=e)
# ---------- town ----------
def house(k):
    rm=random.Random(k*7+1);g=grp();W,D=rm.uniform(4.6,5.8),4.2;H=rm.uniform(4.4,6.2);wall=tex('pl%d'%(k%4),'white_plaster_02',2.4,(0xf6e6c8,0xf2cfa0,0xdfe6e0,0xf0d8c8)[k%4]);st=tex('stb','medieval_blocks_03',2.2);wd=tex('tim','dark_wooden_planks',1.3,(0x5a3a26),mixf=.6);rf=tex('rf%d'%(k%3),'corrugated_iron_02',1.2,(0xc8603a,0x4a7a92,0x9a4a5a)[k%3],mixf=.95,rough=1.3)
    A=lambda *a,**q:bx(*a,par=g,**q);A((W,D,1.3),(0,0,.65),st,r=.05);A((W+.1,D+.1,H-1.3),(0,0,1.3+(H-1.3)/2),wall);
    for x in(-W/2,-W/6,W/6,W/2):A((.2,.2,H-1.2),(x,-D/2-.05,1.3+(H-1.3)/2),wd,r=.02)
    for z in(1.35,2.9,H-.05):A((W+.35,.24,.2),(0,-D/2-.06,z),wd,r=.02)
    for sx in(-1,1):A((.14,.12,1.7),(sx*W/3,-D/2-.07,H-1.0),wd,r=.02,rot=(0,sx*.62,0))
    lit=glow('win',0xffd890,2.2);gl=mat('gls',0x8fc0d8,rough=.12,coat=1)
    for i,x in enumerate((-W/3,0,W/3)):
        for z in((2.1,H-1.0) if x else (H-1.0,)):
            m=lit if rm.random()<.35 else gl;A((.86,.08,1.0),(x,-D/2-.05,z),m,r=.02);[A((.10,.14,1.16),(x+q*.48,-D/2-.09,z),wd,r=.02) for q in(-1,1)];[A((1.12,.16,.10),(x,-D/2-.10,z+q*.56),wd,r=.02) for q in(-1,1)];A((.05,.12,1.0),(x,-D/2-.09,z),wd,r=.01);A((.9,.12,.05),(x,-D/2-.09,z),wd,r=.01)
            if z<3:A((1.0,.3,.22),(x,-D/2-.26,z-.72),wd,r=.02);[A((.17,.17,.17),(x-.36+.18*q,-D/2-.26+.05*(q%2),z-.55),mat('fl%d'%(q%3),(0xff5a6a,0xffc83a,0xffffff)[(q+k)%3]),r=.05) for q in range(5)]
    A((1.1,.12,2.1),(0,-D/2-.06,1.05),tex('dr%d'%(k%3),'weathered_brown_planks',1.,(0x3a6a5a,0x8a3a30,0x35507a)[k%3]),r=.03);A((1.4,.2,.18),(0,-D/2-.1,2.18),wd,r=.02);A((.08,.1,.08),(.38,-D/2-.16,1.0),mat('gold',0xd8a94a,metal=1,rough=.3),r=.02)
    # roof: two leaning slabs with tile rows
    a=.72;L_=(W/2+.55)/cos(a)
    for q in(-1,1):
        A((L_,D+1.0,.16),(q*(W/4+.14),0,H+.32+tanh_(a)*(W/4)),rf,r=.03,rot=(0,q*a,0))
        for i in range(6):f=(i+.5)/6;A((.10,D+1.06,.24),(q*(W/2+.42)*f*1.0,0,H+.42+math.tan(a)*(W/2+.0)*(1-f)-.12),rf,r=.04,rot=(0,q*a,0))
    d=obj('gab',[(-W/2,-D/2-.04,H),(W/2,-D/2-.04,H),(0,-D/2-.04,H+math.tan(a)*W/2)],[(0,1,2)],wall,smooth=0);d.parent=g;A((.7,.7,1.8),(W*.28,.6,H+1.9),tex('chm','worn_brick_wall',1.4));A((.9,.08,.9),(0,-D/2-.06,H+.75),gl,r=.02,rot=(0,PI/4,0));return g
def tanh_(a):return math.tan(a)
def stall(c1,c2,k=0):
    g=grp();A=lambda *a,**q:bx(*a,par=g,**q);wd=tex('stw','weathered_brown_planks',1.2,0x9a6a40,mixf=.4);A((2.6,.9,.9),(0,0,.45),wd,r=.03);A((2.8,1.05,.08),(0,0,.94),wd,r=.02);[A((.1,.1,2.7),(x*1.3,y*.5,1.35),wd,r=.02) for x in(-1,1) for y in(-1,1)]
    for i in range(8):A((.36,1.9,.05),(-1.26+.36*i,-.12,2.72),mat('awn',c1 if i%2 else c2,'cloth'),r=.015,rot=(.24,0,0));A((.36,.05,.26),(-1.26+.36*i,-1.04,2.38),mat('awn',c1 if i%2 else c2,'cloth'),r=.02)
    rm=random.Random(k)
    for b in range(4):
        x=-.95+b*.64;A((.56,.62,.16),(x,-.05,1.05),mat('bsk',0xb07a44,'linen'),r=.03);c=((0xe8a050,0xd88a3a) if k==0 else (0xe0463a,0xf0b030) if b%2 else (0x6aa84a,0x9a5ab0))
        for i in range(9):A((.17,.17 if k else .27,.14),(x-.17+.17*(i%3),-.22+.18*(i//3),1.17+rm.uniform(0,.05)),mat('fr',c[i%2],rough=.5),r=.06,rot=(0,0,rm.uniform(-.4,.4)))
    return g
def banner(x,y,z,c,h=1.7):
    bx((.07,.07,1.1),(x,y,z),mat('ir',0x2a2a30,metal=.8,rough=.4),rot=(0,PI/2,0));s=boxm((.8,.04,h),mat('ban',c,'linen'),.01);s.location=(x,y,z-h/2);bx((.36,.05,.36),(x,y-.03,z-h*.45),mat('gold',0xd8a94a,metal=.7,rough=.4),rot=(0,PI/4,0));return s
def tree(x,y,s=1.,c=0x5a9a4a,k=0):
    rm=random.Random(k);tubem([(x,y,0),(x+.1*s,y,1.3*s),(x-.05*s,y,2.4*s)],[.24*s,.18*s,.13*s],tex('brk','weathered_brown_planks',1.,0x6a4a34),8)
    for i in range(13):a=rm.uniform(0,6.3);q=rm.uniform(0,1.0)*s;r=rm.uniform(.6,.95)*s;bx((r,r,r*.8),(x+cos(a)*q,y+sin(a)*q,(2.5+rm.uniform(0,1.3))*s),tex('lf%x'%c,'leafy_grass',1.2,c,mixf=.75),r=r*.22,rot=(rm.uniform(-.4,.4),rm.uniform(-.4,.4),a))
def town(seed=0,fest=1):
    g=bx((60,90,.4),(0,20,-.2),tex('cob','cobblestone_floor_04',2.2,val=1.15),r=0);H=[house(k) for k in range(5)]
    for h in H:h.location=(0,-400,0)
    i=0
    for side in(-1,1):
        y=-6.
        while y<44:dup(H[(i*3+seed)%5],(side*6.6,y,0),side*PI/2*1.0);y+=5.9;i+=1
    # the end of the street: a gate tower gives the eye somewhere to go
    st=tex('stb','medieval_blocks_03',2.2);[bx((3,3,11),(q*3.6,50,5.5),st,.1) for q in(-1,1)];bx((5,2.4,4),(0,50,9),st,.1);[bx((.7,3.3,.9),(q*.95-4.6 if q<4 else q*.95+1.0-.0,50,11.4),st,.05) for q in range(8)]
    for q in(-1,1):tubem([(q*3.6,50,11),(q*3.6,50,15.5)],[2.4,.05],mat('spi',0x3f7fae,rough=.5),4)
    if fest:
        for j,y in enumerate((-1,5.5,12,19,27)):
            tubem([(lerp(-4.4,4.4,t),y,5.4-1.0*sin(PI*t)) for t in np.linspace(0,1,13)],.02,mat('rop',0x4a3a2a),5)
            for i,t in enumerate(np.linspace(.08,.92,10)):o=obj('fl',[(-.2,0,0),(.2,0,0),(0,0,-.46)],[(0,1,2)],mat('flg',(0xff7a3a,0xffd24a,0x3ab0a0,0xe85a7a)[(i+j)%4],'linen'),smooth=0);o.location=(lerp(-4.4,4.4,t),y,5.4-1.0*sin(PI*t))
    lm=mat('ir',0x2a2a30,metal=.8,rough=.4)
    for q in(-1,1):
        for y in(1,10,19,28):bx((.14,.14,3.),(q*3.6,y,1.5),lm);bx((.34,.34,.44),(q*3.6,y,3.2),glow('lmp',0xffcf80,5.),.05);bx((.44,.44,.1),(q*3.6,y,3.46),lm)
    return g
# ---------- city night ----------
def signm(text,h,c,vert=0,e=5.):
    import skia;f=skia.Typeface.MakeFromFile('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf');n=len(text);W,H=(64*max(4,n)//2*2,128);sf=skia.Surface(768,256);cv=sf.getCanvas();cv.clear(face8.C(0x0a0c14));fn=skia.Font(f,150);w=fn.measureText(text);s=min(1,700/w);fn.setSize(150*s);w=fn.measureText(text);cv.drawString(text,384-w/2,175,fn,face8.P(c));p=face8.P(h,1,8);cv.drawRoundRect(skia.Rect(12,12,756,244),20,20,p);im=bpy.data.images.new('s'+text,768,256);im.pixels.foreach_set((sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[::-1].astype('f4')/255).ravel());m=bpy.data.materials.new('sg'+text);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=im;t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e;return m
def sign(text,loc,w,frame,c,yaw=0,e=5.):
    h=w/3;o=obj('sign',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],signm(text,frame,c,e=e),uv=[(0,0),(1,0),(1,1),(0,1)],smooth=0);o.location=loc;o.rotation_euler=(0,0,yaw);k=boxm((w+.12,.14,h+.12),mat('sfr',0x14161e,metal=.6,rough=.4),.03);k.location=(loc[0]+sin(yaw)*-.09,loc[1]+cos(yaw)*.09,loc[2]);k.rotation_euler=(0,0,yaw);return o
def cityblock(k,W=7.,H=12.):
    g=grp();rm=random.Random(k);A=lambda *a,**q:bx(*a,par=g,**q);wl=tex('cw%d'%(k%3),('concrete_wall_006','worn_brick_wall','peeling_painted_wall')[k%3],3.,wet=.5,val=.7);A((W,5,H),(0,2.5,H/2),wl,r=.05);fr=mat('wfr',0x23262f,metal=.4,rough=.5)
    for r in range(int((H-3.6)/2)):
        A((W+.1,.2,.12),(0,-.02,4.0+r*2-.75),fr,r=.02)
        for c in range(4):
            x=-W/2+(c+.5)*W/4;q=rm.random();m=glow('cwA',0xffcf88,2.4) if q<.30 else glow('cwB',0x9fd0ff,1.6) if q<.38 else mat('cwd',0x141b28,rough=.1,coat=1);A((1.05,.08,1.15),(x,-.02,4.2+r*2),m,r=.01);A((1.2,.16,.08),(x,-.05,3.58+r*2),fr,r=.01);A((.05,.12,1.15),(x,-.05,4.2+r*2),fr,r=.01)
            if rm.random()<.25:A((.8,.45,.5),(x,-.3,3.3+r*2),mat('acu',0xa8aeb4,rough=.5),r=.03)
    # shop front
    c=(0xffe0a8,0xbfe4ff,0xffc0d0)[k%3];A((W*.92,.1,2.3),(0,-.03,1.5),glow('shp%d'%(k%3),c,2.6),r=.01);[A((.12,.2,2.6),(-W/2+i*W/5,-.08,1.4),fr,r=.02) for i in range(6)];A((W,.3,.5),(0,-.1,.2),fr,r=.03);aw=mat('cta',(0xc83a3a,0x2f7a8a,0x7a4ab0)[k%3],'cloth');A((W*.96,1.3,.07),(0,-.65,2.95),aw,r=.02,rot=(.22,0,0));A((W*.96,.05,.3),(0,-1.28,2.68),aw,r=.02)
    for i in range(7):A((.5,.3,.35+.25*rm.random()),(-W/2+.8+i*.9,.0-.12,1.2),mat('gds',(0xd84a3a,0xe8b83a,0x3a8a6a,0x3a5ac0)[rm.randrange(4)]),r=.04)
    return g
def city():
    bx((9,90,.2),(0,20,-.1),tex('road','asphalt_02',3.2,puddle=.6,wet=.3,val=.55),r=0);pv=tex('pav','stone_pavers',2.,wet=.6,puddle=.35,val=.8);[bx((4,90,.24),(q*6.5,20,.0),pv,r=.03) for q in(-1,1)];[bx((.16,2.2,.012),(0,y,.008),mat('lin',0xe8e4d0,rough=.3),r=0) for y in range(-12,50,5)];[bx((.6,3.4,.012),(x*.95,-3.0,.008),mat('lin',0xe8e4d0,rough=.3),r=0) for x in range(-4,5)]
    B=[cityblock(k,H=10+3*(k%3)) for k in range(4)]
    for b in B:b.location=(0,-400,0)
    i=0
    for q in(-1,1):
        for y in range(-8,48,7):dup(B[(i*3)%4],(q*8.5,y,0),-q*-PI/2 if q>0 else -PI/2*-1*-1 if 0 else (PI/2 if q<0 else -PI/2));i+=1
    bx((24,3,20),(0,52,10),tex('cw0','concrete_wall_006',3.,wet=.5,val=.7))
    sign('ร้านซ่อม',(-7.1,3,4.0),3.,0x4affd8,0xeaffff,PI/2*1.0-.35);sign('ก๋วยเตี๋ยว',(7.1,6,4.1),3.2,0xff4a6a,0xffe0b0,-PI/2+.35);sign('24 ชม.',(-7.2,14,5.0),2.8,0xffa03a,0xfff0c0,PI/2-.3);sign('ขนส่งด่วน',(7.2,17,5.4),3.6,0xff7a1f,0xffffff,-PI/2+.3);sign('โรงแรม',(0,50.3,8.),7.,0xb05aff,0xffe0ff,0,e=7)
    lm=mat('ir',0x2a2a30,metal=.8,rough=.4)
    for q in(-1,1):
        for y in(-2,8,18,28):tubem([(q*4.8,y,0),(q*4.8,y,4.6),(q*4.3,y,5.2),(q*3.4,y,5.3)],.06,lm,6);bx((.8,.24,.1),(q*3.3,y,5.22),glow('lmc',0xffd9a0,14.),r=.03)
    for a,b in(((-8,0,7),(8,4,7.6)),((-8,9,8),(8,7,7.2)),((-8,16,7.5),(8,20,8.4))):tubem([tuple(V(a).lerp(V(b),t)-V((0,0,1.0*sin(PI*t)))) for t in np.linspace(0,1,12)],.022,mat('wir',0x07080a),5)
def rainm():
    m=bpy.data.materials.get('rn')
    if m:return m
    m=mat('rnx',0xdfeaff,emit=1.1,alpha=.30);m.name='rn';return m
class Rain:
    def __init__(s,cx,cy,rx=7,ry=9,n=900,H=8,seed=0):
        r=random.Random(seed);v=[];f=[];s.H=H
        for i in range(n):
            x,y,z=cx+r.uniform(-rx,rx),cy+r.uniform(-ry,ry),r.uniform(0,H);l=r.uniform(.25,.6);w=.0045
            for k in(-1,0,1):q=len(v);Z=z+k*H;v+=[(x-w,y,Z),(x+w,y,Z),(x+w+.03,y,Z+l),(x-w+.03,y,Z+l)];f.append((q,q+1,q+2,q+3))
        s.o=obj('rain',v,f,rainm(),smooth=0);s.o.visible_shadow=False;s.o.visible_diffuse=False
        # crowns where drops land
        s.sp=[(cx+r.uniform(-rx*.6,rx*.6),cy+r.uniform(-ry*.8,ry*.8),r.uniform(0,1)) for _ in range(70)];s.so=[];m=rainm()
        for x,y,p in s.sp:o=tubem([(cos(a)*.06,sin(a)*.06,.03) for a in np.linspace(0,2*PI,9)],.006,m,4);o.location=(x,y,.01);o.visible_shadow=False;s.so.append(o)
    def tick(s,t):
        s.o.location.z=-((t*11)%s.H)
        for (x,y,p),o in zip(s.sp,s.so):u=(t*2.3+p)%1;k=.4+2.2*u;o.scale=(k,k,max(.05,1.3*(1-u)));o.hide_render=u>.75;o.location=(x+.5*math.floor(t*2.3+p)%1*.7,y,.012)
def motes(n,box,h=0xffe0a0,e=3.,r=(.008,.022),seed=0):
    rm=random.Random(seed);m=glow('mote',h,e);L=[]
    for _ in range(n):o=boxm((1,1,1),m,0);q=rm.uniform(*r);o.scale=(q,)*3;o.visible_shadow=False;L.append((o,[rm.uniform(*b) for b in box],rm.uniform(0,6)))
    def f(t):
        for o,(x,y,z),p in L:o.location=(x+.25*sin(t*.7+p),y+.2*sin(t*.5+2*p),z+.18*sin(t*.9+p)+((t*.10+p)%1)*.5);o.rotation_euler=(t+p,t*1.3,p)
    return f
# ---------- props ----------
def bread(half=0):
    g=grp();c=mat('brd',0xd98a3c,'linen',rough=.6);i=mat('brdi',0xffe9bd,'knit');A=lambda *a,**q:bx(*a,par=g,**q);A((.17 if half else .34,.19,.13),(0,0,0),c,r=.055)
    [A((.02,.12,.02),(-.05+.07*k if half else -.11+.11*k,0,.063),mat('brds',0xb0652a),r=.008,rot=(0,0,.3)) for k in range(2 if half else 3)]
    if half:A((.03,.16,.10),(.083,0,-.003),i,r=.03)
    return g
def sword(kind='ren'):
    g=grp();A=lambda *a,**q:bx(*a,par=g,**q)
    if kind=='ren':b=mat('bld',0x9aa6c0,metal=1,rough=.18);A((.10,.028,1.15),(0,0,.78),b,r=.012,tp=(.55,.6));A((.022,.034,1.0),(0,0,.72),glow('rune',0xff8a30,2.5),r=.004);A((.34,.08,.07),(0,0,.17),mat('grd',0x4a5268,metal=.9,rough=.35),r=.02);A((.055,.055,.28),(0,0,0),mat('grp',0x3a2418,'leather'),r=.02);A((.09,.09,.08),(0,0,-.16),mat('grd',0x4a5268,metal=.9,rough=.35),r=.03)
    else:b=mat('bldA',0xfff6e0,metal=1,rough=.12);A((.15,.032,1.45),(0,0,.95),b,r=.014,tp=(.5,.6));A((.04,.04,1.25),(0,0,.86),glow('runeA',0xa870ff,3.),r=.006);g2=mat('gold',0xe8b84a,metal=1,rough=.22);[A((.26,.09,.08),(q*.13,0,.20),g2,r=.025,rot=(0,q*-.35,0)) for q in(-1,1)];A((.12,.10,.12),(0,0,.20),mat('gemv',0x8a4bff,rough=.08,coat=1,emit=1.4),r=.03,rot=(0,PI/4,0));A((.06,.06,.32),(0,0,0),mat('grpA',0xf4f0ff,'leather'),r=.02);A((.10,.10,.10),(0,0,-.19),g2,r=.03,rot=(0,PI/4,0))
    return g
def phone():
    g=grp();bx((.024,.13,.25),(0,0,0),mat('phb',0x15171f,rough=.2,coat=.6),r=.02,par=g);bx((.004,.112,.225),(-.0125,0,0),glow('phs',0xbfe0ff,2.6),r=.008,par=g);bx((.012,.05,.05),(.012,.03,.08),mat('phc',0x2a2d38,rough=.2),r=.01,par=g);return g
