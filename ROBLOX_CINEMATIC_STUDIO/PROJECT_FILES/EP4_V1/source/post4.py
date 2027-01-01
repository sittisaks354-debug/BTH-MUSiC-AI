"""EP.4 finishing in the V18 look: one real frame per film frame, enlarged once, V18 tone, signs. post4.py shot [still seconds ...]"""
import cv2,numpy as np,subprocess,sys,os,glob
B='/tmp/claude-0/s/924393148190/scratchpad/ep04/';sys.path.insert(0,B);from edl4 import *
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;U='ui4/';FR=os.environ.get('FR','/dev/shm/fr4/')
HALL='gate nine count hook note door open step hand'.split();NIGHT=()   # HALL = the stone hall
GLOOM='help rule'.split()
sid=sys.argv[1];still=[float(x) for x in sys.argv[2:]];dur=DUR[sid];T0=ST[sid];n=N30(sid);R=np.random.default_rng(sum(map(ord,sid)));yy,xx=np.mgrid[0:H,0:W].astype('f4')
vig=1-.22*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
F_=sorted(glob.glob(FR+f'{sid}_???.webp'));KS=[int(x[-8:-5]) for x in F_];cs=[0]+INS.get(sid,[])
seg=lambda k:sum(k/30>=c-1e-9 for c in cs[1:])
def raw(k):
    if still:k=min(KS,key=lambda q:(seg(q)!=seg(k),abs(q-k)))
    im=cv2.resize(cv2.imread(FR+f'{sid}_{min(k,KS[-1]):03d}.webp'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255;b=cv2.GaussianBlur(im,(0,0),1.5);return np.clip(im+.75*np.clip(im-b,-.07,.07),0,1)
# ---- one tone per camera, measured once: V18 blacks, whites, brightness and neutral balance
G={}
TB=.445 if sid not in HALL else .435
def tone(im,p):
    lo,hi,gm,gb,gr=p;im=np.clip((im-lo)/(hi-lo),0,1.25);im=np.where(im>.9,.9+(1-np.exp(-(im-.9)/.12))*.12,im)**gm;return im*np.array((gb,1,gr),'f4')
def learn():
    for c in range(len(cs)):
        K=[k for k in KS if seg(k)==c]
        if not K:continue
        S=[cv2.resize(cv2.imread(FR+f'{sid}_{k:03d}.webp'),(270,480),interpolation=cv2.INTER_AREA).astype('f4')/255 for k in [K[int(i)] for i in np.linspace(0,len(K)-1,6)]];A=np.stack(S);L=A.mean(3);a,b=np.percentile(L,5),np.percentile(L,95);ta,tb=(.085,WT.get(sid,.90)) if sid not in NIGHT else (.08,WT.get(sid,.76))
        a2=a+(ta-a)*.6 if a>ta else a;b2=b+np.clip((tb-b)*.75,-.03,.10);s=(b-a)/(b2-a2);lo=a-a2*s;hi=lo+s;p=[lo,hi,1,1,1]
        best=min(np.arange(.80,1.22,.02),key=lambda g:abs(float((tone(A,[lo,hi,g,1,1])*.965).mean())-TB));p[2]=best;X=tone(A,p);rb=float((X[...,2]-X[...,0]).mean());m=float(X.mean());w=np.clip(((rb-.060)*.60 if rb>.06 else (rb-.010)*.55 if rb<.010 else 0)/(2*m+1e-3),-.060,.085);p[3]=1+w;p[4]=1-w*.8;G[c]=p
        X=tone(A,p);print(sid,c,'black %.2f white %.2f'%(a,b),'gamma %.2f'%best,'balance %.3f'%w,'-> mean %.3f R-B %.3f'%(X.mean()*.965,(X[...,2]-X[...,0]).mean()))
def rays(im,cx,cy,g,tint,th=.62):
    s=cv2.resize(np.clip(im-th,0,1),(270,480),interpolation=cv2.INTER_AREA);a=s.copy()
    for k in range(5):
        z=1+.045*2**k;M=np.array([[z,0,cx/4*(1-z)],[0,z,cy/4*(1-z)]],'f4');a=.5*a+.5*cv2.warpAffine(a,M,(270,480),borderMode=cv2.BORDER_CONSTANT)
    return cv2.resize(cv2.GaussianBlur(a,(0,0),1.5),(W,H))*g*np.array(tint,'f4')
UIs=[];ui=lambda *a:UIs.append(a);rd_=lambda q:cv2.imread(B+U+q+'.png',-1);LT=lambda q,a,b,y=110:ui(q,a,b,40+rd_(q).shape[1]/2,y,'f')
SIGN=dict(load=[('title',-9,1.50,540,265,'z'),('w1',1.02,1.62,300,560,'x'),('L','c1',1.62,9)],goal=[('L','c3',.10,1.9),('m1',2.55,9,540,1515,'p')],want=[('m1',-9,.10,540,1515,'o')],fork=[('L','c2',.10,1.5),('w4',2.04,2.62,330,620,'x')],swarm=[('L','c4',.10,1.7)],
 bash=[('w2',.64,1.20,300,620,'x')],king=[('L','c8',1.78,9)],gulp=[('w5',1.14,1.75,780,560,'x')],sniff=[('L','c9',.10,1.7)],pop=[('w3',.50,1.22,540,520,'x')],proud=[('m3',2.05,9,415,212,'q')],gate=[('L','c5',.15,2.3)],nine=[('L','c6',.20,2.4)],hand=[('next',3.95,9,540,300,'z')])
for s_ in SIGN.get(sid,[]):
    if s_[0]=='L':LT(*s_[1:])
    else:ui(*s_)
PNG={q[0]:rd_(q[0]).astype('f4')/255 for q in UIs}
SPC=(1,.90,.74) if sid in HALL else (.72,1,.94)
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(14,60),R.uniform(1.2,3.4),R.uniform(0,6)) for _ in range(26)]
HITS=dict(load=[(1.0,30)],fork=[(2.02,30)],cute=[(.55,5),(1.22,8)],swarm=[(1.0,5)],bash=[(.62,18),(1.72,26)],spell=[(2.22,26)],king=[(.74,34),(1.75,8),(2.17,8),(2.59,8)],gulp=[(1.12,26)],sniff=[(1.45,6)],pull=[(1.45,14)],idea=[(1.62,26)],deliver=[(2.08,10)],taste=[(2.24,16)],pop=[(.46,44)],swap=[(.34,6),(2.80,8)],proud=[(3.1,8)],shard=[(2.02,10)],lastrun=[(2.72,22)],hook=[(.92,8)],note=[(1.52,7)],door=[(3.1,6)],open=[(.15,10),(1.2,6)],step=[(.45,4),(.75,4),(1.05,4)],hand=[(3.95,10)])
PUSH=dict(ask=(.016,.50));WT={}   # WT: a lower white for shots with a face close to the key light
FL=dict(spell=[(2.22,.30)],pop=[(.46,.45)],hand=[(3.95,.14)]).get(sid,[])
exec(open(B+'tune4.py').read()) if os.path.exists(B+'tune4.py') else None
def blit(im,P,cx,cy,sc=1,al=1,an=0):
    h,w=P.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,sc);s_=int(np.ceil(max(h,w)*sc*1.25))+4;M[0,2]+=s_/2-w/2;M[1,2]+=s_/2-h/2;Q=cv2.warpAffine(P,M,(s_,s_),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR);X=int(round(cx-s_/2));Y=int(round(cy-s_/2));x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+s_),min(H,Y+s_)
    if x1<=x0 or y1<=y0:return
    q=Q[y0-Y:y1-Y,x0-X:x1-X];A=q[...,3:]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-A)+q[...,:3]*A
