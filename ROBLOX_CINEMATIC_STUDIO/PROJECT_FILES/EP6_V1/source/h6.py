"""EP.6 helpers shared by all shots"""
from world6 import *
from world5 import _rm
import shots2 as S2,edl06 as edl,mouth
from shots4 import run,DUST,wob,sitg
_V={}
def mv(k,t,a=.46):
    if k not in _V:_V[k]=mouth.track(D+f'ep06/vf/{k}.wav')
    i=(t-edl.AT[k][1]+.03)*40;e=_V[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
P2=math.pi/2
_LK=LK
def LK(p,q,fv,*a,**k):k['f']=k.get('f',2.8)*.60;return _LK(p,q,fv*1.17,*a,**k)
def tags(on,*J):[j['tag'].show(j['tag'].i,on) for j in J]
def both(J,x,y,z,pole=(1,-.5,-.2),w=0):[hand(J,sd,lambda s=s:T_(J,s*x,y,z)(),pole) for sd,s in(('L',1),('R',-1))]
LT_=lambda e,p,q,c=(1,.72,.36),s=.5:LAY(rl(p,q,e,c,s))
class Pan:
    """the frying pan that hangs on his pack"""
    def __init__(s):
        m=_rm('pan5',0x5a6070,.32,metal=.75);m2=_rm('pan6',0x30333c,.45,metal=.6);s.G=empty();prism(18,.34,.37,-.05,.06,m,0,0,s.G,.02);prism(18,.30,.33,.03,.065,m2,0,0,s.G,.0);tb(.70,.05,.10,_rm('pks',0x4a3020,.7),.68,.02,0,.02,s.G);tb(.10,.07,.14,m,.36,.02,0,.01,s.G)
class Pack6(Pack4):
    """his pack on his back: pan, blanket, lantern (lit), the flask of the porter called ton"""
    def __init__(s,J,lan=1,lit=1,pan=1):
        super().__init__(J,lan);s.J=J;s.pan=Pan() if pan else None;LATE.append(s.hk);s.k=1;belt(J)
        if lit and lan:s.lt=LAY(rl((0,0,0),(0,-5,0),0,(1,.56,.22),.5))
        else:s.lt=None
    def hk(s,t):
        bpy.context.view_layer.update()
        if s.pan:p=s.R.matrix_world@V((.72,0,.52));lie(s.pan.G,Matrix.Translation(p)@Matrix.Rotation(P2+.10*sin(t*5),4,'Y')@Matrix.Scale(.82,4))
def ren6(lan=1,lit=0,pan=1):
    n=ren();P=Pack6(n,lan,lit,pan);return n,P
def app(f):LATE.append(f);return f
def gleam(e=60,c=(1,.58,.22),s=.25):
    """a small point-like light that can be carried"""
    o=LAY(rl((0,3,3),(0,0,0),e,c,s));return o
def put(o,p,to=None):
    p=p if isinstance(p,V) else W(*p);o.location=p
    if to is not None:to=to if isinstance(to,V) else W(*to);o.rotation_mode='QUATERNION';o.rotation_quaternion=(to-p).to_track_quat('-Z','Y')
__all__=[k for k in globals() if not k.startswith('__')]
