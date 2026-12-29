#!/bin/bash
# hook_qc.sh: all checks on the finished 8 s at once. frames at 3 per second, 100 % face crops, gate, look, side by side
cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e13; O=${1:-out/EP1_V13_opening_8s.mp4}; Q=/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC; mkdir -p qc; REF=/root/.claude/uploads/ca3b28e1-a67d-5ee4-9c24-1bb8dcd55cc3/a60928ba-1000052321.mp4
CU=$(python3 -c "
import edl
o=edl.ORDER[:4];f=[edl.D[c]['f0'] for c in o];print(','.join(f'{x/30:.3f}' for x in f[1:]))")
(nice -n 5 timeout 110 python3 $Q/quality_gate.py $O $CU > qc/gate.txt 2>&1) &
(nice -n 5 timeout 110 python3 $Q/look_check.py $O --ref $REF --best /tmp/claude-0/s/924393148190/scratchpad/film/EP1_realistic.mp4 --out qc/look.jpg --sec 8 > qc/look.txt 2>&1) &
(ffmpeg -v error -y -i $O -vf "fps=3,scale=270:-1,tile=8x3" -frames:v 1 -q:v 3 qc/sheet.jpg) &
(nice -n 5 timeout 110 python3 t_ab.py $O qc/ab.jpg > qc/ab.txt 2>&1) &
wait; cat qc/gate.txt; echo ----; cat qc/look.txt; echo ----; tail -2 qc/ab.txt
