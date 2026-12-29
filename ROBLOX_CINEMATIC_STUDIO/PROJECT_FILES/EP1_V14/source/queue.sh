cd /tmp/claude-0/s/924393148190/scratchpad/v14
while pgrep -f "run14.py fr B1" >/dev/null; do sleep 3; done
Q=720,4,4 PS=12 SKIP=1 python3 run14.py fr A4:0-999 C1:0-999 A1:0-999 C2:0-999 A3:0-999 A2:0-999 > fr/log2.txt 2>&1
