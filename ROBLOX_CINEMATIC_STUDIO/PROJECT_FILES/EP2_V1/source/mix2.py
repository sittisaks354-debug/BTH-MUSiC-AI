"""EP.2 sound: our 23 recordings, the same owned effects as EP.1, two music beds, and built crowd / bells / steps."""
import subprocess,numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from edl2 import *
SR=48000;N=int(TOTAL*SR);rg=np.random.default_rng(6);B='/tmp/claude-0/s/924393148190/scratchpad/'
src=open(B+'v17/mix.py').read()
# reuse EP.1's sound helpers word for word
i=src.index('def flt(');j=src.index('S=lambda i:ST[i]');exec(src[i:j])
S=lambda i:ST[i];Z=lambda i:ST[i]+DUR[i]
VG={1:1.15,3:.95,9:1.0,18:.9,16:.85,23:1.1}
DEPOT=('dep0','bowls','wrong','tear','hatcu','fear','place');HALL=('gui0','desk','say1','hush','pamcu','drag','fingers','nine','board','clock','card')
sp=lambda s:(.45,.05) if s in DEPOT else (1.3,.13) if s in HALL else (.8,.07)
def vox(k):v=rd(B+f'ep02/vf/{k}.wav')[:,:1];v=flt(v,'high',85);return v+.28*flt(v,'band',[2500,6500])
def pit(v,f):return np.interp(np.arange(0,len(v)-1,f),np.arange(len(v)),v[:,0])[:,None]
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6
        if k==16:   # three children on one tune: small shifts in pitch and time
            a=[pit(v,f) for f in(1.0,1.07,.955)];L=max(len(x) for x in a)+3000;o=np.zeros((L,2))
            for x,d,p in zip(a,(0,900,1900),(.5,.25,.78)):
                y=x[:,0];t_=np.linspace(0,1,len(v))*(len(y)-1);y=np.interp(t_,np.arange(len(y)),y);o[d:d+len(y)]+=y[:,None]*np.array([[p,1-p]])
            v=o
        if k==18:   # a crowd: many voices, not together
            o=np.zeros((len(v)+30000,2));r_=np.random.default_rng(3)
            for _ in range(16):x=pit(v,r_.uniform(.82,1.5));d=int(r_.uniform(0,9000));p=r_.uniform(.1,.9);o[d:d+len(x)]+=x*np.array([[p,1-p]])*r_.uniform(.4,1)
            v=o
        v=norm(v,.105)*VG.get(k,1);v=v if v.shape[1]==2 else v*np.ones((1,2));t=ST[e[0]]+t0;i=int(t*SR);d,w=sp(e[0]);L=min(len(v),N-i);vo[i:i+L]+=v[:L];duck[max(0,i-7000):i+L+7000]=1
        q=np.arange(int(d*SR))/SR;ir=rg.standard_normal((len(q),2))*np.exp(-q*6/d)[:,None];ir=flt(ir,'band',[250,5000]);wt=np.stack([fftconvolve(v[:,c],ir[:,c]) for c in(0,1)],1);put(vo,norm(wt,.105)*w*1.6,t+.012)
k_=int(.22*SR);c=np.cumsum(np.pad(duck,(k_,0)));duck=(c[k_:]-c[:-k_])/k_
q=lambda d:np.arange(int(d*SR))/SR
exec(src[src.index('def walla('):src.index("put(fx,fade(walla(S('dark')")].replace("v9/vf/{r.integers(1,21)}","ep02/vf/{r.choice([2,4,5,7,8,11,13,14,15,17,20,21])}"))
st=lambda x:x[:,None]*np.ones((1,2))
def bell(t,f,g,d=2.2):x=q(d);y=sum(np.sin(2*np.pi*f*r*x)*a*np.exp(-x*k) for r,a,k in((1,1,2.2),(2.76,.55,4),(5.4,.3,7),(8.9,.14,11)));put(fx,fade(norm(st(y)),.002,.3),t,g)
def horn(t,F,d,g):
    x=q(d);y=0
    for f in F:v=1+.004*np.sin(2*np.pi*5.2*x)*np.minimum(1,x/.4);p=np.cumsum(f*v)/SR*2*np.pi;y=y+sum(np.sin(p*n+.3*n)/n**1.15*np.minimum(1,x*(14/n**.6)) for n in range(1,11))
    put(fx,fade(norm(st(flt(y,'low',3400))),.04,.22),t,g)
def noise(t,d,lo,hi,dec,g):x=q(d);put(fx,norm(flt(rg.standard_normal((len(x),2)),'band',[lo,hi])*np.exp(-x*dec)[:,None]),t,g)
def stamp(t,g):thump(t,g,72,1.0);noise(t,.12,500,4200,55,g*.7)
def glass(t,g):
    for j in range(9):f=rg.uniform(1900,6800);x=q(.5);put(fx,norm(st(np.sin(2*np.pi*f*x)*np.exp(-x*rg.uniform(9,26)))),t+rg.uniform(0,.10)+(j>5)*.16,g*rg.uniform(.15,.5))
    noise(t,.2,1500,9000,30,g)
