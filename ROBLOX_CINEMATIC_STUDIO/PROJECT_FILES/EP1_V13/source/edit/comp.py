"""comp.py cut [cut ...] : one mp4 per cut (HD frames + living faces + locked real text + real-time effects + grade + graphics), exact 30 fps
--still k writes frame k of every cut as jpg instead"""
import os,sys,cv2,time,json,subprocess,numpy as np
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx'];os.environ.setdefault('TH','4')
import fin,fxl,vis
from fxl import W,H,sprite,over
import plane
from live import Live
from ann import A as ANN
import edl
CP=E+'e13/';RAW=bool(os.environ.get('RAW'))      # RAW=1: fast look at everything on the plain clip frames, before the HD step
from geo import k2c,c2h
def trk(clip,name,quad,feats=(),**k):
    f=f"{CP}trk/{clip}_{name}{'_raw' if RAW else ''}.npy";os.makedirs(CP+'trk',exist_ok=True)
    if os.path.exists(f):return np.load(f)
    F=fin.load(clip);h=[(*k2c([a,b],clip),*k2c([c,d],clip)) for a,b,c,d in feats];P,cc=plane.track(F,k2c(quad,clip),h,**k);np.save(f,P);print('track',clip,name,'match min',round(float(cc.min()),3),'mean',round(float(cc.mean()),3),flush=True);return P
def feats(a):
    l=a.get('lash',7);o=[(x0,y0-l,x1,y1) for x0,y0,x1,y1 in a.get('eyes',[])]
    if 'mouth' in a:m=np.float32(a['mouth']);o.append((m[:,0].min()-1,m[:,1].min()-1,m[:,0].max()+1,m[:,1].max()+1))
    return o
def at(P,p):
    i=int(np.floor(p));j=min(i+1,len(P)-1);t=p-i;return P[i]*(1-t)+P[j]*t
