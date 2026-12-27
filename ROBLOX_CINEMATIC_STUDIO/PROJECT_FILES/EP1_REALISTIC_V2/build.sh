#!/bin/bash
# run after every enhanced frame exists
S=/tmp/claude-0/s/924393148190/scratchpad/sr; cd "$(dirname "$0")"
while [ $(ls $S/out/0*.jpg | wc -l) -lt 362 ]; do sleep 3; done
printf '%s\n' ${SHOTS:-9 1 2 8 5 4 3 6 7 10} | xargs -P 4 -n1 python3 film2.py || exit 1
for i in 1 2 3 4 5 6 7 8 9 10; do echo "file '$S/seg$i.mp4'"; done > $S/l.txt
python3 mix2.py
ffmpeg -y -v error -f concat -safe 0 -i $S/l.txt -i $S/mix2.wav -vf "ass=cap.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 19 -maxrate 11M -bufsize 22M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart EP1_realistic_v3.mp4 && echo DONE
