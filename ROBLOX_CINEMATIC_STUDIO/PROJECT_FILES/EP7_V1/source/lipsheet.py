"""lipsheet.py out k:cx:cy:w ... : the speaker's face 10 times a second with the loudness of the recording as a bar"""
import cv2,sys,subprocess,numpy as np
from edl07 import *
W={k:(e[0],t) for e in E for k,t in e[2]};R=[]
for a in sys.argv[2:]:
    q=a.split(':');k=int(q[0]);cx,cy,w=map(float,q[1:4]);s,t0=W[k]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vf/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4');e=np.array([np.sqrt((x[i:i+1600]**2).mean()) for i in range(0,len(x),1600)]);e/=np.percentile(e,95)
    I=[]
    for i in range(-1,min(len(e)+2,24)):
        f=round((t0+i*.1+.05)*30)
        im=cv2.imread(f'/dev/shm/fr7/{s}_{f:03d}.webp')
        if im is None:I.append(np.zeros((130,84,3),'u1'));continue
        h,w_=im.shape[:2];r=int(w*w_/2);X=int(cx*w_);Y=int(cy*h);c=im[max(0,Y-r):Y+r,max(0,X-r):X+r];c=cv2.resize(c,(84,84),interpolation=3);b=np.zeros((46,84,3),'u1');v=min(1,e[i]) if 0<=i<len(e) else 0;b[46-int(40*v):,10:74]=(80,220,80);I.append(np.vstack([c,b]))
    while len(I)<25:I.append(np.zeros((130,84,3),'u1'))
    r_=np.hstack(I[:25]);cv2.putText(r_,f'{k} {s}',(3,14),0,.45,(0,255,255),1);R.append(r_)
cv2.imwrite(sys.argv[1],np.vstack(R),[1,92])
