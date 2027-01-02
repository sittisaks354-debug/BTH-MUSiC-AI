"""EP.6 finishing in the V18 look: one real frame per film frame, enlarged once, V18 tone, signs. post4.py shot [still seconds ...]"""
import cv2,numpy as np,subprocess,sys,os,glob
B='/tmp/claude-0/s/924393148190/scratchpad/ep06/';sys.path.insert(0,B);from edl06 import *
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;U='ui6/';FR=os.environ.get('FR','/dev/shm/fr6/')
HALL='still ask can always'.split();NIGHT='parcel who howl lamp names music lick eat blind pack all flee shoe mine sweep near nope wolf case slide lean lost end glide rain wheel decoy turn dead here sniff choose hug claw press'.split()   # HALL = when time has stopped
GLOOM=NIGHT+HALL
sid=sys.argv[1];still=[float(x) for x in sys.argv[2:]];dur=DUR[sid];T0=ST[sid];n=N30(sid);R=np.random.default_rng(sum(map(ord,sid)));yy,xx=np.mgrid[0:H,0:W].astype('f4')
vig=1-.22*np.clip((((xx/W-.5)/.62)**2+((yy/H-.48)/.62)**2)-.35,0,1)[...,None]
F_=sorted(glob.glob(FR+f'{sid}_???.webp'));KS=[int(x[-8:-5]) for x in F_];cs=[0]+INS.get(sid,[])
seg=lambda k:sum(k/30>=c-1e-9 for c in cs[1:])
def raw(k):
    if still:k=min(KS,key=lambda q:(seg(q)!=seg(k),abs(q-k)))
    im=cv2.resize(cv2.imread(FR+f'{sid}_{min(k,KS[-1]):03d}.webp'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255;b=cv2.GaussianBlur(im,(0,0),1.5);return np.clip(im+.75*np.clip(im-b,-.07,.07),0,1)
# ---- one tone per camera, measured once: V18 blacks, whites, brightness and neutral balance
G={}
TB=.415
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
SIGN=dict(parcel=[('title',-9,1.72,540,300,'z'),('m1',1.95,9,540,1560,'p')],who=[('m1',-9,.10,540,1560,'o'),('m2',1.72,9,540,1560,'p')],howl=[('w1',.58,1.50,560,760,'x')],lamp=[('L','c1',1.58,9)],lick=[('L','d1',.55,9)],eat=[('w7',.62,1.25,770,1180,'x')],all=[('w2',.62,1.30,600,500,'x')],
 sweep=[('m3',1.62,9,540,1590,'p')],wolf=[('w3',1.62,2.55,540,980,'x'),('L','d2',.55,1.38)],case=[('L','d3',1.05,9,305)],end=[('w4',1.66,2.34,300,1180,'x')],glide=[('w5',.46,1.10,790,1180,'x')],wheel=[('w6',.66,1.30,780,1180,'x')],turn=[('w8',.40,1.15,760,1160,'x')],here=[('L','d2',2.05,9)],
 claw=[('w9',1.20,1.80,540,900,'x')],press=[('next',3.46,9,540,300,'z')])
for s_ in SIGN.get(sid,[]):
    if s_[0]=='L':LT(*s_[1:])
    else:ui(*s_)
PNG={q[0]:rd_(q[0]).astype('f4')/255 for q in UIs}
SPC=(1,.84,.60) if sid in HALL else (.82,.84,1)
SP=[(R.uniform(0,W),R.uniform(0,H),R.uniform(14,60),R.uniform(1.2,3.4),R.uniform(0,6)) for _ in range(26)]
HITS=dict(howl=[(.55,10)],eat=[(1.1,6)],pack=[(1.30,10)],all=[(.45,8)],mine=[(1.60,16)],sweep=[(2.48,10)],wolf=[(.45,16),(1.55,26)],case=[(.90,16)],slide=[(.3,6),(.8,6),(1.3,6),(2.28,20)],lean=[(.95,14),(1.75,14),(2.5,14)],lost=[(1.95,10)],end=[(1.62,10)],glide=[(.46,18)],rain=[(1.25,14)],wheel=[(.62,14),(1.95,20)],turn=[(.40,10),(1.72,18)],here=[(1.35,8),(1.95,8),(2.55,8)],hug=[(2.9,8)],claw=[(1.44,30)],press=[(1.72,10),(2.44,24)])
PUSH={};WT={}   # WT: a lower white for shots with a face close to the key light
FL=dict(claw=[(1.44,.14)],press=[(2.44,.24)]).get(sid,[])
exec(open(B+'tune6.py').read()) if os.path.exists(B+'tune6.py') else None
def blit(im,P,cx,cy,sc=1,al=1,an=0):
    h,w=P.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),an,sc);s_=int(np.ceil(max(h,w)*sc*1.25))+4;M[0,2]+=s_/2-w/2;M[1,2]+=s_/2-h/2;Q=cv2.warpAffine(P,M,(s_,s_),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR);X=int(round(cx-s_/2));Y=int(round(cy-s_/2));x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+s_),min(H,Y+s_)
    if x1<=x0 or y1<=y0:return
    q=Q[y0-Y:y1-Y,x0-X:x1-X];A=q[...,3:]*al;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-A)+q[...,:3]*A
