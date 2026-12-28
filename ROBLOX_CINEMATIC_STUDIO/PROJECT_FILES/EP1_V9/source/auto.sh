while ! grep -q ALLDONE full.txt;do sleep 5;done
for i in 1 2 3 4;do TH=1 OMP_NUM_THREADS=1 python3 post11.py run $i > log_post_$i.txt 2>&1 & done;wait
echo POSTDONE; bash fin11.sh
