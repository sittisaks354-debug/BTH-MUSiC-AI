import sys,os,glob,cv2,numpy as np
os.environ['TH']='1';cv2.setNumThreads(1);B='/tmp/claude-0/s/924393148190/scratchpad/';sys.path.insert(0,B+'sr');os.chdir(B+'sr');import sr;os.chdir(B+'v13')
i,m=map(int,sys.argv[1:3]);src,dst=sys.argv[3:5];os.makedirs(dst,exist_ok=True)
W,H=1080,1920;yy,xx=np.mgrid[0:H,0:W].astype('f4');vig=1-.16*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2)*2.2,0,1)[...,None]
OFF=dict(call=0,match=53,eyes=101,opn=144,behind2=199,turn=259,kcu2=319)
def rain(k,seed):
    L=np.zeros((H,W),'f4')
    for ly,(n,ln,v,a,th) in enumerate(((70,46,95,.16,1),(26,95,190,.16,2))):
        R=np.random.RandomState(seed*7+ly);x=R.rand(n)*(W+200)-100;y0=R.rand(n)*(H+300);s=.7+R.rand(n)*.6
        for a_,b,q in zip(x,y0,s):y=(b+k*v*q)%(H+300)-150;xx_=a_+((b+k*v*q)//(H+300)*137)%W*.3;cv2.line(L,(int(xx_),int(y)),(int(xx_-ln*q*.10),int(y+ln*q)),float(a*q),th,cv2.LINE_AA)
    return cv2.GaussianBlur(L,(0,0),1.0)[...,None]
fs=sorted(glob.glob(src+'/*.jpg'))[i::m]
for p in fs:
    n=os.path.basename(p)
    if os.path.exists(dst+'/'+n):continue
    s,k=n[:-4].split('_');k=int(k);a=cv2.imread(p);y=cv2.resize(sr.up(a,1),(W,H),interpolation=cv2.INTER_AREA).astype('f4')
    y=np.clip(1-(1-np.clip(y,0,1))**1.32,0,1)**.95;h=cv2.resize(np.clip(y-.72,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(h,(0,0),5)*.38+cv2.GaussianBlur(h,(0,0),20)*.42;y=1-(1-y)*(1-np.clip(cv2.resize(b,(W,H)),0,1))
    lo=cv2.resize(y,(W//4,H//4),interpolation=cv2.INTER_AREA);bl=np.clip(lo[...,0]-1.25*lo[...,2]-.22,0,1)*np.clip((lo[...,0]-.5)/.25,0,1);pu=np.clip((lo[...,0]-lo[...,1]-.05)/.12,0,1)*np.clip((lo[...,0]-.62)/.2,0,1)*(lo[...,2]>lo[...,1]*.96)*.55;bl=bl*(pu<.02)
    G=lambda m,c:sum(cv2.GaussianBlur(m,(0,0),q)*w for q,w in((7,.8),(26,1.1),(60,.9)))[...,None]*np.array(c,'f4')
    gl=cv2.resize(G(bl.astype('f4'),(1.,.52,.08))+G(pu.astype('f4'),(1.,.25,.62)),(W,H));y=1-(1-y)*(1-np.clip(gl,0,.85))
    r=rain(k+OFF[s],OFF[s]+1);y=y+r*np.array([1.,.93,.84],'f4')*1.35
    y=np.clip(y*vig,0,1);y=y+(y*(1-y))*(y-.5)*.35
    t=dst+'/'+n[:-4]+'.t.jpg';cv2.imwrite(t,(np.clip(y,0,1)*255+.5).astype('u1'),[1,96]);os.replace(t,dst+'/'+n)
