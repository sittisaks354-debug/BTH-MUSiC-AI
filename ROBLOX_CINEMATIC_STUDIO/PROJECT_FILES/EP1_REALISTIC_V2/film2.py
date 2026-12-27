import cv2,numpy as np,subprocess,sys
from edl import *
cv2.setNumThreads(1);SRC='/tmp/claude-0/s/924393148190/scratchpad/sr/out/%04d.jpg';W,H=1080,1920
sid=int(sys.argv[1]);still=float(sys.argv[2]) if len(sys.argv)>2 else None
e=[x for x in E if x[0]==sid][0];_,a,b,dur,z0,z1,cx,cy,rn,_,_=e;T0=ST[sid];n=round(dur*FPS)
R=np.random.default_rng(3)
def rain(cnt,L,w,bl,slant=.07):
    im=np.zeros((H*2,W),'f4')
    for _ in range(cnt):
        x,y,l,g=R.uniform(-60,W+60),R.uniform(0,H*2),L*R.uniform(.6,1.3),R.uniform(.25,1)
        for o in(0,-H*2):cv2.line(im,(int(x*8),int((y+o)*8)),(int((x-l*slant)*8),int((y+o+l)*8)),float(g),w,cv2.LINE_AA,3)
    return cv2.GaussianBlur(im,(0,0),bl) if bl else im
RN=[(rain(1500,46,1,.6),2300,.34),(rain(330,120,2,.9),3500,.42),(rain(26,420,7,5),6000,.34)]
def roll(t_,v,t):
    y=int(-t*v)%(H*2);x=np.roll(t_,-y,0)[:H];return x
nz=cv2.resize(R.random((14,18)).astype('f4'),(W*2,H),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(R.random((40,60)).astype('f4'),(W*2,H),interpolation=cv2.INTER_CUBIC)*.4
yy,xx=np.mgrid[0:H,0:W].astype('f4');vig=1-.30*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
ground=np.clip((yy/H-.55)/.35,0,1)**1.5
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);C={}
def fr(i):
    if i not in C:
        if len(C)>4:C.pop(min(C))
        C[i]=cv2.imread(SRC%i)
    return C[i]
FC={}
def flow(i):
    if i not in FC:
        FC.clear();g=[cv2.cvtColor(cv2.resize(fr(k),(640,1120),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for k in(i,i+1)]
        FC[i]=[cv2.resize(cv2.GaussianBlur(dis.calc(*p,None),(0,0),3),(1280,2240))*2 for p in((g[0],g[1]),(g[1],g[0]))]
    return FC[i]
gy,gx=np.mgrid[0:2240,0:1280].astype('f4')
def at(p): # p = fractional 1-based frame
    i=int(p);f=p-i
    if f<.04:return fr(i).astype('f4')/255
    A,B=fr(i),fr(i+1);u,v=flow(i)
    wa=cv2.remap(A,gx-u[...,0]*f,gy-u[...,1]*f,1,borderMode=cv2.BORDER_REPLICATE).astype('f4')
    wb=cv2.remap(B,gx-v[...,0]*(1-f),gy-v[...,1]*(1-f),1,borderMode=cv2.BORDER_REPLICATE).astype('f4')
    return (wa*(1-f)+wb*f)/255
def flash(t):
    s=0
    for f in FL:
        d=t-f
        if 0<=d<.6:s=max(s,np.exp(-d*14)+.75*np.exp(-abs(d-.17)*22))
    return s
def frame(k):
    t=k/FPS;q=t/dur;g=T0+t
    if sid==10:return np.zeros((H,W,3),'f4')
    im=at(1+24*(a+(b-a)*q));s=q*q*(3-2*q)*.5+q*.5;z=(z0+(z1-z0)*s)*H/2240
    hx=4*np.sin(g*1.7)+2.5*np.sin(g*3.9+1);hy=3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3)
    if sid in(8,9):r=.5+q*1.3;hx+=r*3*np.sin(g*47);hy+=r*3*np.sin(g*53+1)
    ox=np.clip(cx*1280*z-W/2+hx,0,1280*z-W);oy=np.clip(cy*2240*z-H/2+hy,0,2240*z-H)
    im=cv2.warpAffine(im,np.array([[z,0,-ox],[0,z,-oy]],'f4'),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC)
    im=np.clip(im,0,1)
    lum=im@np.array([.11,.59,.30],'f4');sm=cv2.resize(lum,(135,240),interpolation=cv2.INTER_AREA)
    amb=cv2.resize(cv2.GaussianBlur(sm,(0,0),9),(W,H))
    # drifting wet mist near the ground, lit by the scene
    m=np.roll(nz,-int(g*38),1)[:,:W];m=np.clip((m-.45)*2.2,0,1)*ground*(.10+.55*amb)
    im=im+m[...,None]*np.array([.30,.24,.20],'f4')
    for tx,v,al in RN:im=im+(roll(tx,v,g)*al*rn*(.10+1.5*amb))[...,None]*np.array([1.05,1,.93],'f4')
    fl=flash(g)
    if fl>.01:im=im*(1+fl*np.array([1.5,1.15,.9],'f4'))+fl*np.array([.05,.035,.025],'f4')
    # grade: deeper blacks, cool shadows, warm lights
    l=np.clip(im@np.array([.11,.59,.30],'f4'),0,1)[...,None]
    im=l+(im-l)*1.02;im=im+(1-l)**3*np.array([.012,.003,-.006],'f4')+l*l*np.array([-.03,.004,.03],'f4')
    im=np.clip(im,0,None);im=im*1.06;im=np.where(im>.6,.6+.34*np.tanh((im-.6)/.42),im);c=np.clip(im,0,1);im=c*c*(3-2*c)*.22+c*.78
    # bloom + soft red halation from real highlights
    d=cv2.resize(np.clip(im-.68,0,1),(270,480),interpolation=cv2.INTER_AREA)
    im=im+cv2.resize(cv2.GaussianBlur(d,(0,0),4),(W,H))*.28+cv2.resize(cv2.GaussianBlur(d,(0,0),18),(W,H))*np.array([.36,.33,.46],'f4')
    im*=vig
    G=np.random.default_rng(k+sid*1000).standard_normal((H//2,W//2)).astype('f4');im+=cv2.resize(G,(W,H))[...,None]*.009
    if sid==1:im*=min(1,t/.7)
    if sid==9 and t>dur-.75:
        x=(t-dur+.75)/.75;im=im*(1-x)+np.array([1,.86,.95],'f4')*min(1,x*1.6)*(1 if x<.8 else (1-x)/.2)
    return im
if still is not None:cv2.imwrite(f'/tmp/claude-0/s/924393148190/scratchpad/sr/st{sid}.jpg',np.clip(frame(int(still*n))*255,0,255).astype('u1'));sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'/tmp/claude-0/s/924393148190/scratchpad/sr/seg{sid}.mp4'],stdin=subprocess.PIPE)
for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
p.stdin.close();p.wait();print('seg',sid,n)