def cueM(f,a,b,g,o,fi,fo):
    m=rd(f)[int(o*SR):][:int((b-a)*SR)];put(mus,fade(norm(flt(m,'high',60)),fi,fo),a,g)
D=B+'script/mus/dark.audio';H=B+'script/mus/home.audio'
# 1. the square: it stands behind him
cueM(D,0,Z('slip2')+.2,.80,30,.02,.6);bed('void',0,Z('vanish')-.4,.55,fi=.05,fo=.5);hit('hit',.10,1.0);hit('riser',S('turn')+.1,.35,o=1.0,d=1.4);hit('heart',S('turn')+.4,.9,d=2.3);hit('hit',S('slip1')+.05,.6);hit('heart',S('slip1')+2.45,.8,d=1.1);noise(S('slip1')+2.42,.22,900,6500,16,.45)
hit('glitch',S('vanish')+.25,.55,d=1.2);sweep(S('vanish')+.3,480,60,1.3,.45);hit('fall',S('vanish')+1.3,.5,d=.8);hit('hit',S('vanish')+1.62,.5);noise(S('slip2')+.12,.30,900,7000,12,.40);hit('hit',S('slip2')+.35,.55);hit('heart',S('slip2')+.9,.8,d=2.0)
# 2. the depot: warm, then one bowl
cueM(H,S('dep0')-.15,S('tear')+.4,.62,30,.35,.8);cueM(H,S('hatcu')-.5,Z('place')+.1,.66,46,.8,.5);put(fx,fade(walla(S('tear')-S('dep0')+.3,4),.4,.8),S('dep0')-.1,.22)
for t0,g in((.35,.5),(1.35,.4),(2.3,.45)):put(fx,norm(st(np.sin(2*np.pi*1850*q(.25))*np.exp(-q(.25)*22)+.6*np.sin(2*np.pi*3100*q(.25))*np.exp(-q(.25)*30))),S('dep0')+t0,.12*g*2)
for j in range(5):thump(S('dep0')+.3+j*.46,.16,120,1.2)
hit('box',S('bowls')+.92,.40);hit('ding',S('bowls')+2.02,.35);hit('ding',S('tear')+1.3,.45);hit('ding',S('tear')+1.85,.40);hit('heart',S('tear')+2.0,.6,d=1.9);hit('glitch',S('fear')+4.70,.6,d=.45);hit('hit',S('fear')+4.72,.55);thump(S('place')+1.0,.5,80,.8);hit('ding',S('place')+1.7,.25)
# 3. the hall: morning, stamps, and the silence
bell(S('gui0')+.05,392,.45);bell(S('gui0')+.75,523,.40);cueM(H,S('gui0')-.1,S('hush')+.62,.60,12,.3,.03);put(fx,fade(walla(S('hush')+.62-S('gui0'),3,3200),.3,.03),S('gui0'),.40)
for t0 in(.32,1.02,1.72):stamp(S('desk')+t0,.80)
hit('ding',S('say1')+.95,.35);hit('riser',S('say1')+1.3,.4,o=1.0,d=1.3);glass(S('hush')+.72+.62,.9);thump(S('hush')+1.34,.8,90,1.2);sweep(S('hush')+.5,420,50,.55,.35);hit('heart',S('hush')+1.7,.95,d=1.5)
x=q(1.5);put(fx,fade(st(np.sin(2*np.pi*3900*x))*.006,.3,.5),S('hush')+1.5)
put(fx,fade(walla(S('clock')-S('pamcu')-.2,9,1800),.6,.6),S('pamcu')+.3,.17);cueM(H,S('pamcu')+.1,S('board')+.4,.50,20,.3,.6)
for j in range(6):thump(S('drag')+.03+j*.085,.32,115,1.3)
noise(S('drag')+.02,.35,300,3000,8,.35);hit('ding',S('fingers')+2.2,.3);hit('ding',S('nine')+.3,.5);chime(S('nine')+.32,(1047,1319,1568),.25,.9)
for j in range(5):thump(S('board')+.2+j*.36,.22,170,1.6)
cueM(D,S('board')+.1,Z('clock')+.05,.72,8,.4,.05)
for j in range(5):thump(S('clock')+.12+j*.26,.30,900,2.0)
hit('riser',S('clock')+.05,.5,o=.9,d=1.25);hit('glitch',S('clock')+1.28,.7,d=.7);hit('hit',S('clock')+1.30,1.0);bell(S('clock')+1.32,196,.55,1.4)
stamp(S('card')+.47,1.1);chime(S('card')+.75,(784,988,1175),.32);put(fx,fade(walla(DUR['card'],5),.2,.4),S('card'),.20);cueM(H,S('card')+.35,S('st0')+.5,.55,30,.15,.7)
bed('void',S('tear')+.1,S('hatcu')+.3,.34,fi=.4,fo=.6);bed('void',S('hush')+1.35,S('pamcu')+.4,.34,fi=.2,fo=.5)   # soft room under the two silences
# 4. the counting song: a small clap on the beat, then the purple line
for j in range(12):noise(S('st0')+.25+j*.5,.06,900,3800,70,.22)
for t0 in(.87,1.13,1.47,1.73,2.10,2.35):thump(S('gap')+t0,.34,115,1.2)
bed('void',S('gap')+1.0,Z('look')+.1,.42,fi=1.0,fo=.3);cueM(D,S('look')-.1,S('horn')+.1,.55,18,.5,.2);hit('glitch',S('look')+.7,.4,d=.6);hit('heart',S('look')+1.25,.7,d=1.8)
# 5. the hero
horn(S('horn')+.03,(196,294,392),.62,.62);horn(S('horn')+.70,(262,392,523),1.35,.66);horn(S('hero')+.2,(294,440,587),1.1,.42)
put(fx,fade(walla(S('see')+1.0-S('horn'),7,5000),.3,.15),S('horn')+.2,.55);put(fx,fade(claps(S('see')+.9-S('hero'),13,10),.2,.15),S('hero')+.1,.38);cueM(H,S('horn')+.2,S('see')+1.05,.72,54,.2,.05)
for j in range(6):thump(S('horn')+.55+j*.13,.3,75,1.1)
for j in range(5):thump(S('hero')+.2+j*.62,.42,85,.7)
hit('hit',S('see')+1.0,.9);sweep(S('see')+1.0,360,60,.7,.35);hit('heart',S('see')+1.2,.8,d=1.3)
for t0,g in((.0,.45),(.38,.8),(.76,.75),(1.14,.65),(1.42,.4)):bell(S('cupfall')+t0,1480,g*.55,.5);thump(S('cupfall')+t0,g*.45,160,1.0)
cueM(D,S('cupfall')-.1,S('offer')+.1,.55,8,.4,.6);bed('void',S('cupfall')+1.2,S('name')+.35,.60,fi=.4,fo=.4);hit('heart',S('cupback')+.05,.45,d=1.2);hit('heart',S('cupback')+1.2,.7,d=2.2);hit('ding',S('stare')+.5,.35);hit('riser',S('stare')+.4,.4,o=.6,d=2.0)
cueM(H,S('offer'),S('dejavu')+.05,.52,30,.3,.05);hit('hit',S('dejavu')+.05,.85);hit('glitch',S('dejavu')+.3,.45,d=.7);bed('void',S('dejavu'),Z('dejavu'),.6,fi=.1,fo=.2);hit('heart',S('dejavu')+.35,.95,d=2.2)
cueM(H,S('take')+.05,S('sleeve')+.9,.75,54,.05,.9);put(fx,fade(walla(Z('sleeve')+1.4-S('take')-.9,8,5000),.10,1.0),S('take')+.9,.70);put(fx,fade(claps(3.2,11,12),.1,1.2),S('take')+.95,.42);chime(S('take')+.95,(784,988,1175,1568),.35)
cueM(D,S('sleeve')+.8,Z('found'),.80,30,.8,.9);hit('heart',S('sleeve')+1.2,.55,d=1.7);hit('hit',S('found')+1.5,.55);hit('riser',S('found')+2.4,.55,o=.7,d=1.2);bed('void',S('found')+2.4,Z('found'),.65,fi=.8,fo=.8);hit('hit',S('found')+3.58,1.15);hit('thunder',S('found')+3.58,.6);hit('heart',S('found')+3.7,.8,d=2.0,fo=.6);hit('ding',S('found')+4.35,.35)
# light air so no place is dead silent
air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
tl=np.arange(N)/SR;pts=[(0,1),(S('dep0')-.2,1),(S('dep0')+.2,1.5),(S('tear')+.3,1.5),(S('hatcu')-.3,2.4),(S('fear')-.1,2.4),(S('fear')+.2,1.5),(S('fear')+5.2,1.5),(S('place')+.2,2.6),(Z('place')-.2,2.4),(S('gui0')+.1,1.5),(S('hush')+.6,1.3),(S('hush')+1.3,1.3),(S('hush')+1.7,2.2),(S('pamcu'),1.5),(S('board')+.2,2.2),(S('clock'),1.6),(S('card')-.1,1.4),(S('card')+.3,1.7),(S('st0')+.2,1.4),(S('look')+.2,1.6),(S('horn')-.1,1.4),(S('horn')+.2,1.15),(S('see')+1.0,1.2),(S('cupfall'),2.0),(S('cupback'),1.7),(S('stare'),2.2),(S('offer')+.2,1.5),(S('dejavu')+.1,1.6),(S('take')+.3,1.4),(S('take')+1.0,1.1),(S('sleeve')+1.0,1.7),(S('found')+.5,1.9),(S('found')+3.4,1.5),(S('found')+3.7,1.1),(TOTAL,1.2)]
gn=np.interp(tl,*zip(*pts))[:,None];mus*=gn;fx*=gn
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.45*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep02/mix.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r((mus*(1-.62*duck)[:,None]*.75+fx*(1-.45*duck)[:,None]*.8)[s]),1))
yy=np.abs(y).max(1);w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest half seconds',sorted((v,i/2) for i,v in enumerate(lev))[:8])
