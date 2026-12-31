cd /tmp/claude-0/s/924393148190/scratchpad/ep03
while pgrep -f "bash fix2.sh" >/dev/null;do sleep 3;done
mkdir -p /dev/shm/old/demo1; mv /dev/shm/fr3/demo_*.webp /dev/shm/old/demo1/
printf '%s\n' "demo 0 3" "demo 1 3" "demo 2 3" > fix3.txt
xargs -P2 -L1 -a fix3.txt sh -c 'python3 final3.py $0 $1 $2 1 1 2>&1 | grep -a "^OK\|^ERR\|Error:"'; python3 keep3.py; echo FIX3DONE $(ls /dev/shm/fr3/demo_*.webp | wc -l)
