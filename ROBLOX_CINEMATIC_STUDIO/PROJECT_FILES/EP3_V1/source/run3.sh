cd /tmp/claude-0/s/924393148190/scratchpad/ep03; mkdir -p /dev/shm/fr3 arc3
xargs -P4 -L1 -a queue3.txt sh -c 'python3 final3.py $0 $1 $2 $3 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; python3 keep3.py' >> run3.log
python3 -c "
import os,edl3
m=[(s,k) for s in edl3.DUR for k in range(edl3.N30(s)) if not os.path.exists(f'/dev/shm/fr3/{s}_{k:03d}.webp')];print('missing',len(m),m[:5])"
echo RENDERDONE
