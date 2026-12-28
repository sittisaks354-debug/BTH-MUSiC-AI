cd /tmp/claude-0/s/924393148190/scratchpad/v9
python3 -c "
from edl9 import *
for s in DUR:print(f\"file 'seg/{s}.mp4'\")" > l9.txt
python3 - <<'P' || exit 1
import subprocess,sys
from edl9 import *
bad=0
for s in DUR:
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'seg/{s}.mp4']).decode().strip().strip(','))
    if n!=N30(s):print('LENGTH',s,n,N30(s));bad=1
print('lengths checked',len(DUR));sys.exit(bad)
P
ffmpeg -y -v error -f concat -safe 0 -i l9.txt -i mix9.wav -vf "ass=cap9.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 22 -maxrate 5M -bufsize 10M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out/EP1_realistic_v7.mp4 && echo BUILT
CUTS=$(python3 -c "
from edl9 import *
print(*sorted([f'{ST[s]:.3f}' for s in ST if ST[s]>0]+[f'{ST[a]+b:.3f}' for a,b in dict(tower=2.05,beg=2.42,sad=2.45,kan1=1.9,mom2=2.05,edge=1.55).items()],key=float),sep=',')")
python3 /home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC/quality_gate.py out/EP1_realistic_v7.mp4 $CUTS
ffmpeg -v error -y -i out/EP1_realistic_v7.mp4 -vf "fps=2,scale=180:-1,tile=14x4" rv%d.jpg; ls -la out rv*
