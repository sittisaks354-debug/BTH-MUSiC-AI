"""EP.3 finishing in the V18 look: one real frame per film frame, enlarged once, V18 tone, signs. post4.py shot [still seconds ...]"""
import cv2,numpy as np,subprocess,sys,os,glob
B='/tmp/claude-0/s/924393148190/scratchpad/ep04/';sys.path.insert(0,B);from edl4 import *
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;U='ui4/';FR=os.environ.get('FR','/dev/shm/fr4/')
HALL='slide bring drop out thanks chair soup bread under names glad'.split();NIGHT='shove again moon knife mask crack'.split()
sid=sys.argv[1];still=[float(x) for x in sys.argv[2:]];dur=DUR[sid];T0=ST[sid];n=N30(sid);R=np.random.default_rng(sum(map(ord,sid)));yy,xx=np.mgrid[0:H,0:W].astype('f4')
vig=1-.22*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
F_=sorted(glob.glob(FR+f'{sid}_???.webp'));KS=[int(x[-8:-5]) for x in F_];cs=[0]+INS.get(sid,[])
seg=lambda k:sum(k/30>=c-1e-9 for c in cs[1:])
def raw(k):
    if still:k=min(KS,key=lambda q:(seg(q)!=seg(k),abs(q-k)))
    im=cv2.resize(cv2.imread(FR+f'{sid}_{min(k,KS[-1]):03d}.webp'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255;b=cv2.GaussianBlur(im,(0,0),1.5);return np.clip(im+.75*np.clip(im-b,-.07,.07),0,1)
# ---- one tone per camera, measured once: V18 blacks, whites, brightness and neutral balance
G={}
TB=.46 if sid not in HALL and sid not in NIGHT else .435 if sid not in NIGHT else .40 if sid!='mask' else .35
def tone(im,p):
    lo,hi,gm,gb,gr=p;im=np.clip((im-lo)/(hi-lo),0,1.25);im=np.where(im>.9,.9+(1-np.exp(-(im-.9)/.12))*.12,im)**gm;return im*np.array((gb,1,gr),'f4')
def learn():
    for c in range(len(cs)):
        K=[k for k in KS if seg(k)==c]
        if not K:continue
        S=[cv2.resize(cv2.imread(FR+f'{sid}_{k:03d}.webp'),(270,480),interpolation=cv2.INTER_AREA).astype('f4')/255 for k in [K[int(i)] for i in np.linspace(0,len(K)-1,6)]];A=np.stack(S);L=A.mean(3);a,b=np.percentile(L,5),np.percentile(L,95);ta,tb=(.085,WT.get(sid,.90)) if sid not in NIGHT else (.08,WT.get(sid,.76))
        a2=a+(ta-a)*.6 if a>ta else a;b2=b+np.clip((tb-b)*.75,-.03,.10);s=(b-a)/(b2-a2);lo=a-a2*s;hi=lo+s;p=[lo,hi,1,1,1]
        best=min(np.arange(.80,1.22,.02),key=lambda g:abs(float((tone(A,[lo,hi,g,1,1])*.965).mean())-TB));p[2]=best;X=tone(A,p);rb=float((X[...,2]-X[...,0]).mean());m=float(X.mean());w=np.clip((rb-.060)*.60/(2*m+1e-3),-.02,.085) if sid!='mask' else 0;p[3]=1+w;p[4]=1-w*.8;G[c]=p
        X=tone(A,p);print(sid,c,'black %.2f white %.2f'%(a,b),'gamma %.2f'%best,'balance %.3f'%w,'-> mean %.3f R-B %.3f'%(X.mean()*.965,(X[...,2]-X[...,0]).mean()))
def moon(im):   # night: blue air in the darks and middles, lamps stay warm
    l=im.mean(2,keepdims=True);s=np.clip((im[...,2:]-im[...,:1])*2.2,0,1)*np.clip((l-.45)*3,0,1);w=(1-s)*np.clip(1.15-l,0,1);return im*(1+w*np.array((.20,-.02,-.16),'f4'))+w*np.array((.030,.010,-.006),'f4')
def rays(im,cx,cy,g,tint,th=.62):
    s=cv2.resize(np.clip(im-th,0,1),(270,480),interpolation=cv2.INTER_AREA);a=s.copy()
    for k in range(5):
        z=1+.045*2**k;M=np.array([[z,0,cx/4*(1-z)],[0,z,cy/4*(1-z)]],'f4');a=.5*a+.5*cv2.warpAffine(a,M,(270,480),borderMode=cv2.BORDER_CONSTANT)
    return cv2.resize(cv2.GaussianBlur(a,(0,0),1.5),(W,H))*g*np.array(tint,'f4')
UIs=[];ui=lambda *a:UIs.append(a);rd_=lambda q:cv2.imread(B+U+q+'.png',-1);LT=lambda q,a,b,y=110:ui(q,a,b,40+rd_(q).shape[1]/2,y,'f')
SIGN=dict(lace=[('title',-9,1.58,540,1640,'z'),('L','c1',1.62,2.96)],gork=[('L','c2',.12,2.3)],boss=[('L','c9',.10,1.9)],pot=[('m1',4.20,9,540,1500,'p')],stake=[('m2',.30,9,540,1560,'p'),('L','c4',.10,2.4)],ser=[('L','c3',.10,2.3)],
 whack=[('w1',1.19,1.95,560,1180,'x')],gate1=[('w2',3.44,4.0,860,985,'x')],launch=[('w3',1.67,2.45,540,1700,'x')],bring=[('L','c6',.12,1.9)],out=[('m3',1.90,9,540,1725,'p')],thanks=[('m3',-9,.95,540,1725,'o')],
 shove=[('L','c5',.12,2.0)],again=[('w4',.42,.95,300,560,'x'),('w4',1.50,2.05,780,560,'x'),('L','c7',2.25,9)],moon=[('L','c8',1.45,3.3)],crack=[('next',3.70,9,540,1420,'z')])
for s_ in SIGN.get(sid,[]):
    if s_[0]=='L':LT(*s_[1:])
    else:ui(*s_)
PNG={q[0]:rd_(q[0]).astype('f4')/255 for q in UIs}
SPC=(1,.90,.70) if sid in HALL else (.75,.90,1) if sid in NIGHT else (1,.95,.82)
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(14,60),R.uniform(1.2,3.4),R.uniform(0,6)) for _ in range(26)]
HITS=dict(gork=[(.45,8)],demo=[(1.72,9)],whack=[(1.19,34),(1.75,12)],gate1=[(1.0,5),(3.44,3)],spill=[(.62,14)],catch=[(1.30,8),(2.62,7)],launch=[(.98,24),(1.67,36)],slide=[(1.75,14)],bring=[(2.42,12)],drop=[(1.55,4)],under=[(.42,6)],names=[(2.32,7)],shove=[(1.66,10),(2.35,16)],again=[(.40,16),(1.50,16),(2.55,12)],mask=[(.85,8)],crack=[(1.0,6),(3.70,9)])
PUSH={};WT={}   # WT: a lower white for shots with a face close to the key light
FL=dict(whack=[(1.19,.30)],launch=[(1.67,.35)],crack=[(1.30,.18)]).get(sid,[])
exec(open(B+'tune4.py').read()) if os.path.exists(B+'tune4.py') else None
def blit(im,P,cx,cy,sc=1,al=1,an=0):
    h,w=P.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,sc);s_=int(np.ceil(max(h,w)*sc*1.25))+4;M[0,2]+=s_/2-w/2;M[1,2]+=s_/2-h/2;Q=cv2.warpAffine(P,M,(s_,s_),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR);X=int(round(cx-s_/2));Y=int(round(cy-s_/2));x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+s_),min(H,Y+s_)
    if x1<=x0 or y1<=y0:return
    q=Q[y0-Y:y1-Y,x0-X:x1-X];A=q[...,3:]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-A)+q[...,:3]*A
