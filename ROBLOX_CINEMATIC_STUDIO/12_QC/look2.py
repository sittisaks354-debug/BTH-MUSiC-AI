"""look2.py film outprefix [fps] : the whole film, fps pictures a second, 50 per sheet, with the time. Also the colour numbers of rule 149"""
import cv2,numpy as np,sys
f,o=sys.argv[1:3];r=float(sys.argv[3]) if len(sys.argv)>3 else 2
c=cv2.VideoCapture(f);n=int(c.get(7));I=[];st=int(round(30/r));B=[]
for k in range(n):
    c.grab()
    if (k-st//4)%st:continue
    x=c.retrieve()[1];y=cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA);z=y/255.;B.append((z.mean(),z[...,2].mean()-z[...,0].mean(),np.percentile(z,95),np.percentile(z,5),cv2.cvtColor(y,cv2.COLOR_BGR2HSV)[...,1].mean()/255,cv2.cvtColor(y,cv2.COLOR_BGR2GRAY).std()/255))
    cv2.putText(y,f'{k/30:.1f}',(4,474),0,.5,(0,0,0),3);cv2.putText(y,f'{k/30:.1f}',(4,474),0,.5,(80,255,255),1);I.append(y)
for i in range(0,len(I),50):
    J=I[i:i+50]
    while len(J)%10:J.append(np.zeros_like(J[0]))
    cv2.imwrite(f'{o}{i//50}.jpg',np.vstack([np.hstack(J[a:a+10]) for a in range(0,len(J),10)]),[1,85])
print('frames',n,'bright %.3f red-blue %.3f white95 %.2f black5 %.2f sat %.2f contrast %.3f'%tuple(np.mean(B,0)),'sheets',(len(I)+49)//50)
