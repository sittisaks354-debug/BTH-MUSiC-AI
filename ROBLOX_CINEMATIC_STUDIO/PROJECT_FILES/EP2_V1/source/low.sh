# low.sh outdir step : the whole episode small, every step-th film frame, four at a time
o=$1; mkdir -p $o
python3 - $2 > $o/jobs.txt <<'P'
import sys;sys.path.insert(0,'.');from edl2 import *
st=int(sys.argv[1])
for e in E:print(e[0]+':'+','.join('%.4f'%(k/30) for k in range(0,N30(e[0]),st)))
P
xargs -P4 -a $o/jobs.txt -I{} sh -c "SKIP=1 nice -n 5 python3 shots3.py $o 216,1,1 {} 2>&1 | grep -a 'ERR\|Error:\|DONE'"
echo LOWDONE
