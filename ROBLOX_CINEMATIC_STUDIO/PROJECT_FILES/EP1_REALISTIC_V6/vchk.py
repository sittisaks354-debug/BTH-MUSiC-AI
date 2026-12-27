# is every line still intelligible inside the finished mix?
import re,difflib
from tr import m,pcm
from edl6 import *
from voice7 import L
c=lambda s:re.sub(r'[^\u0e00-\u0e7f0-9]','',s);a=pcm('mix6.wav')
for e in E:
    for k,t in e[2]:
        s=int((ST[e[0]]+t-.1)*16000);x=a[s:s+int((5.2 if k==17 else DUR[e[0]]-t+.1)*16000)];h=''.join(q.text for q in m.transcribe(x,language='th',beam_size=2)[0]);print(k,round(difflib.SequenceMatcher(None,c(L[k][2]),c(h)).ratio(),2),h,flush=True)
