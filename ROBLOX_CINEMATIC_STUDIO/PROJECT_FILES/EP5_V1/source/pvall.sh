# pvall.sh step mod:shot ... : small moving previews of many shots, four at a time, one line per finished shot
st=$1;shift
printf '%s\n' "$@" | tr ':' ' ' | xargs -P1 -L1 sh -c 'nice -n 19 timeout 1500 python3 low.py $0 $1 '$st' 2>&1 | grep "^ERR\|Error:\|line [0-9]"; echo "$1 ready"' > q/pvall.log
