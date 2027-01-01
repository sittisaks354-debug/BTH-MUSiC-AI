cd /tmp/claude-0/s/924393148190/scratchpad/ep08; mkdir -p /dev/shm/fr8 arc8
xargs -P4 -L1 -a queue8.txt sh -c 'python3 final8.py $0 $1 $2 $3 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; python3 keep8.py' >> run8.log
python3 -c "
import os,edl08
m=[(s,k) for s in edl08.DUR for k in range(edl08.N30(s)) if not os.path.exists(f'/dev/shm/fr8/{s}_{k:03d}.webp')];print('missing',len(m),m[:5])"
echo RENDERDONE
