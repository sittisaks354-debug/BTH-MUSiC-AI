"""strip.py out.jpg cut k0 k1 step [h] [x0 y0 x1 y1] : frames of a finished cut side by side"""
import sys,cv2,numpy as np
o,c=sys.argv[1:3];a,b,s=map(int,sys.argv[3:6]);h=int(sys.argv[6]) if len(sys.argv)>6 else 640;box=[int(x) for x in sys.argv[7:11]]
v=cv2.VideoCapture(f'seg/{c}.mp4');I=[];k=0
while 1:
    r,f=v.read()
    if not r:break
    if a<=k<=b and (k-a)%s==0:
        if box:f=f[box[1]:box[3],box[0]:box[2]]
        f=cv2.resize(f,(int(f.shape[1]*h/f.shape[0]),h),interpolation=cv2.INTER_AREA);cv2.putText(f,str(k),(6,24),0,.8,(0,255,255),2);I.append(f)
    k+=1
m=max(1,int(1900//I[0].shape[1]));R=[np.hstack(I[i:i+m]+[np.zeros_like(I[0])]*(m-len(I[i:i+m]))) for i in range(0,len(I),m)];cv2.imwrite(o,np.vstack(R),[1,90]);print(k,'frames',len(I),'shown')
