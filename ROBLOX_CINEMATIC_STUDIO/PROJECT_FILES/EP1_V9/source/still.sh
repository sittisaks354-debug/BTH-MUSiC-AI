# still.sh out w spp fr shots...   3 processes, one thread-pair each
o=$1;w=$2;s=$3;fr=$4;shift 4
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "timeout 260 python3 film11.py {} $w $s $fr $o 1 > log_{}.txt 2>&1 || true; grep -h 'DONE\|Error\|error:' log_{}.txt | tail -2 | sed 's/^/{}: /'"
