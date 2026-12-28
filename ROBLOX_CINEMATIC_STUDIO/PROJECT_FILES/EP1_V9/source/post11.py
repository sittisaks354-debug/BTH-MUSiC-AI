"""python3 post11.py i n | still shot:frame ... : ESRGAN upscale + grade + V8.1 interface, one shot per job"""
import os,sys
B='/tmp/claude-0/s/924393148190/scratchpad/';A_=list(sys.argv)
import importlib;sys.path[:0]=[B+'v10'];import post8 as P;os.chdir(B+'v11');sys.path[:0]=[B+'v11']
import edl11;from edl11 import *;from post8 import surf,txt,col,F,skia,np,cv2,time,glob,subprocess,W,H,vig,xx,yy,bloom,mblur
OR,GOOD,BAD,INK,DIM=0xff8a30,0x6bcb8a,0xff5a5a,0xf4f1ea,0xa9aec0
SRC='fr';K=skia.Paint
def rr(c,x,y,w,h,r,fill,a=1.,st=None,sw=3):
    q=skia.Rect.MakeXYWH(x,y,w,h);c.drawRoundRect(q,r,r,K(AntiAlias=True,Color=col(fill,a)))
    if st is not None:p=K(AntiAlias=True,Color=col(st));p.setStyle(K.kStroke_Style);p.setStrokeWidth(sw);c.drawRoundRect(q,r,r,p)
def namecard(n,r,h):
    def f(c):
        p=skia.Path();p.addPoly([skia.Point(30,20),skia.Point(44,20),skia.Point(44,204),skia.Point(30,204)],True);c.drawPath(p,K(AntiAlias=True,Color=col(h)));txt(c,n,70,118,108,0xffffff,1,14);txt(c,r,74,192,48,0xffe9c8,1,9)
    return surf(f,960,240)
def panel(head,rows,h=OR,w=800):
    """V8.1 system window: head bar, then label .... value"""
    HH=122+len(rows)*76
    def f(c):
        rr(c,8,8,w-16,HH-16,26,0x141722,.88,h,4);rr(c,8,8,w-16,84,26,h,.22);txt(c,head,44,68,50,0xffffff,1);c.drawCircle(w-56,50,10,K(AntiAlias=True,Color=col(h)))
        for i,(a,b,cc,sz) in enumerate(rows):
            y=148+i*76;txt(c,a,44,y,48,DIM,1);f_=F(sz);ww=f_.measureText(b);txt(c,b,w-44-ww,y+(sz-48)*.3,sz,cc,1)
    return surf(f,w,HH)
def pill(t,h=OR,sz=52,fc=0xffffff):
    w=int(F(sz).measureText(t))+90
    return surf(lambda c:(rr(c,4,4,w-8,sz+44,(sz+44)/2,0x141722,.86,h,4),txt(c,t,45,sz+24,sz,fc,1)),w,sz+54)
def big(t,sz,h,ol=18,w=1040):return surf(lambda c:txt(c,t,w/2,sz*1.12,sz,h,0,ol),w,int(sz*1.5))
def title(sub):return surf(lambda c:(txt(c,'เลเวล -0',500,190,190,0xffffff,0,22),txt(c,sub,500,290,66,0xffd07a,0,12)),1000,330)
def job():return surf(lambda c:(rr(c,6,6,628,168,28,0xffffff,.97,OR,5),txt(c,'งานด่วน 1 กล่อง',40,66,42,0x555a66,1),txt(c,'5,000 บาท',38,146,78,0xe0561a,1)),640,180)
def hp(n,v):
    def f(c):txt(c,n,10,50,46,0xffffff,1,8);rr(c,8,70,744,30,15,0x141722,.9,0xffffff,3);rr(c,12,74,max(24,736*v),22,11,0xe0452e)
    return surf(f,760,110)
