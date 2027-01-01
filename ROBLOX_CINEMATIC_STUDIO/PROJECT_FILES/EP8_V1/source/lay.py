"""lay.py out.jpg [folder of frames] shot ... : stills in the middle of every caption and sign, with the caption burnt in"""
import sys,re,subprocess,os,cv2,numpy as np,edl08
o,FR=sys.argv[1:3];S=sys.argv[3:];sec=lambda q:sum(float(a)*b for a,b in zip(q.split(':'),(3600,60,1)))
L=[(sec(p[1]),sec(p[2])) for p in (x.split(',',9) for x in open('cap8.ass') if x.startswith('Dialogue'))];I=[]
for s in S:
    a,b=edl08.ST[s],edl08.ST[s]+edl08.DUR[s];T=sorted({round((max(a,x)+min(b,y))/2-a,2) for x,y in L if x<b-.05 and y>a+.05}|{.4,round(edl08.DUR[s]-.25,2)});T=[t for i,t in enumerate(T) if i==0 or t-T[i-1]>.28]
    subprocess.run(['python3','post8.py',s]+[str(t) for t in T],env={**os.environ,'FR':FR},stdout=subprocess.DEVNULL)
    for t in T:
        f=f'q/st/{s}_{t:.2f}.jpg';g=f'/dev/shm/px/c_{s}_{t:.2f}.png';subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-vf',f"setpts=PTS+{a+t:.3f}/TB,ass=cap8.ass:fontsdir=../ai/fonts",'-frames:v','1',g]);x=cv2.resize(cv2.imread(g),(270,480),interpolation=cv2.INTER_AREA);cv2.putText(x,f'{s} {t}',(4,470),0,.45,(80,255,255),1);I.append(x)
c=10
while len(I)%c:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88]);print(o,len(I))
