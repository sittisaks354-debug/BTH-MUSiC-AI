"""rig.py: put the cast's drawn face on a moving block head.
key picture K -> clean skin plate (LaMa) -> tracked with the head -> lit like the shot -> drawn face with expression on top, behind the fringe"""
import cv2,numpy as np,os,sys
sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx')
from face import track,k2f
import decal
_L=None
def lama(im,mask):
    """im BGR uint8 512x512, mask uint8"""
    global _L
    import onnxruntime as ort
    if _L is None:
        o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('TH','2'));_L=ort.InferenceSession('/opt/models/lama/lama_fp32.onnx',o,providers=['CPUExecutionProvider'])
    n=[i.name for i in _L.get_inputs()];x=np.float32(im[...,::-1]).transpose(2,0,1)[None]/255;m=np.float32(mask>127)[None,None]
    y=_L.run(None,{n[0]:x,n[1]:m})[0][0].transpose(1,2,0)[...,::-1];return np.clip(y,0,255)
PL=np.float32([[0,0],[1,0],[1,1],[0,1]])
def plane(bl,br,tl,tr,asp=1.):
    """full front plane from visible corners: tl/tr are points somewhere on the left/right edge; asp = plane height / width"""
    bl,br,tl,tr=[np.float32(p) for p in (bl,br,tl,tr)];w=np.linalg.norm(br-bl);l=(tl-bl)/np.linalg.norm(tl-bl);r=(tr-br)/np.linalg.norm(tr-br)
    return np.float32([bl+l*w*asp,br+r*w*asp,br,bl])
