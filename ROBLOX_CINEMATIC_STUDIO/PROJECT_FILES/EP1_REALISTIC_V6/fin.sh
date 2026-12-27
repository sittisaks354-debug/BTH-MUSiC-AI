cd /tmp/claude-0/s/924393148190/scratchpad/v8
bash join.sh
CUTS=$(python3 -c "
from edl6 import *
P={'phone':1.6,'sad':1.35,'kan1':1.98,'beg':2.8,'kil1':1.86,'kil2':2.24}
print(*[f'{x:.3f}' for x in sorted([ST[s] for s in ST if ST[s]>0]+[ST[s]+P[s] for s in P])],sep=',')")
python3 - <<'P'
import subprocess
from edl6 import *
for s in DUR:
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'seg/{s}.mp4']).decode().strip().strip(','));w=round((ST[s]+DUR[s])*30)-round(ST[s]*30)
    if n!=w:print('LENGTH',s,n,w)
print('lengths checked')
P
python3 /home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC/quality_gate.py EP1_realistic_v6.mp4 $CUTS
ffmpeg -v error -y -i EP1_realistic_v6.mp4 -vf "fps=2,scale=180:-1,tile=15x5" rv%d.jpg; ls -la EP1_realistic_v6.mp4 rv*
echo ALLDONE
