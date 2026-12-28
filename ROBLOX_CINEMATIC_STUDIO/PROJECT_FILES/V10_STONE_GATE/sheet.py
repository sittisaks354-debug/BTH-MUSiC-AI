import cv2,glob,numpy as np,sys
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));n=int(sys.argv[3]);w=int(sys.argv[4]);r=[cv2.resize(cv2.imread(x),(w,w*16//9),interpolation=3) for x in f];r+=[r[0]*0]*(-len(r)%n);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
