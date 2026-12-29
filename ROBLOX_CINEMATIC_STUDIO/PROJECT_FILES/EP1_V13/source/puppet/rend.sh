cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e13
printf '%s\n' "$@" | TH=2 xargs -P 2 -I{} python3 comp.py {} 2>&1 | grep -v WARN; echo REND
