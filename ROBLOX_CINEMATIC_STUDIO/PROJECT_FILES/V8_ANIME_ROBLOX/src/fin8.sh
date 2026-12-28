cd /tmp/claude-0/s/924393148190/scratchpad/v10
python3 - > l8.txt <<'P' || exit 1
import subprocess,sys
from edl8 import *
bad=0
for s in ORDER:
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'seg/{s}.mp4']).decode().strip().strip(','))
    if n!=N_[s]:print('LENGTH',s,n,N_[s],file=sys.stderr);bad=1
    print(f"file 'seg/{s}.mp4'")
sys.exit(bad)
P
ffmpeg -y -v error -f concat -safe 0 -i l8.txt -i mix8.wav -vf "ass=cap8.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/V8_PREVIEW.mp4 && echo BUILT
CUTS=$(python3 -c "
from edl8 import *
print(*sorted([f'{ST[s]:.3f}' for s in ST if ST[s]>0]+[f'{ST[a]+b:.3f}' for a,b in dict(cave=2.6,offer=2.35,after=2.05).items()],key=float),sep=',')")
python3 /home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC/quality_gate.py out/V8_PREVIEW.mp4 $CUTS
rm -f rv8_*.jpg;ffmpeg -v error -y -i out/V8_PREVIEW.mp4 -vf "fps=2,scale=200:-1,tile=11x4" rv8_%d.jpg
