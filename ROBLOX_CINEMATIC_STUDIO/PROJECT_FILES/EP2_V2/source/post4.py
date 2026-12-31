"""EP.2 finishing: one real frame per film frame, enlarged once, gentle grade, signs. post2.py shot [still 0-1]"""
import cv2,numpy as np,subprocess,sys,os,glob
B='/tmp/claude-0/s/924393148190/scratchpad/ep02/';sys.path.insert(0,B);from edl5 import *;import edl2
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;
HALL=('gui1','desk','say1','hush','pamcu','drag','fingers','clock','solve')
sid=sys.argv[1];FR='/dev/shm/fr4/' if sid in NEW else B+'fr/';still=float(sys.argv[2]) if len(sys.argv)>2 else None
dur=DUR[sid];T0=ST[sid];n=N30(sid);R=np.random.default_rng(sum(map(ord,sid)));yy,xx=np.mgrid[0:H,0:W].astype('f4')
vig=1-.24*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
F_=sorted(glob.glob(FR+f'{sid}_???.webp'));NF=int(F_[-1][-8:-5]) if F_ else 0
OF=round(OFF.get(sid,0)*FPS)
def src(k):
    k+=OF
    im=cv2.resize(cv2.imread(FR+f'{sid}_{min(k,NF):03d}.webp'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255
    b=cv2.GaussianBlur(im,(0,0),1.5);im=np.clip(im+.75*np.clip(im-b,-.07,.07),0,1);return im+LIFT*im*(1-im.max(2,keepdims=True))**2 if LIFT else im
LIFT=0
def _auto():
    global LIFT
    F=[cv2.resize(src(int(F_[int(i)][-8:-5])-OF),(270,480),interpolation=cv2.INTER_AREA) for i in np.linspace(0,len(F_)-1,5)];L=lambda a:float(np.mean([(f+a*f*(1-f.max(2,keepdims=True))**2).mean() for f in F]));a=0
    while L(a)*.965<.375 and a<1.2:a+=.05
    LIFT=a;print(sid,'lift',round(a,2),round(L(0),3),'->',round(L(a),3))
def rays(im,cx,cy,g,tint,th=.62):
    s=cv2.resize(np.clip(im-th,0,1),(270,480),interpolation=cv2.INTER_AREA);a=s.copy();sc=1
    for k in range(5):
        z=1+.045*2**k;M=np.array([[z,0,cx/4*(1-z)],[0,z,cy/4*(1-z)]],'f4');a=.5*a+.5*cv2.warpAffine(a,M,(270,480),borderMode=cv2.BORDER_CONSTANT)
    return cv2.resize(cv2.GaussianBlur(a,(0,0),1.5),(W,H))*g*np.array(tint,'f4')
UIs=[]
ui=lambda *a:UIs.append(a)
LT=lambda n,a,b,y:ui(n,a,b,24+cv2.imread(B+f'ui4/{n}.png',-1).shape[1]/2,y,'f')
if sid=='lift':ui('title',.15,2.2,540,245,'z')
if sid=='gui1':LT('l2',.12,2.3,210)
if sid=='desk':LT('n1',.25,2.2,210)
if sid=='hero':ui('n3',.45,3.3,540,1530,'z')
if sid=='found':ui('next',4.45,9,540,265,'z')
PNG={q[0]:cv2.imread(B+f'ui4/{q[0]}.png',-1).astype('f4')/255 for q in UIs}
SPC=(.75,.95,1) if sid in HALL and sid!='clock' else (1,.86,.6) if sid in('hero','see','take','burst','fly','saved','deliver') else None
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(14,60),R.uniform(1.2,3.6),R.uniform(0,6)) for _ in range(34)]
HITS=dict(turn=[(.08,8)],desk=[(.12,9),(.82,9)],hush=[(1.34,8)],clock=[(.40,14)],found=[(3.58,13)],dejavu=[(.05,6)],vanish=[(1.62,7)],see=[(1.0,6)],cupfall=[(1.14,5)],flip=[(1.44,12)],lift=[(1.76,14),(2.98,4)],solve=[(1.95,12)],slam=[(.86,34)],eyes=[(1.0,5)],guard=[(1.42,20)],tick=[(1.15,24)],bounce=[(1.32,14),(1.92,16)],skid=[(.42,20)],dive=[(2.05,12)],deliver=[(.24,30)],saved=[(1.45,5)]).get(sid,[])
PUSH=dict(turn=(.012,.55),desk=(.022,.45),say1=(.022,.6),drag=(.024,.35),fingers=(.022,.15),cupback=(.022,.5),name=(.022,.4),stare=(.020,.4),offer=(.020,.55),dejavu=(.022,.5),slam=(.018,.5),tick=(.02,.5),saved=(.014,.5),blind=(.016,.5),solve=(.014,.5))
FL=dict(flip=[(1.44,.30)],slam=[(.86,.35)],one=[(1.42,.30)],deliver=[(.24,.75)],tick=[(1.15,.25)],bounce=[(1.92,.25)]).get(sid,[])   # story flashes: never two in one second
# ---- the evening bell
HP={n:cv2.imread(B+f'ui4/{n}.png',-1).astype('f4')/255 for n in ['bell','bl']+['c'+x for _,x in HUD if x.isdigit()]} if HUD[0][0]-.1<T0+dur and T0<HUD[-1][0]+.2 else None
def blit(im,P,cx,cy,sc=1,al=1,an=0):
    h,w=P.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,sc);s_=int(np.ceil(max(h,w)*sc*1.25))+4;M[0,2]+=s_/2-w/2;M[1,2]+=s_/2-h/2;Q=cv2.warpAffine(P,M,(s_,s_),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR);X=int(round(cx-s_/2));Y=int(round(cy-s_/2));x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+s_),min(H,Y+s_)
    if x1<=x0 or y1<=y0:return
    q=Q[y0-Y:y1-Y,x0-X:x1-X];A=q[...,3:]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-A)+q[...,:3]*A
