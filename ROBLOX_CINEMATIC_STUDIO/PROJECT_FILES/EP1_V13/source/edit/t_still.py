"""t_still.py pic x0 y0 x1 y1 zoom out.jpg : the living face laid on its own key picture (no clip needed): open, half closed, closed"""
import sys,cv2,numpy as np
cv2.setNumThreads(1);E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx']
from live import Live
from ann import A
c=sys.argv[1];x0,y0,x1,y1=[int(float(v)*1.875) for v in sys.argv[2:6]];z=float(sys.argv[6]);a=A[c]
K=cv2.resize(cv2.imread(f'{E}v13/o/{c}.png'),(1080,1920),interpolation=cv2.INTER_CUBIC);L=Live(K,a);Q=np.float32(a['quad'])*1.875;R=[cv2.resize(K[y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)]
for b in(0.,.25,.6,1.):
    y=L.put(K.astype(np.float32),Q,L.plate(o=0.,w=1.,b=b,g=(0.,.1,1.)),b=b);y=np.clip(y,0,255).astype('u1')[y0:y1,x0:x1];R.append(cv2.resize(y,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC))
cv2.imwrite(sys.argv[7],np.hstack(R),[1,92]);print(np.hstack(R).shape)
