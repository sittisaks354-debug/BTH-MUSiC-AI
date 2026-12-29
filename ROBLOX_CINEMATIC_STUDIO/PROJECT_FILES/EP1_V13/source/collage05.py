"""collage05.py : S05, the customer came out as a soft human (round eyes, fingers). puts the real block character (K_cust) in his place as a rough collage; the picture model then melts it into one frame"""
import cv2,numpy as np
O='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/';im=cv2.imread(O+'S05.png').astype(np.float32);K=cv2.imread(O+'K_cust.png');N=cv2.imread(O+'N2.png');H,W=im.shape[:2]
def matte(a):
    """cut out of the plain grey studio wall"""
    h,w=a.shape[:2];m=np.zeros((h+2,w+2),np.uint8);b=cv2.GaussianBlur(a,(0,0),.8)
    for p in((2,2),(w-3,2),(2,h//2),(w-3,h//2)):cv2.floodFill(b.copy(),m,p,0,(3,3,3),(3,3,3),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    k=1-(m[1:-1,1:-1]>0).astype(np.float32);k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3)));return cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))),(0,0),.7)
MK,MN=matte(K),matte(N)
def put(src,ma,box,ctr,scale,rot,gain=(1,1,1),soft=0,mir=False):
    """box of the source -> centre ctr of the picture; rot clockwise in degrees"""
    x0,y0,x1,y1=box;s=src[y0:y1,x0:x1].astype(np.float32);a=ma[y0:y1,x0:x1].copy()
    if soft:e=np.ones_like(a);e[:soft]=np.linspace(0,1,soft)[:,None];a*=e
    if mir:s,a=s[:,::-1],a[:,::-1]
    c=((x1-x0)/2,(y1-y0)/2);M=cv2.getRotationMatrix2D(c,-rot,scale);M[0,2]+=ctr[0]-c[0];M[1,2]+=ctr[1]-c[1]
    q=cv2.warpAffine(np.ascontiguousarray(s),M,(W,H),flags=cv2.INTER_AREA);b=np.clip(cv2.warpAffine(np.ascontiguousarray(a),M,(W,H),flags=cv2.INTER_AREA),0,1)[...,None];im[:]=im*(1-b)+q*np.float32(gain)*b
orig=im.copy()
# shouting mouth, painted flat on the face of the design
k4=cv2.resize(K,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);p=np.float32([[-31,-12],[-20,-19],[20,-19],[31,-12],[27,17],[14,24],[-14,24],[-27,17]]);Mx,My=247,327;pt=lambda q:np.int32((np.float32(q)+[Mx,My])*4)
cv2.fillPoly(k4,[pt(p)],(28,18,58),cv2.LINE_AA);cv2.ellipse(k4,tuple(int(v) for v in pt([0,18])),(4*17,4*9),0,0,360,(92,84,206),-1,cv2.LINE_AA);cv2.fillPoly(k4,[pt([[-25,-13],[-18,-17],[18,-17],[25,-13],[23,-6],[-23,-6]])],(236,238,240),cv2.LINE_AA);K=cv2.resize(k4,(K.shape[1],K.shape[0]),interpolation=cv2.INTER_AREA)
def wall(poly,src):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(poly)],255);m=cv2.GaussianBlur(np.float32(m)/255,(0,0),2)[...,None];im[:]=im*(1-m)+np.float32(src)*m
wall([(330,60),(500,60),(500,150),(470,240),(345,240),(328,190)],(168,205,222))
wall([(304,300),(350,280),(386,262),(400,300),(372,345),(330,372),(304,350)],(196,220,226))
b,g,r=[orig[...,i] for i in range(3)];rail=np.float32((g>r+22)&(g>b+4)&(g<190));rail[:,:300]=0;rail[:110]=0;rail[430:]=0;rail=cv2.GaussianBlur(cv2.morphologyEx(rail,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.7)[...,None]
warm=(.93,1.,1.05)
put(K,MK,(118,366,396,628),(512,268),.72,30,warm)                     # body leans over the railing
im[:]=im*(1-rail)+orig*rail
put(K,MK,(28,372,148,632),(376,296),.56,54,warm)                     # the arm that points down at him, in front of the railing
put(K,MK,(36,556,132,628),(512,196),.62,-34,warm)                      # the other hand holds the railing
put(K,MK,(124,118,392,374),(424,164),.70,14,warm)                     # head
put(N,MN,(143,596,236,672),(252,682),.72,-6,(.90,.95,1.))             # hero: one solid block instead of a fist
cv2.imwrite('/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/S05_col.png',np.uint8(np.clip(im,0,255)))