S_='ไม่พบ'
# shot -> [(image maker, x centre, y top, t in, t out, kind)]
def lay_():
    V1=('ผลการตรวจวิญญาณ',);a=lambda *r:panel('ผลการตรวจวิญญาณ',r,0x6ab8ff)
    r1=('วิญญาณ','พบแล้ว',GOOD,52);r2=('สกิล',S_,BAD,52);r3=('มูลค่า','0',INK,60);r4=('เลเวล','-0',OR,84)
    return dict(ride=[(title('EP.1 ผู้ถูกหักหลัง'),540,150,.35,3.3,'pop')],ride2=[(pill('3 ชั่วโมงก่อนหน้า'),540,230,.12,1.9,'in')],eat=[(namecard('นที','เด็กส่งของ',OR),540,150,.3,2.3,'left')],mom1=[(namecard('แม่มะลิ','แม่ของนที',0xffc04a),540,90,.35,2.4,'left')],
    kan1=[(namecard('กันต์','เพื่อนสนิท',0x5a9aff),540,150,.2,1.7,'left')],jump=[(job(),540,60,.05,2.5,'pop')],ride3=[(pill('23:47 น. · จุดส่งของ โรงแรมจันทรา',sz=44),540,200,.15,2.0,'in')],chain=[(pill('โซ่มืด',0x9a5cff,64),540,240,.98,2.4,'pop')],mom3=[(pill('หมายเลขที่ท่านเรียก... ไม่มีผู้รับสาย',0x8a90a4,42),540,95,.7,3.3,'in')],
    void1=[(a(r1),540,90,.4,1.5,'pop'),(a(r1,r2),540,90,1.5,2.8,'')],void2=[(a(r1,r2,r3),540,90,0,1.75,''),(a(r1,r2,r3,r4),540,90,1.75,2.8,'glitch')],
    body=[(panel('กำลังย้ายร่าง',[('ร่างใหม่','เรน',INK,56),('อาชีพ','คนแบกของ',0xffd07a,52),('อาวุธ',S_,BAD,52)],OR),540,80,.5,2.6,'pop')],wake=[(namecard('มิล่า','คนที่เรียกเขาว่าเรน',0xffb03a),540,130,1.7,3.0,'left')],
    twalk=[(pill('อีกไม่นาน... ในดันเจี้ยน',OR,50),540,150,.1,3.0,'in'),(pill('เรน · คมศูนย์',OR,46),290,1390,.7,3.0,'in'),(pill('ไอริส · '+WN,0x2fcf98,46),800,1390,1.0,3.0,'in')],tfoe=[(hp('โกเลมหนี้',1.),540,190,.3,2.2,'in')],
    tclash=[(big('128',130,0xffe07a),700,620,.72,1.15,'dmg'),(big('256',150,0xffb04a),700,560,1.12,1.65,'dmg'),(big('512!',190,OR),640,480,1.68,2.4,'dmg')],tiris=[(big('144',130,0xff9ac0),400,640,.42,1.0,'dmg'),(big('388!',180,0xff5a90),420,540,1.22,2.0,'dmg')],
    tgolem=[(hp('โกเลมหนี้',1.),540,170,0,1.62,''),(hp('โกเลมหนี้',.36),540,170,1.62,2.6,''),(big('9,999',210,OR),540,380,1.62,2.5,'dmg')],talden=[(namecard('อัลเดน','วีรบุรุษแห่งดันเจี้ยน',0x9a5cff),540,90,.5,2.8,'left')],
    tform=[(big('ศูนย์กลับด้าน',130,OR),540,1330,.85,2.6,'pop')],tend=[(title('ผู้ถูกหักหลังแห่งดันเจี้ยน'),540,130,.55,3.4,'pop'),(pill('ติดตามต่อ EP.2',OR,56),540,1430,1.2,3.4,'in')])
import json;WN=json.load(open(B+'g81/db.json'))['Weapons']['WP_03']['name']
# exposure, saturation, (b,g,r)
DEF=(1.10,1.14,(1.,1.,1.));NIGHT=(1.16,1.16,(1.02,1.,1.));GR=dict(edge=(1.25,1.15,(1.02,1,1)),shopw=(1.35,1.12,(.98,1,1.02)),eat=(1.16,1.12,(.97,1,1.03)),sad=(1.16,1.08,(1.02,1,.99)),jump=(1.18,1.14,(.98,1,1.02)),mom1=(1.02,1.10,(.97,1,1.03)),mom2=(1.02,1.10,(.97,1,1.03)),mom3=(1.12,1.0,(1.03,1,.98)),
 wake=(1.0,1.12,(.97,1,1.02)),hands=(1.,1.12,(.97,1,1.02)),dragon=(1.05,1.14,(.98,1,1.02)),note=(1.02,1.10,(.97,1,1.02)),talden=(.96,1.12,(1,1,1)),void1=(1.2,1.1,(1.02,1,1)),void2=(1.2,1.1,(1.02,1,1)),kan1=(1.05,1.12,(1,1,1)),kan2=(1.05,1.12,(1,1,1)),fall=(1.05,1.12,(1,1,1.01)),tform=(1.05,1.12,(1,1,1.02)))
for s in('tower','door','label','open','behind','kil1','chain','beg','kil2','push','ride','ride2','ride3'):GR.setdefault(s,NIGHT)
GR.update(open=(.98,1.14,(1.02,1,1)),behind=(.98,1.12,(1.02,1,1)),kil1=(1.32,1.16,(1.02,1,1)),chain=(1.02,1.14,(1.02,1,1)),void3=(.98,1.12,(1,1,1)),talden=(.90,1.12,(1,1,1)))
MB=dict(ride2=.4,chain=.45,push=.45,jump=.4,fall=.4,tclash=.5,tiris=.5,tgolem=.5,ride=.3,ride3=.3,tfoe=.35,twalk=.25,kil1=.25,door=.25,wake=.3,kil2=.3,dragon=.3,tform=.35)
UP={}
def up(f):
    n='sr/'+os.path.basename(f)
    if os.path.exists(n):return cv2.imread(n)
    y=cv2.resize(P.sr.up(cv2.imread(f),.75),(W,H),interpolation=cv2.INTER_AREA);y=(y*255+.5).astype('u1');cv2.imwrite(n+f'.{os.getpid()}.jpg',y,[1,97]);os.replace(n+f'.{os.getpid()}.jpg',n);return y
