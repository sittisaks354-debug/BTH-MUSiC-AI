"""autoann.py pic.png out.jpg [x0 y0 x1 y1] : finds pairs of flat block eyes (white block with a dark/brown iris) and proposes the annotation of the face plane; draws it with a grid for the check by eye"""
import sys,cv2,numpy as np
_T=None
def tpl():
    """the eye of the design as a pattern: white block with iris, pupil, lights, and the bar above it (from the finished close-up S03)"""
    global _T
    if _T is None:
        k=cv2.imread('/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/S03.png',0);_T=[]
        for x0,y0,x1,y1 in((163,327,249,406),(333,326,419,405)):w,h=x1-x0,y1-y0;_T.append((k[y0-int(h*.18):y1+int(h*.06),x0-int(w*.05):x1+int(w*.05)],w,h))
    return _T
def eyes(im):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);H,W=g.shape;C=[]
    for t,w0,h0 in tpl():
        h=11.
        while h<150:
            for a in(.5,.68,.86,1.05,1.25):
                w=h*a;tw,th=int(round(t.shape[1]*w/w0)),int(round(t.shape[0]*h/h0))
                if tw<8 or th<10 or tw>=W or th>=H:continue
                q=cv2.matchTemplate(g,cv2.resize(t,(tw,th),interpolation=cv2.INTER_AREA),cv2.TM_CCOEFF_NORMED)
                for _ in range(6):
                    _,v,_,(x,y)=cv2.minMaxLoc(q)
                    if v<.58:break
                    C.append((x+w*.05,y+h*.18,x+w*1.05,y+h*1.18,float(v)));q[max(0,y-th//3):y+th//3+1,max(0,x-tw//3):x+tw//3+1]=-1
            h*=1.13
    C.sort(key=lambda c:-c[4]);o=[]
    for c in C:
        if all(abs((c[0]+c[2])-(d[0]+d[2]))/2>.5*(d[2]-d[0]) or abs((c[1]+c[3])-(d[1]+d[3]))/2>.5*(d[3]-d[1]) for d in o):o.append(c)
    return o[:16]
def pairs(C):
    P=[]
    for i,p in enumerate(C):
        for q in C:
            if q[0]<=p[2]:continue
            w1,h1,w2,h2=p[2]-p[0],p[3]-p[1],q[2]-q[0],q[3]-q[1];g=q[0]-p[2];h=(h1+h2)/2
            if not(.6<h1/h2<1.65 and .4<w1/w2<2.5 and abs((p[1]+p[3])-(q[1]+q[3]))/2<.38*h and .25*min(w1,w2)<g<2.6*max(w1,w2)):continue
            P.append((p[4]+q[4]-abs(h1-h2)/h*.5-abs((p[1]+p[3])-(q[1]+q[3]))/2/h*.5,p[:4],q[:4]))
    P.sort(key=lambda x:-x[0]);o=[]
    for s,p,q in P:
        c=((p[0]+q[2])/2,(p[1]+q[3])/2)
        if all(np.hypot(c[0]-a,c[1]-b)>.8*(q[2]-p[0]) for a,b in[((m[0]+n[2])/2,(m[1]+n[3])/2) for _,m,n in o]):o.append((s,p,q))
    return o
def ann(p,q):
    """face plane from the eyes, proportions of the hero's head (N2/S03); a turned head keeps the slope of its eyes"""
    a=np.float32([(p[0]+p[2])/2,(p[1]+p[3])/2]);b=np.float32([(q[0]+q[2])/2,(q[1]+q[3])/2]);D=b-a;h=((p[3]-p[1])+(q[3]-q[1]))/2;d=np.float32([0,1]);wl,wr=p[2]-p[0],q[2]-q[0];L=a-D/np.linalg.norm(D)*wl*1.05;R=b+D/np.linalg.norm(D)*wr*1.05
    return dict(quad=[[int(v) for v in L-d*h*1.35],[int(v) for v in R-d*h*1.35],[int(v) for v in R+d*h*1.95],[int(v) for v in L+d*h*1.95]],eyes=[list(map(int,p)),list(map(int,q))])
if __name__=='__main__':
    im=cv2.imread(sys.argv[1]);b=[int(v) for v in sys.argv[3:7]] or [0,0,im.shape[1],im.shape[0]];P=pairs(eyes(im[b[1]:b[3],b[0]:b[2]]));P=[(s,[p[0]+b[0],p[1]+b[1],p[2]+b[0],p[3]+b[1]],[q[0]+b[0],q[1]+b[1],q[2]+b[0],q[3]+b[1]]) for s,p,q in P[:3]];T=[]
    for s,p,q in P:
        A=ann(p,q);print(round(s,2),A);Q=np.float32(A['quad']);x0,y0=np.maximum(Q.min(0)-12,0).astype(int);x1,y1=np.minimum(Q.max(0)+12,[im.shape[1],im.shape[0]]).astype(int);z=700/max(x1-x0,y1-y0);c=cv2.resize(im[y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
        for v in range((x0//10+1)*10,x1,10):cv2.line(c,(int((v-x0)*z),0),(int((v-x0)*z),6 if v%50 else 16),(0,255,255),1);v%50 or cv2.putText(c,str(v),(int((v-x0)*z)+2,28),0,.45,(0,255,255),1)
        for v in range((y0//10+1)*10,y1,10):cv2.line(c,(0,int((v-y0)*z)),(6 if v%50 else 16,int((v-y0)*z)),(0,255,255),1);v%50 or cv2.putText(c,str(v),(18,int((v-y0)*z)+4),0,.45,(0,255,255),1)
        for e in A['eyes']:cv2.rectangle(c,(int((e[0]-x0)*z),int((e[1]-y0)*z)),(int((e[2]-x0)*z),int((e[3]-y0)*z)),(0,255,0),1)
        cv2.polylines(c,[np.int32((Q-[x0,y0])*z)],True,(255,120,0),1);T.append(cv2.copyMakeBorder(c,0,max(0,700-c.shape[0]),0,8,cv2.BORDER_CONSTANT)[:700])
    if T:cv2.imwrite(sys.argv[2],np.hstack(T),[1,92])
    else:print('no eyes found')
