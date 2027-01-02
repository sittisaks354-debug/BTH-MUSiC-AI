"""EP.5 finishing in the V18 look: one real frame per film frame, enlarged once, V18 tone, signs. post4.py shot [still seconds ...]"""
import cv2,numpy as np,subprocess,sys,os,glob
B='/tmp/claude-0/s/924393148190/scratchpad/ep05/';sys.path.insert(0,B);from edl05 import *
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;U='ui5/';FR=os.environ.get('FR','/dev/shm/fr5/')
HALL='done price fee trail thud back wrong half noread voice take nine catch ask thanks squeeze letgo'.split();NIGHT='land eyes ting'.split()   # HALL = the golden ring
GLOOM='fall why shout land eyes ting drop'.split()
sid=sys.argv[1];still=[float(x) for x in sys.argv[2:]];dur=DUR[sid];T0=ST[sid];n=N30(sid);R=np.random.default_rng(sum(map(ord,sid)));yy,xx=np.mgrid[0:H,0:W].astype('f4')
vig=1-.22*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
F_=sorted(glob.glob(FR+f'{sid}_???.webp'));KS=[int(x[-8:-5]) for x in F_];cs=[0]+INS.get(sid,[])
seg=lambda k:sum(k/30>=c-1e-9 for c in cs[1:])
def raw(k):
    if still:k=min(KS,key=lambda q:(seg(q)!=seg(k),abs(q-k)))
    im=cv2.resize(cv2.imread(FR+f'{sid}_{min(k,KS[-1]):03d}.webp'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255;b=cv2.GaussianBlur(im,(0,0),1.5);return np.clip(im+.75*np.clip(im-b,-.07,.07),0,1)
# ---- one tone per camera, measured once: V18 blacks, whites, brightness and neutral balance
G={}
TB=.40 if sid in NIGHT else .435 if sid in HALL else .445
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
SIGN=dict(rope=[('title',-9,1.62,540,300,'z')],goal=[('L','c1',.10,1.66),('m1',2.10,9,540,1560,'p')],tie=[('m1',-9,.08,540,1560,'o')],tread=[('w1',2.00,2.56,800,640,'x')],drop=[('w2',.32,.90,780,560,'x')],rule=[('m2',2.62,9,540,1590,'p')],pan=[('m2',-9,.45,540,1590,'o')],
 gride=[('L','d1',.15,3.1)],sride=[('L','d2',.10,2.5)],lride=[('L','d3',.10,2.35)],aride=[('L','d4',.10,2.4)],dash=[('w3',.42,1.10,290,655,'x')],leap=[('L','c2',1.62,9)],done=[('m3',2.10,9,415,212,'q')],thud=[('w2',.62,1.20,800,1050,'x')],nine=[('w4',.66,1.28,330,1240,'x')],
 land=[('w5',.44,1.00,300,700,'x'),('L','c3',1.05,9)],eyes=[('L','c3',-9,.9)],ting=[('L','c4',.85,2.55),('next',2.85,9,540,300,'z')])
for s_ in SIGN.get(sid,[]):
    if s_[0]=='L':LT(*s_[1:])
    else:ui(*s_)
PNG={q[0]:rd_(q[0]).astype('f4')/255 for q in UIs}
SPC=(1,.90,.74) if sid in HALL else (.82,.84,1)
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(14,60),R.uniform(1.2,3.4),R.uniform(0,6)) for _ in range(26)]
HITS=dict(rope=[(1.95,5)],tie=[(.60,4),(1.25,4),(1.88,9)],tread=[(1.05,4),(1.98,10)],drop=[(.30,34)],haul=[(1.50,9)],rule=[(.52,14)],pan=[(.74,8)],dash=[(.5,10),(1.1,10),(1.7,12),(2.3,12),(2.9,12)],leap=[(.62,14),(1.50,30)],price=[(.95,16)],thud=[(.62,40)],noread=[(.20,10)],voice=[(.18,8)],nine=[(.54,20),(1.50,34)],catch=[(.02,16)],squeeze=[(.34,4),(.80,4),(1.26,4)],letgo=[(1.14,12)],shout=[(.80,44)],land=[(.42,40)],ting=[(.52,8)])
PUSH={};WT={}   # WT: a lower white for shots with a face close to the key light
FL=dict(price=[(.95,.16)],shout=[(.80,.35)],ting=[(.52,.18)]).get(sid,[])
exec(open(B+'tune5.py').read()) if os.path.exists(B+'tune5.py') else None
def blit(im,P,cx,cy,sc=1,al=1,an=0):
    h,w=P.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,sc);s_=int(np.ceil(max(h,w)*sc*1.25))+4;M[0,2]+=s_/2-w/2;M[1,2]+=s_/2-h/2;Q=cv2.warpAffine(P,M,(s_,s_),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR);X=int(round(cx-s_/2));Y=int(round(cy-s_/2));x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+s_),min(H,Y+s_)
    if x1<=x0 or y1<=y0:return
    q=Q[y0-Y:y1-Y,x0-X:x1-X];A=q[...,3:]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-A)+q[...,:3]*A
# ---- the mushroom that everyone is racing: no digits, its light only runs down
CD=[(ST['tread']+.05,1.0),(ST['tread']+1.98,1.0),(ST['tread']+2.1,.93),(ST['rule']+.52,.93),(ST['rule']+.7,.84),(ST['gride'],.70),(ST['sride'],.60),(ST['lride'],.50),(ST['aride'],.40),(ST['dash'],.28),(ST['leap'],.09),(ST['leap']+.64,.06),(ST['leap']+.75,0),(TOTAL,0)]
HX={**{k:(975,250) for k in list(DUR)[list(DUR).index('tread'):list(DUR).index('done')]},**globals().get('HPOS',{})}
HB={q:rd_(q).astype('f4')/255 for q in('hb','hm','hd','hg')} if HX.get(sid) else None
def hud(im,g):
    f=min(1,(g-CD[0][0])/.25);f=min(f,(ST['done']-g)/.25)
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
    elif sid not in GLOOM:im=im+rays(im,W*.80,-80,.08,(1.0,.97,.92),.80)
    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.05
    if sid=='ting' and t>dur-.30:im=im*(1-((t-dur+.30)/.30)**2*.85)
    if sid=='shout' and .80<=t<1.55:q_=np.hypot(xx-540,(yy-800)*.9);r_=(t-.80)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-.80)/.7)*.40)[...,None]*np.array((1,.62,.85),'f4')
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
    SEG='/dev/shm/ep5seg/';os.makedirs(SEG,exist_ok=True);o=SEG+f'{sid}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print('seg',sid,n,flush=True)
