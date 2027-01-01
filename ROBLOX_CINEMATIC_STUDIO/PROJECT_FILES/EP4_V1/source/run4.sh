cd /tmp/claude-0/s/924393148190/scratchpad/ep04; mkdir -p /dev/shm/fr4 arc4
xargs -P4 -L1 -a queue4.txt sh -c 'python3 final4.py $0 $1 $2 $3 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; python3 keep4.py' >> run4.log
python3 -c "
import os,edl4
m=[(s,k) for s in edl4.DUR for k in range(edl4.N30(s)) if not os.path.exists(f'/dev/shm/fr4/{s}_{k:03d}.webp')];print('missing',len(m),m[:5])"
echo RENDERDONE
