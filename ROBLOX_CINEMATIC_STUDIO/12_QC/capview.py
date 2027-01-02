"""capview.py ep out.jpg shot:frame ... : finished clips with the captions on"""
import sys,subprocess,os
e=sys.argv[1];o=os.path.abspath(sys.argv[2]);d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{e}';os.chdir(d);sys.path.insert(0,d);m=__import__(f'edl0{e}');P=[]
for i,a in enumerate(sys.argv[3:]):
    s,k=a.split(':');t=int(k)/30;p=f'/dev/shm/_cv{i}.png';P+=['-i',p]
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{t+.005:.3f}','-i',f'/dev/shm/ep{e}seg/{s}.mp4','-vf',f"setpts=PTS+{m.ST[s]+t:.3f}/TB,ass=cap{e}.ass:fontsdir=../ai/fonts,scale=340:-1",'-frames:v','1',p],check=True)
n=len(sys.argv)-3;c=min(n,7);lay='|'.join(f'{(i%c)*340}_{(i//c)*604}' for i in range(n))
subprocess.run(['ffmpeg','-y','-v','error']+P+(['-filter_complex',f'xstack=inputs={n}:layout={lay}'] if n>1 else [])+[o],check=True)
