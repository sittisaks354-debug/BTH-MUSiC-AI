import cv2,numpy as np,sys;sys.path.insert(0,'../fx')
from rig import lama
im=cv2.imread('o/S11d.png').astype(np.float32);k0=im.copy()
def rm(poly,keep,box):
    x,y,z=box;s=512/z;M=np.zeros((512,512),np.uint8);cv2.fillPoly(M,[np.int32((np.float32(poly)-[x,y])*s)],255);M=cv2.dilate(M,np.ones((13,13),np.uint8));k=np.zeros_like(M);cv2.fillPoly(k,[np.int32((np.float32(keep)-[x,y])*s)],255);M[k>0]=0
    C=cv2.resize(np.uint8(im[y:y+z,x:x+z]),(512,512),interpolation=cv2.INTER_CUBIC);L=lama(C,M).astype(np.float32);a=cv2.GaussianBlur(np.float32(M)/255,(0,0),2.2)[...,None];o=C*(1-a)+L*a;a=cv2.resize(a,(z,z),interpolation=cv2.INTER_AREA)[...,None];o=cv2.resize(o,(z,z),interpolation=cv2.INTER_AREA);B=im[y:y+z,x:x+z];m=np.clip(a*3,0,1);im[y:y+z,x:x+z]=B*(1-m)+o*m
rm([(167,598),(170,586),(180,581),(192,583),(199,592),(200,599),(193,607),(187,613),(178,614),(169,608)],[(219,574),(208,590),(201.5,600),(196,607),(190,613),(182,622),(190,640),(230,640),(230,574)],(132,545,100))
rm([(382,605),(392,601),(390,592),(396,584),(407,582),(418,586),(423,597),(419,609),(407,614),(396,612),(391,607),(384,611)],[(371,588),(383.5,608.5),(390,613),(399,622),(404,640),(350,640),(350,588)],(345,545,100))
# box and jacket: the same orange as in the shots before; shoes: white
def hue(poly,d,sat,f=3,lo=90,rng=(20,13)):
    global im
    M=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(M,[np.int32(poly)],255);h=cv2.cvtColor(np.uint8(np.clip(im,0,255)),cv2.COLOR_BGR2HSV).astype(np.float32);m=cv2.GaussianBlur(np.float32(M)/255,(0,0),f)*np.clip((h[...,1]-lo)/60,0,1)*np.clip(1-np.abs(h[...,0]-rng[0])/rng[1],0,1)**.5;m=cv2.GaussianBlur(m,(0,0),2.2)
    h[...,0]=np.clip(h[...,0]-m*d,0,179);h[...,1]=np.clip(h[...,1]*(1+sat*m),0,255);im=cv2.cvtColor(np.uint8(h),cv2.COLOR_HSV2BGR).astype(np.float32)
hue([(215,535),(375,535),(415,640),(400,664),(362,672),(362,700),(212,700),(212,672),(172,664),(170,630)],8,.10)
for q in([(213,814),(243,813),(245,842),(236,846),(212,843),(211,830)],[(348,814),(356,806),(378,799),(390,811),(391,823),(378,830),(348,834)]):
    M=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(M,[np.int32(q)],255);w=cv2.GaussianBlur(np.float32(M)/255,(0,0),1.6)[...,None];y=im.mean(2,keepdims=True);t=np.clip((y+(im-y)*.42)*1.9+6,0,225);im=im*(1-w)+t*w
cv2.imwrite('raw/S11d.png',k0.astype(np.uint8));cv2.imwrite('o/S11b.png',np.uint8(np.clip(im,0,255)))
f=lambda x:cv2.resize(np.uint8(np.clip(x,0,255))[520:860,140:440],None,fx=2.9,fy=2.9,interpolation=cv2.INTER_CUBIC);cv2.imwrite('g.jpg',np.hstack([f(k0),f(im)]))
