import subprocess,cv2,numpy as np,os
from edl import *
from concurrent.futures import ThreadPoolExecutor as P
T=dict(a.split(':') for a in open('pre.args').read().split())
def j(i):
    o=f'pv/{i}.jpg';subprocess.run(['ffmpeg','-y','-v','error','-i',f'pt/{i}_9.0.jpg','-vf',f'setpts=PTS+{ST[i]+float(T[i])}/TB,ass=cap.ass:fontsdir=../ai/fonts','-frames:v','1','-q:v','2',o],check=True);return cv2.imread(o)
with P(4) as p:I=list(p.map(j,NEW))
S=[cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA) for x in I]
for k in range(3):cv2.imwrite(f'pv/sheet{k}.jpg',np.vstack([np.hstack(S[k*6:k*6+3]),np.hstack(S[k*6+3:k*6+6])]),[1,92])
