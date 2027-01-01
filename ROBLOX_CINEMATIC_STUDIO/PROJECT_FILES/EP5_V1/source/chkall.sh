# chkall.sh tool shots... : one process per shot, four at a time
T=$1;shift;printf '%s\n' "$@" | xargs -P4 -I{} sh -c "timeout 100 python3 $T.py {} 2>&1 | grep -v 'WARN' | grep '^{} \|Err\|line [0-9]'"
