"""live.py: the face painted in the key picture is kept exactly as it is (same light, same materials) and brought to life:
the mouth talks, the lids blink, everything rides on the tracked front plane of the block head, so eyes and mouth never drift or melt.
annotation a (pixels of the 576x1024 key picture):
 quad  TL TR BR BL of the front face plane
 eyes  [[x0,y0,x1,y1],..] eyeball boxes (white + iris, without the lash bar)      lash  thickness of the lash bar above the eye
 mouth [[xl,yl],[xm,ym],[xr,yr]] left corner, middle, right corner of the painted mouth line      ml line thickness
 opt: mbox extra polygon to wipe, jaw max opening (fraction of width), area polygon that may be covered, lashc colour, noeye/nomouth"""
import cv2,numpy as np
S=1.875
def harmonic(im,hole,ok=None,it=260):
    """smooth refill of a hole from its rim (Laplace), pixels outside ok (hair, ink) are not used"""
    ys,xs=np.where(hole);p=14;x0,y0,x1,y1=max(xs.min()-p,0),max(ys.min()-p,0),min(xs.max()+p,im.shape[1]),min(ys.max()+p,im.shape[0])
    A=im[y0:y1,x0:x1].astype(np.float32);M=hole[y0:y1,x0:x1].astype(bool);K=~M if ok is None else (~M&ok[y0:y1,x0:x1].astype(bool))
    # coarse to fine
    P=[(A,K)]
    while min(P[-1][0].shape[:2])>10:
        a,k=P[-1];w=cv2.resize(np.float32(k),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);b=cv2.resize(a*k[...,None],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)/np.maximum(w,1e-3)[...,None];P.append((b,w>.05))
    a,k=P[-1];u=np.where(k[...,None],a,(a*k[...,None]).sum((0,1))/max(k.sum(),1))
    for a,k in P[::-1]:
        u=cv2.resize(np.float32(u),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR);u=np.where(k[...,None],a,u);n=min(it,40+a.shape[0]*2)
        for _ in range(n):v=cv2.blur(u,(3,3),borderType=cv2.BORDER_REPLICATE);u=np.where(k[...,None],a,v)
    g=np.random.default_rng(2).normal(0,1,A.shape[:2]).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),1.1)*1.0;u=np.where(M[...,None],u+g[...,None],A)
    o=im.astype(np.float32).copy();m=cv2.GaussianBlur(np.float32(M),(0,0),.9)[...,None];m=np.maximum(m*0,np.float32(M)[...,None]);o[y0:y1,x0:x1]=A*(1-m)+u*m;return o
