cd /tmp/claude-0/s/924393148190/scratchpad/ep03
n(){ pgrep -fc "^python3 final3.py"; }
g(){ until [ $(n) -lt $1 ]; do sleep 3; done; FRM="$(python3 -c "print(list(range($2)))")" python3 final3.py crack 0 1 2 1 2>&1 | grep -a "^OK\|^ERR\|Error:"; }
g 5 "22,38" & sleep 12; g 5 "55,69" & wait
until [ $(pgrep -fc "^python3 final3.py crack") -eq 0 ]; do sleep 3; done
python3 -c "
import os
m=[k for k in range(156) if not os.path.exists(f'/dev/shm/fr3/crack_{k:03d}.webp')];print('CRACK missing',m)"
python3 keep3.py
