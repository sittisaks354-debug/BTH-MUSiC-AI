"""t_lock.py cut out.jpg k0,k1,.. : real text on the tracked surface, on plain enlarged frames (quick look, no HD step). k = film frames of the cut"""
import sys,os,cv2,numpy as np
cv2.setNumThreads(1);E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';sys.path[:0]=[E+'e13',E+'fx']
import comp,fin,edl,fxl
from geo import c2h
c=edl.D[sys.argv[1]];ks=[int(x) for x in sys.argv[3].split(',')];cl=c['clip'];n=len([f for f in os.listdir(f'v/{cl}') if f.endswith('.png')]);P=fin.pos(dict(clip=cl,n=c['n'],start=c.get('start',0),rate=c.get('rate',.8)),n);l=c['locks'][0]
T=comp.trk(cl,l['name'],l['quad'],l.get('feats',()),top=0.,**l.get('tk',{}));R=[];o=comp.Cut.__new__(comp.Cut);o.c=c;o.pic=cl;o.quick=False
for k in ks:
    p=P[k];f=cv2.resize(cv2.imread(f'v/{cl}/{int(round(p)):03d}.png'),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32);y=o.lock(f,l,T,round(p),k);u=k/(c['n']-1);t=k/30
    if c.get('cam'):y=fxl.cam(y,**c['cam'](t,u))
    y=np.clip(cv2.resize(y,(432,768),interpolation=cv2.INTER_AREA),0,255).astype('u1');cv2.putText(y,str(k),(6,24),0,.8,(0,255,255),2);R.append(y)
cv2.imwrite(sys.argv[2],np.hstack(R),[1,90]);print(np.hstack(R).shape)
