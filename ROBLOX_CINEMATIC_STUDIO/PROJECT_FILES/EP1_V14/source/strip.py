"""strip.py cut first last step out [zoom box] : consecutive frames side by side (true motion check)"""
import cv2,sys,numpy as np
c,a,b,s,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];A=[]
for k in range(a,b,s):
    i=cv2.imread(f'fr/{c}_{k:03d}.jpg')
    if i is None:continue
    i=cv2.resize(i,(243,432),interpolation=3);cv2.putText(i,str(k),(6,22),0,.6,(0,0,255),2);A.append(i)
while len(A)%8:A.append(A[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(A[i:i+8]) for i in range(0,len(A),8)]))
