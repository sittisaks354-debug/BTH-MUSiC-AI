"""fxl.py: real-time effects drawn over the clips at true 30 fps: rain, splashes, dust, petals, golden cubes, light, lens, grade. all frames float32 BGR 0..255"""
import cv2,numpy as np
W,H=1080,1920
def _tile(n,ln,th,br,slant,blur,seed):
    r=np.random.default_rng(seed);T=np.zeros((H,W),np.float32)
    for _ in range(n):
        x,y=r.uniform(0,W),r.uniform(0,H);l=ln*r.uniform(.6,1.3);b=br*r.uniform(.35,1.);dx=l*slant
        for ox in (-W,0,W):
            for oy in (-H,0,H):
                p,q=(x+ox,y+oy),(x+ox+dx,y+oy+l)
                if max(p[0],q[0])<0 or min(p[0],q[0])>W or max(p[1],q[1])<0 or min(p[1],q[1])>H:continue
                a=np.zeros((1,1));cv2.line(T,(int(p[0]*8),int(p[1]*8)),(int(q[0]*8),int(q[1]*8)),float(b),th,cv2.LINE_AA,3)
    if blur:T=cv2.GaussianBlur(np.vstack([np.hstack([T]*3)]*3),(0,0),blur)[H:2*H,W:2*W]
    return np.tile(T,(2,2)).astype(np.float32)
_R={}
def rain(fr,t,k=1.,tint=(255,226,205),slant=-.11,near=1.,seed=0):
    """three depths; streak length matches the speed (motion blur of a 1/60 shutter)"""
    if 'a' not in _R:_R['a']=[(_tile(420,46,1,70,slant,0,1),2300),(_tile(150,86,2,78,slant,.7,2),3700),(_tile(26,170,4,52,slant,2.6,3),5600)]
    A=np.zeros((H,W),np.float32)
    for i,(T,v) in enumerate(_R['a']):
        d=v*(t+seed*.37+i*.9);oy=int(-d)%H;ox=int(-d*slant+i*331)%W;A+=T[oy:oy+H,ox:ox+W]*(near if i==2 else 1.)
    A*=k/255.;return fr+(255-fr)*A[...,None]*(np.float32(tint)/255)
