"""vis.py: voice -> mouth. loudness opens the mouth, formants choose wide (i,e) or round (u,o), quiet gaps close it. 30 values a second"""
import numpy as np,subprocess
def load(f,sr=16000):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def lpc(x,p):
    r=np.correlate(x,x,'full')[len(x)-1:len(x)+p];r[0]*=1.0001;a=np.zeros(p+1);a[0]=1;e=r[0]+1e-9
    for i in range(1,p+1):
        k=-(r[i]+np.dot(a[1:i],r[i-1:0:-1]))/e;b=a.copy();b[1:i]+=k*a[i-1:0:-1];b[i]=k;a=b;e*=1-k*k
    return a
def forms(x,sr):
    x=np.append(x[0],x[1:]-.95*x[:-1])*np.hamming(len(x));rt=np.roots(lpc(x,int(sr/1000)+2));rt=rt[np.imag(rt)>.01];f=np.angle(rt)*sr/2/np.pi;b=-sr/np.pi*np.log(np.abs(rt)+1e-9);f=np.sort(f[(f>180)&(b<520)]);return (f[0],f[1]) if len(f)>1 else (500,1500)
def smooth(v,k):
    k=np.float32(k);k/=k.sum();return np.convolve(np.pad(v,len(k)//2,mode='edge'),k,'valid')
def mouth(f,fps=30,pre=0,post=0,gain=1.):
    """-> dict of arrays o (open), w (width), te (teeth) for pre + voice + post seconds"""
    sr=16000;x=load(f,sr) if isinstance(f,str) else f;n=int(np.ceil((len(x)/sr+pre+post)*fps));o=np.zeros(n);w=np.ones(n);on=np.zeros(n);H=int(.032*sr)
    hop=sr/fps;R=np.array([np.sqrt((x[max(int((i-.5)*hop),0):max(int((i-.5)*hop),0)+int(hop*1.3)]**2).mean()+1e-12) for i in range(int(len(x)/hop))]);ref=np.percentile(R[R>R.max()*.05],82)
    p0=int(round(pre*fps))
    for i,r in enumerate(R):
        l=np.clip(r/ref,0,1.25);c=int(i*hop);s=x[max(c-H//2,0):c+H]
        if l<.10 or len(s)<200 or p0+i>=n:continue
        f1,f2=forms(s.astype(np.float64),sr);op=np.clip((f1-260)/520,0,1);o[p0+i]=np.clip(l**.65*(.30+.75*op),0,1);w[p0+i]=np.clip(.62+(f2-800)/1500*.62,.58,1.22);on[p0+i]=1
    o=smooth(o,[.18,.64,.18]);w=smooth(w,[1,2,3,2,1])
    # crisp closings on dips (m, b, p, pauses)
    for i in range(1,n-1):
        if o[i]<.62*min(o[i-1],o[i+1]):o[i]*=.35
    return dict(o=np.clip(o*gain,0,1.05),w=w,on=on)
def blinks(n,fps=30,seed=1,avoid=()):
    """eye openness 0..1 for n frames: 4-5 frame blinks every 1.6-3.8 s"""
    r=np.random.default_rng(seed);v=np.ones(n);t=r.uniform(.5,1.8)
    while t*fps<n-6:
        i=int(t*fps)
        if not any(a<=i<=b for a,b in avoid):
            for k,a in enumerate((.45,.04,.02,.35,.8)):
                if i+k<n:v[i+k]=min(v[i+k],a)
            if r.random()<.18:
                for k,a in enumerate((.4,.05,.5)):
                    if i+8+k<n:v[i+8+k]=min(v[i+8+k],a)
        t+=r.uniform(1.7,3.8)
    return v
if __name__=='__main__':
    import sys,time;t=time.time();m=mouth(sys.argv[1]);print(len(m['o']),round(time.time()-t,2));print(' '.join(f'{a:.1f}/{b:.1f}' for a,b in zip(m['o'],m['w']))[:900])
