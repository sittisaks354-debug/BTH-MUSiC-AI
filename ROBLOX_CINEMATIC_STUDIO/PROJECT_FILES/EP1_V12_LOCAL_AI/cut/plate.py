"""plate.py id : the set without the actor (LaMa, Apache-2.0) -> ku/<id>_bg.png, used behind an actor who moves"""
import sys,os,cv2,numpy as np;sys.path.insert(0,'../fx')
from rig import lama
J={'S08':dict(p=[[(186,250),(214,206),(300,184),(384,204),(420,236),(428,300),(424,352),(404,396),(470,440),(470,600),(130,600),(130,440),(196,396),(184,345),(180,300)]],box=(0,20,576))}
def run(n):
    j=J[n];K=cv2.imread(f'ku/{n}.png').astype(np.float32);k=cv2.resize(K,(576,1024),interpolation=cv2.INTER_AREA);M=np.zeros((1024,576),np.uint8)
    for p in j['p']:cv2.fillPoly(M,[np.int32(p)],255)
    x,y,z=j['box'];C=np.uint8(k[y:y+z,x:x+z]);c=M[y:y+z,x:x+z];L=lama(cv2.resize(C,(512,512),interpolation=cv2.INTER_AREA),cv2.resize(c,(512,512),interpolation=cv2.INTER_NEAREST));w=int(z*1.875);L=cv2.resize(L.astype(np.float32),(w,w),interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(cv2.dilate(cv2.resize(np.float32(c)/255,(w,w),interpolation=cv2.INTER_LINEAR),np.ones((5,5))),(0,0),2.5)[...,None];X,Y=int(x*1.875),int(y*1.875);B=K[Y:Y+w,X:X+w];K[Y:Y+w,X:X+w]=B*(1-a)+L[:B.shape[0],:B.shape[1]]*a;cv2.imwrite(f'ku/{n}_bg.png',np.uint8(np.clip(K,0,255)));print('plate',n)
if __name__=='__main__':
    for n in sys.argv[1:]:run(n)
