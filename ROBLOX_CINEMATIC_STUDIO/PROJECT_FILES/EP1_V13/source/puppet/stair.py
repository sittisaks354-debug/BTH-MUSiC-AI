"""stair.py : the empty staircase (no customer): soft wall behind, railing painted new in the light of the picture"""
import cv2,numpy as np
o=np.float32(cv2.imread('pup/stair0.png'));Z=1.875
P=lambda L:np.int32(np.float32([(400+x/.8,y/.8) for x,y in L]))
m=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(m,[P([(92,600),(178,350),(300,290),(400,205),(560,140),(560,505),(545,500),(390,605),(270,690),(95,825)])],255);m=cv2.GaussianBlur(np.float32(m)/255,(0,0),7)[...,None]
# everything behind the railing is out of focus: a bright window wall, warm at the left, cooler shade to the right
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);b=cv2.GaussianBlur(o,(0,0),26);u=np.clip((xx-520)/560,0,1)[...,None];v=np.clip((yy-250)/700,0,1)[...,None]
w=np.float32([196,222,232])*(1-u)+np.float32([150,186,190])*u;w=w*(1.10-.16*v);w=w+26*np.exp(-(((xx-660)/70)**2+((yy-760)/170)**2))[...,None];bg=b*.35+w*.65
win=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(win,[P([(178,365),(300,420),(300,720),(178,760)])],255);cv2.fillPoly(win,[P([(196,392),(236,410),(236,730),(196,750)]),P([(246,415),(288,433),(288,700),(246,725)])],90);win=cv2.GaussianBlur(np.float32(win)/255,(0,0),6)[...,None];bg=bg*(1-win*.30)+np.float32([120,140,150])*win*.30
o=o*(1-m)+bg*m
def bar(p,q,w0,w1,c=(46,82,14),hi=(104,150,66)):
    """a round painted steel bar between two points, wider towards us"""
    global o
    p,q=np.float32(p),np.float32(q);d=q-p;L=np.hypot(*d);t=np.clip(((xx-p[0])*d[0]+(yy-p[1])*d[1])/L**2,0,1);s=((xx-p[0])*d[1]-(yy-p[1])*d[0])/L;r=(w0+(w1-w0)*t)/2;e=np.hypot(xx-(p[0]+t*d[0]),yy-(p[1]+t*d[1]))
    a=np.clip(r-e+.5,0,1);a=cv2.GaussianBlur(a,(0,0),.9)[...,None];z=np.clip(s/r,-1,1);n=np.sqrt(np.clip(1-z*z,0,1));l=np.clip(.45*n-.55*z,0,1);C=np.float32(c)*(.55+.75*n[...,None])+(np.float32(hi)-np.float32(c))*l[...,None]**2*1.0;f=np.clip((900-xx)/420,0,1)[...,None]*.35;C=C*(1-f)+np.float32([120,190,130])*f;o=o*(1-a)+C*a
R=lambda x:(400+x/.8,(610-(x-135)*(610-190)/405)/.8)
for x,y in[(152,790),(194,757),(234,722),(274,692),(316,660),(358,628),(400,600),(446,566),(496,530),(548,498)]:bar(R(x-7),(400+x/.8,y/.8),9+x*.011,12+x*.012)
bar(R(133),R(575),20,34);bar(R(133),(400+140/.8,625/.8),20,16)
rng=np.random.RandomState(1);o=o+cv2.GaussianBlur(np.float32(rng.normal(0,3,o.shape[:2])),(0,0),.9)[...,None]*m;cv2.imwrite('pup/stair.png',np.uint8(np.clip(o,0,255)));cv2.imwrite('qc/s1.jpg',np.hstack([cv2.imread('pup/stair.png')[:1100,400:],cv2.imread('ku/S10.png')[:1100,400:],cv2.imread('ku/S11.png')[:1100,400:]]))
