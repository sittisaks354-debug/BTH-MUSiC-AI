import subprocess,cv2,numpy as np,sys
F='/tmp/claude-0/s/924393148190/scratchpad/v17/out/EP1_V18.mp4';FD='/tmp/claude-0/s/924393148190/scratchpad/ai/fonts'
W,H=1080,1920
C={'c1':(33.07,50.40),'c2':(74.04,91.47),'c3':(91.47,113.97),'c4':(117.37,132.37)}
n=sys.argv[1];a,b=C[n];f0=round(a*30);N=round(b*30)-f0;T=N/30;E=2.2
t=lambda s:f'0:00:{s:05.2f}'
open(f'/dev/shm/clips/{n}.ass','w').write(f'''[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: A,KanitX,150,&H00FFA8CF,&H00130B0B,&H80000000,-1,1,8,0,5,60,60,0
Style: B,KanitX,74,&H00FFFFFF,&H00130B0B,&H80000000,-1,1,6,0,5,60,60,0
[Events]
Format: Layer, Start, End, Style, Text
Dialogue: 0,{t(T+.1)},{t(T+E)},A,{{\\fad(180,0)\\pos(540,820)}}เลเวล -0
Dialogue: 0,{t(T+.25)},{t(T+E)},B,{{\\fad(180,0)\\pos(540,990)}}ดูเต็มเรื่อง EP.1 ในช่องนี้
''')
r=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{(f0-.4)/30:.4f}','-i',F,'-frames:v',str(N),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
o=f'/dev/shm/clips/{n}.mp4'
w=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-ss',f'{f0/30:.4f}','-t',f'{T:.4f}','-i',F,
 '-filter_complex',f"[0:v]ass=/dev/shm/clips/{n}.ass:fontsdir={FD}[v];[1:a]afade=t=in:d=0.04,afade=t=out:st={T-.35:.3f}:d=0.35,apad=whole_dur={T+E:.3f}[a]",
 '-map','[v]','-map','[a]','-threads','2','-c:v','libx264','-preset','medium','-crf','19','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-c:a','aac','-aac_coder','twoloop','-b:a','192k','-ar','48000','-movflags','+faststart',o],stdin=subprocess.PIPE)
k=0
while 1:
    d=r.stdout.read(W*H*3)
    if len(d)<W*H*3:break
    w.stdin.write(d);L=d;k+=1
L=np.frombuffer(L,'u1').reshape(H,W,3)
B=cv2.GaussianBlur(L,(0,0),26)
for i in range(round(E*30)):
    z=1+.0016*(i+1);M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]);q=min(1,(i+1)/9);g=1-.6*q;X=cv2.addWeighted(L,1-q,B,q,0)
    w.stdin.write((cv2.warpAffine(X,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)*g).astype('u1').tobytes())
w.stdin.close();w.wait();print(n,'frames',k,'want',N,'len',round(T+E,2))
