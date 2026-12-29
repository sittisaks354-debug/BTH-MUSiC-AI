"""colg.py : small collage kit. cut the block characters out of their design sheets and put them into a rough film frame, as the guide for the picture model"""
import cv2,numpy as np
O='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/';F='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/'
def matte(a,er=3):
    h,w=a.shape[:2];m=np.zeros((h+2,w+2),np.uint8);b=cv2.GaussianBlur(a,(0,0),.8)
    for p in((2,2),(w-3,2),(2,h//2),(w-3,h//2),(2,h-3),(w-3,h-3)):cv2.floodFill(b.copy(),m,p,0,(3,3,3),(3,3,3),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    k=1-(m[1:-1,1:-1]>0).astype(np.float32);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3)));return cv2.GaussianBlur(cv2.erode(k,np.ones((er,er))),(0,0),.7)
def poly(shape,p,s=.8):
    m=np.zeros(shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA);return cv2.GaussianBlur(np.float32(m)/255,(0,0),s)
def grab(a,box,it=5,seed=None):
    m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8);x0,y0,x1,y1=box;m[y0:y1,x0:x1]=cv2.GC_PR_FGD
    if seed is not None:m[seed>0]=cv2.GC_FGD
    cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK);return cv2.GaussianBlur(np.float32((m==1)|(m==3)),(0,0),.7)
class Frame:
    def __init__(s,bg):s.im=np.float32(bg).copy();s.H,s.W=bg.shape[:2]
    def put(s,src,ma,box,ctr,scale,rot=0,gain=(1,1,1),mir=False,sh=0,sy=None):
        """box of the source -> centre ctr; rot clockwise degrees; sh soft shadow under the piece"""
        x0,y0,x1,y1=box;c=src[y0:y1,x0:x1].astype(np.float32);a=ma[y0:y1,x0:x1].copy()
        if mir:c,a=np.ascontiguousarray(c[:,::-1]),np.ascontiguousarray(a[:,::-1])
        q=((x1-x0)/2,(y1-y0)/2);M=cv2.getRotationMatrix2D(q,-rot,scale)
        if sy:M=M@np.float32([[1,0,0],[0,sy,q[1]*(1-sy)],[0,0,1]])
        M[0,2]+=ctr[0]-q[0];M[1,2]+=ctr[1]-q[1];f=cv2.INTER_AREA if scale<1 else cv2.INTER_CUBIC
        C=cv2.warpAffine(c,M,(s.W,s.H),flags=f,borderMode=cv2.BORDER_REPLICATE);A=np.clip(cv2.warpAffine(a,M,(s.W,s.H),flags=f),0,1)[...,None]
        if sh:B=cv2.GaussianBlur(np.roll(A[...,0],(8,-6),(0,1)),(0,0),9)[...,None];s.im=s.im*(1-B*sh)
        s.im=s.im*(1-A)+np.clip(C*np.float32(gain),0,255)*A
    def save(s,f):cv2.imwrite(f,np.uint8(np.clip(s.im,0,255)))

def cut(a,box,body=()):
    """cleaner cut out for white hair and pale cloth: grabCut, sure foreground = coloured or dark pixels inside the box"""
    f=a.astype(np.float32);bg=np.median(np.concatenate([a[:60].reshape(-1,3),a[:,:12].reshape(-1,3)]),0);d=np.abs(cv2.GaussianBlur(f,(0,0),1)-bg);x0,y0,x1,y1=box;sat=f.max(2)-f.min(2)
    m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8);m[y0:y1,x0:x1]=cv2.GC_PR_BGD;sure=(sat>34)|(f.mean(2)<120);sure=cv2.erode(np.uint8(sure),np.ones((3,3)))>0;z=np.zeros_like(sure);z[y0:y1,x0:x1]=1;m[sure&z]=cv2.GC_FGD
    for p in body:q=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(q,[np.int32(p)],1);m[q>0]=cv2.GC_FGD
    cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);k=np.uint8((m==1)|(m==3));k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.uint8(l==max(range(1,n),key=lambda i:st[i][4]));return cv2.GaussianBlur(np.float32(cv2.erode(k,np.ones((3,3)))),(0,0),.7)
