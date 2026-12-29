#!/bin/bash
# parcel picture first (already running), then the title picture again, voices, listening, then (after w/go) the four hook clips
S=/tmp/claude-0/s/924393148190/scratchpad/ep60; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
cd $S/v13; while [ ! -s o/S02b.png ]; do sleep 1; done; kill $1 2>/dev/null; pkill -P $1 2>/dev/null; sleep 2
$P ../ai/enc.py j8.json j8.pt && $P pic13.py j8.json j8.pt o
cd $S/vox; $P say.py v13.json r13 > r13.log 2>&1; echo "VOICES $(ls r13/*.wav | wc -l) $(date -u +%T)"
$P hear.py r13/*.wav > r13/heard.txt 2>r13/err.txt; echo "HEARD $(date -u +%T)"
cd $S/v13; while [ ! -e w/go ]; do sleep 1; done; echo "MOTION start $(date -u +%T)"
./hook.sh S01 S02 S03 S04
