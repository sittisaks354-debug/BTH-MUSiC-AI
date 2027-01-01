"""EP.8 sound: existing recordings + free voices, the same owned effects and music as EP.1/EP.2, and built taps, hammers, ice and hay."""
import subprocess,numpy as np,sys,os
from scipy.signal import butter,sosfilt,fftconvolve
from edl08 import *
B='/tmp/claude-0/s/924393148190/scratchpad/';src4=open(B+'ep02/mix4.py').read()
VG_={141:1.05,142:1.1,143:1.0,144:1.05,145:1.25,146:1.0,147:.95,148:1.15,149:1.05,150:1.0,151:1.1,152:1.05,153:1.0,154:.92,155:.95,156:.95,157:.92,158:1.1,159:1.05,160:1.25,161:1.25,162:1.2,163:1.15,164:1.55,165:1.1,166:1.0,167:.98,168:.95,169:1.0,170:1.0,171:1.05,172:1.0,173:.95,174:.95,175:1.1}
a=src4[src4.index('SR=48000'):src4.index('# 1. the square')]
cA=a.index('for e in E:');cB=a.index('k_=int(.22*SR)');HEAD=a
exec(HEAD[:cA].replace("i=src.index","i_=src.index").replace('src[i:j]','src[i_:j]').replace('ep02/vf/{k}','ep08/vf/{k}'))
VG=VG_;STONE='inside block'.split()
def rev(v,d,w,lo=250,hi=5000):
    x=np.arange(int(d*SR))/SR;ir=flt(rg.standard_normal((len(x),2))*np.exp(-x*6/d)[:,None],'band',[lo,hi]);v=np.concatenate([v,np.zeros((len(x),v.shape[1]))]);return norm(np.stack([fftconvolve(v[:,c%v.shape[1]],ir[:,c])[:len(v)] for c in(0,1)],1),.105)*w
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;d,w=(2.0,.17) if e[0] in STONE else (1.3,.10)
        if k in(141,158,163,169):   # the voice inside the phone: a little thinner, a little sparkle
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

def chew(t,g):squish(t,g,1.5);noise(t,.07,700,5200,45,g*.8);thump(t,g*.35,150,1.0)
def snap(t,g):thump(t,g*1.1,92,1.0);noise(t,.06,900,7000,60,g);tap(t+.01,g*.9)              # a wooden lid
def boil8(t,d,g):x=q(d);y=sum(np.sin(2*np.pi*f*x+np.sin(2*np.pi*7*x)) for f in(1870,2210,2790))*(np.minimum(1,x/.15)*np.minimum(1,(d-x)/.15));put(fx,norm(st(y)),t,g*.16);noise(t,d,2200,9000,.6,g*.55)   # steam out of both ears
def belly8(t,d,g):x=q(d);f=62+26*np.sin(2*np.pi*3.3*x)+18*np.sin(2*np.pi*7.9*x+1);y=np.sin(np.cumsum(f)/SR*2*np.pi)*(.55+.45*np.sin(2*np.pi*11*x));y=np.tanh(y*3);put(fx,fade(norm(st(y)),.05,.25),t,g);[pop(t+rg.uniform(.05,d-.1),rg.uniform(150,420),g*.45) for _ in range(int(9*d))]
def engine(a_,d,g):
    x=q(d);y=np.sin(2*np.pi*41*x+1.6*np.sin(2*np.pi*20.5*x))+.5*np.sin(2*np.pi*82*x)+.25*np.sign(np.sin(2*np.pi*123*x));put(fx,fade(norm(st(y)),.25,.25),a_,g);noise(a_,d,90,900,.01,g*.55);[tap(a_+j*.118,g*.35) for j in range(int(d/.118))]
