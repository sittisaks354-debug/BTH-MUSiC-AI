"""t_gaze.py out.jpg pic x0 y0 x1 y1 zoom [pic ...]: straight, left, right, down, shocked"""
import sys,cv2,numpy as np
cv2.setNumThreads(1);E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx']
from live import Live
from ann import A
R=[];v=sys.argv[2:];H0=300
for i in range(0,len(v),6):
    c=v[i];x0,y0,x1,y1=[int(float(q)*1.875) for q in v[i+1:i+5]];z=float(v[i+5]);a=A[c];K=cv2.resize(cv2.imread(f'{E}v13/o/{c}.png'),(1080,1920),interpolation=cv2.INTER_CUBIC);L=Live(K,a);Q=np.float32(a['quad'])*1.875;r=[]
    for g in((0,0,1),(-1,0,1),(1,0,1),(0,1,1),(0,-1,1),(0,.3,.72)):
        y=L.put(K.astype(np.float32),Q,L.plate(g=g));r.append(cv2.resize(np.clip(y,0,255).astype('u1')[y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC))
    R.append(np.hstack(r))
w=min(r.shape[1] for r in R);cv2.imwrite(sys.argv[1],np.vstack([r[:,:w] for r in R]),[1,92]);print(w)
