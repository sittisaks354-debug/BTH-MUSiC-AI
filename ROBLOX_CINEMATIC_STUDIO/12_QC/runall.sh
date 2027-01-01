# runall.sh : real renders one episode after another, in a session of its own (no two-hour limit). Episode N starts when ep0N/READY exists.
S=/tmp/claude-0/s/924393148190/scratchpad
while pgrep -f "bash run4.sh" >/dev/null; do sleep 5; done
for e in ${@:-4 5 6 7 8}; do
  cd $S/ep0$e
  for try in 1 2 3 4; do
    until [ -f READY ]; do sleep 20; done
    [ -f run$e.log ] && mv run$e.log run${e}_prev_$(date +%H%M%S).log
    r=$(bash run$e.sh | grep missing); echo "$(date -u +%T) ep$e try $try: $r"
    case "$r" in "missing 0 "*) break;; esac
  done
  touch DONE
done
echo ALLDONE
