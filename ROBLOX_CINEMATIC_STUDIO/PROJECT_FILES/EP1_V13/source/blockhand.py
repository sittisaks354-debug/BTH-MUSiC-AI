"""blockhand.py : one clean solid block hand (rounded cube, no fingers) drawn as a small 3D object in the light of the picture. for hands where the picture model made fingers or a torn edge
hand(im, ctr, half=(hx,hy,hz) px, rot=(rx,ry,rz) deg, lit, shade, light, ...) -> picture"""
import cv2,numpy as np
def _R(rx,ry,rz):
    a,b,c=np.radians([rx,ry,rz]);X=np.float32([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Y=np.float32([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);Z=np.float32([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]);return (Z@Y@X).astype(np.float32)
def hand(im,ctr,half,rot,lit,shade,light=(-.5,-.75,.55),rad=.30,shadow=.35,sdir=(5,9),rim=None,seed=3,ss=4,cut=None,taper=0.):
    """rot: rz turns the block in the picture plane (clockwise), rx/ry tip it so that top and side are seen; light: direction to the light (x right, y down, z to the viewer); cut: mask of the parts in front of the hand"""
    H,W=im.shape[:2];R=_R(*rot);r=rad*min(half);h=np.float32(half)-r;S=int(np.ceil(np.linalg.norm(half)*1.15))+3;n=2*S*ss;x=(np.arange(n)+.5)/ss-S;X,Y=np.meshgrid(x,x);P=np.stack([X,Y,np.full_like(X,S*1.6)],-1).astype(np.float32)
    def sdf(p):
        q=p@R;t=1-taper*np.clip(q[...,:1]/half[0],-1,1) if taper else 1.;q=np.concatenate([q[...,:1],q[...,1:]/t],-1);d=np.abs(q)-h;return np.linalg.norm(np.maximum(d,0),axis=-1)+np.minimum(d.max(-1),0)-r
    d=np.zeros(P.shape[:2],np.float32)+1e3
    for _ in range(46):d=sdf(P);P[...,2]-=np.clip(d,-4,S)*.95;
    hit=(d<.35)&(P[...,2]>-S*1.6);e=.6;N=np.stack([sdf(P+np.float32([e,0,0]))-sdf(P-np.float32([e,0,0])),sdf(P+np.float32([0,e,0]))-sdf(P-np.float32([0,e,0])),sdf(P+np.float32([0,0,e]))-sdf(P-np.float32([0,0,e]))],-1);N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-5)
    l=np.float32(light);l/=np.linalg.norm(l);k=np.clip((N@l+.28)/1.28,0,1)**1.15;sky=np.clip(.5-.5*N[...,1],0,1);k=np.clip(.80*k+.20*sky,0,1)[...,None];C=np.float32(shade)*(1-k)+np.float32(lit)*k
    hv=l+np.float32([0,0,1]);hv/=np.linalg.norm(hv);sp=np.clip(N@hv,0,1)**26;C=C+sp[...,None]*np.float32([26,28,30]);fr=(1-np.clip(N[...,2],0,1))**2.6;C=C*(1-.10*fr[...,None])
    if rim is not None:C=C+(fr*np.clip(N@np.float32(rim[0]),0,1))[...,None]*np.float32(rim[1])
    g=np.random.default_rng(seed);t=cv2.resize(g.normal(0,1,(n//6,n//6)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)+cv2.resize(g.normal(0,1,(n//22,n//22)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*1.4;C=C*(1+.010*t[...,None])
    a=cv2.resize(hit.astype(np.float32),(2*S,2*S),interpolation=cv2.INTER_AREA);c=cv2.resize(C*hit[...,None],(2*S,2*S),interpolation=cv2.INTER_AREA)/np.maximum(a,1e-3)[...,None]
    M=np.float32([[1,0,ctr[0]-S],[0,1,ctr[1]-S]]);A=cv2.warpAffine(a,M,(W,H));Q=cv2.warpAffine(c,M,(W,H),borderMode=cv2.BORDER_REPLICATE);A=cv2.GaussianBlur(A,(0,0),.45);A=A*(1-cut) if cut is not None else A
    o=im.astype(np.float32)
    if shadow:B=cv2.GaussianBlur(np.roll(A,(sdir[1],sdir[0]),(0,1)),(0,0),max(half)*.16);o=o*(1-(B*shadow)[...,None]*np.float32([1.,.94,.88]))
    return np.clip(o*(1-A[...,None])+Q*A[...,None],0,255),A
