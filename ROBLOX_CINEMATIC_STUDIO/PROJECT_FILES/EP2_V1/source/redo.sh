cd /tmp/claude-0/s/924393148190/scratchpad/ep02
bash go.sh slip2 slip1 turn > /dev/shm/e2/redo1.log 2>&1
kill -CONT $(ps -eo pid,args | grep "[p]ython3 final2.py" | grep -v "sh -c" | awk '{print $1}') $(pgrep -P 5800 xargs)
until [ $(ls fr | grep -c "^turn_\|^slip\|^vanish") -ge 342 ]; do grep -q ERR /dev/shm/e2/redo1.log && exit 1; sleep 3; done
python3 glitch2.py turn slip1 vanish slip2; for s in turn slip1 slip2; do echo $s; done | xargs -P2 -I{} python3 post2.py {}; python3 fin2.py slip2
