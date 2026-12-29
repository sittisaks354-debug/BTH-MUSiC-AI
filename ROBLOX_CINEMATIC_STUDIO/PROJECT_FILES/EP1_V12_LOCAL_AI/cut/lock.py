"""lock.py: keeps the whole clip in the colours of its key picture. dense motion from the moving frame back to the key picture,
then only the slow (blurred) colour difference is put back, and only where both pictures really show the same thing"""
import cv2,numpy as np
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/e1/'
def ref(clip):
    K=cv2.imread(f"{E}ku/{clip.split('_')[0]}.png").astype(np.float32);a=int(round(6*576/480*1.875));return cv2.resize(K[:,a:1080-a],(1080,1920),interpolation=cv2.INTER_CUBIC)
class Lock:
    def __init__(s,clip,k=1.,det=0.):
        s.KU=ref(clip);s.k=k;s.det=det;s.q=cv2.resize(s.KU,(270,480),interpolation=cv2.INTER_AREA);s.g=s.gray(s.q);s.D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);s.D.setFinestScale(0);s.last=None
    @staticmethod
    def gray(x):return cv2.cvtColor(np.uint8(np.clip(x,0,255)),cv2.COLOR_BGR2GRAY)
    @staticmethod
    def ncc(a,b,w=13):
        B=lambda x:cv2.blur(x,(w,w));a,b=np.float32(a),np.float32(b);ma,mb=B(a),B(b);va,vb=B(a*a)-ma*ma,B(b*b)-mb*mb;c=B(a*b)-ma*mb;flat=np.exp(-(np.maximum(va,vb)/30.));return np.maximum(c/np.sqrt(np.maximum(va*vb,1e-3)),0)*(1-flat)+.8*flat
    def __call__(s,fr):
        h,w=fr.shape[:2];q=cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA);g=s.gray(q);f=s.D.calc(g,s.g,s.last.copy() if s.last is not None else None);s.last=f;fs=cv2.GaussianBlur(f,(0,0),1.2);yy,xx=np.mgrid[0:480,0:270].astype(np.float32);mx,my=xx+fs[...,0],yy+fs[...,1];W=cv2.remap(s.q,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        c=np.clip((s.ncc(g,s.gray(W))-.45)/.35,0,1);d=np.abs(cv2.GaussianBlur(q,(0,0),3)-cv2.GaussianBlur(W,(0,0),3)).max(2);c=c*np.exp(-(d/70.)**2);ins=((mx>-3)&(my>-3)&(mx<272)&(my<482)).astype(np.float32);c=cv2.GaussianBlur(cv2.erode(c*ins,np.ones((3,3))),(0,0),1.5)
        o=fr
        if s.k:
            sg=6.;n=cv2.GaussianBlur((W-q)*c[...,None],(0,0),sg);m=cv2.GaussianBlur(c,(0,0),sg)[...,None];n2=cv2.GaussianBlur((W-q)*c[...,None],(0,0),sg*4);m2=cv2.GaussianBlur(c,(0,0),sg*4)[...,None];t=np.clip(m/.5,0,1);L=(n/(m+.05))*t+(n2/(m2+.08))*(1-t);o=o+cv2.resize(L,(w,h),interpolation=cv2.INTER_CUBIC)*s.k
        s.c=c
        if s.det:
            X=cv2.resize(mx,(w,h),interpolation=cv2.INTER_LINEAR)*4+1.5;Y=cv2.resize(my,(w,h),interpolation=cv2.INTER_LINEAR)*4+1.5;H=cv2.remap(s.KU,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);C=cv2.resize(np.clip((c-.5)/.4,0,1),(w,h))[...,None]*s.det;o=o+((H-cv2.GaussianBlur(H,(0,0),4))-(o-cv2.GaussianBlur(o,(0,0),4)))*C
        return o
if __name__=='__main__':
    import sys,time,os
    c=sys.argv[1];ks=[int(x) for x in sys.argv[2].split(',')];fs=sorted(os.listdir(f'{E}fin/{c}'));A=Lock(c,1.,0.);B=Lock(c,1.,.8);R=[];z=lambda x:cv2.resize(np.uint8(np.clip(x,0,255)),(432,768),interpolation=cv2.INTER_AREA)
    for k in ks:
        f=cv2.imread(f'{E}fin/{c}/{fs[k]}').astype(np.float32);t=time.time();a=A(f);t1=time.time();b=B(f);print(k,fs[k],'colour',round(t1-t,2),'s, with detail',round(time.time()-t1,2),'conf',round(float(A.c.mean()),2));R.append(np.vstack([z(f),z(a),z(b)]))
    cv2.imwrite(f'{E}g.jpg',np.hstack(R),[1,90]);cv2.imwrite(f'{E}g2.jpg',np.hstack([np.uint8(np.clip(x,0,255))[560:1160,250:850] for x in (f,a,b)]),[1,92])
