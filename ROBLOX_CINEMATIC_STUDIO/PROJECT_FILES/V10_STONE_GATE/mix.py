import numpy as np,subprocess,re
S=48000;D=8.4;N=int(S*D);B='/tmp/claude-0/s/924393148190/scratchpad/'
def rd(p,ss=0):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).copy()
o=np.zeros((N,2));
def put(x,t,g,fi=.01,fo=.1,peak=1):
    x=x/(np.abs(x).max()+1e-9) if peak else x/(np.sqrt((x**2).mean())+1e-9)*.1
    n=len(x);e=np.minimum(1,np.arange(n)/(fi*S))*np.minimum(1,np.arange(n)[::-1]/(fo*S));i=int(t*S);n=min(n,N-i);o[i:i+n]+=(x*e[:,None])[:n]*g
X=B+'v8/sx/'
r=rd(X+'rain.mp3');put(np.vstack([r,r])[:N],0,.42,.3,.9,0)
v=rd(X+'void.mp3');put(v[:int(S*D)],0,.35,1,1,0)
t=np.arange(N)/S;dr=(np.sin(2*np.pi*41*t)+.5*np.sin(2*np.pi*61.5*t+np.sin(t)))*np.clip(t/8,0,1)**1.3*.10;o+=dr[:,None]
put(rd(X+'box.mp3'),.72,.30);q=rd(X+'riser.mp3');put(q[:int(1.8*S)],.95,.12,.4,.5)
g=t-.95;sh=sum(np.sin(2*np.pi*f*t)*a for f,a in((523,.5),(784,.35),(1175,.2)))*np.clip(g/.8,0,1)*np.exp(-np.clip(g-1.2,0,9)*.7)*.022;o+=sh[:,None]
put(rd(X+'door.mp3'),2.6+.30,.55)
for k in range(4):
    n=int(.16*S);w=np.random.RandomState(k).randn(n)*np.exp(-np.arange(n)/S*38);w=np.convolve(w,np.ones(28)/28,'same');put(np.stack([w,w],1),2.6+1.25+k*.48,.26+.05*k)
put(rd(X+'hit.mp3'),5.8,.5,.005,.5);h=rd(X+'heart.mp3');put(h[:int(3*S)],5.4,.28,.1,.5)
vo=rd(B+'v9/vf/13.wav');m=np.zeros(N);i=int(5.62*S);put(vo,5.62,.85,.01,.05)
e=np.minimum(1,(N-np.arange(N))/(.5*S))[:,None];o*=e
open('a.f32','wb').write(o.astype('f4').tobytes())
R=['-f','f32le','-ar','48000','-ac','2','-i','a.f32']
subprocess.run(['ffmpeg','-y','-v','error',*R,'-af','highpass=f=30,loudnorm=I=-14.5:TP=-1.8:LRA=9','-ar','48000','mix.wav'],check=True)
print(re.findall(r'(?:I:|Peak:)\s+-?[\d.]+',subprocess.run(['ffmpeg','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr)[-2:])
