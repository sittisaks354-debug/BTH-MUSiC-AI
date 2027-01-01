"""EP.6 sound: existing recordings + free voices, the same owned effects and music as EP.1/EP.2, and built taps, hammers, ice and hay."""
import subprocess,numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from edl06 import *
B='/tmp/claude-0/s/924393148190/scratchpad/';src4=open(B+'ep02/mix4.py').read()
VG_={97:1.05,98:1.0,99:.95,100:1.1,101:1.15,102:1.05,103:1.1,104:1.05,105:1.15,106:1.05,107:1.2,108:1.2,109:1.25,110:1.1,111:1.0,112:1.2,113:.95,114:1.05,115:.92,116:1.0,117:.95,118:1.0}
a=src4[src4.index('SR=48000'):src4.index('# 1. the square')]
cA=a.index('for e in E:');cB=a.index('k_=int(.22*SR)');HEAD=a
exec(HEAD[:cA].replace("i=src.index","i_=src.index").replace('src[i:j]','src[i_:j]').replace('ep02/vf/{k}','ep06/vf/{k}'))
VG=VG_;STONE='dead here sniff choose hug'.split()
def rev(v,d,w,lo=250,hi=5000):
    x=np.arange(int(d*SR))/SR;ir=flt(rg.standard_normal((len(x),2))*np.exp(-x*6/d)[:,None],'band',[lo,hi]);v=np.concatenate([v,np.zeros((len(x),v.shape[1]))]);return norm(np.stack([fftconvolve(v[:,c%v.shape[1]],ir[:,c])[:len(v)] for c in(0,1)],1),.105)*w
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;d,w=(2.0,.17) if e[0] in STONE else (1.3,.10)
        if k in(97,104,106,114,116,118):   # the voice inside the phone: a little thinner, a little sparkle
            v=.80*flt(v,'band',[260,7000])+.30*v;d,w=.7,.10
        if k in(116,117,118):d,w=2.8,.26   # time has stopped, the air rings
        if k==109:d,w=2.2,.26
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
bed('void',0,Z('dead'),.20,fi=.1,fo=.3);wv('wind1',.0,.22,d=3.4,fi=.05,fo=.8);[wv('wind2' if i%2 else 'wind1',S(k),.20,d=3.4,fi=.5,fo=1.0) for i,k in enumerate(('howl','names','lick','blind','shoe','sweep'))]
# 1. something is on its way
cueM(M('yes_a'),0,S('who')+1.60,.66,4.2,.02,.06);dingd(.12,.50);hit('ding',.12,.40);pop(.55,900,.35);[pop(1.05+j*.16,1200+90*(j%3),.10) for j in range(8)];chat(.4,.10,5);whoosh(1.78,.3,.25,400,3000);hit('heart',2.4,.45,d=1.0);qq(2.05,.30)
chime(S('who')+1.58,(440,660,880),.30);hit('hit',S('who')+1.72,.45);cueM(D,S('who')+1.55,S('lamp')+.55,.66,30,.03,.10);noise(S('who')+1.75,1.2,40,420,.6,.70);hit('heart',S('who')+2.2,.75,d=.95);chat(S('who')+.2,.10,4)
x=q(1.75);e_=np.minimum(1,x/.18)*np.minimum(1,(1.75-x)/.5);f_=170+150*np.minimum(1,x/.45)-40*np.maximum(0,(x-1.1)/.65)+5*np.sin(2*np.pi*5.5*x);put(fx,norm(st(flt((np.sin(np.cumsum(f_)/SR*2*np.pi)+.5*np.sin(2*np.cumsum(f_)/SR*2*np.pi)+.22*np.sin(3*np.cumsum(f_)/SR*2*np.pi))[:,None]*e_[:,None],'low',2600)[:,0])),S('howl')+.45,1.05);noise(S('howl')+.5,1.7,120,900,.5,.45);[pop(S('howl')+.55+j*.05,800-40*j,.28) for j in range(10)];[creak(S('howl')+.6+j*.3,.2,.12) for j in range(4)]
[tap(S('lamp')+.15+j*.13,.35) for j in range(4)];noise(S('lamp')+.70,.35,900,7000,8,.55);chime(S('lamp')+.74,(784,1175,1568),.36);puff(S('lamp')+.72,.5);cueM(M('mom_a'),S('lamp')+.60,S('names')+1.45,.62,6,.15,.10);wv('gleam',S('lamp')+1.5,.35,d=1.4);chat(S('lamp')+1.7,.16,7);whoosh(S('lamp')+1.46,.5,.3,300,2600)
[wv('paper',S('names')+x_,.35,d=.5) for x_ in(.10,.70)];squish(S('names')+1.40,.3,2.4);ting(S('names')+.3,.12,2900);ting(S('names')+.9,.10,2600);drip(S('names')+2.0,.20)
BX=[1319,1568,1760,2093,1760,1568,1319,1175];[bell(S('music')+.05+j*.20,BX[j],.34,1.4) for j in range(8)];[bell(S('music')+.05+j*.20,BX[j]/2,.14,1.2) for j in range(0,8,2)];tap(S('music')+1.66,.5);ting(S('music')+1.70,.22,930);sweep(S('music')+1.68,900,300,.35,.25);[bell(S('music')+2.15+j*.24,BX[j+1],.22,1.2) for j in range(4)]
# 2. it eats names
[bell(S('lick')+.05+j*.24,BX[(j+2)%8],.18,1.0) for j in range(3)];pop(S('lick')+.15,500,.4);chat(S('lick')+.2,.18,5);[lickk(S('lick')+x_,.8) for x_ in(.58,.98,1.72,2.06,2.40)];cueM(D,S('lick')+1.50,S('blind')+.10,.60,22,.05,.10);[sweep(S('lick')+x_,1600,500,.14,.20) for x_ in(1.85,2.18,2.52)];hit('heart',S('lick')+2.3,.55,d=.6)
noise(S('eat')+.20,1.0,900,6000,2.5,.55);[pop(S('eat')+.2+j*.11,900-70*j,.26) for j in range(8)];sweep(S('eat')+.2,700,140,.9,.30);hit('hit',S('eat')+.55,.40);wv('swallow',S('eat')+1.05,.7,d=.6);pop(S('eat')+1.5,320,.3)
[noise(S('blind')+.15+j*.30,.14,500,3800,16,.42) for j in range(4)];hit('heart',S('blind')+.1,.60,d=1.4);qq(S('blind')+.70,.40);qq(S('blind')+1.62,.45);[pop(S('blind')+x_,620,.40) for x_ in(1.68,1.96)];boing(S('blind')+2.26,.25);cueM(M('sort_a'),S('blind')+1.50,S('all')+.28,.56,8,.06,.05)
lickk(S('pack')+.28,.8);lickk(S('pack')+.75,.8);whoosh(S('pack')+1.24,.22,.6,500,5000);hit('hit',S('pack')+1.28,.5);pop(S('pack')+1.34,1300,.5);sweep(S('pack')+1.36,800,1700,.20,.35);tap(S('pack')+1.9,.6);chat(S('pack')+1.5,.20,4)
[pop(S('all')+.32+.045*j,500+45*(j%7),.34) for j in range(20)];hit('hit',S('all')+.46,.8);cueM(D,S('all')+.30,S('flee')+.12,.80,38,.02,.08);hit('heart',S('all')+.9,.9,d=1.4);wolf_(S('all')+1.1,.35,1.3,1.1)
# 3. run. no. go back for one shoe
cueM(M('theme_a'),S('flee')-.02,S('flee')+1.86,.88,17.6,.02,.05);steps(S('flee')+.05,11,.165,.80);chat(S('flee')+.2,.22,10);noise(S('flee')+1.80,.40,500,3200,8,.50);hit('heart',S('flee')+2.1,.60,d=1.2);cueM(H,S('flee')+1.95,S('shoe')+.10,.44,20,.3,.1)
chat(S('shoe')+.2,.20,7);[tap(S('shoe')+.1+j*.17,.25) for j in range(7)];lickk(S('shoe')+1.0,.6);lickk(S('shoe')+1.4,.6);cueM(M('mom_a'),S('shoe')+1.66,S('mine')+.06,.56,18,.12,.05);hit('heart',S('shoe')+1.9,.55,d=1.2)
cueM(M('sort_a'),S('mine')-.02,S('mine')+1.62,.66,22,.02,.03);[creak(S('mine')+.05+j*.36,.30,.45) for j in range(4)];[noise(S('mine')+.2+j*.36,.14,300,2200,18,.30) for j in range(4)];hit('hit',S('mine')+1.60,.9);boing(S('mine')+1.62,.55);whoosh(S('mine')+1.6,.35,.6,500,5000);chime(S('mine')+1.72,(784,988,1175,1568),.40);cueM(M('city_a'),S('mine')+1.70,S('near')+.02,.72,14,.04,.05)
[wv('paper',S('sweep')+.05+j*.28,.50,d=.4,pit_=1+.05*(j%3)) for j in range(9)];[pop(S('sweep')+.20+j*.12,620+45*(j%9),.26) for j in range(19)];steps(S('sweep')+.1,2,.9,.4);tap(S('sweep')+2.46,1.0);hit('ding',S('sweep')+2.50,.45);chime(S('sweep')+2.50,(1047,1319,1568,2093),.34)
dingd(S('near')+.05,.50);boing(S('near')+.05,.35);pop(S('near')+.10,760,.45);cueM(M('yes_a'),S('near')+.02,S('nope')+1.00,.60,12,.04,.04);hit('hit',S('near')+1.95,.5);qq(S('near')+2.0,.3)
[pop(S('nope')+x_,1100+200*j,.34) for j,x_ in enumerate((.28,.52,.76))];noise(S('nope')+1.02,1.2,40,460,.4,.95);cueM(D,S('nope')+1.00,S('wolf')+.30,.74,40,.04,.06);hit('heart',S('nope')+1.2,.9,d=.95);hit('riser',S('nope')+1.1,.42,o=.5,d=1.1);wolf_(S('nope')+1.5,.50,.6,.8)
wv('slam',S('wolf')+.42,1.0,d=.9,pit_=.8);thump(S('wolf')+.44,1.3,42,1.0);[fall_(S('wolf')+x_,.4) for x_ in(.5,.75,1.0)];[ting(S('wolf')+.6+j*.13,.20,800+90*j) for j in range(5)];roar(S('wolf')+1.50,1.35);hit('thunder',S('wolf')+1.52,.50);wv('boom',S('wolf')+1.5,.9,d=1.3,fo=.5)
# 4. the trunk called boss
cueM(M('theme_a'),S('case')-.03,S('end')+.60,.98,21.6,.02,.03);steps(S('case')+.02,4,.155,.9);roll_('case',.0,2.6,.42);whoosh(S('case')+.50,.45,.6,300,3000);tap(S('case')+.88,1.1);thump(S('case')+.89,.9,70,1.1);creak(S('case')+.92,.35,.35)
PW=lambda s,a=0,b=None,g=.62:paws(S(s)+a,S(s)+(b or DUR[s]),.26,g)
PW('case',.9);roll_('slide',0,3.2,.48);PW('slide',0,3.2,.72);whoosh(S('slide')+.1,1.6,.35,200,2600);whoosh(S('slide')+1.5,1.6,.35,200,2600);tap(S('slide')+.95,.9);wolf_(S('slide')+1.65,.75,.8,1.0);wv('slam',S('slide')+2.24,1.0,d=.6);tap(S('slide')+2.24,1.3);chat(S('slide')+.3,.2,10)
roll_('lean',0,3.0,.48);[(whoosh(S('lean')+a_-.28,.42,.85,300,4200),noise(S('lean')+a_-.1,.35,500,3000,6,.45)) for a_ in(.95,1.75,2.50)];[(thump(S('lean')+a_+.35+j*.10,.7,110,1.5),pop(S('lean')+a_+.36+j*.10,500+90*j,.40)) for a_ in(.95,1.75,2.35) for j in range(3)];chat(S('lean')+.2,.25,12)
roll_('lost',0,2.8,.44);PW('lost',0,2.8,.55);tap(S('lost')+.12,.8);sweep(S('lost')+.30,500,1500,.45,.45);[whoosh(S('lost')+.5+j*.28,.22,.35,700,5000) for j in range(5)];sweep(S('lost')+1.2,1500,500,.70,.40);squish(S('lost')+1.95,.5,1.6);pop(S('lost')+1.96,300,.7);chime(S('lost')+2.05,(1047,1568,2093),.38)
roll_('end',0,1.62,.50);PW('end',0,1.5,.70);hit('hit',S('end')+.58,.8);noise(S('end')+.6,.9,700,4200,2.5,.5);cueM(D,S('end')+.55,S('glide')+.45,.70,42,.02,.03);whoosh(S('end')+1.60,.9,.95,150,2000);sweep(S('end')+1.64,900,300,.65,.35);wolf_(S('end')+1.0,.5,.8,.9)
whoosh(S('glide')+.02,.45,.8,150,1800);puff(S('glide')+.44,1.3);thump(S('glide')+.45,1.0,90,1.2);noise(S('glide')+.45,.4,300,2600,8,.7);boing(S('glide')+.50,.35);cueM(M('mom_a'),S('glide')+.46,S('rain')+.10,.80,24,.03,.06);chime(S('glide')+.56,(784,988,1175,1568),.40);wv('wind1',S('glide')+.5,.45,d=2.6,fi=.3,fo=.4);[ting(S('glide')+1.0+j*.31,.08,2400+200*(j%3)) for j in range(6)]
cueM(M('sort_a'),S('rain')-.02,S('rain')+1.12,.62,22,.02,.04);[sweep(S('rain')+.35+j*.078,1300-30*j,300,.42,.20) for j in range(16)];[pop(S('rain')+.4+j*.10,900-25*j,.22) for j in range(12)];PW('rain',0,1.2,.75);roar(S('rain')+1.15,.95,.9);whoosh(S('rain')+1.24,1.2,1.0,90,1300);hit('hit',S('rain')+1.24,.7)
# 5. a blind alley
cueM(M('theme_a'),S('wheel')-.03,S('dead')+.55,.92,8.0,.03,.10);roll_('wheel',0,3.2,.40);tap(S('wheel')+.05,1.2);thump(S('wheel')+.06,1.0,64,1.1);pop(S('wheel')+.62,1500,.7);ting(S('wheel')+.64,.6,1500);[tap(S('wheel')+.9+j*.24,.5-.08*j) for j in range(5)];creak(S('wheel')+.7,.8,.40);[tap(S('wheel')+1.35+j*.35,.35) for j in range(4)];wv('slam',S('wheel')+1.92,1.1,d=.8,pit_=.8);thump(S('wheel')+1.94,1.3,42,1.0);PW('wheel',2.1,3.2,.7)
roll_('decoy',0,1.5,.40);whoosh(S('decoy')+.60,.40,.8,300,4500);[whoosh(S('decoy')+.95+j*.25,.2,.30,700,5000) for j in range(4)];tap(S('decoy')+2.35,1.0);thump(S('decoy')+2.36,.7,120,1.2);chat(S('decoy')+1.55,.35,16);[tap(S('decoy')+1.6+j*.07,.30) for j in range(18)];qq(S('decoy')+1.90,.45);[noise(S('decoy')+1.7+j*.22,.12,400,3000,18,.40) for j in range(3)];wolf_(S('decoy')+2.5,.55,.7,.6)
roll_('turn',0,1.7,.50);x=q(1.25);put(fx,fade(norm(st(flt((np.sign(np.sin(np.cumsum(1900-420*x+60*np.sin(2*np.pi*31*x))/SR*2*np.pi))*.5+rg.standard_normal(len(x))*.4)[:,None],'band',[900,5200])[:,0])),.05,.35),S('turn')+.38,.62);[noise(S('turn')+.45+j*.13,.10,2500,9000,30,.35) for j in range(8)];thump(S('turn')+1.72,.9,80,1.1);tap(S('turn')+1.72,1.0);ting(S('turn')+1.76,.35,1100)
steps(S('dead')+.05,3,.26,.75);hit('hit',S('dead')+.75,.75);wv('boom',S('dead')+.72,.55,d=1.4,fo=.7);cueM(D,S('dead')+.60,S('hug')+.60,.66,24,.10,.60);hit('heart',S('dead')+1.5,.75,d=1.4);[drip(S('dead')+x_,.25) for x_ in(1.35,2.5)]
dingd(S('here')+.16,.50);pop(S('here')+.2,760,.45);boing(S('here')+.22,.25);noise(S('here')+1.15,2.0,40,420,.25,.85);[(thump(S('here')+x_,1.1,44,.9),noise(S('here')+x_,.2,200,1500,14,.45)) for x_ in(1.32,1.93,2.52,3.10)];wolf_(S('here')+2.0,.75,.65,1.2);hit('heart',S('here')+1.5,.9,d=1.7)
[noise(S('sniff')+.25+j*.37,.20,350,3200,11,.75) for j in range(2)];noise(S('sniff')+.74,.65,150,2400,3.2,1.0);hit('heart',S('sniff')+.0,.80,d=1.5);qq(S('sniff')+.72,.30);[noise(S('sniff')+1.6+j*.24,.14,350,3200,15,.70) for j in range(4)];wolf_(S('sniff')+2.15,.85,.65,.85);[drip(S('sniff')+x_,.35) for x_ in(2.4,2.75)]
bed('void',S('choose'),Z('claw'),.28,fi=.4,fo=.05);wolf_(S('choose')+.2,.30,.55,1.3);tap(S('choose')+.75,.5);[wv('paper',S('choose')+x_,.30,d=.5) for x_ in(.5,1.9)];whoosh(S('choose')+.80,.6,.18,500,4000);cueM(M('mom_a'),S('choose')+1.75,S('hug')+2.95,.62,24,.25,.25);hit('heart',S('choose')+1.9,.50,d=1.3);creak(S('choose')+2.75,.25,.20)
noise(S('hug')+.10,.35,300,2400,8,.45);[wv('paper',S('hug')+x_,.28,d=.5) for x_ in(.15,)];wolf_(S('hug')+1.75,.85,.62,1.4);hit('riser',S('hug')+2.3,.55,o=.2,d=1.25);hit('heart',S('hug')+2.4,.9,d=1.2)
roar(S('claw')+.02,1.10,.78);hit('riser',S('claw')+.1,.55,o=.1,d=1.0);whoosh(S('claw')+.95,.48,1.3,200,5200);[sweep(S('claw')+1.05+j*.02,3200-300*j,900,.34,.30) for j in range(4)];hit('hit',S('claw')+1.42,1.2);wv('boom',S('claw')+1.43,1.0,d=.75,fo=.25);x=q(.42);put(fx,fade(norm(st(np.sin(np.cumsum(520*np.exp(-x*6)+30)/SR*2*np.pi))),.005,.12),S('claw')+1.46,.55)
# 6. the button
def still_(a,b,g):   # the sound of nothing moving: one glass note, very far away
    d=b-a;x=q(d);y=sum(np.sin(2*np.pi*f*x+p)*a_*(1+.3*np.sin(2*np.pi*.23*x+p)) for f,a_,p in((329.6,.7,0),(493.9,.6,1),(659.3,.45,2),(987.8,.3,3),(1318.5,.16,4)));put(fx,fade(norm(st(y)),.5,.25),a,g)
