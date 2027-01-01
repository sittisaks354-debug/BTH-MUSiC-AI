cd /tmp/claude-0/s/924393148190/scratchpad/ep08
for i in $(seq 40); do M=""; for k in 148 151 154 156 157 159 165 168 171 172 173 174; do [ $(stat -c %s vo/r$k.mp3 2>/dev/null || echo 0) -gt 2000 ] || M="$M $k"; done
 [ -z "$M" ] && break; set -- $M; timeout 60 python3 voice8.py $1 > vt/one.log 2>&1; sleep 6; done
for k in 145 146 148 151 152 154 156 157 159 165 168 171 172 173 174; do timeout 60 python3 voice8.py $k; done
cd ../v8; F=""; for k in 145 146 148 151 152 154 156 157 159 165 168 171 172 173 174; do F="$F ../ep08/vf/$k.wav"; done; OMP_NUM_THREADS=1 nice -n 19 python3 tr.py $F > ../ep08/vt/final.log 2>&1; echo done >> ../ep08/vt/final.log
