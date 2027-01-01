"""small previews developed like the real frames, so signs and captions can be placed before the real render is ready"""
import glob,json,re,os,sys,cv2
sys.path.insert(0,'../ep02');from dev import dev
import edl06 as edl
from concurrent.futures import ProcessPoolExecutor as X
E=json.load(open('ex6.json'));o='/dev/shm/frlow6/'
def ex(i,k):
    e=E[i];return e if not isinstance(e,list) else e[sum(k/30>=c-1e-9 for c in edl.INS.get(i,[]))]
def job(p):
    m=re.search(r'/([a-z0-9]+)_(\d+)\.exr',p);i,k=m[1],int(m[2])
    if i in edl.DUR:cv2.imwrite(o+f'{i}_{k:03d}.webp',cv2.resize((dev(p,ex(i,k))*255+.5).astype('u1'),(900,1600),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_WEBP_QUALITY,90])
if __name__=='__main__':
    os.makedirs(o,exist_ok=True);P=[p for p in glob.glob('/dev/shm/e6/low/*.exr') if not sys.argv[1:] or re.search(r'/([a-z0-9]+)_',p)[1] in sys.argv[1:]]
    for i in {re.search(r'/([a-z0-9]+)_',p)[1] for p in P}:[os.remove(q) for q in glob.glob(o+i+'_???.webp')]   # STALE previews go first
    with X(1) as x:list(x.map(job,P));print(len(P))
