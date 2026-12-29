"""nose.py in.png out.png x0 y0 x1 y1 [amount] : the wedge nose keeps its shape and light but its colour comes back towards the skin around it (rule 94)"""
import sys,cv2,numpy as np
def tone(im,b,k=.5):
    x0,y0,x1,y1=b;c=im[y0:y1,x0:x1].astype(np.float32);L=cv2.cvtColor(c/255,cv2.COLOR_BGR2LAB);h,w=c.shape[:2]
    e=np.ones((h,w),bool);e[int(h*.18):int(h*.82),int(w*.18):int(w*.82)]=0;s=np.median(L[e&(L[...,0]>35)],0)        # skin around it
    d=np.hypot(L[...,1]-s[1],L[...,2]-s[2]);m=np.clip((d-7)/9,0,1)*np.float32((L[...,2]>s[2]+3));m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),(0,0),.8)[...,None]*k
    ab=L[...,1:]*(1-m)+(s[1:]+(L[...,1:]-s[1:])*.25)*m;o=cv2.cvtColor(np.dstack([L[...,:1]+m*4,ab]).astype(np.float32),cv2.COLOR_LAB2BGR)*255;im=im.copy();im[y0:y1,x0:x1]=np.uint8(np.clip(o,0,255));return im
if __name__=='__main__':
    a=sys.argv;im=cv2.imread(a[1]);cv2.imwrite(a[2],tone(im,[int(v) for v in a[3:7]],float(a[7]) if len(a)>7 else .5))
