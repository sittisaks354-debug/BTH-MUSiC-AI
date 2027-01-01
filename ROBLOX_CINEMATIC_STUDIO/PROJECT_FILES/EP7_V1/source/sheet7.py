"""sheet7.py out.jpg cols width shot:a:b:step ... : real rendered frames with their number"""
import sys,cv2,numpy as np
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);I=[]
for q in sys.argv[4:]:
    s,a,b,st=(q.split(':')+['0','999','1'])[:4] if q.count(':')==3 else q.split(':')
    for k in range(int(a),int(b),int(st)):
        x=cv2.imread(f'/dev/shm/fr7/{s}_{k:03d}.webp')
        if x is None:continue
        x=cv2.resize(x,(w,round(w*16/9)),interpolation=3)
        for col,t in(((0,0,0),3),((80,255,255),1)):cv2.putText(x,f'{s} {k}',(4,16),0,.45,col,t)
        I.append(x)
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88])