def hud(im,g):
    i=max((j for j,(a,_) in enumerate(HUD) if a<=g),default=-1)
    if i<0 or HUD[i][1]=='':return
    a,n=HUD[i];e=g-a;big=0;f=min(1,(g-HUD[0][0])/.25)
    if n=='9':big=min(1,e/.10)*(1-max(0,min(1,(e-.95)/.25)))
    if n=='x':f=1
    k=1+.22*np.exp(-e*9)+1.05*big;cx=890+(700-890)*big;cy=228+(350-228)*big;ring=11*np.exp(-e*4.5)*np.sin(e*34);u=1.7 if len(n)==2 else 1.35
    blit(im,HP['bell'],cx-66*k,cy,.98*k*(1.5-.5*f),f,ring)
    if n=='x':   # the second nobody else has: a slit of light where a number should be
        b=min(1,max(0,(g-ST['one']-1.30)/.25));d=((xx-(cx+48))/(6+5*b))**2+(np.maximum(0,np.abs(yy-cy)-50)/9)**2;im+=(np.exp(-d)*(.35+1.0*b))[...,None]*np.array((1,.93,.98),'f4')+(np.exp(-d/26)*(.12+.50*b))[...,None]*np.array((1,.45,.72),'f4');return
    blit(im,HP['c'+n],cx+(58 if len(n)==2 else 38)*k,cy-4*k,.80*k,f)
    if i<4:blit(im,HP['bl'],cx+6,cy+92,.9,f*min(1,max(0,(HUD[4][0]-g)/.2)))
def mark(im,t):
    """two pen circles and a line: the same wound on the note and on the clock"""
    L=np.zeros((H,W),'f4');u=t/1.75
    for (cx,cy,r),t0 in((MK[0],.55),(MK[1],.95)):
        q=min(1,(t-t0)/.28)
        if q>0:cv2.ellipse(L,(int(cx),int(cy)),(int(r*1.15),int(r)),-80,0,int(380*q),1,9,cv2.LINE_AA)
    q=min(1,max(0,(t-.80)/.22))
    if q>0:
        a=np.array(MK[0][:2],'f4');b=np.array(MK[1][:2],'f4');d=(b-a)/np.linalg.norm(b-a);a=a+d*MK[0][2]*1.1;b=b-d*MK[1][2]*1.1;e=a+(b-a)*q;cv2.line(L,tuple(int(v) for v in a),tuple(int(v) for v in e),1,7,cv2.LINE_AA)
    K=cv2.dilate(L,np.ones((9,9)))[...,None];G_=cv2.GaussianBlur(L,(0,0),14)[...,None];im=im*(1-.75*K);return im*(1-L[...,None])+L[...,None]*np.array((1,.50,.86),'f4')+G_*.5*np.array((1,.35,.7),'f4')
