import re
src=open('/tmp/claude-0/s/924393148190/scratchpad/v9/mix9.py').read().split("# voices, each")[0].replace('from edl9 import *','from edl11 import *');exec(src)
Z=lambda i:ST[i]+N_[i]/FPS;q=lambda d:np.arange(int(d*SR))/SR;nz=lambda d,b:flt(rg.standard_normal((int(d*SR),2)),'band',b);st=lambda y:y[:,None]*np.ones((1,2))
SP=dict(mom1=(.25,.05),mom2=(.25,.05),eat=(.3,.05),sad=(.3,.05),jump=(.3,.05),kan1=(.3,.03),kan2=(.3,.03),ride=(.2,.03),edge=(.25,.05),void1=(2.6,.42),void3=(2.2,.26),fall=(1.2,.12),wake=(.2,.02),dragon=(.5,.04))
for e in E:
    for k,t0 in e[2]:
        v=rd(B+f'v9/vf/{k}.wav')[:,:1];v=flt(v,'high',85);v=v+.28*flt(v,'band',[2500,6500]);T=ST[e[0]]+t0;i=int(T*SR);r=np.sqrt((v**2).mean());v=norm(np.tanh(v/r*.12*1.6)/1.6,.105);d,w=SP.get(e[0],(.9,.10));L=min(len(v),N-i);vo[i:i+L]+=v[:L];duck[max(0,i-7000):i+L+7000]=1
        ir=flt(rg.standard_normal((len(q(d)),2))*np.exp(-q(d)*6/d)[:,None],'band',[250,5000]);put(vo,norm(np.stack([fftconvolve(v[:,0],ir[:,c]) for c in(0,1)],1),.105)*w*1.6,T+.012)
        if k==17:put(vo,flt(v*np.ones((1,2)),'band',[600,6000])*.35,T+.09)
        if k in(13,15):put(vo,flt(v*np.ones((1,2)),'low',220)*.8,T)
k_=int(.22*SR);c=np.cumsum(np.pad(duck,(k_,0)));duck=(c[k_:]-c[:-k_])/k_
def step(t,kind,g):
    x=q(.24)
    if kind=='wet':y=nz(.24,[180,2600])*np.exp(-x*26)[:,None]+st(np.sin(2*np.pi*70*x)*np.exp(-x*30))*2
    if kind=='stone':y=nz(.24,[500,4200])*np.exp(-x*60)[:,None]+st(np.sin(2*np.pi*95*x)*np.exp(-x*38))*2
    if kind=='metal':y=nz(.24,[1200,6000])*np.exp(-x*42)[:,None]*1.2+st(np.sin(2*np.pi*62*x)*np.exp(-x*24))*3+st(np.sin(2*np.pi*2350*x)*np.exp(-x*34))*.35
    if kind=='giant':x=q(.7);y=nz(.7,[60,500])*np.exp(-x*9)[:,None]*1.2+st(np.sin(2*np.pi*42*x)*np.exp(-x*8))*3
    put(fx,norm(y),t,g)
def whoosh(t,d,g,f=(400,3000)):put(fx,norm(nz(d,list(f))*(np.sin(np.pi*q(d)/d)**2)[:,None]),t,g)
def tone(t,d,fs,g,k=8,w=0):
    x=q(d);y=sum(a*np.sin(2*np.pi*f*x+w*np.sin(2*np.pi*6*x)) for f,a in fs)*np.exp(-x*k);put(fx,fade(st(y),.004,.03),t,g)
def ui(t,g=.05):tone(t,.35,((880,1),(1320,.6)),g,12);tone(t+.07,.4,((1320,1),(1980,.5)),g,11)
def chain(t,d,g):
    for j in range(int(d*26)):f=rg.uniform(1700,4300);tone(t+rg.uniform(0,d),.16,((f,1),(f*1.47,.6),(f*2.09,.3)),g*rg.uniform(.3,1),30)
def ring(t,d,g):   # Thai ringback: 400 Hz, one second on
    x=q(d);y=np.sin(2*np.pi*400*x)*(.6+.4*np.sin(2*np.pi*50*x));y=flt(y,'band',[300,3400]);put(fx,fade(st(y),.02,.03),t,g)
