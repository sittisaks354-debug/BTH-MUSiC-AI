#!/bin/bash
# after the picture of shot 4: stop my own queue, new picture of the parcel, voices, then (after w/go) the four hook clips
S=/tmp/claude-0/s/924393148190/scratchpad/ep60; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
cd $S/v13; while [ ! -s o/S04.png ]; do sleep 1; done; sleep 1
pkill -P $(cat run4.pid) 2>/dev/null; kill $(cat run4.pid) 2>/dev/null; sleep 2; echo "== queue stopped $(date -u +%T)"
$P ../ai/enc.py j7.json j7.pt && $P pic13.py j7.json j7.pt o
cd $S/vox; $P say.py v13.json r13 > r13.log 2>&1; echo "VOICES $(ls r13/*.wav | wc -l) $(date -u +%T)"
$P hear.py r13/*.wav > r13/heard.txt 2>r13/err.txt; echo "HEARD $(date -u +%T)"
cd $S/v13; while [ ! -e w/go ]; do sleep 1; done; echo "MOTION start $(date -u +%T)"
./hook.sh S01 S02 S03 S04
