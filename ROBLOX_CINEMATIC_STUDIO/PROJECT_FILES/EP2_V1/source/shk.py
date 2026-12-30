import sys;sys.argv=['x']
from shots3 import *
import perf,math;from edl2 import *
print('KICK',perf.KICK);h=lambda s:sum(map(ord,s))%17
for e in E:
    s=e[0];b=[(k,round(max(abs(x) for x in perf.shake(k/30+h(s))),3)) for k in range(N30(s))];b=[q for q in b if q[1]>5e-4]
    if b:print(s,'frames',b[0][0],'-',b[-1][0],'of',N30(s),'size',max(x for _,x in b))
