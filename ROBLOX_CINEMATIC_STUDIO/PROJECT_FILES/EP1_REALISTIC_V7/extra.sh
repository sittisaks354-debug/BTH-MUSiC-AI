one(){ OMP_NUM_THREADS=1 python3 $1 $2 $3 $4 $5; }
(one one.py jump 30 38 45; one one.py jump 30 46 53) &
(one one.py kan1 30 3 17) &
(one one.py beg 30 8 23) &
(one one2.py void2 12 31 34) &
wait