class Live:
    def __init__(s,KU,a):
        """KU key picture upscaled to 1080x1920 (BGR)"""
        s.a=a;K=KU.astype(np.float32);s.q=np.float32(a['quad'])*S;c=s.q.mean(0);R=max(np.ptp(s.q[:,0]),np.ptp(s.q[:,1]))*.62+24;h,w=K.shape[:2]
        x0,y0=np.maximum(np.floor(c-R).astype(int),0);x1,y1=np.minimum(np.ceil(c+R).astype(int),[w,h]);s.o=np.float32([x0,y0]);s.K=K[y0:y1,x0:x1].copy();H,W=s.K.shape[:2];s.qr=s.q-s.o
        s.r=(s.q[1]-s.q[0]+s.q[2]-s.q[3]);s.r/=np.linalg.norm(s.r);s.d=(s.q[3]-s.q[0]+s.q[2]-s.q[1]);s.d/=np.linalg.norm(s.d);lum=s.K.mean(2)
        s.C=s.K;s.eye=[]
        # mouth wipe: the painted line and its soft shadow only
        if 'mouth' in a:
            m=np.float32(a['mouth'])*S-s.o;s.m=m;ml=a.get('ml',4)*S;s.ml=ml;M=np.zeros((H,W),np.uint8);t=np.linspace(0,1,25)[:,None];p=(1-t)**2*m[0]+2*t*(1-t)*(2*m[1]-.5*m[0]-.5*m[2])+t**2*m[2];cv2.polylines(M,[np.int32(p*8)],False,255,int(ml*a.get('mw',2.6)),cv2.LINE_AA,3)
            for b in a.get('mbox',[]):cv2.fillPoly(M,[np.int32(np.float32(b)*S-s.o)],255)
            ok=np.ones((H,W),bool);s.C=harmonic(s.C,M>40,ok);x,y=m[1];s.sk=s.C[max(int(y)-5,0):int(y)+6,int(x)-9:int(x)+10].reshape(-1,3).mean(0);s.inkm=np.float32(a['mc']) if 'mc' in a else np.percentile(s.K[int(y)-4:int(y)+5,int(x)-6:int(x)+7].reshape(-1,3),6,axis=0)
        # lids: wipe eyeball + lash bar + its outer hook, refill with the skin light around them
        for i,e in enumerate(a.get('eyes',[])):
            e=np.float32(e)*S-np.tile(s.o,2);l=a.get('lash',7)*S;x0,y0,x1,y1=e;hk=a.get('hook',9)*S;g=2.5*S;M=np.zeros((H,W),np.uint8);xa,xb=x0-g-(hk if i==0 else 0),x1+g+(hk if i==1 else 0)
            cv2.rectangle(M,(int(xa),int(y0-l-2*S)),(int(xb),int(y1+g)),255,-1);yb0=int(min(y1+g+2,H-9));band=s.K[yb0:yb0+int(5*S),int(x0):int(x1)].reshape(-1,3);sk=np.median(band,0);md=sk.mean();ok=(lum>md*a.get('hair',.70))
            C=harmonic(s.C,M>0,ok);w0=cv2.GaussianBlur(cv2.dilate(np.float32(M)/255,np.ones((5,5))),(0,0),1.2)
            # keep hair tips that hang into the wiped box
            hr=np.float32((lum<md*a.get('hair',.70)))*np.float32(M>0);tip=np.zeros((H,W),np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(np.uint8(lum<md*a.get('hair',.70)))
            lc=np.percentile(s.K[int(y0-l*.8):int(y0-l*.1),int(x0+(x1-x0)*.3):int(x0+(x1-x0)*.7)].reshape(-1,3),a.get('lp',30),axis=0)
            s.eye.append(dict(e=e,l=l,C=C,M=w0,lc=np.float32(a['lashc'] if 'lashc' in a else lc),out=-1 if i==0 else 1))
        # what may be covered
        A=np.zeros((H,W),np.uint8)
        if 'area' in a:cv2.fillPoly(A,[np.int32(np.float32(a['area'])*S-s.o)],255)
        else:
            P=[]
            hk=a.get('hook',9)*S
            for e in s.eye:x0,y0,x1,y1=e['e'];xa,xb=(x0-hk,x1) if e['out']<0 else (x0,x1+hk);P+=[[xa,y0-e['l']-2*S],[xb,y0-e['l']-2*S],[x0,y1],[x1,y1],[xa,y0+(y1-y0)*.5],[xb,y0+(y1-y0)*.5]]
            if 'mouth' in a:
                W2=np.linalg.norm(s.m[2]-s.m[0]);P+=[p+s.d*k for p in s.m for k in (0,W2*.55)]
            cv2.fillConvexPoly(A,cv2.convexHull(np.int32(P)),255);A=cv2.dilate(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(13*S),int(13*S))))
        in_=np.zeros((H,W),np.uint8);c=s.qr.mean(0);cv2.fillConvexPoly(in_,np.int32((s.qr-c)*a.get('inset',.93)+c),255);A=cv2.min(A,in_) if a.get('clip',1) else A;s.A=cv2.GaussianBlur(np.float32(A)/255,(0,0),a.get('fe',2.2)*S)
    def mouth(s,im,o,w=1.,te=1.,c=0.):
        m=s.m;W0=np.linalg.norm(m[2]-m[0])*s.a.get('wk',1.);mid=(m[0]+m[2])/2;r=(m[2]-m[0])/np.linalg.norm(m[2]-m[0]);d=np.float32([-r[1],r[0]]);d=d if d@s.d>0 else -d
        sag=(m[1]-mid)@d;hw=W0*.5*w;t=np.linspace(-1,1,41);hh=W0*s.a.get('jaw',.62)*o;rest=sag*(1-t**2)*(1-.35*min(o*1.5,1))-c*W0*.10*t**2
        up=rest-hh*.20*(1-np.abs(t)**2.6);dn=rest+hh*.80*(1-np.abs(t)**2.3);ln=s.ml*.5
        P=lambda v,k=0:np.stack([mid[0]+r[0]*t*(hw+k)+d[0]*v,mid[1]+r[1]*t*(hw+k)+d[1]*v],1);U,D=P(up-ln,ln*.6),P(dn+ln,ln*.6);poly=np.vstack([U,D[::-1]]);Q=4
        X0,Y0=np.floor(poly.min(0)).astype(int)-10;X1,Y1=np.ceil(poly.max(0)).astype(int)+12;sz=(X1-X0,Y1-Y0);ob=np.float32([X0,Y0])
        def mk(p):b=np.zeros((sz[1]*Q,sz[0]*Q),np.uint8);cv2.fillPoly(b,[np.int32((p-ob)*Q*16)],255,cv2.LINE_AA,4);return cv2.resize(b,sz,interpolation=cv2.INTER_AREA).astype(np.float32)/255
        A=mk(poly);R=im[Y0:Y1,X0:X1].copy();L=np.clip(s.sk/np.float32([142,176,224]),.10,1.25);sh=cv2.GaussianBlur(np.roll(A,3,0),(0,0),4.);R=R*(1-.22*sh[...,None]);lip=np.clip(np.roll(A,3,0)-A,0,1);lip=cv2.GaussianBlur(lip,(0,0),1.2);R=R*(1+.10*lip[...,None])
        I=np.ones(A.shape+(3,),np.float32)*s.inkm
        if hh>s.ml*.9:
            N=mk(np.vstack([P(up+ln*.7,-ln),P(dn-ln*.7,-ln)[::-1]]));g=np.linspace(.75,1.1,A.shape[0])[:,None,None];ic=np.float32([26,18,66])*L*g;I=I*(1-N[...,None])+ic*N[...,None];tt=np.linspace(-.74,.74,25);b=np.interp(tt,t,dn);T=lambda a1,a2:np.vstack([np.stack([mid[0]+r[0]*tt*hw+d[0]*a1,mid[1]+r[1]*tt*hw+d[1]*a1],1),np.stack([mid[0]+r[0]*tt*hw+d[0]*a2,mid[1]+r[1]*tt*hw+d[1]*a2],1)[::-1]])
            a=mk(T(b-hh*.36*(1-(tt/.76)**2),b))*N;a=cv2.GaussianBlur(a,(0,0),1.);I=I*(1-a[...,None])+np.float32([96,86,214])*L*a[...,None]
            if te>0 and hh>s.ml*2:u=np.interp(tt,t,up);a=mk(T(u,u+min(hh*.26,W0*.12)*te))*N;I=I*(1-a[...,None])+np.float32([228,238,244])*L*a[...,None]
        im[Y0:Y1,X0:X1]=R*(1-A[...,None])+I*A[...,None];return im
    def lid(s,im,e,b):
        """b 0 open .. 1 closed. the thick lash bar rides down on the edge of the lid (as a real upper lash does), clean skin follows it, closed eye = one soft dark curve"""
        if b<=.03:return im
        x0,y0,x1,y1=e['e'];l=e['l'];y0=y0+max((e.get('ir') or {}).get('ls',0)-1,0);h=y1-y0;H,W=im.shape[:2];c=np.float32([(x0+x1)/2,(y0+y1)/2]);hw=(x1-x0)/2;hk=s.a.get('hook',9)*S;ou=e['out']
        if 'Cl' not in e:
            M=np.uint8(cv2.dilate(np.uint8(e['M']>.5),np.ones((3,3))));lum=s.K.mean(2);yb=int(min(y1+2.5*S+2,H-9));md=np.median(s.K[yb:yb+int(5*S),int(x0):int(x1)].reshape(-1,3),0).mean();q=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(q,np.int32((s.qr-s.qr.mean(0))*.96+s.qr.mean(0)),1);M=cv2.dilate(M,np.ones((1,int(5*S))));e['Cl']=harmonic(s.C,M>0,cv2.erode(np.uint8(lum>md*.80)&q,np.ones((3,3)))>0)
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=(xx-c[0])*s.d[0]+(yy-c[1])*s.d[1]+c[1];uu=(xx-c[0])*s.r[0]+(yy-c[1])*s.r[1];u=uu/hw;w=uu*ou      # w grows towards the outer corner
        edge=y0+h*(.80*b)+h*(.05-.13*b)*u**2;side=np.clip((hw+hk+1.5*S-w)/1.5+.5,0,1)*np.clip((hw+4.*S+w)/3.+.5,0,1);box=side*np.clip((v-(y0-l-1.6*S))/1.2+.5,0,1)*np.clip((y1+2.4*S-v)/1.5+.5,0,1);low=np.clip((b-.70)/.2,0,1);m=np.maximum(np.clip(edge-v+.5,0,1),low)*box;m=cv2.GaussianBlur(np.float32(m),(0,0),.7)
        sh=1-.05*np.exp(-np.clip(edge-v,0,999)/(h*.20))*(v<edge);o=im*(1-m[...,None])+e['Cl']*sh[...,None]*m[...,None]
        th=l*(.50-.16*b)*np.sqrt(np.clip(1-np.abs(uu/(hw+l*.35))**(8-3*b),0,1))+1e-3;ce=edge-l*.45*(1-b);k=np.clip(th-np.abs(v-ce)+.5,0,1)*(np.abs(uu)<hw+l*.35)
        hd=h*.30*(1-b)**1.5;k2=np.clip(w-hw+l*.2+.5,0,1)*np.clip(hw+hk*.8-w+.5,0,1)*np.clip(v-(ce-l*.5)+.5,0,1)*np.clip(ce+l*.5+hd-v+.5,0,1)*np.clip((.75-b)*5,0,1);k=cv2.GaussianBlur(np.float32(np.maximum(k,k2)),(0,0),.8);return o*(1-k[...,None])+e['lc']*k[...,None]
    def plate(s,o=0.,w=1.,b=0.,te=1.,c=0.,own=None,g=None):
        im=(s.K if (own if own is not None else o<.03) or 'mouth' not in s.a else s.C).copy()
        if not (own if own is not None else o<.03) and 'mouth' in s.a:im=s.mouth(im,o,w,te,c)
        for e in s.eye:
            if g is not None:im=s.gaze(im,e,g)
            im=s.lid(im,e,b)
        return im
    def gaze(s,im,e,g):
        """the painted block iris slides in the white of the eye. g=(x,y,k): x -1..1 left..right of the free room, y -1..1 up..down, k size (small when shocked)"""
        gx,gy,k=(tuple(g)+(1.,))[:3];x0,y0,x1,y1=[int(round(v)) for v in e['e']];w,h=x1-x0,y1-y0
        if 'ir' not in e:
            P=s.K[y0:y1,x0:x1].copy();lu=P.mean(2);dk=lu<np.percentile(lu,93)*.62
            def run(v):
                b=(0,0);i=0
                while i<len(v):
                    if v[i]:
                        j=i
                        while j<len(v) and v[j]:j+=1
                        b=(i,j) if j-i>b[1]-b[0] else b;i=j
                    else:i+=1
                return b
            a,b=run(dk[int(h*.2):int(h*.8)].mean(0)>.45);rw=dk.mean(1)>.80;ls=s.a['lashrows'] if 'lashrows' in s.a else max([i+1 for i in range(int(h*.3)) if rw[i]],default=0);dr=dk[:,a:b].mean(1)>.30;dr[:ls+(1 if ls else 0)]=False;c,d=run(dr) if b-a>2 else (0,0)      # rows of the lash bar stay where they are
            if b-a<w*.2 or d-c<h*.3:e['ir']=None;print('no iris found',(a,b,c,d),(w,h))
            else:
                n=max(2,int(w*.07));a-=1;b+=1;L=[i for i in range(max(a-1-n,1),a-1)];R=[i for i in range(b+1,min(b+1+n,w-1))];l=np.median(P[:,L],1) if len(L)>1 else None;r=np.median(P[:,R],1) if len(R)>1 else None;l=r if l is None else l;r=l if r is None else r
                B=P.copy();t=((np.arange(w)-a)/max(b-a,1)).clip(0,1)[None,:,None];q=l[:,None]*(1-t)+r[:,None]*t;q=cv2.GaussianBlur(q,(1,0) if 0 else (0,0),.8);m=np.zeros((h,w),np.float32);m[:,max(a-1,0):b+2]=1;m[:max(c-2,0)]=0;m[d+2:]=0;m=cv2.GaussianBlur(m,(0,0),.6)[...,None];B=B*(1-m)+q*m
                e['ir']=dict(P=P,B=B,a=a,b=b,c=c,d=d,ls=ls)
        if e['ir'] is None:return im
        I=e['ir'];a,b,c,d=I['a'],I['b'],I['c'],I['d'];mg=1.5*S*.6;top=c<=max(2,h*.06)+I.get('ls',0);dx=gx*max((w-b-mg) if gx>0 else (a-mg),0);dy=gy*((max(h-d-mg,0)+h*.06) if gy>0 else (h*.13 if top else max(c-mg,0)+h*.05))
        M=np.zeros((h,w),np.float32);r=max(2,int((b-a)*.10));cv2.rectangle(M,(max(a,0)+r,c),(b-r,d),1.,-1);cv2.rectangle(M,(max(a,0),c+(0 if top else r)),(b,d-r),1.,-1);[cv2.circle(M,p,r,1.,-1) for p in(((a+r,d-r),(b-r,d-r)) if top else ((a+r,d-r),(b-r,d-r),(a+r,c+r),(b-r,c+r)))];M=cv2.GaussianBlur(M,(0,0),.55)
        cx,cy=(a+b)/2,(c+d)/2;T=np.float32([[k,0,cx-k*cx+dx],[0,k,cy-k*cy+dy]]);pi=cv2.warpAffine(I['P'],T,(w,h),flags=cv2.INTER_CUBIC if k>=.95 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);mi=cv2.warpAffine(M,T,(w,h),flags=cv2.INTER_LINEAR)
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32);mi=mi*np.clip(np.minimum(xx,w-1-xx)-.6,0,1)*np.clip(h-1-yy-.6,0,1)*np.clip(yy-I.get('ls',0)+(.5 if I.get('ls',0) else 9),0,1);mi=mi[...,None];im=im.copy() if im is s.K else im;im[y0:y1,x0:x1]=I['B']*(1-mi)+pi*mi;return im
    def prep(s):
        """areas used when a face is put on a moving head: tight feature area, wider search band, fully clean skin of the key picture"""
        a=s.a;H,W=s.K.shape[:2];T=np.zeros((H,W),np.uint8);B=np.zeros((H,W),np.uint8);hk=a.get('hook',9)*S;pd=a.get('pad',8)*S;C=s.C
        for e in s.eye:
            x0,y0,x1,y1=e['e'];l=e['l'];xa,xb=(x0-hk,x1) if e['out']<0 else (x0,x1+hk);iv=a.get('binn',.9)*l;ba,bb=(xa,xb+iv) if e['out']<0 else (xa-iv,xb);cv2.rectangle(T,(int(ba-1.5*S),int(y0-l-1.5*S)),(int(bb+1.5*S),int(y0+1*S)),255,-1);cv2.rectangle(T,(int(xa-1.5*S),int(y0-1*S)),(int(xb+1.5*S),int(y1+1.5*S)),255,-1);cv2.rectangle(B,(int(xa-pd),int(y0-l-pd*.9)),(int(xb+pd),int(y1+pd)),255,-1);m=np.clip(e['M'],0,1)[...,None];C=C*(1-m)+e['C']*m
        if 'mouth' in a:
            m=s.m;w=np.linalg.norm(m[2]-m[0]);q=np.float32([m[0]-s.r*3*S-s.d*4*S,m[2]+s.r*3*S-s.d*4*S,m[2]+s.r*3*S+s.d*5*S,m[0]-s.r*3*S+s.d*5*S]);cv2.fillConvexPoly(T,cv2.convexHull(np.int32(np.vstack([q,[m[1]+s.d*5*S]]))),255)
            q=np.float32([m[0]-s.r*pd*1.1-s.d*pd,m[2]+s.r*pd*1.1-s.d*pd,m[2]+s.r*pd*.9+s.d*w*.75,m[0]-s.r*pd*.9+s.d*w*.75]);cv2.fillConvexPoly(B,np.int32(q),255)
        for k in a.get('nose',[]):          # a modelled nose rides along as a feature of its own
            x0,y0,x1,y1=np.float32(k)*S-np.tile(s.o,2);n=np.zeros((H,W),np.uint8);cv2.ellipse(n,(int((x0+x1)/2),int((y0+y1)/2)),(int((x1-x0)/2),int((y1-y0)/2)),0,0,360,255,-1);C=harmonic(C,n>0,np.ones((H,W),bool));T=cv2.max(T,n)
        s.Bz=np.zeros((H,W),np.uint8)
        for k in a.get('brow',[]):          # modelled eyebrows: ours stay, the ones the clip invents are searched for around them
            x0,y0,x1,y1=[int(v) for v in np.float32(k)*S-np.tile(s.o,2)];n=np.zeros((H,W),np.uint8);cv2.rectangle(n,(x0,y0),(x1,y1),255,-1);C=harmonic(C,n>0,np.ones((H,W),bool));T=cv2.max(T,n);g=int(a.get('browpad',7)*S);cv2.rectangle(s.Bz,(x0-g,y0-g),(x1+g,y1+g),255,-1)
        c=s.qr.mean(0);inn=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(inn,np.int32((s.qr-c)*a.get('inset',.95)+c),255);s.T=T>0;s.B=(cv2.min(cv2.max(B,T),inn)>0)|s.T;s.inn=inn>0;s.CA=C;s.topy=min([e['e'][1]-e['l'] for e in s.eye],default=0)-pd
    def maps(s):
        """above the lash the wipe melts into the hair of the clip instead of ending in a ruler line"""
        hh,ww=s.K.shape[:2];yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32);v=(xx*s.d[0]+yy*s.d[1]);T0=[]
        for e in s.eye:x0,y0,x1,y1=e['e'];T0.append(((x0+x1)/2,(x0+x1)/2*s.d[0]+(y0-e['l'])*s.d[1]))
        T0=sorted(T0);top=np.interp(xx,[q[0] for q in T0],[q[1] for q in T0]) if len(T0)>1 else np.full_like(xx,T0[0][1]);R0=s.a.get('ramp',5.5)*S;u=np.clip((v-(top-R0))/(R0*.95),0,1);s.Rp=u*u*(3-2*u);s.Bs=np.clip(cv2.GaussianBlur(np.float32(cv2.erode(s.Bz,np.ones((9,9))))/255,(0,0),4.5)*1.02,0,1);s.Rt=(1-np.float32(s.Bz>0))*np.clip((top+1.2*S-v)/S,0,1)
    def put(s,fr,P,pl,light=1.,k=1.,b=0.):
        """fr output frame float BGR; P plane corners TL TR BR BL in it; pl plate (features drawn on the key picture)
        1 the head is brought into the key picture's space  2 whatever eyes and mouth the clip painted there turn into plain skin of this very moment
        3 our eyes and mouth go on as light-corrected layers  4 only the touched pixels go back"""
        if not hasattr(s,'T'):
            s.prep()
            if s.eye:s.maps()
        P=np.float32(P);H=cv2.getPerspectiveTransform(s.qr,P);h,w=fr.shape[:2];hh,ww=s.K.shape[:2];c=cv2.perspectiveTransform(np.float32([[[0,0],[ww,0],[ww,hh],[0,hh]]]),H)[0]
        a0,b0=np.maximum(np.floor(c.min(0)).astype(int)-2,0);a1,b1=np.minimum(np.ceil(c.max(0)).astype(int)+2,[w,h])
        if a1-a0<6 or b1-b0<6:return fr
        R=cv2.warpPerspective(fr,H,(ww,hh),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);z=2;rs=lambda x,i=cv2.INTER_AREA:cv2.resize(x,(ww//z,hh//z),interpolation=i);r=rs(R);T=rs(np.uint8(s.T)*255)>90;B=rs(np.uint8(s.B)*255)>90;inn=rs(np.uint8(s.inn)*255)>200
        # the skin of the flat front follows a smooth curve; whatever leaves it is an eye, a mouth or hair
        hh2,ww2=r.shape[:2];gy,gx=np.mgrid[0:hh2,0:ww2].astype(np.float32);gx=(gx-ww2/2)/(ww2/2);gy=(gy-hh2/2)/(hh2/2);G=np.stack([np.ones_like(gx),gx,gy,gx*gx,gx*gy,gy*gy],-1);y=r.mean(2);u=inn&~T;v0=y[u];sel=u&(y>np.percentile(v0,45)*.80) if u.sum()>60 else u
        for _ in range(4):
            ci=np.linalg.lstsq(G[sel],r[sel],rcond=None)[0];mo=G@ci;d=np.abs(r-mo).max(2);tau=max(1.6*np.median(d[sel])+6,.09*float(np.median(mo[u].mean(1))));sel=u&(d<tau)
            if sel.sum()<60:sel=u;break
        N=(d>tau*1.15*s.a.get('tau',1.));sc=S/z;pd=s.a.get('pad',14)*sc;Wm=T.copy();lim=int(pd);bx=[];gap=(s.eye[1]['e'][0]-s.eye[0]['e'][2])/z if len(s.eye)==2 else 0
        for e in s.eye:
            x0,y0,x1,y1=e['e']/z;hk=s.a.get('hook',9)*sc;l=e['l']/z;xa,xb=(x0-hk,x1) if e['out']<0 else (x0,x1+hk);ya,yb=int(y0-l-1.5*sc),int(y1+1.5*sc);r0,r1=int(y0+2),int(y1);xa,xb=int(xa-1.5*sc),int(xb+1.5*sc)
            def grow(line,lim=lim):
                n=0
                while n<lim and line(n+1)>.28:n+=1
                return n+2 if n<lim else 2
            inl=int(s.a['inpad']*sc) if 'inpad' in s.a else int(max(gap*.45,lim)) if len(s.eye)==2 else lim;lr,ll=(inl,lim) if e['out']<0 else (lim,inl)
            gr=grow(lambda n:N[r0:r1,min(xb+n,ww2-1)].mean(),lr);gl=grow(lambda n:N[r0:r1,max(xa-n,0)].mean(),ll);gd=grow(lambda n:N[min(yb+n,hh2-1),int(x0+2):int(x1-2)].mean());nu=0
            while nu<int(4*sc) and N[max(ya-nu-1,0),int(x0+2):int(x1-2)].mean()>.7:nu+=1
            nu=nu if nu<int(4*sc) else 0;Wm[max(int(y0-l-s.a.get('ramp',5.5)*sc),0):int(y0)+1,max(xa,0):xb+1]=True;Wm[int(y0-l*.55):yb+gd+1,max(xa-gl,0):xb+gr+1]=True;bx.append((xa-gl,ya-nu,xb+gr,yb+gd))
        zone=np.zeros_like(N)
        if bx:
            if len(bx)==2 and 'inpad' not in s.a:zone[max(bx[0][1],0):max(bx[0][3],bx[1][3])+1,bx[0][2]:bx[1][0]]=True
            if 'mouth' in s.a:zone[max(q[3] for q in bx):]=True      # without a mouth of ours the clip keeps its own nose and mouth
        else:zone[:]=True
        zone&=inn
        for kb in s.a.get('keep',[]):
            x0,y0,x1,y1=(np.float32(kb)*S-np.tile(s.o,2))/z;m=np.zeros_like(zone);m[max(int(y0),0):int(y1)+1,max(int(x0),0):int(x1)+1]=True
            for e in s.eye:x0,y0,x1,y1=e['e']/z;m[max(int(y0-e['l']/z-1),0):int(y1)+2,max(int(x0)-1,0):int(x1)+2]=False
            zone&=~m;Wm&=~m      # a nose close to an eye must not be taken for a piece of that eye
        n,lab,st,_=cv2.connectedComponentsWithStats(np.uint8(N&zone&~Wm),connectivity=8);edge=cv2.dilate(np.uint8(~zone&~Wm),np.ones((3,3))).astype(bool)
        for i in range(1,n):
            m=lab==i
            if (m&edge).sum()<=2+.04*st[i,4]:Wm|=m
        We=cv2.dilate(np.uint8(Wm),np.ones((5,5)))
        if s.a.get('brow'):Wm|=(rs(s.Bz)>90)
        W=cv2.dilate(np.uint8(Wm),np.ones((5,5)))&np.uint8(cv2.dilate(np.uint8(inn),np.ones((3,3))));ml=mo.mean(2);bad=N&((r.mean(2)<ml*.80)|((r.min(2)>mo.min(2)*1.30+12)&(r.max(2)-r.min(2)<.35*r.max(2))));ok=(~cv2.dilate(np.uint8(bad),np.ones((3,3))).astype(bool))&inn;F=harmonic(r,W>0,ok,it=120);F=cv2.resize(F,(ww,hh),interpolation=cv2.INTER_CUBIC)
        # light of this moment against the light of the key picture, very soft
        for x0,y0,x1,y1,am in s.a.get('nosetone',[]):
            q0=(np.float32([x0,y0,x1,y1])*S-np.tile(s.o,2));yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32);e_=np.exp(-(((xx-(q0[0]+q0[2])/2)/((q0[2]-q0[0])/2))**2+((yy-(q0[1]+q0[3])/2)/((q0[3]-q0[1])/2))**2)**3);X=R;l_=X.mean(2,keepdims=True)+1e-3;sk=np.median(X[(e_<.05)&(np.exp(-(((xx-(q0[0]+q0[2])/2)/((q0[2]-q0[0])*.9))**2+((yy-(q0[1]+q0[3])/2)/((q0[3]-q0[1])*.9))**2)**3)>.5)],0);sk=sk/sk.mean();ch=X/l_;w_=(np.clip((ch[...,2:]-ch[...,:1]-(sk[2]-sk[0]))/.35,0,1)*e_[...,None]*am);s._nt=(X*(1-w_)+l_*sk*w_,w_)
        M0=cv2.GaussianBlur(np.float32(s.B),(0,0),3)[...,None];f=8;D=lambda x:cv2.resize(x,(ww//f,hh//f),interpolation=cv2.INTER_AREA);sg=max(ww/f*.07,1.5);wt=D(np.float32(s.B)+1e-4)[...,None];nu=cv2.GaussianBlur(D(F)*wt,(0,0),sg);de=cv2.GaussianBlur(D(s.CA)*wt,(0,0),sg);q=cv2.resize(np.clip((nu+.02)/(de+.02),.3,3.),(ww,hh),interpolation=cv2.INTER_LINEAR)
        df=np.abs(pl-s.CA).max(2);fm=np.clip((df-5)/10,0,1)*np.float32(cv2.dilate(np.uint8(s.B),np.ones((5,5))));
        if s.eye and hasattr(s,'Rt'):fm=fm*(1-s.Rt*np.clip((pl.mean(2)-s.CA.mean(2)+9)/6,0,1))      # above the bar only dark strokes are ours, never a pale rim
        fm=cv2.GaussianBlur(cv2.dilate(fm,np.ones((3,3))),(0,0),1.)[...,None];o=F*(1-fm)+pl*(q*light+1-light)*fm
        Wa=cv2.GaussianBlur(cv2.resize(np.float32(W&We),(ww,hh),interpolation=cv2.INTER_LINEAR),(0,0),2.2)
        if s.eye:
            Wa=Wa*s.Rp;Wa=np.maximum(Wa,s.Bs) if s.a.get('brow') else Wa
        A=np.maximum(Wa,fm[...,0])*k
        if s.a.get('nosetone'):Xn,wn=s._nt;wn=cv2.GaussianBlur(wn,(0,0),1.5);o=o*A[...,None]+Xn*(1-A[...,None]);A=np.maximum(A,np.clip(wn*4,0,1));
        Tm=np.float32([[1,0,-a0],[0,1,-b0],[0,0,1]])@H;sz=(int(a1-a0),int(b1-b0));A=cv2.warpPerspective(A,Tm,sz)[...,None];o=cv2.warpPerspective(o,Tm,sz,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);X=fr[b0:b1,a0:a1];fr[b0:b1,a0:a1]=X*(1-A)+o*A;return fr
