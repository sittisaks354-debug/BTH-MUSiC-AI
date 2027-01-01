cd /tmp/claude-0/s/924393148190/scratchpad/ep05
printf '%s\n' "$@" | xargs -P2 -I{} sh -c 'timeout 200 nice python3 tagvis.py {} 2>&1 | grep -v "WARN\|^$" | cut -c1-600 >> q/tv.txt'; echo TVDONE >> q/tv.txt