CI={e[0]:[round(c*24) for c in e[3]] for e in E}
def frame(sid,k,L,fast=0):
    t=k/24;n=N_[sid];Q=lambda j:f'{SRC}/{sid}_{min(max(j,0),n-1):03d}.jpg';im=(cv2.resize(cv2.imread(Q(k)),(W,H)) if fast else up(Q(k))).astype('f4')/255
    if sid in MB and k not in CI[sid] and k+1 not in CI[sid]:im=mblur(im,cv2.imread(Q(k-1)),cv2.imread(Q(k+1)),MB[sid])
    ex,sa,tn=GR.get(sid,DEF);im=np.clip(im*ex,0,None);im=im/(1+np.maximum(im-.78,0)*.6);l=(im@np.array([.11,.59,.30],'f4'))[...,None];im=np.clip(l+(im-l)*sa,0,1.2)*np.array(tn,'f4');x=np.clip(im,0,1);im=x+(x*x*(3-2*x)-x)*.34;im=bloom(im)*vig
    wh=np.array((.97,.96,.92),'f4')
    def fl(w,c=wh):
        nonlocal im;w=min(1,max(0,w));im=im*(1-w)+w*c
    if sid=='body' and t>2.15:fl(((t-2.15)/.42)**2)
    if sid=='wake' and t<.45:fl((1-t/.45)**2)
    if sid=='fall' and t>3.1:fl(((t-3.1)/.28),np.zeros(3,'f4'))
    if sid=='mom3' and t<.35:fl(1-t/.35,np.zeros(3,'f4'))
    if sid=='mom3' and t>3.0:fl((t-3.0)/.38,np.zeros(3,'f4'))
    if sid=='void1' and t<.5:fl(1-t/.5,np.zeros(3,'f4'))
    if sid=='note' and t>2.75:fl((t-2.75)/.33,np.zeros(3,'f4'))
    if sid=='twalk' and t<.35:fl(1-t/.35,np.zeros(3,'f4'))
    if sid=='tend' and t>3.0:fl((t-3.0)/.4*.5,np.zeros(3,'f4'))
    for s,h,g in(('push',.27,.5),('tgolem',1.62,.55),('tclash',1.68,.3),('tform',.8,.45),('chain',.98,.25)):
        if sid==s and 0<=t-h<.09:im=im*(1-g)+g
    G=np.random.default_rng(k*7+len(sid)).standard_normal((H//2,W//2)).astype('f4');im=im+cv2.resize(G,(W,H))[...,None]*.008
    for Q_,cx,y,a,b,kd in L.get(sid,[]):
        if not a<=t<b:continue
        u=t-a;al=min(1,(b-t)/.12) if b<n/24-.05 and kd not in('',) else 1;sc=1.;dx=dy=0
        if kd=='pop':e=1-(1-min(1,u/.25))**3;al*=min(1,u/.12);sc=1.22-.22*e+.008*u
        if kd=='in':e=1-(1-min(1,u/.3))**3;al*=e;dy=26*(1-e)
        if kd=='left':e=1-(1-min(1,u/.35))**3;al*=e;dx=-90*(1-e)
        if kd=='dmg':e=1-(1-min(1,u/.12))**3;al*=min(1,u/.04);sc=1.6-.6*e;dy=-90*u
        if kd=='glitch' and u<.35:dx=(-1)**k*18*(1-u/.35);sc=1.03
        q=Q_ if abs(sc-1)<.004 else cv2.resize(Q_,None,fx=sc,fy=sc);h,w=q.shape[:2];x,yy_=int(cx-w/2+dx),int(y+dy-(h-Q_.shape[0])/2);x0,y0,x1,y1=max(0,x),max(0,yy_),min(W,x+w),min(H,yy_+h);q=q[y0-yy_:y1-yy_,x0-x:x1-x]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]
    return np.clip(im*255+.5,0,255).astype('u1')
def ready(s):return len(glob.glob(f'{SRC}/{s}_???.jpg'))>=N_[s]
if __name__=='__main__':
    L=lay_();[os.makedirs(d,exist_ok=True) for d in('sr','seg','st')]
    if A_[1]=='still':
        MB.clear()
        SRC=A_[2]
        for a in A_[3:]:s,k=a.split(':');cv2.imwrite(f'st/{s}_{k}.jpg',frame(s,int(k),L,1))
        sys.exit()
    os.makedirs('lock',exist_ok=True)
    while 1:
        left=[s for s in ORDER if not os.path.exists(f'seg/{s}.mp4')];did=0
        if not left:break
        for s in left:
            if not ready(s):continue
            try:os.mkdir('lock/'+s)
            except FileExistsError:continue
            did=1;tmp=f'seg/{s}.{os.getpid()}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
            for k in range(N_[s]):p.stdin.write(frame(s,k,L).tobytes())
            p.stdin.close();p.wait();os.replace(tmp,f'seg/{s}.mp4');print('seg',s,flush=True);break
        if not did:
            if all(os.path.exists('lock/'+s) for s in left):break
            time.sleep(8)
