import sys,re
src=open('/tmp/claude-0/s/924393148190/scratchpad/v9/mix9.py').read().split("S=lambda i")[0].replace('from edl9 import *','from edl8 import *')
exec(src);from dna8 import DNA
S=lambda i:ST[i];Z=lambda i:ST[i]+N_[i]/FPS;q=lambda d:np.arange(int(d*SR))/SR
VO=[(2,'city',.12,(.2,.03)),(4,'phone',.35,(.25,.05)),(18,'cave',.75,(2.2,.26)),(19,'mila',.15,(.25,.03)),(15,'aldencu',.3,(1.5,.16))]
for k,sid,t0,(d,w) in VO:
    v=rd(B+f'v9/vf/{k}.wav')[:,:1];v=flt(v,'high',85);v=v+.28*flt(v,'band',[2500,6500]);i=int((S(sid)+t0)*SR);r=np.sqrt((v**2).mean());v=norm(np.tanh(v/r*.12*1.6)/1.6,.105);L=min(len(v),N-i);vo[i:i+L]+=v[:L];duck[max(0,i-7000):i+L+7000]=1
    ir=rg.standard_normal((len(q(d)),2))*np.exp(-q(d)*6/d)[:,None];ir=flt(ir,'band',[250,5000]);wt=np.stack([fftconvolve(v[:,0],ir[:,c]) for c in(0,1)],1);put(vo,norm(wt,.105)*w*1.6,S(sid)+t0+.012)
k_=int(.22*SR);c=np.cumsum(np.pad(duck,(k_,0)));duck=(c[k_:]-c[:-k_])/k_
nz=lambda d,b:flt(rg.standard_normal((int(d*SR),2)),'band',b)
# places
bed('rain',0,Z('phone'),.95);bed('void',S('cave')-.15,Z('cave'),.5,fi=.4,fo=.1);A_,B_=S('mila'),Z('iriscu');d=B_-A_
put(fx,fade(norm(nz(d,[300,1800])),.3,.4),A_,.10)
a,b=S('iris')-.1,B_   # market: many low voices, made of modulated formant noise, no words
for f0 in(260,340,430,610,820,1150):
    n=nz(b-a,[f0*.85,f0*1.18]);x=q(b-a)[:len(n)];m=np.interp(x,np.arange(0,b-a+.2,.13),np.clip(rg.normal(.35,.4,len(np.arange(0,b-a+.2,.13))),0,1));put(fx,fade(norm(n)*m[:,None],.3,.3),a,.16)
bed('hall',S('alden'),Z('after'),.42,fi=.3,fo=.3)
for i in range(16):
    dd=.12;x=q(dd);f0=rg.uniform(2600,4200);y=np.sin(2*np.pi*(f0*x+rg.uniform(-3500,3500)*x*x))*np.sin(np.pi*x/dd)**2;p=rg.uniform(.2,.8);t=A_+rg.uniform(.1,d-1);[put(fx,(y[:,None]*np.array([[p,1-p]])),t+j*.16,.028) for j in range(3)]
for t in(.4,1.7,2.9,3.6):  # drips
    x=q(.5);y=np.sin(2*np.pi*(900*x+1400*x*x))*np.exp(-x*22);put(fx,(y[:,None]*np.ones((1,2))),S('cave')+t,.05);put(fx,(y[:,None]*np.ones((1,2))),S('cave')+t+.21,.02)
def step(t,kind,g):
    x=q(.24)
    if kind=='wet':y=nz(.24,[180,2600])*np.exp(-x*26)[:,None]+(np.sin(2*np.pi*70*x)*np.exp(-x*30))[:,None]*2
    if kind=='stone':y=nz(.24,[500,4200])*np.exp(-x*60)[:,None]+(np.sin(2*np.pi*95*x)*np.exp(-x*38))[:,None]*2
    if kind=='metal':y=nz(.24,[1200,6000])*np.exp(-x*42)[:,None]*1.2+(np.sin(2*np.pi*62*x)*np.exp(-x*24))[:,None]*3+(np.sin(2*np.pi*2350*x)*np.exp(-x*34))[:,None]*.35
    put(fx,norm(y),t,g)
