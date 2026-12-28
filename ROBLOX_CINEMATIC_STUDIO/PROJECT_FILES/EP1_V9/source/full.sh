# every shot at 432x768, 4 samples, true 24 fps; longest first inside act order
python3 -c "from edl11 import *;print(*ORDER,sep='\n')" | xargs -P 4 -I{} sh -c "python3 film11.py {} 432 3 0: fr 1 > log_fr_{}.txt 2>&1; grep -h 'DONE\|Error:' log_fr_{}.txt | tail -1"
echo ALLDONE
