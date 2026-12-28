cd /tmp/claude-0/s/924393148190/scratchpad/v12
# 12 interleaved jobs on 4 cores
for j in gate:0/4 wide:0/4 kcu:0/4 gate:1/4 wide:1/4 kcu:1/4 gate:2/4 wide:2/4 kcu:2/4 gate:3/4 wide:3/4 kcu:3/4;do echo $j;done | xargs -P 4 -I{} sh -c 'python3 alley.py 540 10 fr {} 2>&1 | grep "^OK\|ERR\|Error"'
ls fr | wc -l
