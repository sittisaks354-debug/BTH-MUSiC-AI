"""box2.py out.jpg spp : close insert, two solid block hands hold a rain-wet parcel with an empty label. plain bpy, a guide picture for the finished one"""
import bpy,sys,math,os
from mathutils import Vector
out,spp=os.path.abspath(sys.argv[1]),int(sys.argv[2])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,rough=.7,emit=0,spec=.4,bump=0,scale=80,coat=0,col2=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];h=lambda c:tuple(((c>>s&255)/255)**2.2 for s in(16,8,0))+(1,)
    b.inputs['Base Color'].default_value=h(c);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08
    if emit:b.inputs['Emission Color'].default_value=h(c);b.inputs['Emission Strength'].default_value=emit
    if bump:
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.01;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def cube(s,l,m,bev=.03,r=(0,0,0),p=None,taper=None,seg=5):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(scale=True,location=False,rotation=False)
    if taper:
        for v in o.data.vertices:
            if v.co.z>0:v.co.x*=taper[0];v.co.y*=taper[1]
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='NONE'
    bpy.ops.object.shade_smooth();o.location=l;o.rotation_euler=r;o.data.materials.append(m)
    if p:o.parent=p
    return o
skin=mat('skin',0xf0b48c,.48,bump=.05,scale=30);card=mat('card',0xb98a56,.72,bump=.25,scale=60);lab=mat('lab',0xf6f6f4,.35,coat=.4);tape=mat('tape',0xd9c08c,.18,coat=1);jac=mat('jac',0xcf6320,.85,bump=.5,scale=160);cream=mat('cream',0xf3e3bd,.8);white=mat('white',0xf0f3f6,.35);cy=mat('cy',0x35f0e8,.4,emit=9);flr=mat('flr',0x20242e,.12,bump=.4,scale=5,spec=.6)
root=bpy.data.objects.new('root',None);sc.collection.objects.link(root);W,H,D=1.26,1.42,.92
cube((W,D,H),(0,0,0),card,.022,p=root)                        # parcel, label side looks at the lens (-Y)
cube((W+.012,D*.5,.012),(0,-.01,H/2+.002),card,.004,p=root);cube((.20,.012,.62),(0,-D/2-.004,H/2-.24),tape,.002,p=root)
cube((.88,.012,.84),(0,-D/2-.006,-.12),lab,.03,p=root)
cube((W*.96,D*.9,.02),(0,0,-H/2-.012),cy,.004,p=root)       # the light leaks out below the box
for s in(-1,1):       # block hands clasp the sides, sleeves come from below the picture
    g=bpy.data.objects.new('h',None);sc.collection.objects.link(g);g.parent=root;g.location=(s*(W/2-.02),-.34,-.40);g.rotation_euler=(.06,s*.05,s*.10)
    cube((.44,.62,.56),(0,0,0),skin,.085,p=g,seg=8)          # one solid block, it clasps the edge of the parcel from the front
    a=bpy.data.objects.new('a',None);sc.collection.objects.link(a);a.parent=g;a.location=(s*.05,.02,-.26);a.rotation_euler=(-.10,s*-.24,0)
    cube((.60,.70,.26),(0,0,-.12),jac,.07,p=a,taper=(.96,.96));cube((.70,.80,1.30),(0,0,-.86),jac,.09,p=a);cube((.715,.815,.20),(0,0,-.74),white,.05,p=a)
    for i in range(7):cube((.055,.012,.018),(-.27+i*.09,-.355,-.17),cream,.004,p=a);cube((.055,.012,.018),(-.27+i*.09,-.405,-.32),cream,.004,p=a)
root.rotation_euler=(-.62,0,.05)
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,2,-3.0));f=bpy.context.object;f.data.materials.append(flr);tile=mat('tile',0x2b3040,.10,bump=.35,scale=7,spec=.6)
for i in range(-4,5):
    for j in range(-2,7):cube((1.46,1.46,.10),(i*1.5+.2,j*1.5,-2.96),tile,.03,seg=2)
def area(l,at,p,c,s):
    d=bpy.data.lights.new('a','AREA');d.energy=p;d.color=c;d.size=s;o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(Vector(at)-Vector(l)).to_track_quat('-Z','Y').to_euler();return o
area((-2.6,-4.2,3.4),(0,0,0),260,(1,.97,.94),2.6);area((3.4,2.6,2.6),(0,0,0),420,(.66,.42,1),2.0);area((-3.6,3.0,1.0),(0,0,-.6),300,(1,.42,.78),2.0);area((0,-1.4,-1.6),(0,0,-.6),26,(.25,1,.95),.8);area((1.5,7,-.5),(0,3,-3.4),900,(.62,.38,1),4)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.09,.22,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
c=bpy.data.cameras.new('c');c.lens=62;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.dof.focus_distance=5.0;c.dof.aperture_fstop=3.2;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);o.location=(0,-4.35,3.55);o.rotation_euler=(Vector((0,-.1,-.12))-o.location).to_track_quat('-Z','Y').to_euler();sc.camera=o
sc.render.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=2;sc.render.resolution_x=576;sc.render.resolution_y=1024;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.55;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.render.filepath=out;bpy.ops.render.render(write_still=True);print('OK')
