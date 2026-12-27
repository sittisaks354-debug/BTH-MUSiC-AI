cd /tmp/claude-0/s/924393148190/scratchpad/v8
python3 -c "
from edl6 import *
for s in DUR:print(f\"file 'seg/{s}.mp4'\")" > l6.txt
ffmpeg -y -v error -f concat -safe 0 -i l6.txt -i mix6.wav -vf "ass=cap6.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 18 -maxrate 13M -bufsize 26M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart EP1_realistic_v6.mp4 && echo BUILT
