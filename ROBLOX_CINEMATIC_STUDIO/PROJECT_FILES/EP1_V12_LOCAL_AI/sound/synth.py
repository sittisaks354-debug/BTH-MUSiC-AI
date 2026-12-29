"""synth.py: the few sounds no recording gives us (phone tones, bells, heart, belly, light) - made here, own work"""
import numpy as np;from scipy.io import wavfile;from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;r=np.random.default_rng(5);O='/tmp/claude-0/s/924393148190/scratchpad/ep60/sfx/w/'
def t(d):return np.arange(int(d*SR))/SR
def bp(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'high',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'low',fs=SR,output='sos'),x)
    return x
def env(n,a=.004,d=.3):q=np.arange(n)/SR;return np.minimum(q/a,1)*np.exp(-q/d)
def room(x,T=.8,w=.25,lo=250,hi=7000,s=1):
    q=t(T);g=np.random.default_rng(s);L=[]
    for _ in(0,1):i=bp(g.normal(0,1,len(q))*np.exp(-q*6.9/T),lo,hi);L.append(fftconvolve(x,i/np.sqrt((i**2).sum()))*w)
    y=np.stack(L,1);y[:len(x)]+=x[:,None];return y
def save(n,x,pk=.7):
    x=x if x.ndim==2 else np.stack([x,x],1);x=x/np.abs(x).max()*pk;wavfile.write(O+n+'.wav',SR,x.astype(np.float32));print(n,round(len(x)/SR,2),end=' ')
def put(B,x,s,g=1.):
    i=int(s*SR);n=min(len(x),len(B)-i)
    if n>0:B[i:i+n]+=x[:n]*g
def bell(f,d=1.2,b=.0,par=((1,1,1.),(2.76,.42,.55),(5.4,.20,.3),(8.9,.09,.16))):
    q=t(d*2);return sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q/(d*k*.35)) for m,a,k in par)*np.minimum(q/.0015,1)