still_(S('still')-.05,S('press')+2.42,.30);wv('glass',S('still')+.02,.25,o=.2,d=.7,hp=2600);[bell(S('still')+.45+j*.62,(1976,1568,2349)[j],.10,2.2) for j in range(3)];hit('heart',S('still')+1.5,.70,d=1.4);whoosh(S('still')+1.62,.4,.2,700,5000)
dingd(S('ask')+.12,.55);pop(S('ask')+.15,760,.35);chime(S('ask')+1.84,(523,784,1047,1568),.42);whoosh(S('ask')+1.80,.35,.35,400,4000);wv('gleam',S('ask')+1.82,.40,d=1.5);cueM(M('open_a'),S('ask')+1.80,S('press')+.40,.50,6.0,.3,.6);tap(S('ask')+2.5,.3)
hit('heart',S('can')+.2,.55,d=1.9);drip(S('can')+2.3,.30);chime(S('always')+.20,(1319,1760),.16);drip(S('always')+2.9,.36);drip(S('always')+3.7,.30);hit('heart',S('always')+2.3,.55,d=1.6)
hit('heart',S('press')+.1,.95,d=1.6);hit('riser',S('press')+.55,.60,o=.2,d=1.2);tap(S('press')+1.72,1.3);hit('ding',S('press')+1.74,.90);dingd(S('press')+1.76,.70);whoosh(S('press')+1.80,.65,.55,200,5000);sweep(S('press')+1.85,200,1400,.58,.40)
wv('boom',S('press')+2.42,1.3,d=2.2,fo=1.0);hit('hit',S('press')+2.43,1.2);hit('thunder',S('press')+2.44,.35);chime(S('press')+2.46,(784,988,1175,1568,2349),.60);cueM(M('theme_a'),S('press')+2.44,Z('press'),1.0,25.6,.02,.55);chime(S('press')+3.48,(1047,1319,1568),.30);[pop(S('press')+2.6+j*.09,1000+90*j,.20) for j in range(12)];wv('gleam',S('press')+2.5,.45,d=1.6)