def grind(a_,d,g):noise(a_,d,300,3800,.01,g*.45);[ (ting(a_+j*.092,g*.16,620+150*(j%4)),tap(a_+j*.092,g*.30)) for j in range(int(d/.092))]
def siren(a_,n,g,p=.42):[sweep(a_+j*p,620,980,p*.5,g) for j in range(n)];[sweep(a_+(j+.5)*p,980,620,p*.5,g) for j in range(n)]
def suckw(a_,d,g):noise(a_,d,260,3000,.01,g);sweep(a_,240,420,d,g*.22);wv('wind2',a_,g*.9,d=d,fi=.2,fo=.2)
def beep8(t,g):x=q(.20);put(fx,fade(norm(st(np.sin(2*np.pi*1180*x)+.3*np.sin(2*np.pi*2360*x))),.01,.03),t,g)
def teardrop8(t,g):drip(t,g);ting(t+.02,g*.35,2600)
[wv('wind1' if i%2 else 'wind2',S(k),.13,d=3.4,fi=.5,fo=1.0) for i,k in enumerate(('place','spit','fear','label','years','hide','tags'))]
# 1. too heavy
cueM(M('sort_a'),.02,S('place')+.20,.72,22,.03,.12);[creak(.10+j*.38,.28,.34) for j in range(4)];[noise(.05+j*.26,.16,300,2400,14,.45) for j in range(5)];stone(.1,1.1,.35);qq(.9,.25);hit('ding',1.32,.35);dingd(1.34,.35);wv('cloth',1.3,.25,d=.5)
cueM(M('yes_a'),S('place')+.05,S('open')+.30,.62,12,.10,.20);steps(S('place')+.15,4,.28,.5);snap(S('place')+.58,.30);pop(S('place')+.72,900,.25);chime(S('place')+1.28,(784,988,1175,1568,2349),.50);wv('gleam',S('place')+1.3,.45,d=1.4)
creak(S('open')+.35,.65,.55);tap(S('open')+.35,.5);[pop(S('open')+1.3+j*.22,300-20*j,.18) for j in range(3)];hit('heart',S('open')+1.25,.6,d=1.1);hit('riser',S('open')+1.5,.45,o=.1,d=1.2)
snap(S('chomp')+.36,1.5);hit('hit',S('chomp')+.37,.6);boing(S('chomp')+.44,.4);[ (tap(S('chomp')+.6+j*.13,.5),wv('cloth',S('chomp')+.6+j*.13,.22,d=.2)) for j in range(15)];[squish(S('chomp')+.75+j*.33,.3,1.3) for j in range(5)];cueM(M('sort_a'),S('chomp')+.55,S('chomp')+2.55,.86,22,.02,.03)
cueM(M('open_a'),S('inside')-.02,S('spit')+.05,.95,6.0,.05,.10);bed('void',S('inside'),Z('inside'),.20,fi=.2,fo=.2);[ting(S('inside')+.1+j*.24,.12,2100+230*((j*3)%5)) for j in range(11)];chime(S('inside')+.15,(523,784,1047,1319),.34);wv('gleam',S('inside')+.3,.4,d=2.0)
hit('riser',S('spit')+.0,.5,o=.0,d=.42);[chew(S('spit')+.08+j*.11,.35) for j in range(3)];snap(S('spit')+.42,.8);noise(S('spit')+.42,.35,400,6000,10,1.1);pop(S('spit')+.43,240,.9);whoosh(S('spit')+.44,.75,.9,300,3600);thump(S('spit')+1.28,1.4,64,1.1);tap(S('spit')+1.28,.9);boing(S('spit')+1.32,.45);[drip(S('spit')+x_,.25) for x_ in(1.05,1.6,1.95)];qq(S('spit')+1.72,.35)
cueM(M('death_a'),S('king')-.02,S('voice')+.60,.98,16,.04,.01);stone(S('king')+.15,.9,.6);hit('thunder',S('king')+.42,.5);DM(S('king')+.95,.9);wv('growl',S('king')+.35,.8,d=1.2,pit_=.55);sweep(S('king')+.3,110,260,.8,.4);[thump(S('king')+1.0+j*.42,.6,46,1.0) for j in range(6)]
sweep(S('voice')+.62,900,240,.30,.55);boing(S('voice')+.70,.35);puff(S('voice')+.66,.6);[pop(S('voice')+1.72+j*.19,900+60*(j%2),.30) for j in range(2)];qq(S('voice')+2.02,.26);cueM(M('sort_a'),S('voice')+.95,S('tooth')+.55,.62,8,.05,.02)
[tap(S('tooth')+.12+j*.095,.35) for j in range(5)];pop(S('tooth')+.62,640,1.0);ting(S('tooth')+.63,.4,1900);sweep(S('tooth')+.66,500,1400,.25,.22);[ (ting(S('tooth')+x_,.5*k_,2500),tap(S('tooth')+x_,.45*k_)) for x_,k_ in((1.20,1),(1.33,.5))];cueM(M('hotel_a'),S('tooth')+1.40,S('fear')+.15,.50,4,.15,.08)
[ (thump(S('fear')+.03+j*.331,.9,96,1.1),tap(S('fear')+.03+j*.331,.6)) for j in range(5)];boil8(S('fear')+.35,1.15,.6);cueM(M('sort_a'),S('fear')+.05,S('cute')+.05,.66,22,.03,.10);qq(S('fear')+1.95,.28)
# 2. half a loaf
cueM(M('yes_a'),S('cute')+.02,S('growl')+.32,.56,12,.08,.02);whoosh(S('cute')+.35,.35,.35,300,2600);boil8(S('cute')+2.05,1.1,.9);hit('heart',S('cute')+2.0,.5,d=1.1);[pop(S('cute')+2.1+j*.13,1200+120*(j%3),.2) for j in range(7)]
belly8(S('growl')+.34,1.75,1.6);[tap(S('growl')+1.22+j*.06,.28) for j in range(14)];stone(S('growl')+1.2,.9,.45);[ting(S('growl')+1.25+j*.1,.14,1500+250*(j%4)) for j in range(8)]
cueM(M('mom_a'),S('bread')+.02,S('eat')+.20,.70,24,.15,.15);wv('cloth',S('bread')+.10,.4,d=.5);crack_(S('bread')+.90,.55);noise(S('bread')+.92,.25,900,6500,14,.5);[tap(S('bread')+1.0+j*.08,.14) for j in range(5)];whoosh(S('bread')+1.65,.3,.3,300,2200);lickk(S('bread')+.45,.4)
[drip(S('eat')+.35+j*.12,.28+.02*j) for j in range(10)];noise(S('eat')+.5,.95,500,3600,.8,.35);whoosh(S('eat')+1.60,.14,.8,400,4200);snap(S('eat')+1.73,1.3);[chew(S('eat')+1.93+j*.209,.8) for j in range(5)];cueM(M('sort_a'),S('eat')+1.72,S('army')+.05,.80,8,.02,.08);chime(S('eat')+2.10,(1047,1319,1568),.34)
cueM(M('city_a'),S('army')-.02,S('bow')+.15,.86,14,.04,.10);[ (thump(S('army')+.05+j*.143,.6,104,1.0),tap(S('army')+.05+j*.143,.4)) for j in range(12)];[noise(S('army')+.05+j*.286,.05,2500,9000,60,.4) for j in range(12)];[pop(S('army')+x_,700,.35) for x_ in(.95,2.15,2.75)]
wv('cloth',S('bow')+.22,.35,d=.5);[tap(S('bow')+1.35+j*.10,.25) for j in range(4)];sweep(S('bow')+1.50,260,120,.36,.25);thump(S('bow')+1.87,1.4,60,1.1);stone(S('bow')+1.87,.35,.7);tap(S('bow')+1.88,1.0);qq(S('bow')+2.08,.4);chime(S('bow')+2.10,(1047,1568),.3)
# 3. he only said he would be right back
[noise(S('label')+.28+j*.15,.13,700,4200,16,.42) for j in range(5)];[pop(S('label')+.6+j*.07,500,.1) for j in range(3)];chime(S('label')+.92,(523,784),.34);cueM(M('kan_a'),S('label')+.60,S('alarm')+.18,.78,8,.40,.05);hit('heart',S('label')+2.4,.45,d=1.2)
creak(S('wait')+2.0,.5,.25);[tap(S('wait')+2.05+j*.16,.35) for j in range(4)];hit('heart',S('wait')+1.0,.5,d=1.4)
wv('cloth',S('years')+.9,.25,d=.5);chime(S('years')+1.86,(523,659,784,1047,1319,1568),.42);wv('gleam',S('years')+1.9,.45,d=1.7);[ting(S('years')+1.95+j*.13,.11,2000+210*((j*5)%7)) for j in range(12)]
wv('rain_roof',S('shadow')+.02,.75,d=3.7,fi=.25,fo=.3);noise(S('shadow')+.05,3.6,900,5200,.01,.16);wv('cloth',S('shadow')+.42,.55,d=.7);whoosh(S('shadow')+.45,.5,.35,200,1800);[thump(S('shadow')+2.9+j*.20,.45-.05*j,82,1.0) for j in range(5)];hit('heart',S('shadow')+1.0,.5,d=1.4)
# 4. it comes for things that have expired
pop(S('alarm')+.15,500,.8);ting(S('alarm')+.16,.6,1250);siren(S('alarm')+.18,7,.34);hit('hit',S('alarm')+.17,.7);[thump(S('alarm')+1.5+j*.26,.5+.12*j,44,1.0) for j in range(6)];stone(S('alarm')+1.4,1.6,.6);cueM(D,S('alarm')+.20,S('suck')+.05,.80,20,.10,.10)
engine(S('truck')-.02,3.05,1.0);grind(S('truck')+.4,2.6,.9);siren(S('truck')+.05,7,.24);[tap(S('truck')+.05+j*.075,.42) for j in range(38)];DM(S('truck')+1.68,.9);cueM(M('death_a'),S('truck')+.02,S('suck')+.15,.72,16,.10,.05);wv('growl',S('truck')+1.75,.7,d=1.1,pit_=.42)
cueM(M('stairs_a'),S('suck')-.02,S('catch')+.95,.84,8,.05,.02);engine(S('suck'),2.6,.45);suckw(S('suck')+.15,S('let')-S('suck')-.1,1.0);[ (whoosh(S('suck')+.3+j*.16,.35,.42,400,4200),pop(S('suck')+.55+j*.16,400+90*(j%5),.38)) for j in range(13)];[tap(S('suck')+.3+j*.09,.3) for j in range(24)];sweep(S('suck')+1.45,420,1500,.9,.3)
[whoosh(S('catch')+x_,.4,.6,300,3600) for x_ in(.05,.45)];steps(S('catch')+.08,4,.14,.8);snap(S('catch')+.95,1.2);smack(S('catch')+.95,1.2);hit('hit',S('catch')+.95,.9);creak(S('catch')+1.05,.55,.65);creak(S('catch')+1.75,.9,.5);cueM(M('theme_a'),S('catch')+.95,S('let')+.35,.90,25.6-2.05,.01,.20)
suckw(S('let')-.1,3.3,.50);cueM(M('mom_a'),S('let')+.15,S('hold')+.45,.62,24,.25,.10);[teardrop8(S('let')+x_,.3) for x_ in(1.15,1.8,2.5)];[creak(S('let')+.2+j*.8,.4,.28) for j in range(4)];hit('heart',S('let')+.9,.8,d=1.5)
suckw(S('hold')-.1,1.9,.60);hit('heart',S('hold')+.05,1.0,d=.9);hit('riser',S('hold')+.3,.8,o=.0,d=1.45);creak(S('hold')+.5,.9,.6);whoosh(S('hold')+1.42,.38,1.1,150,2600);DM(S('hold')+1.79,1.4);snap(S('hold')+1.79,1.1);stone(S('hold')+1.8,.7,.8);cueM(M('theme_a'),S('hold')+.60,S('block')+.10,.95,25.6-1.2,.25,.08)
# 5. the machine cannot see him
engine(S('block')-.02,3.05,.85);grind(S('block')+.1,2.9,.6);whoosh(S('block')+.08,.25,.7,300,3600);thump(S('block')+.30,.8,70,1.0);cueM(D,S('block')+.0,S('job')+.15,.70,20,.05,.10);sweep(S('block')+1.47,500,2400,.52,.45);[beep8(S('block')+2.02+j*.12,.25) for j in range(2)];hit('heart',S('block')+2.1,.8,d=.9)
engine(S('job')-.02,3.05,.55);grind(S('job'),2.9,.40);dingd(S('job')+.05,.7);pop(S('job')+.06,620,.6);whoosh(S('job')+.74,.22,.6,300,3200);tap(S('job')+.98,1.4);ting(S('job')+.98,.8,1568);hit('ding',S('job')+.99,.8);cueM(M('theme_a'),S('job')+.98,S('name')+2.34,.86,25.6-4.55,.03,.02);chime(S('job')+1.0,(784,1047,1568),.45)
engine(S('name')-.02,2.40,.60);grind(S('name'),2.36,.60);dingd(S('name')+.03,.45);[beep8(S('name')+.35+j*.40,.16) for j in range(4)];hit('riser',S('name')+.9,.85,o=.0,d=1.45);hit('heart',S('name')+1.78,1.0,d=.6);DM(S('name')+2.38,.40);chime(S('name')+2.38,(523,784,1047,1568,2093),.38);cueM(M('theme_a'),S('name')+2.34,S('back')+.10,1.0,25.6,.01,.12)
whoosh(S('stamp')+.05,.34,1.0,100,1800);DM(S('stamp')+.40,1.3);snap(S('stamp')+.40,1.5);wv('stamp',S('stamp')+.38,1.0,d=.6);chime(S('stamp')+.50,(784,1175,1568),.45);engine(S('stamp'),1.45,.55);grind(S('stamp')+.0,1.45,.7);sweep(S('stamp')+1.18,2600,1500,.30,.55);noise(S('stamp')+1.18,.32,1800,8000,4,.8);DM(S('stamp')+1.45,.9);puff(S('stamp')+1.60,.8);qq(S('stamp')+1.88,.40);dingd(S('stamp')+1.87,.4)
# 6. a name
[beep8(S('back')+.18+j*.36,.55) for j in range(4)];engine(S('back'),1.6,.42);wv('scooter2',S('back')+.1,.25,d=1.3) ;cueM(M('yes_a'),S('back')+.10,S('candy')+.05,.80,12,.05,.06);creak(S('back')+.6,.6,.30);[ (pop(S('back')+1.60+x_,300,.9),whoosh(S('back')+1.60+x_,.25,.5,300,2600),thump(S('back')+1.60+x_+.26,1.1,74,1.1),stone(S('back')+1.60+x_+.26,.18,.4)) for x_ in(.08,.30,.54)];boing(S('back')+2.42,.35);chat(S('back')+2.2,.3,6)
[ (thump(S('candy')+.05+j*.314,.8,96,1.1),tap(S('candy')+.05+j*.314,.5)) for j in range(4)];boil8(S('candy')+.10,1.0,.6);cueM(M('sort_a'),S('candy')+.02,S('candy')+1.50,.70,22,.03,.20);hit('heart',S('candy')+1.5,.6,d=1.2);cueM(M('hotel_a'),S('candy')+1.55,S('vow')+.10,.56,4,.15,.15);[pop(S('candy')+1.9+j*.2,1300+100*(j%2),.16) for j in range(5)]
cueM(M('mom_a'),S('vow')+.05,S('cry')+.20,.80,24,.30,.25);hit('heart',S('vow')+2.2,.45,d=1.4);wv('cloth',S('vow')+3.5,.28,d=.5);tap(S('vow')+4.0,.35);[ting(S('vow')+3.7+j*.24,.10,2200+240*(j%4)) for j in range(9)];teardrop8(S('vow')+5.0,.35)
creak(S('hide')+.05,.35,.35);snap(S('hide')+.34,.4);[teardrop8(S('hide')+x_,.30) for x_ in(.9,1.7,2.4)];qq(S('hide')+1.10,.18)
[teardrop8(S('cry')+.25+j*.30,.24) for j in range(9)];[sweep(S('cry')+.5+j*.74,1150,820,.16,.16) for j in range(4)];cueM(M('mom_a'),S('cry')+.10,S('gulp')+.10,.60,40,.20,.20);wv('cloth',S('cry')+3.0,.25,d=.4);qq(S('cry')+3.58,.24);pop(S('cry')+2.60,820,.3)
# 7. light
cueM(M('city_a'),S('gulp')+.02,S('light')+.10,.80,14,.06,.05);lickk(S('gulp')+.35,.5);creak(S('gulp')+.62,.5,.5);[ (whoosh(S('gulp')+1.40+j*.20,.24,.7,300,3600),pop(S('gulp')+1.66+j*.20,420-40*j,.9),chew(S('gulp')+1.64+j*.20,.6),thump(S('gulp')+1.66+j*.20,.6,80,1.1)) for j in range(5)];snap(S('gulp')+2.45,.8);wv('swallow',S('gulp')+2.42,.5,d=.5);belly8(S('gulp')+3.30,.28,.5);chime(S('gulp')+3.30,(1047,1568),.3)
boing(S('light')+.30,.45);whoosh(S('light')+.30,.55,.6,300,3200);[pop(S('light')+.35+j*.08,700+110*j,.24) for j in range(7)];thump(S('light')+.92,.5,110,1.0);tap(S('light')+.92,.5);stone(S('light')+1.55,1.2,.9);DM(S('light')+1.55,.5);chime(S('light')+1.75,(523,784,1047,1319,1568,2093),.60);wv('gleam',S('light')+1.7,.6,d=1.1);cueM(M('open_a'),S('light')+.05,S('tags')+.35,.95,6.0,.05,.20);hit('ding',S('light')+1.72,.5)
steps(S('tags')+.05,4,.33,.55);[wv('paper',S('tags')+.45+j*.13,.34,d=.3,pit_=1.05+.05*j) for j in range(6)];[ting(S('tags')+1.0+j*.09,.12,2200+150*j) for j in range(6)];cueM(M('kan_a'),S('tags')+.95,Z('hook'),.80,8,.40,.60)
bed('void',S('hook'),Z('hook'),.16,fi=.6,fo=.5);[wv('paper',S('hook')+.5+j*.8,.16,d=.3) for j in range(3)];hit('heart',S('hook')+1.9,.6,d=1.3);hit('heart',S('hook')+3.1,.9,d=1.4);DM(S('hook')+4.90,.55);chime(S('hook')+4.92,(440,660,880),.34);hit('hit',S('hook')+4.90,.45)

