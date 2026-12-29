"""grid.py out.jpg id x0 y0 x1 y1 [id ...] : zoomed crops with a pixel ruler, to mark face planes by eye"""
import sys,cv2,numpy as np
a=sys.argv[2:];o=[]
for i in range(0,len(a),5):
    n,(x0,y0,x1,y1)=a[i],map(int,a[i+1:i+5]);im=cv2.imread(n if '/' in n else f'o/{n}.png')[y0:y1,x0:x1];k=900/max(im.shape[:2]);z=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    st=10 if x1-x0<=260 else 20
    for x in range((x0//st+1)*st,x1,st):
        c=(255,255,255) if x%50 else (0,255,255);X=int((x-x0)*k);cv2.line(z,(X,0),(X,z.shape[0]),c,1,cv2.LINE_AA) if x%50==0 else cv2.line(z,(X,0),(X,7),c,1)
        if x%50==0:cv2.putText(z,str(x),(X+2,14),0,.5,(0,0,0),3);cv2.putText(z,str(x),(X+2,14),0,.5,c,1)
    for y in range((y0//st+1)*st,y1,st):
        c=(255,255,255) if y%50 else (0,255,255);Y=int((y-y0)*k);cv2.line(z,(0,Y),(z.shape[1],Y),c,1,cv2.LINE_AA) if y%50==0 else cv2.line(z,(0,Y),(7,Y),c,1)
        if y%50==0:cv2.putText(z,str(y),(2,Y-3),0,.5,(0,0,0),3);cv2.putText(z,str(y),(2,Y-3),0,.5,c,1)
    o.append(cv2.copyMakeBorder(z,0,900-z.shape[0],0,900-z.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite(sys.argv[1],np.hstack(o),[1,90])
