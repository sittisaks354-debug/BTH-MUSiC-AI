"""helmet14.py : S14, the rim of the helmet gets the same black rubber as in S13 (it had come out orange); nose nearer to the skin"""
import cv2,numpy as np,sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');import nose
O='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/';F='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/';im=cv2.imread(O+('S14_orangerim.png' if __import__('os').path.exists(O+'S14_orangerim.png') else 'S14.png'));f=im.astype(np.float32);H,W=f.shape[:2]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);b,g,r=[f[...,i] for i in range(3)]
# curve of the upper edge of the rim, read from the picture
X=np.float32([80,92,150,220,290,360,430,480,500]);T=np.float32([378,369,365,362,360.5,360.5,362,367,374]);B=np.float32([402,400,396,392,390,390,392,397,404]);t=np.interp(xx[0],X,T)[None];q=np.interp(xx[0],X,B)[None]
z=np.clip((yy-t)/1.6+.5,0,1)*np.clip((q+3-yy)/1.6+.5,0,1)*np.clip((xx-84)/3,0,1)*np.clip((498-xx)/3,0,1)
o=np.clip((r-b-38)/26,0,1)*np.clip((r-g-18)/14,0,1);o=cv2.GaussianBlur(cv2.morphologyEx(o.astype(np.float32),cv2.MORPH_CLOSE,np.ones((3,5))),(0,0),.7)*z
L=f.max(2);d=np.stack([26+np.clip(L-60,0,255)*.10+np.clip(L-215,0,255)*2.2,24+np.clip(L-60,0,255)*.09+np.clip(L-215,0,255)*2.0,26+np.clip(L-60,0,255)*.10+np.clip(L-215,0,255)*2.1],-1);f=f*(1-o[...,None])+d*o[...,None]
im2=nose.tone(np.uint8(np.clip(f,0,255)),[262,518,334,584],.6);cv2.imwrite(F+'S14_f.png',im2)
c=lambda i:cv2.resize(i[190:620,40:520],None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC);cv2.imwrite('/tmp/claude-0/s/924393148190/scratchpad/ep60/e13/qc/h14.jpg',np.hstack([c(im),c(im2)]),[1,91])
