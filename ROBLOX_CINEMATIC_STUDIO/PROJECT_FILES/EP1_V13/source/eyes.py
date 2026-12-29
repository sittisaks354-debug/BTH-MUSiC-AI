"""eyes.py: the courier's eyes, always the same design (white block, brown block iris, dark pupil, square lights), painted into any picture.
paint(im, quad, look, size, light, right): im float BGR, quad = TL TR BR BL of the white part in pixels of im"""
import cv2,numpy as np
IRIS=dict(brown=((18,34,74),(40,84,150)),violet=((70,20,60),(190,90,150)),green=((40,60,20),(90,150,70)),blue=((90,50,20),(200,130,60)))     # dark top, lighter bottom (BGR)
def art(look=(0.,0.),size=1.,col='brown',h=512,asp=.9,lid=0.,hl=1.):
    """eye as a flat picture: BGR 0..1 and a mask of what is painted. asp = width / height"""
    w=int(h*asp);y,x=np.mgrid[0:h,0:w].astype(np.float32);u=(x+.5)/w;v=(y+.5)/h;a,b=[np.float32(c)/255 for c in IRIS[col]]
    I=np.ones((h,w,3),np.float32)*np.float32([.985,.985,.985]);I*=(1-.16*np.exp(-v/.10))[...,None]
    def box(cx,cy,bw,bh,r=.0,s=1.2):
        dx=(np.abs(u-cx)-bw/2)*w;dy=(np.abs(v-cy)-bh/2)*h;R=r*h;q=np.hypot(np.maximum(dx+R,0),np.maximum(dy+R,0))+np.minimum(np.maximum(dx+R,dy+R),0)-R;return np.clip(.5-q/s,0,1)[...,None]
    cx=.5+look[0];cy=.5+look[1];iw=.62*size;ih=1.04 if size>=.98 else .98*size;m=box(cx,cy,iw,ih,.05);g=np.clip((v-(cy-ih/2))/ih,0,1)[...,None];c=a*(1-g**1.2)+b*g**1.2;c=c*(1+.10*np.sin(u*62)[...,None]*g);I=I*(1-m)+c*m
    e=box(cx,cy,iw,ih,.05)-box(cx,cy,iw-.07,ih-.055,.04);I=I*(1-e*.75)+a*.45*e*.75
    m=box(cx,cy-.07*size,.33*size,.56*size,.03);I=I*(1-m)+np.float32([.045,.035,.055])*m
    if hl:
        m=box(cx+.155*size,cy-.25*size,.21*size,.25*size,.03)*hl;I=I*(1-m)+1.0*m
        m=box(cx-.19*size,cy+.31*size,.12*size,.11*size,.02)*hl;I=I*(1-m)+.93*m
    return I
def paint(im,quad,look=(0.,0.),size=1.,light=None,col='brown',hl=1.,edge=.6,shade=.0):
    q=np.float32(quad);wq=(np.linalg.norm(q[1]-q[0])+np.linalg.norm(q[2]-q[3]))/2;hq=(np.linalg.norm(q[3]-q[0])+np.linalg.norm(q[2]-q[1]))/2;A=art(look,size,col,asp=wq/hq,hl=hl);h,w=A.shape[:2]
    x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-3,0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+4,[im.shape[1],im.shape[0]]);S=4;D=np.float32([[S,0,-x0*S],[0,S,-y0*S],[0,0,1]]);M=D@cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q)
    r=h/(hq*S);A=cv2.GaussianBlur(A,(0,0),max(r*.42,.01)) if r>1.2 else A;sz=(int(x1-x0)*S,int(y1-y0)*S);o=cv2.warpPerspective(A,M,sz,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpPerspective(np.ones((h,w),np.float32),M,sz,flags=cv2.INTER_LINEAR);sz=(int(x1-x0),int(y1-y0));o=cv2.resize(o,sz,interpolation=cv2.INTER_AREA);m=cv2.resize(m,sz,interpolation=cv2.INTER_AREA)
    m=cv2.GaussianBlur(m,(0,0),edge)[...,None] if edge else m[...,None];R=im[y0:y1,x0:x1]
    if light is None:        # light of the old white of the eye
        k=m[...,0]>.9;p=R[k];l=p[p.mean(1)>=np.percentile(p.mean(1),70)].mean(0);light=np.clip(l/250.,.2,1.05)
    im[y0:y1,x0:x1]=R*(1-m)+o*255*np.float32(light)*m;return im,np.float32(light)
