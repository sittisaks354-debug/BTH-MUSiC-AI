import bpy,json,sys,time,math
from mathutils import Matrix,Vector
S='/tmp/claude-0/s/943266640788/scratchpad/'; W,sm=int(sys.argv[1]),int(sys.argv[2])
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=S+'bt.glb'); sc=bpy.context.scene
j=json.load(open(S+'bt.json')); e=j['cam']; m=Matrix([[e[r+4*c] for c in range(4)] for r in range(4)])
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.matrix_world=Matrix.Rotation(math.pi/2,4,'X')@m
sc.camera=o; c.sensor_fit='VERTICAL'; c.angle=math.radians(j['fov']); c.clip_end=500; c.dof.use_dof=True; c.dof.focus_distance=10.6; c.dof.aperture_fstop=.4
bpy.context.view_layer.update()
for q in list(bpy.data.objects):
    if q.type=='MESH' and q.matrix_world.translation.y<-10.5: bpy.data.objects.remove(q)
Y=lambda x,y,z:Vector((x,-z,y))   # พิกัด three -> blender
def area(p,t,size,en,col):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=en; l.color=col; q=bpy.data.objects.new('a',l); q.location=Y(*p); q.rotation_euler=(Y(*t)-Y(*p)).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; sc.collection.objects.link(q)
area((4.9,5.5,-9.5),(2.0,2.5,3),4,4200,(1,.62,.2))       # แสงทองจากประตู
area((-5,9,11),(.5,3.8,2.8),5,1500,(1,.86,.72))            # ไฟหลักหน้า
area((8,6,9),(.5,3.5,2.8),5,330,(.55,.62,1))              # ไฟเติมสีฟ้า
area((-6,7,-1),(.5,5,2.8),2.5,420,(.5,.55,1))             # ขอบผมสีฟ้า
for M in bpy.data.materials:
    if M.use_nodes:
        for n in M.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED': n.inputs['Coat Weight'].default_value=.3; n.inputs['Coat Roughness'].default_value=.18
for q in list(bpy.data.objects):
    if q.type=='MESH' and 10.5<q.matrix_world.translation.y<11.5:
        g=bpy.data.materials.new('gold'); g.use_nodes=True; N=g.node_tree; N.nodes.clear(); em=N.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.5,.1,1); em.inputs[1].default_value=1.25; N.links.new(em.outputs[0],N.nodes.new('ShaderNodeOutputMaterial').inputs[0]); q.data.materials.clear(); q.data.materials.append(g)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.25,.3,.8,1); b.inputs[1].default_value=.22
sc.render.engine='CYCLES'; sc.render.resolution_x=W; sc.render.resolution_y=W*16//9; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=0
sc.cycles.samples=sm; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6
sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; sc.render.filepath=S+f'blcov_{W}.jpg'
t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',W,sm,round(time.time()-t,1),'s')
