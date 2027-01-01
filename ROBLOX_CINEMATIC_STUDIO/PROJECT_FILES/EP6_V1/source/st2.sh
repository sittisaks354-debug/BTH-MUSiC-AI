# st2.sh out cols width module shot@frames... : stills two at a time (another render is running)
o=$1;c=$2;w=$3;m=$4;shift 4
printf '%s\n' "$@" | tr '@' ' ' | xargs -P1 -L1 sh -c 'timeout 900 python3 still.py '$m' $0 $1 '$w' 2>&1 | grep -a "^ERR\|Error:\|line [0-9]"'
python3 stsheet.py q/$o.jpg $c "$@"
