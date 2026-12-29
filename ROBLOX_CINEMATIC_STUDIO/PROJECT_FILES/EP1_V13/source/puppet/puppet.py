"""puppet.py : a finished sharp picture is cut into actors and wall and acted like a puppet, at full 1080x1920 sharpness and in seconds.
forward displacement d(s) lives in the picture itself (pixels of the 576x1024 picture); output pixel p looks at s with s + d(s) = p
actor: matte + limbs (soft areas that turn round a joint) + face (turn of the cube head, blink, gaze, brows, mouth)"""
import cv2,numpy as np,os
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';W,H=1080,1920;Z=1.875;G=2       # map grid: every 4th output pixel
gy,gx=np.mgrid[0:H//G,0:W//G].astype(np.float32);PX=np.stack([(gx+.5)*G/Z,(gy+.5)*G/Z],-1)
def ease(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def key(t,*K):
    """soft keys (time,value)"""
    v=K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t>=a:v=x+(y-x)*ease((t-a)/max(b-a,1e-3))
    return v
def spring(t,t0,amp,f=3.2,d=5.):return amp*np.exp(-(t-t0)*d)*np.sin((t-t0)*f*6.283) if t>t0 else 0.
def noise(t,seed=0,f=1.):return float(np.sin(t*f*2.1+seed*1.7)+.6*np.sin(t*f*3.7+seed*2.9)+.35*np.sin(t*f*6.1+seed))/1.95
def poly(p,sf=0):
    m=np.zeros((H//G,W//G),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(p)*Z/G*16)],255,cv2.LINE_AA,4);m=np.float32(m)/255;return cv2.GaussianBlur(m,(0,0),sf*Z/G) if sf else m
def bump(c,r,flat=.55):
    q=np.sqrt(((PX[...,0]-c[0])/r[0])**2+((PX[...,1]-c[1])/r[1])**2);v=np.clip((1.6-q)/(1.6-flat),0,1);return v*v*(3-2*v)
def matte(im,p,name,solid=(),hair=(),cut=(),lit=1):
    """grabcut inside a rough outline, cached"""
    f=f'{E}e13/pup/{name}.png';os.makedirs(E+'e13/pup',exist_ok=True)
    if os.path.exists(f):return np.float32(cv2.imread(f,0))/255
    a=cv2.resize(im,(576,1024),interpolation=cv2.INTER_AREA);m=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32(p)],1);k=np.ones((3,3),np.uint8);inn=cv2.erode(m,k,iterations=15,borderValue=1);g=np.where(m>0,cv2.GC_PR_FGD,cv2.GC_BGD).astype(np.uint8);g[inn>0]=cv2.GC_FGD;lu=a.mean(2);hz=np.zeros_like(m);[cv2.fillPoly(hz,[np.int32(q)],1) for q in hair];hz=(hz>0)&(m>0);B_,G_,R_=[a[...,i].astype(np.int32) for i in range(3)];dk=cv2.morphologyEx(np.uint8(((lu<92)|((R_-G_>5)&(lu<185)&bool(lit)))&(m>0)),cv2.MORPH_CLOSE,np.ones((11,11),np.uint8));fl=np.pad(1-dk,1,constant_values=1);cv2.floodFill(fl,None,(0,0),2);dk=np.uint8(fl[1:-1,1:-1]!=2);dk=dk|np.uint8((inn>0)&(R_-B_>26));g[hz&(dk>0)]=cv2.GC_FGD;g[hz&(dk==0)]=cv2.GC_BGD
    for q in solid:z=np.zeros_like(m);cv2.fillPoly(z,[np.int32(q)],1);g[z>0]=cv2.GC_FGD
    cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK);q=np.uint8((g==1)|(g==3));q=cv2.morphologyEx(q,cv2.MORPH_OPEN,k);q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(q);q=np.uint8(np.isin(l,[i for i in range(1,n) if st[i][4]>.2*max(st[1:,4])]))
    for c in cut:cv2.fillPoly(q,[np.int32(c)],0)
    b=cv2.resize(np.float32(q),(W,H),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),1.6);b=np.clip((b-.42)/.4,0,1);cv2.imwrite(f,np.uint8(b*255));return b