# ---- the mushroom that everyone is racing: no digits, its light only runs down
CD=[(ST['goal']+2.55,1.0),(ST['want'],.97),(ST['dim'],.88),(ST['swarm'],.72),(ST['king'],.60),(ST['help'],.50),(ST['sniff'],.44),(ST['idea'],.37),(ST['taste'],.30),(ST['swap'],.24),(ST['flask'],.18),(ST['ask'],.14),(ST['lastrun'],.09),(ST['lastrun']+2.6,.0)]
HX={**{k:(975,250) for k in list(DUR)[list(DUR).index('goal'):list(DUR).index('gate')]},**globals().get('HPOS',{})}
HB={q:rd_(q).astype('f4')/255 for q in('hb','hm','hd','hg')} if HX.get(sid) else None
def hud(im,g):
    f=min(1,(g-CD[0][0])/.25);f=min(f,(ST['gate']-g)/.25)
    if f<=0:return
    p=float(np.interp(g,*zip(*CD)));cx,cy=HX[sid];blit(im,HB['hb'],cx,cy,1,f);k=.5+.5*np.sin(g*3);fl=1 if p>.3 else .72+.28*np.sin(g*23)*np.sin(g*9.7)
    blit(im,HB['hd'],cx,cy+18,1,f);m=HB['hm'].copy();c_=int(34+166*(1-p));m[:max(0,c_-6)]=0;m[max(0,c_-6):c_]*=np.linspace(0,1,c_-max(0,c_-6))[:,None,None];blit(im,HB['hg'],cx,cy+3,.9+.1*k,f*fl*min(1,.15+p*.9));blit(im,m,cx,cy+18,1,f*fl)
    if p<.34:q=.5+.5*np.sin(g*7);cv2.rectangle(im,(cx-69,cy-134),(cx+69,cy+134),(float(.25),float(.3),1.0),2+int(4*q),cv2.LINE_AA)
