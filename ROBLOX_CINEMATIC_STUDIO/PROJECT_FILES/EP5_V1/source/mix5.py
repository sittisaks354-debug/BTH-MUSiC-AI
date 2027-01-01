"""EP.5 sound: existing recordings + free voices, the same owned effects and music as EP.1/EP.2, and built taps, hammers, ice and hay."""
import subprocess,numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from edl05 import *
B='/tmp/claude-0/s/924393148190/scratchpad/';src4=open(B+'ep02/mix4.py').read()
VG_={71:1.0,72:1.05,73:1.1,74:1.1,75:1.0,76:1.05,77:1.0,78:1.0,79:1.0,80:1.1,81:1.0,82:1.0,83:1.0,84:1.0,85:.95,86:.95,87:1.0,88:.95,89:.95,90:1.0,91:1.0,92:.62,93:.85,94:1.0,95:1.35,96:1.1}
a=src4[src4.index('SR=48000'):src4.index('# 1. the square')]
cA=a.index('for e in E:');cB=a.index('k_=int(.22*SR)');HEAD=a
exec(HEAD[:cA].replace("i=src.index","i_=src.index").replace('src[i:j]','src[i_:j]').replace('ep02/vf/{k}','ep05/vf/{k}'))
VG=VG_;STONE='done price fee trail thud back wrong half noread voice take nine'.split()
def rev(v,d,w,lo=250,hi=5000):
    x=np.arange(int(d*SR))/SR;ir=flt(rg.standard_normal((len(x),2))*np.exp(-x*6/d)[:,None],'band',[lo,hi]);v=np.concatenate([v,np.zeros((len(x),v.shape[1]))]);return norm(np.stack([fftconvolve(v[:,c%v.shape[1]],ir[:,c])[:len(v)] for c in(0,1)],1),.105)*w
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;d,w=(2.0,.17) if e[0] in STONE else (1.3,.10)
        if k in(81,87):   # the golden ring itself is speaking
            L_=pit(v,.72);v=np.concatenate([v,np.zeros((max(0,len(L_)-len(v)),1))]);v[:len(L_)]+=.55*L_;L2=pit(v,.94);v[:min(len(v),len(L2))]+=.35*L2[:len(v)];d,w=3.0,.40
        if k==92:d,w=1.6,.30;v=.55*flt(v,'low',2200)+.55*v   # the wind takes the words
        if k==93:d,w=3.4,.48   # the word he has said all his life, going round the shaft
        if k==94:d,w=2.6,.26
        if k==95:d,w=3.6,.55   # the first shout of his life
        if k==96:d,w=1.2,.16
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
# 1. the door opens on an abyss. not the hand, the rope
def creak(t,d,g):x=q(d);f=170+60*x/d+25*np.sin(2*np.pi*3.1*x);y=np.sign(np.sin(np.cumsum(f)/SR*2*np.pi))*(rg.random(len(x))>.35);put(fx,fade(norm(st(flt(y[:,None],'band',[350,2600])[:,0])),.05,.1),t,g)
def rope_(t,g):noise(t,.22,700,4200,9,g);creak(t+.02,.28,g*.45)
def crack_(t,g):
    for j in range(7):noise(t+rg.uniform(0,.22),.05,1200,8000,70,g*rg.uniform(.3,1));
    thump(t,g*.7,90,1.2)
