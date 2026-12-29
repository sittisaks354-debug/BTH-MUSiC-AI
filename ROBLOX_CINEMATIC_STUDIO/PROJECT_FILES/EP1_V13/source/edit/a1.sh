#!/bin/bash
# hook: HD key pictures, four finished cuts, sound, one file
cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e13; P=/opt/mm/root/envs/ai/bin/python; export TH=4
$P mkku.py S01 S02 S03 S04 || exit 1
for c in ${@:-A1 A2 A3 A4}; do $P comp.py $c || exit 1; done
echo "CUTS DONE"
