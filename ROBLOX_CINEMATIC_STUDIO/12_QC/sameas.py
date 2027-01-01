"""sameas.py ep [dir] : is the real picture the same picture as the preview that was approved? low numbers = wrong scene or something moved"""
import sys,glob,os,cv2,numpy as np,collections
ep=sys.argv[1];D=sys.argv[2] if len(sys.argv)>2 else f'/dev/shm/fr{ep}/';C=collections.defaultdict(list)
def g(p):a=cv2.cvtColor(cv2.resize(cv2.imread(p),(54,96),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2LAB).astype('f4');return (a-a.mean((0,1)))/(a.std((0,1))+2)
for p in sorted(glob.glob(f'/dev/shm/frlow{ep}/*.webp')):
    q=D+os.path.basename(p)
    if os.path.exists(q):C[os.path.basename(p)[:-9]].append((float((g(p)*g(q)).mean()),q[-8:-5]))
b=0
for s,v in C.items():
    m=min(v)
    if m[0]<.55:b+=1
    print('SAME',s,len(v),'lowest %.2f at %s'%m,'mean %.2f'%np.mean([x[0] for x in v]),'  <<< LOOK' if m[0]<.55 else '')
print('SAMEDONE',ep,len(C),'shots',b,'to look at')
