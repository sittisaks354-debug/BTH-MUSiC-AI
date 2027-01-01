"""fin.py [last_shot] : joins the finished shots with sound and captions, checks every length first"""
import subprocess,sys,os
from edl07 import *
S=[e[0] for e in E];S=S[:S.index(sys.argv[1])+1] if len(sys.argv)>1 else S;part=len(S)<len(E);G='/dev/shm/ep7seg/'
bad=0
for s in S:
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',G+s+'.mp4']).decode().strip().strip(','))
    if n!=N30(s):print('LENGTH',s,n,N30(s));bad=1
if bad:sys.exit(1)
open('/dev/shm/ep7seg/l.txt','w').write(''.join(f"file '{G}{s}.mp4'\n" for s in S));D=ST[S[-1]]+DUR[S[-1]]
o='/dev/shm/ep7seg/part.mp4' if part else '/dev/shm/ep7seg/EP7_V1.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','/dev/shm/ep7seg/l.txt','-i','mix7.wav','-t',f'{D:.3f}','-af',('volume=1.3dB,' if part else '')+'alimiter=limit=0.66:level=false:attack=3:release=60','-vf','ass=cap7.ass:fontsdir=../ai/fonts','-c:v','libx264','-preset','veryfast' if part else 'medium','-crf','22','-maxrate','5M','-bufsize','10M','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-aac_coder','twoloop','-b:a','256k','-movflags','+faststart',o],check=True)
open('cuts3.txt','w').write(','.join(f'{x:.3f}' for x in CUT(S)));print('BUILT',o,round(D,2),os.path.getsize(o)//1024,'KB')
