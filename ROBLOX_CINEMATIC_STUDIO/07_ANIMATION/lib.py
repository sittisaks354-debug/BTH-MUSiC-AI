import bpy,math,random
from mathutils import Vector as V
R=random.Random(5);PI=math.pi
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.transparent_max_bounces=12;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.use_persistent_data=True;return s
def hexc(h):
    f=lambda v:(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4);return tuple(f(((h>>k)&255)/255) for k in(16,8,0))+(1,)
def mat(n,h,rough=.45,coat=0,sss=0,metal=0,emit=0,bump=0,bs=40,alpha=1,trans=0):
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes.get('Principled BSDF');i=b.inputs;c=hexc(h)
    i['Base Color'].default_value=c;i['Roughness'].default_value=rough;i['Metallic'].default_value=metal;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.12;i['Alpha'].default_value=alpha;i['Transmission Weight'].default_value=trans
    if sss:i['Subsurface Weight'].default_value=sss;i['Subsurface Radius'].default_value=(.12,.04,.02);i['Subsurface Scale'].default_value=.6
    if emit:i['Emission Color'].default_value=c;i['Emission Strength'].default_value=emit
    if bump:
        x=t.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=bs;x.inputs['Detail'].default_value=5;co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],x.inputs['Vector']);u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;t.links.new(x.outputs['Fac'],u.inputs['Height']);t.links.new(u.outputs['Normal'],i['Normal'])
    return m
def link(o,p=None):
    bpy.context.collection.objects.link(o)
    if p:o.parent=p
    return o
def empty(p=None,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new('e',None);link(o,p);o.location=loc;o.rotation_euler=rot;return o
def box(sz,loc,m,p=None,r=.08,rot=(0,0,0),taper=(1,1),seg=4):
    x,y,z=[a/2 for a in sz];tx,ty=taper
    vs=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*tx,-y*ty,z),(x*tx,-y*ty,z),(x*tx,y*ty,z),(-x*tx,y*ty,z)]
    d=bpy.data.meshes.new('b');d.from_pydata(vs,[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);d.materials.append(m)
    o=link(bpy.data.objects.new('b',d),p);o.location=loc;o.rotation_euler=rot
    if r:
        b=o.modifiers.new('b','BEVEL');b.width=min(r,min(sz)*.49);b.segments=seg;b.limit_method='NONE'
        for f in d.polygons:f.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def ball(r,loc,m,p=None,sc=(1,1,1)):
    d=bpy.data.meshes.new('s');import bmesh;b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=28,v_segments=16,radius=r);b.to_mesh(d);b.free()
    for f in d.polygons:f.use_smooth=True
    d.materials.append(m);o=link(bpy.data.objects.new('s',d),p);o.location=loc;o.scale=sc;return o
def tube(pts,rad,m,p=None,bev=.05,cyc=False,res=6):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=bev;c.bevel_resolution=res;c.resolution_u=10;c.use_fill_caps=True;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for b,q,r in zip(s.bezier_points,pts,rad if hasattr(rad,'__len__') else[rad]*len(pts)):b.co=q;b.radius=r;b.handle_left_type=b.handle_right_type='AUTO'
    s.use_cyclic_u=cyc;c.materials.append(m);return link(bpy.data.objects.new('c',c),p)
def area(loc,to,e,col,size=2,sy=None):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.color=col;d.size=size
    if sy:d.shape='RECTANGLE';d.size_y=sy
    o=link(bpy.data.objects.new('l',d));o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(loc,to,lens,focus=None,f=2.2,roll=0):
    d=bpy.data.cameras.new('c');d.lens=lens;d.sensor_fit='VERTICAL';d.sensor_height=36;o=link(bpy.data.objects.new('c',d));o.location=loc;q=(V(to)-V(loc)).to_track_quat('-Z','Y');o.rotation_euler=q.to_euler();o.rotation_euler.rotate_axis('Z',roll);bpy.context.scene.camera=o
    if focus:d.dof.use_dof=True;d.dof.focus_distance=(V(focus)-V(loc)).length;d.dof.aperture_fstop=f
    return o