def ease(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def pop(u,o=1.7):
    """0..1 -> overshoot"""
    u=np.clip(u,0,1)-1;return 1+(o+1)*u**3+o*u**2
_ku={}
def KU(n):
    if n not in _ku:
        _ku[n]=cv2.imread(f'{CP}ku/{n}.png')
        if _ku[n] is None and RAW:_ku[n]=cv2.resize(cv2.imread(f'{E}v13/o/{n}.png'),(W,H),interpolation=cv2.INTER_CUBIC)
    return _ku[n]
class Cut:
    def __init__(s,c,quick=False):
        quick=quick or RAW;s.c=c;s.n=c['n'];s.t0=c['t0'];s.quick=quick;pic=c['clip'].split('_')[0] if c.get('clip') else None;s.pic=pic
        if c.get('clip'):
            fc=dict(clip=c['clip'],n=s.n,start=c.get('start',0),rate=c.get('rate',.8),pp=c.get('pp',1),match=c.get('match',1.),det=c.get('det',0.))
            s.P=fin.pos(fc,len([f for f in os.listdir(f"{CP}v/{c['clip']}") if f.endswith('.png')]))
            s.lk=__import__('lock').Lock(c['clip'],c.get('lock',1.),c.get('detail',0.)) if not quick and c.get('lock',1.) else None
            if not quick:_,s.files=fin.frames(fc,f"{CP}fin/{c['clip']}",pre=c.get('pre',1.))
        s.still=__import__('still').Still(c['clip'],KU(c['still'].get('bg',pic)),**{q:v for q,v in c['still'].items() if q!='bg'}) if c.get('still') and not quick else None
        if s.still and s.still.ride:
            a=ANN[s.still.ride.get('ann',pic)];s.still.T=trk(c['clip'],s.still.ride.get('ann',pic),a['quad'],feats(a),top=a.get('top',.45));s.still.q=a['quad']
        s.faces=[]
        for f in c.get('faces',[]):
            a=ANN[f.get('ann',pic)];L=Live(KU(pic),a);T=trk(c['clip'],f.get('ann',pic),a['quad'],feats(a),top=a.get('top',.45));n=s.n;o=np.zeros(n);w=np.ones(n)
            for vid,off in f.get('talk',[]):
                m=vis.mouth(edl.vf(vid),fps=30,gain=f.get('gain',1.));i=int(round(off*30))   # off may be negative: the line began in the cut before
                for k in range(len(m['o'])):
                    if 0<=i+k<n:o[i+k]=m['o'][k];w[i+k]=m['w'][k]
            b=1-vis.blinks(n,30,seed=f.get('seed',s.n),avoid=f.get('noblink',()))
            for x0,x1 in f.get('shut',[]):b[x0:x1]=1
            s.faces.append((L,T,o,w,b,f))
        s.locks=[]
        for l in c.get('locks',[]):
            on=l.get('on')
            if on:      # any four points on (or in front of) a tracked face plane, moved by the same homography
                a=ANN[on];B=trk(c['clip'],on,a['quad'],feats(a),top=a.get('top',.45));q0=k2c(a['quad'],c['clip']);ql=k2c(l['quad'],c['clip'])[None];T=np.stack([cv2.perspectiveTransform(ql,cv2.getPerspectiveTransform(np.float32(q0),np.float32(b)))[0] for b in B])
            else:T=trk(c['clip'],l['name'],l['quad'],l.get('feats',()),top=0.,**l.get('tk',{})) if not l.get('still') else None
            s.locks.append((l,T))
        s.fx=[(x[0],x[1] if len(x)>1 else {}) for x in c.get('fx',[])];s.st={}
        for i,(k,a) in enumerate(s.fx):
            b={q:v for q,v in a.items() if q not in('k','t')}
            if k in('splash','dust','petals','cubes'):s.st[i]=dict(splash=fxl.Splash,dust=fxl.Dust,petals=fxl.Petals,cubes=fxl.Cubes)[k](**b)
    def look(s,f,k,e):
        """where the eyes look: small quick jumps of the gaze that every living eye makes, plus the look asked for in the edit"""
        if '_g' not in f:
            r=np.random.default_rng(f.get('seed',1)+77);G=np.zeros((s.n,2),np.float32);k0=0;p=np.zeros(2)
            while k0<s.n:
                q=r.uniform(-1,1,2)*np.float32([.20,.16])*f.get('sac',1.)
                for j in range(k0,s.n):v=min((j-k0+1)/3,1);G[j]=p*(1-v)+q*v
                p=q;k0+=int(r.uniform(12,30))
            f['_g']=G
        a=e.get('g',f.get('g',(0.,0.,1.)));a=(tuple(a)+(1.,))[:3];return (float(np.clip(a[0]+f['_g'][k][0],-1,1)),float(np.clip(a[1]+f['_g'][k][1],-1,1)),float(a[2]))
    def lock(s,fr,l,T,p,k):
        """real text or a phone screen fixed to a moving flat surface"""
        q=c2h(at(T,p),s.c['clip']) if T is not None else np.float32(l['quad'])*1.875
        if l.get('inner'):q=cv2.perspectiveTransform(np.float32(l['inner'])[None],cv2.getPerspectiveTransform(np.float32(l['quad']),np.float32(q)))[0]   # the glass inside the tracked body
        if l.get('tex')=='ku':
            if 'T' not in l:
                a=np.float32(l['quad'])*1.875;w=int(max(np.linalg.norm(a[1]-a[0]),np.linalg.norm(a[2]-a[3])));h=int(max(np.linalg.norm(a[3]-a[0]),np.linalg.norm(a[2]-a[1])));X=cv2.warpPerspective(KU(s.pic),cv2.getPerspectiveTransform(a,np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC).astype(np.float32);m=np.zeros((h,w),np.float32);i=max(int(min(w,h)*l.get('in',.04)),2);m[i:-i,i:-i]=1;m=cv2.GaussianBlur(m,(0,0),i*.45);l['T']=np.dstack([X*m[...,None],m])
            t=l['T']
        else:t=l['draw'](k/30.,k)         # premultiplied BGRA float picture of the surface, or None
        if t is None:return fr
        if l.get('r'):      # round corners of the screen (and its camera notch) in the pixels of the drawing
            if l.get('_rs')!=t.shape[:2]:
                h,w=t.shape[:2];r=int(l['r']*4);m=np.zeros((h*4,w*4),np.uint8);cv2.rectangle(m,(r,0),(w*4-r,h*4),255,-1);cv2.rectangle(m,(0,r),(w*4,h*4-r),255,-1);[cv2.circle(m,(x,y),r,255,-1) for x in(r,w*4-r) for y in(r,h*4-r)];m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255;v=np.ones((h,w,1),np.float32)
                if l.get('notch'):
                    q0=np.zeros((h*4,w*4),np.uint8);nw,nh=[int(z*4) for z in l['notch']];x0=w*2-nw//2;c0=nh//2;cv2.rectangle(q0,(x0+c0,-nh),(x0+nw-c0,nh),255,-1);cv2.rectangle(q0,(x0,-nh),(x0+nw,nh-c0),255,-1);[cv2.circle(q0,(x,nh-c0),c0,255,-1) for x in(x0+c0,x0+nw-c0)];v=1-cv2.resize(q0,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255*np.float32([.97,.97,.97,0])
                l['_rm'],l['_rv'],l['_rs']=m,v,t.shape[:2]
            t=t*l['_rm']*l['_rv']
        h,w=t.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q);x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-2,0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+2,[W,H]);D=np.float32([[1,0,-x0],[0,1,-y0],[0,0,1]]);r=w/max(np.linalg.norm(q[1]-q[0]),1)
        if r>1.3:t=cv2.GaussianBlur(t,(0,0),r*.42)
        o=cv2.warpPerspective(t,D@M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR)
        if l.get('blur'):o=cv2.GaussianBlur(o,(0,0),l['blur'])
        R=fr[y0:y1,x0:x1];o=o*float(np.clip((l['until']-p)/5,0,1)) if 'until' in l else o;a=o[...,3:]
        if l.get('mode')=='ink':                # printed on paper: takes the light of the paper
            c=o[...,:3]/np.maximum(a,1e-3);li=np.clip(cv2.GaussianBlur(R,(0,0),9)/235.,.05,1.2);sp=np.clip(R-cv2.GaussianBlur(R,(0,0),7)-7,0,120);fr[y0:y1,x0:x1]=R*(1-a)+(c*li+sp)*a   # drops keep their sparkle on the print
        elif l.get('tex')=='ku':                 # the key picture's own surface, in the light of this moment
            c=o[...,:3];sg=max(min(o.shape[:2])*.16,5);n=cv2.GaussianBlur(R*a,(0,0),sg)+2;d=cv2.GaussianBlur(c*a,(0,0),sg)+2 if 'until' in l else cv2.GaussianBlur(c,(0,0),sg)+2;L=np.clip(n/d,.35,1.7);fr[y0:y1,x0:x1]=R*(1-a)+c*L
        elif l.get('mode')=='add':fr[y0:y1,x0:x1]=R+o[...,:3]*(1-R/330)
        else:fr[y0:y1,x0:x1]=R*(1-a)+o[...,:3]
        return fr
    def frame(s,k):
        c=s.c;t=k/30.;T=s.t0+t;n=s.n;u=k/max(n-1,1)
        if c.get('base'):fr=c['base'](t,k,u)
        elif RAW:p=s.P[k];fr=cv2.resize(cv2.imread(f"{CP}v/{c['clip']}/{int(round(p)):03d}.png"),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        elif s.quick:fr=cv2.resize(KU(s.pic),(W,H)).astype(np.float32);p=0
        else:
            p=s.P[k];fr=cv2.imread(s.files[k]).astype(np.float32);fr=s.lk(fr) if s.lk else fr;fr=s.still.put(fr,p) if s.still else fr
        if c.get('clip'):
            for l,Tq in s.locks:
                if p<=l.get('until',1e9) and not l.get('over'):fr=s.lock(fr,l,Tq,p,k)
            for L,Tq,o,w,b,f in s.faces:
                if f.get('lit'):        # a soft light on the face, like the key light a film crew would add
                    Q=c2h(at(Tq,p),c['clip']);c0=Q.mean(0);R=np.linalg.norm(Q[1]-Q[0])*.86
                    if not hasattr(s,'gy'):s.gy,s.gx=np.mgrid[0:H//4,0:W//4].astype(np.float32)*4
                    g=np.exp(-(((s.gx-c0[0])/R)**2+((s.gy-c0[1]-R*.05)/(R*1.05))**2)**1.5);g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*f['lit'];fr=fr*(1+g*np.float32(f.get('litc',(.86,1.,1.12))))
                e=f.get('exp',lambda t:{})(t);fr=L.put(fr,c2h(at(Tq,p),c['clip']),L.plate(o=float(o[k]),w=float(w[k]),b=float(max(b[k],e.get('b',0))),c=e.get('c',f.get('c',0.)),own=None,g=s.look(f,k,e)),b=float(max(b[k],e.get('b',0))))
        if c.get('clip'):
            for l,Tq in s.locks:
                if p<=l.get('until',1e9) and l.get('over'):fr=s.lock(fr,l,Tq,p,k)
            s.p=p
        for g in c.get('under',[]):fr=g(fr,t,k,u,s) if getattr(g,'cut',0) else g(fr,t,k,u)
        for i,(q,a) in enumerate(s.fx):
            kk=a.get('k',1.);kk=kk(t) if callable(kk) else kk
            if kk<=0:continue
            if q=='rain':fr=fxl.rain(fr,T,kk,**{x:v for x,v in a.items() if x!='k'})
            elif q in('splash','dust','petals'):fr=s.st[i].draw(fr,T,kk)
            elif q=='cubes':fr=s.st[i].draw(fr,t-a.get('t',0),kk)
        z=c.get('cam');z=z(t,u) if callable(z) else (dict(z=z[0]+(z[1]-z[0])*(u if len(z)<3 else ease(u))) if z else {})
        sh=0
        for a,d in c.get('shake',[]):
            if t>=a:sh+=d*np.exp(-(t-a)*7.5)*(1 if t-a<.7 else 0)
        if sh>.2:z=dict(z);z['z']=z.get('z',1.)+sh*.0011;z['dx']=z.get('dx',0)+sh*np.sin(t*61+1);z['dy']=z.get('dy',0)+sh*np.cos(t*53)*.8;z['rot']=z.get('rot',0)+sh*.02*np.sin(t*47)
        if z:fr=fxl.cam(fr,**z)
        ex=1.
        for a,d,v in c.get('flash',[]):
            if t>=a:ex+=v*np.exp(-(t-a)/d)
        if ex!=1.:fr=fr*ex+(ex-1)*np.float32([26,14,18])
        ch=sh*.5+c.get('chroma',0.);fr=fxl.chroma(fr,ch) if ch>.3 else fr
        b=c.get('bloom',(.20,175));fr=fxl.bloom(fr,*b) if b else fr
        gd=c.get('grade',{});gd=gd(t,u) if callable(gd) else gd;fr=fxl.grade(fr,**gd)
        tr=c.get('tin');q=c.get('tout')
        if tr and tr[0]=='whip' and k<5:fr=fxl.whip(fr,(1-k/5)**1.5,-tr[1])
        if q and q[0]=='whip' and k>=n-5:fr=fxl.whip(fr,((k-n+6)/5)**1.5,q[1])
        if tr and tr[0]=='black':fr=fr*ease(t/tr[1])
        if q and q[0]=='black':fr=fr*ease((n-1-k)/30/q[1])
        if tr and tr[0]=='white':a=np.exp(-t/tr[1]);fr=fr*(1-a)+250*a
        for g in c.get('top',[]):fr=g(fr,t,k,u)
        for g in edl.captions(T):fr=over(fr,*g)
        return np.uint8(np.clip(fr,0,255))
def main():
    a=sys.argv[1:];st=None
    if '--still' in a:i=a.index('--still');st=[float(x) for x in a[i+1].split(',')];a=a[:i]+a[i+2:]
    quick='--quick' in a;a=[x for x in a if x!='--quick'];os.makedirs(CP+'seg',exist_ok=True);os.makedirs(CP+'prev',exist_ok=True)
    for n in a:
        t=time.time();C=Cut(edl.D[n],quick)
        if st:
            for q in st:k=int(q*(C.n-1)) if q<=1 else int(q);cv2.imwrite(f"{CP}{'prev' if RAW else 'seg'}/{n}_{k:03d}.jpg",C.frame(k),[1,93])
            print(n,'stills',round(time.time()-t,1));continue
        f=f"{CP}{'prev' if RAW else 'seg'}/{n}.mp4";w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-x264-params','threads=2','-r','30',f+'.tmp.mp4'],stdin=subprocess.PIPE)
        for k in range(C.n):w.stdin.write(C.frame(k).tobytes())
        w.stdin.close()
        if w.wait():raise SystemExit('ffmpeg failed '+n)
        os.replace(f+'.tmp.mp4',f);print(n,C.n,'frames',round(time.time()-t,1),'s',flush=True)
if __name__=='__main__':cv2.setNumThreads(int(os.environ['TH']));main()
