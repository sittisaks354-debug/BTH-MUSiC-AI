"""still.py: parts of a shot that do not act (walls, sky, far city) come straight from the sharp key picture, moved by the camera of the clip.
no melting walls, no objects that pop in, and real 1080 detail where nothing moves"""
import cv2,numpy as np,os
CP='/tmp/claude-0/s/924393148190/scratchpad/ep60/e1/';W,H=1080,1920
def k2c(p):p=np.float32(p);s=480/576;return np.stack([p[...,0]*s-6,p[...,1]*s-10.667],-1)
class Still:
    def __init__(s,clip,ku,poly,soft=26,F=None,kind='sim',cut=(),ride=None):
        """poly: list of polygons (key picture pixels) that become still; cut: polygons that stay alive inside them
        ride: dict(ann=, inner=[...], outer=[...], key=(L0,L1)): an actor in front of the still wall. the inner outline moves with the tracked face
        and always stays alive; between inner and outer only what is brighter than the wall (hair) stays"""
        import fin
        s.ride=ride;s.T=s.q=None
        f=f'{CP}trk/{clip}_cam_{kind}.npy';m=np.zeros((H,W),np.uint8)
        for p in poly:cv2.fillPoly(m,[np.int32(np.float32(p)*1.875)],255)
        for p in cut:cv2.fillPoly(m,[np.int32(np.float32(p)*1.875)],0)
        s.m=cv2.GaussianBlur(np.float32(m)/255,(0,0),soft)*1.;s.m=np.clip((s.m-.12)/.76,0,1);s.ku=ku.astype(np.float32)
        if os.path.exists(f):s.M=np.load(f);return
        F=F if F is not None else fin.load(clip);G=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in F];h,w=G[0].shape;mc=np.zeros((h,w),np.uint8)
        for p in poly:cv2.fillPoly(mc,[np.int32(k2c(p))],255)
        for p in cut:cv2.fillPoly(mc,[np.int32(k2c(p))],0)
        mc=cv2.erode(mc,np.ones((9,9)));p0=cv2.goodFeaturesToTrack(G[0],500,.006,7,mask=mc);M=[np.float32([[1,0,0],[0,1,0]])];p=p0.copy();ok=np.ones(len(p0),bool);lk=dict(winSize=(21,21),maxLevel=3,criteria=(3,30,.01))
        for i in range(1,len(G)):
            n,st,_=cv2.calcOpticalFlowPyrLK(G[i-1],G[i],p,None,**lk);b,s2,_=cv2.calcOpticalFlowPyrLK(G[i],G[i-1],n,None,**lk);g=(st[:,0]>0)&(s2[:,0]>0)&(np.abs(b-p).max((1,2))<.7);ok&=g;p=n
            # refine against the first frame so nothing drifts
            A,inl=(cv2.estimateAffinePartial2D if kind=='sim' else cv2.estimateAffine2D)(p0[ok],p[ok],method=cv2.RANSAC,ransacReprojThreshold=1.2);A=np.float32(A if A is not None else M[-1]);q=cv2.transform(p0,A);r,st,_=cv2.calcOpticalFlowPyrLK(G[0],G[i],p0,q.copy(),flags=cv2.OPTFLOW_USE_INITIAL_FLOW,**lk);d=np.linalg.norm((r-q)[:,0],axis=1);g=(st[:,0]>0)&(d<3)
            if g.sum()>12:
                B,_=(cv2.estimateAffinePartial2D if kind=='sim' else cv2.estimateAffine2D)(p0[g],r[g],method=cv2.RANSAC,ransacReprojThreshold=.8)
                if B is not None:A=np.float32(B);p=np.where((g&(d<3))[:,None,None],r,cv2.transform(p0,A));ok=np.ones(len(p0),bool)
            M.append(A)
        M=np.stack(M)
        from scipy.signal import savgol_filter
        n=min(len(M)//2*2-1,9);M=savgol_filter(M,n,2,axis=0) if n>3 else M;s.M=np.float32(M);np.save(f,s.M);print('camera',clip,'end',np.round(s.M[-1],3).tolist(),flush=True)
    def put(s,fr,p,k=1.):
        i=int(np.floor(p));j=min(i+1,len(s.M)-1);A=s.M[i]*(1-(p-i))+s.M[j]*(p-i);c=np.float32([[1080/468,0,0],[0,1920/832,0],[0,0,1]]);B=np.float32([[480/1080,0,-6],[0,480/1080,-10.6667],[0,0,1]]);T=(c@np.vstack([A,[0,0,1]])@B)[:2]
        g=cv2.warpAffine(s.ku,T,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(s.m,T,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*k
        if s.ride and s.T is not None:
            j=min(i+1,len(s.T)-1);q=s.T[i]*(1-(p-i))+s.T[j]*(p-i);q=np.float32(np.stack([q[...,0]*1080/468,q[...,1]*1920/832],-1));Hm=cv2.getPerspectiveTransform(np.float32(s.q),q)
            def shape(P,sf):
                z=np.zeros((H//2,W//2),np.uint8);cv2.fillPoly(z,[np.int32(cv2.perspectiveTransform(np.float32(P)[None],Hm)[0]/2)],255);return cv2.resize(cv2.GaussianBlur(z,(0,0),sf/2),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
            a=shape(s.ride['inner'],s.ride.get('si',5));b=shape(s.ride['outer'],s.ride.get('so',7));l=cv2.GaussianBlur(fr,(0,0),1.3)@np.float32([.114,.587,.299]);L0,L1=s.ride.get('key',(95,135));v=np.clip((l-L0)/(L1-L0),0,1);v=v*v*(3-2*v);m=m*(1-np.maximum(a,b*v))
        m=m[...,None];return fr*(1-m)+g*m
