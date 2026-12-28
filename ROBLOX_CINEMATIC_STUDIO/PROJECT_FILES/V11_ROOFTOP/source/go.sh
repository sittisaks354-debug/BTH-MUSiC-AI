cd /tmp/claude-0/s/924393148190/scratchpad/v13
for k in 0 1 2 3;do for s in turn kcu2 behind2 opn call match eyes;do echo $s:$k/4;done;done | xargs -P 4 -I{} sh -c 'python3 roof.py 540 10 fr {} 2>&1 | grep "^OK\|ERR\|Error"|grep -v CUEW'
ls fr | wc -l
