import cv2,numpy as np,subprocess,sys,os
sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v17');from edl import *
cv2.setNumThreads(1);B='/tmp/claude-0/s/924393148190/scratchpad/v17/';W,H,FPS=1080,1920,30
sid=sys.argv[1];still=float(sys.argv[2]) if len(sys.argv)>2 else None
e=[x for x in E if x[0]==sid][0];dur=DUR[sid];T0=ST[sid];n=round((T0+dur)*FPS)-round(T0*FPS);RAIN=e[4] if sid not in('fall','eat','sad','jump') else {'fall':.6}.get(sid,0);NK=n
R=np.random.default_rng(sum(map(ord,sid)))
yy,xx=np.mgrid[0:H,0:W].astype('f4')
VOID=sid.startswith('void')
def rain(cnt,L,w,bl,slant=.07):
    im=np.zeros((H*2,W),'f4')
    for _ in range(cnt):
        x,y,l,g=R.uniform(-60,W+60),R.uniform(0,H*2),L*R.uniform(.6,1.3),R.uniform(.25,1)
        for o in(0,-H*2):cv2.line(im,(int(x*8),int((y+o)*8)),(int((x-l*slant)*8),int((y+o+l)*8)),float(g),w,cv2.LINE_AA,3)
    return cv2.GaussianBlur(im,(0,0),bl) if bl else im
RN=[(rain(1500,40,1,.7),2300,.26),(rain(320,120,2,1.1),3500,.30),(rain(18,430,6,6),6000,.22)] if RAIN else []
nz=cv2.resize(R.random((14,18)).astype('f4'),(W*2,H),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(R.random((40,60)).astype('f4'),(W*2,H),interpolation=cv2.INTER_CUBIC)*.4
vig=1-.24*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None];ground=np.clip((yy/H-.5)/.4,0,1)**1.4
# water beads on the lens: small refracting blobs
LENS=None
if sid in('ride2',):
    dx=np.zeros((H,W),'f4');dy=dx.copy();br=dx.copy()
    for _ in range(18):
        cx,cy,r=R.uniform(0,W),R.uniform(0,H),R.uniform(7,30)*(1 if R.random()<.8 else 1.5)
        if abs(cx-W*.42)<430 and H*.22<cy<H*.93:continue
        x0,x1,y0,y1=[int(v) for v in(max(0,cx-r*1.3),min(W,cx+r*1.3),max(0,cy-r*1.5),min(H,cy+r*1.5))]
        X=(xx[y0:y1,x0:x1]-cx)/r;Y=(yy[y0:y1,x0:x1]-cy)/(r*1.15);d=X*X+Y*Y;m=np.clip((1-d)*3,0,1);dx[y0:y1,x0:x1]-=X*r*2.6*m;dy[y0:y1,x0:x1]-=Y*r*3.2*m;br[y0:y1,x0:x1]+=m*(-.10*np.clip(d-.5,0,1)*2+.10*np.exp(-((X+.35)**2+(Y+.4)**2)*14))
    LENS=(cv2.GaussianBlur(dx,(0,0),1),cv2.GaussianBlur(dy,(0,0),1),cv2.GaussianBlur(br,(0,0),1)[...,None])
