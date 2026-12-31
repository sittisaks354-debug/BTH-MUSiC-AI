"""every finished shot is copied to disk as a near-lossless film, because /dev/shm does not survive a restart"""
import os,subprocess,glob,edl3,fcntl
L=open('/dev/shm/keep.lock','w');fcntl.flock(L,fcntl.LOCK_EX)
for s in edl3.DUR:
    n=edl3.N30(s);o=f'arc3/{s}.mp4';F=glob.glob(f'/dev/shm/fr3/{s}_???.webp')
    if len(F)<n or (os.path.exists(o) and os.path.getmtime(o)>max(map(os.path.getmtime,F))):continue
    subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-i',f'/dev/shm/fr3/{s}_%03d.webp','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-pix_fmt','yuv420p',o+'.t.mp4'],check=True);os.replace(o+'.t.mp4',o);print('KEPT',s,n,os.path.getsize(o)//1024,'KB',flush=True)