def crash(t,d,g,f=(200,3000)):put(fx,norm(nz(d,list(f))*np.exp(-q(d)*4.5)[:,None]),t,g)
def coin(t,n,g):
    for j in range(n):f=rg.uniform(3200,6200);tone(t+rg.uniform(0,.55),.3,((f,1),(f*1.51,.5)),g*rg.uniform(.3,1),16)
# places
bed('rain',0,Z('ride2'),1.0);bed('kitchen',S('mom1'),Z('mom1'),.35);bed('kitchen',S('mom2'),Z('mom2'),.35);bed('kitchen',S('mom3'),Z('mom3'),.32)
for i in('shopw','eat','sad','kan1','jump','kan2','kan3'):bed('rain',S(i),Z(i),.34,2200)
bed('rain',S('ride3'),Z('fall'),.75);bed('hall',S('door'),Z('label'),.28);bed('void',S('void1')-.2,Z('body'),.55,fi=.4,fo=.3);bed('hall',S('twalk'),TOTAL,.45,fi=.3,fo=.4)
# act 1
hit('vib',0,.75,d=1.0);hit('vib',1.75,.6,d=.9);hit('hit',0,.5);hit('hit',CUTS and S('edge')+E[0][3][0],.7);hit('riser',S('ride')-.75,.35,o=1.6,d=.9)
hit('bike',S('ride'),.62,d=5.0,fo=.5);hit('bike',S('ride3'),.6,d=1.95,fo=.4);ui(S('ride2')+.12,.04);hit('ding',S('kan1')+.05,.30);ui(S('jump')+.05,.06);coin(S('jump')+.12,7,.05);whoosh(S('jump')+.05,.35,.2)
x=q(.62);f=70+38*np.sin(2*np.pi*2.6*x)+18*np.sin(2*np.pi*9*x);y=np.tanh(2.6*np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*17*x)));put(fx,fade(norm(st(flt(y,'low',650))),.05,.16),S('eat')+2.55,1.1)
hit('hit',S('kan3')+.85,.6);hit('riser',S('kan3')-.1,.3,o=1.2,d=1.1)
hit('thunder',S('tower')+.5,.95);hit('door',S('door')+.1,.55)
for j in range(5):step(S('door')+.08+j*.5,'wet',.34)
hit('heart',S('label')+.3,.7,d=2.4);hit('box',S('open')+.35,.7);whoosh(S('open')+.5,.8,.3,(900,7000));tone(S('open')+.55,1.3,((523,1),(659,.8),(988,.6)),.03,2.4)
hit('thunder',S('behind')+.7,1.0);hit('hit',S('behind')+.75,.9)
for j in range(4):step(S('kil1')+.1+j*.62,'wet',.55)
hit('hit',S('kil1')+.02,.55);chain(S('chain')+.05,.95,.075);whoosh(S('chain')+.5,.45,.5);hit('hit',S('chain')+.98,1.0);chain(S('chain')+1.0,.5,.09);chain(S('beg')+.2,3.2,.018)
hit('heart',S('ringc'),1.,d=2.4);tone(S('ringc')+.96,1.0,((2093,1),(3136,.5)),.035,4);hit('riser',S('ringc')+.2,.4,d=2.1)
hit('blade',S('kil2')+.7,.5);hit('thunder',S('kil2')+2.3,.7);hit('riser',S('push')-1.2,.6,o=.6);hit('hit',S('push')+.27,1.15);hit('fire',S('push')+.24,.55,d=1.3);hit('fall',S('push')+.5,.45,d=1.2)
put(fx,fade(norm(nz(3.3,[180,1500])),.3,.12),S('fall'),.30);ring(S('fall')+.35,1.0,.028);ring(S('fall')+2.55,.65,.028);hit('hit',S('fall')+3.16,.9)
ring(S('mom3')+.15,.9,.045);tone(S('mom3')+1.25,.18,((620,1),),.05,3);tone(S('mom3')+1.5,.18,((620,1),),.05,3);step(S('mom3')+2.2,'stone',.10)
# act 1 end: the system
for t in(S('void1')+.42,S('void1')+1.5,S('void2')+.05):ui(t,.06)
hit('glitch',S('void2')+1.72,.8,d=1.0);hit('hit',S('void2')+1.75,.7);ui(S('body')+.5,.06);hit('riser',Z('body')-1.5,.6,o=.5,d=1.6)
a_,b_=S('wake'),Z('note');put(fx,fade(norm(nz(b_-a_,[300,1800])),.3,.6),a_,.15)
for i in range(22):
    d=.12;x=q(d);f0=rg.uniform(2600,4200);y=np.sin(2*np.pi*(f0*x+rg.uniform(-3500,3500)*x*x))*np.sin(np.pi*x/d)**2;p=rg.uniform(.2,.8);t=a_+rg.uniform(.2,b_-a_-1);[put(fx,(y[:,None]*np.array([[p,1-p]])),t+j*.16,.03) for j in range(3)]
