# worker: takes shots off a shared list; every frame is its own file so work can resume
import sys,os,subprocess
sys.argv=sys.argv;from edl6 import *
W,SPP=sys.argv[1:3]
import film6
os.makedirs(film6.X+'fr3',exist_ok=True);os.makedirs(film6.X+'lock4',exist_ok=True)
for sid in sorted(DUR,key=lambda s:-DUR[s]):
    try:os.close(os.open(film6.X+'lock4/'+sid,os.O_CREAT|os.O_EXCL))
    except FileExistsError:continue
    try:film6.run(sid,range(round(DUR[sid]*12)+1),int(W),int(SPP),1,film6.X+'fr3/%s_%03d.exr')
    except Exception:import traceback;print('ERR',sid,traceback.format_exc()[-800:],flush=True)
