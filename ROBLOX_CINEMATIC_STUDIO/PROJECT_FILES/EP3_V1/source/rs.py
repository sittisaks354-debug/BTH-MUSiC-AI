"""rs.py out step width cols shots... : contact sheet of real frames"""
import cv2,glob,sys,numpy as np
o,st,w,c=sys.argv[1],*map(int,sys.argv[2:5]);I=[]
for s in sys.argv[5:]:
    for f in sorted(glob.glob(f'/dev/shm/fr3/{s}_*.webp'))[::st]:
        i=cv2.resize(cv2.imread(f,cv2.IMREAD_REDUCED_COLOR_2),(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(i,f[13:-5],(4,14),0,.45,(0,255,255),1);I.append(i)
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,86]);print(o,len(I))
