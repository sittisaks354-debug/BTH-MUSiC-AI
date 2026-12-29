"""face.py: tracked face plate. Eyes, brows and skin come from the key picture, mouth/blink/gaze are animated, so the face never drifts."""
import cv2,numpy as np
def k2f(kw,kh,w=480,h=832):
    """key picture -> clip frame (same crop as prep.py)"""
    s=max(w/kw,h/kh);return np.float32([[s,0,(w-kw*s)/2],[0,s,(h-kh*s)/2],[0,0,1]])
def track(F,quad,holes,grow=.35,verbose=0):
    """homography clip frame0 -> t for the head box (quad in clip coords); holes = boxes to ignore (eyes, mouth)"""
    q=np.float32(quad);c=q.mean(0);R=(q-c)*(1+grow)+c;h,w=F[0].shape[:2]
    M=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(M,np.int32(R),255)
    for x0,y0,x1,y1 in holes:cv2.rectangle(M,(int(x0)-3,int(y0)-3),(int(x1)+3,int(y1)+3),0,-1)
    g=[cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1.2) for f in F]
    out=[np.eye(3,dtype=np.float32)];cc=[1.];Hn=np.eye(3,dtype=np.float32);Hp=Hn.copy()
    for t in range(1,len(F)):
        Hg=Hn@np.linalg.inv(Hp)@Hn if t>2 else Hn          # constant velocity guess
        best=None
        for H0 in (Hg,Hn):
            C=cv2.perspectiveTransform(R[None],H0.astype(np.float32))[0];x0,y0=np.maximum(np.floor(C.min(0)).astype(int)-6,0);x1,y1=np.minimum(np.ceil(C.max(0)).astype(int)+6,[w,h])
            if x1-x0<16 or y1-y0<16:continue
            O=np.float32([[1,0,x0],[0,1,y0],[0,0,1]]);T=g[t][y0:y1,x0:x1];W0=(np.linalg.inv(H0)@O);W0/=W0[2,2]
            for mt in (cv2.MOTION_HOMOGRAPHY,cv2.MOTION_AFFINE):
                try:
                    W=W0.astype(np.float32) if mt==cv2.MOTION_HOMOGRAPHY else W0[:2].astype(np.float32)
                    r,W=cv2.findTransformECC(T,g[0],W,mt,(3,80,1e-5),M,5)
                    if mt!=cv2.MOTION_HOMOGRAPHY:W=np.vstack([W,[0,0,1]])
                    if best is None or r>best[0]+.004:best=(r,np.linalg.inv(W@np.linalg.inv(O)))
                    break
                except cv2.error:continue
            if best and best[0]>.93:break
        Hp=Hn.copy()
        if best:Hn=(best[1]/best[1][2,2]).astype(np.float32);cc.append(float(best[0]))
        else:cc.append(0.)
        out.append(Hn.copy())
    P=np.stack([cv2.perspectiveTransform(q[None],H)[0] for H in out])      # T,4,2
    n=len(F)
    if n>=9:
        from scipy.signal import savgol_filter
        P2=savgol_filter(P,9,2,axis=0,mode='interp');P2[0]=P[0]
    else:P2=P
    if verbose:print('track min cc',min(cc),'jitter',float(np.abs(P-P2).mean()))
    return P2,cc
def skin_fill(im,box,pad=4):
    """remove a feature: refill the box from its own border so light falloff on the cheek stays"""
    x0,y0,x1,y1=[int(v) for v in box];x0-=pad;y0-=pad;x1+=pad;y1+=pad;o=im.copy();h,w=y1-y0,x1-x0
    L=im[y0:y1,x0-3:x0].mean(1);R=im[y0:y1,x1:x1+3].mean(1);T=im[y0-3:y0,x0:x1].mean(0);B=im[y1:y1+3,x0:x1].mean(0)
    for a in (L,R):a[:]=cv2.GaussianBlur(a[:,None],(1,0),0,sigmaY=3)[:,0] if h>6 else a
    u=np.linspace(0,1,w)[None,:,None];v=np.linspace(0,1,h)[:,None,None]
    H=L[:,None]*(1-u)+R[:,None]*u;V=T[None]*(1-v)+B[None]*v
    wx=np.minimum(u,1-u);wy=np.minimum(v,1-v);k=(wy+1e-3)/(wx+wy+2e-3)
    f=H*k+V*(1-k);m=np.zeros(im.shape[:2],np.float32);m[y0+1:y1-1,x0+1:x1-1]=1;m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]
    p=o.astype(np.float32);p[y0:y1,x0:x1]=f+np.random.default_rng(1).normal(0,.8,f.shape);return o.astype(np.float32)*(1-m)+p*m
