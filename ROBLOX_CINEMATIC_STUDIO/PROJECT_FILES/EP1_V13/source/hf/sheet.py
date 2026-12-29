"""sheet.py clip.mp4 out.jpg [x0 y0 x1 y1] : 6 frames, whole + zoom"""
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]);F=[]
while 1:
    k,f=c.read()
    if not k:break
    F.append(f)
print(len(F),F[0].shape,c.get(5));I=np.linspace(0,len(F)-1,6).astype(int);h=560;w=int(F[0].shape[1]*h/F[0].shape[0]);r=[np.hstack([cv2.resize(F[i],(w,h),interpolation=cv2.INTER_AREA) for i in I])];S=F[0].shape[0]/1024
b=list(map(float,sys.argv[3:]))
for k in range(0,len(b),4):
    x0,y0,x1,y1=[int(v*S) for v in b[k:k+4]];r.append(np.hstack([cv2.resize(F[i][y0:y1,x0:x1],(w,int((y1-y0)*w/(x1-x0))),interpolation=cv2.INTER_CUBIC) for i in I]))
cv2.imwrite(sys.argv[2],np.vstack(r),[1,90])
