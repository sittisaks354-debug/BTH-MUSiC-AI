# go.sh shot... : real render in the order given, four pictures at a time; safe to stop and start again (finished pictures are kept)
cd /tmp/claude-0/s/924393148190/scratchpad/ep02; mkdir -p fr
for s in "$@"; do for p in 0 1; do echo $s $p; done; done | xargs -P4 -L1 sh -c 'a=$(df -m --output=avail . | tail -1); [ $a -lt 150 ] && { echo "ERR disk $a MB"; exit 255; }; python3 final2.py $0 $1 2 2 1 2>&1 | grep -a "^OK\|^ERR\|Error"'
echo GODONE
