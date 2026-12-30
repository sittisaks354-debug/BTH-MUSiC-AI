"""spk.py shot... : frame numbers of a shot in which somebody speaks"""
import sys;from edl2 import *;import subprocess
def fr(s):
    R=set()
    for e in E:
        if e[0]==s:
            for k,t0 in e[2]:
                d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vf/{k}.wav']));R|=set(range(max(0,int((t0-.05)*30)),min(N30(s),int((t0+d+.05)*30)+1)))
    return sorted(R)
if __name__=='__main__':
    for s in sys.argv[1:]:print(s,*fr(s))
