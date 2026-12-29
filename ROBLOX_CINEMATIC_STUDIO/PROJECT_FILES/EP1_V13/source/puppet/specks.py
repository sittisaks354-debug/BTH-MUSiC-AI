"""specks.py : takes tiny dark scratches off smooth skin in the HD pictures (original kept as *_scr.png)"""
import cv2,numpy as np,shutil,os,sys
O=[]
FACE=dict(S05=[(640,120,1010,500),(100,640,560,1130)],S11=[(100,780,560,1130)],S12=[(0,300,740,760)])      # only faces: rain drops, stone and cardboard keep their marks
for p in sys.argv[1:]:
    f=f'ku/{p}.png';b=f'ku/{p}_scr.png'
    if not os.path.exists(b):shutil.copy(f,b)
    a=cv2.imread(b);g=cv2.GaussianBlur(cv2.cvtColor(a,6),(3,3),0);h=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((17,17)));n,l,s,_=cv2.connectedComponentsWithStats(cv2.dilate((h>7).astype(np.uint8),np.ones((3,3))));M=np.zeros(g.shape,np.uint8);k=0
    for i in range(1,n):
        x,y,w,q,A=s[i]
        if not any(X0<=x<X1 and Y0<=y<Y1 for X0,Y0,X1,Y1 in FACE[p]):continue
        if A>420 or max(w,q)>46 or A<12:continue
        x0,y0,x1,y1=max(x-9,0),max(y-9,0),x+w+9,y+q+9;m=l[y0:y1,x0:x1]==i;r=a[y0:y1,x0:x1][~cv2.dilate(m.astype(np.uint8),np.ones((5,5))).astype(bool)].astype(np.float32)
        if len(r)<20 or r.std(0).max()>9:continue
        B,G,R=r.mean(0)
        if not(R>G+14 and G>B-26 and R>105 and G>75 and R-B<120):continue          # skin only, not cardboard or cloth seams
        M[y0:y1,x0:x1][m]=1;k+=1
        if len(O)<14:O.append((p,x,y))
    a=cv2.inpaint(a,cv2.dilate(M,np.ones((5,5))),4,cv2.INPAINT_TELEA);cv2.imwrite(f,a);v=cv2.imread(b);c,_=cv2.findContours(cv2.dilate(M,np.ones((19,19))),0,2);cv2.drawContours(v,c,-1,(255,0,255),3);cv2.imwrite(f'qc/sp_{p}.jpg',cv2.resize(v,(480,853)));print(p,k)
