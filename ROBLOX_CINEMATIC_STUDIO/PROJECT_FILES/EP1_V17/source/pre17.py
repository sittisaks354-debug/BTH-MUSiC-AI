"""one final frame of each new shot, finished like the film, for the user's look check"""
import subprocess,sys,threading
from edl import *
P=[l.split(':') for l in sys.argv[1:]];L=threading.Lock()
C="import sys;sys.argv=['final.py'];import final,edl,os;i,k={!r},{};N=edl.N30(i);final.edl.N30=lambda s:N;import eng\nR=final.render\nfinal.render=lambda a,fr,*b,**c:R(a,[k],*b,**c)\nfinal.go(i,0,1,2,1)"
def w():
    while 1:
        with L:
            if not P:return
            i,t=P.pop(0)
        k=round(float(t)*30);r=subprocess.run(['nice','-n','5','python3','-c',C.format(i,k)],capture_output=True,text=True)
        print(*[l for l in (r.stdout+r.stderr).splitlines() if l[:2]=='OK' or 'Error' in l and 'CUEW' not in l],flush=True)
        r=subprocess.run(['python3','post.py',i,'9'],env={**__import__('os').environ,'PRE':str(k)},capture_output=True,text=True);print(i,r.stdout.strip(),r.stderr[-300:],flush=True)
T=[threading.Thread(target=w) for _ in range(4)];[t.start() for t in T];[t.join() for t in T];print('PREDONE')
