#!/bin/bash
# bg.sh log cmd... : side job in its own low-priority group; the real render keeps the computer
L=$1;shift
setsid nohup bash -c 'echo 8 > /proc/self/autogroup 2>/dev/null; echo 700 > /proc/self/oom_score_adj 2>/dev/null; exec "$@"' _ "$@" > "$L" 2>&1 < /dev/null &
