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
SPACE={'hook':(.25,.05),'ride':(.2,.03),'mom1':(.25,.05),'mom2':(.25,.05),'eat':(.3,.05),'sad':(.3,.05),'jump':(.3,.05),'kan1':(.3,.03),'kan2':(.3,.03),'void1':(2.6,.42),'void3':(2.2,.26),'fall':(1.2,.12),'wake':(.2,.02),'who':(.4,.03),'ring0':(.9,.08),'eye2':(1.6,.20)}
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
hit('vib',S('hook'),.75,d=1.0);hit('vib',S('hook')+2.3,.6,d=1.1);hit('hit',S('ride')+.08,.6);hit('ding',S('ride2')+.1,.3);hit('ding',S('shopw')+.1,.35);hit('hit',S('tower')+.12,.5)
hit('bike',S('ride'),.62,d=DUR['ride']+DUR['ride2']-.2,fo=.6);hit('ding',S('kan1')+.05,.35);hit('ding',S('jump')+.9,.6);hit('hit',S('kan2')+1.3,.45);hit('ding',S('sad')+2.75,.35);hit('box',S('kan2')+.75,.35)
hit('thunder',S('tower')+.5,.95);hit('door',S('door')+.1,.55);hit('thunder',S('behind')+.75,1.0);hit('box',S('open')+.05,.65);hit('riser',S('open')+.2,.4,d=2.2)
hit('heart',S('label')+.3,.8,d=2.9);hit('heart',S('behind')+.2,.9,d=2.2);hit('hit',S('behind')+.8,.9);hit('hit',S('kil1')+.02,.6);hit('thunder',S('kil1')+1.75,.7);hit('thunder',S('hook')+1.7,.6);hit('hit',S('hook')+1.75,.7);hit('heart',S('ring0'),1.0,d=2.6);hit('riser',S('ring0')+.2,.4,d=2.2);hit('hit',S('ring0')+.02,.5)
hit('blade',S('kil2')+.5,.55);hit('riser',Z('kil2')-1.35,.7,o=.6);hit('hit',S('push')+.26,1.15);hit('fire',S('push')+.24,.7,d=1.4);hit('riser',S('push')-.5,.4,o=1.2,d=.8);hit('fall',S('push')+.5,.45,d=1.3);hit('vib',S('fall')+.1,.4,d=1.0)
hit('fall',Z('fall')-.35,.8);hit('ding',S('void1')+.35,.5);hit('ding',S('void1')+1.55,.4);hit('ding',S('void1')+4.45,.4);hit('glitch',S('void1')+4.45,.75,d=1.1);hit('riser',Z('void3')-1.6,.6,o=.4)
hit('roar',S('dragon')+.45,.72,fo=.9);hit('riser',S('dragon')+1.0,.45,o=.6,d=1.5);hit('fall',S('dragon')+2.05,.6,d=1.0);hit('hit',S('dragon')+2.45,.55);hit('hit',S('dragon')+.1,.6);hit('ding',S('who')+1.7,.6);hit('hit',S('who')+1.7,.5);hit('ding',S('bo1')+.12,.5);hit('hit',S('bo1')+.14,.6)
# birds and air for the daylight world: soft chirps
q=lambda d:np.arange(int(d*SR))/SR
air=flt(rg.standard_normal((int((S('eye2')+1.2-S('wake'))*SR),2)),'band',[300,1800]);put(fx,fade(norm(air),.3,.7),S('wake'),.16)
for i in range(9):
    d=.12;x=q(d);f0=rg.uniform(2600,4200);y=np.sin(2*np.pi*(f0*x+rg.uniform(-3500,3500)*x*x))*np.sin(np.pi*x/d)**2;p=rg.uniform(.2,.8);[put(fx,(y[:,None]*np.array([[p,1-p]])),S('wake')+rg.uniform(.1,3)+j*.16,.035) for j in range(3)]
