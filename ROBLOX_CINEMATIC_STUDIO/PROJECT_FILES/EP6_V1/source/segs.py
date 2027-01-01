"""segs.py out step width cols shots... : contact sheet of graded clips with their captions left out"""
import cv2,sys,numpy as np
o,st,w,c=sys.argv[1],*map(int,sys.argv[2:5]);I=[]
for s in sys.argv[5:]:
    v=cv2.VideoCapture(f'/dev/shm/ep6seg/{s}.mp4');k=0
    while 1:
        r=v.grab()
        if not r:break
        if k%st==0:
            i=cv2.resize(v.retrieve()[1],(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{s} {k/30:.2f}',(4,14),0,.45,(0,255,255),1);I.append(i)
        k+=1
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88]);print(o,len(I))
