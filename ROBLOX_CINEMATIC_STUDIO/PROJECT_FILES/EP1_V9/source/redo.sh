cd /tmp/claude-0/s/924393148190/scratchpad/v11
printf '%s\n' note edge wake tgolem hands tiris | xargs -P 4 -I{} sh -c "python3 film11.py {} 432 3 0: fr 1 > log_fr_{}.txt 2>&1"
for i in 1 2 3 4;do TH=1 OMP_NUM_THREADS=1 python3 post11.py run $i > log_post_$i.txt 2>&1 & done;wait
bash fin11.sh; bash gate11.sh; python3 pop.py; python3 shake.py
