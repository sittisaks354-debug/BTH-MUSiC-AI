"""light.py: magic that belongs to the story, drawn at full 1080 and true 30 fps
Ribbons: thin light bands that circle a person (they fade out where they would pass behind him); Streaks: city lights that shoot past a rider; Sparks: glowing motes pulled towards a point"""
import cv2,numpy as np
W,H=1080,1920
GOLD=np.float32([90,190,255]);VIO=np.float32([255,110,190]);CYA=np.float32([255,225,120]);PNK=np.float32([200,120,255])
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
class Ribbons:
    """R: list of dict(cx,cy,rx,ry,tilt deg,w turns/s,p phase 0..1,len turns,th px,col,dy drift px/s)"""
    def __init__(s,R,t0=0.,t1=99.,seed=3,mote=26,k=1.):
        s.R=R;s.t0,s.t1,s.k=t0,t1,k;r=np.random.default_rng(seed);s.m=[(r.uniform(0,1),r.uniform(-1,1),r.uniform(-1,1),r.uniform(.3,.9),r.uniform(1.2,3.6),int(r.integers(0,max(len(R),1)))) for _ in range(mote)]
    def pt(s,q,a,t):
        c,d=np.cos(a*2*np.pi),np.sin(a*2*np.pi);x,y=q['rx']*c,q['ry']*d;f=np.deg2rad(q.get('tilt',0));return np.stack([q['cx']+x*np.cos(f)-y*np.sin(f),q['cy']+x*np.sin(f)+y*np.cos(f)+q.get('dy',0)*t+q.get('wob',14)*np.sin(a*9+t*2.2)],-1),d
    def __call__(s,fr,t,k,u):
        if t<s.t0 or t>s.t1:return fr
        e=float(ss(0,.18,t-s.t0)*ss(0,.18,s.t1-t))*s.k;A=np.zeros((H//2,W//2,3),np.float32);C=np.zeros((H//2,W//2),np.float32)
        for q in s.R:
            h=q['w']*t+q.get('p',0);n=46;a=h-np.linspace(0,1,n)*q.get('len',.42);P,z=s.pt(q,a,t);v=np.linspace(1,0,n)**1.15*ss(-.25,.35,z);col=q.get('col',GOLD)
            for i in range(n-1):
                b=float(v[i]*e)
                if b<.02:continue
                p0,p1=[(int(x*4),int(y*4)) for x,y in(P[i],P[i+1])];th=max(int(round(q.get('th',7)*.5*(.35+.65*v[i]))),1);cv2.line(A,p0,p1,[float(c*b) for c in col],th,cv2.LINE_AA,3);cv2.line(C,p0,p1,b,max(th//2,1),cv2.LINE_AA,3)
        for a0,dx,dy,lf,sz,i in s.m:
            if not s.R:break
            q=s.R[i%len(s.R)];g=(t/lf+a0)%1.;tb=t-g*lf;P,z=s.pt(q,np.float32([q['w']*tb+q.get('p',0)]),tb);b=float(ss(-.2,.3,z[0])*(1-g)**1.3*e);x,y=P[0]
            if b>.03:cv2.circle(A,(int((x+dx*90*g)*4),int((y+dy*50*g+120*g*g)*4)),int(sz*4),[float(c*b) for c in q.get('col',GOLD)],-1,cv2.LINE_AA,3);cv2.circle(C,(int((x+dx*90*g)*4),int((y+dy*50*g+120*g*g)*4)),int(sz*2.2),b,-1,cv2.LINE_AA,3)
        A=cv2.GaussianBlur(A,(0,0),.7);q=cv2.resize(A,(W//8,H//8),interpolation=cv2.INTER_AREA);G=cv2.GaussianBlur(q,(0,0),2.2)*1.3+cv2.GaussianBlur(q,(0,0),7)*1.9;L=cv2.resize(A,(W,H),interpolation=cv2.INTER_LINEAR)+cv2.resize(G,(W,H),interpolation=cv2.INTER_LINEAR);c=cv2.resize(cv2.GaussianBlur(C,(0,0),.6),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*235
        L=np.minimum(L+c,330);return fr+L*(1-np.clip(fr,0,255)/330)
class Streaks:
    """mode 'out': from a vanishing point towards the camera; mode 'side': horizontal, right to left (d=-1) or left to right"""
    def __init__(s,n=34,mode='out',vp=(540,760),seed=5,k=.8,v=1.5,d=-1,keep=None,cols=(GOLD,PNK,CYA,VIO),y=(80,1500)):
        r=np.random.default_rng(seed);s.mode,s.vp,s.k,s.v,s.d=mode,vp,k,v,d;s.a=r.uniform(0,2*np.pi,n);s.p=r.uniform(0,1,n);s.q=r.uniform(.6,1.5,n);s.c=[cols[i%len(cols)] for i in range(n)];s.w=r.uniform(2,7,n);s.y=r.uniform(*y,n);yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4;s.M=np.ones((H//4,W//4),np.float32)
        if keep:cx,cy,rx,ry=keep;s.M=ss(.72,1.25,np.hypot((xx-cx)/rx,(yy-cy)/ry)).astype(np.float32)
        s.M=cv2.resize(s.M,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
    def __call__(s,fr,t,k,u):
        A=np.zeros((H//2,W//2,3),np.float32)
        for i in range(len(s.a)):
            g=(t*s.v*s.q[i]+s.p[i])%1.;c=s.c[i]
            if s.mode=='out':
                e=g**2.4;R0=90+1500*e;L=40+620*e;ca,sa=np.cos(s.a[i]),np.sin(s.a[i])
                if sa>.35:sa*=.55       # few lights on the road itself
                p0=(s.vp[0]+ca*R0,s.vp[1]+sa*R0);p1=(s.vp[0]+ca*(R0+L),s.vp[1]+sa*(R0+L));b=float(ss(0,.18,g)*ss(0,.12,1-g));th=max(int(s.w[i]*(.25+1.3*e)),1)
            else:
                x=(1-g)*(W+900)-450 if s.d<0 else g*(W+900)-450;L=260+420*s.q[i];p0=(x-L/2,s.y[i]);p1=(x+L/2,s.y[i]);b=.85;th=max(int(s.w[i]*.8),1)
            m=9
            for j in range(m):
                f0,f1=j/m,(j+1)/m;w=float(np.sin(np.pi*(j+.5)/m))*b;cv2.line(A,tuple(int((p0[z]+(p1[z]-p0[z])*f0)*4) for z in(0,1)),tuple(int((p0[z]+(p1[z]-p0[z])*f1)*4) for z in(0,1)),[float(v*w) for v in c],th,cv2.LINE_AA,3)
        A=cv2.GaussianBlur(A,(0,0),1.3);q=cv2.resize(A,(W//8,H//8),interpolation=cv2.INTER_AREA);L=cv2.resize(A,(W,H),interpolation=cv2.INTER_LINEAR)+cv2.resize(cv2.GaussianBlur(q,(0,0),4)*1.5,(W,H),interpolation=cv2.INTER_LINEAR);return fr+L*s.M*s.k*(1-np.clip(fr,0,255)/330)
class Sparks:
    """motes drawn towards (or, d=-1, thrown out of) a glowing point"""
    def __init__(s,at,n=60,R=520,seed=4,col=CYA,v=.8,d=1,size=(1.2,4.2),k=1.,flat=1.):
        r=np.random.default_rng(seed);s.at,s.R,s.col,s.v,s.d,s.k,s.f=at,R,col,v,d,k,flat;s.a=r.uniform(0,2*np.pi,n);s.p=r.uniform(0,1,n);s.q=r.uniform(.6,1.4,n);s.z=r.uniform(*size,n);s.r=r.uniform(.45,1.,n)
    def __call__(s,fr,t,k,u):
        A=np.zeros((H//2,W//2),np.float32);cx,cy=s.at(t) if callable(s.at) else s.at
        for i in range(len(s.a)):
            g=(t*s.v*s.q[i]+s.p[i])%1.;pos=lambda g:((1-g)**1.6 if s.d>0 else 1-(1-g)**2)*s.R*s.r[i];q0,q1=pos(g),pos(max(g-.035,0));a=s.a[i]+1.2*g*s.d;b=float(ss(0,.2,g)*ss(0,.25,1-g));P=lambda q:(int((cx+np.cos(a)*q)*4),int((cy+np.sin(a)*q*s.f)*4));cv2.line(A,P(q0),P(q1),b,max(int(s.z[i]*.6),1),cv2.LINE_AA,3);cv2.circle(A,P(q0),int(s.z[i]*4),b,-1,cv2.LINE_AA,3)
        q=cv2.resize(A,(W//8,H//8),interpolation=cv2.INTER_AREA);L=cv2.resize(cv2.GaussianBlur(A,(0,0),.6),(W,H),interpolation=cv2.INTER_LINEAR)*1.1+cv2.resize(cv2.GaussianBlur(q,(0,0),3.5)*3.2,(W,H),interpolation=cv2.INTER_LINEAR);return fr+L[...,None]*s.col*s.k*(1-np.clip(fr,0,255)/330)
if __name__=='__main__':
    import time
    K=cv2.imread('../v13/w/up_key.png').astype(np.float32);R=Ribbons([dict(cx=430,cy=1120,rx=470,ry=150,tilt=-14,w=.62,p=.0,th=9,col=GOLD),dict(cx=440,cy=980,rx=520,ry=170,tilt=10,w=.55,p=.5,th=8,col=VIO),dict(cx=430,cy=1240,rx=430,ry=120,tilt=-5,w=.8,p=.25,th=6,col=CYA)]);S=Sparks((640,1130),n=46,R=430);O=[]
    for q in(.2,.7,1.3):
        t=time.time();f=R(K.copy(),q,0,0);a=time.time();f=S(f,q,0,0);print('ribbons',round(a-t,3),'sparks',round(time.time()-a,3));O.append(cv2.resize(f,(486,864),interpolation=cv2.INTER_AREA))
    s=Streaks(keep=(540,1000,330,560));t=time.time();f=s(K.copy(),.5,0,0);print('streaks',round(time.time()-t,3));O.append(cv2.resize(f,(486,864),interpolation=cv2.INTER_AREA));cv2.imwrite('../v13/w/light.jpg',np.hstack(O).clip(0,255).astype('u1'),[1,92])
