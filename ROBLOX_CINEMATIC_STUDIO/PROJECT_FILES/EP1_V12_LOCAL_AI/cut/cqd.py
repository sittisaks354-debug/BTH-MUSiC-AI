"""cqd.py : one composite queue. Reads cq.txt (cut names, one per line, '#'=ignored), waits for each cut's clip, renders, remembers in cq.done"""
import os,time,subprocess,sys
P='/opt/mm/root/envs/ai/bin/python';H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
def rd(f):return [l.strip() for l in open(f) if l.strip() and l[0]!='#'] if os.path.exists(f) else []
idle=0
while True:
    q=rd('cq.txt');dn=rd('cq.done');todo=[]
    from collections import Counter
    c=Counter(dn);
    for x in q:
        if c[x]>0:c[x]-=1
        else:todo.append(x)
    if 'STOP' in todo[:1]:print('stopped');break
    r=None
    for x in todo:
        if x=='STOP':continue
        out=subprocess.run([sys.executable,'-c',f"import edl;d=edl.D[{x!r}];print(d['clip'])"],capture_output=True,text=True).stdout.strip()
        if os.path.exists(f'v/{out}/done') or out in('Z','none','') or os.path.exists(f'seg/_free_{x}'):r=x;break
    if r is None:time.sleep(1.5);continue
    if subprocess.run("pgrep -f '[c]omp.py [A-Z]'",shell=True,capture_output=True).stdout:time.sleep(.5);continue
    t=time.time();e=dict(os.environ,TH='2',OMP_NUM_THREADS='2');p=subprocess.run([P,'comp.py',r],env=e,capture_output=True,text=True);l=(p.stdout+p.stderr).strip().split('\n')
    print(time.strftime('%H:%M:%S'),r,'ok' if p.returncode==0 else 'FAIL',round(time.time()-t),'s |',(l[-1] if p.returncode==0 else ' / '.join(l[-4:]))[:300],flush=True);open('cq.done','a').write(r+'\n')
