# waitn.sh N : returns when N pictures exist, a job failed, everything is done, or the disk is nearly full
cd /tmp/claude-0/s/924393148190/scratchpad/ep02
while :; do n=$(ls fr | wc -l); a=$(df -m --output=avail . | tail -1)
 [ $n -ge $1 ] && { echo "frames $n"; exit; }
 grep -h "^ERR\|Error:" /dev/shm/e2/go[123].log 2>/dev/null | head -3 | grep . && exit
 grep -q ALLDONE /dev/shm/e2/go3.log 2>/dev/null && { echo ALLDONE $n; exit; }
 [ $a -lt 200 ] && { echo "disk $a"; exit; }
 sleep 20; done
