"""corner.py : the cropped fist and sleeve of the customer in the corner of S06 and S12 -> bright window light"""
import cv2,numpy as np
B='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/';o=[]
for i,p,c in(('S06',[(425,-5),(425,95),(470,122),(515,108),(576,62),(576,-5)],[(400,60),(410,130)]),('S12',[(405,-5),(415,20),(450,32),(480,18),(520,-5)],[(385,10),(390,60)])):
    a=cv2.imread(f'{B}o/{i}.png').astype(np.float32);m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(p)],255)
    g=(a[...,1]>a[...,2]+18)&(a[...,1]>a[...,0]+8);g=cv2.dilate(np.uint8(g),np.ones((3,3)));m[g>0]=0           # the green rail stays
    k=np.clip(cv2.GaussianBlur(np.float32(m)/255,(0,0),2.)*1.5,0,1)[...,None];col=np.float32([np.median(a[y-6:y+7,x-6:x+7].reshape(-1,3),0) for x,y in c]);yy=np.linspace(0,1,a.shape[0])[:,None,None]
    f=np.broadcast_to(col.mean(0),a.shape)+np.random.default_rng(1).normal(0,1.2,a.shape);a=a*(1-k)+f*k;cv2.imwrite(f'{B}o/{i}.png',np.uint8(np.clip(a,0,255)));o.append(a[:300])
cv2.imwrite(B+'../e13/qc/co.jpg',np.hstack(o))