# ---- the parcel that is on its way: how many steps are left
CD=[(ST['flee'],800),(ST['shoe'],600),(ST['mine'],500),(ST['sweep'],400),(ST['near'],200),(ST['nope'],200),(ST['wolf'],90),(ST['case']+.6,60),(ST['slide']+.6,30),(ST['lean'],60),(ST['lost'],50),(ST['end'],30),(ST['glide']+.6,90),(ST['rain']+1.2,60),(ST['wheel']+1.7,20),(ST['decoy']+.6,60),(ST['turn'],50),(ST['dead']+.4,30),(ST['here'],20),(ST['here']+.45,0)]
SHOW='flee shoe mine sweep near nope wolf case slide lean lost end glide rain wheel decoy turn dead here'.split();HX={k:(540,172) for k in SHOW}
HB={q:rd_(q).astype('f4')/255 for q in ['hb','hi','hg']+['s%d'%v for v in sorted({v for _,v in CD})]} if HX.get(sid) else None
P_=lambda d:1-(d/900)**.5
HOFF=dict(shoe=1.70,mine=1.75,dead=1.50)   # the head number comes close to the bar here
def hud(im,g):
    f=min(1,(g-CD[0][0])/.25);f=min(f,(ST['here']+1.75-g)/.25)
    if sid in HOFF and g-T0>=HOFF[sid]-.01:return
    if f<=0:return
    i=max(j for j,(a,_) in enumerate(CD) if g>=a);d=CD[i][1];d0=CD[i-1][1] if i else 900;u=min(1,(g-CD[i][0])/.45);u=1-(1-u)**3;q=P_(d0)+(P_(d)-P_(d0))*u;cx,cy=HX[sid];hot=d<=60;blit(im,HB['hb'],cx,cy,1,f);x0,x1=cx-252,cx+236;X=x0+(x1-x0)*q
    cv2.line(im,(int(x0),cy+30),(int(X),cy+30),(.18*f,.48*f,1.0*f) if not hot else (.30,.30,1.0),9,cv2.LINE_AA);blit(im,HB['hi'],X,cy+28-4*abs(np.sin(g*6)),.9,f,5*np.sin(g*6));bp=1+.16*np.exp(-(g-CD[i][0])*7) if i else 1;blit(im,HB['s%d'%d],cx,cy-22,bp,f)
    if hot:k=.5+.5*np.sin(g*8);blit(im,HB['hg'],cx,cy,1,f*(.35+.6*k))
def frame(k):
    t=k/FPS;g=T0+t;c=seg(k);im=tone(raw(k),G[c if c in G else min(G)]);sh=sum(a*np.exp(-(t-t0)*8) for t0,a in HITS.get(sid,[]) if t>=t0);z=1.022;cx_=W*.5;cy_=H*.5
    if sid in PUSH:
        for c_,v_ in (PUSH[sid].items() if isinstance(PUSH[sid],dict) else {c:PUSH[sid]}.items()):
            if c_==c:z+=v_[0]*(t-cs[c]);cx_=W*v_[1]
    hx=.6*(4*np.sin(g*1.7)+2.2*np.sin(g*3.9+1))+sh*np.sin(g*47)*.6;hy=.6*(3.5*np.sin(g*1.3+2)+2*np.sin(g*4.3))+sh*np.sin(g*53+1)*.6
    im=cv2.warpAffine(im,np.array([[z,0,cx_*(1-z)+hx],[0,z,cy_*(1-z)+hy]],'f4'),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    if sid in HALL:im=im+rays(im,W*.50,-60,.09,(1.0,.97,.95),.78)
    elif sid not in GLOOM:im=im+rays(im,W*.80,-80,.08,(1.0,.97,.92),.80)
    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*(1.05 if sid!='still' else 1.05-.45*max(0,1-t/2.2) if t<2.2 else 1.05)
    if sid=='press' and t>dur-.30:im=im*(1-((t-dur+.30)/.30)**2*.85)
    if sid=='press' and 2.44<=t<3.2:q_=np.hypot(xx-540,(yy-1080)*.9);r_=(t-2.44)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-2.44)/.7)*.40)[...,None]*np.array((.35,.65,1),'f4')
    for t0,a_ in FL:
        if t0<=t<t0+.22:im=im+a_*(1-(t-t0)/.22)**2
    im=(im*vig).copy()
    for sx,sy,sv,sr,sp in ([] if sid in('still','ask','can','always') else SP):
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
    SEG='/dev/shm/ep6seg/';os.makedirs(SEG,exist_ok=True);o=SEG+f'{sid}.mp4';p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(n):p.stdin.write(np.clip(frame(k)*255+.5,0,255).astype('u1').tobytes())
    p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print('seg',sid,n,flush=True)
