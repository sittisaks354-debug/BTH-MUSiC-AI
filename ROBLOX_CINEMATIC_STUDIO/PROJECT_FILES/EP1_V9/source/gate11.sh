cd /tmp/claude-0/s/924393148190/scratchpad/v11
CUTS=$(python3 -c "
from edl11 import *
print(','.join(f'{c:.3f}' for c in sorted(CUTS) if c>.05))")
python3 /home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC/quality_gate.py out/EP1_V9.mp4 $CUTS
ffmpeg -v error -xerror -i out/EP1_V9.mp4 -f null - && echo DECODE_OK
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 out/EP1_V9.mp4
