import sys;m,s,k,w=sys.argv[1:5];sys.argv=['x'];import importlib;M=importlib.import_module(m);from eng import *
import eng,perf;perf.KICK.clear()
def _pf(f,t,d,q,_p=eng.perform):
    c=bpy.context.scene.cycles;c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=1;bpy.context.scene.world.light_settings.distance=3;_p(f,t,d,q)
eng.render.__globals__['perform']=_pf
os.makedirs('/dev/shm/e6/st',exist_ok=True)
try:eng.render(s,[int(float(x)) for x in k.split(',')],'/dev/shm/e6/st/%s_%03d.exr',int(w),1 if int(w)<300 else 2,1,0)
except Exception:import traceback;print('ERR',s,traceback.format_exc()[-900:],flush=True)