class Splash:
    """little crowns and rings where drops hit the wet floor inside a polygon"""
    def __init__(s,poly,rate=60,size=1.,seed=1,persp=(.5,1.6)):
        r=np.random.default_rng(seed);p=np.float32(poly);s.P=[];x0,y0=p.min(0);x1,y1=p.max(0);n=int(rate*12);c=p.reshape(-1,1,2)
        while len(s.P)<n:
            x,y=r.uniform(x0,x1),r.uniform(y0,y1)
            if cv2.pointPolygonTest(c,(float(x),float(y)),False)<0:continue
            f=(y-y0)/max(y1-y0,1);s.P.append((r.uniform(0,12),x,y,(persp[0]+(persp[1]-persp[0])*f)*size*r.uniform(.7,1.3),r.uniform(.5,1.)))
        s.P.sort()
    def draw(s,fr,t,k=1.,col=(255,235,215)):
        """every hit is its own: a flat ring that opens, a tiny flash and 3-6 droplets on real ballistic paths, drawn as short motion streaks"""
        t=t%12;L=np.zeros((H//2,W//2),np.float32);LIFE=.34
        for i,(q,x,y,z,b) in enumerate(s.P):
            a=(t-q)%12
            if a>LIFE:continue
            u=a/LIFE;cx,cy=x*4,y*4;r=8*z*3*(.25+1.7*u);cv2.ellipse(L,(int(cx),int(cy)),(int(r),int(r*.30)),0,0,360,float(.26*b*(1-u)**1.4),1,cv2.LINE_AA,3)
            if u<.18:cv2.ellipse(L,(int(cx),int(cy-6*z)),(int(9*z),int(7*z)),0,0,360,float(.55*b*(1-u/.18)),-1,cv2.LINE_AA,3)
            g=np.random.default_rng(i*7+3);n=int(g.integers(3,7))
            for j in range(n):
                vx=g.normal(0,1)*62*z;vy=g.uniform(70,190)*z**.7;p=lambda q:(cx/4+vx*q,cy/4-vy*q+.5*1150*z**.5*q*q);p1=p(a);p0=p(max(a-.018,0))
                if p1[1]>y+3*z:continue
                cv2.line(L,(int(p0[0]*4),int(p0[1]*4)),(int(p1[0]*4),int(p1[1]*4)),float(g.uniform(.35,.95)*b*(1-u)**.6),1 if z<1.25 or g.random()<.6 else 2,cv2.LINE_AA,3)
        L=cv2.GaussianBlur(L,(0,0),.55)*1.25;L=cv2.resize(L,(W,H),interpolation=cv2.INTER_LINEAR)*k;return fr+(255-fr)*np.clip(L,0,1)[...,None]*(np.float32(col)/255)
class Dust:
    def __init__(s,n=70,seed=1,size=(1.5,7),v=(14,-10),col=(150,205,255),k=.55,box=(0,0,W,H),tw=1.):
        r=np.random.default_rng(seed);s.x=r.uniform(box[0],box[2],n);s.y=r.uniform(box[1],box[3],n);s.z=r.uniform(0,1,n)**2.2;s.r=size[0]+(size[1]-size[0])*s.z;s.vx=v[0]*r.uniform(-.6,1.4,n)*(1+s.z);s.vy=v[1]*r.uniform(.3,1.6,n)*(1+s.z);s.p=r.uniform(0,6.28,n);s.f=r.uniform(.6,2.,n);s.b=r.uniform(.3,1,n)*(1-.55*s.z);s.col=np.float32(col);s.k=k;s.bx=box;s.tw=tw
    def draw(s,fr,t,k=1.):
        L=np.zeros((H//2,W//2),np.float32);w,h=s.bx[2]-s.bx[0],s.bx[3]-s.bx[1]
        for i in range(len(s.x)):
            x=s.bx[0]+(s.x[i]-s.bx[0]+s.vx[i]*t+18*np.sin(t*s.f[i]*.9+s.p[i]))%w;y=s.bx[1]+(s.y[i]-s.bx[1]+s.vy[i]*t+10*np.cos(t*s.f[i]*.7+s.p[i]))%h;b=s.b[i]*(1-s.tw*.5+s.tw*.5*np.sin(t*s.f[i]*3+s.p[i]*2));cv2.circle(L,(int(x*8),int(y*8)),int(s.r[i]*8),float(b),-1,cv2.LINE_AA,4)
        L=cv2.GaussianBlur(L,(0,0),1.1);L=L+cv2.GaussianBlur(L,(0,0),5)*.7;L=cv2.resize(L,(W,H),interpolation=cv2.INTER_LINEAR)*s.k*k;return fr+np.clip(L,0,1)[...,None]*s.col*(1-fr/420)
class Petals:
    def __init__(s,n=26,seed=1,col=((214,190,255),(190,160,250),(235,222,255)),v=(-120,210),size=(7,26)):
        r=np.random.default_rng(seed);s.n=n;s.x=r.uniform(0,W+300,n);s.y=r.uniform(0,H+200,n);s.z=r.uniform(0,1,n)**1.6;s.s=size[0]+(size[1]-size[0])*s.z;s.v=np.float32(v);s.p=r.uniform(0,6.28,n);s.w=r.uniform(1.4,3.4,n);s.c=[col[i%len(col)] for i in range(n)]
    def draw(s,fr,t,k=1.):
        for i in np.argsort(s.z):
            v=s.v*(.6+.9*s.z[i]);x=(s.x[i]+v[0]*t+40*np.sin(t*s.w[i]*.8+s.p[i]))%(W+300)-150;y=(s.y[i]+v[1]*t+22*np.cos(t*s.w[i]+s.p[i]))%(H+200)-100;a=t*s.w[i]+s.p[i];q=s.s[i];f=np.cos(a*1.7);ca,sa=np.cos(a),np.sin(a);u=np.float32([[-1,-.55],[.2,-.75],[1,0],[.2,.75],[-1,.55],[-.7,0]])*q*[1,.35+.65*abs(f)];P=np.stack([x+u[:,0]*ca-u[:,1]*sa,y+u[:,0]*sa+u[:,1]*ca],1)
            x0,y0=np.maximum(np.floor(P.min(0)).astype(int)-14,0);x1,y1=np.minimum(np.ceil(P.max(0)).astype(int)+14,[W,H])
            if x1<=x0+2 or y1<=y0+2:continue
            m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.int32((P-[x0,y0])*16)],255,cv2.LINE_AA,4);b=.6+max(0,s.z[i]-.55)*9;m=cv2.GaussianBlur(m,(0,0),b).astype(np.float32)/255*k*(.95-.35*max(0,s.z[i]-.6));R=fr[y0:y1,x0:x1];fr[y0:y1,x0:x1]=R*(1-m[...,None])+np.float32(s.c[i])*(.80+.24*f)*m[...,None]
        return fr
class Cubes:
    """glowing golden cubes that rise against the rain"""
    def __init__(s,src,n=150,seed=1,t0=0.,t1=2.5,v=(-20,-330),size=(5,20),life=3.2):
        r=np.random.default_rng(seed);src=np.float32(src);i=r.integers(0,len(src),n);s.p=src[i]+r.normal(0,6,(n,2));s.t=np.sort(r.uniform(t0,t1,n));s.v=np.stack([v[0]+r.normal(0,70,n),v[1]*r.uniform(.5,1.5,n)],1);s.s=r.uniform(size[0],size[1],n)*r.uniform(.5,1,n);s.a=r.uniform(0,6.28,n);s.w=r.uniform(-3,3,n);s.l=life*r.uniform(.6,1.2,n)
    def draw(s,fr,t,k=1.):
        L=np.zeros((H,W),np.float32)
        for i in range(len(s.t)):
            a=t-s.t[i]
            if a<0 or a>s.l[i]:continue
            e=1-np.exp(-a*1.6);x=s.p[i,0]+s.v[i,0]*a+26*np.sin(a*2.2+s.a[i]);y=s.p[i,1]+s.v[i,1]*a*(.45+.55*e);z=s.s[i]*(min(a/.15,1))*(1-.6*a/s.l[i]);an=s.a[i]+s.w[i]*a;u=np.float32([[-1,-1],[1,-1],[1,1],[-1,1]])*z*.7;c,q=np.cos(an),np.sin(an);P=np.stack([x+u[:,0]*c-u[:,1]*q,y+u[:,0]*q+u[:,1]*c],1);b=min(1,(1-a/s.l[i])*2)*(.75+.25*np.sin(a*9+s.a[i]));cv2.fillConvexPoly(L,np.int32(P*16),float(b),cv2.LINE_AA,4)
        q=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA);g=cv2.resize(cv2.GaussianBlur(q,(0,0),3)+cv2.GaussianBlur(q,(0,0),10)*1.6,(W,H));return fr+(L[...,None]*np.float32([150,225,255])+g[...,None]*np.float32([30,150,255])*1.5)*k*(1-fr/600)
def bloom(fr,k=.22,th=168):
    q=cv2.resize(fr,(W//4,H//4),interpolation=cv2.INTER_AREA);b=np.maximum(q-th,0);b=cv2.GaussianBlur(b,(0,0),4)*.8+cv2.GaussianBlur(b,(0,0),16)*1.1;return fr+cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)*k*2.
_V={}
def unveil(fr,k1,k2,keep=(150,235)):
    """takes the purple veil out of a night picture: where blue and red both lie above green, green comes up and red goes down, so stone, leather and floor get their own colour back. bright magic light keeps its purple"""
    b,g,r=fr[...,0],fr[...,1],fr[...,2];p=np.maximum(np.minimum(b,r)-g,0);mx=np.maximum(np.maximum(b,g),r);p=p*(1-np.clip((mx-keep[0])/(keep[1]-keep[0]),0,1)*np.clip(p/70,0,1));return np.stack([b-p*.10,g+p*k1,r-p*k2],-1)
def grade(fr,sat=1.,con=1.,gain=(1,1,1),lift=(0,0,0),vig=.12,gam=1.,tint=None,veil=None):
    """filmic finish that keeps the painted colours: contrast works on brightness only, highlights roll off towards white instead of turning yellow"""
    if veil:fr=unveil(fr,*veil)
    key=(con,gam)
    if key not in _V:
        x=np.linspace(0,2.,2048,dtype=np.float32);y=x**gam;m=np.clip(y,0,1);s=y+(con-1)*3.8*(m-.40)*m*(1-m);k=.84;s=np.where(s>k,k+(1-k)*(1-np.exp(-(s-k)/(1-k)*.92))*1.04,s);_V[key]=np.clip(s,0,1).astype(np.float32)
    g=np.float32(gain);l=np.float32(lift);o=fr*g+l if any(gain[i]!=1 or lift[i] for i in range(3)) else fr
    y=o[...,0]*.114+o[...,1]*.587+o[...,2]*.299;mx=np.maximum(o.max(2),1e-3);v=np.clip(.55*mx+.45*y,0,509)/255.;t=_V[key][np.clip(v*(2047/2.),0,2047).astype(np.uint16)];r=(t/np.maximum(v,1e-3))[...,None];o=np.maximum(o*r,0)
    y=(y*r[...,0])[...,None]
    if sat!=1:o=y+(o-y)*sat
    over=np.maximum(o.max(2,keepdims=True)-255.,0);o=o+(y-o)*np.clip(over/np.maximum(o.max(2,keepdims=True)-y,1e-3),0,1)
    if vig:
        if 'v' not in _V:yy,xx=np.mgrid[0:H,0:W].astype(np.float32);_V['v']=np.clip(((xx-W/2)/(W*.78))**2+((yy-H*.48)/(H*.68))**2,0,1.4)[...,None]
        o=o*(1-vig*_V['v'])
    return o
def cam(fr,z=1.,dx=0.,dy=0.,rot=0.,cx=W/2,cy=H/2):
    if abs(z-1)<1e-4 and abs(dx)+abs(dy)+abs(rot)<1e-3:return fr
    M=cv2.getRotationMatrix2D((cx,cy),rot,z);M[0,2]+=dx;M[1,2]+=dy;return cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_CUBIC if z>1.02 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def whip(fr,u,d=1):
    """u 0..1 strength of a sideways whip pan: streaks run out over the frame edge, no mirror image"""
    if u<=.01:return fr
    k=int(3+u*150);q=cv2.resize(fr,(W//2,H//2),interpolation=cv2.INTER_AREA);p=k+140;q=cv2.copyMakeBorder(q,0,0,p,p,cv2.BORDER_REPLICATE);a=np.linspace(-1,1,2*k+1,dtype=np.float32);kr=np.maximum(1-np.abs(a)**1.6,0);kr/=kr.sum();q=cv2.sepFilter2D(q,cv2.CV_32F,kr,np.float32([1]));sh=int(d*u**1.5*130);q=q[:,p-sh:p-sh+W//2];return cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
def chroma(fr,k):
    if k<.3:return fr
    o=fr.copy();s=1+k/540;M=lambda z:np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]);o[...,2]=cv2.warpAffine(fr[...,2],M(s),(W,H),borderMode=cv2.BORDER_REPLICATE);o[...,0]=cv2.warpAffine(fr[...,0],M(2-s),(W,H),borderMode=cv2.BORDER_REPLICATE);return o
def over(fr,spr,x=0,y=0,a=1.,z=1.,cx=None,cy=None):
    """premultiplied BGRA float sprite on the frame; z scales it around its own centre and may reach past its own box"""
    if a<=.003:return fr
    if abs(z-1)<1e-3 and abs(x-round(x))<1e-3 and abs(y-round(y))<1e-3:z=1.;x=float(round(x));y=float(round(y))       # exactly 1, or the box below is cut one pixel too early and the panel vanishes
    h,w=spr.shape[:2];cx=w/2 if cx is None else cx;cy=h/2 if cy is None else cy
    X0,Y0,X1,Y1=x+cx-cx*z,y+cy-cy*z,x+cx+(w-cx)*z,y+cy+(h-cy)*z
    x0,y0,x1,y1=max(int(np.floor(X0)),0),max(int(np.floor(Y0)),0),min(int(np.ceil(X1)),W),min(int(np.ceil(Y1)),H)
    if x1<=x0 or y1<=y0:return fr
    if abs(z-1)<1e-3 and abs(x-round(x))<1e-3 and abs(y-round(y))<1e-3:s=spr[y0-int(round(y)):y1-int(round(y)),x0-int(round(x)):x1-int(round(x))]
    else:s=cv2.warpAffine(spr,np.float32([[z,0,X0-x0],[0,z,Y0-y0]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    R=fr[y0:y1,x0:x1];fr[y0:y1,x0:x1]=R*(1-s[...,3:]*a)+s[...,:3]*a;return fr
def sprite(f):
    i=cv2.imread(f,-1).astype(np.float32);a=i[...,3:]/255;return np.dstack([i[...,:3]*a,a])
if __name__=='__main__':
    import time
    K=cv2.imread('ku/S02.png').astype(np.float32);t=time.time();rain(K,0.);print('rain tiles',round(time.time()-t,2));sp=Splash([(0,1200),(1080,1130),(1080,1920),(0,1920)],rate=170);O=[]
    for q in (.5,.533,1.2):
        t=time.time();f=rain(K,q,.8);a=time.time();f=sp.draw(f,q);b=time.time();f=bloom(f);c=time.time();f=grade(f);d=time.time();print('rain',round(a-t,3),'splash',round(b-a,3),'bloom',round(c-b,3),'grade',round(d-c,3));O.append(f)
    K=cv2.imread('ku/S07.png').astype(np.float32);t=time.time();f=Dust(90).draw(K,1.);print('dust',round(time.time()-t,3));f=Petals().draw(f,1.);f=Cubes([(540,1300)]*5).draw(f,1.5);O.append(grade(bloom(f)));cv2.imwrite('fxt.jpg',cv2.resize(np.hstack(O),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA),[1,90])