def frame(k):
    t=k/FPS;g=T0+t;c=seg(k);im=tone(raw(k),G[c if c in G else min(G)]);sh=sum(a*np.exp(-(t-t0)*8) for t0,a in HITS.get(sid,[]) if t>=t0);z=1.022;cx_=W*.5;cy_=H*.5
    if sid in PUSH:
        for c_,v_ in (PUSH[sid].items() if isinstance(PUSH[sid],dict) else {c:PUSH[sid]}.items()):
            if c_==c:z+=v_[0]*(t-cs[c]);cx_=W*v_[1]
    hx=.6*(4*np.sin(g*1.7)+2.2*np.sin(g*3.9+1))+sh*np.sin(g*47)*.6;hy=.6*(3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3))+sh*np.sin(g*53+1)*.6
    im=cv2.warpAffine(im,np.array([[z,0,cx_*(1-z)+hx],[0,z,cy_*(1-z)+hy]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if sid in HALL:im=im+rays(im,W*.50,-60,.09,(1.0,.97,.95),.78)
    elif sid not in GLOOM:im=im+rays(im,W*.80,-80,.10,(1.0,1.02,.90),.78)
    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.05
    if sid=='hand' and t>dur-.30:im=im*(1-((t-dur+.30)/.30)**2*.85)
    if sid=='pop' and .46<=t<1.25:q_=np.hypot(xx-540,(yy-900)*.9);r_=(t-.46)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-.46)/.7)*.45)[...,None]*np.array((1,.62,.85),'f4')
    for t0,a_ in FL:
        if t0<=t<t0+.22:im=im+a_*(1-(t-t0)/.22)**2
    im=(im*vig).copy()
    for sx,sy,sv,sr,sp in SP:
        Yp=(sy-g*sv)%(H+80)-40;Xp=(sx+40*np.sin(g*.9+sp))%W;br=(.5+.5*np.sin(g*3+sp))*.26;bx=int(sr*4);x0,x1,y0,y1=int(max(0,Xp-bx)),int(min(W,Xp+bx)),int(max(0,Yp-bx)),int(min(H,Yp+bx))
        if x1>x0 and y1>y0:d2=(xx[y0:y1,x0:x1]-Xp)**2+(yy[y0:y1,x0:x1]-Yp)**2;im[y0:y1,x0:x1]+=(np.exp(-d2/(sr*sr*.35))*.8+np.exp(-d2/(sr*sr*3))*.2)[...,None]*br*np.array(SPC[::-1],'f4')
    N_=np.random.default_rng(k+round(T0*1000)).standard_normal((H//2,W//2)).astype('f4');im=im+cv2.resize(N_,(W,H))[...,None]*.010
    if HB:hud(im,g)
    for nm,a_,b_,ux,uy,en in UIs:
        if not a_<=t<b_:continue
        P=PNG[nm];u=min(1,(t-a_)/.28);u=1-(1-u)**3;al=1;sc=1;an=0
        if en in'zfpq':al=min(1,(t-a_)/.15,(b_-t)/.15)
        if en=='o':al=min(1,(b_-t)/.2)
        if en=='z':sc=1.18-.18*u+.02*min(3,max(0,t-a_)) if a_>=0 else 1+.02*t
        if en=='p':sc=.86+.14*u
        if en=='q':sc=.80*(.86+.14*u)
        if en=='x':e_=t-a_;sc=(.35+.65*min(1,e_/.08))*(1+.28*np.exp(-e_*14)*np.cos(e_*38))+.10*e_;al=min(1,(b_-t)/.14);an=5*np.exp(-e_*7)*np.sin(e_*40)
        blit(im,P,ux,uy,sc,max(0,al),an)
    return im
if __name__=='__main__':
    learn()
    if still:
        for s in still:cv2.imwrite(B+f'q/st/{sid}_{s:.2f}.jpg',np.clip(frame(min(n-1,round(s*30)))*255,0,255).astype('u1'),[1,93])
        sys.exit()
    SEG='/dev/shm/ep4seg/';os.makedirs(SEG,exist_ok=True);o=SEG+f'{sid}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print('seg',sid,n,flush=True)