hit('roar',S('dragon')+.35,.7,fo=.6)
for j in range(4):whoosh(S('dragon')+.3+j*.42,.34,.24,(120,900))
for j in range(7):whoosh(S('note')+.08+j*.17,.13,.055,(1800,6000))
# flash-forward
hit('hit',S('twalk'),.9);hit('riser',S('twalk')-.9,.45,o=1.,d=.95)
for j in range(6):step(S('twalk')+.1+j*.5,'stone',.4)
for j in range(4):step(S('tfoe')+.1+j*.55,'giant',.7)
for j in range(9):step(S('tfoe')+.2+j*.21,'stone',.22)
hit('roar',S('tfoe')+.9,.55,d=1.4,fo=.4)
def cut(t,g=1.):whoosh(t-.13,.24,.55*g,(600,6000));hit('blade',t,.85*g,d=.7);crash(t+.01,.5,.4*g);hit('hit',t,.65*g)
for t in(.70,1.10):cut(S('tclash')+t,.8);coin(S('tclash')+t,5,.04)
cut(S('tclash')+1.68,1.25);coin(S('tclash')+1.7,10,.05);cut(S('tiris')+.42,.8);cut(S('tiris')+1.2,1.1);coin(S('tiris')+1.2,8,.05)
whoosh(S('tgolem')+.2,.7,.5,(90,700));whoosh(S('tgolem')+.95,.5,.4);cut(S('tgolem')+1.60,1.3);crash(S('tgolem')+1.62,1.1,.8,(60,900));step(S('tgolem')+2.1,'giant',.8)
for j in range(4):step(S('talden')+.2+j*.68,'metal',.7)
hit('heart',S('talden'),.7,d=2.5);hit('riser',S('tform')-.4,.5,o=1.,d=1.2);hit('hit',S('tform')+.8,1.1);hit('fire',S('tform')+.8,.6,d=1.8);ui(S('tform')+.85,.05);hit('hit',S('tend')+.55,1.);hit('glitch',S('tend')+.5,.4,d=.7);ui(S('tend')+1.2,.05)
def cue(f,a,b,g,o,fi,fo):m=flt(rd(f)[int(o*SR):][:int((b-a)*SR)],'high',60);put(mus,fade(norm(m),fi,fo),a,g)
D=B+'script/mus/dark.audio';H=B+'script/mus/home.audio'
cue(D,0,Z('ride2')+.2,.62,24,.05,.4);cue(H,S('shopw'),Z('kan2')-.1,.52,30,.4,.5);cue(D,S('kan3')-.1,Z('label')+.1,.50,8,.4,.1);cue(D,S('open')+.6,Z('fall'),.85,30,.05,.05);cue(H,S('mom3')+.1,Z('mom3')+.2,.34,20,.5,.5);cue(H,S('void3'),Z('dragon')-3.0,.42,52,.8,.6);cue(D,S('dragon')-.05,S('dragon')+1.6,.6,34,.05,.3);cue(H,S('note')-.2,Z('note'),.40,40,.3,.5);cue(D,S('twalk')-.05,TOTAL,1.0,30,.04,.9)
bedv=lambda:mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
y=np.tanh((vo*1.5+bedv())*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000','mix11a.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);print('voice',round(r(vo[s]*1.5),1),'bed',round(r(bedv()[s]),1));G=0
for n in range(4):
    m=subprocess.run(['ffmpeg','-i','mix11.wav' if n else 'mix11a.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',m)[-1]);print('LUFS',I)
    if n==3:break
    G+=-14.-I;subprocess.run(['ffmpeg','-y','-v','error','-i','mix11a.wav','-af',f'volume={G}dB,alimiter=limit=.64:level=0:attack=3:release=60','-ar','48000','mix11.wav'],check=True)
