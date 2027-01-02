"""real render: every film frame at 30 fps, 900x1600, developed at once and kept as a picture. final7.py shot part of spp threads"""
import sys,os,cv2,time,json
_a=sys.argv[1:];sys.argv=['x']
from s8all import *
import eng;from dev import dev
import edl08 as edl
import perf;perf.KICK.clear()   # jolts left over from an old film
W0=D+'ep08/';B=os.environ.get('FB','/dev/shm/fr8/');os.makedirs(B,exist_ok=True)
EX=json.load(open(W0+'ex8.json'))
def ex(i,k):
    e=EX[i];return e if not isinstance(e,list) else e[sum(k/30>=c-1e-9 for c in edl.INS.get(i,[]))]
GI=os.environ.get('GI','1')=='1'
NEAR=[]
def lensclear():
    """a floating chip closer than .6 m to the lens fills the picture with a blurred patch for a frame or two: leave it out"""
    for o in NEAR:o.hide_render=False
    NEAR.clear();bpy.context.view_layer.update();c=rig.CAM.matrix_world.translation
    for o in bpy.data.objects:
        if o.type=='MESH' and not o.hide_render and (o.matrix_world.translation-c).length<.6 and o.data.materials and o.data.materials[0] and o.data.materials[0].name[:2]=='cb':o.hide_render=True;NEAR.append(o)
def nolamps():
    """glowing things glow, but are never counted as lamps: when an eye closes the kept scene recounts its lamps, half the light samples go to them and faces get a worm pattern (rule 189)"""
    for m in bpy.data.materials:
        if m.cycles.emission_sampling!='NONE':m.cycles.emission_sampling='NONE'
def mattface():
    """eyes and mouths do not mirror the front lamp: the pupil stays black and the iris keeps its colour"""
    if os.environ.get('EYE','1')!='1':return
    for m in bpy.data.materials:
        if m.name.startswith(('eyeW','iris','pupil','lash','mouth','tongue','teeth','tu6d','mo8k')) and m.use_nodes and 'mf' not in m:
            b=m.node_tree.nodes.get('Principled BSDF')
            if b:b.inputs['Specular IOR Level'].default_value=.06;b.inputs['Roughness'].default_value=.9;[b.inputs[k].__setattr__('default_value',0) for k in ('Coat Weight','Sheen Weight') if k in b.inputs]
            m['mf']=1
if GI:   # bounced light is approximated: about a quarter faster
    def pf(f,t,d,s,_p=eng.perform):
        c=bpy.context.scene.cycles;c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=1;bpy.context.scene.world.light_settings.distance=3;OQ and setattr(c,'denoising_quality',OQ);OP and setattr(c,'denoising_prefilter',OP);_p(f,t,d,s);lensclear();mattface();nolamps()
    OQ=os.environ.get('OQ');OP=os.environ.get('OP')
    eng.render.__globals__['perform']=pf
def go(i,part,of,spp,th):
    film7.SID=i;film.SH={};LATE.clear();n=edl.N30(i);fr=[k for k in (json.loads(os.environ['FRM']) if 'FRM' in os.environ else range(n)) if (k*of//n)==part and not os.path.exists(B+'%s_%03d.webp'%(i,k))]
    if not fr:return
    t0=time.time();tmp='tmp_%d'%os.getpid();o='/dev/shm/ep5tmp';os.makedirs(o,exist_ok=True)
    def sink(sid,k,p):
        q=B+'t%d.webp'%os.getpid();ok=cv2.imwrite(q,(dev(p,ex(i,k))*255+.5).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,93])
        if not ok or os.path.getsize(q)<8000:raise RuntimeError('picture not written, disk full?')
        os.replace(q,B+'%s_%03d.webp'%(i,k))
    eng.CUTF={int(-(-(c*30-1e-6)//1)) for c in edl.INS.get(i,[])};eng.SINK=sink;render(i,fr,o+'/'+tmp+'_%s.exr',900,spp,th,0);print('OK',i,part,len(fr),round((time.time()-t0)/len(fr),1),flush=True)
if __name__=='__main__':
    i,part,of,spp,th=_a[0],*map(int,_a[1:6])
    try:go(i,part,of,spp,th)
    except Exception:import traceback;print('ERR',i,part,traceback.format_exc()[-900:],flush=True);sys.exit(1)
