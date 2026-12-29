import subprocess,sys,numpy as np,json
sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/vs');from sheet import V,S,dur
import cv2
for v in sys.argv[1:]:
    f=V[v] if V[v][0]=='/' else S+V[v];d=dur(f);n=min(int(d*2),60);B=[];M=[];C=[];D=[];K=[]
    st=max(d/60,.5)
    P=[]
    for i in range(10):
        p=subprocess.run(['ffmpeg','-v','error','-threads','2','-ss',f'{d*(i+.4)/10:.2f}','-t','1.2','-i',f,'-vf','fps=10,scale=180:320','-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout;P.append(np.frombuffer(p,np.uint8).reshape(-1,320,180,3))
    a=np.concatenate(P);mv=np.concatenate([np.abs(np.diff(q.astype(np.float32)@np.float32([.114,.587,.299])/255,axis=0)).mean((1,2)) for q in P])
    x=a[::5].astype(np.float32)/255;y=x@np.float32([.114,.587,.299]);lab=np.stack([cv2.cvtColor(q,cv2.COLOR_BGR2LAB) for q in x]);ch=np.hypot(lab[...,1],lab[...,2]).mean();g=a.astype(np.float32)@np.float32([.114,.587,.299])/255;mo=mv
    print(json.dumps(dict(v=v,sec=round(d,1),light=round(float(y.mean()),3),black=round(float((y<.1).mean()),3),colour=round(float(ch),1),motion=round(float(np.median(mo)),4))),flush=True)
