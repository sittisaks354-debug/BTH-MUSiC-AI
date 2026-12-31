"""real render: every film frame at 30 fps, 900x1600, developed at once and kept as a picture. final4.py shot part of spp threads"""
import sys,os,cv2,time,json
_a=sys.argv[1:];sys.argv=['x']
from shots4 import *
import eng;from dev import dev
import edl5 as edl
import perf;perf.KICK.clear()   # jolts left over from an old film
W0=D+'ep02/';B='/dev/shm/fr4/';os.makedirs(B,exist_ok=True)
EX=json.load(open(W0+'ex4.json'))
def ex(i,k):
    e=EX[i];return e if not isinstance(e,list) else e[k>=round(edl.IN[i]*30)]
def go(i,part,of,spp,th):
    film7.SID=i;film.SH={};LATE.clear();n=edl.N30(i);fr=[k for k in range(n) if (k*of//n)==part and not os.path.exists(B+'%s_%03d.webp'%(i,k))]
    if not fr:return
    t0=time.time();tmp='tmp_%d'%os.getpid();o='/dev/shm/ep2tmp';os.makedirs(o,exist_ok=True)
    def sink(sid,k,p):
        q=B+'t%d.webp'%os.getpid();ok=cv2.imwrite(q,(dev(p,ex(i,k))*255+.5).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,93])
        if not ok or os.path.getsize(q)<8000:raise RuntimeError('picture not written, disk full?')
        os.replace(q,B+'%s_%03d.webp'%(i,k))
    eng.SINK=sink;render(i,fr,o+'/'+tmp+'_%s.exr',900,spp,th,0);print('OK',i,part,len(fr),round((time.time()-t0)/len(fr),1),flush=True)
if __name__=='__main__':
    i,part,of,spp,th=_a[0],*map(int,_a[1:6])
    try:go(i,part,of,spp,th)
    except Exception:import traceback;print('ERR',i,part,traceback.format_exc()[-900:],flush=True);sys.exit(1)
