"""segq.py ep : finishes every complete shot while the others still render, one at a time; stops when all are made"""
import sys,os,subprocess,time
e=int(sys.argv[1]);d=f'/tmp/claude-0/s/924393148190/scratchpad/ep0{e}';os.chdir(d);sys.path.insert(0,d)
m=__import__('edl4' if e==4 else f'edl0{e}');G=f'/dev/shm/ep{e}seg/';os.makedirs(G,exist_ok=True)
fr=lambda s,k:f'/dev/shm/fr{e}/{s}_{k:03d}.webp'
while 1:
    left=0
    for s in m.DUR:
        o=G+s+'.mp4';n=m.N30(s)
        if not all(os.path.exists(fr(s,k)) for k in range(n)):left+=1;continue
        new=max(os.path.getmtime(fr(s,k)) for k in range(n))
        if os.path.exists(o) and os.path.getmtime(o)>max(new,os.path.getmtime(f'post{e}.py')):continue
        t=time.time();r=subprocess.run(['python3',f'post{e}.py',s],capture_output=True,text=True);c=subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip().strip(',')
        g=subprocess.run(['python3',f'glitch{e}.py',s],capture_output=True,text=True).stdout.strip().replace('\n',' | ')
        print('SEG',s,c,'of',n,round(time.time()-t),'s',(r.stderr or '')[-200:] if r.returncode else '','G:',g[-200:],flush=True)
    if not left:break
    time.sleep(30)
print('SEGSDONE',flush=True)
