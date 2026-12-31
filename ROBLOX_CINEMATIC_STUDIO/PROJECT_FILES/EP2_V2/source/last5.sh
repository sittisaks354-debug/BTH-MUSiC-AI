# waits for nothing: run it when every frame exists
cd /tmp/claude-0/s/924393148190/scratchpad/ep02
python3 glitch4.py solve
python3 post4.py solve 2>&1 | tail -1
python3 cap4.py; python3 fin4.py 2>&1 | tail -3; python3 mot5.py /dev/shm/ep2seg4/EP2_V2.mp4
python3 /home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC/quality_gate.py /dev/shm/ep2seg4/EP2_V2.mp4 $(cat cuts4.txt); echo ALLDONE
