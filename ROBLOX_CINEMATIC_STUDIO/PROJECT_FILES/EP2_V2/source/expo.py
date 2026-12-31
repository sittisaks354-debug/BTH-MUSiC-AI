"""expo.py: exposure for every shot (and second camera) so that the developed test frames average the target brightness"""
import glob,json,re,sys,numpy as np,edl5
from dev import dev
TG=dict(flip=.46,fade2=.42,lift=.42,gui1=.40,solve=[.44,.42],burst=.40,slam=.39,eyes=.41,guard=.43,blind=[.41,.42],tick=.40,bounce=.42,fly=.40,skid=.38,fadem=.38,dive=.37,one=.36,deliver=[.40,.42],saved=.41)
try:E=json.load(open('ex4.json'))
except Exception:E={}
F={}
for p in glob.glob('t4/*.exr'):
    m=re.search(r'(\w+?)_(\d+)\.exr',p);i,k=m[1],int(m[2]);F.setdefault((i,int(i in edl5.IN and k>=round(edl5.IN[i]*30))),[]).append(p)
for (i,c),L in sorted(F.items()):
    t=TG[i][c] if isinstance(TG[i],list) else TG[i];a,b=.5,3.2;L=sorted(L)[::max(1,len(L)//4)]
    for _ in range(7):
        e=(a+b)/2;v=np.mean([dev(p,e).mean(2).mean() for p in L])
        if v<t:a=e
        else:b=e
    print(i,c,round(e,2),round(float(v),3))
    if i in edl5.IN:E.setdefault(i,[1.3,1.3])[c]=round(e,3)
    else:E[i]=round(e,3)
json.dump(E,open('ex4.json','w'))
