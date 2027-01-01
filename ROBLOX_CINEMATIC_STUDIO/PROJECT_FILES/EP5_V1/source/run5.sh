cd /tmp/claude-0/s/924393148190/scratchpad/ep05; mkdir -p /dev/shm/fr5 arc5
xargs -P4 -L1 -a queue5.txt sh -c 'python3 final5.py $0 $1 $2 $3 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; python3 keep5.py' >> run5.log
python3 -c "
import os,edl05
m=[(s,k) for s in edl05.DUR for k in range(edl05.N30(s)) if not os.path.exists(f'/dev/shm/fr5/{s}_{k:03d}.webp')];print('missing',len(m),m[:5])"
echo RENDERDONE
