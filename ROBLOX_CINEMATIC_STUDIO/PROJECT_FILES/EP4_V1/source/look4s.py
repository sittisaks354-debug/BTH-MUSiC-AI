"""sheet of the small frames at the real exposures + colour numbers against V18"""
import glob,json,re,sys,cv2,numpy as np,edl4
sys.path.insert(0,'../ep02');from dev import dev
from concurrent.futures import ProcessPoolExecutor as X
EX=json.load(open('ex4.json'))
def job(i):
    F=sorted(glob.glob(f'/dev/shm/e4/low/{i}_*.exr'));L=[]
    ks=[int(re.search(r'_(\d+)\.exr',p)[1]) for p in F];cs=[0]+edl4.INS.get(i,[])
    for c in range(len(cs)):
        G=[p for p,k in zip(F,ks) if sum(k/30>=q-1e-9 for q in cs[1:])==c]
        for p in (G[len(G)//4],G[(3*len(G))//4]) if len(cs)==1 else (G[len(G)//2],):L.append((c,dev(p,EX[i][c])))
    return i,L
if __name__=='__main__':
    T=[];S=[]
    with X(4) as x:
        for i,L in x.map(job,list(edl4.DUR)):
            for c,a in L:
                l=a.mean(2);mx,mn=a.max(2),a.min(2);S.append((l.mean(),np.percentile(l,5),np.percentile(l,95),((mx-mn)/(mx+1e-4)).mean(),(a[...,2]-a[...,0]).mean(),l.std()));b=(cv2.resize(a,(200,356),interpolation=cv2.INTER_AREA)*255).astype('u1');cv2.putText(b,f'{i}{c} {S[-1][4]:.2f}',(4,14),0,.45,(0,255,255),1);T.append(b)
    print('bright b5 w95 sat R-B contrast',np.round(np.mean(S,0),3));n=13
    while len(T)%n:T.append(np.zeros_like(T[0]))
    cv2.imwrite('q/exp.jpg',np.vstack([np.hstack(T[k:k+n]) for k in range(0,len(T),n)]),[1,88])
