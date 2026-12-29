#!/bin/bash
# after the first four pictures: voices, then motion for the hook (one heavy model at a time)
cd /tmp/claude-0/s/924393148190/scratchpad/ep60/v13; P=/opt/mm/root/envs/ai/bin/python; export HF_HUB_DISABLE_PROGRESS_BARS=1 TQDM_DISABLE=1
echo "== text"; [ -f w2t.pt ] || $P ../ai/wtxt.py w2.json w2t.pt
echo "== first frames"; $P ../ai/prep.py w2h.json w2f.pt
echo "== motion"; $P ../ai/wan.py w2h.json w2t.pt w2f.pt w
echo "== full decode"; for i in "$@"; do TH=4 $P ../ai/fvae.py w $i; done
echo "HOOK DONE"