class Face:
    def __init__(s,K,quad,who,feat,occ=None,hair=.70,up=1.875,cache=None,skin=None,flip=0):
        """K key picture BGR 576x1024; quad TL TR BR BL of the full face plane; feat = boxes [(x0,y0,x1,y1)] of the old features to wipe; occ = list of polygons in front of the face"""
        s.who=who;s.q=np.float32(quad);h,w=K.shape[:2];c=s.q.mean(0);R=max(np.ptp(s.q[:,0]),np.ptp(s.q[:,1]))*.80+12
        x0,y0=np.maximum(np.floor(c-R).astype(int),0);x1,y1=np.minimum(np.ceil(c+R).astype(int),[w,h]);s.roi=(x0,y0,x1,y1);A=K[y0:y1,x0:x1];M=np.zeros(A.shape[:2],np.uint8)
        for b in feat:
            if len(b)==4 and not hasattr(b[0],'__len__'):cv2.rectangle(M,(int(b[0]-x0),int(b[1]-y0)),(int(b[2]-x0),int(b[3]-y0)),255,-1)
            else:cv2.fillPoly(M,[np.int32(np.float32(b)-[x0,y0])],255)
        if cache and os.path.exists(cache):C=cv2.imread(cache)
        else:
            C=lama(cv2.resize(A,(512,512),interpolation=cv2.INTER_CUBIC),cv2.resize(M,(512,512),interpolation=cv2.INTER_NEAREST));C=cv2.resize(C,(A.shape[1],A.shape[0]),interpolation=cv2.INTER_AREA if A.shape[0]<512 else cv2.INTER_CUBIC)
            m=cv2.GaussianBlur(np.float32(M)/255,(0,0),1.2)[...,None];m=np.clip(m*2,0,1);C=np.uint8(np.clip(A*(1-m)+C*m,0,255))
            if cache:cv2.imwrite(cache,C)
        s.C0=C;s.A0=A;q=s.q-[x0,y0];hh,ww=A.shape[:2]
        # skin light and hair mask on the clean plate
        Lb=np.float32(C);lum=Lb.mean(2);pm=np.zeros((hh,ww),np.uint8);cv2.fillConvexPoly(pm,np.int32(q*.97+q.mean(0)*.03),255)
        H=cv2.getPerspectiveTransform(PL,np.float32(q));Hi=np.linalg.inv(H);yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32);d=Hi[2,0]*xx+Hi[2,1]*yy+Hi[2,2];v=(Hi[1,0]*xx+Hi[1,1]*yy+Hi[1,2])/d
        base=np.float32((pm>0)&(v>.62));sg=max(ww*.07,3);sk=base.copy()
        for it in range(3):
            nb=cv2.GaussianBlur(lum*sk,(0,0),sg)/(cv2.GaussianBlur(sk,(0,0),sg)+1e-4);far=cv2.GaussianBlur(sk,(0,0),sg)<.02;nb[far]=(lum*sk).sum()/max(sk.sum(),1);r=lum/np.maximum(nb,4);sk=np.float32((pm>0)&(r>hair)&(r<1.6))
        hm=np.float32((r<hair)&(v<.66)&(v>-.2)&(pm>0))
        hm=cv2.morphologyEx(hm,cv2.MORPH_CLOSE,np.ones((3,3)));hm=cv2.morphologyEx(hm,cv2.MORPH_OPEN,np.ones((2,2)))
        n,lab,st,_=cv2.connectedComponentsWithStats(np.uint8(hm));keep=np.zeros_like(hm)
        for i in range(1,n):
            vv=v[lab==i]
            if st[i,4]>18 and vv.min()<.22:keep[lab==i]=1
        if occ:
            o=np.zeros((hh,ww),np.uint8)
            for p in occ:cv2.fillPoly(o,[np.int32(np.float32(p)-[x0,y0])],255)
            keep=np.maximum(keep,np.float32(o)/255);s.occ=np.float32(o)/255
        else:s.occ=np.zeros((hh,ww),np.float32)
        s.hm=cv2.GaussianBlur(keep,(0,0),.8);sk=np.float32((pm>0)&(keep<.5));sg=max(ww*.05,3);den=cv2.GaussianBlur(sk,(0,0),sg)[...,None]+1e-3
        s.sk=cv2.GaussianBlur(Lb*sk[...,None],(0,0),sg)/den;alb=decal.rgb(skin or decal.SK.get(who,0xe0b08e));s.L=np.clip(s.sk/alb,.03,1.6);g=s.L.mean(2,keepdims=True);s.L=s.L*.72+g*.28
        a=np.zeros((hh,ww),np.float32);c2=q.mean(0);cv2.fillConvexPoly(a,np.int32(((q-c2)*.955+c2)*16),1.,cv2.LINE_AA,4);a=cv2.GaussianBlur(a,(0,0),max(1.2,ww*.008));s.a=a*(1-cv2.GaussianBlur(s.occ,(0,0),1.))
        s.qr=np.float32(q);s.up=up
        S=lambda im:cv2.resize(np.float32(im),None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC)
        s.Cu=S(C);s.Ku=S(A);s.Lu=S(s.L);s.hu=np.clip(S(s.hm),0,1);s.au=np.clip(S(s.a),0,1);s.qu=s.qr*up
    def put(s,fr,P,e,light=True,strength=1.):
        """fr float BGR output frame (changed in place); P plane corners in the frame; e expression"""
        P=np.float32(P);h,w=fr.shape[:2];H=cv2.getPerspectiveTransform(s.qu,P);rh,rw=s.au.shape
        c=P;m=np.ptp(P,axis=0)*.06+3;a0,b0=np.maximum(np.floor(c.min(0)-m).astype(int),0);a1,b1=np.minimum(np.ceil(c.max(0)+m).astype(int),[w,h])
        if a1-a0<6 or b1-b0<6:return fr
        T=np.float32([[1,0,-a0],[0,1,-b0],[0,0,1]]);sz=(int(a1-a0),int(b1-b0));W=lambda im,f=cv2.INTER_LINEAR,b=cv2.BORDER_REPLICATE:cv2.warpPerspective(im,T@H,sz,flags=f,borderMode=b)
        R=fr[b0:b1,a0:a1];A=W(s.au,b=cv2.BORDER_CONSTANT)*strength;C=W(s.Cu,cv2.INTER_CUBIC);Lt=W(s.Lu);hm=W(s.hu)
        if light:
            B=W(s.Ku);sg=max(sz[0]*.13,3);k=max(1,sz[0]//160);D=lambda x:cv2.resize(x,(sz[0]//k,sz[1]//k),interpolation=cv2.INTER_AREA)
            n=cv2.GaussianBlur(D(R*A[...,None]),(0,0),sg/k)+1.5;d=cv2.GaussianBlur(D(B*A[...,None]),(0,0),sg/k)+1.5;q=cv2.resize(np.clip(n/d,.4,2.4),sz,interpolation=cv2.INTER_LINEAR);C=C*q;Lt=Lt*q
        pw=max(np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[2]-P[3]));N=int(np.clip(pw*1.15,120,896));tc,ta,ts=decal.draw(s.who,e,N)
        Hd=T@cv2.getPerspectiveTransform(PL*N,P);wd=lambda im:cv2.warpPerspective(im,Hd,sz,flags=cv2.INTER_LINEAR);dc,da,ds=wd(tc),wd(ta),wd(ts);f=(1-hm);da=da*f;ds=ds*f
        o=C*(1-.45*ds[...,None])*(1-da[...,None])+dc*f[...,None]*np.clip(Lt,.05,1.35)
        fr[b0:b1,a0:a1]=R*(1-A[...,None])+o*A[...,None];return fr
