"""set14.py : places and things of EP.1 in real 3D (z up, people look towards -y)"""
from cast14 import *
TX='/tmp/claude-0/s/924393148190/scratchpad/v8/tx/'
class Obj:
    """many solid pieces -> one object. rest = own coordinates, so patterns stay put when it moves"""
    def __init__(s,name='o'):s.name=name;s.P=[];s.mats=[];s.n=0
    def add(s,vf,m):
        V,F=vf
        if m not in s.mats:s.mats.append(m)
        s.P.append((V,F+s.n,np.full(len(F),s.mats.index(m))));s.n+=len(V);return s
    def box(s,size,loc,m,r=.02,rot=(0,0,0),k=2,**q):return s.add(rb(size,loc,r,(1,1,1),rot=rot,k=k,**q),m)
    def tube(s,pts,r,m,n=None,k=8):P=np.float64(pts) if n is None else curve(pts,n);w=np.full(len(P),r);d=P[-1]-P[0];return s.add(loft(P,w,w,(0,0,1) if abs(d[2])<np.linalg.norm(d)*.9 else (0,-1,0),k),m)
    def done(s,smooth=True):
        V,F,mi=[np.concatenate([p[i] for p in s.P]) for i in range(3)];d=bpy.data.meshes.new(s.name);d.from_pydata(V.tolist(),[],[tuple(dict.fromkeys(f)) for f in F.tolist()]);[d.materials.append(m) for m in s.mats];d.polygons.foreach_set('material_index',mi.astype(np.int32));d.polygons.foreach_set('use_smooth',np.full(len(F),smooth));t=d.attributes.new('rest','FLOAT_VECTOR','POINT');t.data.foreach_set('vector',V.astype(np.float32).ravel());s.o=bpy.data.objects.new(s.name,d);bpy.context.scene.collection.objects.link(s.o);return s
    def at(s,M_):s.o.matrix_world=Matrix(np.array(M_).tolist());return s
    def pos(s,l,r=(0,0,0),z=1.):m=E4(r,l);m[:3,:3]*=z;return s.at(m)
def img(n,f,scale=.5,rough=None,tint=None,axis='z',nor=None,val=1.,coat=0,rr=None):
    """photo or painted texture laid on by rest coordinates (axis = the side it is seen from, 'b' = all sides)"""
    if n in M:return M[n]
    m=mat(n,0xffffff,rough or .6,coat=coat);t=m.node_tree;N=t.nodes.new;L=t.links;b=t.nodes['Principled BSDF'];a=N('ShaderNodeAttribute');a.attribute_name='rest';mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3
    if axis=='y':mp.inputs['Rotation'].default_value=(-math.pi/2,0,0)
    if axis=='x':mp.inputs['Rotation'].default_value=(0,math.pi/2,0)
    L.new(a.outputs['Vector'],mp.inputs['Vector'])
    def im(p,c):
        i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(p,check_existing=True)
        if not c:i.image.colorspace_settings.name='Non-Color'
        if axis=='b':i.projection='BOX';i.projection_blend=.2
        L.new(mp.outputs[0],i.inputs[0]);return i.outputs[0]
    c=im(TX+f+'_diff.jpg',1)
    if tint is not None or val!=1:x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=tuple(q*val for q in hx(tint if tint is not None else 0xffffff)[:3])+(1,);L.new(c,x.inputs[6]);c=x.outputs[2]
    L.new(c,b.inputs['Base Color'])
    if rough is None:
        q=im(TX+f+'_rough.jpg',0)
        if rr:z=N('ShaderNodeMapRange');z.inputs[3].default_value,z.inputs[4].default_value=rr;L.new(q,z.inputs[0]);q=z.outputs[0]
        L.new(q,b.inputs['Roughness'])
    if nor:
        p=[TX+f+e for e in('_nor_gl.jpg','_nor_gl.png') if __import__('os').path.exists(TX+f+e)]
        if p:q=N('ShaderNodeNormalMap');q.inputs['Strength'].default_value=nor;q.space='WORLD' if 0 else 'OBJECT' if 0 else 'TANGENT'
    return m
