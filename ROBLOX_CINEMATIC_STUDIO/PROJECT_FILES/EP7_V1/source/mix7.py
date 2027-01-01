"""EP.7 sound: existing recordings + free voices, the same owned effects and music as EP.1/EP.2, and built taps, hammers, ice and hay."""
import subprocess,numpy as np,sys,os
from scipy.signal import butter,sosfilt,fftconvolve
from edl07 import *
B='/tmp/claude-0/s/924393148190/scratchpad/';src4=open(B+'ep02/mix4.py').read()
VG_={119:1.1,120:1.25,121:1.05,122:1.0,123:1.05,124:1.2,125:1.05,126:1.05,127:1.1,128:1.15,129:1.2,130:1.05,131:.95,132:1.2,133:.95,134:1.15,135:1.0,136:1.0,137:1.05,138:1.0,139:1.05,140:1.1}
a=src4[src4.index('SR=48000'):src4.index('# 1. the square')]
cA=a.index('for e in E:');cB=a.index('k_=int(.22*SR)');HEAD=a
exec(HEAD[:cA].replace("i=src.index","i_=src.index").replace('src[i:j]','src[i_:j]').replace('ep02/vf/{k}','ep07/vf/{k}'))
VG=VG_;STONE='wrist warn arms open sign less'.split()
def rev(v,d,w,lo=250,hi=5000):
    x=np.arange(int(d*SR))/SR;ir=flt(rg.standard_normal((len(x),2))*np.exp(-x*6/d)[:,None],'band',[lo,hi]);v=np.concatenate([v,np.zeros((len(x),v.shape[1]))]);return norm(np.stack([fftconvolve(v[:,c%v.shape[1]],ir[:,c])[:len(v)] for c in(0,1)],1),.105)*w
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;d,w=(2.0,.17) if e[0] in STONE else (1.3,.10)
        if k in(121,123,125,126,130,134,139,140):   # the voice inside the phone: a little thinner, a little sparkle
            v=.80*flt(v,'band',[260,7000])+.30*v;d,w=.7,.10
        v=norm(v,.105)*VG.get(k,1)*np.ones((1,2));t=ST[e[0]]+t0;i=int(t*SR);L=min(len(v),N-i);vo[i:i+L]+=v[:L];duck[max(0,i-7000):i+L+7000]=1;put(vo,rev(v[:,:1],d,w*1.6),t+.012)
exec(HEAD[cB:])
def ice(t,d,g):   # frost running over stone: thin glass partials, denser and denser
    r=np.random.default_rng(11)
    for u in np.sort(r.uniform(0,1,34))**.8:f=r.uniform(2600,8200);x=q(.12);put(fx,norm(st(np.sin(2*np.pi*f*x)*np.exp(-x*60))),t+u*d,g*r.uniform(.10,.35))
    noise(t,d,3200,11000,2.0/d,g*.5);sweep(t,300,1500,d,g*.18)
def hay_(t,g):thump(t,g*.8,62,1.3);noise(t,.42,900,7000,11,g*.8);noise(t+.10,.7,2500,9000,5,g*.35)
def tap(t,g):thump(t,g,150,.8);noise(t,.05,600,3000,80,g*.4)
def ting(t,g,f=2350):x=q(1.6);put(fx,norm(st(sum(np.sin(2*np.pi*f*r_*x)*a_*np.exp(-x*k_) for r_,a_,k_ in((1,1,3.0),(2.42,.5,5),(4.1,.25,8))))),t,g)
def drip(t,g):x=q(.16);put(fx,norm(st(np.sin(np.cumsum(520+1500*(x/.16)**1.6)/SR*2*np.pi)*np.exp(-x*26))),t,g)
def chain(t,d,g):whoosh(t,d,g,90,900);thump(t+d*.15,g*.6,70,.8)
def puff(t,g):x=q(.45);put(fx,norm(flt(rg.standard_normal((len(x),2)),'band',[300,2400])*(np.minimum(1,x/.05)*np.exp(-x*9))[:,None]),t,g)
def cricket(a,b,g):
    x=q(b-a);y=np.zeros(len(x))
    for f,r_,p in((4300,1.9,0),(4650,1.55,.4)):gate=(np.sin(2*np.pi*(r_*x+p))>.55)*(.5+.5*np.sin(2*np.pi*27*x));y+=np.sin(2*np.pi*f*x)*gate
    put(fx,fade(st(y),.6,.6)*.02,a,g)
