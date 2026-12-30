"""view.py file out t0 t1 step cols : sheet of frames"""
import sys,cv2,numpy as np
f,o,a,b,st,c=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);v=cv2.VideoCapture(f);v.set(1,int(a*30));F=[]
for k in range(int(a*30),int(b*30)):
    r,i=v.read()
    if not r:break
    if (k-int(a*30))%st==0:i=cv2.resize(i,(2400//c,2400//c*16//9),interpolation=3);cv2.putText(i,'%.1f'%(k/30),(4,18),0,.55,(0,255,255),1);F.append(i)
F+=[F[0]*0]*(-len(F)%c);cv2.imwrite(o,np.vstack([np.hstack(F[i:i+c]) for i in range(0,len(F),c)]),[1,87])
