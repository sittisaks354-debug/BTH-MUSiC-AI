#!/bin/bash
# hook_out.sh: sound of the first 8 s, one file, soft end of the sound, then all the measuring tools
cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e13; O=out/V13_hook_8s.mp4
python3 mix.py out/hook.wav 8.0 | tail -1
python3 join.py out/hook_raw.mp4 A1 A4 out/hook.wav || exit 1
ffmpeg -y -v error -i out/hook_raw.mp4 -c:v copy -af "afade=t=out:st=7.62:d=.38" -c:a aac -b:a 256k -movflags +faststart $O && ls -la $O
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,avg_frame_rate,duration -of csv=p=0 $O