def plate(im,ps,name,grow=17):
    """the picture without the things inside the rough outlines ps (LaMa fill), cached"""
    f=f'{E}e13/pup/{name}.png'
    if os.path.exists(f) and 'NEWP' not in os.environ:return np.float32(cv2.imread(f))
    import rig
    m=np.zeros((1024,576),np.uint8);[cv2.fillPoly(m,[np.int32(p)],1) for p in ps];m=cv2.dilate(m,np.ones((grow,grow),np.uint8));x,y,w,h=cv2.boundingRect(m);R=max(w,h)*.62+20;cx,cy=x+w/2,y+h/2;x0,x1=[int(np.clip(v,0,576)) for v in(cx-R,cx+R)];y0,y1=[int(np.clip(v,0,1024)) for v in(cy-R,cy+R)]
    s=512;M=np.uint8(cv2.resize(m[y0:y1,x0:x1]*255,(s,s),interpolation=cv2.INTER_LINEAR)>20)*255;X0,Y0,X1,Y1=[int(v*Z) for v in(x0,y0,x1,y1)];c=rig.lama(cv2.resize(im[Y0:Y1,X0:X1],(s,s),interpolation=cv2.INTER_AREA),M);c=cv2.resize(np.float32(c),(X1-X0,Y1-Y0),interpolation=cv2.INTER_CUBIC)
    d=cv2.GaussianBlur(cv2.resize(np.float32(m),(W,H),interpolation=cv2.INTER_LINEAR),(0,0),2.5);d=np.clip(d*1.6-.1,0,1)[Y0:Y1,X0:X1,None];o=np.float32(im).copy();o[Y0:Y1,X0:X1]=np.clip(o[Y0:Y1,X0:X1]*(1-d)+c*d,0,255);cv2.imwrite(f,np.uint8(o));return np.float32(np.uint8(o))
def skin(I,ps,brows):
    """eyelid skin: smooth membrane from the real skin around the eyes, never from brows or hair"""
    a=cv2.resize(np.float32(I),(576,1024),interpolation=cv2.INTER_AREA);m=np.zeros((1024,576),np.uint8);[cv2.fillPoly(m,[np.int32(np.round(p))],1) for p in ps];m=cv2.dilate(m,np.ones((3,3)));near=cv2.dilate(m,np.ones((31,31)));l=a.mean(2);z=(near>0)&(m==0);t=np.median(l[z&(l>np.percentile(l[z],35))]);ok=np.float32(z&(l>t*.60)&(l<t*1.35)&(a[...,2]>a[...,0]*1.12));ok=cv2.erode(ok,np.ones((3,3)));c=np.zeros_like(a);w=np.zeros_like(l)
    for g in(3,6,12,25):k=cv2.GaussianBlur(ok,(0,0),g);v=cv2.GaussianBlur(a*ok[...,None],(0,0),g);u=(1-w)*np.clip(k*12,0,1);c+=v/(k[...,None]+1e-5)*u[...,None];w+=u
    c=c/(w[...,None]+1e-4);C=cv2.resize(cv2.GaussianBlur(c,(0,0),2.2),(W,H),interpolation=cv2.INTER_CUBIC);b=np.zeros((H,W),np.uint8)
    for cx,cy,rx,ry,*_ in brows:cv2.rectangle(b,(int((cx-rx-1)*Z),int((cy-ry-1)*Z)),(int((cx+rx+1)*Z),int((cy+ry+.5)*Z)),1,-1)
    M=np.float32(cv2.resize(m*255,(W,H),interpolation=cv2.INTER_LINEAR)>110)*(1-b);M=np.maximum(cv2.GaussianBlur(cv2.dilate(M,np.ones((9,9)))*(1-b),(0,0),3.2),0)[...,None];rng=np.random.RandomState(3);return np.float32(I)*(1-M)+(C+cv2.GaussianBlur(np.float32(rng.normal(0,3,(H,W))),(0,0),1.)[...,None])*M
