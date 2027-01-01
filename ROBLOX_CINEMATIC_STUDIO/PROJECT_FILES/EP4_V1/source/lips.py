"""lips.py out shot:cx0:cx1:cy0:cy1:k0:k1[:w] ... : face part of the raw frames, every 3rd frame (10 per second)"""
import cv2,sys,numpy as np
o=sys.argv[1];I=[]
for a in sys.argv[2:]:
    q=a.split(':');s=q[0];x0,x1,y0,y1,k0,k1=map(int,q[1:7])
    for k in range(k0,k1,3):
        im=cv2.imread(f'/dev/shm/fr4/{s}_{k:03d}.webp')
        if im is None:continue
        im=cv2.resize(im[y0:y1,x0:x1],(170,170),interpolation=3);cv2.putText(im,f'{s} {k}',(4,14),0,.42,(0,255,255),1,cv2.LINE_AA);I.append(im)
while len(I)%10:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+10]) for i in range(0,len(I),10)]),[1,90]);print(len(I))