S=lambda i:ST[i];Z=lambda i:ST[i]+DUR[i]


def creak(t,d,g):x=q(d);f=170+60*x/d+25*np.sin(2*np.pi*3.1*x);y=np.sign(np.sin(np.cumsum(f)/SR*2*np.pi))*(rg.random(len(x))>.35);put(fx,fade(norm(st(flt(y[:,None],'band',[350,2600])[:,0])),.05,.1),t,g)
def crack_(t,g):
    for j in range(7):noise(t+rg.uniform(0,.22),.05,1200,8000,70,g*rg.uniform(.3,1));
    thump(t,g*.7,90,1.2)
def fall_(t,g):whoosh(t,.9,g,120,1500);thump(t,g*.7,48,1.0)
def qq(t,g):pop(t,980,g);pop(t+.10,760,g*.7)
def dingd(t,g):chime(t,(1319,1760),g);chime(t+.10,(1760,2637),g*.8)          # the app
def lickk(t,g):sweep(t,300,900,.16,g*.5);squish(t+.10,g*.5,2.2)                # a tongue
def chat(t,g,n=6):[pop(t+rg.uniform(0,.5),rg.uniform(700,1500),g*rg.uniform(.4,1)) for _ in range(n)]   # little creatures
def wolf_(t,g,p=.7,d=1.3):wv('growl',t,g,d=d,pit_=p);thump(t+.05,g*.5,44,.8)
def roar(t,g,p=.8):wv('roar1',t,g,pit_=p,d=1.5,fo=.4);noise(t+.05,1.1,70,900,1.6,g*.9);sweep(t,150,60,1.1,g*.5)
def paws(a,b,dt,g):[(thump(a+j*dt,g,50,1.0),noise(a+j*dt,.10,200,1400,24,g*.4)) for j in range(int((b-a)/dt))]
def roll_(s,a,b,g):   # four little wheels on old carpet
    d=b-a;x=q(d);n=flt(rg.standard_normal((len(x),2)),'band',[180,1500])*(.7+.3*np.sign(np.sin(2*np.pi*13*x)))[:,None];put(fx,fade(norm(n),.06,.08),S(s)+a,g);[tap(S(s)+a+j*.155,g*.35) for j in range(int(d/.155))]
