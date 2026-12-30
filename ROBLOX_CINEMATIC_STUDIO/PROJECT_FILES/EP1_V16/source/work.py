import subprocess,sys,threading,os
Q=[l.split() for l in open(sys.argv[1]) if l.strip()];L=threading.Lock()
def w():
    while 1:
        with L:
            if not Q:return
            j=Q.pop(0)
        r=subprocess.run(['nice','-n','5','python3','final.py',j[0],j[1],j[2],'2','1'],capture_output=True,text=True).stdout
        print('\n'.join(l for l in r.splitlines() if l[:2]=='OK' or 'ERR' in l or 'Error' in l),flush=True)
T=[threading.Thread(target=w) for _ in range(4)];[t.start() for t in T];[t.join() for t in T]
