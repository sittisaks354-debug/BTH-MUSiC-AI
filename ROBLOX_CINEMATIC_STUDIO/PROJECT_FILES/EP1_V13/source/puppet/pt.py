"""pt.py CUT frames... : plain puppet frames as one sheet, first the matte"""
import sys,cv2,numpy as np,time,pup13,edl,puppet;pup13.VF=edl.vf;cv2.setNumThreads(2)
c=sys.argv[1];n=edl.D[c]['n'];S=pup13.base(c);S.load();K=[int(float(x)*(n-1)) for x in(sys.argv[2:] or [0,.2,.4,.6,.8,1])]
m=np.max([a.m for a in S.A.values()],0)[...,None];o=[cv2.resize(S.I*m+(1-m)*np.float32([255,0,255]),(400,711),interpolation=cv2.INTER_AREA),cv2.resize(S.P,(400,711),interpolation=cv2.INTER_AREA)];t=time.time()
for k in K:o.append(cv2.resize(S(k/30,k,k/max(n-1,1)),(400,711),interpolation=cv2.INTER_AREA))
print(c,round((time.time()-t)/len(K),2),'s per frame');cv2.imwrite(f'qc/pt_{c}.jpg',np.hstack(o),[1,88])
