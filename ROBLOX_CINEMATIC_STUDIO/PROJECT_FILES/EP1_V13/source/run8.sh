#!/bin/bash
# after the hook motion: four finished cuts, then the next nine pictures
S=/tmp/claude-0/s/924393148190/scratchpad/ep60; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
cd $S/v13; until grep -q "HOOK DONE" run7.log; do sleep 1; done
echo "== cuts $(date -u +%T)"; $S/e13/a1.sh; echo "== cuts end $(date -u +%T)"
cd $S/v13; $P ../ai/enc.py j9.json j9.pt && $P pic13.py j9.json j9.pt o
