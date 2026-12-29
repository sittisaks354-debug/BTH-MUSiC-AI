"""act14.py : acting. everything moves from hips to fingers; feet are planted in the world and only move when they step"""
from set14 import *
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/e13')
import json
E_='/tmp/claude-0/s/924393148190/scratchpad/ep60/'
def ss(a,b,t):return float(sm((t-a)/max(b-a,1e-6)))
def key(t,*K):
    """(time,value) keys with soft in and out; values may be tuples"""
    if t<=K[0][0]:return np.float64(K[0][1])
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b:u=ss(a,b,t);return np.float64(x)*(1-u)+np.float64(y)*u
    return np.float64(K[-1][1])
def hit(t,t0,amp=1.,f=3.2,d=5.):q=t-t0;return 0. if q<0 else amp*math.exp(-q*d)*math.sin(q*f*2*math.pi)
def pulse(t,t0,d=6.):q=t-t0;return 0. if q<0 else math.exp(-q*d)*(1-math.exp(-q*40))
def nz(t,s=0,f=1.):return math.sin(t*f*2.1+s)*.5+math.sin(t*f*3.7+s*2.3)*.3+math.sin(t*f*6.1+s*4.1)*.2
def bl(t,*T):return max([math.exp(-((t-a)/.055)**2) for a in T]+[0.])
_m={}
def talk(vid,off,t):
    """mouth from the recorded voice itself: how open, how wide"""
    if vid not in _m:
        import os,vis;f=f'{E_}vox/use13/{vid}.wav';_m[vid]=vis.mouth(f if os.path.exists(f) else f'{E_}vox/use/{vid}.wav',fps=30)
    m=_m[vid];i=(t-off)*30;j=int(math.floor(i));n=len(m['o'])
    if j<0 or j>=n-1:return 0.,1.
    u=i-j;return float(m['o'][j]*(1-u)+m['o'][j+1]*u),float(m['w'][j]*(1-u)+m['w'][j+1]*u)
class Actor:
    def __init__(a,s,at=(0,0,0),yaw=0,w=.30):a.s=s;a.at=np.float64(at);a.yaw=yaw;a.S=[];a.w=w;a.off={'L':(w,-.02,0),'R':(-w,.05,0)};a.plan={'L':[],'R':[]};a.hold=None;a.kick=0
    def spot(a,sd,at=None,yaw=None):at=a.at if at is None else np.float64(at);y=rad(a.yaw if yaw is None else yaw);o=np.float64(a.off[sd])*a.s.scale;return np.array([at[0]+o[0]*math.cos(y)-o[1]*math.sin(y),at[1]+o[0]*math.sin(y)+o[1]*math.cos(y),at[2]+.24*a.s.scale])
    def step(a,sd,t0,t1,at,yaw,h=.22):a.plan[sd].append((t0,t1,a.spot(sd,at,yaw),yaw,h));return a
    def foot(a,sd,t):
        p=a.spot(sd);y=a.yaw;pit=0
        for t0,t1,q,yw,h in a.plan[sd]:
            if t>=t1:p,y=q,yw
            elif t>t0:u=(t-t0)/(t1-t0);e=ss(0,1,u);p=p*(1-e)+q*e;p=p+np.float64([0,0,h*math.sin(math.pi*u)*a.s.scale]);y=y*(1-e)+yw*e;pit=22*math.sin(math.pi*2*min(u*1.15,1))*(1-.35*u);break
            else:break
        return p,y,pit
    def go(a,t,pose=None,sit=0.,lean=(0,0),hips=(0,0,0),spine=(0,0,0),chest=(0,0,0),head=(0,0,0),hands=None,sw=(0,0),wr=((0,0,0),(0,0,0)),arms=None,grab=0,at=None,yaw=None,face=None,breathe=1.):
        """body follows the feet: hips hang between the two feet unless told otherwise"""
        s=a.s;fL,yL,pL=a.foot('L',t);fR,yR,pR=a.foot('R',t);mid=(fL+fR)/2;air=min(fL[2],fR[2])-.24*s.scale
        at=np.float64([mid[0],mid[1],air]) if at is None else np.float64(at);yaw=(yL+yR)/2 if yaw is None else yaw;br=math.sin(t*3.4+s.scale*7)*breathe
        p=dict(root=(0,0,yaw),at=tuple(at),sit=(lean[0],lean[1],-.035-sit+.006*br),hips=hips,spine=tuple(np.float64(spine)+[.4*br,0,0]),chest=tuple(np.float64(chest)+[-.8*br,0,0]),head=tuple(np.float64(head[:3])+[.4*br,0,0])+tuple(head[3:]))
        if arms:p.update(arms)
        else:p.update(shL=(0,-7+br,0),shR=(0,7-br,0),elL=(-12,0,0),elR=(-12,0,0))
        G=s.mats4(p);s.leg(G,'L',fL,yL-yaw,pL);s.leg(G,'R',fR,yR-yaw,pR);a.G=G
        if hands:
            H=hands(G) if callable(hands) else hands
            for i,sd in enumerate('LR'):
                if H[i] is not None:(s.grab if grab else s.arm)(G,sd,H[i],sw[i],wr[i])
        if face:s.f.update(face)
        s.put(G);return G
def W4(G,n,loc,r=(0,0,0)):return G[n]@E4(r,loc)
def onbody(a,box,size,t,loc=(0,-.86,-.52),r=(0,0,0),grip=.30,wide=0,back=.36):
    """a box carried against the belly; the hands are on its two sides, so box and hands can never part"""
    def f(G):
        m=W4(G,'chest',loc,r);S_=a.s.scale;m[:3,:3]/=S_;box.at(m);w,d,h=size;q=lambda s:(m@np.array([s*(w/2+.13+wide),back,h*grip+.06,1]))[:3];a.box=m;return q(1),q(-1)
    return f
