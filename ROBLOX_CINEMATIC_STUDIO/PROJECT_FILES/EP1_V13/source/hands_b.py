"""hands_b.py : S06, S08, S12 : fingers -> solid block hands, noses nearer to the skin, tighter framing so that the four stairs shots are four different pictures"""
import sys,cv2,numpy as np,os;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');from blockhand import hand;import nose
B='/tmp/claude-0/s/924393148190/scratchpad/ep60/';O=B+'v13/o/';F=B+'v13/fix/'
def rd(i):
    k=O+i+'_raw.png';
    if not os.path.exists(k):cv2.imwrite(k,cv2.imread(O+i+'.png'))
    return cv2.imread(k)
def poly(p,s=.7,H=1024,W=576):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(p)*16)],255,cv2.LINE_AA,4);return cv2.GaussianBlur(np.float32(m)/255,(0,0),s)
def tone(im,p):
    q=np.float32(im)[poly(p,.01)>.9];l=q.mean(1);return tuple(np.median(q[l>=np.percentile(l,80)],0)*1.04),tuple(np.median(q[l<=np.percentile(l,14)],0)*.92)
def grain(im,src,sig,keep=None):
    """the clean new parts get the grain of the picture"""
    d=np.abs(im-src).max(2);m=cv2.GaussianBlur(np.float32(d>3),(0,0),1.2)[...,None];n=cv2.GaussianBlur(np.random.default_rng(8).normal(0,1,im.shape[:2]).astype(np.float32),(0,0),.55);n=n/n.std()*sig;return np.clip(im+n[...,None]*m,0,255)
def wipe(im,p,g=3):
    m=cv2.dilate(np.uint8(poly(p)>.05),np.ones((3,3),np.uint8));q=cv2.inpaint(np.uint8(im),m,4,cv2.INPAINT_TELEA);k=cv2.GaussianBlur(np.float32(m),(0,0),1.)[...,None];return im*(1-k)+cv2.GaussianBlur(q,(0,0),g)*k
# S06
a=np.float32(rd('S06'));s5=np.float32(cv2.imread(O+'S05.png'));m=poly([(290,286),(343,286),(372,300),(392,330),(378,348),(345,378),(290,378)],3)[...,None];a=a*(1-m)+s5*m;a=nose.tone(np.uint8(a),[232,462,268,496],.5);cv2.imwrite(F+'S06_h.png',a)
# S08
b=np.float32(rd('S08'))
b0=b.copy();T1=tone(b,[(196,462),(236,460),(238,500),(200,506)]);T2=tone(b,[(368,664),(410,660),(446,690),(424,730),(376,732)])
b=wipe(b,[(192,458),(214,450),(240,455),(244,485),(240,508),(205,512),(188,494)]);cuf=poly([(150,440),(186,449),(191,478),(200,512),(150,530)])
b,_=hand(b,(216,481),(29,25,24),(14,-16,-6),*T1,light=(-.2,-.75,.6),rad=.60,shadow=.4,sdir=(4,7),cut=cuf,seed=3)
b=wipe(b,[(360,655),(395,650),(425,652),(458,682),(452,700),(425,740),(395,748),(366,735),(358,700)]);cuf=poly([(410,651),(428,658),(446,676),(456,706),(520,704),(520,630),(410,630)])
b,_=hand(b,(407,697),(42,38,33),(13,14,28),*T2,light=(-.45,-.6,.64),rad=.60,shadow=.42,sdir=(-5,8),cut=cuf,seed=5)
b=grain(b,b0,2.5);b=nose.tone(np.uint8(b),[400,404,436,436],.5);cv2.imwrite(F+'S08_h.png',b)
# S12
c=np.float32(rd('S12'));c0=c.copy();T3=tone(c,[(334,650),(362,640),(368,664),(346,684),(334,680)]);c=wipe(c,[(318,672),(330,655),(352,628),(366,622),(377,632),(372,665),(352,692),(330,692)])
ph=poly([(285,650),(366,549),(402,556),(407,580),(336,664),(318,672)],.6);c=c*(1-ph[...,None])+c0*ph[...,None];cuf=poly([(290,690),(330,684),(352,692),(368,676),(380,760),(290,760)])
c,_=hand(c,(348,660),(27,25,22),(10,12,-48),*T3,light=(-.45,-.5,.7),rad=.60,shadow=.35,sdir=(4,6),cut=np.maximum(ph,cuf*0),seed=6)
c=grain(c,c0,2.);c=nose.tone(np.uint8(c),[226,516,262,544],.4);cv2.imwrite(F+'S12_h.png',c)
z=lambda i,x0,y0,x1,y1,h=560:cv2.resize(i[y0:y1,x0:x1],(int((x1-x0)*h/(y1-y0)),h),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(B+'e13/qc/z3.jpg',np.hstack([z(a,230,260,430,460),z(b,130,420,290,560),z(b,330,600,500,780),z(c,190,520,430,760)]),[1,92])
