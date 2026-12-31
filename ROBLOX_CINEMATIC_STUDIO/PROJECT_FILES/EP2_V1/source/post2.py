"""EP.2 finishing: one real frame per film frame, enlarged once, gentle grade, signs. post2.py shot [still 0-1]"""
import cv2,numpy as np,subprocess,sys,os,glob
B='/tmp/claude-0/s/924393148190/scratchpad/ep02/';sys.path.insert(0,B);from edl2 import *;from mix2_sets import *
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;FR=os.environ.get('FR',B+'fr/')
sid=sys.argv[1];still=float(sys.argv[2]) if len(sys.argv)>2 else None
dur=DUR[sid];T0=ST[sid];n=N30(sid);R=np.random.default_rng(sum(map(ord,sid)));yy,xx=np.mgrid[0:H,0:W].astype('f4')
vig=1-.24*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
F_=sorted(glob.glob(FR+f'{sid}_???.webp'));NF=int(F_[-1][-8:-5]) if F_ else 0
def src(k):
    im=cv2.resize(cv2.imread(FR+f'{sid}_{min(k,NF):03d}.webp'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255
    b=cv2.GaussianBlur(im,(0,0),1.5);im=np.clip(im+.75*np.clip(im-b,-.07,.07),0,1);return im+LIFT*im*(1-im.max(2,keepdims=True))**2 if LIFT else im
LIFT=0
def _auto():
    global LIFT
    F=[cv2.resize(src(int(F_[int(i)][-8:-5])),(270,480),interpolation=cv2.INTER_AREA) for i in np.linspace(0,len(F_)-1,5)];L=lambda a:float(np.mean([(f+a*f*(1-f.max(2,keepdims=True))**2).mean() for f in F]));a=0
    while L(a)*.965<.375 and a<1.2:a+=.05
    LIFT=a;print(sid,'lift',round(a,2),round(L(0),3),'->',round(L(a),3))
def rays(im,cx,cy,g,tint,th=.62):
    s=cv2.resize(np.clip(im-th,0,1),(270,480),interpolation=cv2.INTER_AREA);a=s.copy();sc=1
    for k in range(5):
        z=1+.045*2**k;M=np.array([[z,0,cx/4*(1-z)],[0,z,cy/4*(1-z)]],'f4');a=.5*a+.5*cv2.warpAffine(a,M,(270,480),borderMode=cv2.BORDER_CONSTANT)
    return cv2.resize(cv2.GaussianBlur(a,(0,0),1.5),(W,H))*g*np.array(tint,'f4')
UIs=[]
ui=lambda *a:UIs.append(a)
LT=lambda n,a,b,y:ui(n,a,b,24+cv2.imread(B+f'ui/{n}.png',-1).shape[1]/2,y,'f')
if sid=='dep0':ui('title',.12,1.95,540,235,'z');LT('l1',.45,3.1,480)
if sid=='gui0':LT('l2',.12,2.6,210)
if sid=='st0':LT('l3',.12,2.8,210)
if sid=='desk':LT('n1',.45,2.25,210)
if sid=='nine':LT('n2',.45,2.4,210)
if sid=='hero':ui('n3',.45,3.45,540,1530,'z')
if sid=='found':ui('next',4.45,9,540,265,'z')
PNG={q[0]:cv2.imread(B+f'ui/{q[0]}.png',-1).astype('f4')/255 for q in UIs}
SPC=(1,.78,.48) if sid in DEPOT else (.75,.95,1) if sid in HALL and sid not in('card','clock','board') else (1,.86,.6) if sid in('st0','gap','hero','see','take','sleeve') else None
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(14,60),R.uniform(1.2,3.6),R.uniform(0,6)) for _ in range(34)]
HITS=dict(turn=[(.08,8)],desk=[(.32,9),(1.02,9),(1.72,9)],card=[(.47,13)],hush=[(1.34,8)],clock=[(1.30,14)],found=[(3.58,13)],dejavu=[(.05,6)],vanish=[(1.62,7)],see=[(1.0,6)],cupfall=[(1.14,5)]).get(sid,[])
PUSH=dict(turn=(.012,.55),dep0=(.02,.5),bowls=(.024,.22),wrong=(.024,.5),tear=(.024,.42),hatcu=(.024,.45),fear=(.024,.5),place=(.022,.3),desk=(.022,.45),say1=(.022,.6),drag=(.024,.35),fingers=(.022,.15),nine=(.016,.5),cupback=(.022,.5),name=(.022,.4),stare=(.020,.4),offer=(.020,.55),dejavu=(.022,.5))
def frame(k):
    t=k/FPS;g=T0+t;im=src(k);sh=sum(a*np.exp(-(t-t0)*8) for t0,a in HITS if t>=t0);z=1.022;cx_=W*.5
    if sid in PUSH:i_=IN.get(sid,1e9);cx_=W*PUSH[sid][1];z+=PUSH[sid][0]*(t if t<i_ else t-i_)   # slow camera push, starts again at a cut inside the take
    hx=.6*(4*np.sin(g*1.7)+2.2*np.sin(g*3.9+1))+sh*np.sin(g*47)*.6;hy=.6*(3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3))+sh*np.sin(g*53+1)*.6
    im=cv2.warpAffine(im,np.array([[z,0,cx_*(1-z)+hx],[0,z,H*.5*(1-z)+hy]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if sid in('st0','gap','hero','see','cupback','offer','take'):im=im+rays(im,W*.15,-60,.16,(.6,.85,1.1),.72)
    if sid in('gui0','say1','drag','fingers','nine'):im=im+rays(im,-80,H*.2,.14,(1.1,.95,.8),.74)
    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.06
    if sid=='dejavu':
        d_=min(1,t/.8);v_=np.exp(-(((xx-470)/520)**2+((yy-960)/700)**2))[...,None];im=im*(1-d_*(1-(.55+.47*v_)*np.array((1.10,.95,.93),'f4')))
    if sid=='found' and t>2.6:
        d_=min(1,(t-2.6)/1.1);d_=d_*d_*(3-2*d_);v_=np.exp(-(((xx-560)/560)**2+((yy-900)/760)**2))[...,None];im=im*(1-d_*(1-(.58+.46*v_)*np.array((1.12,.93,.90),'f4')))
        if t>dur-.35:im=im*(1-((t-dur+.35)/.35)**2*.8)
    im=im*vig
    if SPC:
        im=im.copy()
        for sx,sy,sv,sr,sp in SP:
            Yp=(sy-g*sv)%(H+80)-40;Xp=(sx+40*np.sin(g*.9+sp))%W;br=(.5+.5*np.sin(g*3+sp))*.34;bx=int(sr*4);x0,x1,y0,y1=int(max(0,Xp-bx)),int(min(W,Xp+bx)),int(max(0,Yp-bx)),int(min(H,Yp+bx))
            if x1>x0 and y1>y0:d2=(xx[y0:y1,x0:x1]-Xp)**2+(yy[y0:y1,x0:x1]-Yp)**2;im[y0:y1,x0:x1]+=(np.exp(-d2/(sr*sr*.35))*.8+np.exp(-d2/(sr*sr*3))*.2)[...,None]*br*np.array(SPC[::-1],'f4')
    G=np.random.default_rng(k+round(T0*1000)).standard_normal((H//2,W//2)).astype('f4');im=im+cv2.resize(G,(W,H))[...,None]*.011
    for nm,a_,b_,ux,uy,en in UIs:
        if not a_<=t<b_:continue
        P=PNG[nm];u=min(1,(t-a_)/.28);u=1-(1-u)**3;al=1;sc=1;ox=0
        if en in'zfp':al=min(1,(t-a_)/.15,(b_-t)/.15)
        if en=='o':al=min(1,(b_-t)/.2)
        if en=='s':al=min(1,(t-a_)/.18)
        if en=='z':sc=1.18-.18*u+.02*(t-a_)
        if en in'ps':sc=.86+.14*u
        if en=='g':gl=np.exp(-(t-a_)*6);ox=26*gl*np.sin(g*140);sc=1+.06*gl
        Q=cv2.resize(P,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR) if sc!=1 else P;h_,w_=Q.shape[:2];X=int(ux-w_/2+ox);Y_=int(uy-h_/2)
        x0,y0=max(0,X),max(0,Y_);x1,y1=min(W,X+w_),min(H,Y_+h_);q_=Q[y0-Y_:y1-Y_,x0-X:x1-X];A=q_[...,3:]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-A)+q_[...,:3]*A
    return im
if __name__=='__main__':
    if NF:_auto()
    if still is not None:
        have=[int(x[-8:-5]) for x in F_];k_=min(have,key=lambda q:abs(q-still*(n-1)));still=k_/(n-1)+1e-6
        cv2.imwrite(B+f'q/{sid}_{still}.jpg',np.clip(frame(int(still*(n-1)))*255,0,255).astype('u1'),[1,93]);sys.exit()
    SEG='/dev/shm/ep2seg/';os.makedirs(SEG,exist_ok=True);o=SEG+f'{sid}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print('seg',sid,n,flush=True)
