# num3d.py outdir : level numbers as glossy 3D blocks. no number may contain the digit 1 (story rule)
import bpy,sys,math,os
out=sys.argv[1];os.makedirs(out,exist_ok=True);F='/tmp/claude-0/s/924393148190/scratchpad/ep60/fonts/'
RANK=dict(low=((.30,.74,1.),(.03,.30,.62),(.25,.75,1.)),mid=((.26,.90,.46),(.02,.36,.22),(.2,1.,.55)),high=((1.,.56,.12),(.62,.20,.02),(1.,.6,.15)),top=((1.,.32,.78),(.45,.04,.42),(1.,.35,.85)),zero=((1.,.42,.015),(.70,.06,.02),(1.,.36,.0)),dead=((.62,.64,.70),(.14,.15,.20),(.3,.3,.35)))
N=[('2','low'),('3','low'),('5','low'),('7','low'),('8','low'),('24','mid'),('36','mid'),('47','mid'),('52','mid'),('63','mid'),('75','high'),('88','high'),('99','high'),('203','top'),('340','top'),('-0','zero'),('0','dead')]
for n,rk in N:
    assert '1' not in n
    f=f'{out}/n_{n}.png'
    if os.path.exists(f):continue
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;r=s.render;r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=40;s.cycles.use_denoising=True;r.film_transparent=True;w=300+190*(len(n)-1);r.resolution_x,r.resolution_y=w,340;r.resolution_percentage=100;r.threads_mode='FIXED';r.threads=2;r.image_settings.color_mode='RGBA'
    s.view_settings.view_transform='Standard'
    def mat(nm,col,rough,em=None,es=0,coat=.6):
        m=bpy.data.materials.new(nm);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat
        if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
        return m
    a,b_,g=RANK[rk];A=mat('f',a,.16,g,.16,coat=.9);B=mat('s',b_,.28,g,.06);K=mat('k',(.012,.010,.05),.4,coat=.2)
    def text(t,ex,bev,loc,m1,m2,off=0.):
        c=bpy.data.curves.new('t','FONT');c.body=t;c.font=bpy.data.fonts.load(F+'kanit800_latin.ttf');c.size=2.6;c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=3;c.offset=off;c.align_x='CENTER';c.align_y='CENTER';o=bpy.data.objects.new('t',c);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(math.pi/2,0,0);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o=bpy.context.object;o.data.materials.clear();o.data.materials.append(m1);o.data.materials.append(m2)
        for p in o.data.polygons:p.material_index=0 if p.normal.z>.92 else 1
        o.select_set(False)
    text(n,.22,.055,(0,0,0),A,B);text(n,.15,.05,(0,.14,-.02),K,K,.085)
    def area(loc,rot,size,col,e):
        l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=col;l.size=size;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    area((-3,-5,4),(math.radians(52),0,math.radians(-30)),3.5,(1,.97,.92),210);area((4,-2.5,1),(math.radians(85),0,math.radians(60)),2.5,(.6,.5,1),200);area((0,2,4),(math.radians(-30),0,0),3,(1,1,1),220)
    W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.4,.45,.6,1);W.node_tree.nodes['Background'].inputs[1].default_value=.42
    c=bpy.data.cameras.new('c');c.lens=50;c.sensor_fit='VERTICAL';o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(.55,-6.4,-.75);o.rotation_euler=(math.radians(96.5),0,math.radians(4.9));s.camera=o
    r.filepath=f;bpy.ops.render.render(write_still=True);print('num',n,flush=True)
