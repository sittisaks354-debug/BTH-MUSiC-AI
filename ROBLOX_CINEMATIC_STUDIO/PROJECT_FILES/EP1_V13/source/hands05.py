"""hands05.py : S05, the pointing hand had a finger and the hero's hand a torn paper edge -> two clean block hands; noses nearer to the skin"""
import sys,cv2,numpy as np,os;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');from blockhand import hand;import nose
O='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/o/';F='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/fix/';src=O+('S05_hands_bad.png' if os.path.exists(O+'S05_hands_bad.png') else 'S05.png');im=cv2.imread(src);H,W=im.shape[:2]
def poly(p,s=.6):m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(p)*16)],255,cv2.LINE_AA,4);return cv2.GaussianBlur(np.float32(m)/255,(0,0),s)
# old pointing hand away
m=np.uint8(poly([(344,295),(308,320),(305,337),(295,357),(298,367),(310,368),(330,354),(333,368),(343,370),(361,347),(376,337),(377,330),(366,309)])>.05);m=cv2.dilate(m,np.ones((3,3),np.uint8));b=cv2.inpaint(im,m,4,cv2.INPAINT_TELEA);g=im.astype(int);green=np.uint8((g[...,1]>g[...,2]+16)&(g[...,1]>g[...,0]+6)&(np.arange(H)[:,None]>300));green=cv2.dilate(cv2.morphologyEx(green,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8))
k=np.clip(cv2.GaussianBlur(np.float32(m*(1-green)),(0,0),.8)*1.6,0,1)[...,None];b=cv2.inpaint(im,np.uint8(m*(1-green)),3,cv2.INPAINT_TELEA);b=np.uint8(im*(1-k)+cv2.GaussianBlur(b,(0,0),1.6)*k)
cuff=poly([(342,292),(349,295.5),(357,300.5),(364,308),(370,318),(374.5,329),(377,341),(430,341),(430,262),(342,262)])
o,_=hand(b,(336,331),(31,22,22),(20,20,142),(112,162,234),(44,82,152),light=(-.80,-.30,.52),rad=.62,shadow=0,cut=cuff,seed=4)
# hero's hand: the torn piece is covered by one solid block that comes out of the cuff
band=poly([(229,638),(223,655),(215,672),(210,688),(206.5,706),(206,728),(170,728),(170,628),(229,628)])
m2=poly([(224,655),(239,636),(264,635),(284,650),(289,662),(287,692),(280,714),(262,719),(224,711),(206,708),(208,688),(217,668)]);old=cv2.dilate(np.uint8(m2>.05),np.ones((3,3),np.uint8));q=cv2.inpaint(np.uint8(o),old,5,cv2.INPAINT_TELEA);tx=im[640:715,290:296].mean((0,1));kk=cv2.GaussianBlur(np.float32(old),(0,0),1.2)[...,None];nz=cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None]*3.2;o=o*(1-kk)+(cv2.GaussianBlur(q,(0,0),4)+nz)*kk
o,_=hand(o,(248,677),(38,34,32),(11,-12,3),(112,148,208),(52,82,132),light=(-.45,-.62,.64),rad=.60,shadow=.42,sdir=(6,8),cut=band,seed=7)
o=np.uint8(o);o=nose.tone(o,[388,180,424,214],.55);o=nose.tone(o,[222,510,254,544],.55);cv2.imwrite(F+'S05_f.png',o)
z=lambda i:np.hstack([cv2.resize(i[140:380,280:576],None,fx=2.6,fy=2.6,interpolation=cv2.INTER_CUBIC),cv2.resize(i[480:760,120:400],(674,624),interpolation=cv2.INTER_CUBIC)]);cv2.imwrite('/tmp/claude-0/s/924393148190/scratchpad/ep60/e13/qc/hands2.jpg',np.vstack([z(im),z(o)]),[1,92])
