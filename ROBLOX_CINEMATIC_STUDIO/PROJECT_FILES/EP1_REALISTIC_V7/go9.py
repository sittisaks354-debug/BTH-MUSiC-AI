import sys,os,itertools
from edl9 import *
import film9,film7
os.makedirs('/tmp/claude-0/s/924393148190/scratchpad/v9/lock',exist_ok=True);Y=film9.Y;Q=[]
for (s,r),g in itertools.groupby(jobs(),lambda j:j[:2]):
    g=[x[2] for x in g];Q+=[(s,r,g[i:i+16]) for i in range(0,len(g),16)]
_o=film7.setup
def _su(*a):
    s=_o(*a);s.render.use_persistent_data=True;return s
film7.setup=_su
Q.sort(key=lambda q:q[1]==12 and q[2][0]>0)
for s,r,g in Q:
    try:os.close(os.open(f'{Y}lock2/{s}_{r}_{g[0]}',os.O_CREAT|os.O_EXCL))
    except FileExistsError:continue
    film7.RATE=r
    try:film7.run(s,g,int(sys.argv[1]),int(sys.argv[2]),1,Y+('fr30' if r==30 else 'fr')+'/%s_%03d.exr')
    except Exception:import traceback;print('ERR',s,r,g[0],traceback.format_exc()[-700:],flush=True)
print('GODONE',flush=True)
