"""linear frame -> exposure, glow, film curve -> 8 bit"""
import sys,os,cv2,numpy as np
B='/tmp/claude-0/s/924393148190/scratchpad/';sys.path.insert(0,B+'v8')
from ex import proc
import OpenEXR
def read(p):
    with OpenEXR.File(p,separate_channels=True) as f:c=f.channels();return np.stack([c[k].pixels for k in 'RGB'],2).astype('f4'),0,0
P=proc('AgX - Medium High Contrast');cv2.setNumThreads(1)
def dev(p,e=1.0,sat=1.0):
    a,_,_=read(p);a=np.minimum(np.nan_to_num(a),40)*e;k=a.shape[1]/468
    l=a.max(2,keepdims=True);h=np.minimum(a*np.clip((l-1.1)/(l+1e-4),0,1),14);bl=0
    for s,w in((2,.10),(7,.06),(24,.045)):bl=bl+cv2.GaussianBlur(h,(0,0),s*k)*w
    a=(a+bl).astype('f4').copy(order='C');P.applyRGB(a);a=np.clip(a,0,1)
    if sat!=1:g=a.mean(2,keepdims=True);a=np.clip(g+(a-g)*sat,0,1)
    return a[:,:,::-1].astype('f4').copy()
if __name__=='__main__':
    e=float(os.environ.get('E','1.1'));I=[(dev(p,e)*255).astype('u1') for p in sys.argv[2:]];cv2.imwrite(sys.argv[1],np.hstack(I),[1,92])
