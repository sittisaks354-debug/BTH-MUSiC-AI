cd /tmp/claude-0/s/924393148190/scratchpad/ep03
for r in "69,113" "113,156"; do (FRM="$(python3 -c "print(list(range($r)))")" python3 final3.py crack 0 1 2 1 2>&1 | grep -a "^OK\|^ERR\|Error:") & done; wait
python3 -c "
import os
m=[k for k in range(156) if not os.path.exists(f'/dev/shm/fr3/crack_{k:03d}.webp')];print('WALLDONE missing',m)"
