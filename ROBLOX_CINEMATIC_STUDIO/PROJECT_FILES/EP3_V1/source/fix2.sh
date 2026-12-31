cd /tmp/claude-0/s/924393148190/scratchpad/ep03
while pgrep -f "xargs -P2 -L1 -a fix1.txt" >/dev/null;do sleep 3;done
printf '%s\n' "names 0 4" "names 1 4" "names 2 4" "names 3 4" "glad 0 3" "glad 1 3" "glad 2 3" "under 0 4" "under 1 4" "under 2 4" "under 3 4" "slide 2 4" "slide 3 4" "launch 3 4" "chair 0 1" > fix2.txt
xargs -P2 -L1 -a fix2.txt sh -c 'python3 final3.py $0 $1 $2 1 1 2>&1 | grep -a "^OK\|^ERR\|Error:"'; python3 keep3.py
python3 -c "
import os,edl3
print('missing',[(s,k) for s in('names','glad','launch','slide','chair','under') for k in range(edl3.N30(s)) if not os.path.exists(f'/dev/shm/fr3/{s}_{k:03d}.webp')][:8])"
echo FIX2DONE