def brick(n,c,mo,sx=.62,sz=.30):
    if n in M:return M[n]
    m=mat(n,c,.62);t=m.node_tree;N=t.nodes.new;L=t.links;b=t.nodes['Principled BSDF'];a=N('ShaderNodeAttribute');a.attribute_name='rest';s=N('ShaderNodeSeparateXYZ');k=N('ShaderNodeCombineXYZ');q=N('ShaderNodeTexBrick');L.new(a.outputs['Vector'],s.inputs[0]);L.new(s.outputs[0],k.inputs[0]);L.new(s.outputs[2],k.inputs[1]);L.new(k.outputs[0],q.inputs['Vector']);I=q.inputs;I['Scale'].default_value=1;I['Brick Width'].default_value=sx;I['Row Height'].default_value=sz;I['Mortar Size'].default_value=.014;I['Mortar Smooth'].default_value=.6;I['Color1'].default_value=hx(c);I['Color2'].default_value=tuple(x*.90 for x in hx(c)[:3])+(1,);I['Mortar'].default_value=hx(mo);L.new(q.outputs[0],b.inputs['Base Color']);u=N('ShaderNodeBump');u.invert=True;u.inputs['Strength'].default_value=.6;u.inputs['Distance'].default_value=.03;L.new(q.outputs[1],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal']);return m
# --------------------------------------------------------------- stage
class Stage:
    def __init__(s,W=720,H=1280,spp=8,th=4,sky=(.62,.80,1.),amb=.55,expo=.12,look='AgX - Medium High Contrast'):
        import os;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();s.sc=sc=bpy.context.scene;R=sc.render;R.engine='CYCLES';R.threads_mode='FIXED';R.threads=th;c=sc.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoising_prefilter='FAST';c.denoising_quality='BALANCED';c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.caustics_reflective=c.caustics_refractive=False;c.use_light_tree=False;c.sample_clamp_indirect=4;R.use_persistent_data=True;R.resolution_x=W;R.resolution_y=H;sc.view_settings.view_transform='AgX';sc.view_settings.look=look;sc.view_settings.exposure=expo;R.image_settings.file_format='JPEG';R.image_settings.quality=96;R.use_motion_blur=False
        w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;s.bg=w.node_tree.nodes['Background'];s.bg.inputs[0].default_value=tuple(sky)+(1,);s.bg.inputs[1].default_value=amb;c=bpy.data.cameras.new('c');s.c=c;s.co=bpy.data.objects.new('c',c);sc.collection.objects.link(s.co);sc.camera=s.co;c.sensor_fit='VERTICAL';c.sensor_height=36
    def cam(s,l,at,f=60,roll=0,focus=None,fs=0):
        s.co.location=l;q=(Vector(at)-Vector(l)).to_track_quat('-Z','Y');s.co.rotation_euler=(q.to_matrix()@Matrix.Rotation(rad(roll),3,'Z')).to_euler();s.c.lens=f;s.c.dof.use_dof=bool(fs)
        if fs:s.c.dof.aperture_fstop=fs;s.c.dof.focus_distance=(Vector(focus if focus is not None else at)-Vector(l)).length
    def area(s,l,at,p,c=(1,1,1),z=1.,zy=None,spread=180):
        d=bpy.data.lights.new('a','AREA');d.energy=p;d.color=c;d.size=z;d.spread=rad(spread)
        if zy:d.shape='RECTANGLE';d.size_y=zy
        o=bpy.data.objects.new('a',d);s.sc.collection.objects.link(o);o.location=l;o.rotation_euler=(Vector(at)-Vector(l)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
    def sun(s,frm,p,c=(1,.9,.75),ang=1.2):
        d=bpy.data.lights.new('s','SUN');d.energy=p;d.color=c;d.angle=rad(ang);o=bpy.data.objects.new('s',d);s.sc.collection.objects.link(o);o.rotation_euler=(-Vector(frm)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
    def point(s,l,p,c,r=.1):d=bpy.data.lights.new('p','POINT');d.energy=p;d.color=c;d.shadow_soft_size=r;o=bpy.data.objects.new('p',d);o.visible_glossy=False;s.sc.collection.objects.link(o);o.location=l;o.visible_camera=False;return o
    def px(s,p):
        """world point -> 0..1 of the picture (x right, y down)"""
        from bpy_extras.object_utils import world_to_camera_view as f;bpy.context.view_layer.update();v=f(s.sc,s.co,Vector(p));return v.x,1-v.y,v.z
    def shot(s,out):s.sc.render.filepath=out;bpy.ops.render.render(write_still=True)
# --------------------------------------------------------------- things
def cardbox(size=(.95,.80,.72),c=0xb98650,name='box'):
    o=Obj(name);w,d,h=size;m=mat('kraft%x'%c,c,.82,blotch=.16,bump=.12,bscale=14);t=mat('tape',0xa9713c,.32,coat=.3);e=mat('kraftd',0x8f6238,.85);o.add(rb(size,(0,0,h/2),.028,(4,4,4),k=2,bulge=.012),m);o.box((w*.19,d+.012,h*.32),(0,0,h*.85),t,.008);o.box((w*.19,d+.004,.012),(0,0,h+.002),t,.004);o.box((w+.004,.012,.006),(0,0,h+.001),e,.002);[o.box((.012,d+.006,.006),(q*(w/2-.02),0,h),e,.002) for q in(-1,1)]
    o.box((.26,.006,.17),(w*.25,-d/2-.003,h*.38),mat('lbl',0xf5f3ec,.6),.003);[o.box((.18-.05*i,.004,.012),(w*.25-.02*i,-d/2-.007,h*.42-.035*i),mat('ink',0x3c3c44,.7),.001) for i in range(3)];return o.done()
def plant(h=.8,pot=0xb5562c,seed=1,n=16,name='plant',c=0x3f8f3a):
    r=random.Random(seed);o=Obj(name);p=mat('pot%x'%pot,pot,.7,blotch=.2,bump=.2);o.add(rb((.44,.44,.36),(0,0,.18),.07,(3,3,3),taper=(1.22,1.22)),p);o.add(rb((.60,.60,.10),(0,0,.36),.04,(3,3,1)),p);o.add(rb((.48,.48,.04),(0,0,.40),.01,(1,1,1)),mat('soil',0x3a2618,.95));g=[mat('leaf%x%d'%(c,i),q,.42,coat=.25) for i,q in enumerate((c,0x5fae45,0x2f7434))]
    for i in range(n):
        a=i*2.4+r.random();b=r.uniform(.20,.42)*h;z=h*r.uniform(.55,1.);P=curve([(0,0,.38),(math.cos(a)*b*.45,math.sin(a)*b*.45,.38+z*.62),(math.cos(a)*b*1.25,math.sin(a)*b*1.25,.38+z*.86),(math.cos(a)*b*2.,math.sin(a)*b*2.,.38+z*.62)],11);u=np.linspace(0,1,11);w=.012+.075*h*np.sin(np.clip((u-.12)/.88,0,1)**.8*math.pi)**.9;o.add(loft(P,w,np.full(11,.010),(0,0,1),6),g[i%3])
    return o.done()
def bear():
    o=Obj('bear');m=mat('fur',0xa8743c,.95,blotch=.25,bump=.8,bscale=26,sheen=.6);l=mat('fur2',0xd9ae74,.95,bump=.6,bscale=26);k=mat('lash',0x0d0a0c,.45);o.add(rb((.42,.34,.46),(0,0,.25),.13,(3,3,3)),m);o.add(rb((.26,.06,.28),(0,-.16,.25),.03,(2,1,2)),l);o.add(rb((.50,.42,.42),(0,-.01,.66),.13,(3,3,3)),m)
    for q in(-1,1):o.add(rb((.17,.10,.17),(q*.21,.02,.87),.05,(2,1,2)),m);o.add(rb((.09,.04,.09),(q*.21,-.04,.87),.018,(1,1,1)),l);o.add(rb((.17,.17,.34),(q*.29,-.04,.32),.07,(2,2,2),rot=(0,q*-22,0)),m);o.add(rb((.20,.32,.19),(q*.15,-.17,.09),.07,(2,2,2)),m);o.box((.055,.03,.07),(q*.11,-.225,.71),k,.012)
    o.add(rb((.22,.09,.15),(0,-.22,.60),.04,(2,1,2)),l);o.box((.08,.04,.05),(0,-.275,.65),k,.015);o.box((.10,.012,.014),(0,-.268,.575),k,.004);return o.done()
def bag():
    o=Obj('bag');m=mat('bagm',0x17181d,.24,coat=.5,bump=.9,bscale=7);r=np.random.default_rng(3);V,F=rb((.62,.56,.66),(0,0,-.40),.20,(6,6,6),taper=(.62,.62));V+=.018*np.sin(V[:,[2,0,1]]*23)*[1,1,.4];o.add((V,F),m);o.add(rb((.16,.15,.14),(0,0,-.03),.04,(2,2,2)),m);[o.add(loft(curve([(0,0,.0),(q*.10,0,.10),(q*.17,-.02,.17),(q*.12,-.03,.10)],7),np.full(7,.035),np.full(7,.016),(0,-1,0)),m) for q in(-1,1)];return o.done()
def phone(tex=None):
    o=Obj('phone');o.add(rb((.44,.05,.84),(0,0,0),.024,(1,1,1)),mat('phb',0x15161c,.25,coat=.6,metal=.3));o.box((.40,.006,.79),(0,-.026,0),mat('phs',0xe8f2ff,.2,emit=1.5),.003);return o.done()
# --------------------------------------------------------------- the stairwell of the eight-floor block
def stairwell(S,door=1,floor='1',seed=1,sun=1):
    """light comes from a high window on the camera's left; the flight climbs along the back wall to the right"""
    o=Obj('well');g=mat('mint',0x8fc39a,.72,blotch=.10,bump=.10,bscale=5);g2=mat('mint2',0x5f9f7a,.6,blotch=.10,bump=.1);cr=mat('cream',0xe9dcb8,.75,blotch=.08,bump=.1,bscale=5);fl=img('ter','terrazzo13',.30,axis='b',rr=(.12,.42),val=.95);st=img('ter2','terrazzo13',.36,axis='b',rr=(.25,.6),val=.80);wb=brick('wbr',0xece7da,0xb9b2a0);rl=mat('rail',0x2c7a55,.35,coat=.4);wd=mat('wood',0x9a6236,.45,blotch=.35,c2=0x7a4a26,bump=.15,coat=.2);yl=mat('nose',0xe0b23a,.5);wt=mat('trim',0xf3efe4,.55)
    o.box((14,12,.2),(0,-1.6,-.1),fl,.001,k=1)
    N,rise,run,x0,y0,y1=12,.30,.44,-.55,1.9,3.7
    for i in range(N):
        o.box((run*(N-i)+3,y1-y0,rise),(x0+run*i+(run*(N-i)+3)/2,(y0+y1)/2,rise*(i+.5)),st,.012);o.box((.05,y1-y0+.01,.05),(x0+run*i+.01,(y0+y1)/2,rise*(i+1)-.02),yl,.008)
    # white brick wall under the banister: stepped top hidden by a sloping beam
    for i in range(1,N):o.box((run+.002,.16,rise*(i+1)),(x0+run*(i+.5),y0-.08,rise*(i+1)/2),wb,.002,k=1)
    a=math.degrees(math.atan2(rise,run));L=math.hypot(run,rise)*(N-1);cx=x0+run*(N+1)/2;cz=rise*(N+1)/2+.13;o.add(rb((L,.24,.22),(cx,y0-.08,cz),.03,(1,1,1),rot=(0,-a,0)),wt)
    o.box((.30,.30,1.55),(x0+run*.62,y0-.08,.775),rl,.04);o.box((.36,.36,.10),(x0+run*.62,y0-.08,1.58),rl,.04)
    p=lambda x,h:(x,y0-.08,(x-x0)*rise/run+.22+h)
    for h,r in((1.02,.075),(.30,.04)):o.tube([p(x0+run*.7,h),p(x0+run*N,h)],r,rl)
    for i in range(3*N-3):x=x0+run*(1.05+i/3);o.tube([p(x,.05),p(x,1.0)],.026,rl,k=6)
    # back wall two tones, side wall
    o.box((5,.2,9),(-3.05-.0,2.05,4.5),g,.001,k=1) if not door else [o.box(z,l,g,.001,k=1) for z,l in(((1.1,.2,9),(-3.95,2.05,4.5)),((.95,.2,9),(-1.025,2.05,4.5)),((1.9,.2,6),(-2.45,2.05,6.4)))]
    o.box((12,.2,9),(2,3.85,4.5),cr,.001,k=1);o.box((.2,14,9),(-4.5,-1.6,4.5),g,.001,k=1);o.box((.22,6,9),(5.6,.9,4.5),cr,.001,k=1)
    if door:
        dx=-2.45;[o.box((.16,.32,3.45),(dx+q*.98,2.02,1.72),wd,.03) for q in(-1,1)];o.box((2.12,.32,.16),(dx,2.02,3.42),wd,.03);w=mat('room',0xd9a86a,.8);o.box((3,.1,4),(dx,5.2,2),w,.001,k=1);[o.box((.1,3.2,4),(dx+q*1.4,3.7,2),w,.001,k=1) for q in(-1,1)];o.box((3,3.2,.1),(dx,3.7,3.9),w,.001,k=1);o.box((2.9,3.2,.06),(dx,3.7,.0),mat('roomf',0x8a5a34,.4),.001,k=1);o.box((1.2,.5,.95),(dx-.5,4.7,.47),mat('cab',0x7d4a2a,.5),.04);o.box((.5,.05,.4),(dx-.5,4.65,1.35),mat('tvx',0x88c8ff,.3,emit=1.2),.02);S.point((dx,3.6,3.2),55,(1,.80,.55),.25)
    o.done();D=None
    if door:
        D=Obj('door');D.box((1.80,.09,3.32),(.90,0,1.67),wd,.02);[D.box((1.30,.03,1.1),(.90,-.05,z),mat('wood2',0x84522c,.5,bump=.15),.02) for z in(.90,2.35)];D.box((.07,.12,.24),(1.62,-.10,1.55),mat('sv',0xb9bcc4,.32,metal=1),.03);D.done()
    # number plate, notice board, meter
    q=Obj('plate');floor or q.box((.01,.01,.01),(0,9,0),g);q.box((.62,.05,.62) if floor else (.01,.01,.01),(0,0,0),mat('pl',0x1e5c96,.4,coat=.3),.03);q.done().pos((-.85 if door else -1.4,1.92,3.35));P=text(floor or ' ',.50,0xffffff);P.location=(-.85 if door else -1.4,1.885,3.35)
    for x,y,h,c,sd in((-4.0,1.3,1.15,0xb5562c,3),(-.62,1.45,.62,0xb5562c,9)) if door else ((-3.4,1.4,1.3,0xb5562c,3),(-2.2,1.65,.7,0x3a6fae,5),(-.75,1.42,.55,0xb5562c,9)):plant(h,c,sd,18).pos((x,y,0),(0,0,sd*40))
    plant(1.25,0xc9693a,21,20).pos((3.55,.75,0))
    if sun:
        G=Obj('gobo');b=mat('blk',0,1);v=np.float64([-5.2,-6.4,7.2]);v/=np.linalg.norm(v);S.sun(v,9.5,(1,.80,.55),.8);c=np.float64([-.3,1.9,2.9])+v*12;z=Vector(v).to_track_quat('Z','Y').to_matrix();H=[]
        for u in np.arange(-6,6.1,1.75):H.append(((.62,14,.05),(u,0)))
        for w in np.arange(-7,7.1,2.1):H.append(((14,.42,.05),(0,w)))
        for s_,(u,w) in H:G.add((rb(s_,(u,w,0),.01,(1,1,1),k=1)),b)
        G.done();G.o.matrix_world=Matrix.Translation(Vector(c))@z.to_4x4();G.o.visible_camera=False;G.o.visible_glossy=False
    S.area((-2.6,-7.5,5.2),(0,0,1.9),330,(1,.96,.90),3.6);S.area((4.8,-1.6,4.8),(0,-.4,2.3),420,(1,.84,.62),1.6);S.area((1.4,1.0,7.6),(1.2,2.0,3),170,(.86,.96,1),3.)
    return dict(door=D,step=lambda i:(x0+run*(i+.5),(y0+y1)/2,rise*(i+1)))
FN=None
def text(t,size,c,emit=0,ext=.006,al='CENTER'):
    global FN
    import glob
    d=bpy.data.curves.new('t','FONT');d.body=t;d.size=size;d.extrude=ext;d.align_x=al;d.align_y='CENTER';o=bpy.data.objects.new('t',d);bpy.context.scene.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);d.materials.append(mat('tx%x%g'%(c,emit),c,.5,emit=emit));o.visible_camera=False;return o
