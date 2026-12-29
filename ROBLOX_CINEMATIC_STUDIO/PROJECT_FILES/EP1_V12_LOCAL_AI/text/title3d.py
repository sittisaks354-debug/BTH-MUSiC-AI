# title3d.py out.png scale samples : the series title as real 3D block letters, transparent film
import bpy,sys,math
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:];out,sc,sp=a[0],int(a[1]),int(a[2])
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;r=s.render;r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=sp;s.cycles.use_denoising=True;r.film_transparent=True;r.resolution_x,r.resolution_y=1080,1080;r.resolution_percentage=sc;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.threads_mode='FIXED';r.threads=int(a[3]) if len(a)>3 else 4;s.view_settings.view_transform='Standard'
F='/tmp/claude-0/s/924393148190/scratchpad/ep60/fonts/'
def mat(n,col,met,rough,em=None,es=0,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    return m
def text(t,font,size,ex,bev,loc,m_face,m_side,rot=(math.pi/2,0,0),sp=1.,off=0.):
    c=bpy.data.curves.new(t,'FONT');c.body=t;c.font=bpy.data.fonts.load(F+font);c.size=size;c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=3;c.offset=off;c.align_x='CENTER';c.align_y='CENTER';c.space_character=sp;o=bpy.data.objects.new(t,c);s.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o=bpy.context.object;o.data.materials.clear();o.data.materials.append(m_face);o.data.materials.append(m_side)
    for p in o.data.polygons:p.material_index=0 if p.normal.z>.92 else 1
    o.select_set(False);return o
W=mat('white',(.90,.92,1.),0,.18,coat=.7);WS=mat('wside',(.16,.05,.50),.2,.25,coat=.5);G=mat('gold',(1.,.42,.015),.35,.16,(1.,.36,.0),.35,coat=.8);GS=mat('gside',(.70,.06,.02),.3,.25,coat=.5);K=mat('ink',(.012,.006,.045),0,.35,coat=.3)
for nm,fs,z,x in (('เลเวล',2.55,1.50,0.),):
    text(nm,'kanit700_thai.ttf',fs,.20,.05,(x,0,z),W,WS,sp=1.07);text(nm,'kanit700_thai.ttf',fs,.17,.05,(x,.16,z-.02),K,K,sp=1.07,off=.095)
z=text('0','kanit800_latin.ttf',4.5,.30,.09,(.92,-.15,-1.02),G,GS);text('0','kanit800_latin.ttf',4.5,.24,.06,(.92,.10,-1.05),K,K,off=.12)
for m1,m2,y,ex,of in ((G,GS,-.15,.30,0.),(K,K,.10,.24,.12)):
    d=text('-','kanit800_latin.ttf',4.5,ex,.09 if of==0 else .06,(-1.55,y,-1.02),m1,m2,off=of);d.scale=(1.0,1,1)
def area(loc,rot,size,col,e):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=col;l.size=size;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
area((-3.5,-6,5),(math.radians(52),0,math.radians(-30)),4,(1,.96,.9),900);area((5,-3,1),(math.radians(85),0,math.radians(62)),3,(.62,.32,1),900);area((-5,1.5,2),(math.radians(80),0,math.radians(-110)),3,(.35,.55,1),900);area((0,2.5,5),(math.radians(-25),0,0),5,(1,.5,.95),700);area((0,-5,-4),(math.radians(125),0,0),4,(1,.55,.2),260)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.07,.22,1);w.node_tree.nodes['Background'].inputs[1].default_value=.8
c=bpy.data.cameras.new('c');c.lens=42;o=bpy.data.objects.new('c',c);s.collection.objects.link(o);o.location=(.50,-6.9,-1.55);o.rotation_euler=(math.radians(101.0),math.radians(-2.2),math.radians(4.0));s.camera=o
r.filepath=out;bpy.ops.render.render(write_still=True)
