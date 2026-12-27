#!/bin/bash
S=/tmp/claude-0/s/924393148190/scratchpad/sr; cd "$(dirname "$0")"
printf '%s\n' ${SHOTS:-15 16 3 8 11 13 7 9 1 2 14 10 6 4 12 5} | xargs -P 4 -n1 python3 film4.py || exit 1
for i in $(seq 16); do echo "file '$S/v4seg$i.mp4'"; done > $S/l4.txt
python3 check_segments.py || exit 1
python3 mix4.py
ffmpeg -y -v error -f concat -safe 0 -i $S/l4.txt -i $S/mix4.wav -vf "ass=cap.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 19 -maxrate 11M -bufsize 22M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart ${OUT:-EP1_realistic_v4.mp4} && echo DONE
