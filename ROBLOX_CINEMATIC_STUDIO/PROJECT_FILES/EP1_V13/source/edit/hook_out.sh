#!/bin/bash
# hook_out.sh: sound of the first 8 s, one master (no second encoding), one phone-friendly file with a soft end of the sound
cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e13
python3 mix.py out/hook.wav 8.0 | tail -1
python3 join.py out/hook_raw.mp4 A1 A4 out/hook.wav || exit 1
./deliver.sh out/hook_raw.mp4 out/EP1_V13_opening_8s.mp4 7.62
