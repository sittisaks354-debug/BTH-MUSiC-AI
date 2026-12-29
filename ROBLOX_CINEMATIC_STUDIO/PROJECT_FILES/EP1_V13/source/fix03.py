"""shot 3: block irises of the character design, dark gap under the chin like the identity picture"""
import sys,cv2,numpy as np;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');from eyes import block_iris
S='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/';im=cv2.imread(S+'o/S03_raw.png').astype(np.float32)
im=block_iris(im,[[166,320],[246,322],[247,400],[163,402]],(210,357,31),(.045,-.03),.80);im=block_iris(im,[[335,319],[416,320],[417,400],[333,400]],(375,354.5,31),(.0,-.03),.80)
h,w=im.shape[:2];m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32([[178,541],[408,541],[404,566],[372,584],[336,600],[300,612],[288,610],[276,600],[236,585],[196,572],[182,560]])],255);m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2.2)[...,None]
hsv=cv2.cvtColor(im.clip(0,255).astype('u1'),cv2.COLOR_BGR2HSV).astype(np.float32);cy=((hsv[...,0]>66)&(hsv[...,0]<107)&(hsv[...,1]>55)).astype(np.float32);cy=cv2.GaussianBlur(cv2.dilate(cy,np.ones((3,3))),(0,0),1.6)[...,None];a=m*cy
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);g=np.clip((yy-541)/62,0,1)[...,None];e=np.exp(-((xx-292)/70)**2)[...,None];neck=np.float32([30,33,44])*(1-g)+np.float32([34,28,20])*g+np.float32([26,24,4])*g*e;im=im*(1-a)+neck*a
cv2.imwrite(S+'o/S03.png',im.clip(0,255).astype('u1'));c=im[230:640,60:510].clip(0,255).astype('u1');cv2.imwrite(S+'w/s3f.png',cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
