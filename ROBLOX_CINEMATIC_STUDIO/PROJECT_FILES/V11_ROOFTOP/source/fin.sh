cd /tmp/claude-0/s/924393148190/scratchpad/v13
for i in 0 1 2 3;do python3 post.py $i 4 fr sr & done;wait
rm -f l.txt;for s in call match eyes opn behind2 turn kcu2;do for f in sr/${s}_*.jpg;do echo "file '$f'"; echo "duration 0.0416667";done;done > l.txt
ffmpeg -y -v error -r 24 -f concat -safe 0 -i l.txt -i mix.wav -vf "fps=24,ass=c.ass:fontsdir=/tmp/claude-0/s/924393148190/scratchpad/ai/fonts" -c:v libx264 -preset medium -crf 18 -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest tmp.mp4 && mv tmp.mp4 TEST_V11.mp4 && ffprobe -v error -show_entries stream=nb_frames,duration,width,height -of csv=p=0 TEST_V11.mp4
