"""plane.py: follows a flat surface (front of a block head, sign, phone, label) through a clip.
many small patches on its real borders and features vote; every patch only votes in the direction where it has structure,
templates come from the first frame (no drift) and from the previous frame (survives changes of light and pose)"""
import cv2,numpy as np
def _apply(H,p):q=np.c_[p,np.ones(len(p))]@H.T;return q[:,:2]/q[:,2:]
def track(F,quad,feats=(),top=.45,U=2,pad=.30,step=7,ps=6,sr=5,stiff=.6,free=False,outline=1.,feat=.6,smooth=5,grid=False):
    """F list of BGR frames; quad TL TR BR BL in frame 0. feats boxes with features on the plane.
    top: part of the left and right border that is hidden by hair (0 = whole border visible). returns (N,4,2), quality (N,)"""
    q=np.float64(quad);c=q.mean(0);sz=max(np.linalg.norm(q[1]-q[0]),np.linalg.norm(q[3]-q[0]));m=int(sz*pad)+ps+sr+3
    o=np.floor(q.min(0)).astype(int)-m;e=np.ceil(q.max(0)).astype(int)+m;o0=o.astype(np.float64);CW,CH=(e-o)*U
    G=lambda f:np.float32(f)
    T0=np.float64([[1/U,0,o0[0]],[0,1/U,o0[1]],[0,0,1]])   # canonical px -> frame-0 px
    def rect(f,H):return cv2.warpPerspective(f,H@T0,(int(CW),int(CH)),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    P=[];Wt=[]
    TL,TR,BR,BL=q
    for a,b,u0,u1 in ((TL,BL,top,.985),(TR,BR,top,.985),(BL,BR,.03,.97))+(((TL,TR,.03,.97),) if top<=.05 else ()):
        n=max(int(np.linalg.norm(b-a)*(u1-u0)/step*1.6),4)
        for t in np.linspace(u0,u1,n):P.append(a+(b-a)*t);Wt.append(outline)
    for x0,y0,x1,y1 in feats:
        nx=max(int((x1-x0)/step*1.5),2)+1;ny=max(int((y1-y0)/step*1.5),1)+1
        for x in np.linspace(x0,x1,nx):
            for y in np.linspace(y0,y1,ny):P.append(np.float64([x,y]));Wt.append(feat)
    if grid:
        for u in np.linspace(.07,.93,7):
            for v in np.linspace(.07,.93,7):P.append((TL*(1-u)+TR*u)*(1-v)+(BL*(1-u)+BR*u)*v);Wt.append(feat)
    P=np.float64(P);Wt=np.float64(Wt);C=((P-o0)*U);h=ps*U;s=sr*U;ok=(C[:,0]>h+s+1)&(C[:,1]>h+s+1)&(C[:,0]<CW-h-s-2)&(C[:,1]<CH-h-s-2)
    # patches must lie inside the picture
    fh,fw=F[0].shape[:2];ok&=(P[:,0]>2)&(P[:,1]>2)&(P[:,0]<fw-3)&(P[:,1]<fh-3);P,Wt,C=P[ok],Wt[ok],C[ok];Ci=np.round(C).astype(int);C0=Ci/U+o0
    def tpl(R):return [R[y-h:y+h+1,x-h:x+h+1] for x,y in Ci]
    def tens(R):
        g=cv2.GaussianBlur(R,(0,0),U*.7);gx,gy=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3);O=[]
        for x,y in Ci:
            a,b=gx[y-h:y+h+1,x-h:x+h+1].ravel(),gy[y-h:y+h+1,x-h:x+h+1].ravel();O.append([[a@a,a@b],[a@b,b@b]])
        O=np.float64(O)/((2*h+1)**2*3);l=np.linalg.eigvalsh(O)[:,1];return O/np.maximum(l,1e-6)[:,None,None],l
    R0=rect(F[0],np.eye(3));A0,L0=tens(R0);t0=tpl(R0);k0=np.clip((L0-6)/40,0,1);cs=c;n=sz/2
    X=(C0-cs)/n;x,y=X[:,0],X[:,1];Z=np.zeros_like(x);I=np.ones_like(x)
    # increments: affine 6 + perspective 2, all in units of px at the border
    J=np.stack([np.stack([I,Z,x,y,Z,Z,x*x,x*y],1),np.stack([Z,I,Z,Z,x,y,x*y,y*y],1)],1)
    K=np.float64([[1,0,-cs[0]],[0,1,-cs[1]],[0,0,1]]);Ki=np.linalg.inv(K)
    def Hm(p):return Ki@np.float64([[1+p[2]/n,p[3]/n,p[0]],[p[4]/n,1+p[5]/n,p[1]],[-p[6]/n/n,-p[7]/n/n,1]])@K
    # a solid block head turns and nods but does not shear: shape priors on the total change, speed priors on the change per frame
    g=float((Wt*k0).sum());E=np.zeros((8,8));E[2,2]=.004;E[5,5]=.05;E[6,6]=E[7,7]=stiff*3.;r=np.zeros(8);r[3],r[4]=1,-1;E+=.004*np.outer(r,r);r=np.zeros(8);r[3],r[4]=1,1;E+=stiff*np.outer(r,r);E*=g*(.004 if free else 1.)
    N=np.diag(np.float64([.002,.002,.03,.05,.05,.05,.5,.5]))*g
    th=np.zeros(8);Q=[_apply(Hm(th),q)];cc=[1.];tp,Ap=t0,A0;D=[th.copy()];ii=[i for i in range(len(Ci)) if k0[i]>0]
    for f in F[1:]:
        t1=th+(D[-1]-D[-2])*(.9 if free else np.float64([.5,.5,0,0,0,0,0,0])) if len(D)>1 else th.copy();th=t1.copy();t1=t1 if free else D[-1].copy()
        for it in range(5):
            R=rect(f,Hm(th));M=np.zeros((8,8));b=np.zeros(8);sc=[];S=s if it<2 else max(s//2,U)
            for src,(tt,AA,w0) in enumerate(((t0,A0,1.),(tp,Ap,.45))):
                for i in ii:
                    px,py=Ci[i];r=cv2.matchTemplate(R[py-h-S:py+h+S+1,px-h-S:px+h+S+1],tt[i],cv2.TM_CCOEFF_NORMED);_,v,_,(mx,my)=cv2.minMaxLoc(r)
                    if src==0:sc.append(v)
                    if v<.55:continue
                    dx,dy=float(mx),float(my)
                    if 0<mx<r.shape[1]-1:a,b0,c0=r[my,mx-1],r[my,mx],r[my,mx+1];dx+=.5*(a-c0)/(a-2*b0+c0-1e-9)
                    if 0<my<r.shape[0]-1:a,b0,c0=r[my-1,mx],r[my,mx],r[my+1,mx];dy+=.5*(a-c0)/(a-2*b0+c0-1e-9)
                    e=np.float64([dx-S,dy-S])/U;w=w0*Wt[i]*k0[i]*np.clip((v-.55)/.35,0,1)**1.5;En=float(np.sqrt(max(e@AA[i]@e,0)));w*=1/(1+(En/(2.2 if it<2 else 1.0))**2);Ji=J[i];M+=w*Ji.T@AA[i]@Ji;b+=w*Ji.T@AA[i]@e
            p=np.linalg.solve(M+E+N+np.eye(8)*1e-6,b-E@th-N@(th-t1));th=th+p
            if np.abs(p).max()<.04:break
        Rn=rect(f,Hm(th));tp=tpl(Rn);Ap,_=tens(Rn);D.append(th.copy());cc.append(float(np.mean(sc)))
    D=np.float64(D)
    if smooth and len(D)>smooth:
        from scipy.signal import savgol_filter as sg;D=sg(D,smooth,2,axis=0,mode='interp')
    return np.float32([_apply(Hm(t),q) for t in D]),np.float32(cc)
