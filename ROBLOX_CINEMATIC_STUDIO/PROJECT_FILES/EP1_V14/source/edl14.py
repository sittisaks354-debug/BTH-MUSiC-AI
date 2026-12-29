"""edl14.py : the edit of V14. same story, voices and panels; every picture is now a frame rendered from the 3D scene"""
import os,sys,json,cv2,numpy as np
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx'];os.environ['NOPUP']='1'
import ui,cv2 as _c
_spr=ui.spr;_sc={}
def spr(f,*a,**k):
    """soft shadows of the panels end softly instead of being cut by the edge of the picture"""
    if f not in _sc:
        o=_spr(f,*a,**k).copy();h,w=o.shape[:2];al=o[...,3]/(255. if o[...,3].max()>1.5 else 1.)
        if h>60 and max(al[-1].max(),al[:,0].max(),al[:,-1].max(),al[0].max())>.01:
            n=22;e=np.minimum(np.minimum(np.arange(h),np.arange(h)[::-1])[:,None],np.minimum(np.arange(w),np.arange(w)[::-1])[None]);r=np.clip(e/n,0,1);r=r*r*(3-2*r);so=np.clip((.75-al)/.2,0,1);o=(o*(1-so*(1-r))[...,None]).astype(o.dtype)
        _sc[f]=o
    return _sc[f]
ui.spr=spr
import edl,light,hud,fxl
D=edl.D;FR=os.environ.get('FR','/tmp/claude-0/s/924393148190/scratchpad/v14/fr/')
def base(c):
    def f(t,k,u):
        a=cv2.imread(f'{FR}{c}_{k:03d}.jpg')
        if a is None and os.environ.get('NEAR'):
            j=min([int(x[len(c)+1:-4]) for x in os.listdir(FR) if x.startswith(c+'_0')],key=lambda q:abs(q-k));a=cv2.imread(f'{FR}{c}_{j:03d}.jpg')
        return a.astype(np.float32)
    return f
def marks(c):
    f=f'{FR}{c}_mark.json'
    if not os.path.exists(f):return None
    m=json.load(open(f));return {int(k):{a:(p[0]*1080,p[1]*1920) for a,p in v.items()} for k,v in m.items()}
class Beam:
    """light that breathes out of the open box, tied to the box itself"""
    def __init__(s,c,col=(255,205,60),t0=0.,k=1.):s.c,s.col,s.t0,s.k=c,np.float32(col),t0,k;s.m=0
    def __call__(s,fr,t,k,u):
        if s.m==0:s.m=marks(s.c)
        if not s.m:return fr
        x,y=s.m.get(k) and s.m[k]['box'] or s.m[min(s.m,key=lambda q:abs(q-k))]['box'];a=s.k*np.clip((t-s.t0)/.35,0,1)*(1+.10*np.sin(t*17)+.06*np.sin(t*29));h,w=480,270
        if not hasattr(s,'g'):s.g=np.mgrid[0:h,0:w].astype(np.float32)*4
        dy=(y-s.g[0]);dx=s.g[1]-x;wd=95+np.maximum(dy,0)*.42;g=np.exp(-(dx/wd)**2)*np.exp(-np.maximum(dy,0)/330)*(1/(1+np.exp(-dy/14)));ray=.80+.20*np.sin(np.arctan2(dx,np.maximum(dy,1)+60)*26+t*2.4);g=g*ray*.42+np.exp(-(dx*dx+(dy*1.6)**2)/150**2)*.32;return fr+cv2.resize(g,(1080,1920),interpolation=cv2.INTER_CUBIC)[...,None]*s.col*float(a)*(1-fr/330)
