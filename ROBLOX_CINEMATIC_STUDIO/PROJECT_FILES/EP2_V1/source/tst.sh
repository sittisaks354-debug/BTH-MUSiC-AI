# tst.sh dir width,spp job...   four at a time, one thread each
o=$1;w=$2;shift 2
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "nice -n 5 python3 ${F:-shots3.py} $o $w,1 {} 2>&1 | grep -a 'ERR\|Error\|DONE\|line'"
echo TESTDONE
