python3 -c "from edl11 import *;print(*ORDER,sep='\n')" | xargs -P 4 -I{} sh -c "python3 film11.py {} 180 1 0::3 an 1 > log_an_{}.txt 2>&1; grep -h 'DONE\|Error:' log_an_{}.txt | tail -1"
echo ALLDONE
