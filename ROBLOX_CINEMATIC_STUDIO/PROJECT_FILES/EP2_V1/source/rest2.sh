# rest2.sh : after the main queue, renders every shot that still misses frames
cd /tmp/claude-0/s/924393148190/scratchpad/ep02
until grep -q GODONE /dev/shm/e2/go2.log 2>/dev/null; do sleep 5; done
M=$(python3 -c "
import os;from edl2 import *
print(*[e[0] for e in E if any(not os.path.exists(f'fr/{e[0]}_{k:03d}.webp') for k in range(N30(e[0])))])")
echo "missing: $M"; [ -n "$M" ] && bash go.sh $M; echo ALLDONE
