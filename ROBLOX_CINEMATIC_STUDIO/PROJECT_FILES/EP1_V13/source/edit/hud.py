"""hud.py: V13 game panels that move. every function returns g(frame, t, k, u) for the 'top' list of a cut"""
import cv2,numpy as np
from fxl import W,H,over
from ui import spr,back,ease
U='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/ui/'
P=lambda n:spr(U+n+'.png')
CELL=(270,1009)      # x range of the eight cells inside the panel, measured from the drawing
def cellx(fr):
    """x of the fill for fr floors (gaps between the cells are jumped)"""
    a,b=CELL;w=(b-a-7*9)/8;i=min(int(fr),7);return a+i*(w+9)+(fr-i)*w
def pop(n,x,y,t0,t1,z0=.5,rise=0,shake=0,fo=.16):
    """panel that jumps in with an overshoot and leaves quickly"""
    def g(fr,t,k,u):
        if t<t0 or t>t1+fo:return fr
        q=(t-t0)/.22;a=float(np.clip((t-t0)/.06,0,1));z=z0+(1-z0)*back(q);dy=-rise*ease((t-t0)/.5);dx=shake*np.exp(-(t-t0)*9)*np.sin(t*70)
        if t>t1:v=(t-t1)/fo;a*=1-v;z*=1-.12*v
        return over(fr,P(n),int(x+dx),int(y+dy),a,float(z))
    return g
def slide(n,x,y,t0,t1,side=-1,z=1.):
    def g(fr,t,k,u):
        if t<t0 or t>t1+.22:return fr
        a=ease((t-t0)/.26);b=ease((t-t1)/.2) if t>t1 else 0;return over(fr,P(n),int(x+side*(1-a)*760+side*b*760),y,float(min(1,(t-t0)/.1+.2)*(1-b*.7)),z)
    return g
def mission(f0,f1,t0=0.,y=40,enter=-1.,leave=99.,num=None,dt=.45):
    """mission bar: fills from floor f0 to f1 at t0; the floor number flips to num (default the new floor)"""
    N=num if num is not None else int(np.ceil(f1));N0=max(1,int(np.ceil(f0)))
    def g(fr,t,k,u):
        if t<enter or t>leave+.2:return fr
        a=1.;dy=0
        if enter>=0 and t<enter+.26:q=(t-enter)/.26;a=min(1,q*2);dy=-230*(1-back(q,1.2))
        if t>leave:q=(t-leave)/.2;a=1-q;dy=-150*q
        v=f0+(f1-f0)*ease((t-t0)/dt);s=P('ms_base').copy();x=int(cellx(max(v,0)));f=P('ms_full');s[:,:x]=f[:,:x]
        if t0<=t<t0+dt+.25:       # a bright head runs along the bar
            X=np.arange(s.shape[1],dtype=np.float32);b=np.exp(-((X-x)/26)**2)*float(np.clip(1-(t-t0-dt)/.25,0,1));m=np.zeros(s.shape[:2],np.float32);m[131:165]=1;s[...,:3]+=(m*b)[...,None]*np.float32([150,220,255])*s[...,3:]
        fr=over(fr,s,0,int(y+dy),float(a),1.)
        if t<t0+dt*.6:n,z=N0,1.
        else:q=(t-t0-dt*.6)/.24;n,z=N,(.4+.6*back(q,2.6) if N!=N0 else 1.)
        return over(fr,P(f'fn{n}'),67,int(y+dy+94),float(a),float(z))
    return g
class Counter:
    """deliveries counted up fast, digit columns of equal width, last value lands with a bump"""
    def __init__(s,a,b,t0,dt,y=300,adv=112,z=1.):s.a,s.b,s.t0,s.dt,s.y,s.adv,s.z=a,b,t0,dt,y,adv,z
    def __call__(s,fr,t,k,u):
        if t<s.t0:return fr
        q=(t-s.t0)/s.dt;v=int(round(s.a+(s.b-s.a)*(1-(1-np.clip(q,0,1))**2.4)));tx=f'{v:,}';w=sum(s.adv if c!=',' else 52 for c in tx);x=W/2-w/2;A=float(np.clip((t-s.t0)/.12,0,1));b=1+.16*np.exp(-max(t-s.t0-s.dt,0)*9) if q>=1 else 1+.02*np.sin(t*60)
        for c in tx:
            a=s.adv if c!=',' else 52;i=P('d_'+('c' if c==',' else c));cx=x+a/2;cx=W/2+(cx-W/2)*b;fr=over(fr,i,int(cx-i.shape[1]/2),s.y,A,float(b));x+=a
        return fr
def rate(t0=.15,hit=.62,msg=1.05,y=1180):
    """rating card: five empty stars, one falls in, then the comment"""
    def g(fr,t,k,u):
        if t<t0:return fr
        n='rt0' if t<hit else 'rt1' if t<msg else 'rt2';a=float(np.clip((t-t0)/.07,0,1));z=.55+.45*back((t-t0)/.24);dx=0
        if t>=hit:v=t-hit;z*=1+.05*np.exp(-v*10);dx=16*np.exp(-v*9)*np.sin(v*75)
        if t>=msg:v=t-msg;z*=1+.06*np.exp(-v*9)
        fr=over(fr,P(n),int(dx),y,a,float(z))
        if hit<=t<hit+.3:        # small burst where the only star lands
            q=(t-hit)/.3;L=np.zeros((H//4,W//4),np.float32);c=(int((540-2*(118+22))/4),int((y+185)/4));cv2.circle(L,c,int(10+42*q),1.,2,cv2.LINE_AA);L=cv2.GaussianBlur(L,(0,0),2.2);fr=fr+cv2.resize(L,(W,H))[...,None]*np.float32([90,215,255])*float(1-q)*1.6
        return fr
    return g
def choice(t0,press,y=1180,t1=99.,yes=None):
    """two dialogue buttons: ไม่ is locked. at 'press' he tries it, it shakes red, then ได้ครับ lights up at 'yes'"""
    yes=press+.42 if yes is None else yes
    def g(fr,t,k,u):
        if t<t0 or t>t1+.16:return fr
        o=1. if t<=t1 else 1-(t-t1)/.16
        for i,x in ((0,46),(1,534)):
            q=(t-t0-.07*i)/.24
            if q<=0:continue
            a=float(np.clip(q*3,0,1))*o;z=.55+.45*back(q);dx=0
            if i==0:n='ch_yes' if t>=yes else 'ch_yes0';z*=1+(.10*np.exp(-(t-yes)*8) if t>=yes else 0)
            else:
                v=t-press;n='ch_nox' if 0<=v<.55 else 'ch_no';dx=22*np.exp(-v*7)*np.sin(v*78) if v>=0 else 0;z*=1-.05*np.exp(-(v/.05)**2)
            fr=over(fr,P(n),int(x+dx),y,a,float(z))
        return fr
    return g
