cd /tmp/claude-0/s/924393148190/scratchpad/ep06; mkdir -p /dev/shm/fr6 arc6
xargs -P4 -L1 -a queue6.txt sh -c 'python3 final6.py $0 $1 $2 $3 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; python3 keep6.py' >> run6.log
python3 -c "
import os,edl06
m=[(s,k) for s in edl06.DUR for k in range(edl06.N30(s)) if not os.path.exists(f'/dev/shm/fr6/{s}_{k:03d}.webp')];print('missing',len(m),m[:5])"
echo RENDERDONE
