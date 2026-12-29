"""frame_b.py : tighter framing (crop, then real upscaling back to 576x1024) and grain away"""
import sys,cv2,numpy as np;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/fx');import sr
B='/tmp/claude-0/s/924393148190/scratchpad/ep60/v13/';o=[]
for i,(x0,y0,x1,y1),dn in(('S06',(30,298,390,938),0),('S08',(18,118,527,1023),5),('S12',(52,352,414,996),0)):
    a=cv2.imread(f'{B}fix/{i}_h.png')
    if dn:a=cv2.fastNlMeansDenoisingColored(a,None,dn,dn,5,15)
    y=sr.up(a[y0:y1,x0:x1].astype(np.float32),size=(1080,1920),pre=1.) if 0 else None
    c=cv2.copyMakeBorder(a[y0:y1,x0:x1],0,0,0,0,cv2.BORDER_REPLICATE);t=cv2.resize(sr.up(cv2.resize(c,(576,1024),interpolation=cv2.INTER_CUBIC).astype(np.float32),pre=1.),(576,1024),interpolation=cv2.INTER_AREA);t=np.uint8(np.clip(t,0,255));cv2.imwrite(f'{B}o/{i}.png',t);o.append(t)
a=cv2.imread(B+'o/S07_raw.png') 
if a is None:a=cv2.imread(B+'o/S07.png');cv2.imwrite(B+'o/S07_raw.png',a)
a=cv2.fastNlMeansDenoisingColored(a,None,4,4,5,15);cv2.imwrite(B+'o/S07.png',a);o.append(a)
cv2.imwrite(B+'../e13/qc/fr.jpg',np.hstack(o),[1,92])
