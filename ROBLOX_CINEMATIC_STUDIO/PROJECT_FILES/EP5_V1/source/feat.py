"""pitch and colour of a voice, to choose the free voice closest to the recordings we own"""
import sys,numpy as np,subprocess
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def feat(f):
    x=pcm(f);x=x/(np.abs(x).max()+1e-9);H=160;W=640;F=[];S=[]
    for i in range(0,len(x)-W,H):
        y=x[i:i+W]*np.hanning(W);e=(y**2).mean()
        if e<2e-4:continue
        a=np.correlate(y,y,'full')[W-1:];lo,hi=16000//400,16000//70;k=lo+a[lo:hi].argmax()
        if a[k]/a[0]>.45:F.append(16000/k)
        S.append(np.log(np.abs(np.fft.rfft(y,1024))**2+1e-8))
    S=np.array(S).mean(0);fr=np.fft.rfftfreq(1024,1/16000);B=np.geomspace(200,7600,25);b=np.array([S[(fr>=B[i])&(fr<B[i+1])].mean() for i in range(24)]);b-=b.mean()
    return np.median(F),np.percentile(F,90)/np.percentile(F,10),b,len(x)/16000
if __name__=='__main__':
    for f in sys.argv[1:]:
        p,r,b,d=feat(f);print(f,round(d,2),'f0',round(p),'range',round(r,2))