def mar(f,d=.5):q=t(d*2);return (np.sin(2*np.pi*f*q)*np.exp(-q/(d*.35))+.35*np.sin(2*np.pi*f*3.93*q)*np.exp(-q/(d*.08))+.12*np.sin(2*np.pi*f*9.2*q)*np.exp(-q/.02))*np.minimum(q/.001,1)
# phone: busy tone, ringing on the other side, end of call, own soft ringtone for mother
q=t(3.2);g=((q%1.)<.5)*1.;g=np.convolve(g,np.ones(240)/240,'same');save('busy',bp((np.sin(2*np.pi*425*q)+.25*np.sin(2*np.pi*850*q))*g,300,3300))
q=t(1.1);save('ringback',bp(np.sin(2*np.pi*425*q)*np.convolve((q<1.)*1.,np.ones(400)/400,'same'),300,3300))
B=np.zeros(int(1.6*SR));[put(B,np.sin(2*np.pi*480*t(.17))*np.hanning(int(.17*SR))**.3,.02+.3*i) for i in range(3)];save('hangup',bp(B,300,3400))
B=np.zeros(int(3.4*SR))
for i,(n,s) in enumerate(((76,0),(79,.17),(84,.34),(83,.51),(79,.68),(76,.85),(79,1.02),(72,1.19),(76,1.7),(79,1.87),(84,2.04),(88,2.21),(86,2.38),(84,2.55))):put(B,mar(440*2**((n-69)/12),.55),s,.9)
save('ringmom',room(bp(B,250,8000),.35,.12))
B=np.zeros(int(.9*SR));put(B,mar(784,.3),0);put(B,mar(1175,.4),.11);save('connect',B)
# five stars, one step higher each time
for i,n in enumerate((79,81,83,86,91)):save(f'star{i}',room(bell(440*2**((n-69)/12),1.0)+.4*bell(440*2**((n-57)/12),1.0),1.2,.22,s=i))
# little interface blips of the sorting centre
B=np.zeros(int(1.2*SR));[put(B,np.sin(2*np.pi*f*t(.05))*np.hanning(int(.05*SR)),s) for f,s in((1568,0),(2093,.07),(2637,.14))];save('blip',room(B,.9,.35))
B=np.zeros(int(2.*SR));[put(B,mar(f,.6),s) for f,s in((523.25,0),(659.25,.13),(783.99,.26),(1046.5,.42))];save('jingle',room(B,1.4,.35))
# the heart: two dull knocks
def thump(f0,f1,d):q=t(d);f=f1+(f0-f1)*np.exp(-q/.035);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q/(d*.28))*np.minimum(q/.003,1)
B=np.zeros(int(1.1*SR));put(B,thump(120,52,.35),0);put(B,thump(100,46,.32),.27,.72);n=bp(r.normal(0,1,len(B)),60,260)*0;save('heart',bp(B+n,30,900))
# a very empty stomach: glottal grumble through two moving formants
q=t(1.55);f=62+22*np.sin(2*np.pi*1.35*q+.6)+14*np.sin(2*np.pi*3.1*q)+6*np.cumsum(r.normal(0,1,len(q)))/np.sqrt(SR);ph=np.cumsum(f)/SR;s=(2*(ph%1)-1)+.5*bp(r.normal(0,1,len(q)),80,900);am=np.clip(np.sin(np.pi*q/1.55),0,1)**.6*(.55+.45*np.sin(2*np.pi*(6.5+3*np.sin(q*5))*q));y=0
for c,b,a in((230,70,1.),(520,120,.6),(980,200,.22)):y=y+a*sosfilt(butter(2,[c-b,c+b],'band',fs=SR,output='sos'),s)
save('growl',room(y*am,.3,.10))
# soul light: rising shimmer of many small bells + breath
B=np.zeros(int(3.6*SR))
for i in range(120):s=r.uniform(0,2.7);n=r.choice([0,2,4,7,9,12,14,16,19,21,24]);put(B,bell(440*2**((n+7)/12)*(1+.6*s/2.7),.5),s,r.uniform(.05,.35)*(.3+s/2.7))
a=bp(r.normal(0,1,len(B)),500,5200);a*=np.interp(np.arange(len(B))/SR,[0,2.6,3.2,3.6],[0,1,.6,0])**2;save('soul',room(B+a*.35,2.2,.5,s=9))
B=np.zeros(int(3.2*SR))
for i in range(90):s=abs(r.normal(0,.75));n=r.choice([0,3,5,7,10,12,15,17,19,22,24]);put(B,bell(660*2**(n/12),.42),min(s,2.8),r.uniform(.08,.4)*np.exp(-s*.7))
save('shatter',room(B,2.2,.45,s=11))
# a word that is swallowed: a breath going backwards
q=t(1.3);a=bp(r.normal(0,1,len(q)),350,3800)*np.clip(q/1.2,0,1)**2.4*np.where(q>1.2,np.exp(-(q-1.2)/.02),1);save('swallow',room(a+.5*thump(210,70,1.3)[::-1]*0,.6,.2))
B=np.zeros(int(1.3*SR));put(B,thump(170,58,.5),0,1.);put(B,bp(r.normal(0,1,int(.10*SR))*np.exp(-t(.10)/.018),700,6000),0,.8);put(B,bp(r.normal(0,1,int(.3*SR))*np.exp(-t(.3)/.07),150,1500),.004,.5);save('stamp',room(B,1.4,.35,s=13))
B=np.zeros(int(.5*SR));put(B,thump(260,120,.2),0,1.);put(B,bp(r.normal(0,1,int(.05*SR))*np.exp(-t(.05)/.008),900,7000),0,.5);save('knock',room(B,.25,.15))
# somebody's number goes out: detuned bell that falls
q=t(2.4);f=880*np.exp(-q*.55);y=sum(a*np.sin(2*np.pi*np.cumsum(f*m)/SR)*np.exp(-q/(.9*k)) for m,a,k in((1,1,1),(1.007,.7,1),(2.76,.3,.5)))*np.minimum(q/.004,1);save('numout',room(y,2.4,.5,s=17))
print()