# ---- the candle that everyone is racing: no digits, it only gets shorter
CD=[(ST['stake']+1.35,1.0),(ST['gate1'],.80),(ST['spill'],.62),(ST['door'],.45),(ST['stuck'],.27),(ST['idea']+1.5,.22),(ST['launch'],.13),(ST['bring'],.07),(ST['drop'],.045),(ST['out'],.02)]
HX={**{k:(975,250) for k in 'ser demo whack think gate1 stroll ice spill catch door laughs stuck idea aroma sniff charge launch slide bring drop'.split()},**globals().get('HPOS',{})}
HB={q:rd_(q).astype('f4')/255 for q in('hb','hc','hf')} if HX.get(sid) else None
def hud(im,g):
    f=min(1,(g-CD[0][0])/.25)
    if sid=='bring' and g-T0>=1.99:f=min(f,(g-T0-2.15)/.2)   # out of the way of the number until the camera has moved
    if f<=0 or g>CD[-1][0]:return
    p=float(np.interp(g,*zip(*CD)));cx,cy=HX[sid];blit(im,HB['hb'],cx,cy,1,f);h=int(14+140*p);c=HB['hc'];b=np.vstack([c[:max(8,h//2)],c[-(h-max(8,h//2)):]]) if h<c.shape[0] else c;yb=cy+98
    X=cx-30;Y=yb-b.shape[0];A=b[...,3:]*f;im[Y:Y+b.shape[0],X:X+60]=im[Y:Y+b.shape[0],X:X+60]*(1-A)+b[...,:3]*A;k=.78+.10*np.sin(g*17)+.05*np.sin(g*29)-.18*(p<.10)*(.5+.5*np.sin(g*11));blit(im,HB['hf'],cx+2*np.sin(g*9),Y-30*k,k,f,5*np.sin(g*13))
    if p<.30:q=.5+.5*np.sin(g*7);cv2.rectangle(im,(cx-69,cy-134),(cx+69,cy+134),(float(.25),float(.3),1.0),2+int(4*q),cv2.LINE_AA)
def frame(k):
    t=k/FPS;g=T0+t;c=seg(k);im=tone(raw(k),G[c if c in G else min(G)]);sh=sum(a*np.exp(-(t-t0)*8) for t0,a in HITS.get(sid,[]) if t>=t0);z=1.022;cx_=W*.5;cy_=H*.5
    if sid in PUSH:
        for c_,v_ in (PUSH[sid].items() if isinstance(PUSH[sid],dict) else {c:PUSH[sid]}.items()):
            if c_==c:z+=v_[0]*(t-cs[c]);cx_=W*v_[1]
    hx=.6*(4*np.sin(g*1.7)+2.2*np.sin(g*3.9+1))+sh*np.sin(g*47)*.6;hy=.6*(3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3))+sh*np.sin(g*53+1)*.6
    im=cv2.warpAffine(im,np.array([[z,0,cx_*(1-z)+hx],[0,z,cy_*(1-z)+hy]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if sid in HALL and sid not in('names','drop'):im=im+rays(im,W*.12,-60,.13,(1.0,1,.95),.74)
    elif sid not in NIGHT and sid not in('door','stuck','aroma','idea'):im=im+rays(im,W*.85,-80,.10,(.8,.95,1.05),.78)
    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.05
    if sid in NIGHT and sid!='mask':im=moon(im)
    if sid=='crack' and t>dur-.30:im=im*(1-((t-dur+.30)/.30)**2*.85)
    if sid=='launch' and 1.67<=t<2.5:q_=np.hypot(xx-540,(yy-900)*.9);r_=(t-1.67)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-1.67)/.7)*.45)[...,None]*np.array((1,.85,.45),'f4')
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
        if en in'zfp':al=min(1,(t-a_)/.15,(b_-t)/.15)
        if en=='o':al=min(1,(b_-t)/.2)
        if en=='z':sc=1.18-.18*u+.02*min(3,max(0,t-a_)) if a_>=0 else 1+.02*t
        if en=='p':sc=.86+.14*u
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
