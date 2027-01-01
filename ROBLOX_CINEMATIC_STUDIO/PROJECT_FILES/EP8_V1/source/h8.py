"""EP.8 helpers shared by all shots"""
from world8 import *
from world5 import _rm
import edl08 as edl,mouth
_V7={}
MOC={int(x) for x in __import__('re').findall(r"(\d+):\('โมจิ'",open(D+'ep08/voice8.py',encoding='utf8').read())}   # Mochi's lines: his mouth is a heavy lid, so it follows the voice a little softer than a lip
def mv(k,t,a=.46):return sum(w*_mv(k,t+d,a) for w,d in((.12,-.067),(.22,-.033),(.32,0),(.22,.033),(.12,.067))) if k in MOC else _mv(k,t,a)
def _mv(k,t,a=.46):
    if k not in _V7:_V7[k]=mouth.track(D+f'ep08/vf/{k}.wav')
    i=(t-edl.AT[k][1]+.03)*40;e=_V7[k]
    if not 0<=i<len(e)-1:return 0
    j=int(i);v=e[j]+(e[j+1]-e[j])*(i-j);return float(.15+(a*1.25-.15)*v) if v>.075 else 0
__all__=[k for k in globals() if not k.startswith('__')]
