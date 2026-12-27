S=/tmp/claude-0/s/924393148190/scratchpad/sr; rm -f $S/v4st*.jpg $S/w*.jpg; L="1_.6 2_.5 3_.5 4_.6 5_.5 7_.55 8_.5 9_.5 10_.5 11_.3 14_.6 15_.7 16_.3 16_.9"
for x in $L; do echo ${x/_/ }; done | xargs -P4 -L1 python3 film4.py 2>&1 | tail -3
i=0; for x in $L; do ffmpeg -y -v error -i $S/v4st${x/_./_0.}.jpg -vf scale=330:-1 $S/w$(printf %02d $i).jpg; i=$((i+1)); done; ffmpeg -y -v error -i $S/w%02d.jpg -vf tile=7x2 -frames:v 1 $S/sheet.jpg
python3 -c "
import cv2,glob
for f in sorted(glob.glob('$S/v4st*.jpg')):g=cv2.imread(f,0)/255;print(f[-10:-4],round(g.mean(),2),end=' | ')"
