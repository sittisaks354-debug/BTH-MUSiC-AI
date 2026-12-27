"""v6 look layer: photographed CC0 materials (Poly Haven), photographed environments, film lighting, HDR+depth output."""
import sys,os,math,random
D='/tmp/claude-0/s/924393148190/scratchpad/';sys.path.insert(0,D+'v7');os.chdir(D+'v7')
import bpy,lib,rig,blocky,perf,film
from rig import *
from film import clamp,ss,lerp,rnd,bump,stride,parcel,phoneobj,scooter,magic,spin,person,mkkiller,pose,use,sin,cos,OUT,multi
import film as F
X=D+'v8/'
RNG={'caban': (0.203, 0.251), 'denim_fabric_04': (0.102, 0.179), 'rough_linen': (0.36, 0.454), 'fabric_leather_02': (0.061, 0.158), 'polar_fleece': (0.409, 0.507), 'leafy_grass': (0.14, 0.411), 'white_plaster_02': (0.17, 0.329), 'weathered_brown_planks': (0.025, 0.151), 'corrugated_iron_02': (0.072, 0.121), 'rusty_metal_02': (0.125, 0.437)}
def _img(p,data=False):
    im=bpy.data.images.load(p,check_existing=True)
    if data:im.colorspace_settings.name='Non-Color'
    return im
