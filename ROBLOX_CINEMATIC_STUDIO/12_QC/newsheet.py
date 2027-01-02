"""newsheet.py ep out.jpg [step] : sheet of every finished clip not looked at yet (marks them as seen)"""
import sys,os,subprocess,cv2,numpy as np,json
ep,o=sys.argv[1:3];st=int(sys.argv[3]) if len(sys.argv)>3 else 11;d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{ep}/';sys.path.insert(0,d);m=__import__(f'edl0{ep}');G=f'/dev/shm/ep{ep}seg/';sf=d+'q/seen.json';seen=json.load(open(sf)) if os.path.exists(sf) else {}
SK=open(d+'q/skip.txt').read().split() if os.path.exists(d+'q/skip.txt') else []
I=[];N=[]
for s in m.DUR:
    p=G+s+'.mp4'
    if s in SK or not os.path.exists(p) or seen.get(s)==round(os.path.getmtime(p)) or len(I)>50:continue
    t0=os.path.getmtime(p);n=int(cv2.VideoCapture(p).get(7))
    if n!=m.N30(s):continue
    q=f'/dev/shm/_ns{ep}.mp4';subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-vf',f"setpts=PTS+{m.ST[s]:.3f}/TB,ass=cap{ep}.ass:fontsdir=../ai/fonts,setpts=PTS-{m.ST[s]:.3f}/TB,scale=270:480:flags=area",'-c:v','libx264','-preset','ultrafast','-crf','14',q],check=True,cwd=d);c=cv2.VideoCapture(q)   # with the captions on
    for k in range(n):
        c.grab()
        if k%st==3 or k==n-1:g=cv2.resize(c.retrieve()[1],(270,480),interpolation=cv2.INTER_AREA);cv2.putText(g,f'{s} {k}',(4,474),0,.45,(0,255,255),1);I.append(g)
    seen[s]=round(t0);N.append(s)
if I:
    while len(I)%10:I.append(np.zeros_like(I[0]))
    cv2.imwrite(o,np.vstack([np.hstack(I[i:i+10]) for i in range(0,len(I),10)]),[1,86])
json.dump(seen,open(sf,'w'));print('SHEET',N,len(I))
