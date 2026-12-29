"""own textures: polished terrazzo floor and two-tone painted plaster with wear, written next to the CC0 photo textures"""
import numpy as np,cv2
X='/tmp/claude-0/s/924393148190/scratchpad/v8/tx/';R=np.random.default_rng(7);N=1024
def tileblur(a,s):return cv2.GaussianBlur(np.tile(a,(3,3,1) if a.ndim==3 else (3,3)),(0,0),s)[N:2*N,N:2*N]
def fbm(o=(4,8,16,32,64,128),g=.55):
    n=np.zeros((N,N),'f4');a=1.
    for k in o:q=R.random((k,k)).astype('f4');n+=a*cv2.resize(np.tile(q,(3,3)),(3*N,3*N),interpolation=cv2.INTER_CUBIC)[N:2*N,N:2*N];a*=g
    return (n-n.min())/(n.max()-n.min())
# terrazzo : cement ground, irregular stone chips of many sizes, wraps at the borders
b=np.full((N,N,3),(196,206,212),'f4')+(fbm((8,32,128))[...,None]-.5)*22;h=np.full((N,N),.5,'f4')
C=[(92,98,104),(60,64,72),(150,162,172),(236,240,242),(84,122,178),(120,150,186),(176,190,196),(70,88,120)]
for i in range(2600):
    r=R.choice([5,7,10,14,19],p=[.3,.3,.2,.13,.07]);c=C[R.integers(len(C))];x,y=R.integers(0,N,2);k=R.integers(5,8);an=np.sort(R.random(k)*6.283);p=np.stack([x+np.cos(an)*r*R.uniform(.6,1.15,k),y+np.sin(an)*r*R.uniform(.5,1.1,k)],1)
    c=tuple(float(v+R.uniform(-12,12)) for v in c)
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            if -40<x+ox<N+40 and -40<y+oy<N+40:cv2.fillPoly(b,[np.int32(np.round((p+[ox,oy])*8))],c,cv2.LINE_AA,3)
cv2.imwrite(X+'terrazzo13_diff.jpg',b.clip(0,255).astype('u1'),[1,95])
cv2.imwrite(X+'terrazzo13_rough.jpg',(255*(.20+.16*fbm((6,24,96)))).clip(0,255).astype('u1'),[1,95])
# painted plaster : soft roller marks, hairline cracks, a few scuffs
f=fbm();g=fbm((2,5,11,23));d=228+(f-.5)*18+(g-.5)*20;hgt=f.copy()*.5+fbm((64,128,256),.8)*.5
for _ in range(9):
    x,y=R.random(2)*N;a=R.random()*6.28;P=[]
    for _ in range(R.integers(20,60)):a+=R.normal(0,.35);x+=np.cos(a)*9;y+=np.sin(a)*9;P.append((x%N,y%N))
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        if abs(x0-x1)<50 and abs(y0-y1)<50:cv2.line(d,(int(x0),int(y0)),(int(x1),int(y1)),176.,1,cv2.LINE_AA);cv2.line(hgt,(int(x0),int(y0)),(int(x1),int(y1)),.1,2,cv2.LINE_AA)
for _ in range(70):x,y=R.integers(0,N,2);l=R.integers(8,46);a=R.normal(0,.5);cv2.line(d,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(R.uniform(188,206)),1,cv2.LINE_AA)
D=np.stack([d*.985,d*.995,d],-1);cv2.imwrite(X+'paint13_diff.jpg',D.clip(0,255).astype('u1'),[1,95]);cv2.imwrite(X+'paint13_rough.jpg',(255*(.52+.2*f)).clip(0,255).astype('u1'),[1,95])
hb=tileblur(hgt.astype('f4'),1.1);gx=(np.roll(hb,-1,1)-np.roll(hb,1,1))*7;gy=(np.roll(hb,-1,0)-np.roll(hb,1,0))*7;n=np.stack([-gx,gy,np.ones_like(gx)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);cv2.imwrite(X+'paint13_nor_gl.png',((n*.5+.5)*255).round().astype('u1')[...,::-1])
print('ok',(d.min(),d.max()))
