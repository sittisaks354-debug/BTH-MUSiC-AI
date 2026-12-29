#!/bin/bash
# deliver.sh raw.mp4 out.mp4 [sound fade start] : phone-friendly file (high quality, smaller), then a check that nothing visible was lost
I=$1;O=$2;F=${3:-};A="-c:a aac -b:a 256k";[ -n "$F" ] && A="-af afade=t=out:st=$F:d=0.38 $A"
ffmpeg -y -v error -i $I -c:v libx264 -preset slow -crf 17 -maxrate 20M -bufsize 40M -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 60 $A -movflags +faststart $O || exit 1
ls -la $O | awk '{print $5}';ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,avg_frame_rate,duration,nb_frames -of csv=p=0 $O
ffmpeg -v error -i $O -i $I -lavfi "[0:v][1:v]ssim=stats_file=-" -t 2 -f null - 2>/dev/null | awk -F'All:' '{split($2,a," ");s+=a[1];n++;if(m==""||a[1]<m)m=a[1]}END{print "ssim mean",s/n,"min",m,"frames",n}'