air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
# ---- one level per shot, so no place is dead and none shouts over the words
TGT={**{k:-22.5 for k in DUR},**dict(parcel=-21.5,who=-21.5,howl=-18.5,lamp=-21.5,names=-22.5,music=-22,lick=-21,eat=-20.5,blind=-21,pack=-20,all=-18.5,flee=-19.5,shoe=-21.5,mine=-20,sweep=-20.5,near=-21,nope=-20.5,wolf=-15.5,case=-18,slide=-16,lean=-17.5,lost=-17.5,end=-17.5,glide=-19.5,rain=-16.5,wheel=-18,decoy=-18.5,turn=-17,dead=-20.5,here=-19.5,sniff=-19.5,choose=-22.5,hug=-22,claw=-15.5,still=-24,ask=-22.5,can=-24,always=-24,press=-17.5)}
k2=np.ones(N);b_=mus*.75+fx*.8
for s_ in DUR:
    i0,i1=int(ST[s_]*SR),min(N,int((ST[s_]+DUR[s_])*SR));r_=20*np.log10(np.sqrt((b_[i0:i1]**2).mean())+1e-9);k2[i0:i1]=10**(np.clip(TGT[s_]-r_,-9,9)/20)
w_=int(.14*SR);c_=np.cumsum(np.pad(k2,(w_,w_),mode='edge'));k2=((c_[2*w_:]-c_[:-2*w_])/(2*w_))[:N];mus*=k2[:,None];fx*=k2[:,None]
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep06/mix6.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);bd=mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r(bd[s]),1))
for e in E:
    for k,t0 in e[2]:
        i0=int((ST[e[0]]+t0)*SR);i1=i0+int(.8*SR);d_=r(vo[i0:i1]*1.55)-r(bd[i0:i1])
        if d_<7:print('voice close to the bed',e[0],k,round(d_,1))
yy=y;w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest',sorted((v,i/2) for i,v in enumerate(lev))[:6])
z_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep06/mix6.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4');print({e[0]:round(float(20*np.log10(np.sqrt((z_[int(ST[e[0]]*SR):int(Z(e[0])*SR)]**2).mean())+1e-6))) for e in E})