class Eye:
    """an eye that closes: clean skin (LaMa) comes down behind the lash"""
    def __init__(s,I,q,clean,lash=.17,hook=.05,hr=.03):
        s.hr=hr
        q=np.float32(q)*Z;w=np.linalg.norm(q[1]-q[0]);h=np.linalg.norm(q[3]-q[0]);p=np.vstack([q,q+(q[0]-q[3])*.35,q+(q[3]-q[0])*.25,q+(q[0]-q[1])*(hook+.05),q+(q[1]-q[0])*(hr+.05)]);x0,y0=np.floor(p.min(0)).astype(int)-4;x1,y1=np.ceil(p.max(0)).astype(int)+4;s.b=(max(x0,0),max(y0,0),min(x1,W),min(y1,H));x0,y0,x1,y1=s.b
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[1,0],[1,1],[0,1]]));D=np.linalg.inv(M);d=M[2,0]*xx+M[2,1]*yy+M[2,2];s.u=(M[0,0]*xx+M[0,1]*yy+M[0,2])/d;s.v=(M[1,0]*xx+M[1,1]*yy+M[1,2])/d;s.h=h;s.l=lash
        def at(v):e=D[2,0]*s.u+D[2,1]*v+D[2,2];return np.float32((D[0,0]*s.u+D[0,1]*v+D[0,2])/e),np.float32((D[1,0]*s.u+D[1,1]*v+D[1,2])/e)
        s.M=cv2.getPerspectiveTransform(q/Z,np.float32([[0,0],[1,0],[1,1],[0,1]]));s.D=np.linalg.inv(s.M);s.W0,s.H0=w/Z,h/Z;s.at=at;s.skin=clean[y0:y1,x0:x1];R=I[y0:y1,x0:x1];s.off=np.clip(np.abs(R-s.skin).max(2)/14-.4,0,1);s.off=cv2.GaussianBlur(cv2.dilate(s.off,np.ones((5,5))),(0,0),1.2);s.hk=hook
    def look(s,q,g):
        M,D=s.M,s.D;x,y=q[...,0],q[...,1];d=M[2,0]*x+M[2,1]*y+M[2,2];u=(M[0,0]*x+M[0,1]*y+M[0,2])/d;v=(M[1,0]*x+M[1,1]*y+M[1,2])/d;i=(u>0)&(u<1)&(v>0)&(v<1);f=np.where(i,4*u*(1-u),0);h=np.where(i,4*v*(1-v),0);gu,gv=[float(np.clip(a,-.2,.2)) for a in(g[0]/s.W0,g[1]/s.H0)];u2=u-gu*f*np.sqrt(h);v2=v-gv*h*np.sqrt(f)
        e=D[2,0]*u2+D[2,1]*v2+D[2,2];return np.where(i[...,None],np.stack([(D[0,0]*u2+D[0,1]*v2+D[0,2])/e,(D[1,0]*u2+D[1,1]*v2+D[1,2])/e],-1),q)
    def shut(s,I,b):
        if b<.04:return
        x0,y0,x1,y1=s.b;R=I[y0:y1,x0:x1];aa=1.4/s.h;S=lambda a:np.clip(a/aa+.5,0,1);b=min(b,1)*(1.05+s.l*.4)
        m=(s.off*S(b-s.v))[...,None];o=R*(1-m)+s.skin*(1-.05*np.clip(1-np.abs(s.v-b)/.3,0,1)[...,None])*m
        bar=cv2.remap(I,*s.at(s.v-b),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);sk=s.skin.mean(2);dk=np.clip((sk*.72-bar.mean(2))/(sk*.28+1),0,1);n=(S(s.v-(b-s.l*.86))*S(b+.045-s.v)*np.clip((s.u+s.hk)/.04,0,1)*np.clip((1.03+s.hr-s.u)/.04,0,1)*dk)[...,None];I[y0:y1,x0:x1]=o*(1-n)+np.minimum(bar,60)*n