def pbr(n,tex,sc=1.,tint=None,val=1.,sat=1.,rough=None,nor=.8,wet=0,puddle=0,coat=0,metal=0,world=0,mix=1.,sheen=0):
    """box-mapped photo material. sc = metres per tile. puddle = share of floor under water"""
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;L=t.links;N=t.nodes.new;b=t.nodes['Principled BSDF'];I=b.inputs
    co=N('ShaderNodeNewGeometry').outputs['Position'] if world else N('ShaderNodeTexCoord').outputs['Object']
    mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/sc,)*3;L.new(co,mp.inputs[0])
    if not world:
        oi=N('ShaderNodeObjectInfo');L.new(oi.outputs['Random'],mp.inputs['Location'])
    def T(k,data):
        import glob
        p=[q for q in glob.glob(X+'tx/'+tex+k+'.*')]
        if not p:return None
        i=N('ShaderNodeTexImage');i.image=_img(p[0],data);i.projection='BOX';i.projection_blend=.15;L.new(mp.outputs[0],i.inputs[0]);return i.outputs[0]
    c=T('_diff',0) or T('_albedo',0) or T('_col',0);h=N('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val
    if c:L.new(c,h.inputs['Color'])
    col=h.outputs[0]
    if tint is not None:   # keep the weave/stain detail of the photo, take the hue from the design
        bw=N('ShaderNodeRGBToBW');L.new(col,bw.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=RNG.get(tex,(0,.5))[0];r.inputs[2].default_value=RNG.get(tex,(0,.5))[1];r.inputs[3].default_value=.35;r.inputs[4].default_value=1.4;r.clamp=False;L.new(bw.outputs[0],r.inputs[0])
        x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=mix;x.inputs[6].default_value=hexc(tint);L.new(r.outputs[0],x.inputs[7]);col=x.outputs[2]
    ro=T('_rough',1);nm=T('_nor_gl',1);nn=N('ShaderNodeNormalMap');nn.inputs[0].default_value=nor
    if nm:L.new(nm,nn.inputs[1])
    R=ro
    if rough is not None:
        q=N('ShaderNodeMath');q.operation='MULTIPLY';L.new(ro,q.inputs[0]);q.inputs[1].default_value=rough;R=q.outputs[0]
    I['Metallic'].default_value=metal;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08
    if sheen:I['Sheen Weight'].default_value=sheen
    if wet:I['Coat Weight'].default_value=wet;I['Coat Roughness'].default_value=.12
    if puddle:
        g=N('ShaderNodeNewGeometry');z=N('ShaderNodeTexNoise');z.inputs['Scale'].default_value=.55;z.inputs['Detail'].default_value=5;z.inputs['Roughness'].default_value=.55;L.new(g.outputs['Position'],z.inputs['Vector']);k=N('ShaderNodeMapRange');k.interpolation_type='SMOOTHSTEP';k.inputs[1].default_value=.62-puddle*.3;k.inputs[2].default_value=.67-puddle*.3;L.new(z.outputs[0],k.inputs[0]);w=k.outputs[0]
        x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(col,x.inputs[6]);y=N('ShaderNodeMix');y.data_type='RGBA';L.new(w,y.inputs[0]);y.inputs[6].default_value=(.55,.55,.57,1);y.inputs[7].default_value=(.2,.21,.23,1);L.new(y.outputs[2],x.inputs[7]);col=x.outputs[2]
        rr=N('ShaderNodeMix');rr.data_type='FLOAT';L.new(w,rr.inputs[0]);a=N('ShaderNodeMath');a.operation='MULTIPLY';L.new(R,a.inputs[0]);a.inputs[1].default_value=.55;L.new(a.outputs[0],rr.inputs[2]);rr.inputs[3].default_value=.035;R=rr.outputs[0]
        # rain-rippled water surface; F.RIP moves it each frame
        rp=N('ShaderNodeTexNoise');rp.noise_dimensions='4D';rp.inputs['Scale'].default_value=9;rp.inputs['Detail'].default_value=2;L.new(g.outputs['Position'],rp.inputs['Vector']);rp.name='ripple';bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.05;bp.inputs['Distance'].default_value=.03;L.new(rp.outputs[0],bp.inputs['Height'])
        nx=N('ShaderNodeMix');nx.data_type='VECTOR';L.new(w,nx.inputs[0]);L.new(nn.outputs[0],nx.inputs[4]);L.new(bp.outputs[0],nx.inputs[5]);L.new(nx.outputs[1],I['Normal'])
    elif nm:L.new(nn.outputs[0],I['Normal'])
    L.new(col,I['Base Color'])
    if R:L.new(R,I['Roughness'])
    return m
# ---- re-dress the characters with photographed cloth ----
_cloth=blocky.cloth;_mat=lib.mat
CL=dict(shirt=('caban',1.3),shirtD=('caban',1.0),pants=('denim_fabric_04',1.1),glove=('fabric_leather_02',.5),leather=('brown_leather',.5),coat2=('rough_linen',.9),coat=('rough_linen',1.0),crate=('weathered_brown_planks',1.2),crate2=('dark_wooden_planks',1),rdoor=('rusty_metal_shutter',2))
TW={0x2a2946:0x232530,0x3d3766:0x343340}
def cloth(n,h,dirt=.5,sc=3):
    k=n.rstrip('NRKCM') if n not in('coat','coat2') else n
    if k in CL:
        tx,s=CL[k];return pbr(n,tx,s,TW.get(h,h),nor=3.0,wet=WET*(.12 if k not in('coat','coat2') else .06),rough=1.05,sheen=.15 if k!='leather' else 0)
    return _cloth(n,h,dirt,sc)
def mat(n,h,*a,**k):
    m=bpy.data.materials.get(n)
    if m:return m
    T={'pack':('caban',.7,h),'pack2':('caban',.7,h),'blt':('brown_leather',.5,h),'kbelt':('brown_leather',.5,h),'apron':('rough_linen',.5,h),'scarf':('polar_fleece',.5,h),'cape':('polar_fleece',.6,h),'patch':('hessian',1,h)}
    if n in T and h:return pbr(n,T[n][0],T[n][1],T[n][2],wet=WET*.3)
    import re
    q=MT.get(n) or MT.get(re.sub(r'\d+$','',n))
    if q and h:
        q=dict(q);tx=q.pop('t');sc=q.pop('s');keep=q.pop('keep',0);return pbr(n,tx,sc,**({**q,'tint':h} if keep else q))
    if n=='silver':k.pop('emit',0)
    m=_mat(n,h,*a,**k)
    if n.startswith('skin'):
        i=m.node_tree.nodes['Principled BSDF'].inputs;i['Subsurface Weight'].default_value=.18;i['Subsurface Radius'].default_value=(.1,.035,.02);i['Subsurface Scale'].default_value=.35;i['Roughness'].default_value=.42;i['Coat Weight'].default_value=.12+.45*WET;i['Coat Roughness'].default_value=.18
    if n.startswith('hair'):
        i=m.node_tree.nodes['Principled BSDF'].inputs;i['Roughness'].default_value=.34;i['Coat Weight'].default_value=.2+.5*WET
    return m
MT={'wood':dict(t='weathered_brown_planks',s=1.6,val=.9),'kw':dict(t='worn_plaster_wall',s=3,val=1.1),'kwood':dict(t='dark_wooden_planks',s=1.6,val=1.5),'tab':dict(t='wood_table_worn',s=2),'tl':dict(t='long_white_tiles',s=1.2,coat=.4),
'aw':dict(t='rough_linen',s=.9,keep=1,wet=.4),'aws':dict(t='corrugated_iron_02',s=1.4,wet=.4,keep=1),'pole':dict(t='green_metal_rust',s=1.2,wet=.4,val=.6),'gr':dict(t='leafy_grass',s=2),'rk':dict(t='mossy_rock',s=3),'cas':dict(t='medieval_blocks_03',s=2),'gnd':dict(t='asphalt_02',s=6,val=.4),
'cr':dict(t='weathered_brown_planks',s=1,keep=1),'curt':dict(t='rough_linen',s=.7,keep=1),'card':dict(t='white_plaster_02',s=.8,keep=1),'bodyR':dict(t='concrete_wall_008',s=4)}
_SF={0:'rusty_metal_shutter',1:'painted_metal_shutter',2:'painted_metal_shutter'}
def brick(n,c1,c2=0,mort=0,sc=1,floor=False,rough=.75,bw=.9,bh=.45,wetness=0):
    B={'road':('asphalt_02',3.2),'pave':('stone_pavers',2.4),'step':('concrete_floor_worn_001',2.4),'wallS':('worn_brick_wall',2.4),'fb0':('worn_brick_wall',3),'fb1':('concrete_wall_008',3.4),'fb2':('worn_plaster_wall',3.4),'fb3':('peeling_painted_wall',3.4),'fb4':('concrete_wall_006',3)}
    t,q=B.get(n,('concrete_wall_008',3));return pbr(n,t,q,world=1,puddle=.55 if n=='road' else 0,wet=0 if n=='road' else .45,val=1.0 if n in('road','pave') else .75)
blocky.brick=film.brick=brick
film.sky=rig.sky=lambda *a,**k:None
WET=0
for M in(blocky,film,rig,perf,lib):
    if hasattr(M,'cloth'):M.cloth=cloth
    M.mat=mat
def wetness(w):
    global WET;WET=w
# ---- environment ----
def env(name,s=1.,rot=0,tint=(1,1,1),cam=None,blur=0,zrot=0):
    """photographed surroundings light the scene; cam = brightness seen by the lens"""
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;L=t.links;N=t.nodes.new;b=t.nodes['Background'];e=N('ShaderNodeTexEnvironment');e.image=_img(X+'hd/'+name+'.exr');mp=N('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(zrot,0,rot);tc=N('ShaderNodeTexCoord');L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],e.inputs[0])
    x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=(*tint,1);L.new(e.outputs[0],x.inputs[6]);L.new(x.outputs[2],b.inputs[0]);b.inputs[1].default_value=s
    if cam is not None:
        lp=N('ShaderNodeLightPath');q=N('ShaderNodeMix');q.data_type='FLOAT';L.new(lp.outputs['Is Camera Ray'],q.inputs[0]);q.inputs[2].default_value=s;q.inputs[3].default_value=cam;L.new(q.outputs[0],b.inputs[1])
    return b
def bokeh(n,box,seed=1,cols=((1,.62,.25),(1,.8,.5),(.45,.75,1),(1,.25,.2),(.3,1,.6)),e=60,r=(.05,.13)):
    """far city lamps: real points of light, the lens turns them into discs"""
    R=random.Random(seed)
    for ci,c in enumerate(cols):
        m=bpy.data.materials.new('bk');m.use_nodes=True;i=m.node_tree.nodes['Principled BSDF'].inputs;i['Emission Color'].default_value=(*c,1);i['Emission Strength'].default_value=e;i['Base Color'].default_value=(0,0,0,1);B=[]
        for _ in range(int(n*[.4,.3,.15,.1,.05][ci%5])):q=R.uniform(*r);B.append(((R.uniform(*box[0]),-R.uniform(*box[2]),R.uniform(*box[1])),(q,q,q)))
        if B:
            import bmesh
            b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=2,radius=1);V0=[v.co.copy() for v in b.verts];F0=[tuple(v.index for v in f.verts) for f in b.faces];b.free();vs=[];fs=[]
            for (x,y,z),(q,_,_) in B:k=len(vs);vs+=[(x+v.x*q*.6,y+v.y*q*.6,z+v.z*q*.6) for v in V0];fs+=[tuple(k+i for i in f) for f in F0]
            d=bpy.data.meshes.new('bk');d.from_pydata(vs,[],fs);d.materials.append(m);o=link(bpy.data.objects.new('bk',d));o.visible_diffuse=False
# ---- rooftop ----
def rooftop():
    fl=pbr('rfl','concrete_floor_worn_001',2.6,puddle=.45,world=1,val=1.0);cw=pbr('rcw','concrete_wall_008',2.4,wet=.5,val=.75,world=1);cp=pbr('rcp','concrete_wall_006',2,wet=.6,val=.7,world=1);dr=pbr('rdr','rusty_metal_shutter',2.4,wet=.4,val=.8);ir=pbr('rir','green_metal_rust',1.2,wet=.4);cor=pbr('rco','corrugated_iron_02',1.6,wet=.5,val=.7)
    tb(24,.2,24,fl,0,-.1,0,0)
    for s in(-1,1):tb(.45,1.05,24,cp,s*8.7,.5,0,.03)
    tb(18,1.05,.45,cp,0,.5,-8.9,.03)
    # stair house
    tb(2.0,4.6,3.6,cw,-2.55,2.3,-7,.04);tb(2.0,4.6,3.6,cw,2.55,2.3,-7,.04);tb(3.2,1.0,3.6,cw,0,4.1,-7,.02);tb(7.6,.28,4.4,cp,0,4.72,-6.9,.04);tb(3.1,3.6,.1,_mat('blk',0x030405,.9),0,1.8,-8.6,0);tb(3.1,3.6,3.3,_mat('blk',0,0),0,-1.9,-7,0)
    D_=empty();pos(D_,-1.5,0,-5.24);tb(2.95,3.5,.12,dr,1.48,1.78,0,.02,D_);tb(2.98,.14,.2,ir,1.48,.5,0,.01,D_);tb(2.98,.14,.2,ir,1.48,3.0,0,.01,D_);tb(.12,.5,.14,ir,2.7,1.8,.1,.02,D_)
    for s in(-1,1):tb(.14,3.7,.3,ir,s*1.56,1.85,-5.2,.01)
    tb(3.9,.06,1.6,cor,0,4.0,-4.6,.01,rx=.16)
    tb(.5,.22,.22,_mat('cage',0x222222,.4,metal=1),0,3.72,-5.05,.03);tb(.42,.12,.16,_mat('dl',0xffa24a,.4,emit=30),0,3.6,-5.0,.03)
    # clutter: AC units, tank, pipes, antenna, crates
    ac=pbr('rac','rusty_metal_02',2,wet=.4,tint=0x9aa0a4);
    for x,y,z in((6.2,.62,-6.2),(6.2,1.8,-6.2),(6.4,.62,-3.9)):
        tb(1.9,1.05,1.2,ac,x,y,z,.05);tball(.4,x-.3,y,z+.55,_mat('fan',0x0c0d0f,.5),None,(1,1,.2));[tb(1.6,.025,.03,ir,x,y-.42+i*.12,z+.62,0) for i in range(8)]
    tube([(-6.2,5.6,1.3),(-6.2,5.6,3.7)],1,pbr('rtk','rusty_metal_02',2.4,wet=.5,tint=0x7d8b93),None,1.15,res=10);[tb(.14,1.4,.14,ir,-6.2+a*.8,.7,-5.6+b*.8,.01) for a in(-1,1) for b in(-1,1)]
    for i,x in enumerate((-4.1,-4.35)):ttube([(x,0,-4.9),(x,3.4,-4.95),(x,3.6,-6.5)],1,ir,None,.07)
    ttube([(3.8,.12,-4.8),(3.8,.12,1),(8.4,.12,1.1)],1,ir,None,.07)
    wd=pbr('rwd','weathered_brown_planks',1.4,wet=.5)
    for x,y,z,q in((-4.4,.45,-3.6,.9),(-4.2,1.25,-3.7,.65),(4.4,.4,-2.2,.8),(-7.6,.45,3,.9)):
        tb(q,q,q,wd,x,y,z,.02,ry=x);[tb(q*1.05,.09,q*1.05,pbr('rw2','dark_wooden_planks',1.2,wet=.4),x,y+k*q*.4,z,.01,ry=x) for k in(-1,1)]
    wi=_mat('wire',0x050506,.5)
    for a,b_ in(((-8.6,4.6,-8.8),(0,4.8,-5)),((8.6,4.9,-8.8),(0,4.8,-5)),((-8.6,4.6,-8.8),(-8.6,4.4,8)),((8.6,4.9,-8.8),(8.6,4.5,8))):
        P=[(lerp(a[0],b_[0],q/8),lerp(a[1],b_[1],q/8)-3.2*(q/8)*(1-q/8)*.5,lerp(a[2],b_[2],q/8)) for q in range(9)];ttube(P,1,wi,None,.02)
    for x in(-8.6,8.6):tb(.1,4.8,.1,ir,x,2.4,-8.8,.01)
def rl(p,to,e,c,z=1,zy=None):return tarea(p,to,e,c,z,zy)
def ripple(t):
    for m in bpy.data.materials:
        if m.node_tree and 'ripple' in m.node_tree.nodes:m.node_tree.nodes['ripple'].inputs['W'].default_value=t*1.6
def setup(w,spp,th):
    rig.CAM=None;perf.CH.clear();film.TICK.clear();perf.TICK.clear();film.LBL=None
    s=lib.reset();c=s.cycles;c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.samples=spp;c.adaptive_threshold=.08;c.denoising_prefilter='FAST';c.denoising_quality='BALANCED';c.sample_clamp_indirect=4;c.sample_clamp_direct=40;s.render.resolution_x=w;s.render.resolution_y=round(w*16/9);s.render.threads_mode='FIXED';s.render.threads=th;s.render.image_settings.file_format='OPEN_EXR_MULTILAYER' if 0 else 'OPEN_EXR';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA'
    return s
