# one process per shot, four at a time
printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'nice -n 5 python3 clash.py {} 2>&1 | grep -a "clean\|CLASH\|ERR\|Error"'; echo CLASHDONE
