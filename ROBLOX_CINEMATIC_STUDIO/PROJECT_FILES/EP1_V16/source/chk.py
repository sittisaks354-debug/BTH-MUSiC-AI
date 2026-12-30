"""chk.py shot... : 10 real frames per second of each finished shot in one sheet"""
import sys,cv2,numpy as np,edl
for s in sys.argv[1:]:
    n=edl.N30(s);F=[cv2.imread('fr/%s_%03d.webp'%(s,k)) for k in range(0,n,3)];m=[k*3 for k,f in enumerate(F) if f is None];F=[cv2.resize(f,(216,384),interpolation=3) for f in F if f is not None]
    for i,f in enumerate(F):cv2.putText(f,'%.1f'%(i/10),(4,20),0,.6,(0,255,255),1)
    while len(F)%11:F.append(F[0]*0)
    cv2.imwrite('q/c_%s.jpg'%s,np.vstack([np.hstack(F[i:i+11]) for i in range(0,len(F),11)]),[1,88]);print(s,n,'missing',m,'mean',round(float(np.mean([f.mean() for f in F])/255),3))
