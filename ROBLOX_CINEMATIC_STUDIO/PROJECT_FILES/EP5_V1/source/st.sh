# st.sh out cols width module shot@frame ... : single stills, four at a time
o=$1;c=$2;w=$3;m=$4;shift 4
printf '%s\n' "$@" | tr '@' ' ' | xargs -P4 -L1 sh -c 'timeout 110 python3 still.py '$m' $0 $1 '$w' 2>&1 | grep "^ERR\|Error:\|line [0-9]"'
python3 stsheet.py q/$o.jpg $c "$@"