class Rig:
    def __init__(s,K,quad,eyes,mouth,scale=1.875,mstyle=None):
        """K key picture BGR; quad 4 corners TL TR BR BL; eyes list of boxes; mouth (cx,cy,width[,box]) all in K pixels"""
        s.k=scale;s.K=cv2.resize(K,None,fx=scale,fy=scale,interpolation=cv2.INTER_LANCZOS4).astype(np.float32) if K.shape[1]<1000 else K.astype(np.float32)
        s.q=np.float32(quad)*scale;s.eyes=[np.float32(e)*scale for e in eyes];m=np.float32(mouth)*scale;s.m=m
        mb=m[3:7] if len(m)>=7 else [m[0]-m[2]*.62,m[1]-m[2]*.3,m[0]+m[2]*.62,m[1]+m[2]*.3]
        s.clean=skin_fill(s.K,mb);s.nomouth=s.clean.copy()
        s.lid=[]
        for e in s.eyes:
            s.lid.append(skin_fill(s.clean,e+np.float32([0,0,0,2*scale/1.875]),pad=int(5*scale/1.875)))
        s.style=mstyle or {}
        x0,y0=np.floor(s.q.min(0)).astype(int)-12;x1,y1=np.ceil(s.q.max(0)).astype(int)+12;h,w=s.K.shape[:2];s.roi=(max(x0,0),max(y0,0),min(x1,w),min(y1,h))
        # direction of "right" and "down" on the face
        s.r=(s.q[1]-s.q[0]+s.q[2]-s.q[3]);s.r/=np.linalg.norm(s.r);s.d=(s.q[3]-s.q[0]+s.q[2]-s.q[1]);s.d/=np.linalg.norm(s.d)
        a=np.zeros((h,w),np.float32);c=s.q.mean(0);cv2.fillConvexPoly(a,np.int32((s.q-c)*.955+c),1.);s.a=cv2.GaussianBlur(a,(0,0),5)
        s.a*=a if False else 1
        # local light on the mouth: skin colour under it
        x,y=int(m[0]),int(m[1]);s.sk=s.clean[y-6:y+6,x-10:x+10].reshape(-1,3).mean(0)
    def mouth(s,im,o,w,c=0.,te=1.):
        """o open 0..1, w width factor, c corner lift (smile +, sad -), te teeth amount"""
        x,y,W0=s.m[:3];S=4;hw=W0*.5*w;hh=max(W0*.52*o,0);n=33;t=np.linspace(-1,1,n)
        lift=c*W0*.16*(t**2)                                    # corners up for smile
        up=-hh*.42*(1-np.abs(t)**2.6)-lift;dn=hh*.62*(1-np.abs(t)**2.2)-lift
        lw=W0*.055
        def pts(v):return np.stack([x+s.r[0]*t*hw+s.d[0]*v,y+s.r[1]*t*hw+s.d[1]*v],1)
        U,D=pts(up-lw*.5),pts(dn+lw*.5);poly=np.vstack([U,D[::-1]])
        X0,Y0=np.floor(poly.min(0)).astype(int)-8;X1,Y1=np.ceil(poly.max(0)).astype(int)+8;Hh,Ww=(Y1-Y0)*S,(X1-X0)*S
        def mk(p,close=True):
            a=np.zeros((Hh,Ww),np.uint8);cv2.fillPoly(a,[np.int32((p-[X0,Y0])*S)],255,cv2.LINE_AA)
            return cv2.resize(a,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        A=mk(poly);R=im[Y0:Y1,X0:X1].copy();L=np.clip(s.sk/np.float32([150,175,215]),.12,1.25)   # light and tint of the scene
        inside=np.float32([34,24,46])*L
        # bevel: dark rim above, light lip below
        sh=cv2.GaussianBlur(A,(0,0),2.2);R=R*(1-.30*sh[...,None]);hi=np.roll(sh,3,0)*(1-A);R=R+(hi*18)[...,None]*L
        I=np.repeat(inside[None],A.shape[0]*A.shape[1],0).reshape(A.shape+(3,)).astype(np.float32)
        if hh>W0*.06:
            # tongue
            tt=np.linspace(-.72,.72,21);vb=np.interp(tt,t,dn);tv=vb-hh*.42*(1-(tt/.74)**2)
            P=np.stack([x+s.r[0]*tt*hw+s.d[0]*tv,y+s.r[1]*tt*hw+s.d[1]*tv],1);Q=np.stack([x+s.r[0]*tt*hw+s.d[0]*vb,y+s.r[1]*tt*hw+s.d[1]*vb],1)
            a=mk(np.vstack([P,Q[::-1]]));a=cv2.GaussianBlur(a,(0,0),.8);I=I*(1-a[...,None])+np.float32([92,84,196])*L*a[...,None]
            if te>0:
                tt=np.linspace(-.80,.80,21);va=np.interp(tt,t,up);tv=va+min(hh*.30,W0*.13)*te
                P=np.stack([x+s.r[0]*tt*hw+s.d[0]*va,y+s.r[1]*tt*hw+s.d[1]*va],1);Q=np.stack([x+s.r[0]*tt*hw+s.d[0]*tv,y+s.r[1]*tt*hw+s.d[1]*tv],1)
                a=mk(np.vstack([P,Q[::-1]]));I=I*(1-a[...,None])+np.float32([222,234,240])*L*a[...,None]
            g=np.linspace(.72,1.05,A.shape[0])[:,None,None];I=I*g
        im[Y0:Y1,X0:X1]=R*(1-A[...,None])+I*A[...,None];return im
    def blink(s,im,b):
        if b<=.02:return im
        for e,l in zip(s.eyes,s.lid):
            x0,y0,x1,y1=e;p=5*s.k/1.875;X0,Y0,X1,Y1=int(x0-p),int(y0-p),int(x1+p)+1,int(y1+p)+1;h=Y1-Y0;w=X1-X0
            yy=np.arange(h)[:,None]+.0;xx=np.linspace(-1,1,w)[None];edge=h*(b*.80+.02)-(xx**2)*h*.05*b
            m=np.clip(edge-yy+.5,0,1).astype(np.float32);line=np.exp(-((yy-edge)/(1.15*s.k))**2)*(np.abs(xx)<.93)*min(1,b*2)
            if b>.9:m[:]=1
            R=im[Y0:Y1,X0:X1];f=l[Y0:Y1,X0:X1]*(.94+.06*np.clip((edge-yy)/h,0,1))[...,None]
            R=R*(1-m[...,None])+f*m[...,None];lc=np.float32([26,30,44])*np.clip(s.sk/200,.3,1.1)
            im[Y0:Y1,X0:X1]=R*(1-line[...,None])+lc*line[...,None]
        return im
    def plate(s,o=0,w=1,c=.6,b=0,te=1,own=False):
        """own=True keeps the mouth of the key picture"""
        im=(s.K if own else s.nomouth).copy()
        if not own:im=s.mouth(im,o,w,c,te)
        return s.blink(im,b)
    def put(s,fr,P,pl,light=True):
        """fr output frame float BGR; P 4 corners of the quad in the output frame"""
        x0,y0,x1,y1=s.roi;H=cv2.getPerspectiveTransform(s.q-np.float32([x0,y0]),np.float32(P));h,w=fr.shape[:2]
        c=cv2.perspectiveTransform(np.float32([[[0,0],[x1-x0,0],[x1-x0,y1-y0],[0,y1-y0]]]),H)[0]
        a0,b0=np.maximum(np.floor(c.min(0)).astype(int)-2,0);a1,b1=np.minimum(np.ceil(c.max(0)).astype(int)+2,[w,h])
        if a1-a0<4 or b1-b0<4:return fr
        T=np.float32([[1,0,-a0],[0,1,-b0],[0,0,1]])@H;sz=(int(a1-a0),int(b1-b0))
        L=cv2.warpPerspective(pl[y0:y1,x0:x1],T,sz,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);A=cv2.warpPerspective(s.a[y0:y1,x0:x1],T,sz)
        R=fr[b0:b1,a0:a1]
        if light:
            B=cv2.warpPerspective(s.K[y0:y1,x0:x1],T,sz,borderMode=cv2.BORDER_REPLICATE);sg=max((a1-a0)*.16,3)
            n=cv2.GaussianBlur(R*A[...,None],(0,0),sg)+2;d=cv2.GaussianBlur(B*A[...,None],(0,0),sg)+2;L=L*np.clip(n/d,.45,2.2)
        fr[b0:b1,a0:a1]=R*(1-A[...,None])+L*A[...,None];return fr
