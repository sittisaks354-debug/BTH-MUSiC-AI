"""worm.py ep [shots] : speckle left by too few light samples (a worm pattern on faces and clothes). per frame: fine detail of the picture against the calmest frames of the same camera"""
import sys,os,glob,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
ep=sys.argv[1];S='/tmp/claude-0/s/924393148190/scratchpad/';sys.path.insert(0,S+f'ep0{ep}');m=__import__('edl4' if ep=='4' else f'edl0{ep}');B=f'/dev/shm/fr{ep}/'
def fine(g):
    g=g.astype('f4');h=g-cv2.GaussianBlur(g,(0,0),1.2);return cv2.boxFilter(np.abs(h),-1,(25,25))[::20,::20]
def go(s):
    F=sorted(glob.glob(f'{B}{s}_???.webp'))
    if F:P=[(int(f[-8:-5]),cv2.imread(f,0)) for f in F]
    else:
        p=S+f'ep0{ep}/arc{ep}/{s}.mp4'
        if not os.path.exists(p):return s,None
        c=cv2.VideoCapture(p);P=[]
        while 1:
            r,x=c.read()
            if not r:break
            P.append((len(P),cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)))
    cv2.setNumThreads(1);cuts=[0]+[int(-(-(c*30-1e-6)//1)) for c in m.INS.get(s,[])]+[9999];bad=[]
    V={k:fine(g) for k,g in P}
    for a,b in zip(cuts,cuts[1:]):
        K=[k for k in V if a<=k<b]
        if len(K)<4:continue
        t={k:float(np.sort(V[k].ravel())[-int(V[k].size*.25):].mean()) for k in K};lo=np.percentile(list(t.values()),15)
        bad+=[(k,round(float(t[k]/lo),2)) for k in K if t[k]>lo*1.35]
    return s,bad
if __name__=='__main__':
    L=sys.argv[2:] or list(m.DUR)
    with X(2) as e:
        for s,b in e.map(go,L):
            if b:print('WORM',s,len(b),[k for k,_ in b],flush=True)
    print('WORMDONE',len(L))
