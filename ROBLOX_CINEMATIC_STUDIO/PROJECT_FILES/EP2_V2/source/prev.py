import subprocess,sys
from edl5 import *
G='/dev/shm/ep2seg4/'
o,tile,fps,w=sys.argv[1:5];names=sys.argv[5:]
l=G+o.replace('/','_')+'.txt';open(l,'w').write(''.join(f"file '{G}{s}.mp4'\n" for s in names));t=ST[names[0]]
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',l,'-vf',f'setpts=PTS+{t}/TB,ass=cap4.ass:fontsdir=../ai/fonts,setpts=PTS-STARTPTS,fps={fps},scale={w}:-1,tile={tile}','-frames:v','1',o],check=True)
