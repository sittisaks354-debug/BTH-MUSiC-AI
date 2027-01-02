"""restore.py ep : after the machine was restarted: finished shots come back from disk to /dev/shm, half-finished ones are rendered again"""
import sys,os,subprocess,glob
from concurrent.futures import ThreadPoolExecutor as X
ep=sys.argv[1];d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{ep}';os.chdir(d);sys.path.insert(0,d);m=__import__(f'edl0{ep}');B=f'/dev/shm/fr{ep}/';os.makedirs(B,exist_ok=True)
def go(s):
    p=f'arc{ep}/{s}.mp4';n=m.N30(s)
    if not os.path.exists(p):return s,'not finished'
    if len(glob.glob(f'{B}{s}_???.webp'))>=n:return s,'there'
    c=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p]).decode().strip().strip(','))
    if c!=n:return s,f'BAD {c} of {n}'
    t=os.path.getmtime(p);subprocess.run(['ffmpeg','-y','-v','error','-threads','1','-i',p,'-start_number','0','-c:v','libwebp','-quality','95','-f','image2',B+s+'_%03d.webp'],check=True)
    for f in glob.glob(f'{B}{s}_???.webp'):os.utime(f,(t-5,t-5))
    return s,len(glob.glob(f'{B}{s}_???.webp'))
with X(4) as e:R=list(e.map(go,m.DUR))
print(R);print('RESTORED',len(os.listdir(B)))