def steps(sid,id,s0,v,kind,g,run=0,t1=9):   # contacts read from the same gait that moves the feet
    G=DNA[id]['gait'];D_=G['stride']*DNA[id]['build']['h']*(.88+.80*run)
    for n in range(0,60):
        t=(n/2*D_-s0)/v
        if 0<=t<min(t1,N_[sid]/FPS):step(S(sid)+t,kind,g)
steps('city','CH01',.4,1.55,'wet',.5);steps('iris','CH07',.3,1.45,'stone',.42);steps('alden','CH08',.2,1.75,'metal',.75);steps('run','CH02',0,5.2,'stone',.7,1);steps('clash','CH02',0,5.4,'stone',.6,1,.36)
def whoosh(t,d,g,f=(400,3000)):
    x=q(d);y=nz(d,list(f))*(np.sin(np.pi*x/d)**2)[:,None];put(fx,norm(y),t,g)
for t in(.45,.95):whoosh(S('mila')+t,.18,.12,(600,3500))          # shaking her sleeve
whoosh(S('offer')+.5,.35,.12);whoosh(S('offer')+2.3,.4,.13);step(S('offer')+2.78,'stone',.12);whoosh(S('iriscu')+.35,.35,.10)
x=q(.10);[put(fx,norm(nz(.10,[1500,7000])*np.exp(-x*50)[:,None]),S('iriscu')+.78+j*.045,.14) for j in range(3)]     # crust
for j in range(5):whoosh(S('alden')+.3+j*.7,.5,.13,(150,900))
hit('riser',S('aldencu')+.55,.4,o=1.0,d=1.3);hit('hit',S('aldencu')+1.95,.55);hit('heart',S('aldencu')+2.0,.7,d=1.4)
hit('heart',S('ready')+.1,.6,d=2.);whoosh(S('ready')+1.35,.5,.25);hit('blade',S('ready')+1.45,.35)
for j in range(6):whoosh(S('run')+j*.27,.26,.14,(200,1500))
hit('riser',S('clash')-.7,.45,o=1.1,d=1.4);whoosh(S('clash')+.42,.30,.65,(500,5000));hit('blade',S('clash')+.70,1.05);hit('hit',S('clash')+.71,1.15);put(fx,fade(norm(nz(.9,[2500,9000])*np.exp(-q(.9)*5)[:,None]),.002,.3),S('clash')+.72,.22)
y=nz(.8,[250,2200])*np.exp(-q(.8)*3)[:,None];put(fx,norm(y),S('after')+.02,.42);step(S('after')+1.35,'stone',.8);whoosh(S('after')+.4,.4,.3)
for j,t in enumerate((1.55,2.0,2.45)):x=q(.38);y=nz(.38,[500,2400])*(np.sin(np.pi*x/.38)**2)[:,None];put(fx,norm(y),S('after')+t,.12)       # breath
hit('hit',S('cast')+.02,.7);hit('riser',S('cast')-.9,.4,o=1.,d=1.);hit('hit',S('cast')+1.35,.65)
def cue(f,a,b,g,o,fi,fo):m=rd(f)[int(o*SR):][:int((b-a)*SR)];m=flt(m,'high',60);put(mus,fade(norm(m),fi,fo),a,g)
D='/tmp/claude-0/s/924393148190/scratchpad/script/mus/dark.audio';H=D.replace('dark','home')
cue(D,0,Z('cave')-.2,.50,24,.05,.6);cue(H,S('mila')+.1,Z('iriscu')+.2,.66,30,.2,.4);cue(D,S('alden')-.05,S('clash')+.70,.72,28,.1,.03);cue(D,S('clash')+1.0,Z('after')+.1,.6,48,.3,.2);cue(D,S('cast'),Z('cast'),.95,34,.03,.9)
y=vo*1.5+mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000','mix8a.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);print('voice',round(r(vo[s]*1.5),1),'bed',round(r((mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8)[s]),1))
# ปรับซ้ำจากค่าที่วัดได้จริง
import re
for _ in range(3):
    m=subprocess.run(['ffmpeg','-i','mix8a.wav' if _==0 else 'mix8.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',m)[-1]);G_=(-14.-I) if _==0 else G_+(-14.-I)
    subprocess.run(['ffmpeg','-y','-v','error','-i','mix8a.wav','-af',f'volume={G_}dB,alimiter=limit=.80:level=0:attack=3:release=60','-ar','48000','mix8.wav'],check=True)
print('gain',round(G_,2),'before',I)
