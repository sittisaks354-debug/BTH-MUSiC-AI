#!/bin/bash
# stairs pictures again with block characters as the guide (S05 had come out as a soft human with fingers)
S=/tmp/claude-0/s/924393148190/scratchpad/ep60; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
cd $S/v13; until grep -q "^img S14" run8.log; do sleep .5; done
pkill -f "pic13.py j9.json"; sleep 2; mv o/S05.png o/S05_human_bad.png
$P ../ai/enc.py j9b.json j9b.pt >> run8.log 2>&1 && $P pic13.py j9b.json j9b.pt o >> run8.log 2>&1
