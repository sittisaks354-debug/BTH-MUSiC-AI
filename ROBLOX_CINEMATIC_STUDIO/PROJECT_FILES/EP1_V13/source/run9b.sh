#!/bin/bash
# after the nine pictures of the stairwell and the road: portraits only while nothing more urgent waits; as soon as w/go2 exists the ten clips, decoded, and the finished cuts B1 to C2; then the remaining portraits
S=/tmp/claude-0/s/924393148190/scratchpad/ep60; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
cd $S/v13; until grep -q "ALLDONE" run8.log; do sleep 1; done
port(){ echo "== portraits $(date -u +%T)"; [ -e j10.pt ] || $P ../ai/enc.py j10.json j10.pt; STOP=$1 $P pic13.py j10.json j10.pt o | sed 's/^ALLDONE/PORTRAITS END/'; }
[ -e w/go2 ] || port w/go2
while [ ! -e w/go2 ]; do sleep 1; done; echo "== clips $(date -u +%T)"
$P ../ai/wtxt.py w2b.json w2bt.pt && $P ../ai/prep.py w2b.json w2bf.pt && $P ../ai/wan.py w2b.json w2bt.pt w2bf.pt w
I=$(python3 -c "import json;print(*[j['id'] for j in json.load(open('w2b.json'))])"); for i in $I; do TH=4 $P ../ai/fvae.py w $i; done; echo "CLIPS DONE $(date -u +%T)"
cd $S/e13; TH=4 $P mkku.py $I && for c in B1 B2 B3 B4 B5 B6 B7 C1 C2; do TH=4 $P comp.py $c || exit 1; done; echo "CUTS2 DONE $(date -u +%T)"
cd $S/v13; port none
