import sys,glob,cv2,numpy as np
out,h,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sum([sorted(glob.glob(g)) for g in sys.argv[4:]],[]);L=[]
for f in F:i=cv2.imread(f);i=cv2.resize(i,(h*9//16,h),interpolation=3);cv2.putText(i,f.split('/')[-1][:-4],(4,14),0,.42,(0,0,0),3);cv2.putText(i,f.split('/')[-1][:-4],(4,14),0,.42,(255,255,255),1);L.append(i)
while len(L)%c:L.append(L[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