def world(h,s):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=hexc(h);b.inputs[1].default_value=s
def rain(n,bx,cam_y=0,seed=1,m=None):
    r=random.Random(seed);vs=[];fs=[]
    for i in range(n):
        x,y,z=r.uniform(*bx[0]),r.uniform(*bx[1]),r.uniform(*bx[2]);l=r.uniform(.25,.6);w=.0028;k=len(vs);vs+=[(x-w,y,z),(x+w,y,z),(x+w+.03,y,z+l),(x-w+.03,y,z+l)];fs.append((k,k+1,k+2,k+3))
    d=bpy.data.meshes.new('r');d.from_pydata(vs,[],fs);d.materials.append(m or mat('rain',0xbcd4ff,.1,emit=.8,alpha=.32));return link(bpy.data.objects.new('r',d))
def wet(n,h):
    m=mat(n,h,.12);t=m.node_tree;b=t.nodes['Principled BSDF'];co=t.nodes.new('ShaderNodeTexCoord');x=t.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=.7;x.inputs['Detail'].default_value=6;r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.6;r.inputs[3].default_value=.03;r.inputs[4].default_value=.42;t.links.new(co.outputs['Object'],x.inputs['Vector']);t.links.new(x.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Roughness'])
    y=t.nodes.new('ShaderNodeTexNoise');y.inputs['Scale'].default_value=9;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.12;u.inputs['Distance'].default_value=.05;t.links.new(co.outputs['Object'],y.inputs['Vector']);t.links.new(y.outputs['Fac'],u.inputs['Height']);t.links.new(u.outputs['Normal'],b.inputs['Normal']);return m
# character: feet z=0, faces -Y, ~2.75 tall
def nathi(expr='smile',look=(0,0)):
    G=empty();skin=mat('skin',0xf3b98e,.42,.15,.25);jk=mat('jacket',0xf0640f,.62,bump=.35,bs=55);dk=mat('jacketD',0x9c3a08,.65,bump=.3,bs=55);pn=mat('pants',0x26386a,.75,bump=.5,bs=80);wh=mat('refl',0xf2f3ee,.3,.4);sh=mat('shoe',0xf4f4f4,.4,.3);sd=mat('sole',0x2a2c38,.6);hr=mat('hair',0x1d1824,.52,.12);gr=mat('pack',0x5b6270,.7,bump=.4,bs=60);mt=mat('metal',0xc8ccd4,.25,metal=1)
    J={}
    for s,n in((-1,'legR'),(1,'legL')):
        l=J[n]=empty(G,(s*.25,0,.98));box((.46,.48,.86),(0,0,-.42),pn,l,.1);box((.5,.52,.12),(0,0,-.8),pn,l,.05);box((.5,.68,.2),(0,-.07,-.93),sh,l,.09);box((.53,.72,.08),(0,-.07,-1.0),sd,l,.03)
    T=J['torso']=empty(G,(0,0,.98));box((1.02,.58,1.02),(0,0,.52),jk,T,.14,taper=(.94,.94));box((1.06,.62,.13),(0,0,.1),dk,T,.05);box((1.045,.602,.09),(0,0,.36),wh,T,.02)
    box((.045,.03,.86),(0,-.29,.55),mt,T,.01);box((.07,.05,.1),(0,-.31,.86),mt,T,.02)
    for s in(-1,1):
        box((.11,.04,.86),(s*.31,-.285,.6),gr,T,.02);box((.3,.05,.24),(s*.27,-.288,.21),dk,T,.03);box((.38,.16,.18),(s*.2,-.2,1.05),dk,T,.06,rot=(0,s*.35,0))
    box((.7,.2,.2),(0,.2,1.06),dk,T,.08);box((.84,.36,.86),(0,.46,.56),gr,T,.12);box((.56,.12,.36),(0,.67,.38),mat('pack2',0x49505e,.7),T,.06)
    for s,n in((-1,'armR'),(1,'armL')):
        a=J[n]=empty(T,(s*.7,0,.9));box((.4,.44,.78),(0,0,-.26),jk,a,.14);box((.43,.47,.12),(0,0,-.6),dk,a,.05);box((.415,.455,.07),(0,0,-.4),wh,a,.02);box((.33,.36,.28),(0,0,-.76),skin,a,.11);box((.12,.14,.2),(-s*.17,-.1,-.76),skin,a,.05)
        J[n+'H']=empty(a,(0,0,-.92))
    H=J['head']=empty(T,(0,0,1.08));box((1.04,.96,.94),(0,0,.5),skin,H,.24,seg=8)
    for s in(-1,1):box((.1,.24,.26),(s*.53,.04,.45),skin,H,.05)
    face(H,expr,look)
    # hair cap + layered spikes
    box((1.1,.96,.42),(0,.06,.92),hr,H,.18);box((1.1,.4,.8),(0,.34,.66),hr,H,.16)
    for s in(-1,1):box((.14,.3,.5),(s*.52,-.04,.76),hr,H,.06,taper=(1,1));tube([(s*.53,-.16,.86),(s*.55,-.24,.62),(s*.5,-.3,.42)],[1,.75,.05],hr,H,.12)
    r=random.Random(3)
    for i in range(8):
        x=-.44+i*.126;d=r.uniform(-.1,.1);tube([(x*.8,-.05,1.1),(x*1.02,-.47,.98),(x+d,-.545,.80+r.uniform(-.05,.05)),(x+d*1.7+.03,-.55,.66+r.uniform(-.06,.05))],[1.1,1.15,.75,.04],hr,H,.115)
    for i in range(20):
        a=r.uniform(0,2*PI);q=r.uniform(.05,.44);x,y=q*math.cos(a),q*math.sin(a)*.85+.06;k=r.uniform(.16,.32);tube([(x*.8,y*.8,1.02),(x*1.15,y*1.12,1.14+k*.4),(x*1.5+r.uniform(-.1,.1),y*1.4+r.uniform(-.05,.1),1.12+k)],[1.2,.9,.04],hr,H,.13)
    for i in range(7):
        x=-.45+i*.15;tube([(x,.5,.95),(x*1.05,.6,.62),(x*1.1,.64,.34+r.uniform(-.05,.05))],[1.1,.9,.04],hr,H,.12)
    return G,J
def face(H,expr,look):
    y=-.482;ew=mat('eyeW',0xf6f6fa,.5,.1);ir=mat('iris',0x5a2c12,.55);pu=mat('pupil',0x070405,.6);hl=mat('hl',0xffffff,.4,emit=1.6);br=mat('brow',0x15121c,.5);mo=mat('mouth',0x5a1620,.5);tn=mat('tongue',0xe0606a,.4,.4);bl=mat('blush',0xff7a5c,.7,alpha=.28);li=mat('lid',0x1a1014,.5)
    fear=expr=='fear';w=.128;h=.19 if fear else .165
    for s in(-1,1):
        x=s*.215;z=.5;ball(1,(x,y,z),ew,H,(w,.035,h));ix,iz=x+look[0]*.035,z+look[1]*.04-.005;k=.62 if fear else .86
        ball(1,(ix,y-.022,iz),ir,H,(.094*k,.022,.122*k));ball(1,(ix,y-.034,iz),pu,H,(.058*k,.016,.078*k));ball(1,(ix+.032,y-.05,iz+.05),hl,H,(.026,.006,.033));ball(1,(ix-.03,y-.048,iz-.05),hl,H,(.012,.005,.014))
        tube([(x-w*1.02,y-.012,z+h*.45),(x-w*.5,y-.03,z+h*.92),(x+w*.5,y-.03,z+h*.92),(x+w*1.02,y-.012,z+h*.45)],[.6,1,1,.6],li,H,.017)
        t=.05 if expr!='angry' else -.06;b=.045 if fear else 0;tube([(x-s*.12,y-.02,.755+t+b),(x,y-.035,.765+b),(x+s*.13,y-.015,.735-t*.5+b)],[.9,1.1,.5],br,H,.026)
        if expr=='smile':ball(1,(s*.35,y+.012,.325),bl,H,(.09,.012,.05))
    if expr=='smile':tube([(-.13,y-.004,.265),(-.06,y-.016,.222),(.06,y-.016,.222),(.13,y-.004,.265)],[.5,1,1,.5],mo,H,.018)
    elif fear:
        ball(1,(0,y-.0,.2),mo,H,(.085,.025,.075));ball(1,(0,y-.012,.155),tn,H,(.05,.018,.025))
def tear(H,s,z=.33):ball(1,(s*.27,-.495,z),mat('tear',0xd8f0ff,.02,1,trans=.9),H,(.028,.02,.042))
def killer():
    G=empty();ct=mat('coat',0x14161f,.28,.7,bump=.25,bs=9);gl=mat('glove',0x20222c,.5);vo=mat('void',0x000000,1);sv=mat('silver',0xd5dbe6,.18,metal=1);rd=mat('eyeR',0xff2010,.3,emit=3.5)
    box((1.18,.9,1.75),(0,0,.95),ct,G,.12,taper=(.8,.72));box((1.02,.62,1.0),(0,0,1.92),ct,G,.18)
    for i in range(5):tube([(-.45+i*.225,-.31,2.0),(-.5+i*.25,-.4,1.2),(-.56+i*.28,-.47,.12)],[.4,.9,1.2],ct,G,.05)
    J={}
    for s,n in((-1,'armR'),(1,'armL')):
        a=J[n]=empty(G,(s*.68,0,2.25));box((.44,.48,.98),(0,0,-.36),ct,a,.15,taper=(.86,.86));box((.35,.37,.3),(0,0,-.98),gl,a,.1);box((.12,.15,.2),(-s*.18,-.1,-.96),gl,a,.05)
        if s<0:
            pts=[(math.cos(t*2*PI*1.6)*.225,math.sin(t*2*PI*1.6)*.235,-1.0+t*.09) for t in[i/20 for i in range(21)]];tube(pts,[.35+.65*min(1,i/8) for i in range(21)],sv,a,.03);hd=empty(a,(pts[-1][0],-.25,-.88));box((.13,.2,.09),(.1,-.02,0),sv,hd,.04)
            for q in(-1,1):ball(.018,(.1+q*.045,-.1,.035),rd,hd)
    H=J['head']=empty(G,(0,0,2.42));ball(1,(0,.0,.48),vo,H,(.44,.36,.46))
    # hood: lofted rings, open at front
    import bmesh
    rings=[(-.52,.46,.52,.5),(-.40,.60,.66,.5),(-.1,.66,.72,.52),(.25,.62,.66,.54),(.5,.4,.44,.6),(.62,.12,.14,.66)];n=28;vs=[];fs=[]
    for y,w,h,c in rings:
        for i in range(n):
            a=2*PI*i/n;x=math.sin(a);z=math.cos(a);pk=.16*max(0,z)**6;vs.append((w*math.copysign(abs(x)**.75,x),y-(.14*max(0,z) if y<-.3 else 0),c+h*math.copysign(abs(z)**.8,z)+pk))
    for r in range(len(rings)-1):
        for i in range(n):fs.append((r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))
    d=bpy.data.meshes.new('h');d.from_pydata(vs,[],fs);d.materials.append(ct);o=link(bpy.data.objects.new('h',d),H);sm=o.modifiers.new('s','SOLIDIFY');sm.thickness=.07;q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=2
    for f in d.polygons:f.use_smooth=True
    box((1.12,.86,.26),(0,.02,.0),ct,H,.12);return G,J
def city(cx,cy,rx,ry,n,base,seed=2,hmin=8,hmax=30):
    r=random.Random(seed);w=[mat('win%d'%i,c,.4,emit=e) for i,(c,e) in enumerate([(0xffb35a,5),(0xffd9a0,4),(0x7ab8ff,4),(0xff6fae,4)])];b=[mat('bld%d'%i,c,.7) for i,c in enumerate([0x161c30,0x1c2038,0x121a2a])]
    for i in range(n):
        x=cx+rx*(2*i/(n-1)-1)+r.uniform(-1,1);y=cy+r.uniform(-ry,ry);h=r.uniform(hmin,hmax);wd=r.uniform(3.5,6);box((wd,4,h),(x,y,base+h/2),b[i%3],None,0)
        vs=[];fs=[];mi=[];nx=int(wd/.75)
        for a in range(nx):
            for k in range(int(h/1.0)):
                if r.random()<.42:
                    X=x-wd/2+.4+a*.75;Z=base+.6+k*1.0;q=len(vs);vs+=[(X,y-2.02,Z),(X+.4,y-2.02,Z),(X+.4,y-2.02,Z+.55),(X,y-2.02,Z+.55)];fs.append((q,q+1,q+2,q+3));mi.append(r.choice([0,0,1,1,2,2,3] if r.random()<.3 else [0,1,2]))
        d=bpy.data.meshes.new('w');d.from_pydata(vs,[],fs);[d.materials.append(m) for m in w]
        for p,m in zip(d.polygons,mi):p.material_index=m
        link(bpy.data.objects.new('w',d))
def render(path,w,spp,threads):
    s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=round(w*16/9);s.cycles.samples=spp;s.render.threads_mode='FIXED';s.render.threads=threads;s.render.filepath=path;s.render.image_settings.file_format='PNG';import time;t=time.time();bpy.ops.render.render(write_still=True);print('RENDER',path,round(time.time()-t,1),'s')