class Strike:
    """lightning drawn fresh for every strike"""
    def __init__(s,at,x=(150,330),y=(-20,900)):s.at,s.x,s.y=at,x,y;s.P={}
    def make(s,i):
        r=np.random.default_rng(40+i);P=[]
        def go(p,q,w,d):
            n=int(max(4,np.hypot(*(np.float64(q)-p))/36));L=np.linspace(p,q,n);L[1:-1]+=r.normal(0,13,(n-2,2));P.append((L,w))
            if d:
                for j in r.integers(2,n-1,3):e=L[j]+np.float64([r.choice([-1,1])*r.uniform(50,120),r.uniform(80,170)]);go(L[j],e,w*.45,d-1)
        x0=r.uniform(*s.x);go(np.float64([x0,s.y[0]]),np.float64([x0+r.uniform(-90,90),s.y[1]]),7.,2);m=np.zeros((1920,1080),np.float32)
        for L,w in P:cv2.polylines(m,[np.int32(L*8)],False,1.,max(1,int(round(w))),cv2.LINE_AA,3)
        q=cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA);g=cv2.GaussianBlur(q,(0,0),4)*2.2+cv2.GaussianBlur(q,(0,0),16)*3.;return m,cv2.resize(g,(1080,1920))
    def __call__(s,fr,t,k,u):
        for i,t0 in enumerate(s.at):
            q=t-t0
            if 0<=q<.42:
                a=float(np.exp(-q*7)*(1 if int(q*30)%3!=1 else .45));m,g=s.P.setdefault(i,None) or s.make(i);s.P[i]=(m,g);sk=np.clip((760-cv2.blur(np.mgrid[0:1920,0:1080][0].astype(np.float32),(1,1)))/200,0,1);sky=(fr.max(2)>-1);fr=fr+g[...,None]*np.float32([255,120,190])*a*.55;fr=fr*(1-m[...,None]*a)+m[...,None]*a*255
        return fr
NIGHT=dict(gam=.94,vig=.10,sat=.92,con=1.06,gain=(.99,1.0,1.02));SUN=dict(sat=1.0,con=1.10,gam=1.10,vig=.10,gain=(1.03,1.0,.985));NEON=dict(sat=.92,con=1.05,gam=.96,vig=.10,gain=(.98,1.035,.985))
for _c,_k in(('A1',.95),('A2',.8),('A3',1.),('A4',.8)):D[_c]['fx']=[('rain',dict(k=_k,near=.9))]
ease=edl.ease
Z=lambda a,b,cy=960,cx=540,**k:(lambda t,u:dict(z=a+(b-a)*float(u*u*(3-2*u)),cx=cx,cy=cy,**k))
CAM=dict(B1=Z(1.0,1.03,900,330),B2=Z(1.0,1.06,800),B3=Z(1.02,1.07,1000),B4=Z(1.02,1.07,900),B5=Z(1.0,1.08,950),B6=lambda t,u:dict(z=1.03+.02*u,rot=.7*np.sin(t*3.9-.8),cy=1000),B7=Z(1.0,1.10,860))
for c in edl.ORDER:
    d=D[c];d.update(base=base(c),clip0=d.get('clip'),clip=None,faces=[],locks=[],under=[]);d.pop('still',None);d['cam']=CAM.get(c);d['grade']=NIGHT if c[0]=='A' else SUN if c[0]=='B' else NEON
D['A1']['under']=[Beam('A1',t0=.05,k=.45)];D['A4']['under']=[Strike([.17,1.30],x=(90,210),y=(-20,640)),Beam('A4',k=.38,t0=.2),light.Sparks((800,860),n=45,R=620,seed=6,col=(255,150,230),v=.9)]+[g for g in [edl.Title()]]
D['C1']['under']=[light.Streaks(n=26,vp=(560,860),keep=(540,980,330,760),k=.40,v=1.4)]
D['C1']['fx']=[('rain',dict(k=.55,near=.7))];D['C2']['fx']=[('rain',dict(k=.42,near=.6))]
for q in edl.SFX:
    r=[c for c in edl.ORDER if D[c]['t0']-.7<=q['t']]
    for c,f,o,n in(('B3','box2',.26,.34),('B4','box1',.26,.38),('B5','bag',.75,1.46)):
        if q['f']==f and abs(q['t']-(D[c]['t0']+o))<.012:q['t']=D[c]['t0']+n

D['A4']['shake']=[(.17,15)]
D['B5']['top']=[g for g in D['B5']['top'][:1]]+[hud.pop('pl_bag',60,330,1.55,2.75,rise=30)]
for _v in edl.V:
    if _v['id']=='02':_v['bus']='dlg';_v['g']=1.5      # the customer now stands on the stairs, he is not on the phone any more