air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
# ---- one level per shot, so no place is dead and none shouts over the words
TGT={**{k:-22.5 for k in DUR},**dict(stuck=-20,place=-20.5,open=-22,chomp=-17,inside=-20,spit=-18,king=-18,voice=-21,tooth=-21.5,fear=-20,cute=-20.5,growl=-17.5,bread=-21.5,eat=-19,army=-20,bow=-20,label=-22.5,wait=-24,years=-22.5,shadow=-21.5,alarm=-18.5,truck=-16,suck=-16,catch=-16.5,let=-20.5,hold=-16.5,block=-17.5,job=-18,name=-18,stamp=-15,back=-18,candy=-20.5,vow=-23,hide=-23.5,cry=-22.5,gulp=-18.5,light=-17.5,tags=-21,hook=-22)}
k2=np.ones(N);b_=mus*.75+fx*.8
for s_ in DUR:
    i0,i1=int(ST[s_]*SR),min(N,int((ST[s_]+DUR[s_])*SR));r_=20*np.log10(np.sqrt((b_[i0:i1]**2).mean())+1e-9);k2[i0:i1]=10**(np.clip(TGT[s_]-r_,-9,9)/20)
w_=int(.14*SR);c_=np.cumsum(np.pad(k2,(w_,w_),mode='edge'));k2=((c_[2*w_:]-c_[:-2*w_])/(2*w_))[:N];mus*=k2[:,None];fx*=k2[:,None]
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep08/mix8.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);bd=mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r(bd[s]),1))
for e in E:
    for k,t0 in e[2]:
        i0=int((ST[e[0]]+t0)*SR);i1=i0+int(.8*SR);d_=r(vo[i0:i1]*1.55)-r(bd[i0:i1])
        if d_<7:print('voice close to the bed',e[0],k,round(d_,1))
yy=y;w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest',sorted((v,i/2) for i,v in enumerate(lev))[:6])
z_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep08/mix8.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4');print({e[0]:round(float(20*np.log10(np.sqrt((z_[int(ST[e[0]]*SR):int(Z(e[0])*SR)]**2).mean())+1e-6))) for e in E})
