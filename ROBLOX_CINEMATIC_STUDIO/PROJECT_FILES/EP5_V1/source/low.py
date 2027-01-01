"""low.py module shot step [w]: small quick frames of a shot -> /dev/shm/e5/low"""
import sys;_a=sys.argv[1:];sys.argv=['x']
import importlib;M=importlib.import_module(_a[0]);from eng import *
import eng,perf,edl05;perf.KICK.clear();eng.SINK=None;s=_a[1];st=float(_a[2]);n=edl05.N30(s);w=int(_a[3]) if len(_a)>3 else 234
import glob,os
def _pf(f,t,d,q,_p=eng.perform):
    c=bpy.context.scene.cycles;c.use_fast_gi=True;c.fast_gi_method='REPLACE';c.ao_bounces_render=1;bpy.context.scene.world.light_settings.distance=3;_p(f,t,d,q)
eng.render.__globals__['perform']=_pf
[os.remove(p) for p in glob.glob(f'/dev/shm/e5/low/{s}_???.exr')]
fr=sorted({0,n-1}|{min(n-1,round(i*st*30)) for i in range(int(n/30/st)+1)})
os.makedirs('/dev/shm/e5/low',exist_ok=True)
try:eng.render(s,fr,'/dev/shm/e5/low/%s_%03d.exr',w,1,1,0)
except Exception:import traceback;print('ERR',s,traceback.format_exc()[-700:],flush=True)
