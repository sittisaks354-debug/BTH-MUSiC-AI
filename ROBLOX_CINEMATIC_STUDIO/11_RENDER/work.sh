cd /tmp/claude-0/s/924393148190/scratchpad/v6
if mkdir lock_p1 2>/dev/null; then python3 part.py 12:0:2.1,17:0:2.3 >p1.log 2>&1; echo part1 $(date -u +%T)
elif mkdir lock_p2 2>/dev/null; then python3 part.py 24:1.6:3.6,21:.9:2.9 >p2.log 2>&1; echo part2 $(date -u +%T); fi
for i in 12 24 21 17 1 $(seq 2 35);do
  mkdir lock_$i 2>/dev/null || continue
  python3 one.py $i 2>&1 | grep -E "Error:|Traceback"; echo "SHOT $i done $(date -u +%T) total $(ls fr | grep -vc tmp)"
done
