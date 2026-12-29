#!/bin/bash
# clips one after the other as soon as the two last pictures are drawn; every step skips what is already there, so it can be started again after a stop
S=/tmp/claude-0/s/924393148190/scratchpad/ep60; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
cd $S/v13; until grep -q "ALLDONE" run12.log; do sleep 1; done
for J in w3a w3b; do [ $J = w3b ] && until [ -e w/go3 ]; do sleep 1; done
[ -e ${J}t.pt ] || $P ../ai/wtxt.py $J.json ${J}t.pt; [ -e ${J}f.pt ] || $P ../ai/prep.py $J.json ${J}f.pt; $P ../ai/wan.py $J.json ${J}t.pt ${J}f.pt w
for i in $(python3 -c "import json;print(*[j['id'] for j in json.load(open('$J.json'))])"); do [ -e w/$i/full.ok ] || { TH=4 $P ../ai/fvae.py w $i && touch w/$i/full.ok; }; done; echo "CLIPS DONE $J $(date -u +%T)"; done
