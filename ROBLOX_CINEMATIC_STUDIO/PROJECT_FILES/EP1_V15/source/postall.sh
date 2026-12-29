# processes each shot as soon as all its frames exist; one job, low priority
for s in $(python3 -c "import edl;print(*[e[0] for e in edl.E])"); do
  n=$(python3 -c "import edl;print(edl.N30('$s'))")
  while [ $(ls fr/${s}_[0-9][0-9][0-9].webp 2>/dev/null | wc -l) -lt $n ]; do pgrep -f work.py >/dev/null || [ $(ls fr/${s}_[0-9][0-9][0-9].webp 2>/dev/null | wc -l) -ge $n ] || { echo MISSING $s; break; }; sleep 10; done
  if [ $s = door ]; then while [ $(ls fr_lab/door_*.webp 2>/dev/null | wc -l) -lt $n ]; do sleep 5; done; fi
  [ -f /dev/shm/v15seg/$s.mp4 ] || nice -n 3 python3 post.py $s
done; echo ALLDONE
