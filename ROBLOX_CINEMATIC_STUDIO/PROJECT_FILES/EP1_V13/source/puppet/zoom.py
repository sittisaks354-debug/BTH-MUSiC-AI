"""zoom.py CUT x y w h f...: 100 % crops (1080 px) of raw puppet frames"""
import sys,cv2,numpy as np,pup13,edl;pup13.VF=edl.vf;cv2.setNumThreads(2);c=sys.argv[1];x,y,w,h=map(int,sys.argv[2:6]);S=pup13.base(c);n=edl.D[c]['n']
cv2.imwrite(f'qc/z_{c}.jpg',np.hstack([np.clip(S(int(f)/30,int(f),int(f)/(n-1)),0,255)[y:y+h,x:x+w] for f in sys.argv[6:]]).astype(np.uint8),[1,90])