def slip(t,g):noise(t,.10,1200,6000,30,g);thump(t,g*.4,140,1.0)                        # one cardboard flap
def openbox(t,g):sweep(t,260,1500,.24,g*.5);tap(t,g*.6);slip(t+.02,g*.7);chime(t+.05,(1047,1568,2093),g*.45);whoosh(t+.02,.4,g*.7,300,5200)
def smack(t,g):noise(t,.06,1500,9000,60,g);thump(t,g*.7,120,1.0)
def away(t,g,f0=900):sweep(t,f0,f0*2.6,.45,g*.55);whoosh(t,.55,g*.8,400,5200)        # somebody flies off and gets smaller
def stone(t,d,g):noise(t,d,60,520,2.2/d,g);[thump(t+rg.uniform(0,d*.8),g*rg.uniform(.2,.5),rg.uniform(46,80),1.0) for _ in range(int(7*d))]
def links(t,d,g,n=14):[ting(t+rg.uniform(0,d),g*rg.uniform(.15,.5),rg.uniform(900,2600)) for _ in range(n)];noise(t,d,1200,6500,1.4/d,g*.35)
def count(t,g,n,f):[pop(t+j*.045,f*1.06**j,g) for j in range(n)]
DM=lambda t,g:(wv('boom',t,g,d=1.6,fo=.6),thump(t,g*1.1,40,1.0),hit('hit',t+.01,g*.8))
[wv('wind2' if i%2 else 'wind1',S(k),.20,d=3.4,fi=.5,fo=1.0) for i,k in enumerate(('gate','law','old','quake','wrist','arms','free','less','black'))]
# 1. it all goes back
chime(.10,(523,784,1047),.30);hit('ding',.06,.35);hit('riser',.55,.55,o=.3,d=.95);hit('heart',.10,.6,d=1.2);openbox(1.44,1.0);whoosh(1.46,.35,1.2,200,5200);[sweep(1.50+j*.02,3000-300*j,900,.26,.26) for j in range(4)];hit('hit',1.72,1.1);wv('boom',1.72,.9,d=.9,fo=.3);wv('growl',1.75,.9,d=1.1,pit_=1.35);away(1.85,.8,500);DM(2.62,.7);fall_(2.64,.6)
cueM(M('theme_a'),1.44,S('gate')-.10,.95,25.6,.02,.12)
[(thump(S('fly')+x_,1.2,52,1.0),wv('slam',S('fly')+x_,.75,d=.5,pit_=1+.06*j),noise(S('fly')+x_,.5,500,5000,8,.55),[pop(S('fly')+x_+.03+i*.03,600+80*((i*3)%7),.28) for i in range(5)]) for j,x_ in enumerate((.14,.40,.66,.92,1.18))];wv('growl',S('fly')+.1,.55,d=1.2,pit_=1.5);[pop(S('fly')+1.5+j*.14,900-60*j,.25) for j in range(6)];boing(S('fly')+2.06,.5);pop(S('fly')+2.06,420,.5);qq(S('fly')+2.30,.35)
noise(S('gate')+.05,1.4,300,2400,1.6,.35);cueM(M('mom_a'),S('gate')+.10,S('star')+.25,.78,24,.25,.15);chime(S('gate')+.55,(784,988,1175,1568,2349),.50);wv('gleam',S('gate')+.55,.5,d=1.8);stone(S('gate')+1.0,1.9,.28);[drip(S('gate')+x_,.12) for x_ in(.3,1.5)]
noise(S('star')+.05,.5,500,3500,6,.5);[pop(S('star')+.10+j*.05,700+50*j,.25) for j in range(7)];[ting(S('star')+.15+j*.16,.16,1900+300*(j%2)) for j in range(3)];boing(S('star')+.55,.40);wv('growl',S('star')+.66,.6,d=.5,pit_=1.9);away(S('star')+.80,.6,600);dingd(S('star')+1.22,.45);pop(S('star')+1.30,700,.4);cueM(M('sort_a'),S('star')+1.15,S('me')+.10,.60,22,.05,.08);sweep(S('star')+2.35,900,380,.5,.25);qq(S('star')+2.75,.28)
cueM(M('open_a'),S('me')+.02,S('terms')+.05,.52,6.0,.10,.12);[ting(S('me')+.2+j*.34,.10,2300+220*(j%3)) for j in range(7)];wv('gleam',S('me')+.4,.3,d=1.6);hit('heart',S('me')+.5,.5,d=1.3);chat(S('me')+1.9,.16,4)
# 2. the small print
cueM(M('sort_a'),S('terms')-.02,S('short')+.06,.74,22,.02,.03);dingd(S('terms')+.05,.45);wv('paper',S('terms')+.08,.5,d=.5);[slip(S('terms')+.85+j*.06,.32) for j in range(13)];thump(S('terms')+1.60,.8,70,1.1);noise(S('terms')+1.55,1.6,300,3200,.9,.65);[(squish(S('terms')+x_,.55,1.6),pop(S('terms')+x_+.02,420,.45)) for x_ in(1.98,2.18,2.38)];[tap(S('terms')+1.7+j*.11,.28) for j in range(12)]
cueM(D,S('short')-.02,S('law')+.02,.72,30,.03,.05);chat(S('short')+.05,.40,14);[thump(S('short')+.05+j*.115,.55,90,1.2) for j in range(9)];[pop(S('short')+.1+j*.13,500+70*(j%5),.30) for j in range(8)];[whoosh(S('short')+x_,.42,.85,400,4800) for x_ in(1.10,1.62)];steps(S('short')+2.0,4,.14,.5)
dingd(S('law')+.05,.5);pop(S('law')+.10,760,.4);cueM(M('yes_a'),S('law')+.05,S('punch')+.05,.58,12,.04,.06);[pop(S('law')+x_,f_,.35) for x_,f_ in((.75,660),(1.35,990))];whoosh(S('law')+1.95,.3,.35,500,4000);tap(S('law')+2.25,.4);chat(S('law')+2.5,.22,3)
hit('riser',S('punch')+.02,.55,o=.4,d=.55);whoosh(S('punch')+.44,.16,.8,400,5000);puff(S('punch')+.58,.9);pop(S('punch')+.59,300,.6);squish(S('punch')+.60,.35,2.2);[drip(S('punch')+x_,.25) for x_ in(1.05,1.35)];qq(S('punch')+1.16,.40);qq(S('punch')+1.86,.36);[pop(S('punch')+2.40+j*.17,820+40*(j%2),.35) for j in range(3)];boing(S('punch')+2.05,.18)
dingd(S('sorry')+.05,.35);cueM(M('sort_a'),S('sorry')+.02,S('slap')+.42,.48,8,.10,.04);tap(S('sorry')+.85,.3);chat(S('sorry')+1.3,.18,3)
whoosh(S('slap')+.36,.16,.9,500,6000);smack(S('slap')+.50,1.5);hit('hit',S('slap')+.51,.5);chime(S('slap')+.64,(523,784,1047),.34);openbox(S('slap')+.90,.9);away(S('slap')+.96,1.0,700);pop(S('slap')+1.28,1200,.55);chime(S('slap')+1.30,(784,1175,1568),.40);ting(S('slap')+1.78,.40,2600);cueM(M('city_a'),S('slap')+1.22,S('queue')+.02,.66,14,.03,.04)
# 3. take a number, please
cueM(M('yes_a'),S('queue')-.02,S('num')+.04,.82,12,.02,.03);whoosh(S('queue')+.10,.22,.6,400,3000);tap(S('queue')+.30,1.4);thump(S('queue')+.31,1.1,66,1.1);wv('slam',S('queue')+.30,.5,d=.5,pit_=1.4);hit('ding',S('queue')+.62,.55);ting(S('queue')+.60,.45,2093);qq(S('queue')+1.02,.38);[wv('paper',S('queue')+1.78+j*.09,.34,d=.3,pit_=1.1+.04*j) for j in range(8)];steps(S('queue')+1.8,9,.085,.42);chat(S('queue')+2.2,.25,10);tap(S('queue')+2.55,.6)
for j,(x_,f_) in enumerate(((.18,0),(.74,1),(1.28,2))):(smack(S('next')+x_,1.3) if j==0 else (thump(S('next')+x_,1.2,150,1.0),tap(S('next')+x_,1.3)) if j==1 else (tap(S('next')+x_,1.0),pop(S('next')+x_+.02,260,.6)));openbox(S('next')+x_+.10,.75);away(S('next')+x_+.13,.9,700+200*j)
ting(S('next')+2.0,.60,2093);hit('ding',S('next')+2.02,.55);[tap(S('next')+1.7+j*.13,.35) for j in range(8)];chat(S('next')+1.7,.22,6)
cueM(M('theme_a'),S('num')-.02,S('boom')+.05,.78,8.0,.03,.05);[(smack(S('num')+x_,.9),openbox(S('num')+x_+.04,.55),away(S('num')+x_+.06,.6,700+150*j),count(S('num')+x_,.30,5,500*1.25**j),chime(S('num')+x_+.03,(523*1.19**j,784*1.19**j,1047*1.19**j),.42)) for j,x_ in enumerate((.30,.72,1.14,1.56))];[pop(S('num')+1.9+j*.1,1500+100*j,.2) for j in range(5)]
noise(S('pile')+.02,1.5,60,520,.6,.9);chat(S('pile')+.05,.5,22);[thump(S('pile')+.05+j*.09,.55,84,1.2) for j in range(15)];[wv('paper',S('pile')+.3+j*.14,.3,d=.3) for j in range(5)];[(thump(S('pile')+1.38+j*.07,.8,70+8*(j%4),1.2),squish(S('pile')+1.40+j*.07,.25,1.8)) for j in range(8)];wv('slam',S('pile')+1.45,.7,d=.6,pit_=.9);chat(S('pile')+1.6,.35,9);pop(S('pile')+2.35,520,.3)
hit('riser',S('boom')+.02,.9,o=.15,d=1.0);sweep(S('boom')+.05,140,900,.95,.5);[thump(S('boom')+.1+j*.12,.3+.08*j,60,1.0) for j in range(7)];DM(S('boom')+1.0,1.2);openbox(S('boom')+1.0,.9);[away(S('boom')+1.03+j*.05,.34,500+110*j) for j in range(9)];[(pop(S('boom')+1.75+j*.06,1600+120*(j%6),.45),noise(S('boom')+1.76+j*.06,.25,2500,9000,16,.22),ting(S('boom')+1.77+j*.06,.16,2200+170*(j%5))) for j in range(14)];chime(S('boom')+1.55,(784,988,1175,1568,2349),.50);cueM(M('mom_a'),S('boom')+1.05,S('old')+.20,.85,24,.03,.10)
# 4. what he never sent back
cueM(M('kan_a') if os.path.exists(B+'ep60/mus/kan_a.wav') else M('mom_a'),S('old')+.05,S('quake')+.12,.66,8,.25,.10);[(whoosh(S('old')+.05+j*.22,.5,.22,200,1600),thump(S('old')+.58+j*.22,.35,110,1.0),wv('paper',S('old')+.55+j*.22,.25,d=.4)) for j in range(5)];[pop(S('old')+1.65+j*.09,500+45*j,.18) for j in range(16)];hit('heart',S('old')+1.7,.5,d=1.3)
chime(S('small')+.70,(1047,1568),.20);ting(S('small')+.75,.20,2093);hit('heart',S('small')+.90,.6,d=1.3);wv('cloth',S('small')+1.3,.25,d=.5);[drip(S('small')+x_,.16) for x_ in(2.2,3.1)];wv('cloth',S('small')+2.4,.35,d=.6);hit('heart',S('small')+2.5,.45,d=1.1)
[(thump(S('quake')+x_,1.4,40,1.0),wv('boom',S('quake')+x_,.55,d=.8,fo=.3),links(S('quake')+x_+.05,.5,.5,10)) for x_ in(.15,.75,1.40,2.0)];stone(S('quake')+.1,2.4,.8);[tap(S('quake')+.3+j*.14,.4) for j in range(9)];[pop(S('quake')+1.5+j*.09,900-40*j,.30) for j in range(8)];[tap(S('quake')+1.9+j*.045,.16) for j in range(14)];cueM(D,S('quake')+.10,S('giant')+.30,.70,38,.05,.15)
stone(S('giant')+.05,1.6,1.1);wv('boom',S('giant')+.1,.8,d=1.6,fo=.5);links(S('giant')+.2,1.3,.55,18);[tap(S('giant')+.3+j*.09,.35) for j in range(12)];hit('riser',S('giant')+.9,.5,o=.3,d=.8);[thump(S('giant')+x_,.9,46,1.0) for x_ in(.5,1.0,1.5)];chime(S('giant')+1.90,(262,392,523),.45);hit('hit',S('giant')+1.90,.8);hit('ding',S('giant')+2.15,.45);cueM(M('death_a'),S('giant')+1.72,S('hide')+.10,.62,16,.05,.08);wv('growl',S('giant')+2.2,.5,d=1.0,pit_=.5)
cueM(M('sort_a'),S('hide')-.02,S('hide')+2.50,.66,22,.02,.10);[noise(S('hide')+.05+j*.21,.13,500,3600,18,.45) for j in range(12)];chat(S('hide')+.1,.3,14);[tap(S('hide')+.1+j*.14,.3) for j in range(17)]
# 5. as heavy as a mountain
links(S('wrist')+.30,.8,1.0,22);stone(S('wrist')+.25,.8,.6);thump(S('wrist')+.58,1.0,54,1.0);ting(S('wrist')+.60,.5,820);cueM(M('mom_a'),S('wrist')+.9,S('fist')+.12,.58,18,.35,.12);hit('heart',S('wrist')+1.5,.5,d=1.2)
stone(S('fist')+.15,1.7,1.0);links(S('fist')+.3,1.3,.7,20);cueM(D,S('fist')+.02,S('arms')+.15,.78,30,.05,.20);whoosh(S('fist')+.3,1.5,.6,60,700);steps(S('fist')+.75,9,.10,.5);chat(S('fist')+.8,.3,8);hit('heart',S('fist')+1.6,.9,d=.95);wv('growl',S('fist')+1.3,.6,d=1.1,pit_=.45)
[pop(S('warn')+.05+j*.11,1000+200*(j%2),.20) for j in range(12)];dingd(S('warn')+.05,.35);drip(S('warn')+2.05,.35);qq(S('warn')+2.62,.32);hit('heart',S('warn')+1.5,.6,d=1.4)
cueM(M('theme_a'),S('arms')+.10,S('hit')+.10,.74,25.6-16,.50,.06);hit('heart',S('arms')+.3,.55,d=1.6);wv('cloth',S('arms')+.5,.35,d=.5);whoosh(S('arms')+2.30,.8,.45,150,1800);chime(S('arms')+2.95,(523,784,1047,1319),.34);thump(S('arms')+2.55,.6,70,1.0);hit('riser',S('arms')+3.05,.7,o=.05,d=1.15)
whoosh(S('hit')+.05,.70,1.3,60,1400);sweep(S('hit')+.10,420,70,.62,.6);DM(S('hit')+.72,1.7);wv('slam',S('hit')+.72,1.2,d=1.0,pit_=.6);hit('thunder',S('hit')+.74,.5);stone(S('hit')+.74,1.3,1.2);[tap(S('hit')+.95+j*.08,.5) for j in range(14)];links(S('hit')+.72,.6,.7,12)
bed('void',S('stand'),S('crack')+.90,.20,fi=.4,fo=.1);noise(S('stand')+.05,1.2,300,2600,1.6,.35);[tap(S('stand')+.15+j*.19,.3) for j in range(6)];hit('heart',S('stand')+.55,.95,d=1.6);[tap(S('stand')+1.6+j*.07,.22) for j in range(22)];[(count(S('stand')+x_,.34,7,600*1.3**j),chime(S('stand')+x_+.04,(523*1.26**j,784*1.26**j,1047*1.26**j),.50),thump(S('stand')+x_,.8,60,1.0)) for j,x_ in enumerate((1.95,2.35,2.75))];cueM(M('theme_a'),S('stand')+1.55,S('crack')+.95,.80,17.6-3,.15,.03);hit('riser',S('stand')+2.4,.6,o=.0,d=1.5)
[ting(S('crack')+x_,.45,3100+300*j) for j,x_ in enumerate((.14,.34,.50,.66,.80))];[noise(S('crack')+x_,.07,3000,10000,50,.55) for x_ in(.14,.34,.50,.66,.80)];wv('shatter',S('crack')+.95,1.2,d=1.4,fo=.4);hit('hit',S('crack')+.95,.9);[ting(S('crack')+1.0+j*.06,.24,1800+230*((j*5)%9)) for j in range(13)];sweep(S('crack')+1.45,1900,500,.48,.30);hit('ding',S('crack')+1.93,.6);chime(S('crack')+1.92,(440,587,880),.45);wv('gleam',S('crack')+1.9,.4,d=.9)
hit('heart',S('open')+.05,.8,d=1.3);hit('ding',S('open')+.44,.6);chime(S('open')+.45,(523,784,1047,1568),.45);puff(S('open')+.45,.5);hit('riser',S('open')+1.5,.95,o=.0,d=1.5);chime(S('open')+1.6,(392,587,784),.3);stone(S('open')+1.2,1.7,.45);cueM(M('theme_a'),S('open')+1.18,S('ret')+.44,.70,25.6-2.24,.25,.01)
openbox(S('ret')+.34,1.4);DM(S('ret')+.42,1.5);whoosh(S('ret')+.42,1.4,1.3,90,5200);sweep(S('ret')+.45,160,1700,.9,.55);cueM(M('theme_a'),S('ret')+.42,S('free')+.20,1.05,25.6,.01,.12);[pop(S('ret')+.55+j*.05,420+60*(j%9),.30) for j in range(18)];wv('growl',S('ret')+.55,.7,d=1.2,pit_=.5);links(S('ret')+1.45,.45,.9,18);wv('shatter',S('ret')+1.92,.8,d=1.0,pit_=.7);DM(S('ret')+1.92,1.1);[ting(S('ret')+1.94+j*.05,.55,700+190*((j*4)%7)) for j in range(12)];hit('ding',S('ret')+1.94,.5)
# 6. nobody ever asked him
DM(S('free')+.34,.9);stone(S('free')+.35,1.0,.8);[tap(S('free')+.45+j*.08,.45) for j in range(10)];[ting(S('free')+.5+j*.13,.3,900+140*j) for j in range(4)];cueM(M('mom_a'),S('free')+.70,S('sign')+.35,.84,24,.25,.10);chime(S('free')+2.1,(784,988,1175,1568),.36);[ting(S('free')+2.2+j*.16,.12,2500+200*(j%3)) for j in range(6)]
cueM(M('yes_a'),S('sign')+.25,S('tap')+.92,.62,12,.10,.03);whoosh(S('sign')+.08,.35,.4,300,3000);dingd(S('sign')+.30,.4);[tap(S('sign')+.5+j*.52,.25) for j in range(5)];[pop(S('sign')+.9+j*.35,1000+80*j,.14) for j in range(5)]
stone(S('tap')+.05,.85,.45);whoosh(S('tap')+.15,.75,.5,60,500);ting(S('tap')+.92,.8,1568);hit('ding',S('tap')+.93,.8);tap(S('tap')+.92,.5);[chime(S('tap')+1.56+j*.11,(1047*1.122**j,1568*1.122**j),.40) for j in range(5)];[pop(S('tap')+1.6+j*.07,1200+90*(j%8),.24) for j in range(14)];cueM(M('city_a'),S('tap')+1.45,S('less')+.20,.80,14,.03,.20);wv('gleam',S('tap')+1.6,.5,d=1.1);boing(S('tap')+1.75,.2)
stone(S('lift')+.15,1.3,.45);whoosh(S('lift')+.20,1.2,.5,150,1500);sweep(S('lift')+.25,300,700,.6,.18);thump(S('lift')+1.50,.7,80,1.1);tap(S('lift')+1.50,.6);stone(S('lift')+1.6,1.3,.30);chat(S('lift')+1.9,.28,7);wv('cloth',S('lift')+2.0,.25,d=.5)
[ting(S('less')+1.20+j*.12,.38-.05*j,2200) for j in range(5)];[tap(S('less')+1.2+j*.16,.3) for j in range(3)];cueM(M('sort_a'),S('less')+.15,S('step')+.05,.44,8,.20,.15);dingd(S('less')+2.42,.35);qq(S('less')+2.95,.22);stone(S('less')+.2,3.8,.14)
cueM(M('theme_a'),S('step')-.02,S('drop')+.36,.80,25.6-3.6,.15,.01);steps(S('step')+.10,5,.44,.85);chime(S('step')+.3,(784,1175,1568),.30);wv('gleam',S('step')+.6,.45,d=1.6);hit('riser',S('step')+.9,.55,o=.0,d=1.3)
# 7. a present from each of them
[(thump(S('drop')+x_,1.2,58-4*j,1.0),tap(S('drop')+x_,1.2),slip(S('drop')+x_+.01,.7),whoosh(S('drop')+x_-.22,.22,.5,300,1800),boing(S('drop')+x_+.03,.18),creak(S('drop')+x_+.06,.25,.30)) for j,x_ in enumerate((.34,.74,1.14,1.54))];cueM(M('death_a'),S('drop')+1.70,S('black')+.90,.55,16,.20,.10);[creak(S('drop')+1.9+j*.5,.35,.22) for j in range(3)];hit('heart',S('drop')+2.0,.6,d=1.3)
whoosh(S('black')+.15,.90,1.1,60,900);sweep(S('black')+.2,700,90,.84,.4);DM(S('black')+1.05,1.4);wv('slam',S('black')+1.05,1.0,d=.9,pit_=.6);stone(S('black')+1.08,.7,.6);bed('void',S('black')+1.1,Z('shut'),.24,fi=.3,fo=.3);chat(S('black')+1.15,.3,7)
W5=5.2/(2*np.pi);HB_=lambda a,b,o:[(thump(x_,.95,46,1.1),thump(x_+.17,.6,52,1.2)) for x_ in [o+(m+.25)/W5 for m in range(9)] if a<=x_<b]
HB_(S('black')+1.5,Z('black'),S('black'));HB_(S('shut')+1.6,Z('shut')-.1,S('shut'))
[sweep(S('shut')+.04+j*.24,760,760,.13,.55) for j in range(4)];hit('ding',S('shut')+.05,.3);stone(S('shut')+.10,1.1,1.0);DM(S('shut')+1.18,1.4);wv('slam',S('shut')+1.18,1.2,d=1.0,pit_=.7);qq(S('shut')+1.98,.28);qq(S('shut')+2.28,.24);cueM(D,S('shut')+1.30,Z('shut'),.66,20,.30,.60);wv('wind1',S('shut')+1.6,.35,d=3.0,fi=.5,fo=.6);chime(S('shut')+3.32,(440,660,880),.34);hit('hit',S('shut')+3.30,.5)

