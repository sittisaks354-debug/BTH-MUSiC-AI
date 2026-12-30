# again.sh step shot... : small motion frames again for the shots that changed
st=$1; shift; mkdir -p /dev/shm/e2/low_old
for s in "$@"; do mv /dev/shm/e2/low/${s}_???.exr /dev/shm/e2/low_old/ 2>/dev/null; done
python3 - $st "$@" <<'P' | xargs -P4 -I{} sh -c "SKIP=1 nice -n 5 python3 shots3.py /dev/shm/e2/low 216,1,1 {} 2>&1 | grep -a 'ERR\|Error:\|DONE'"
import sys;sys.path.insert(0,'.');from edl2 import *
for s in sys.argv[2:]:print(s+':'+','.join('%.4f'%(k/30) for k in range(0,N30(s),int(sys.argv[1]))))
P
echo AGAINDONE
