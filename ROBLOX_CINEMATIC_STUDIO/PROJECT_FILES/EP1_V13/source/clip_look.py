"""clip_look.py clipdir out.jpg [frames] : frames of a raw clip side by side + how much detail and face sharpness survive compared with frame 0"""
import sys,os,cv2,numpy as np
d,o=sys.argv[1:3];n=len([f for f in os.listdir(d) if f.endswith('.png')]);ks=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [round(i*(n-1)/6) for i in range(7)]
F=[cv2.imread(f'{d}/{k:03d}.png') for k in range(n)];lap=lambda f:cv2.Laplacian(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.CV_32F).std();mv=[np.abs(F[i+1].astype('f4')-F[i]).mean()/255 for i in range(n-1)]
print('frames',n,'detail kept',[round(lap(F[k])/lap(F[0]),2) for k in ks],'motion/frame mean',round(float(np.mean(mv)),4),'max',round(float(max(mv)),4),'bright',[round(float(F[k].mean()/255),2) for k in ks])
h=760;I=[]
for k in ks:f=cv2.resize(F[k],(round(480*h/832),h),interpolation=cv2.INTER_AREA);cv2.putText(f,str(k),(6,26),0,.9,(0,255,255),2);I.append(f)
cv2.imwrite(o,np.hstack(I),[1,92])
