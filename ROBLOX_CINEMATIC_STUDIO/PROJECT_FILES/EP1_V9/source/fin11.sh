cd /tmp/claude-0/s/924393148190/scratchpad/v11
python3 - > l11.txt <<'P' || exit 1
import subprocess,sys
from edl11 import *
bad=0
for s in ORDER:
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'seg/{s}.mp4']).decode().strip().strip(','))
    if n!=N_[s]:print('LENGTH',s,n,N_[s],file=sys.stderr);bad=1
    print(f"file 'seg/{s}.mp4'")
sys.exit(bad)
P
ffmpeg -y -v error -f concat -safe 0 -i l11.txt -i mix11.wav -vf "ass=cap11.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out/tmp11.mp4 && mv out/tmp11.mp4 out/EP1_V9.mp4 && echo BUILT
