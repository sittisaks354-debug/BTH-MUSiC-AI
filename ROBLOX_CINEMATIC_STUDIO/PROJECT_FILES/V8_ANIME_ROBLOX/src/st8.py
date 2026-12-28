"""studio render of characters"""
import sys;from body8 import *
def scene(w,h,spp,th=4,exposure=.35,look='AgX - Punchy',vt='AgX'):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=28;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False
    s.render.resolution_x,s.render.resolution_y=w,h;s.render.threads_mode='FIXED';s.render.threads=th;s.view_settings.view_transform=vt;s.view_settings.look=look;s.view_settings.exposure=exposure;s.render.use_persistent_data=True;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94;return s
def light(loc,to,e,col,size):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.color=col;d.size=size;o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,to,lens=50,ortho=None):
    d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();d.lens=lens;d.sensor_fit='AUTO'
    if ortho:d.type='ORTHO';d.ortho_scale=ortho
    bpy.context.scene.camera=o;return o
def world(c,s):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=rgb(c);b.inputs[1].default_value=s
def studio(bg=0xdfe3ec):
    world(bg,.75);light((-3.5,-5,5.5),(0,0,1.6),520,(1,.95,.88),3);light((4,-3,3),(0,0,1.6),160,(.8,.88,1),3);light((2.5,4,5),(0,0,1.8),420,(.85,.92,1),2);light((-3,4,4),(0,0,1.8),260,(1,.85,.75),2)
if __name__=='__main__':
    out,ids=sys.argv[1],sys.argv[2].split(',');yaw=[float(x) for x in sys.argv[3].split(',')];ex=sys.argv[4].split(',') if len(sys.argv)>4 else ['neutral']
    n=len(ids)*len(yaw);s=scene(300*n,560,12);studio();i=0;W=2.25
    for c in ids:
        for y in yaw:
            ch=Char(c);ch.pose(dict(root=((i-(n-1)/2)*W,0,0),yaw=y,face=face8.expr(ex[i%len(ex)])));ch.apply(1.);i+=1
    f=boxm((60,60,.1),mat('flr',0xc9cedb),0);f.location=(0,0,-.05);cam((0,-20,2.6),(0,0,1.62),50,W*n if n*300>560 else 4.2);s.render.filepath=out;bpy.ops.render.render(write_still=True)
