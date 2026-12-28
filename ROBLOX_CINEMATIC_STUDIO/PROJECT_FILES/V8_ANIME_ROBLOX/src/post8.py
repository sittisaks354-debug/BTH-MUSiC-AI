"""python3 post8.py i n : upscale + grade + titles, one shot per job"""
import os,sys,cv2,time,glob,subprocess,numpy as np;B='/tmp/claude-0/s/924393148190/scratchpad/';os.environ['TH']='1';cv2.setNumThreads(1);sys.path[:0]=[B+'sr',B+'v10'];os.chdir(B+'sr');import sr;os.chdir(B+'v10')
from edl8 import *;import skia
W,H=1080,1920;yy,xx=np.mgrid[0:H,0:W].astype('f4');vig=1-.22*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
PUN=dict(cave=(2.6,1.20,540,1040),offer=(2.35,1.26,560,860),after=(2.05,1.30,330,1050))   # cut in closer inside a shot
GR=dict(mila=(.96,1.12,(.97,1.,1.03)),city=(1.18,1.10,(1.02,1.,1.)),phone=(1.12,1.10,(1.02,1.,1.)),cave=(1.30,1.08,(1.05,1.,.98)),cast=(1.08,1.16,(.98,1.,1.03)));DAY=(1.13,1.16,(.97,1.,1.03));HALL=(1.02,1.18,(1.,.99,1.02))
CARD=dict(city=('นที','เด็กส่งของ',0xff7a1f,.5,2.9),cave=('เรน','พระเอก · จอมโจรเลเวล -0',0xff8a30,1.9,3.95),mila=('มิล่า','ตัวสำรอง · ช่างขนมปัง',0xffb03a,1.5,2.65),iris=('ไอริส','นางเอก · ลูกครึ่งปีศาจ',0x2fcf98,.5,3.0),alden=('อัลเดน','ตัวร้าย · วีรบุรุษผู้ทรยศ',0x9a5cff,.5,3.3))
def F(n):return skia.Font(skia.Typeface.MakeFromFile(B+'ai/fonts/KanitX.ttf'),n)
def col(h,a=1.):return skia.Color(h>>16&255,h>>8&255,h&255,int(a*255))
def surf(fn,w,h):s=skia.Surface(w,h);c=s.getCanvas();c.clear(0);fn(c);return s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kPremul_AlphaType).astype('f4')/255
def txt(c,t,x,y,sz,h,al=0,ol=0,oc=0x100a18):
    f=F(sz);w=f.measureText(t);x=x-(w/2 if al==0 else 0);bl=skia.TextBlob.MakeFromShapedText(t,f) if hasattr(skia.TextBlob,'MakeFromShapedText') else None
    d=lambda p:c.drawTextBlob(bl,x,y-sz*1.0,p) if bl else c.drawString(t,x,y,f,p)
    if ol:p=skia.Paint(AntiAlias=True,Color=col(oc));p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(ol);p.setStrokeJoin(skia.Paint.kRound_Join);d(p)
    d(skia.Paint(AntiAlias=True,Color=col(h)));return w
def card(sid):
    n,r,h,_,_=CARD[sid]
    def fn(c):
        p=skia.Path();p.addPoly([skia.Point(30,20),skia.Point(44,20),skia.Point(44,214),skia.Point(30,214)],True);c.drawPath(p,skia.Paint(AntiAlias=True,Color=col(h)));txt(c,n,70,122,118,0xffffff,1,14);txt(c,r,74,200,50,0xffe9c8 if h!=0x9a5cff else 0xe2d0ff,1,9)
    return surf(fn,960,250)
def title():
    def fn(c):
        txt(c,'เลเวล -0',500,190,190,0xffffff,0,22);txt(c,'ผู้ถูกหักหลังแห่งดันเจี้ยน',500,286,66,0xffd07a,0,12)
    return surf(fn,1000,330)