class Actor:
    def __init__(s,I,name,a):
        s.a=a;s.chin=a.get('chin');s.m=matte(np.uint8(I),a['outline'],name,a.get('solid',()),a.get('hair',()),a.get('cut',()),a.get('lit',1));I=plate(np.uint8(I),a['without'],name+'_wo',7) if 'without' in a else I;s.I=I;s.L={n:(poly(p,sf),np.float32(c)) for n,(p,c,sf) in a.get('limbs',{}).items()};s.B=a.get('brows',[]);s.M=a.get('mouth');s.E=s.eyes(np.uint8(I),name,a)
        f=a.get('face');s.F=bump(f[:2],f[2:],.35) if f else None;s.a=a
    def eyes(s,I,name,a):
        hk=a.get('hook',.05);Q=[np.float32(q) for q in a.get('eyes',[])]
        if not Q:return []
        ps=[];HK=[(hk,.05)]*len(Q)
        if a.get('front') and len(Q)==2:HK=[(hk,.05),(.05,hk)]
        for q,(l,r) in zip(Q,HK):u,v=q[1]-q[0],q[3]-q[0];ps+=[[q[0]-u*.05-v*.24,q[1]+u*.05-v*.24,q[2]+u*.05+v*.07,q[3]-u*.05+v*.07],[q[0]-u*(l+.03)-v*.24,q[1]+u*(r+.03)-v*.24,q[2]*.55+q[1]*.45+u*(r+.03),q[3]*.55+q[0]*.45-u*(l+.03)]]
        C=skin(I,ps,s.B);return [Eye(np.float32(I),q,C,hook=h[0],hr=h[1]) for q,h in zip(Q,HK)]
    def field(s,p):
        d=np.zeros_like(PX);add=lambda w,x,y:d.__iadd__(w[...,None]*np.float32([x,y]))
        if s.F is not None and 'turn' in p:add(s.F,*p['turn'])
        for n,(w,c) in s.L.items():       # limbs in their order: first the small ones, then the body that carries them
            if n in p:
                x,y,r,*z=p[n];sx,sy=(z+[1.,1.])[:2] if len(z)>1 else (1.,1.);r=np.radians(r);A=np.float32([[np.cos(r)*sx,-np.sin(r)*sy],[np.sin(r)*sx,np.cos(r)*sy]]);q=PX+d-c;d=d+w[...,None]*(q@A.T-q+np.float32([x,y]))
        return d
    def back(s,q,p):
        """mouth and brows: piecewise straight maps that can never fold"""
        if 'gaze' in p:
            for e in s.E:q=e.look(q,p['gaze'])
        if s.M is not None and 'mouth' in p:
            cx,cy,rx,ry=s.M;w,h,*o=p['mouth'];dy=o[0] if o else 0;R=2.1
            x,y=q[...,0]-cx,q[...,1]-cy;fx=np.clip((rx*1.75-abs(x))/(rx*.75),0,1);fx=fx*fx*(3-2*fx);fy=np.clip((ry*2.4-abs(y))/(ry*1.4),0,1);fy=fy*fy*(3-2*fy)
            H_=np.minimum((1+(h-1)*fx),R-.25)*ry;e=ry*max(R,1.35*max(h,1));yy=y-dy*fx*fy
            if s.chin:c=s.chin[0]+s.chin[1]*x;lo=y>0;yy=np.where(lo,y-dy*fx*fy*np.clip((c-y)/(.5*c),0,1),yy);H_=np.where(lo,np.minimum(H_,(ry+c)/2),H_);e=np.where(lo,c,e)      # nothing below the chin moves
            a=abs(yy);Y=np.where(a<H_,a*ry/H_,np.where(a<e,ry+(a-H_)*(e-ry)/np.maximum(e-H_,1e-3),a))*np.sign(yy)
            W_=(1+(w-1)*fy)*rx;e=rx*1.75;a=abs(x);X=np.where(a<W_,a*rx/W_,np.where(a<e,rx+(a-W_)*(e-rx)/(e-W_),a))*np.sign(x);q=np.stack([X+cx,Y+cy],-1)
        if 'brow' in p:
            for i,(cx,cy,rx,ry,*r) in enumerate(s.B):
                v=p['brow'];v=v[i] if hasattr(v,'__len__') else v;up,dn=r if r else (16,7);v=float(np.clip(v,-up*.8,dn*.7));x,y=q[...,0]-cx,q[...,1]-cy;f=np.clip((rx*1.5-abs(x))/(rx*.5),0,1);v=v*f*f*(3-2*f)
                Y=np.where(y<-ry+v,-ry+(y+ry-v)*up/np.maximum(up+v,1e-3),np.where(y>ry+v,ry+(y-ry-v)*dn/np.maximum(dn-v,1e-3),y-v));Y=np.where((y<-ry-up)|(y>ry+dn),y,Y);q=np.stack([q[...,0],Y+cy],-1)
        return q
    def draw(s,p,cam=None):
        I=s.I
        if p.get('blink',0)>.04:
            I=s.I.copy();[e.shut(I,float(min(p['blink'],1))) for e in s.E]
        d=s.field(p);q=PX.copy()
        for _ in range(7):
            k=cv2.remap(d,q[...,0]*Z/G-.5,q[...,1]*Z/G-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=PX-k
        q=np.float32(s.back(q,p));m=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)*Z-.5;x,y=m[...,0],m[...,1]
        return cv2.remap(I,x,y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),cv2.remap(s.m,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]