# the town: a crowd made of our own recorded voices turned backwards and mixed, plus built laughter, claps and stone
def walla(L,seed,lp=2400):
    r=np.random.default_rng(seed);o=np.zeros((int(L*SR),2))
    for j in range(int(L*5)):
        v=rd(B+f'v9/vf/{r.integers(1,21)}.wav')[::-1,0];f=r.uniform(.8,1.3);v=np.interp(np.arange(0,len(v)-1,f),np.arange(len(v)),v);v=v/(np.sqrt((v**2).mean())+1e-9);t=r.uniform(-1,L);i=int(max(0,t)*SR);v=v[:len(o)-i];w=np.minimum(1,np.minimum(np.arange(len(v)),np.arange(len(v))[::-1])/4000);p=r.uniform(.15,.85);o[i:i+len(v)]+=(v*w)[:,None]*np.array([[p,1-p]])
    return norm(flt(flt(o,'low',lp),'high',220))
def ha(f0,n,rate,r,pitch=1.):
    out=np.zeros(int((n/rate+.4)*SR));ph=0
    for j in range(n):
        d=.62/rate;x=q(d);f=f0*(1+.22*np.exp(-x*9)-.035*j)*(1+.012*np.sin(2*np.pi*5*x+j));p=np.cumsum(f)/SR;g=2*(p%1)-1;g=np.where((p%1)<.55,g,-.2)+r.standard_normal(len(x))*.16;y=sum(sosfilt(butter(1,[c*pitch*.93,c*pitch*1.07],'band',fs=SR,output='sos'),g)*a for c,a in((780,1),(1250,.75),(2700,.35),(3500,.2)));e=np.minimum(1,x/.018)*np.exp(-x*7/d*.45);br=r.standard_normal(len(x))*np.exp(-x*60)*.10
        i=int((j/rate+r.uniform(-.012,.012)+.02)*SR);m=(y*e+br)*(1-.06*j);out[i:i+len(m)]+=m[:len(out)-i]
    return out
def laughs(L,seed,n=11):
    r=np.random.default_rng(seed);o=np.zeros((int((L+1.2)*SR),2))
    for j in range(n):
        t=r.uniform(0,.35);f=r.choice([118,135,150,205,235,270,330])*r.uniform(.93,1.07)
        while t<L-.4:
            k=int(r.integers(4,9));v=ha(f*r.uniform(.95,1.1),k,r.uniform(4.6,6.2),r,.92 if f<170 else 1.1 if f<290 else 1.28);v/=np.abs(v).max()+1e-9;i=int(t*SR);v=v[:len(o)-i];p=r.uniform(.15,.85);o[i:i+len(v)]+=(v*r.uniform(.5,1))[:,None]*np.array([[p,1-p]]);t+=k/5.4+r.uniform(.05,.4)
    ir=flt(r.standard_normal((int(.5*SR),2))*np.exp(-q(.5)*11)[:,None],'low',4000);w=np.stack([fftconvolve(o[:,c],ir[:,c])[:len(o)] for c in(0,1)],1);return norm(norm(o)+norm(w)*.28)
def claps(L,seed,n=9):
    r=np.random.default_rng(seed);o=np.zeros((int(L*SR),2))
    for j in range(n):
        for t in np.arange(r.uniform(0,.2),L-.1,1/r.uniform(4.2,5.6)):x=q(.05);y=flt(r.standard_normal(len(x)),'band',[900,3800])*np.exp(-x*r.uniform(80,130));i=int((t+r.uniform(0,.02))*SR);p=r.uniform(.2,.8);y=y[:len(o)-i];o[i:i+len(y)]+=y[:,None]*np.array([[p,1-p]])
    return norm(o)
def thump(t,g,f=95,noise=.5):x=q(.16);y=np.sin(2*np.pi*f*x)*np.exp(-x*34)+noise*flt(rg.standard_normal(len(x)),'band',[300,2600])*np.exp(-x*60);put(fx,norm(y[:,None]*np.ones((1,2))),t,g)
def sweep(t,a,b,d,g):x=q(d);f=a*(b/a)**(x/d);y=np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(4*np.pi*np.cumsum(f)/SR);put(fx,fade(norm(y[:,None]*np.ones((1,2))),.01,.12),t,g)
def chime(t,F,g,d=1.3):
    x=q(d);y=sum(np.sin(2*np.pi*f*(x-.07*i))*np.exp(-np.maximum(0,x-.07*i)*4)*(x>.07*i) for i,f in enumerate(F));put(fx,fade(norm(y[:,None]*np.ones((1,2))),.004,.3),t,g)
