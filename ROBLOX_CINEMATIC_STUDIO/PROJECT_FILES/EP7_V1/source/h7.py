"""EP.7 helpers shared by all shots"""
from world7 import *
from world5 import _rm
import edl07 as edl,mouth
_V7={}
def mv(k,t,a=.46):
    if k not in _V7:_V7[k]=mouth.track(D+f'ep07/vf/{k}.wav')
    i=(t-edl.AT[k][1]+.03)*40;e=_V7[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
__all__=[k for k in globals() if not k.startswith('__')]