air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
# ---- one level per shot, so no place is dead and none shouts over the words
TGT={**{k:-22.5 for k in DUR},**dict(back=-17.5,fly=-16.5,gate=-21,star=-20.5,me=-23,terms=-20.5,short=-18.5,law=-21.5,punch=-21,sorry=-23,slap=-19,queue=-19.5,next=-18,num=-18,pile=-17.5,boom=-16,old=-22,small=-23.5,quake=-17.5,giant=-17.5,hide=-19,wrist=-21,fist=-18,warn=-20.5,arms=-21.5,hit=-14.5,stand=-20,crack=-17.5,open=-20,ret=-15,free=-19,sign=-21,tap=-19,lift=-20.5,less=-23,step=-19,drop=-18,black=-17.5,shut=-18)}
k2=np.ones(N);b_=mus*.75+fx*.8
for s_ in DUR:
    i0,i1=int(ST[s_]*SR),min(N,int((ST[s_]+DUR[s_])*SR));r_=20*np.log10(np.sqrt((b_[i0:i1]**2).mean())+1e-9);k2[i0:i1]=10**(np.clip(TGT[s_]-r_,-9,9)/20)
w_=int(.14*SR);c_=np.cumsum(np.pad(k2,(w_,w_),mode='edge'));k2=((c_[2*w_:]-c_[:-2*w_])/(2*w_))[:N];mus*=k2[:,None];fx*=k2[:,None]
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep07/mix7.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);bd=mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r(bd[s]),1))
for e in E:
    for k,t0 in e[2]:
        i0=int((ST[e[0]]+t0)*SR);i1=i0+int(.8*SR);d_=r(vo[i0:i1]*1.55)-r(bd[i0:i1])
        if d_<7:print('voice close to the bed',e[0],k,round(d_,1))
yy=y;w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest',sorted((v,i/2) for i,v in enumerate(lev))[:6])
z_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep07/mix7.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4');print({e[0]:round(float(20*np.log10(np.sqrt((z_[int(ST[e[0]]*SR):int(Z(e[0])*SR)]**2).mean())+1e-6))) for e in E})
