# pvsheet.sh name cols step mod:shot... : previews four at a time, then one sheet kept on disk
o=$1;c=$2;st=$3;shift 3
printf '%s\n' "$@" | tr ':' ' ' | xargs -P2 -L1 sh -c 'timeout 300 python3 low.py $0 $1 '$st' 2>&1 | grep "^ERR\|Error:\|line [0-9]"'
python3 lows.py q/$o.jpg $c $(printf '%s\n' "$@" | sed 's/.*://')