SATU=dict(hook=1.22,fall=1.22,push=1.1).get(sid,1)
GRD=dict(hook=.88,fall=.88,ride=1.10,ride2=1.04,kil1=1.10,kil2=1.06,beg=1.08,void1=1.05,ring0=1.04,kan2=.86,jump=.93,gate=.90,nums=.92,own=.92,rich=.88,boy=.86,touch=.88,haha=.94,bread=.93,why=.92,eye2=.95).get(sid,1)
def src(k):
    """one real rendered frame per film frame: enlarged once and gently sharpened, nothing is interpolated in time"""
    rd_=lambda q:cv2.imread(B+f'fr/{q}_{min(k,NF):03d}.webp')
    if sid in SPLIT:   # the phone call: him above, her below, at the same moment
        a,b=SPLIT[sid];ta,tb_=k/30,k/30
        def half(q,y0):
            i=rd_(q);i=cv2.resize(i,(W,960 if i.shape[0]<900 else H),interpolation=cv2.INTER_LANCZOS4);return i if i.shape[0]==960 else i[y0:y0+960]
        im=np.vstack([half(a,560 if k<75 else 740),half(b,330 if sid=='mom1' else 340 if k<round(2.05*30) else 610)]);im[952:968]=(245,240,235);im=im.astype('f4')/255
    else:im=cv2.resize(rd_(sid),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255
    b=cv2.GaussianBlur(im,(0,0),1.5);d=np.clip(im-b,-.07,.07);im=np.clip(im+.75*d,0,1)
    if SATU!=1:l=im.mean(2,keepdims=True);im=np.clip(l+(im-l)*SATU,0,1)
    im=im**(1/GRD) if GRD!=1 else im
    return lift(im)
LIFT=0
def lift(im):
    # opens the shadows only: faces and lights keep their tone; one amount for the whole shot, so nothing pumps
    return im+LIFT*im*(1-im.max(2,keepdims=True))**2 if LIFT else im
import glob
_f=sorted(glob.glob(B+f'fr/{sid}_???.webp'));NF=int(_f[-1][-8:-5]) if _f else 0
def _auto():
    global LIFT
    F=[cv2.resize(src(int(k)),(270,480),interpolation=cv2.INTER_AREA) for k in np.linspace(0,NF,5)];L=lambda a:float(np.mean([(f+a*f*(1-f.max(2,keepdims=True))**2).mean() for f in F]));a=0
    while L(a)<.385 and a<(.4 if sid=='dark' else 1.5):a+=.05
    LIFT=a;print(sid,'lift',round(a,2),round(L(0),3),'->',round(L(a),3))
PRE=os.environ.get('PRE')
if PRE:NF=int(PRE);_ls=np.linspace;np.linspace=lambda *a:[NF]
if NF:_auto()
def rays(im,cx,cy,g,tint,th=.62):
    s=cv2.resize(np.clip(im-th,0,1),(270,480),interpolation=cv2.INTER_AREA);a=s.copy();sc=1
    for k in range(5):
        z=1+.045*2**k;M=np.array([[z,0,cx/4*(1-z)],[0,z,cy/4*(1-z)]],'f4');a=.5*a+.5*cv2.warpAffine(a,M,(270,480),borderMode=cv2.BORDER_CONSTANT)
    return cv2.resize(cv2.GaussianBlur(a,(0,0),1.5),(W,H))*g*np.array(tint,'f4')
UIs=[]  # name,start,end,cx,cy,anim
ui=lambda *a:UIs.append(a)
LT=lambda n,a,b,y:ui(n,a,b,40+cv2.imread(B+f'ui/{n}.png',-1).shape[1]/2,y,'f')
if sid=='ride':ui('title',.1,1.9,540,225,'z')
if sid=='ride2':ui('t1',.1,1.85,540,235,'f')
if sid in SPLIT:LT('n1',-9 if sid!='mom1' else .1,99,110);LT('n2',-9 if sid!='mom1' else .1,99,1070)
if sid=='sad':ui('need',2.75,9,540,250,'p')
if sid=='kan1':LT('n3',1.95,3.45,150)
if sid=='jump':ui('order',.9,2.8,540,235,'p')
if sid=='tower':LT('t2',.12,2.3,150)
if sid=='door':LT('n4',.15,1.9,150)
if sid=='beg':ui('need2',2.7,9,540,250,'p')
v0=T0-ST['void1']
if VOID:
    if sid!='void3':
        for nm,a,b in(('v1',.35,1.55),('v2',1.55,4.45),('v3',4.45,5.7)):ui(nm,a-v0,b-v0,540,325,'s' if nm=='v1' else 'g' if nm=='v3' else 'n')
if sid=='void3':ui('v3',-9,.95,540,325,'o')
if sid=='wake':ui('t3',.35,2.8,540,330,'z')
if sid=='who':ui('body',1.7,9,540,1400,'p')
if sid=='gate':ui('town',.25,2.6,540,330,'z')
if sid=='haha':ui('ha',.35,1.6,540,250,'p');ui('ha',1.75,3.0,540,330,'p')
if sid=='bo1':ui('rule',.12,2.5,540,300,'p')
if sid=='hat':ui('bo',1.42,2.97,540,300,'p')
if sid=='eye2':ui('next',2.45,9,540,300,'z')
PNG={u[0]:cv2.imread(B+f'ui/{u[0]}.png',-1).astype('f4')/255 for u in UIs}
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(20,150),R.uniform(1.2,5),R.uniform(0,6)) for _ in range(70)]
SPC={'wake':(.75,1,1),'dragon':(.7,.95,1),'who':(.75,1,1),'ring0':(.4,.4,1),'kil2':(1,.35,.7),'open':(1,.7,.35)}.get(sid,(1,.8,.5) if VOID else None)
PUNCH=dict(jump=(1.55,1.17,.40,.40),tower=(2.05,1.28,.12,.34),hook=(1.75,1.12,.60,.42),ride=(1.7,1.10,.6,.35),kil1=(1.78,1.12,.5,.28),label=(1.2,1.10,.5,.42),fall=(1.75,1.10,.5,.42),void3=(1.55,1.12,.5,.5),void2=(1.5,1.18,.55,.42),eye2=(2.38,1.16,.50,.52),shield=(1.55,1.24,.64,.44),bread=(2.12,1.16,.30,.46))
IN5=IN
def frame(k):
    t=k/FPS;q=t/dur;g=T0+t;im=src(k)
    amp_=1.0 if sid in('ride','ride2') else .6;z=1.022+.05*np.exp(-t*12)*(sid in('jump','behind','kil1','push','open'))
    sh=np.exp(-t*7)*14*(sid in('kil1','behind'))+(9*np.exp(-abs(t-1.15)*4) if sid=='kil2' else 0)+(26*np.exp(-(t-.28)*6)*(t>=.28) if sid=='push' else 0)+(6*min(1,max(0,t-.8)) if sid=='dragon' else 0)
    hx=amp_*(4*np.sin(g*1.7)+2.2*np.sin(g*3.9+1))+sh*np.sin(g*47)*.6;hy=amp_*(3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3))+sh*np.sin(g*53+1)*.6
    px,py=.5,.5
    if sid in PUNCH and t>=PUNCH[sid][0]:_,pz,px,py=PUNCH[sid];z*=pz+.03*np.exp(-(t-PUNCH[sid][0])*10)
    im=cv2.warpAffine(im,np.array([[z,0,W*px*(1-z)+hx],[0,z,H*py*(1-z)+hy]],'f4'),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if LENS:im=cv2.remap(im,xx+LENS[0],yy+LENS[1],1,borderMode=cv2.BORDER_REFLECT)+LENS[2]*(.3+im.mean())
    lum=im@np.array([.11,.59,.30],'f4');sm=cv2.resize(lum,(135,240),interpolation=cv2.INTER_AREA);amb=cv2.resize(cv2.GaussianBlur(sm,(0,0),9),(W,H))
    mist=e[3]
    if RAIN>.2 or VOID:
        m=np.roll(nz,-int(g*38),1)[:,:W];m=np.clip((m-.42)*2.2,0,1)*ground*mist*(.05+.40*amb);im=im+m[...,None]*np.array([.42,.34,.28],'f4')
    for tx,v,al in RN:
        y=int(-g*v)%(H*2);r_=np.roll(tx,-y,0)[:H];im=im+(r_*al*RAIN*(.06+1.15*amb))[...,None]*np.array([1.05,1,.93],'f4')
    if VOID:im=im*(.90 if sid=='void3' else 1);im=im+rays(im,W/2,H*.86,.22 if sid=='void3' else .75,(1.25,.75,.55),.5)
    if sid=='kil2':im=im+rays(im,W*.32,H*.55,.35*min(1,max(0,t-.8)*2),(1.2,.4,.8))
    if sid=='open':im=im+rays(im,W*.5,H*.62,.55*min(1,max(0,t-.6)*2),(1.3,.8,.4))
    if sid in('wake','dragon','who') or sid=='eye2' and t<1.0:im=im+rays(im,W*.8,-80,.22,(.6,.9,1.1),.72)
    if sid in('wake','dragon','who'):im=im*1.02;l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.12
    im=im*vig
    if sid in('void1','void2','kil2','fall'):  # colour fringing towards the edge of the lens
        c=1.0022+.004*np.exp(-t*3);M=lambda s:np.array([[s,0,W/2*(1-s)],[0,s,H/2*(1-s)]],'f4');im=np.stack([cv2.warpAffine(im[...,0],M(c),(W,H),borderMode=cv2.BORDER_REFLECT),im[...,1],cv2.warpAffine(im[...,2],M(1/c),(W,H),borderMode=cv2.BORDER_REFLECT)],2)
    if SPC:
        im=im.copy()
        for sx,sy,sv,sr,sp in SP:
            Yp=(sy-g*sv)%(H+80)-40;Xp=(sx+40*np.sin(g*.9+sp))%W;br=(.5+.5*np.sin(g*3+sp))*(.75 if VOID else .4);bx=int(sr*4);x0,x1,y0,y1=int(max(0,Xp-bx)),int(min(W,Xp+bx)),int(max(0,Yp-bx)),int(min(H,Yp+bx))
            if x1>x0 and y1>y0:d2=(xx[y0:y1,x0:x1]-Xp)**2+(yy[y0:y1,x0:x1]-Yp)**2;im[y0:y1,x0:x1]+=(np.exp(-d2/(sr*sr*.35))*.8+np.exp(-d2/(sr*sr*3))*.2)[...,None]*br*np.array(SPC,'f4')
    G=np.random.default_rng(k+round(T0*1000)).standard_normal((H//2,W//2)).astype('f4');im=im+cv2.resize(G,(W,H))[...,None]*.011
    # joins between worlds: sink into blue light, surface into daylight
    def zoomblur(im,x):
        a=cv2.resize(im,(540,960),interpolation=cv2.INTER_AREA)
        for j in range(4):s=1+x*.05*2**j;a=.5*a+.5*cv2.warpAffine(a,np.array([[s,0,270*(1-s)],[0,s,480*(1-s)]],'f4'),(540,960),borderMode=cv2.BORDER_REFLECT)
        return cv2.resize(a,(W,H))
    x=0;col=None
    if sid=='fall' and t>dur-.45:x=(t-dur+.45)/.45;col=(.62,.34,.12)
    if sid=='void1' and t<.45:x=1-t/.45;col=(.62,.34,.12)
    if sid=='void3' and t>dur-.4:x=(t-dur+.4)/.4;col=(.72,.86,.92)
    if sid=='wake' and t<.5:x=1-t/.5;col=(.72,.86,.92)
    if sid=='push' and .28<=t<.42:im=im*(1+.25*(1-(t-.28)/.14))
    if sid=='eye2':
        d_=float(np.clip((t-.75)/.7,0,1));d_=d_*d_*(3-2*d_)
        if d_>0:
            v_=np.exp(-(((xx-540)/470)**2+((yy-1010)/640)**2))[...,None];im=im*(1-d_*(1-(.40+.62*v_)*np.array((1.12,.92,.90),'f4')))
        if t>dur-.35:im=im*(1-((t-dur+.35)/.35)**2*.8)
    if x>0:im=zoomblur(im,x);w=.72*x*x;im=im*(1-w)+np.array(col,'f4')*w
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
    if still is not None:cv2.imwrite(B+f'pt/{sid}_{still}.jpg',np.clip(frame(int(PRE) if PRE else int(still*n))*255,0,255).astype('u1'),[1,93]);sys.exit()
    SEG='/dev/shm/v17seg/';os.makedirs(SEG,exist_ok=True);o=SEG+f'{sid}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print('seg',sid,n,flush=True)
