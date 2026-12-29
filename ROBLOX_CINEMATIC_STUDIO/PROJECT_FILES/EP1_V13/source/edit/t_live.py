"""t_live.py clip out.jpg f0,f1,.. x0 y0 x1 y1 [zoom]: own eyes and mouth of the key picture on the tracked face, on plain enlarged frames (quick look, no HD step)"""
import sys,os,cv2,numpy as np
cv2.setNumThreads(1)
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx']
import comp,fin
from live import Live
from ann import A
from geo import c2h
c,out=sys.argv[1:3];ks=[int(x) for x in sys.argv[3].split(',')];x0,y0,x1,y1=[int(v*1.875) for v in map(float,sys.argv[4:8])];z=float(sys.argv[8]) if len(sys.argv)>8 else 1.
a=A[c];T=comp.trk(c,c,a['quad'],comp.feats(a),top=a.get('top',.45));L=Live(comp.KU(c),a);R=[];q0=np.float32(a['quad']);print('corner shift',np.abs(T[-1]-T[0]).max(0).round(1))
for k in ks:
    f=cv2.resize(cv2.imread(f'v/{c}/{k:03d}.png'),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32);r=f.copy();Q=c2h(T[k],c)
    b=float(os.environ.get('B','0'));y=L.put(f,Q,L.plate(o=0.,w=1.,b=b),b=b);cv2.polylines(r,[np.int32(Q)],True,(0,255,255),2,cv2.LINE_AA)
    p=np.vstack([r[y0:y1,x0:x1],y[y0:y1,x0:x1]]);p=np.clip(cv2.resize(p,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC),0,255).astype('u1');cv2.putText(p,str(k),(6,24),0,.8,(0,255,255),2);R.append(p)
cv2.imwrite(out,np.hstack(R),[1,90]);print(np.hstack(R).shape)
