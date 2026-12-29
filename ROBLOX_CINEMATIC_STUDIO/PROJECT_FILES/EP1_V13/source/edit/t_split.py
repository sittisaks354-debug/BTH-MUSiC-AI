import sys,cv2,numpy as np
cv2.setNumThreads(1);E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx']
import fin
W13=E+'v13/w/'
for a in('S01','S03'):cv2.imwrite(W13+f'sp_{a}.png',cv2.resize(cv2.imread(E+f'v13/o/{a}.png'),(1080,1920),interpolation=cv2.INTER_CUBIC))
fin.frames=lambda c,d,pre=1.:(None,[W13+f"sp_{c['clip']}.png"]*c['n'])
import split
g=split.split(dict(clip='S03',cx=540,cy=760,z=.95),dict(clip='S01',cx=480,cy=820,z=1.1,rain=.5),75);R=[]
for k in(0,3,6,20,70):
    y=np.clip(cv2.resize(g(k/30,k,k/74),(432,768),interpolation=cv2.INTER_AREA),0,255).astype('u1');cv2.putText(y,str(k),(6,24),0,.8,(0,255,255),2);R.append(y)
cv2.imwrite(W13+'split13.jpg',np.hstack(R),[1,90]);print('ok')