MK=((620,1240,62),(640,420,46))
def frame(k):
    t=k/FPS;g=T0+t;im=src(k);sh=sum(a*np.exp(-(t-t0)*8) for t0,a in HITS if t>=t0);z=1.022;cx_=W*.5
    if sid in PUSH:i_=IN.get(sid,1e9);cx_=W*PUSH[sid][1];z+=PUSH[sid][0]*(t if t<i_ else t-i_)   # slow camera push, starts again at a cut inside the take
    hx=.6*(4*np.sin(g*1.7)+2.2*np.sin(g*3.9+1))+sh*np.sin(g*47)*.6;hy=.6*(3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3))+sh*np.sin(g*53+1)*.6
    im=cv2.warpAffine(im,np.array([[z,0,cx_*(1-z)+hx],[0,z,H*.5*(1-z)+hy]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if sid in('hero','see','cupback','offer','take'):im=im+rays(im,W*.15,-60,.16,(.6,.85,1.1),.72)
    if sid in('gui1','say1','drag','fingers'):im=im+rays(im,-80,H*.2,.14,(1.1,.95,.8),.74)
    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.06
    if sid=='dejavu':
        d_=min(1,t/.8);v_=np.exp(-(((xx-470)/520)**2+((yy-960)/700)**2))[...,None];im=im*(1-d_*(1-(.55+.47*v_)*np.array((1.10,.95,.93),'f4')))
    if sid=='found' and t>2.6:
        d_=min(1,(t-2.6)/1.1);d_=d_*d_*(3-2*d_);v_=np.exp(-(((xx-560)/560)**2+((yy-900)/760)**2))[...,None];im=im*(1-d_*(1-(.58+.46*v_)*np.array((1.12,.93,.90),'f4')))
        if t>dur-.35:im=im*(1-((t-dur+.35)/.35)**2*.8)
    if sid=='one':   # the world has stopped: colour drains from everything but him, and comes back with the word
        d_=min(1,t/.35)*(1-.55*min(1,max(0,(t-1.42)/.5)));v_=np.exp(-(((xx-600)/400)**2+((yy-900)/520)**2))[...,None];g_=im.mean(2,keepdims=True)*np.array((1.16,.98,.98),'f4');w_=d_*(1-v_)*.72;im=im*(1-w_)+g_*w_
        if t>1.42:q_=np.hypot(xx-600,yy-930);r_=(t-1.42)*1500;im=im+(np.exp(-((q_-r_)/46)**2)*max(0,1-(t-1.42)/.9)*.55)[...,None]*np.array((1,.62,.86),'f4')
    if sid=='deliver' and .24<=t<1.2:q_=np.hypot((xx-560)*.8,(yy-1240)*1.5);r_=(t-.24)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-.24)/.8)*.6)[...,None]*np.array((.45,.85,1),'f4')
    if sid=='solve' and .55<t<1.75:im=mark(im,t)
    for t0,a_ in FL:
        if t0<=t<t0+.22:im=im+a_*(1-(t-t0)/.22)**2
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
    if HP:hud(im,g)
    return im
if __name__=='__main__':
    if NF:_auto()
    if still is not None:
        have=[int(x[-8:-5]) for x in F_];k_=min(have,key=lambda q:abs(q-still*(n-1)));still=k_/(n-1)+1e-6
        cv2.imwrite(B+f'q/{sid}_{still}.jpg',np.clip(frame(int(still*(n-1)))*255,0,255).astype('u1'),[1,93]);sys.exit()
    SEG='/dev/shm/ep2seg4/';os.makedirs(SEG,exist_ok=True);o=SEG+f'{sid}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print('seg',sid,n,flush=True)
