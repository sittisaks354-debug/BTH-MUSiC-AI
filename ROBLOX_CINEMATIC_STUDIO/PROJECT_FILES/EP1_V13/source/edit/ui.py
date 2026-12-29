"""ui.py: graphics that live over or inside the picture: pop-in cards, call screens, picture-in-picture, neon that flickers, stamps, floating numbers, words of breath"""
import os,cv2,numpy as np
from fxl import W,H,over
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/'
def ease(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def back(u,o=1.7):u=np.clip(u,0,1)-1;return 1+(o+1)*u**3+o*u**2
_S={}
def spr(f):
    if f not in _S:
        i=cv2.imread(f,-1)
        if i is None:raise FileNotFoundError(f)
        if i.shape[2]==3:i=np.dstack([i,np.full(i.shape[:2],255,np.uint8)])
        i=i.astype(np.float32);a=i[...,3:]/255;_S[f]=np.dstack([i[...,:3]*a,a])
    return _S[f]
P=lambda n:spr(f'{E}tx/p/{n}.png')
def card(n,x,y,t0,t1,z0=.55,rot=0):
    """a card that pops in with a small overshoot, breathes, and shrinks away"""
    def g(fr,t,k,u):
        if t<t0 or t>t1+.16:return fr
        a=np.clip((t-t0)/.07,0,1);z=z0+(1-z0)*back((t-t0)/.24);z*=1+.008*np.sin((t-t0)*5)
        if t>t1:q=(t-t1)/.16;a=1-q;z*=1-.18*q
        return over(fr,P(n),x,y,float(np.clip(a,0,1)),float(z))
    return g
def plate(n,t0=-1,t1=99,fi=.12,fo=.12):
    """full-frame overlay (call screen)"""
    def g(fr,t,k,u):
        if t<t0 or t>t1+fo:return fr
        a=min(1,(t-t0)/fi) if t0>=0 else 1
        if t>t1:a=1-(t-t1)/fo
        return over(fr,P(n),0,0,float(np.clip(a,0,1)),1.)
    return g
def loop(pre,n,rate=1.):
    return lambda t,k:P(f'{pre}{int(k*rate)%n:02d}')
_V={}
def pip(clip,x,y,w,h,start=0,rate=.6,box=None,r=34,t0=-1.):
    """live small window with the other side of the call. box: crop in the 480x832 clip"""
    m=np.zeros((h*2,w*2),np.uint8);R=r*2;cv2.rectangle(m,(R,0),(w*2-R,h*2),255,-1);cv2.rectangle(m,(0,R),(w*2,h*2-R),255,-1)
    for a,b in((R,R),(w*2-R,R),(R,h*2-R),(w*2-R,h*2-R)):cv2.circle(m,(a,b),R,255,-1)
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255;o=np.zeros((h+12,w+12),np.float32);o[6:-6,6:-6]=m;rim=np.clip(cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))),0,1);sh=cv2.GaussianBlur(cv2.copyMakeBorder(rim,30,30,30,30,cv2.BORDER_CONSTANT),(0,0),10)
    def g(fr,t,k,u):
        if t<t0:return fr
        d=f'{E}e13/v/{clip}/'
        if clip not in _V:_V[clip]=len([f for f in os.listdir(d) if f.endswith('.png')]) if os.path.isdir(d) else 0
        n=_V[clip];kp=clip.split('_')[0]
        if n:p=start+k*rate;q=p%(2*(n-1));q=2*(n-1)-q if q>n-1 else q;I=cv2.imread(f'{d}{int(round(q)):03d}.png')
        else:I=cv2.resize(cv2.imread(f'{E}e13/ku/{kp}.png'),(480,853))[10:842]
        b=box or (60,150,420,150+int(360*h/w));I=cv2.resize(I[b[1]:b[3],b[0]:b[2]],(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
        X=fr[y-36:y+h+36,x-36:x+w+36];S=sh[...,None]*.45;X=X*(1-S);X[30:-30,30:-30]=X[30:-30,30:-30]*(1-rim[...,None])+245*rim[...,None];z=X[36:-36,36:-36];X[36:-36,36:-36]=z*(1-m[...,None])+I*m[...,None];fr[y-36:y+h+36,x-36:x+w+36]=X;return fr
    return g
def neon(on,off,seq):
    """seq: list of (time, level 0..1). the tube follows the levels with a hard electric edge"""
    def f(t,k):
        l=0.
        for a,b in seq:
            if t>=a:l=b
        l=l*(1-.05*np.sin(t*97)*l);return P(off)*(1-l)+P(on)*l
    return f
def stamp(n,t0,canvas=1.9,rot=-9,seed=2):
    """rubber stamp: comes down large, hits, bites unevenly into the surface. returns a draw function for a lock whose quad is `canvas` times the stamp"""
    s=P(n).copy();h,w=s.shape[:2];r=np.random.default_rng(seed);z=cv2.resize(r.normal(0,1,(h//7,w//7)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(r.normal(0,1,(h//40,w//40)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.55;s*=np.clip((z+1.35)/.5,.12,1)[...,None];CW,CH=int(w*canvas),int(h*canvas)
    def f(t,k):
        if t<t0:return None
        u=(t-t0)/.11;q=1+1.0*(1-ease(u))**2;a=np.clip((t-t0)/.05,.2,1);M=cv2.getRotationMatrix2D((w/2,h/2),rot,q);M[:,2]+=[CW/2-w/2,CH/2-h/2];return cv2.warpAffine(s,M,(CW,CH),flags=cv2.INTER_LINEAR)*float(a)
    return f
def holo(seq,lo=.93):
    """seq: (time, sprite name or function of time). hologram: scan lines, a small tear when the page changes"""
    def f(t,k):
        n=None;t1=0
        for a,b in seq:
            if t>=a:n,t1=b,a
        if n is None:return None
        s=P(n(t-t1) if callable(n) else n).copy();h,w=s.shape[:2];y=np.arange(h,dtype=np.float32)[:,None,None];s*=(1-.16*(np.sin(y*1.05+t*22)>.35))*(lo+.07*np.sin(t*31));q=t-t1
        if q<.14:
            r=np.random.default_rng(int(k));o=s.copy()
            for _ in range(7):a=int(r.integers(0,h-40));b=a+int(r.integers(12,90));o[a:b]=np.roll(s[a:b],int(r.integers(-70,70)*(1-q/.14)),axis=1)
            s=o*float(np.clip(q/.05,.25,1))
        return s
    return f
def breath(n,x,y,t0,t1,t2,seed=3,size=1.):
    """a word made of cold breath: gathers t0..t1, is swallowed (crumbles inwards and upwards) t1..t2"""
    S={}
    def g(fr,t,k,u):
        if t<t0 or t>t2:return fr
        if 'n' not in S:
            s=P(n);h,w=s.shape[:2];r=np.random.default_rng(seed);z=0
            for c,a in((9,.5),(24,.8),(70,1.)):z=z+a*cv2.resize(r.normal(0,1,(h//c+2,w//c+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
            z=(z-z.min())/np.ptp(z);S['n']=z;S['yy'],S['xx']=np.mgrid[0:h,0:w].astype(np.float32)
        s=P(n);z=S['n'];h,w=s.shape[:2]
        if t<t1:v=ease((t-t0)/(t1-t0)*1.15);m=np.clip((v*1.25-z)/.25,0,1);b=(1-v)*16+1.2;q=0
        else:q=(t-t1)/(t2-t1);m=np.clip((z-(q*1.3-.15))/.2,0,1);b=1.2+q*20
        dx=(S['n']-.5)*(60*(q if t>=t1 else (1-v)*.8));dy=-q*70*z if t>=t1 else (1-v)*30;o=cv2.remap(s*m[...,None],S['xx']+dx.astype(np.float32),(S['yy']+np.float32(dy)-0).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);o=cv2.GaussianBlur(o,(0,0),float(b));a=.92 if t<t1 else .92*(1-q*.6);return over(fr,o,x,y,float(a),size*(1+.05*np.sin(t*2)*.4))
    return g
GLOW={'2':(255,150,40),'3':(255,150,40),'5':(255,150,40),'7':(255,150,40),'8':(255,150,40),'0':(170,170,180),'-0':(60,120,255)}
def glowcol(n):
    if n in GLOW:return GLOW[n]
    v=int(n);return (90,230,60) if v<70 else (30,140,255) if v<100 else (200,60,255)
class numb:
    """a glowing 3D number that floats above a head. at=(x,y) in key pixels = bottom centre of the number, size = its height in key pixels
    seq: list of (time, number or None, how) with how in '' 'pop' 'glitch' 'die'. follows the tracked face `ann` (place and size)"""
    cut=1
    def __init__(s,at,size,seq,ann=None,blur=0.,a=1.,ph=0.,bob=5.,glow=1.,fol=1.):s.at=np.float32(at);s.size=size;s.seq=seq;s.ann=ann;s.blur=blur;s.a=a;s.ph=ph;s.bob=bob;s.gl=glow;s.fol=fol;s.C={}
    def pos(s,C):
        z=1.;p=s.at*1.875
        if C.c.get('clip') and not C.quick:
            from comp import k2c,c2h,at,trk,feats
            p=c2h(k2c(s.at))
            if s.ann:
                from ann import A as ANN
                if 'T' not in s.C:a=ANN[s.ann];s.C['T']=trk(C.c['clip'],s.ann,a['quad'],feats(a),top=a.get('top',.45));s.C['q']=k2c(a['quad']).astype(np.float32)
                q0=s.C['q'];q=at(s.C['T'],C.p);l=lambda v:(np.linalg.norm(v[1]-v[0])+np.linalg.norm(v[2]-v[3]))/2
                z=float(l(q)/l(q0));z=1+(z-1)*s.fol;p=c2h(q.mean(0)+(k2c(s.at)-q0.mean(0))*z)
        return p,z
    def art(s,n,h):
        k=(n,int(h))
        if k not in s.C:
            i=P('n_'+n);ys=np.where(i[...,3].max(1)>.1)[0];xs=np.where(i[...,3].max(0)>.1)[0];i=i[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];q=h/i.shape[0];i=cv2.resize(i,(max(int(i.shape[1]*q),2),int(h)),interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC);p=int(h*.75)+8;i=cv2.copyMakeBorder(i,p,p,p,p,cv2.BORDER_CONSTANT)
            if s.blur:i=cv2.GaussianBlur(i,(0,0),s.blur)
            g=cv2.GaussianBlur(i[...,3],(0,0),h*.09)*.62+cv2.GaussianBlur(i[...,3],(0,0),h*.24)*.62;s.C[k]=(i,(g[...,None]*np.float32(glowcol(n))).astype(np.float32))
        return s.C[k]
    def __call__(s,fr,t,k,u,C):
        cur=None
        for a,n,how in s.seq:
            if t>=a:cur=(a,n,how)
        if cur is None:return fr
        a0,n,how=cur;q=t-a0;p,z=s.pos(C);A=s.a;m=1.;jx=0.
        if how=='pop':m=.3+.7*back(q/.22);A*=np.clip(q/.05,0,1)
        if how=='glitch' and q<.22:r=np.random.default_rng(int(k)*7+3);jx=float(r.uniform(-22,22));A*=float(r.uniform(.35,1.));m*=float(r.uniform(.9,1.16))
        if how=='die':          # flickers like a dying tube, collapses to a line and is gone
            r=np.random.default_rng(int(k)*5+1)
            if q>.62:return fr
            A*=float(r.uniform(.15,1.)) if q<.42 else 1-(q-.42)/.2;m*=1 if q<.42 else 1-.6*(q-.42)/.2
        if n is None:return fr
        h=s.size*1.875*1.0256*z;i,g=s.art(n,round(h/2)*2);H0,W0=i.shape[:2];y=p[1]-h/2-10*z+s.bob*np.sin(t*2.6+s.ph);x=p[0]+jx;br=(.86+.14*np.sin(t*3.1+s.ph))*s.gl
        if how in('glitch','pop'):br*=1+1.6*np.exp(-q*7)
        X,Y=int(x-W0/2),int(y-H0/2);x0,y0,x1,y1=max(X,0),max(Y,0),min(X+W0,W),min(Y+H0,H)
        if x1<=x0 or y1<=y0:return fr
        R=fr[y0:y1,x0:x1];fr[y0:y1,x0:x1]=R+g[y0-Y:y1-Y,x0-X:x1-X]*(1-np.minimum(R,255)/300)*float(np.clip(br*A,0,2.2));fr=over(fr,i,X,Y,float(np.clip(A,0,1)),float(m))
        if how=='die' and .36<q<.62:    # the last flash
            f=np.exp(-((q-.44)/.05)**2);cv2.ellipse(L:=np.zeros((H//4,W//4),np.float32),(int(x/4),int(y/4)),(int(h*.42),2),0,0,360,1.,-1);L=cv2.GaussianBlur(L,(0,0),2)+cv2.GaussianBlur(L,(0,0),9)*2;fr=fr+cv2.resize(L,(W,H))[...,None]*np.float32([255,220,190])*float(f)
        return fr
def many(pts,seed=5,t0=0.,spread=.5):
    """far crowd: a small number over every distant head, each lights up on its own"""
    r=np.random.default_rng(seed);N=['24','36','52','8','47','5','63','75','7','3','88','203'];o=[]
    for i,(x,y,h) in enumerate(pts):o.append(numb((x,y),h,[(t0+float(r.uniform(0,spread)),N[i%len(N)],'pop')],blur=.7 if h<16 else 0.,ph=float(r.uniform(0,6)),bob=2.,glow=1.25))
    return o
class Shards:
    """a sprite that breaks like glass: Voronoi pieces with a bright edge, thrown out, falling and turning"""
    def __init__(s,spr,n=34,seed=4,c=None):
        h,w=spr.shape[:2];r=np.random.default_rng(seed);ys,xs=np.where(spr[...,3]>.5);i=r.integers(0,len(ys),n);p=np.stack([xs[i],ys[i]],1).astype(np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=(xx[...,None]-p[:,0])**2+(yy[...,None]-p[:,1])**2;o=np.sort(d,2)[...,:2];lab=d.argmin(2);ed=np.exp(-((np.sqrt(o[...,1])-np.sqrt(o[...,0]))/2.2)**2)*spr[...,3];s.o=[];c=np.float32(c if c is not None else (w/2,h/2));s.ed=ed[...,None]
        for j in range(n):
            m=(lab==j);y0=np.where(m.any(1))[0];x0=np.where(m.any(0))[0]
            if not len(y0) or spr[...,3][m].max()<.05:continue
            b=(x0[0],y0[0],x0[-1]+1,y0[-1]+1);q=(spr*m[...,None])[b[1]:b[3],b[0]:b[2]].copy();e=(ed*m)[b[1]:b[3],b[0]:b[2],None];q[...,:3]=q[...,:3]+e*150;ce=np.float32([(b[0]+b[2])/2,(b[1]+b[3])/2]);v=(ce-c)*r.uniform(1.4,3.2)+r.normal(0,90,2);s.o.append((q,ce,v,r.uniform(-7,7),r.uniform(.8,1.5)))
    def draw(s,fr,x,y,t,sc=1.):
        for q,ce,v,w,g in s.o:
            a=t;p=np.float32([x,y])+ce+v*a*np.float32([1,1.])+np.float32([0,-140*a+1500*g*a*a]);h0,w0=q.shape[:2];R=int(np.hypot(h0,w0)/2)+3;X,Y=int(p[0]-R),int(p[1]-R)
            if X>=W or Y>=H or X+2*R<=0 or Y+2*R<=0:continue
            f=np.cos(w*a*1.3);M=cv2.getRotationMatrix2D((w0/2,h0/2),np.degrees(w*a*.45),1.);M[0]*=(.25+.75*abs(f));M[0,2]+=R-w0/2*(.25+.75*abs(f));M[1,2]+=R-h0/2;o=cv2.warpAffine(q,M,(2*R,2*R),flags=cv2.INTER_LINEAR);fr=over(fr,o,X,Y,1.,1.)
        return fr
def endcard(bg='S41',hit=1.05):
    """closing card: 'a city without the number ONE' - and the word ONE breaks like the glass in the next episode"""
    S={}
    def f(t,k,u):
        import fxl
        if 'b' not in S:
            i=cv2.imread(f'{E}e13/ku/{bg}.png').astype(np.float32);i=cv2.GaussianBlur(i,(0,0),13);y=i.mean(2,keepdims=True);S['b']=(y+(i-y)*1.3)*np.float32([.98,.80,.86])*.62+np.float32([34,12,20]);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);S['g']=np.exp(-(((xx-540)/560)**2+((yy-980)/360)**2))[...,None];S['d']=fxl.Dust(90,seed=8,size=(2,8),v=(6,-50),col=(140,190,255),k=.7);S['s']=Shards(P('end_b'))
        q=t-hit;fr=fxl.cam(S['b'],1.05+.05*u);fr=fr+S['g']*np.float32([20,90,190])*(.42 if q<0 else .42*np.exp(-q*3.5)+.10)
        if q>0:fr=fr+S['g']*np.float32([255,225,190])*1.5*float(np.exp(-q*11))
        fr=S['d'].draw(fr,t,.8);v=t/.24;fr=over(fr,P('end_a'),0,int(150+60*(1-ease(v))),float(ease(v)),.92+.08*float(back(v)))
        if q<0:
            v=(t-.26)/.2
            if v>0:
                j=0 if t<hit-.22 else np.sin(t*140)*5;fr=over(fr,P('end_b'),int(j),790,float(np.clip(v,0,1)),float((.5+.5*back(v))*(1+.03*np.sin(t*7))))
        else:
            fr=S['s'].draw(fr,0,790,q)
            if q<.16:fr=fr+P('end_b').shape[0]*0
        v=(q-.30)/.26
        if v>0:fr=over(fr,P('end_c'),0,int(1235+40*(1-ease(v))),float(ease(v)),1.)
        return fr
    return f
def lgrade(g0,t0,to):
    """grade that sinks to `to` (brightness) with less colour after t0"""
    def f(t,u):q=float(ease((t-t0)/.25));d=dict(g0);d['sat']=d.get('sat',1.)*(1-.45*q);d['gain']=(1-(1-to)*q*.6,1-(1-to)*q*.85,1-(1-to)*q);return d
    return f
