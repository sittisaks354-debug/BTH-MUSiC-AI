"""exposure for every camera of every shot, so the developed frame averages the V18 brightness"""
import glob,json,re,sys,numpy as np,edl07
sys.path.insert(0,'../ep02');from dev import dev
from concurrent.futures import ProcessPoolExecutor as X
TG=dict(boom=.43,wrist=.41,fist=.41,warn=.41,black=.40,shut=.40,ret=.44,tap=.44)
def job(a):
    (i,c),L=a;g=TG.get(i,.425);t=g[min(c,len(g)-1)] if isinstance(g,list) else g;a,b=.08,6;L=sorted(L)[::max(1,len(L)//5)]
    for _ in range(9):
        e=(a+b)/2;v=np.mean([dev(p,e).mean(2).mean() for p in L])
        if v<t:a=e
        else:b=e
    return i,c,round(e,3),round(float(v),3),round(float(np.percentile(np.concatenate([dev(p,e).mean(2).ravel()[::7] for p in L]),95)),2)
if __name__=='__main__':
    F={}
    for p in glob.glob('/dev/shm/e7/low/*.exr'):
        m=re.search(r'/([a-z0-9]+)_(\d+)\.exr',p)
        if not m or m[1] not in edl07.DUR:continue
        i,k=m[1],int(m[2]);F.setdefault((i,sum(k/30>=c-1e-9 for c in edl07.INS.get(i,[]))),[]).append(p)
    E={k:[None]*(1+len(edl07.INS.get(k,[]))) for k in edl07.DUR}
    with X(2) as x:
        for i,c,e,v,w in x.map(job,sorted(F.items())):E[i][c]=e;print(i,c,e,v,'w95',w,end=' | ')
    print();print('missing',[k for k,v in E.items() if None in v]);json.dump(E,open('/dev/shm/v18/ex7_new.json','w'))
