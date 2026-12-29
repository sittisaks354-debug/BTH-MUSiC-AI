import sys,time;sys.path.insert(0,'.');from cast14 import *;out,spp,W,Hh=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);which=sys.argv[5] if len(sys.argv)>5 else 'full'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;t=time.time();s=nathi();print('build',round(time.time()-t,1),len(s.V))
def L(l,at,p,c,z):
    d=bpy.data.lights.new('a','AREA');d.energy=p;d.color=c;d.size=z;o=bpy.data.objects.new('a',d);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(Vector(at)-Vector(l)).to_track_quat('-Z','Y').to_euler()
L((-3,-4.5,5),(0,0,1.8),420,(1,.95,.88),2.2);L((3.6,2.6,3.6),(0,0,2),420,(1,.93,.82),1.6);L((4,-3,2),(0,0,1.6),110,(.8,.88,1),3)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(mat('gr',0xcfd2d6,.6));bpy.ops.mesh.primitive_plane_add(size=30,location=(0,5,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(M['gr'])
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;c.sensor_fit='VERTICAL';c.sensor_height=36
def cam(l,at,f):o.location=l;o.rotation_euler=(Vector(at)-Vector(l)).to_track_quat('-Z','Y').to_euler();c.lens=f
R=sc.render;R.engine='CYCLES';R.threads_mode='FIXED';R.threads=int(__import__('os').environ.get('TH','4'));sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=int(__import__('os').environ.get('B','3'));sc.cycles.use_light_tree=False;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;R.use_persistent_data=True;sc.cycles.use_adaptive_sampling=False;R.resolution_x=W;R.resolution_y=Hh;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.05;R.image_settings.file_format='PNG'
G=s.mats4(dict(shL=(0,-10,0),shR=(0,10,0),elL=(-8,0,0),elR=(-8,0,0)))
if which=='full':cam((0,-9.5,2.0),(0,0,1.68),85)
if which=='face':cam((-.9,-5.2,2.7),(0,0,2.45),95);s.f.update(mouth=(1,0,-.3),brow=-6,look=(.1,0))
if which=='act':
    cam((-3.2,-8.2,2.3),(0,0,1.62),82);s.f.update(mouth=(1.25,.9,1),brow=(8,8),browy=(1,1),look=(.6,.3),wide=.4);G=s.mats4(dict(root=(0,0,18),chest=(4,-5,8),spine=(3,0,0),head=(-6,6,10),hips=(0,0,0),sit=(0,0,-.05)));s.arm(G,'L',(1.15,-.55,2.55),20,(-20,0,0));s.arm(G,'R',(-.75,-.75,1.45),-15,(10,0,0));s.leg(G,'L',(.42,-.42,.36),0,14);s.leg(G,'R',(-.25,.28,.24),0)

for k in range(2):
    s.put(G);R.filepath=out;t=time.time();bpy.ops.render.render(write_still=True);print('render',round(time.time()-t,1))
