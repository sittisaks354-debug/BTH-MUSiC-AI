import subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from edl import *
SR=48000;import os,sys;LIM=float(os.environ.get('LIM','0'));N=int(TOTAL*SR);rg=np.random.default_rng(6);B='/tmp/claude-0/s/924393148190/scratchpad/'
def flt(x,k,f,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','48000','-ac','2','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
def norm(m,r=.1):return m/(np.sqrt((m**2).mean())+1e-9)*r
vo=np.zeros((N,2));fx=np.zeros((N,2));mus=np.zeros((N,2));duck=np.zeros(N)
def put(b,m,t,g=1):
    i=int(t*SR)
    if i<0:m=m[-i:];i=0
    m=m[:N-i];b[i:i+len(m)]+=m*g
def fade(m,fi=.05,fo=.2):
    m=m.copy();q=np.arange(len(m))/SR;return m*(np.minimum(1,q/fi)*np.minimum(1,np.maximum(0,(q[-1]-q)/fo)))[:,None]
SX={}
def sx(n):
    if n not in SX:SX[n]=norm(rd(B+f'v8/sx/{n}.mp3'))
    return SX[n]
def hit(n,t,g=1,o=0,d=None,fi=.01,fo=.25,b=None):
    m=sx(n)[int(o*SR):];m=m[:int(d*SR)] if d else m;put(fx if b is None else b,fade(m,fi,fo),t,g)
def bed(n,a,b,g,lp=None,fi=.12,fo=.12):
    m=sx(n);L=int((b-a+fi/2+fo/2)*SR);x=int(.5*SR);out=m.copy()
    while len(out)<L:   # crossfaded loop
        w=np.linspace(0,1,x)[:,None];out=np.concatenate([out[:-x],out[-x:]*(1-w)+m[:x]*w,m[x:]])
    out=out[:L]
    if lp:out=flt(out,'low',lp)
    put(fx,fade(out,fi,fo),a-fi/2,g)
S=lambda i:ST[i];Z=lambda i:ST[i]+DUR[i]
# voices, each in the acoustic space of its scene
SPACE={'hook':(.25,.05),'ride':(.2,.03),'mom1':(.25,.05),'mom2':(.25,.05),'eat':(.3,.05),'sad':(.3,.05),'jump':(.3,.05),'kan1':(.3,.03),'kan2':(.3,.03),'void1':(2.6,.42),'void3':(2.2,.26),'fall':(1.2,.12),'wake':(.2,.02),'who':(.4,.03),'ring0':(.9,.08),'eye':(1.6,.20)}
for e in E:
    for k,t0 in e[2]:
        v=rd(B+f'v9/vf/{k}.wav')[:,:1];v=flt(v,'high',85);v=v+.28*flt(v,'band',[2500,6500]);i=int((ST[e[0]]+t0)*SR)
        r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;v=norm(v,.105);d,w=SPACE.get(e[0],(.9,.10))
        L=min(len(v),N-i);vo[i:i+L]+=v[:L];duck[max(0,i-7000):i+L+7000]=1
        q=np.arange(int(d*SR))/SR;ir=rg.standard_normal((len(q),2))*np.exp(-q*6/d)[:,None];ir=flt(ir,'band',[250,5000]);wt=np.stack([fftconvolve(v[:,0],ir[:,c]) for c in(0,1)],1);wt=norm(wt,.105)*w*1.6;put(vo,wt,ST[e[0]]+t0+.012)
        if k==17:put(vo,flt(v*np.ones((1,2)),'band',[600,6000])*.35,ST[e[0]]+t0+.09)
        if k==13 or k==15:put(vo,flt(v*np.ones((1,2)),'low',220)*.8,ST[e[0]]+t0)
k_=int(.22*SR);c=np.cumsum(np.pad(duck,(k_,0)));duck=(c[k_:]-c[:-k_])/k_
# places
bed('rain',0,Z('ride2'),1.0);bed('kitchen',S('mom1'),Z('mom1'),.35);bed('kitchen',S('mom2'),Z('mom2'),.35)
for i in('shopw','eat','sad','jump','kan1','kan2'):bed('rain',S(i),Z(i),.34,2200)
bed('rain',S('tower'),Z('fall'),.75);bed('hall',S('door'),Z('open'),.28);bed('void',S('void1')-.3,Z('void3'),.55,fi=.5,fo=.4)
# events
hit('vib',.0,.75,d=1.0);hit('vib',2.3,.6,d=1.1);hit('hit',0,.55);hit('riser',S('ride')-.75,.35,o=1.6,d=.9)
hit('bike',S('ride'),.62,d=DUR['ride']+DUR['ride2']-.2,fo=.6);hit('ding',S('kan1')+.05,.35);hit('ding',S('jump')+.9,.6);hit('hit',S('kan2')+1.3,.45);hit('ding',S('sad')+2.75,.35);hit('box',S('kan2')+.75,.35)
hit('thunder',S('tower')+.5,.95);hit('door',S('door')+.1,.55);hit('thunder',S('behind')+.75,1.0);hit('box',S('open')+.05,.65);hit('riser',S('open')+.2,.4,d=2.2)
hit('heart',S('label')+.3,.8,d=2.9);hit('heart',S('behind')+.2,.9,d=2.2);hit('hit',S('behind')+.8,.9);hit('hit',S('kil1')+.02,.6);hit('thunder',S('kil1')+1.75,.7);hit('thunder',S('hook')+1.7,.6);hit('hit',S('hook')+1.75,.7);hit('heart',S('ring0'),1.0,d=2.6);hit('riser',S('ring0')+.2,.4,d=2.2);hit('hit',S('ring0')+.02,.5)
hit('blade',S('kil2')+.5,.55);hit('riser',Z('kil2')-1.35,.7,o=.6);hit('hit',S('push')+.26,1.15);hit('fire',S('push')+.24,.7,d=1.4);hit('riser',S('push')-.5,.4,o=1.2,d=.8);hit('fall',S('push')+.5,.45,d=1.3);hit('vib',S('fall')+.1,.4,d=1.0)
hit('fall',Z('fall')-.35,.8);hit('ding',S('void1')+.35,.5);hit('ding',S('void1')+1.55,.4);hit('ding',S('void1')+4.45,.4);hit('glitch',S('void1')+4.95,.75,d=1.1);hit('riser',Z('void3')-1.6,.6,o=.4)
hit('roar',S('dragon')+.45,.72,fo=.9);hit('riser',S('dragon')+1.0,.45,o=.6,d=1.5);hit('fall',S('dragon')+2.05,.6,d=1.0);hit('hit',S('dragon')+2.45,.55);hit('hit',S('dragon')+.1,.6);hit('ding',S('who')+2.15,.6);hit('glitch',S('who')+2.2,.6,d=.9);hit('hit',S('who')+2.15,.9);hit('riser',S('who')+1.2,.4,o=1.0,d=1.0)
# birds and air for the daylight world: soft chirps
q=lambda d:np.arange(int(d*SR))/SR
air=flt(rg.standard_normal((int((S('eye')+1.2-S('wake'))*SR),2)),'band',[300,1800]);put(fx,fade(norm(air),.3,.7),S('wake'),.16)
for i in range(9):
    d=.12;x=q(d);f0=rg.uniform(2600,4200);y=np.sin(2*np.pi*(f0*x+rg.uniform(-3500,3500)*x*x))*np.sin(np.pi*x/d)**2;p=rg.uniform(.2,.8);[put(fx,(y[:,None]*np.array([[p,1-p]])),S('wake')+rg.uniform(.1,3)+j*.16,.035) for j in range(3)]
# neon transformer hum over the roof, and an empty stomach
x=q(Z('kil2')-S('door'));y=sum(np.sin(2*np.pi*f*x)*a for f,a in((100,1),(200,.5),(300,.3),(700,.05)))*(1-.7*((x*3.1)%2.7<.09));put(fx,fade(y[:,None]*np.ones((1,2))*.012,.3,.2),S('door'))
x=q(.62);f=70+38*np.sin(2*np.pi*2.6*x)+18*np.sin(2*np.pi*9*x);y=np.sin(2*np.pi*np.cumsum(f)/SR);y=np.tanh(2.6*y*(.6+.4*np.sin(2*np.pi*17*x)));y=flt(y,'low',650);put(fx,fade(norm(y[:,None]*np.ones((1,2))),.05,.16),S('eat')+2.52,1.25)
# steps in puddles
for i,t0,d,n_ in(('door',.05,.42,4),('kil1',.1,.8,4)):
    for j in range(n_):
        x=q(.22);y=flt(rg.standard_normal((len(x),2)),'band',[180,2600])*np.exp(-x*26)[:,None]+(np.sin(2*np.pi*70*x)*np.exp(-x*30))[:,None]*2;put(fx,norm(y),S(i)+t0+j*d,.6 if i=='kil1' else .4)
def cue(f,a,b,g,o,fi,fo):
    m=rd(f)[int(o*SR):][:int((b-a)*SR)];m=flt(m,'high',60);put(mus,fade(norm(m),fi,fo),a,g)
D=B+'script/mus/dark.audio';H=B+'script/mus/home.audio'
cue(D,0,Z('ride2')+.2,.62,24,.05,.4);cue(H,S('mom1'),S('kan2')+1.2,.55,30,.3,.5);cue(D,S('kan2')+1.1,Z('open')+.1,.50,8,.5,.1);cue(D,S('behind')+.6,Z('fall')+.1,.85,30,.05,.3);cue(H,S('void3'),S('dragon')+.2,.42,52,.8,.6);cue(D,S('dragon')-.05,S('eye')+.9,.75,34,.05,.5);cue(D,S('eye')+1.0,Z('eye'),.95,30,.03,.9)
bed('void',S('eye')+.8,Z('eye'),.5,fi=.5,fo=.7);hit('riser',S('eye')+.05,.6,o=.6,d=1.1);hit('hit',S('eye')+1.05,1.15);hit('thunder',S('eye')+1.05,.6);hit('heart',S('eye')+1.2,.9,d=2.4,fo=.6);hit('blade',S('eye')+1.75,.4);hit('ding',S('eye')+2.5,.35)
y=vo*1.5+mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
y=np.tanh(y*1.9)/1.0
if LIM:y=fade(y[:int(LIM*SR)],.005,.35)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000','mix.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);print('voice',round(r(vo[s]*1.5),1),'bed under voice',round(r((mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8)[s]),1))
