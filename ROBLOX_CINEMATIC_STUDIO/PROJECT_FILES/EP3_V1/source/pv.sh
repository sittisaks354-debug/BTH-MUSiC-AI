# pv.sh out cols step mod:shot ... : previews in parallel, then a sheet
o=$1;c=$2;st=$3;shift 3
printf '%s\n' "$@" | tr ':' ' ' | xargs -P4 -L1 sh -c 'timeout 100 python3 low.py $0 $1 '$st' 2>&1 | grep "^ERR\|Error:\|line [0-9]"'
python3 lows.py q/$o.jpg $c $(printf '%s\n' "$@" | sed 's/.*://')
