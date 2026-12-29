"""retouch.py id... : wipe things the picture model added by mistake (LaMa, Apache-2.0). raw pictures are kept in raw/"""
import sys,os,cv2,numpy as np;sys.path.insert(0,'../fx')
from rig import lama
J={'S02':[('l',9,[(88,72),(110,95),(133,109)]),('l',9,[(83,152),(125,168),(150,185),(172,193),(174,225),(188,255)]),('l',7,[(104,172),(104,215)]),('l',8,[(173,88),(188,60),(200,42)]),('l',8,[(284,60),(300,75),(310,87),(338,79)]),('l',7,[(345,122),(356,98)]),('l',9,[(403,206),(408,195),(435,180),(462,153)]),('l',8,[(343,327),(380,335),(397,344)]),('l',8,[(368,363),(392,348)]),('l',9,[(306,428),(330,420),(330,405),(350,390),(395,382),(410,375),(420,357)]),('l',7,[(238,260),(256,284)]),('l',6,[(180,300),(178,306)]),('l',10,[(338,404),(368,394),(376,372),(382,352)]),('l',9,[(384,404),(400,388),(408,372),(412,392)]),('l',8,[(161,254),(170,240),(178,232)]),('l',8,[(306,424),(318,408),(340,400)])],
 'S09':[('p',0,[(330,122),(388,150),(380,186),(328,170)])],
 'S10':[('p',0,[(472,484),(576,468),(576,606),(484,602),(479,577),(500,559),(507,540),(500,520),(488,509)])]}
os.makedirs('raw',exist_ok=True)
def run(n,ops):
    r=f'raw/{n}.png'
    if not os.path.exists(r):os.rename(f'o/{n}.png',r)
    im=cv2.imread(r).astype(np.float32);h,w=im.shape[:2];M=np.zeros((h,w),np.uint8)
    for k,t,p in ops:
        p=np.int32(p)
        cv2.polylines(M,[p],False,255,t,cv2.LINE_AA) if k=='l' else cv2.fillPoly(M,[p],255)
    M=np.uint8(M>60)*255;n_,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(M,np.ones((25,25))))
    for i in range(1,n_):
        m=np.uint8((lab==i)&(M>0))*255;x,y,a,b=cv2.boundingRect(m);z=min(max(int(max(a,b)*2.0),256),576);x0=int(np.clip(x+a/2-z/2,0,w-z));y0=int(np.clip(y+b/2-z/2,0,h-z));C=np.uint8(im[y0:y0+z,x0:x0+z]);c=m[y0:y0+z,x0:x0+z]
        L=lama(cv2.resize(C,(512,512),interpolation=cv2.INTER_CUBIC if z<512 else cv2.INTER_AREA),cv2.resize(c,(512,512),interpolation=cv2.INTER_NEAREST));L=cv2.resize(L,(z,z),interpolation=cv2.INTER_AREA if z<512 else cv2.INTER_CUBIC)
        a_=np.clip(cv2.GaussianBlur(cv2.dilate(np.float32(c)/255,np.ones((3,3))),(0,0),1.),0,1)[...,None];im[y0:y0+z,x0:x0+z]=C*(1-a_)+L*a_
    cv2.imwrite(f'o/{n}.png',np.uint8(np.clip(im,0,255)));print('retouched',n)
if __name__=='__main__':
    for n in sys.argv[1:]:run(n,J[n])
