"""lash.py: the thick lash bar with the outer hook of the character design (N2), and the complete flat block eye with it"""
import sys,cv2,numpy as np;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');from eyes import paint
def _rr(D,x,y,w,h,r):
    dx=np.abs(D[0]-(x+w/2))-w/2+r;dy=np.abs(D[1]-(y+h/2))-h/2+r;return np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-r
def lash(im,x0,x1,y,th,hook,hw,side,ang=0.,col=(24,20,20),rim=(70,64,64)):
    """bar from x0 to x1 with its lower edge at y, thickness th, hook height below the bar, hook width hw, side 'L' or 'R' = where the hook is. ang degrees around the middle"""
    H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);cx=(x0+x1)/2;a=np.deg2rad(ang);X=(xx-cx)*np.cos(a)+(yy-y)*np.sin(a)+cx;Y=-(xx-cx)*np.sin(a)+(yy-y)*np.cos(a)+y;D=(X,Y);r=th*.32
    d=_rr(D,x0,y-th,x1-x0,th,r);hx=x0 if side=='L' else x1-hw;d=np.minimum(d,_rr(D,hx,y-th,hw,th+hook,r))
    sh=np.clip(.5-(np.roll(np.roll(d,int(th*.28),0),0,1))/ (th*.55),0,1);sh=cv2.GaussianBlur(sh,(0,0),th*.22)[...,None]*.30
    m=np.clip(.5-d,0,1);m=cv2.GaussianBlur(m,(0,0),.45)[...,None];top=np.clip(1-(Y-(y-th))/(th*.55),0,1)[...,None];c=np.float32(col)*(1-top*.55)+np.float32(rim)*top*.55
    im=im*(1-sh*(1-m));return im*(1-m)+c*m
def eye(im,box,look,size,side,lcol,rcol,th=None,hook=None,ext=None,ang=0.,hl=1.):
    """box x0 y0 x1 y1 of the white. lcol / rcol = light on the white at its left and right edge (BGR 0..1)"""
    x0,y0,x1,y1=box;w,h=x1-x0,y1-y0;th=th or h*.15;hook=hook or h*.24;ext=ext or w*.11;q=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]];a0=max(int(np.floor(x0))-3,0);a1=min(int(np.ceil(x1))+4,im.shape[1]);u=np.clip((np.arange(a0,a1)-x0)/w,0,1)[None,:,None];L=np.float32(lcol)*(1-u)+np.float32(rcol)*u
    im,_=paint(im,q,look,size,light=L.astype(np.float32),hl=hl,rnd=.07);a,b=(x0-ext,x1+1) if side=='L' else(x0-1,x1+ext);return lash(im,a,b,y0+th*.35,th,hook,ext+w*.03,side,ang)
def skin(im,boxes,keep=None,lo=70):
    """take old eyes out: fill the boxes (x0 y0 x1 y1 r) with the light of the skin around them. dark things (brows, hair, lashes) never bleed in"""
    H,W=im.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.min([_rr((xx,yy),b[0],b[1],b[2]-b[0],b[3]-b[1],b[4]) for b in boxes],0);hole=d<0
    if keep is not None:hole&=~keep
    b,g,r=im[...,0],im[...,1],im[...,2];ok=(~cv2.dilate(hole.astype(np.uint8),np.ones((3,3))).astype(bool))&(r>lo)&(r>b*1.05);X0,Y0=max(min(b_[0] for b_ in boxes)-60,0),max(min(b_[1] for b_ in boxes)-60,0);X1,Y1=max(b_[2] for b_ in boxes)+60,max(b_[3] for b_ in boxes)+60;c=np.s_[int(Y0):int(Y1),int(X0):int(X1)]
    A=im[c]*ok[c][...,None];k=ok[c].astype(np.float32);f=np.zeros_like(A);ws=np.zeros(A.shape[:2]+(1,),np.float32)
    for s in(3,7,14,28,50):n=cv2.GaussianBlur(A,(0,0),s);q=cv2.GaussianBlur(k,(0,0),s)[...,None];v=np.clip(q*3.2,0,1)**2*(1-ws);f+=n/np.maximum(q,1e-4)*v;ws+=v
    f=cv2.GaussianBlur(f/np.maximum(ws,1e-3),(0,0),2.5);rng=np.random.default_rng(3);f+=cv2.GaussianBlur(rng.normal(0,1,A.shape[:2]).astype(np.float32),(0,0),1.1)[...,None]*7
    m=cv2.GaussianBlur(hole[c].astype(np.float32),(0,0),1.6)[...,None];im=im.copy();im[c]=im[c]*(1-m)+f*m;return im