def zoomblur(im,c,k,n=9):
    """soft streaks away from the point c (speed)"""
    a=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);o=np.zeros_like(a)
    for i in range(n):z=1+k*i/n;o+=cv2.warpAffine(a,np.float32([[z,0,c[0]/2*(1-z)],[0,z,c[1]/2*(1-z)]]),(W//2,H//2),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.resize(o/n,(W,H),interpolation=cv2.INTER_LINEAR)
def crisp(I,k=1.):
    """clearer edges, cloth and hair without white rims: the change stays within the neighbours' own range"""
    I=np.float32(I);y=I@np.float32([.114,.587,.299]);y=cv2.bilateralFilter(y,5,9,1.6);d=1.15*(y-cv2.GaussianBlur(y,(0,0),1.3))+.55*(y-cv2.GaussianBlur(y,(0,0),3.2))+.16*(y-cv2.GaussianBlur(y,(0,0),14));e=np.ones((5,5));hi=cv2.dilate(y,e)-y+7;lo=cv2.erode(y,e)-y-7;d=np.clip(d,lo,hi)*k;return np.clip(I+d[...,None],0,255)
class Scene:
    """actors in drawing order over their wall. act(t,u) -> {actor: params, 'bg':(zoom,dx,dy), 'light':gain}"""
    def __init__(s,pic,spec,act):s.pic,s.spec,s.act,s.r=pic,spec,act,0
    def load(s):
        s.I=np.float32(cv2.imread(f'{E}e13/ku/{s.pic}.png'));s.I=np.float32(np.uint8(crisp(s.I)));s.A={n:Actor(s.I,f'{s.pic}_{n}',a) for n,a in s.spec['actors'].items()};s.P=plate(np.uint8(s.I),[a['outline'] for a in s.spec['actors'].values()],s.pic+'_plate');s.P=s.paste(s.P);s.sway=[(bump(c,r,.3),np.float32(c),r,i) for i,(c,r) in enumerate(s.spec.get('plants',[]))];s.r=1
        if s.spec.get('ride'):s.fast=zoomblur(s.P,np.float32(s.spec['ride'])*Z,.10)
    def paste(s,P):
        """a clean part of the set from another picture of the same place, moved to fit"""
        if 'paste' not in s.spec:return P
        g,pl,bx=s.spec['paste'];B=np.float32(cv2.imread(f'{E}e13/pup/{g}.png'));x0,y0,x1,y1=bx;r=cv2.matchTemplate(np.uint8(s.I[y0-30:y1+30,x0-30:x1+30]),np.uint8(B[y0:y1,x0:x1]),cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r);d=(l[0]-30,l[1]-30);print('paste fit',s.pic,d,round(v,2));B=cv2.warpAffine(B,np.float32([[1,0,d[0]],[0,1,d[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(pl)*Z)],255);m=np.pad(np.float32(m)/255,40,mode='edge');m=cv2.GaussianBlur(m,(0,0),7)[40:-40,40:-40,None];return P*(1-m)+B*m
    def __call__(s,t,k,u):
        if not s.r:s.load()
        p=s.act(t,u);z,dx,dy=p.get('bg',(1.,0,0));c=np.float32(s.spec.get('ride') or (288,512))*Z
        if s.spec.get('ride'):       # endless road: two layers grow out of the vanishing point and hand over to each other
            o=0;r=s.spec.get('rate',.9);z0=s.spec.get('grow',.42)
            for h in(0.,.5):
                f=(t*r+h)%1;w=1-abs(2*f-1);zz=(1+z0*f)*z;o=o+w*cv2.warpAffine(s.fast,np.float32([[zz,0,c[0]*(1-zz)+dx],[0,zz,c[1]*(1-zz)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            fr=o
        else:
            d=np.zeros_like(PX)
            for w,cc,r,i in s.sway:h=np.clip((cc[1]+r[1]-PX[...,1])/(2*r[1]),0,1);d[...,0]+=w*h*3.2*noise(t,i+3,1.1);d[...,1]+=w*h*.9*noise(t,i+9,1.3)
            q=PX-d;q=(q*Z-c-np.float32([dx,dy]))/z+c;m=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR);fr=cv2.remap(s.P,m[...,0]-.5,m[...,1]-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        for n,a in s.A.items():
            q=p.get(n,{})
            if q.get('hide'):continue
            i,m=a.draw(q)
            if 'light' in p:i=p['light'](i)
            fr=fr*(1-m)+i*m
        return fr
