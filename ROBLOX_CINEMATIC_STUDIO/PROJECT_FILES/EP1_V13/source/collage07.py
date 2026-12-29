"""collage07.py : guide for S07 (grandpa puts a plant on the boxes)"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix');from colg import *
import os
s5=cv2.imread(O+('S05_human_bad.png' if os.path.exists(O+'S05_human_bad.png') else 'S05.png'));N=cv2.imread(O+'N2.png');G=cv2.imread(O+'K_gran.png');MN=matte(N);MG=cut(G,(26,126,482,866),[[(150,200),(180,165),(250,142),(330,165),(362,220),(352,345),(170,350)],[(150,372),(350,372),(372,600),(146,600)],[(74,380),(130,380),(134,560),(52,600)],[(372,380),(430,380),(462,600),(386,600)]])
def backdrop():
    b=cv2.resize(s5[230:969,160:576],(576,1024),interpolation=cv2.INTER_CUBIC).astype(np.float32);L=cv2.resize(s5[0:380,0:202],(346,650),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    w=np.clip((346-np.arange(346))/60,0,1)[None,:,None];b[:650,:346]=b[:650,:346]*(1-w)+L*w;f=cv2.resize(s5[884:1012,326:523],(576,374),interpolation=cv2.INTER_CUBIC);b[650:]=f;return cv2.GaussianBlur(b,(0,0),3.2)
def box(F,cx,cy,w,h,d=.32,rot=0,tone=1.):
    """cardboard box seen a little from above: front, side, top, tape"""
    p=lambda q:np.int32((np.float32(q)@np.float32([[np.cos(rot),np.sin(rot)],[-np.sin(rot),np.cos(rot)]])+[cx,cy])*8);x,y=w/2,h/2;k=w*d;lay=np.uint8(np.clip(F.im,0,255))
    A=[[-x,-y],[x-k,-y],[x-k,y],[-x,y]];B=[[x-k,-y],[x,-y-k*.35],[x,y-k*.5],[x-k,y]];T=[[-x,-y],[-x+k,-y-k*.35],[x,-y-k*.35],[x-k,-y]]
    for q,c in((A,(118,158,196)),(B,(84,120,156)),(T,(150,190,222)),([[-k*.55-8,-y],[-k*.55+18,-y],[-k*.55+18,-y+h*.38],[-k*.55-8,-y+h*.38]],(150,176,200))):cv2.fillPoly(lay,[p(q)],tuple(int(v*tone) for v in c),cv2.LINE_AA,3)
    for q in(A,B,T):cv2.polylines(lay,[p(q)],True,(60,88,118),1,cv2.LINE_AA,3)
    F.im=np.float32(lay)
def plant(F,ctr,sc):
    x0,y0,x1,y1=316,720,430,864;c=cv2.resize(s5[y0:y1,x0:x1],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);h,w=c.shape[:2]
    b,g,r=[c[...,i].astype(int) for i in range(3)];leaf=np.uint8((g>b+14)&(g>=r-6)&(g<190));pot=np.zeros((h,w),np.uint8);cv2.fillPoly(pot,[np.int32([[60,222],[272,222],[254,288],[246,410],[92,410],[72,288]])],1)
    leaf[int(h*.60):]=0;m=np.float32(np.maximum(cv2.morphologyEx(leaf,cv2.MORPH_CLOSE,np.ones((5,5))),pot));m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((4,4))),(0,0),1.2);F.put(c,m,(0,0,w,h),ctr,sc/3,0,(1.02,1.03,1.03),sh=.25)
if __name__=='__main__':
    F=Frame(backdrop());A=MG.copy();A[352:640,0:146]=0;A[352:640,358:512]=0                                # grandpa without his hanging arms
    F.put(N,MN,(0,0,768,768),(168,612),.88,-3,(.95,1.,1.03),sh=.3)
    F.put(G,A,(0,118,512,872),(446,742),1.08,-4,(.95,1.,1.03),sh=.3)
    box(F,268,905,236,190,tone=1.);box(F,262,742,206,146,tone=1.03,rot=.03)
    F.put(G,MG,(384,552,476,632),(236,622),.95,-80,(.95,1.,1.03))          # far hand behind the pot
    plant(F,(296,586),1.42)
    a2=MG*poly(G.shape,[(70,362),(132,362),(142,430),(142,560),(128,632),(30,632),(30,520)]);F.put(G,a2,(26,356,146,636),(408,640),1.0,78,(.95,1.,1.03),sh=.25)       # near arm holds the pot
    F.put(N,MN,(143,592,236,674),(146,884),1.05,-6,(.95,1.,1.03),sh=.25);F.put(N,MN,(143,592,236,674),(362,912),1.0,8,(.95,1.,1.03),mir=True,sh=.25)
    F.save(F_:='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/S07_col.png')
