import sys,cv2,numpy as np,os;A=sys.argv;sys.argv=['x','0','1']
from up9 import grade,B
im=[]
for a in A[2:]:
    s=a.split('_')[0];p=B+f"v9/{'fr30' if a.startswith('+') else 'fr'}/{a.lstrip('+')}.exr"
    if os.path.exists(p):im.append(cv2.putText(cv2.resize(grade(p,s.lstrip('+')),(200,356),interpolation=cv2.INTER_AREA),a,(4,14),0,.42,(0,255,255),1))
c=11;im+=[np.zeros_like(im[0])]*(-len(im)%c);cv2.imwrite(A[1],np.vstack([np.hstack(im[i:i+c]) for i in range(0,len(im),c)]),[1,88])
