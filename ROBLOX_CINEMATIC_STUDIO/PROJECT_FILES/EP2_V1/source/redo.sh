# redo.sh : speaking frames of the opening again with the new mouth, then the rest of the depot, then lets the main queue go on
cd /tmp/claude-0/s/924393148190/scratchpad/ep02
bash go.sh turn slip1 slip2 > /dev/shm/e2/redo1.log 2>&1
kill -CONT $1
