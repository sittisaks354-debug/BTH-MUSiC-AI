"""helmet13.py : S13, the helmet was only a band with the hair bursting out of the top. paints a real closed shell (same white, same orange stripe) and takes the spikes away"""
import cv2,numpy as np
O='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/';im=cv2.imread(O+'S13.png').astype(np.float32);Z=4;H,W=im.shape[:2]
X0,Y0,X1,Y1=150,90,440,290;c=im[Y0:Y1,X0:X1];h,w=c.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);yy+=Y0;xx+=X0
g=c.mean(2);sat=c.max(2)-c.min(2)
# 1. background without hair: everything dark above the ears is hair; smooth fill from the sky and the blurred houses
hair=np.uint8((g<112)&(yy<262));hair=cv2.morphologyEx(hair,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(hair);k=max(range(1,n),key=lambda i:s[i][4]);hair=np.uint8(l==k);hair=np.uint8(((np.abs(c-cv2.GaussianBlur(c,(0,0),14)).max(2)>9)|(g<150))&(yy<200))|hair;hair=cv2.morphologyEx(hair,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
# shell outline: superellipse that continues the edges of the band
cx,cy,a,b=294.5,252.,115.,108.;e=2.45
r=(np.abs((xx-cx)/a)**e+np.abs(np.minimum(yy-cy,0)/b)**e)**(1/e);shell=np.clip((1-r)*70+.5,0,1)*(yy<=cy)
# band of the picture stays: its top edge measured by eye
tx=np.float32([181,186,196,210,230,260,290,330,352,370,386,397,404,409]);ty=np.float32([252,236,220,207,191,188,186.5,186.5,188,192,203,216,232,252]);top=np.interp(xx[0],tx,ty)
# the real edge: last hair pixel above the white band in every column
from scipy.ndimage import median_filter,gaussian_filter1d
t2=top.copy()
for i,x in enumerate(xx[0]):
    if 180<=x<=410:
        t=int(round(top[i]-Y0));q=[v for v in range(max(t-14,0),min(t+15,h)) if g[v,i]<(150 if not 288<=x<=336 else 96)]
        if q:t2[i]=max(q)+1+Y0
t2=np.maximum(median_filter(t2,7),top-3);top=(gaussian_filter1d(t2,1.2)+1.6)[None]
new=np.clip(top+8-yy+.5,0,1)*np.clip((1-r)*70+.5,0,1)*(yy<=cy+4)       # where paint is needed
# 2. sky behind the removed spikes
hair=hair*np.uint8((xx>173)&(xx<416));out=np.clip(cv2.dilate(np.float32(hair),np.ones((9,9),np.uint8)),0,1);side=(yy>200);bg=c.copy();m=np.uint8(out>0);m[(shell>.02)|((new>0))]=1;m[(yy>=top)&(xx>181)&(xx<409)]=1
q=cv2.resize(cv2.GaussianBlur(c,(0,0),1.5),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);mq=cv2.resize(cv2.dilate(m,np.ones((3,3),np.uint8)),(q.shape[1],q.shape[0]),interpolation=cv2.INTER_NEAREST)>0
f=q.copy();f[mq]=q[~mq].mean(0)
for z in(8,4,2,1):          # smooth membrane between the real sky around the hole, coarse to fine
    a_,b_=cv2.resize(f,None,fx=1/z,fy=1/z,interpolation=cv2.INTER_AREA),cv2.resize(np.uint8(mq),(max(int(round(mq.shape[1]/z)),1),max(int(round(mq.shape[0]/z)),1)),interpolation=cv2.INTER_NEAREST)>0
    b_=b_[:a_.shape[0],:a_.shape[1]];fix=cv2.resize(q,(a_.shape[1],a_.shape[0]),interpolation=cv2.INTER_AREA)
    for _ in range(500):p=np.pad(a_,((1,1),(1,1),(0,0)),'edge');n_=(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4;a_=np.where(b_[...,None],n_,fix)
    t=cv2.resize(a_,(f.shape[1],f.shape[0]),interpolation=cv2.INTER_LINEAR);f=np.where(mq[...,None],t,q)
f=cv2.resize(np.float32(f),(w,h),interpolation=cv2.INTER_CUBIC);f=f+cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(h,w)).astype(np.float32),(0,0),.8)[...,None]*1.6;mm=cv2.GaussianBlur(np.float32(m),(0,0),1.2)[...,None];bg=c*(1-mm)+f*mm
# 3. shell shading: ball-like normal, soft sky light from above, softbox highlight, darker towards the edge, pink bounce
ny=np.clip((cy-yy)/b,0,1);nx=np.clip((xx-cx)/a,-1,1);rr=np.clip(r,0,1);nz=np.sqrt(np.clip(1-rr**2,0,1))
L=.90+.08*nz+.04*ny-.07*np.abs(nx)**2;B0=im[189:195,255:285].reshape(-1,3).mean(0);base=np.float32(B0)/L[192-Y0,270-X0];col=np.clip(base*np.float32([1.,1.005,1.02]),0,250)[None,None]*(L*(1+.05*np.clip((190-yy)/46,0,1)))[...,None]
edge=np.clip((rr-.80)/.20,0,1)[...,None];col=col*(1-.30*edge)+np.float32([205,176,216])*.30*edge
hl=np.exp(-(((xx-252)/21)**2+((yy-168-(xx-252)*-.10)/5.5)**2)**1.4)[...,None];col=col+hl*30
hl2=np.exp(-(((xx-356)/12)**2+((yy-172-(xx-356)*.22)/3.6)**2)**1.4)[...,None];col=col+hl2*18
# stripe goes on over the top and gets narrower
sc=309.6+(yy-190)*.11;sw=18.6-4.8*np.clip((190-yy)/46,0,1)**1.4;d=np.abs(xx-sc)-sw;st=np.clip(.5-d,0,1)[...,None]
# colour of the stripe read from the band
B=im[193:202,298:322].reshape(-1,3).mean(0);stc=np.float32(B)[None,None]*(L/L[195-Y0,310-X0])[...,None];stc=stc+hl*14;col=col*(1-st)+stc*st
# join: match the paint to the band just below the edge (white parts)
rng=np.random.default_rng(2);col=col+cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),.7)[...,None]*2.2
o=bg*(1-new[...,None])+col*new[...,None]
# thin dark-pink rim light at the outline
rim=np.exp(-((r-.985)/.012)**2)*(yy<top)*(yy<cy-6);o=o+rim[...,None]*np.float32([26,12,30])
keep=np.clip((yy-top)/6.,0,1)*np.float32((xx>181)&(xx<409));o=o*(1-keep[...,None])+c*keep[...,None]
low=np.clip((yy-256)/8,0,1)[...,None];o=o*(1-low)+c*low
im[Y0:Y1,X0:X1]=np.clip(o,0,255);cv2.imwrite('/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/S13_h.png',np.uint8(im))
z=lambda A:cv2.resize(A[110:300,150:440],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);cv2.imwrite('/tmp/claude-0/s/924393148190/scratchpad/ep60/e13/qc/hel.jpg',np.hstack([z(cv2.imread(O+'S13.png')),z(np.uint8(im))]),[1,92])
