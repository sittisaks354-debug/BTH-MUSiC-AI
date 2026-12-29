import cv2,numpy as np,sys
D=sys.argv[2];L=sys.argv[3:];A=[]
for i in L:
    a=cv2.imread(''+D+'/%s.jpg'%i);a=np.zeros((576,324,3),'u1') if a is None else cv2.resize(a,(324,576),interpolation=3);cv2.putText(a,i,(6,24),0,.7,(0,0,255),2);A.append(a)
while len(A)%6:A.append(A[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(A[i:i+6]) for i in range(0,len(A),6)]))
