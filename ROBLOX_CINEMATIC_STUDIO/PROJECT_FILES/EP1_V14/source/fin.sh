# joins V14, makes the phone file, then runs every check side by side
S=/tmp/claude-0/s/924393148190/scratchpad; E=$S/ep60/e13; Q=/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/12_QC; REF=/root/.claude/uploads/ca3b28e1-a67d-5ee4-9c24-1bb8dcd55cc3/a60928ba-1000052321.mp4
cd $S/v14/ed; mkdir -p qc; export PYTHONPATH=$S/v14:$E; O=EP1_V14_sample_28s.mp4
PY="import sys;sys.path[:0]=['$S/v14','$E'];import edl14,runpy"
python3 -c "$PY;sys.argv=['join','raw.mp4','A1','C2','mix28.wav'];runpy.run_path('$E/join.py',run_name='__main__')" || exit 1
bash $E/deliver.sh raw.mp4 $O
CU=$(python3 -c "$PY;import edl;print(','.join('%.3f'%(edl.D[c]['f0']/30) for c in edl.ORDER[1:edl.ORDER.index('C2')+1]))" | tail -1)
(timeout 110 python3 $Q/quality_gate.py $O $CU > qc/gate.txt 2>&1)&
(timeout 115 python3 $Q/look_check.py $O --ref $REF --best $S/film/EP1_realistic.mp4 --out qc/look28.jpg --sec 28 > qc/look.txt 2>&1)&
(timeout 110 python3 $E/hearmix.py $O > qc/hear.txt 2>&1)&
(ffmpeg -v error -y -i $O -vf "fps=2.5,scale=200:-1,tile=12x6" -frames:v 1 -q:v 3 qc/sheet28.jpg)&
wait; cat qc/gate.txt; echo ---; cat qc/look.txt; echo ---; cat qc/hear.txt
