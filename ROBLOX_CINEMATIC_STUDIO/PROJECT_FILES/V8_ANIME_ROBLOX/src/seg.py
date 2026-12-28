import sys;from post8 import *
os.makedirs('sr',exist_ok=True);os.makedirs('seg',exist_ok=True)
for s in sys.argv[1:]:
    if os.path.exists(f'seg/{s}.mp4') and s!='alden':continue
    while not ready(s):time.sleep(2)
    cd=card(s) if s in CARD else None;tl=title();p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'seg/{s}.{os.getpid()}.mp4'],stdin=subprocess.PIPE);t=time.time()
    for k in range(N_[s]):
        p.stdin.write(frame(s,k,cd,tl).tobytes())
        if k%20==0:print(s,k,round(time.time()-t),flush=True)
    p.stdin.close();p.wait();os.replace(f'seg/{s}.{os.getpid()}.mp4',f'seg/{s}.mp4');print('SEG',s,flush=True)
