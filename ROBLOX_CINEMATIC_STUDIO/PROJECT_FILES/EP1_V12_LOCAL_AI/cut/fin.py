"""fin.py : motion clip (480x832, 24 fps) -> HD frames at 30 fps, only the frames the edit really uses.
frames(cut) needs: clip id, start (source frame), rate (source frames per output frame), n output frames, pp ping-pong, match colour, det detail transfer from the HD key picture"""
import os,sys,cv2,time,json,numpy as np;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx')
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/e1/'
def load(clip):
    d=f'{E}v/{clip}/';n=len([f for f in os.listdir(d) if f.endswith('.png')]);return [cv2.imread(f'{d}{i:03d}.png')[:,6:474] for i in range(n)]
def pos(cut,N):
    p=cut.get('start',0)+np.arange(cut['n'])*cut.get('rate',.8);m=N-1
    if cut.get('pp',1):q=np.mod(p,2*m);p=np.where(q>m,2*m-q,q)
    return np.round(np.clip(p,0,m)*8)/8
def match(F,k=1.):
    """slow colour and brightness drift of the clip is taken back to its first frame"""
    st=np.array([[*cv2.meanStdDev(f)] for f in F])[...,0];mu,sd=st[:,0],st[:,1];from scipy.signal import savgol_filter as sg
    w=min(len(F)//2*2-1,15);mu=sg(mu,w,1,axis=0);sd=sg(sd,w,1,axis=0);o=[]
    for f,m,s in zip(F,mu,sd):
        g=np.clip(sd[0]/s,.82,1.22);b=mu[0]-m*g;g=1+(g-1)*k;b=b*k;o.append(np.clip(np.float32(f)*g+b,0,255))
    return o
_D=None
def detail(fr,KU,Kq,amt=1.):
    """fr HD frame float; bring back the fine detail of the HD key picture where the picture still shows the same thing"""
    global _D
    if _D is None:_D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);_D.setFinestScale(1)
    h,w=fr.shape[:2];q=cv2.resize(fr,(w//2,h//2),interpolation=cv2.INTER_AREA);G=lambda x:cv2.cvtColor(np.uint8(np.clip(x,0,255)),cv2.COLOR_BGR2GRAY)
    f=_D.calc(G(q),G(Kq),None);f=cv2.GaussianBlur(f,(0,0),1.5);yy,xx=np.mgrid[0:h//2,0:w//2].astype(np.float32);W=cv2.remap(Kq,xx+f[...,0],yy+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # trust: same local colour, smooth flow
    a=cv2.GaussianBlur(q,(0,0),2.5);b=cv2.GaussianBlur(W,(0,0),2.5);e=np.abs(a-b).max(2);gx=np.abs(cv2.Sobel(f[...,0],cv2.CV_32F,1,0,ksize=3))+np.abs(cv2.Sobel(f[...,1],cv2.CV_32F,0,1,ksize=3))+np.abs(cv2.Sobel(f[...,0],cv2.CV_32F,0,1,ksize=3))+np.abs(cv2.Sobel(f[...,1],cv2.CV_32F,1,0,ksize=3))
    c=np.exp(-(e/11.)**2)*np.exp(-(cv2.GaussianBlur(gx,(0,0),2)/1.1)**2);c=cv2.GaussianBlur(cv2.erode(c,np.ones((5,5))),(0,0),3)*amt
    mx=cv2.resize(xx+f[...,0],(w,h),interpolation=cv2.INTER_LINEAR)*2+.5;my=cv2.resize(yy+f[...,1],(w,h),interpolation=cv2.INTER_LINEAR)*2+.5
    H=cv2.remap(KU,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);C=cv2.resize(c,(w,h),interpolation=cv2.INTER_LINEAR)[...,None]
    # key detail (high band) on the moving picture's own light (low band)
    lo=cv2.GaussianBlur(fr,(0,0),7);hi=H-cv2.GaussianBlur(H,(0,0),7);return fr*(1-C)+(lo+hi)*C,c
def frames(cut,out,pre=.75):
    import sr,rife
    os.makedirs(out,exist_ok=True);F=load(cut['clip']);P=pos(cut,len(F));U=sorted(set(P));todo=[p for p in U if not os.path.exists(f'{out}/{int(p*8):04d}.jpg')]
    if todo:
        F=match(F,cut.get('match',1.)) if cut.get('match',1.) else [np.float32(f) for f in F];KU=None
        if cut.get('det',0):KU=cv2.imread(f"{E}ku/{cut['clip'].split('_')[0]}.png").astype(np.float32);x=576/480*1.875;a=int(round(6*x));KU=cv2.resize(KU[:,a:1080-a],(1080,1920),interpolation=cv2.INTER_CUBIC);Kq=cv2.resize(KU,(540,960),interpolation=cv2.INTER_AREA)
        for p in todo:
            i=int(p);t=p-i;f=F[i] if t==0 else rife.mid(F[i],F[min(i+1,len(F)-1)],t);y=sr.up(np.clip(f,0,255),pre=pre)
            if KU is not None:y,_=detail(y,KU,Kq,cut['det'])
            cv2.imwrite(f'{out}/{int(p*8):04d}.tmp.jpg',np.uint8(np.clip(y,0,255)),[1,95]);os.replace(f'{out}/{int(p*8):04d}.tmp.jpg',f'{out}/{int(p*8):04d}.jpg')
    return P,[f'{out}/{int(p*8):04d}.jpg' for p in P]
