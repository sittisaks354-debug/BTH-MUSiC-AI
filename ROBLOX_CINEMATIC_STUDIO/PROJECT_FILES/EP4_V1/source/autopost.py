"""every archived shot whose graded clip is missing or older than its frames or than post4's settings for it gets graded, one at a time, low priority"""
import os,subprocess,time,glob,edl4
FORCE=set()
def old(s):
    a=f'arc4/{s}.mp4';g=f'/dev/shm/ep4seg/{s}.mp4'
    return os.path.exists(a) and (not os.path.exists(g) or os.path.getmtime(g)<os.path.getmtime(a) or s in FORCE)
while 1:
    T=[s for s in edl4.DUR if old(s)]
    for s in T:
        r=subprocess.run(['nice','-n','10','python3','post4.py',s],capture_output=True,text=True);print((r.stdout+r.stderr).strip().splitlines()[-1][:200],flush=True);FORCE.discard(s)
    if all(os.path.exists(f'/dev/shm/ep4seg/{s}.mp4') for s in edl4.DUR) and not T:print('ALLPOSTED');break
    time.sleep(20)