def fall_(t,g):whoosh(t,.9,g,120,1500);thump(t,g*.7,48,1.0)
def qq(t,g):pop(t,980,g);pop(t+.10,760,g*.7)
bed('void',0,Z('nine')+.1,.22,fi=.1,fo=.3);wv('wind1',.0,.20,d=3.4,fi=.05,fo=.8);wv('wind2',S('tread'),.22,d=3.4,fi=.5,fo=1.0);wv('wind1',S('gride'),.20,d=3.4,fi=.5,fo=1.0)
cueM(M('open_a'),0,S('goal')+.2,.66,4.2,.02,.15);chime(.02,(1319,1568),.16);rope_(.95,.55);rope_(1.95,.75);boing(2.02,.22);pop(2.05,520,.35);hit('heart',.35,.30,d=.9)
cueM(H,S('goal')+.05,S('tie')+.10,.62,12,.10,.08);chime(S('goal')+.75,(784,1175,1568,1976),.38);wv('gleam',S('goal')+.7,.28,d=1.6);crack_(S('goal')+2.28,.45);fall_(S('goal')+2.36,.55);fall_(S('goal')+2.96,.45)
cueM(M('yes_a'),S('tie')-.02,S('tread')+1.02,.62,4.2,.03,.03);[rope_(S('tie')+x_,.75) for x_ in(.55,1.20,1.85)];[creak(S('tie')+x_+.05,.35,.30) for x_ in(.55,1.20)];squish(S('tie')+1.90,.8,1.9);boing(S('tie')+1.92,.50);[pop(S('tie')+2.0+j*.07,900+150*j,.22) for j in range(4)]
[tap(S('tread')+.12+j*.28,.55) for j in range(4)];tap(S('tread')+1.05,.9);hit('hit',S('tread')+1.06,.45);chime(S('tread')+1.10,(330,392),.30);noise(S('tread')+1.1,.9,120,900,.8,.40);crack_(S('tread')+1.55,.7);hit('riser',S('tread')+1.10,.30,o=.6,d=.9);fall_(S('tread')+1.98,1.0);sweep(S('tread')+2.2,1400,420,.42,.34)
# 2. the rope holds
cueM(M('theme_a'),S('drop')-.02,S('haul')+1.38,.84,17.6,.02,.05);whoosh(S('drop')+.02,.30,.7,200,3000);wv('slam',S('drop')+.28,1.0,d=.8);thump(S('drop')+.30,1.2,54,1.0);creak(S('drop')+.32,.9,.55);noise(S('drop')+.32,.65,400,3200,2.2,.75);whoosh(S('drop')+1.30,1.2,.35,200,1800);[creak(S('drop')+1.35+j*.55,.30,.28) for j in range(2)]
[rope_(S('haul')+.08+j*.40,.60) for j in range(3)];[tap(S('haul')+.25+j*.4,.4) for j in range(3)];thump(S('haul')+1.50,.9,70,1.2);noise(S('haul')+1.5,.3,500,3200,8,.45);whoosh(S('haul')+1.50,.30,.45,700,5000);pop(S('haul')+1.52,340,.5);cueM(M('yes_a'),S('haul')+1.40,S('rule')+.20,.46,12,.03,.10);[pop(S('haul')+2.35+j*.11,560-40*(j%2),.16) for j in range(5)]
tap(S('rule')+.26,.85);chime(S('rule')+.28,(330,392),.30);crack_(S('rule')+.34,.7);fall_(S('rule')+.52,1.1);hit('hit',S('rule')+.53,.6);cueM(D,S('rule')+.15,S('pan')+.1,.58,34,.05,.10);hit('heart',S('rule')+1.1,.55,d=1.9);chime(S('rule')+2.64,(440,660,880),.20)
ting(S('pan')+.28,.30,1500);ting(S('pan')+.50,.45,1250);ting(S('pan')+.74,.95,1180);[ting(S('pan')+.74+x_,.5-.07*j,1180+40*j) for j,x_ in enumerate((.36,.62,.84,1.04,1.22))];noise(S('pan')+1.0,1.5,900,5200,.5,.30);cueM(M('theme_a'),S('pan')+1.33,S('zero')+.10,.84,4.0,.02,.05);steps(S('pan')+1.35,8,.155,.75)
qq(S('zero')+.10,.42);qq(S('zero')+.34,.36);tap(S('zero')+.78,.85);tap(S('zero')+1.10,.85);sweep(S('zero')+1.20,700,180,.30,.30);hit('ding',S('zero')+1.42,.40);chime(S('zero')+1.45,(1047,1319,1568),.30);cueM(M('yes_a'),S('zero')+1.35,S('gride')+.05,.56,4.2,.05,.03);[pop(S('zero')+1.58+j*.08,700+60*j,.26) for j in range(4)]
whoosh(S('offer')+.06,.50,.60,200,2400);thump(S('offer')+.60,.6,90,1.2);[(thump(S('offer')+x_,.55,130,1.5),noise(S('offer')+x_,.06,600,3000,50,.3)) for x_ in(1.60,1.84,2.08)]
# 3. four parcels, one at a time
cueM(M('city_a'),S('gride')-.02,S('dash')+.03,.66,14.0,.03,.02)
def trot(s,a,b,dt,g):[(tap(S(s)+a+j*dt,g),noise(S(s)+a+j*dt,.05,900,4200,60,g*.25)) for j in range(int((b-a)/dt))]
trot('gride',.05,3.3,.26,.60);[thump(S('gride')+.05+j*.26,.35,60,1.0) for j in range(12)];[ting(S('gride')+x_,.20,760) for x_ in(.5,1.3,2.5)];whoosh(S('gride')+1.80,.25,.45,600,4000);pop(S('gride')+2.0,400,.35);[qq(S('gride')+x_,.16) for x_ in(.4,1.1,2.7)]
trot('sride',.05,2.7,.27,.50);creak(S('sride')+.3,.4,.26);creak(S('sride')+1.6,.4,.24);whoosh(S('sride')+1.35,.25,.25,900,6000);[qq(S('sride')+x_,.15) for x_ in(.9,2.1)];chime(S('sride')+.05,(1568,2093),.18)
trot('lride',.05,2.5,.29,.40);noise(S('lride')+.45,.25,1200,6000,8,.25);[drip(S('lride')+x_,.30) for x_ in(.55,1.1,1.9,2.3)];chime(S('lride')+1.25,(880,1175,1568),.26)
trot('aride',.05,3.7,.26,.38);hit('heart',S('aride')+2.2,.60,d=1.5);[(pop(S('aride')+x_,260,.45),chime(S('aride')+x_,(1976+120*j,),.34)) for j,x_ in enumerate((2.45,2.85,3.25))];[qq(S('aride')+x_,.14) for x_ in(.8,1.6)]
cueM(M('theme_a'),S('dash')-.03,S('leap')+1.50,.96,21.6,.02,.02);trot('dash',.02,3.15,.135,.80);hit('hit',S('dash')+.06,.7);noise(S('dash')+.05,3.1,60,700,.15,.85);[(crack_(S('dash')+.15+j*.38,.55),fall_(S('dash')+.28+j*.38,.75)) for j in range(8)]
trot('leap',.02,.60,.135,.85);[fall_(S('leap')+x_,.8) for x_ in(.12,.38,.62)];whoosh(S('leap')+.62,.95,.75,150,2200);hit('riser',S('leap')+.55,.40,o=.6,d=.9);wv('slam',S('leap')+1.48,1.0,d=.8);thump(S('leap')+1.50,1.1,56,1.1);noise(S('leap')+1.52,.9,400,3600,2.4,.75);chime(S('leap')+2.2,(784,1175,1568),.30)
# 4. the price
cueM(M('yes_a'),S('done')-.25,S('price')+.10,.66,10,.15,.05);tap(S('done')+.28,.6);hit('ding',S('done')+.30,.35);[pop(S('done')+1.95+j*.10,520+110*(j%4),.28) for j in range(12)];chime(S('done')+2.12,(1047,1319,1568,2093),.34)
noise(S('price')+.05,1.1,90,700,.3,.80);sweep(S('price')+.1,110,420,.85,.45);[thump(S('price')+.1+j*.14,.4,46,1.0) for j in range(6)];wv('boom',S('price')+.95,1.0,d=2.0,fo=.9);chime(S('price')+.98,(294,440,587),.45);cueM(D,S('price')+.90,S('fee')+.35,.60,34,.05,.20);hit('heart',S('price')+2.1,.60,d=1.0)
cueM(H,S('fee')+.15,S('fee')+2.55,.46,30,.2,.35);hit('heart',S('fee')+2.7,.65,d=.9);wv('wind2',S('fee')+2.5,.30,d=1.6,fi=.2,fo=.5)
cueM(D,S('trail')+.05,S('thud')+.35,.74,8,.15,.10);creak(S('trail')+.3,.8,.20);hit('hit',S('trail')+1.10,.42);hit('heart',S('trail')+.8,.75,d=1.1);hit('riser',S('trail')+1.5,.34,o=.7,d=1.1);ting(S('trail')+2.72,.55,2900);wv('glass',S('trail')+2.74,.30,o=.2,d=.6,hp=1800);hit('heart',S('trail')+2.0,.85,d=1.5)
whoosh(S('thud')+.42,.20,.4,150,1200);wv('slam',S('thud')+.60,1.1,d=.9);thump(S('thud')+.62,1.3,44,.9);ting(S('thud')+.63,.60,820);noise(S('thud')+.64,.6,300,2600,4,.55);wv('boom',S('thud')+.62,.7,d=1.6,fo=.8)
cueM(M('mom_a'),S('thud')+1.0,S('half')+2.6,.50,6,.5,.25);whoosh(S('back')+.02,.45,.28,500,4000);drip(S('back')+1.9,.25);hit('heart',S('back')+1.9,.45,d=.8);hit('heart',S('wrong')+1.9,.45,d=.6)
steps(S('half')+.45,1,.3,.55);hit('heart',S('half')+.5,.60,d=1.1);whoosh(S('half')+1.35,.35,.30,500,4000);[drip(S('half')+x_,.35) for x_ in(.8,1.4,2.1)]
noise(S('noread')+.15,1.7,50,520,.2,1.0);[thump(S('noread')+.18+j*.12,.5,44,1.0) for j in range(13)];crack_(S('noread')+.35,.6);[qq(S('noread')+x_,.45) for x_ in(.42,.78,1.14,1.45)];sweep(S('noread')+1.85,520,120,.45,.45);cueM(D,S('noread')+.05,S('take')+.40,.58,46,.05,.30);hit('hit',S('noread')+.16,.55)
wv('boom',S('voice')+.10,.85,d=2.2,fo=1.0);chime(S('voice')+.16,(294,440,587),.40);whoosh(S('voice')+2.25,.35,.25,400,3000);hit('heart',S('voice')+2.5,.85,d=1.1)
# 5. the hand
cueM(H,S('take')-.05,S('nine')+.50,.60,30,.15,.03);steps(S('take')+.10,2,.42,.55);noise(S('take')+1.64,.14,500,2600,22,.35);chime(S('take')+1.68,(784,988,1175,1568),.34);hit('heart',S('take')+2.3,.50,d=1.0)
tap(S('nine')+.52,1.0);hit('hit',S('nine')+.53,.95);crack_(S('nine')+.66,1.0);noise(S('nine')+.55,1.0,50,600,.2,1.0);hit('riser',S('nine')+.50,.55,o=.3,d=1.05);wv('boom',S('nine')+1.48,1.1,d=1.6,fo=.6);fall_(S('nine')+1.50,1.2)
bed('void',S('catch')-.1,Z('letgo')+.3,.46,fi=.05,fo=.3);rope_(S('catch')+.02,.6);hit('hit',S('catch')+.02,.95);thump(S('catch')+.03,1.1,58,1.1);[fall_(S('catch')+x_,.55) for x_ in(.15,.55,1.0)];cueM(D,S('catch')+.1,S('ask')+.6,.70,20,.05,.50);wv('paper',S('catch')+1.5,.60,d=.9);hit('heart',S('catch')+1.5,.85,d=1.2)
wv('wind1',S('ask')+.1,.30,d=3.4,fi=.6,fo=1.0);cueM(M('mom_a'),S('ask')+.3,S('squeeze')+.25,.56,14,.6,.20);hit('heart',S('ask')+1.6,.50,d=.7);drip(S('thanks')+1.4,.30);drip(S('thanks')+3.9,.30)
[(pop(S('squeeze')+x_,240,.60),chime(S('squeeze')+x_,(1976+120*j,),.44),hit('heart',S('squeeze')+x_,.55,d=.4)) for j,x_ in enumerate((.34,.80,1.26))];wv('wind2',S('squeeze')+1.3,.70,d=3.2,fi=.6,fo=.6);noise(S('squeeze')+1.6,2.4,250,2200,.12,.55);hit('riser',S('squeeze')+2.9,.45,o=.4,d=1.3)
[pop(S('letgo')+.27+j*.22,420-60*j,.55) for j in range(4)];wv('growl',S('letgo')+1.10,.0,d=.3);hit('hit',S('letgo')+1.14,.8);whoosh(S('letgo')+1.16,1.5,.95,120,1600);sweep(S('letgo')+1.2,620,110,1.3,.45)
# 6. the long fall: one held breath, then the shout
bed('void',S('fall')-.2,S('land')+.42,.62,fi=.3,fo=.05);cueM(M('mom_a'),S('fall')+.3,S('why')+2.2,.62,24,.8,.8);[whoosh(S('fall')+x_,1.5,.34,150,1300) for x_ in(.0,1.4,2.8)];[chime(S('fall')+.95+j*.24,(523+40*(j%5),),.10) for j in range(13)]
[whoosh(S('why')+x_,1.4,.32,150,1300) for x_ in(.0,1.5,3.0)];cueM(D,S('why')+2.1,S('shout')+.78,.66,40,.5,.02);hit('riser',S('why')+3.2,.60,o=.0,d=1.9);[hit('heart',S('why')+x_,.7,d=.6) for x_ in(2.6,3.3,3.9)];[thump(S('shout')+.1+j*.16,.5+.08*j,52,1.0) for j in range(4)]
wv('boom',S('shout')+.80,1.3,d=2.0,fo=.8);hit('hit',S('shout')+.80,1.2);hit('thunder',S('shout')+.81,.45);wv('glass',S('shout')+.82,.80,o=.2,d=1.0,hp=900);glass(S('shout')+.84,.55);[pop(S('shout')+1.0+j*.07,1600-60*j,.20) for j in range(14)];cueM(M('theme_a'),S('shout')+.86,S('land')+.30,.66,25.6,.02,.10)
# 7. the bottom
puff(S('land')+.42,1.3);thump(S('land')+.43,1.2,60,1.1);hay_(S('land')+.44,.9);squish(S('land')+.46,.5,.6);[pop(S('land')+.75+j*.13,500-30*j,.20) for j in range(6)];[tap(S('land')+.9+j*.21,.3) for j in range(4)];bed('void',S('land')+.5,Z('ting'),.40,fi=.5,fo=.8)
cueM(D,S('land')+1.0,S('ting')+.48,.64,40,.5,.04);[(pop(S('eyes')+.37+j*.15,300-9*j,.40),ting(S('eyes')+.38+j*.15,.10,700-20*j)) for j in range(12)];wv('growl',S('eyes')+1.1,.50,d=1.3,pit_=.8);hit('heart',S('eyes')+.9,.85,d=2.0);noise(S('eyes')+2.0,.5,400,2400,3,.20)
chime(S('ting')+.50,(1319,1760,2637),.60);hit('ding',S('ting')+.50,.75);wv('gleam',S('ting')+.5,.35,d=1.5);cueM(M('open_a'),S('ting')+.60,Z('ting'),.66,4.2,.10,.9);chime(S('ting')+2.90,(1047,1319,1568),.30);hit('hit',S('ting')+2.86,.40);wv('growl',S('ting')+3.5,.30,d=1.1,pit_=.7)
air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
# ---- one level per shot, so no place is dead and none shouts over the words
TGT={**{k:-22.5 for k in DUR},**dict(rope=-22.5,goal=-22,tie=-20.5,tread=-20,drop=-17,haul=-20.5,rule=-21,pan=-19,zero=-21,offer=-21.5,gride=-21,sride=-22,lride=-23,aride=-22.5,dash=-16,leap=-16.5,done=-21,price=-20,fee=-24,trail=-20.5,thud=-20.5,back=-24,wrong=-25,half=-21.5,noread=-18.5,voice=-21.5,take=-21.5,nine=-16.5,catch=-18,ask=-24,thanks=-24.5,squeeze=-20,letgo=-18,fall=-21,why=-22,shout=-16.5,land=-18.5,eyes=-19.5,ting=-20)}
k2=np.ones(N);b_=mus*.75+fx*.8
for s_ in DUR:
    i0,i1=int(ST[s_]*SR),min(N,int((ST[s_]+DUR[s_])*SR));r_=20*np.log10(np.sqrt((b_[i0:i1]**2).mean())+1e-9);k2[i0:i1]=10**(np.clip(TGT[s_]-r_,-9,9)/20)
w_=int(.14*SR);c_=np.cumsum(np.pad(k2,(w_,w_),mode='edge'));k2=((c_[2*w_:]-c_[:-2*w_])/(2*w_))[:N];mus*=k2[:,None];fx*=k2[:,None]
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep05/mix5.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);bd=mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r(bd[s]),1))
for e in E:
    for k,t0 in e[2]:
        i0=int((ST[e[0]]+t0)*SR);i1=i0+int(.8*SR);d_=r(vo[i0:i1]*1.55)-r(bd[i0:i1])
        if d_<7:print('voice close to the bed',e[0],k,round(d_,1))
yy=y;w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest',sorted((v,i/2) for i,v in enumerate(lev))[:6])
z_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep05/mix5.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4');print({e[0]:round(float(20*np.log10(np.sqrt((z_[int(ST[e[0]]*SR):int(Z(e[0])*SR)]**2).mean())+1e-6))) for e in E})
