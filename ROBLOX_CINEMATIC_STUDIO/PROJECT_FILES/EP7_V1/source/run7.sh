cd /tmp/claude-0/s/924393148190/scratchpad/ep07; mkdir -p /dev/shm/fr7 arc7
xargs -P4 -L1 -a queue7.txt sh -c 'python3 final7.py $0 $1 $2 $3 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; python3 keep7.py' >> run7.log
python3 -c "
import os,edl07
m=[(s,k) for s in edl07.DUR for k in range(edl07.N30(s)) if not os.path.exists(f'/dev/shm/fr7/{s}_{k:03d}.webp')];print('missing',len(m),m[:5])"
echo RENDERDONE
