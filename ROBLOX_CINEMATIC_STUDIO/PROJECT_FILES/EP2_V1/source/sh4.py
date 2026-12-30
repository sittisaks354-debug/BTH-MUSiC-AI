"""sh4.py out step shot... : raw frames every `step` frames, 8 per row, frame number on each"""
import cv2,sys,numpy as np,glob
o,st,S=sys.argv[1],int(sys.argv[2]),sys.argv[3:];I=[]
for s in S:
    for f in sorted(glob.glob(f'fr/{s}_*.webp'))[::st]:
        im=cv2.resize(cv2.imread(f),(225,400),interpolation=3);cv2.putText(im,f[3:-5],(6,16),0,.45,(0,255,255),1,cv2.LINE_AA);I.append(im)
while len(I)%8:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)]),[1,88]);print(len(I))
