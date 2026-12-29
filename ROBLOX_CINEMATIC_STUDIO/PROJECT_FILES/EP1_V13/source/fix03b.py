"""shot 3 again: the eyes of the identity picture (flat rectangular white, tall block iris, thick lash bar with a hook), brows a little higher"""
import sys,cv2,numpy as np;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');from lash import eye,skin
S='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/';im=cv2.imread(S+'o/S03_round.png').astype(np.float32);h,w=im.shape[:2]
b,g,r=im[...,0],im[...,1],im[...,2]
brow=np.zeros((h,w),bool);t=np.zeros((h,w),np.uint8);cv2.fillPoly(t,[np.int32([[140,302],[262,256],[262,300],[205,310],[172,326],[144,330]]),np.int32([[322,262],[436,296],[436,330],[416,326],[380,312],[322,296]])],1);brow=t>0
im=skin(im,[(146,309,258,412,20),(326,309,430,410,20)],brow)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);sm=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
d=10*sm(222,288,yy)*(1-sm(318,372,yy))*sm(118,150,xx)*(1-sm(428,462,xx));im=cv2.remap(im,xx,yy+d,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
A=np.float32;im=eye(im,(163,327,249,406),(.03,0),.92,'L',A([.84,.88,.76]),A([.94,.91,.89]));im=eye(im,(333,326,419,405),(-.02,0),.92,'R',A([.90,.88,.88]),A([.95,.88,.92]))
cv2.imwrite(S+'o/S03.png',im.clip(0,255).astype('u1'))
a=cv2.imread(S+'o/N2.png')[120:370,220:560];b=im[200:560,60:510].clip(0,255).astype('u1');H=900;cv2.imwrite(S+'w/s3g.jpg',np.hstack([cv2.resize(x,(int(x.shape[1]*H/x.shape[0]),H),interpolation=cv2.INTER_CUBIC) for x in(a,b)]),[1,93])
