cd /tmp/claude-0/s/924393148190/scratchpad/v9
P="${1:-1b 2b 3a 4a 5b 6b 7b 8a 9b 10b 11a 12b 13b 14a 15b 16b 17b 18a 19a 20a 21a}"
for x in $P; do k=${x%?}; sp=1; [ $k = 16 ] && sp=1.08; ffmpeg -v error -y -i el/$x.mp3 -af "silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,highpass=f=70,atempo=$sp,loudnorm=I=-18:TP=-2,aresample=48000" -ac 1 vf/$k.wav; echo $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 vf/$k.wav); done
