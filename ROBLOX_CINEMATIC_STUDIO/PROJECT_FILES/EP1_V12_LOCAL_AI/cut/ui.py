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
        d=f'{E}e1/v/{clip}/'
        if clip not in _V:_V[clip]=len([f for f in os.listdir(d) if f.endswith('.png')]) if os.path.isdir(d) else 0
        n=_V[clip];kp=clip.split('_')[0]
        if n:p=start+k*rate;q=p%(2*(n-1));q=2*(n-1)-q if q>n-1 else q;I=cv2.imread(f'{d}{int(round(q)):03d}.png')
        else:I=cv2.resize(cv2.imread(f'{E}e1/ku/{kp}.png'),(480,853))[10:842]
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
