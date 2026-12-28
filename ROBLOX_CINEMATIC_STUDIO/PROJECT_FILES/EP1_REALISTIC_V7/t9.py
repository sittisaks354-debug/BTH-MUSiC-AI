import sys;sys.argv=['x','0','1']
import up9,cv2,time,numpy as np
for x in('edge_006','ride_004','shopw_006'):
    t=time.time();up9.one(f'fr/{x}.exr');print(x,time.time()-t,cv2.imread(f'sr/{x}.jpg').shape)
cv2.imwrite('t9.jpg',cv2.resize(np.hstack([cv2.imread(f'sr/{x}.jpg') for x in('edge_006','ride_004','shopw_006')]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
