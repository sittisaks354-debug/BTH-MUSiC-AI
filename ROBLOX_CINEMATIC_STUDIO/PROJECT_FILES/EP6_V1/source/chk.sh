# chk.sh out.jpg step shot... : odd-frame test + sheet of finished shots
cd /tmp/claude-0/s/924393148190/scratchpad/ep06; o=$1;st=$2;shift 2
nice python3 glitch6.py "$@"; L=$(python3 -c "
import sys,edl06
print(*[f'{s}:0:{edl06.N30(s)}:{sys.argv[1]}' for s in sys.argv[2:]])" $st "$@"); nice python3 sheet6.py $o 12 300 $L
