import subprocess,sys,json,cv2,numpy as np,os
S='/tmp/claude-0/s/924393148190/scratchpad/'
V=dict(V1='ep1/EP1.mp4',FILM='film/EP1_film_test.mp4',REAL='film/EP1_realistic.mp4',V2='sr/v2_backup.mp4',V6='v8/EP1_realistic_v6.mp4',V7='v9/out/EP1_realistic_v7.mp4',V8='v10/out/V8_PREVIEW.mp4',V9='v11/out/EP1_V9.mp4',V10='v12/TEST_V10.mp4',V11='v13/TEST_V11.mp4',V3='/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/PROJECT_FILES/EP1_REALISTIC_V2/EP1_realistic_v3.mp4',V5='/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/PROJECT_FILES/EP1_REALISTIC_V4/EP1_realistic_v5.mp4',V12='ep60/e1/out/EP1_V12_opening_sample.mp4')
def dur(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def fr(f,t,w=0):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1']+(['-vf',f'scale={w}:-2'] if w else [])+['-f','image2pipe','-c:v','png','-'],capture_output=True).stdout;return cv2.imdecode(np.frombuffer(p,np.uint8),1)
if __name__=='__main__':
    n=14
    for v in sys.argv[1:]:
        f=V[v] if V[v][0]=='/' else S+V[v];d=dur(f);r=[]
        for i in range(n):
            t=d*(i+.5)/n;a=fr(f,t,150);a=cv2.resize(a,(150,267));cv2.putText(a,f'{t:.1f}',(4,16),0,.5,(0,255,255),2);r.append(a)
        cv2.imwrite(f'{S}ep60/vs/{v}.png',np.hstack(r));print(v,round(d,1),flush=True)