def bloom(im):
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);h=s*np.clip((l-.80)/.2,0,1);b=cv2.GaussianBlur(h,(0,0),4)*.16+cv2.GaussianBlur(h,(0,0),18)*.16;return im+cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)*(1-im*.7)
def up(f):
    n=f'sr/{os.path.basename(f)}'
    if os.path.exists(n):return cv2.imread(n)
    y=cv2.resize(sr.up(cv2.imread(f),1),(W,H),interpolation=cv2.INTER_AREA);y=(y*255+.5).astype('u1');cv2.imwrite(n+'.t.jpg',y,[1,97]);os.replace(n+'.t.jpg',n);return y
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def mblur(im,a,b,sh=.5):
    """shutter: smear each pixel along its own movement between neighbours"""
    g=[cv2.cvtColor(cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(a,b)];v=cv2.GaussianBlur(dis.calc(*g,None),(0,0),3);v=cv2.resize(v,(W,H))*4/2*sh;m=np.hypot(v[...,0],v[...,1]);k=np.minimum(1,70/(m+1e-3))[...,None];v=v*k
    if m.max()<5:return im
    o=0
    for q in np.linspace(-.5,.5,9):o=o+cv2.remap(im,np.float32(xx+v[...,0]*q),np.float32(yy+v[...,1]*q),1,borderMode=cv2.BORDER_REPLICATE)
    return o/9
def frame(sid,k,cd,tl):
    t=k/FPS;P=lambda j:f'fr/{sid}_{min(max(j,0),N_[sid]-1):03d}.jpg';im=up(P(k)).astype('f4')/255
    if sid in('run','clash','after','ready','iris','alden','city'):a,b=cv2.imread(P(k-1)),cv2.imread(P(k+1));im=mblur(im,a,b,.45 if sid in('run','clash') else .32)
    p=PUN.get(sid)
    if p and t>=p[0]-1e-6:s=p[1]+.03*(t-p[0]);M=np.array([[s,0,W/2-p[2]*s],[0,s,H*.46-p[3]*s]],'f4');M[0,2]=min(0,max(W-W*s,M[0,2]));M[1,2]=min(0,max(H-H*s,M[1,2]));im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC)
    ex,sa,tn=GR.get(sid,DAY if sid in('mila','iris','offer','iriscu') else HALL);im=np.clip(im*ex,0,None);im=im/(1+np.maximum(im-.75,0)*.55);l=(im@np.array([.11,.59,.30],'f4'))[...,None];im=np.clip(l+(im-l)*sa,0,1.2)*np.array(tn,'f4');x=np.clip(im,0,1);im=x+(x*x*(3-2*x)-x)*.42;im=bloom(im)*vig
    if sid=='cave' and t>3.55:w=((t-3.55)/.45)**2;im=im*(1-w)+w*np.array((.97,.96,.92),'f4')
    if sid=='mila' and t<.4:w=(1-t/.4)**2;im=im*(1-w)+w*np.array((.97,.96,.92),'f4')
    if sid=='aldencu' and t>1.75:w=min(1,(t-1.75)/.5);im=im*(1-w*.30*(1-np.exp(-(((xx-540)/420)**2+((yy-900)/560)**2)))[...,None])
    if sid=='clash' and abs(t-17/24)<.03:im=im*.45+.55
    if sid=='cast' and t>4.0:im=im*(1-((t-4.0)/.4)*.55)
    G=np.random.default_rng(k*7+len(sid)).standard_normal((H//2,W//2)).astype('f4');im=im+cv2.resize(G,(W,H))[...,None]*.008
    def lay(Q,x,y,al,sc=1.):
        nonlocal im
        if al<=0:return
        if sc!=1:Q=cv2.resize(Q,None,fx=sc,fy=sc);
        h,w=Q.shape[:2];x,y=int(x),int(y);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h);q=Q[y0-y:y1-y,x0-x:x1-x]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]
    if cd is not None:
        a,b=CARD[sid][3:]
        if a<=t<b:e=1-(1-min(1,(t-a)/.35))**3;o=min(1,(b-t)/.2);lay(cd,60-90*(1-e),200,min(e,o))
    if sid=='cast' and t>1.3:u=min(1,(t-1.3)/.25);e=1-(1-u)**3;s=(1.25-.25*e)+.012*(t-1.3);lay(tl,540-500*s,230-(s-1)*160,min(1,u*2),s)
    return np.clip(im*255+.5,0,255).astype('u1')
def ready(s):return len(glob.glob(f'fr/{s}_???.jpg'))>=N_[s]
if __name__=='__main__':
    os.makedirs('sr',exist_ok=True);os.makedirs('seg',exist_ok=True)
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:sid,k=a.split(':');cv2.imwrite(f'st_{sid}_{k}.jpg',frame(sid,int(k),card(sid) if sid in CARD else None,title()))
        sys.exit()
    i,n=int(sys.argv[1]),int(sys.argv[2]);J=ORDER[i::n]
    while J:
        for s in list(J):
            if not ready(s):continue
            cd=card(s) if s in CARD else None;tl=title();p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'seg/{s}.t.mp4'],stdin=subprocess.PIPE)
            for k in range(N_[s]):p.stdin.write(frame(s,k,cd,tl).tobytes())
            p.stdin.close();p.wait();os.replace(f'seg/{s}.t.mp4',f'seg/{s}.mp4');J.remove(s);print('seg',s,flush=True)
        if J:time.sleep(10)