put(fx,fade(walla(S('dark')-S('gate')+.4,3),.5,.05),S('gate')-.2,.34);put(fx,fade(walla(S('bo2')-S('bread')+.9,4),.6,.5),S('bread')-.3,.20);put(fx,fade(walla(DUR['alls']+.4,5),.5,.6),S('alls')-.1,.36)
for i in('gate','nums'):[thump(S(i)+.12+j*.27,.20,110+20*(j%2),.8) for j in range(9)]
hit('hit',S('gate')+.25,.45);[put(fx,(np.sin(2*np.pi*(f0*q(.12)+a*q(.12)**2))*np.sin(np.pi*q(.12)/.12)**2)[:,None]*np.ones((1,2)),S(i)+t0+j*.16,.03) for i,t0,f0,a in(('gate',1.2,3100,2000),('own',.2,3600,-2500),('bread',.5,2900,2600),('bread',2.1,3700,-1800),) for j in range(3)]
hit('glitch',S('own')+.75,.6,d=.6);sweep(S('own')+1.25,330,240,.5,.18)
hit('riser',S('rich')-.55,.4,o=1.2,d=.95);hit('hit',S('rich')+.38,.8);chime(S('rich')+.7,(784,988,1175,1568),.42);put(fx,fade(claps(2.2,7),.15,.4),S('rich')+.95,.42);put(fx,fade(walla(2.1,8,5000),.15,.4),S('rich')+.9,.75)
hit('hit',S('boy')+.22,.5);chime(S('boy')+.42,(988,1175,1568,1976),.40);put(fx,fade(claps(1.7,9),.1,.3),S('boy')+.5,.40);[thump(S('boy')+.95+j*.604,.3,130) for j in(1,2)]
hit('heart',S('step')+.1,.95,d=2.7);[thump(S('step')+.25+j*.42,.34,90) for j in range(5)]
hit('riser',S('touch')+.05,.6,o=.3,d=2.7,fo=.05);hit('hit',S('touch')+.68,.6);hit('thunder',S('touch')+.9,.8,d=2.1,fo=.05);hit('fire',S('touch')+1.0,.7,d=2.0,fo=.05);sweep(S('touch')+.9,90,520,2.1,.32)
sweep(S('dark')+.20,520,38,.85,.75);hit('fall',S('dark')+.25,.6,d=.9);hit('hit',S('dark')+.24,1.0);hit('glitch',S('dark')+1.30,.55,d=.5);hit('hit',S('dark')+1.42,.55)
La=laughs(3.2,12);La=flt(flt(La,'low',6500),'high',160);La=norm(np.tanh(norm(La)*4)/4);put(fx,fade(La,.02,.12)[:int(3.12*SR)],S('haha')-.05,1.0);put(fx,fade(claps(2.6,13,4),.3,.3),S('haha')+.3,.12)
put(fx,fade(flt(laughs(DUR['shame']+.55,14),'low',520),.15,.06),S('shame')-.05,.80);hit('heart',S('shame')+.8,.8,d=2.0)
hit('blade',S('shield')+.02,.35);thump(S('shield')+.42,1.0,70,.9);hit('hit',S('shield')+.40,.85);thump(S('shield')+1.05,.5,80)
x=q(.34);put(fx,fade(norm(flt(rg.standard_normal((len(x),2)),'band',[700,5200])*(.3+rg.random(len(x))[:,None]*(np.sin(2*np.pi*38*x)>0)[:,None])),.02,.1),S('bread')+.52,.40);chime(S('bread')+1.68,(659,784,988),.22)
hit('glitch',S('bo1')+1.5,.35,d=.9);hit('glitch',S('bo2')+.35,.55,d=.4);hit('hit',S('bo2')+.62,.8);chime(S('bo2')+1.05,(1568,1319,1047,784,659,523),.50,1.9);hit('riser',S('bo2')+.6,.4,o=.8,d=1.5);hit('fall',S('bo2')+2.15,.4,d=.8)
for t0,g_ in((.02,.8),(.26,.45),(.50,.25)):thump(S('hat')+t0,g_,120,1.4)
[thump(S('hat')+.12+j*.2,.36,95) for j in range(5)];thump(S('hat')+1.2,.6,75);hit('ding',S('hat')+1.15,.3);hit('heart',S('alls')+.4,.6,d=2.0)
for j in range(13):x=q(.06);t0=.74+j*.085+rg.uniform(0,.03);y=flt(rg.standard_normal((len(x),2)),'band',[1500,9000])*np.exp(-x*rg.uniform(90,160))[:,None];put(fx,norm(y),S('crack')+t0,.5*rg.uniform(.5,1))
hit('box',S('crack')+.72,.6);hit('riser',S('crack')+.5,.45,o=.9,d=1.5);hit('hit',S('crack')+1.78,.95);hit('heart',S('crack')+1.2,.8,d=1.3);hit('heart',S('why')+1.6,.8,d=2.1);hit('glitch',S('why')+1.75,.3,d=.5)
bed('void',S('touch')+.6,S('dark')+.28,.7,fi=.4,fo=.05);bed('void',S('crack')+.2,Z('crack'),.45,fi=.4,fo=.1)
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
cue(D,0,Z('ride2')+.2,.62,24,.02,.4);cue(H,S('mom1')-.3,S('kan2')+1.2,.55,30,.3,.5);cue(D,S('kan2')+1.1,Z('open')+.1,.50,8,.5,.1);cue(D,S('behind')+.6,Z('fall')+.1,.85,30,.05,.3);cue(H,S('void3'),S('dragon')+.2,.42,46,.8,.6);cue(D,S('dragon')-.05,Z('dragon')+.1,.75,34,.05,.4);cue(H,S('gate')-.1,S('step')+.5,.62,30,.25,.9);cue(D,S('step')+.2,S('dark')+.24,.70,30,.6,.03);cue(D,S('shame'),S('shield')+.1,.38,8,.5,.3);cue(H,S('shield')+.45,S('bo2')+.6,.60,44,.15,.3);cue(D,S('bo2')+.6,S('why')+.2,.62,8,.4,.6);cue(H,S('why')-.1,S('why')+1.7,.45,54.5,.4,.4);cue(D,S('why')+1.5,S('eye2')+1.05,.62,18,.5,.05);cue(D,S('eye2')+1.0,Z('eye2'),.95,30,.03,.9)
bed('void',S('eye2')+.8,Z('eye2'),.5,fi=.5,fo=.7);hit('riser',S('eye2')+.05,.6,o=.6,d=1.1);hit('hit',S('eye2')+1.05,1.15);hit('thunder',S('eye2')+1.05,.6);hit('heart',S('eye2')+1.2,.9,d=2.4,fo=.6);hit('blade',S('eye2')+1.75,.4);hit('ding',S('eye2')+2.5,.35)
# no voices in the town: music and effects carry it, so they come forward (gently in and out)
tl=np.arange(N)/SR;pts=[(S('gate')-.3,1),(S('gate')+.2,2.0),(S('own'),2.8),(S('rich')+.2,1.6),(S('step'),1.7),(S('touch'),1.25),(S('dark'),1.1),(S('haha'),1.7),(S('shame')+.1,3.4),(S('shield')+.35,1.45),(S('bread'),2.7),(S('bo1'),3.6),(S('bo2')+.5,1.5),(S('hat'),3.0),(S('alls'),3.0),(S('why')+.1,2.4),(S('crack')-.05,2.0),(S('crack')+.4,.85),(S('eye2')-.05,.95),(S('eye2')+.1,1.6),(S('eye2')+.7,1)]
i0,i1=int(S('step')*SR),int(S('eye2')*SR)
for b_ in(mus,fx):  # thin the lowest octave in the town so the mix is not boomy on a phone
    x=b_[i0:i1];lo=flt(x,'low',150);w_=np.minimum(1,np.minimum(np.arange(i1-i0),np.arange(i1-i0)[::-1])/2400)[:,None];b_[i0:i1]=x-lo*.55*w_
gn=np.interp(tl,*zip(*pts))[:,None];mus*=gn;fx*=gn
y=vo*1.5+mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
y=np.tanh(y*1.9)/1.0
if LIM:y=fade(y[:int(LIM*SR)],.005,.35)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000','mix.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);print('voice',round(r(vo[s]*1.5),1),'bed under voice',round(r((mus*(1-.6*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8)[s]),1))
