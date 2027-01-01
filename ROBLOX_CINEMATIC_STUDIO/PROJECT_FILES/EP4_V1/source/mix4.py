"""EP.4 sound: existing recordings + free voices, the same owned effects and music as EP.1/EP.2, and built taps, hammers, ice and hay."""
import subprocess,numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from edl4 import *
B='/tmp/claude-0/s/924393148190/scratchpad/';src4=open(B+'ep02/mix4.py').read()
VG_={51:1.0,52:1.0,53:1.1,54:1.25,55:1.05,56:1.0,57:1.05,58:.9,59:.9,60:.95,61:.95,62:.95,63:1.1,13:.95,18:.9,24:1.1,25:1.25,27:1.0}
a=src4[src4.index('SR=48000'):src4.index('# 1. the square')]
cA=a.index('for e in E:');cB=a.index('k_=int(.22*SR)');HEAD=a
exec(HEAD[:cA].replace("i=src.index","i_=src.index").replace('src[i:j]','src[i_:j]').replace('ep02/vf/{k}','ep04/vf/{k}'))
VG=VG_;STONE='gate nine count hook note door open step hand'.split()
def rev(v,d,w,lo=250,hi=5000):
    x=np.arange(int(d*SR))/SR;ir=flt(rg.standard_normal((len(x),2))*np.exp(-x*6/d)[:,None],'band',[lo,hi]);v=np.concatenate([v,np.zeros((len(x),v.shape[1]))]);return norm(np.stack([fftconvolve(v[:,c%v.shape[1]],ir[:,c])[:len(v)] for c in(0,1)],1),.105)*w
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;d,w=(2.0,.17) if e[0] in STONE else (1.3,.10)
        if k==54:   # shouting from inside the jelly: dull and wobbling, the words still clear
            m=np.arange(len(v))/SR;v=.55*flt(v,'low',1500)+.55*v;v=v*(1+.22*np.sin(2*np.pi*9*m))[:,None];d,w=.5,.20
        if k==62:   # the stone itself is speaking
            L_=pit(v,.72);v=np.concatenate([v,np.zeros((max(0,len(L_)-len(v)),1))]);v[:len(L_)]+=.9*L_;L2=pit(v,.94);v[:min(len(v),len(L2))]+=.4*L2[:len(v)];d,w=3.2,.50
        if k==25:   # the one word that opens it
            L_=pit(v,.75);v=np.concatenate([v,np.zeros((max(0,len(L_)-len(v)),1))]);v[:len(L_)]+=.30*L_;d,w=3.0,.42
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
# 1. the glowing forest: everything heavy goes to the porter, a wish, and the lights begin to go out
def blink_(t,g,f=900):sweep(t,f,f*.45,.22,g);pop(t,f*.6,g*.6)
def count_(t,n,dt,g,f=1500,up=-1):[pop(t+j*dt,f+up*j*45,g) for j in range(n)]
def plop(t,g,f=1.0):squish(t,g,f);thump(t,g*.35,120,1.4)
bed('void',0,Z('lastrun')+.3,.16,fi=.1,fo=.8);[drip(x_,.10+.05*(i_%3)) for i_,x_ in enumerate(np.arange(.3,TOTAL-6,3.7))]
cueM(M('open_a'),0,S('goal')+.15,.80,4.2,.02,.10);whoosh(S('load')+.40,.55,.55,200,2600);chime(S('load')+.02,(1319,1568),.16);wv('slam',S('load')+.97,1.0,d=.8);thump(S('load')+1.0,1.1,58,1.1);ting(S('load')+1.01,.55,1180);chain(S('load')+1.05,.8,.55);noise(S('load')+1.75,.4,300,1500,6,.30)
cueM(H,S('goal')+.05,S('want')+1.35,.62,12,.10,.08);hit('riser',S('goal')+1.2,.28,o=1.0,d=.9);chime(S('goal')+2.02,(784,1175,1568,1976),.40);wv('gleam',S('goal')+2.0,.30,d=1.6)
chime(S('want')+.12,(1047,1319,1568),.26);hit('heart',S('want')+.5,.45,d=.9);[blink_(S('want')+x_,.22,1100) for x_ in(1.32,1.50,1.66,1.80)];blink_(S('want')+1.98,.42,700);cueM(D,S('want')+1.35,S('dim')+.05,.60,8,.05,.05)
cueM(M('theme_a'),S('dim')-.03,S('fork')+2.00,.86,4.0,.02,.02);[(blink_(S('dim')+.05+j*.33,.40,760-j*30),thump(S('dim')+.05+j*.33,.45,62,1.0)) for j in range(7)];steps(S('dim')+.05,11,.20,.40);noise(S('dim')+.05,2.2,300,1800,.5,.22)
[steps(S('fork')+1.0+j*.0,5,.19,.55) for j in range(1)];wv('wind1',S('fork')+.1,.22,d=3.2,fi=.3,fo=.6);wv('boom',S('fork')+1.99,1.0,d=1.1,fo=.5);hit('hit',S('fork')+2.02,1.1);hay_(S('fork')+2.10,.6);[pop(S('fork')+2.35+j*.14,1300+120*(j%3),.20) for j in range(7)];ting(S('fork')+2.06,.35,1500)
# 2. jellies: sweet, then hungry
cueM(M('yes_a'),S('cute')-.02,S('cute')+1.22,.62,4.2,.03,.02);boing(S('cute')+.02,.45);plop(S('cute')+.55,.7,1.5);chime(S('cute')+.62,(2093,2637),.16);squish(S('cute')+1.20,.9,1.7);wv('eat',S('cute')+1.30,.35,d=.9);count_(S('cute')+1.76,9,.06,.34);sweep(S('cute')+1.75,1100,420,.6,.25)
cueM(D,S('cute')+1.22,S('swarm')+.05,.55,20,.03,.05);cueM(M('theme_a'),S('swarm')-.02,S('bash')+.64,.80,17.6,.02,.01);hit('hit',S('swarm')+.04,.5);[plop(S('swarm')+1.0+j*.17,.50+.05*(j%3),.9+.25*(j%4)) for j in range(12)];[pop(S('swarm')+1.85+j*.21,1500-90*j,.24) for j in range(6)]
whoosh(S('bash')+.42,.25,.55);hit('hit',S('bash')+.62,1.0);boing(S('bash')+.64,.95);ting(S('bash')+.63,.45,1250);sweep(S('bash')+.7,300,1300,.45,.30);sweep(S('bash')+1.30,1300,350,.42,.30);plop(S('bash')+1.72,1.1,.8);thump(S('bash')+1.72,.8,80,1.1);count_(S('bash')+2.0,5,.10,.28)
cueM(M('theme_a'),S('bash')+1.74,S('spell')+2.20,.80,21.6,.10,.02);hit('riser',S('spell')+.15,.36,o=.5,d=1.2);chime(S('spell')+.30,(1175,1568,1976,2349),.22);[(whoosh(S('spell')+1.32+j*.24,.25,.40,600,6000),wv('star1',S('spell')+1.32+j*.24,.28,d=.5)) for j in range(3)];wv('boom',S('spell')+2.20,.9,d=1.2,fo=.5);[squish(S('spell')+2.35+j*.16,.55,1.1-.1*j) for j in range(7)];sweep(S('spell')+2.3,180,420,1.1,.30)
# 3. the king
cueM(D,S('spell')+2.2,S('king')+.1,.66,34,.05,.10);cueM(M('theme_a'),S('king')-.02,S('gulp')+1.10,.90,25.6,.02,.02);wv('roar1',S('king')+.78,.75,d=1.6,pit_=.75);wv('boom',S('king')+.72,1.0,d=1.5,fo=.6);thump(S('king')+.74,1.1,44,1.0);noise(S('king')+.8,.9,200,1200,3,.4);[thump(S('king')+1.75+j*.42,.75,48,1.0) for j in range(3)];squish(S('king')+.05,.8,.5)
whoosh(S('gulp')+.10,.30,.50);squish(S('gulp')+.62,1.0,.7);whoosh(S('gulp')+.66,.45,.60,200,2400);wv('swallow',S('gulp')+1.08,1.0,d=.9);squish(S('gulp')+1.12,1.2,.5);thump(S('gulp')+1.12,1.0,52,1.1);count_(S('gulp')+1.45,12,.06,.34,700,1);ting(S('gulp')+2.2,.3,900)
bed('void',S('help')-.05,S('rule')+2.2,.55,fi=.05,fo=.15);wv('boil',S('help')+.05,.45,d=3.0,fi=.1,fo=.3,lp=1400);cueM(D,S('help')-.02,S('sniff')+.05,.66,40,.05,.10);count_(S('help')+.55,26,.09,.30,1900);[drip(S('help')+x_,.3) for x_ in(.4,1.1,1.9,2.6)];hit('heart',S('help')+1.2,.70,d=1.9)
hit('heart',S('rule')+.2,.85,d=2.6);sweep(S('rule')+1.10,900,300,.6,.30);wv('soul',S('rule')+1.1,.40,d=1.4);count_(S('rule')+2.2,6,.12,.30,1000)
# 4. nobody helps, so he does
noise(S('sniff')+.10,.20,900,4200,8,.50);noise(S('sniff')+.42,.24,900,4200,6,.60);wv('growl',S('sniff')+.55,.35,d=.5,pit_=1.2);squish(S('sniff')+1.05,.9,1.4);sweep(S('sniff')+1.06,500,1400,.35,.30);thump(S('sniff')+1.45,.7,55,1.1);cueM(D,S('sniff')+1.1,S('pull')+.05,.60,52,.10,.08);hit('heart',S('sniff')+1.8,.75,d=1.4)
cueM(M('theme_a'),S('pull')-.02,S('idea')+.06,.72,4.0,.03,.05);steps(S('pull')+.02,2,.18,.5);[squish(S('pull')+x_,.55,1.2) for x_ in(.30,.62,.92)];noise(S('pull')+.3,.9,200,900,1,.25);pop(S('pull')+1.19,300,.9);thump(S('pull')+1.45,.8,80,1.1);whoosh(S('pull')+1.80,.55,.75,150,2600);squish(S('pull')+1.95,.6,.7)
hit('ding',S('idea')+.55,.55);chime(S('idea')+.60,(1047,1319,1568,2093),.34);cueM(M('yes_a'),S('idea')+.58,S('walkin')+.05,.60,4.2,.03,.05);wv('crash',S('idea')+1.58,.95,d=1.0);wv('slam',S('idea')+1.62,1.0,d=.8);thump(S('idea')+1.62,1.1,52,1.0);ting(S('idea')+1.66,.45,1180)
cueM(M('city_a'),S('walkin')-.02,S('deliver')+2.05,.80,14.0,.03,.02);steps(S('walkin')+.10,8,.36,.36);[whoosh(S('walkin')+x_,.42,.65,150,2600) for x_ in(.35,1.20,2.05)];[squish(S('walkin')+x_+.2,.40,.7) for x_ in(.35,1.20,2.05)]
chime(S('deliver')+.48,(1319,1568,2093),.34);hit('ding',S('deliver')+.50,.35);squish(S('deliver')+2.06,1.1,.9);ting(S('deliver')+2.10,.60,2350);sweep(S('deliver')+2.15,300,900,.7,.26)
cueM(M('theme_a'),S('taste')-.02,S('taste')+2.22,.80,30,.03,.02);wv('eat',S('taste')+.05,.55,d=.8);count_(S('taste')+.12,34,.06,.36,620,1);hit('riser',S('taste')+.55,.50,o=.2,d=1.7);wv('glass',S('taste')+2.22,.45,o=.2,d=.9,hp=1200);hit('hit',S('taste')+2.24,.9);sweep(S('taste')+2.24,1500,200,.8,.34);hit('heart',S('taste')+2.4,.9,d=.8)
[noise(S('swell')+.05+j*.40,.38,160+j*40,1200+j*260,2.5,.45) for j in range(6)];sweep(S('swell')+.05,120,620,2.45,.50);hit('riser',S('swell')+.2,.70,o=.0,d=2.3);bed('void',S('swell'),S('swell')+2.5,.4,fi=.2,fo=.1)
# 5. and it pops
wv('boom',S('pop')+.45,1.3,d=2.2,fo=1.0);hit('hit',S('pop')+.46,1.2);hit('thunder',S('pop')+.47,.50);squish(S('pop')+.47,1.3,.6);sweep(S('pop')+.5,1800,200,.9,.40);[plop(S('pop')+1.0+j*.13,.42,.8+.2*(j%5)) for j in range(13)];[pop(S('pop')+1.3+j*.11,900+170*(j%5),.26) for j in range(13)]
cueM(M('yes_a'),S('pop')+1.25,S('swap')+2.80,.66,10,.15,.03);ting(S('swap')+.34,.55,1500);ting(S('swap')+.74,.55,1250);pop(S('swap')+.36,520,.5);pop(S('swap')+.76,430,.5);sweep(S('swap')+2.55,500,1400,.26,.34);ting(S('swap')+2.80,.60,1760);chime(S('swap')+2.84,(1319,1568,2093),.34)
cueM(H,S('proud')+.15,S('shard')+.10,.58,30,.25,.20);noise(S('proud')+.95,.25,300,1700,9,.25);thump(S('proud')+2.20,.55,90,1.1);chain(S('proud')+2.72,.45,.60);ting(S('proud')+2.95,.40,1180);thump(S('proud')+3.1,.7,66,1.1)
cueM(D,S('shard')+.05,S('flask')+.20,.66,8,.15,.30);ting(S('shard')+.35,.30,2900);wv('gleam',S('shard')+.6,.25,d=1.2);wv('glass',S('shard')+2.02,.55,o=.2,d=.6,hp=1500);noise(S('shard')+2.02,.16,900,6000,22,.7);thump(S('shard')+2.02,.8,58,1.0);hit('heart',S('shard')+.9,.6,d=1.1)
# 6. somebody carried before him
cueM(M('mom_a'),S('flask')+.25,S('tear')+1.9,.66,6,.5,.7);squish(S('flask')+.15,.5,1.3);noise(S('flask')+.95,.35,500,3800,6,.40);ting(S('flask')+1.10,.26,2100);[noise(S('ask')+x_,.20,500,3200,10,.20) for x_ in(.15,.50,.85,1.2)]
hit('heart',S('home')+2.4,.45,d=1.1);whoosh(S('tear')+.15,.45,.22,400,3000);drip(S('tear')+1.45,.55);hit('heart',S('tear')+.7,.55,d=1.4)
cueM(M('theme_a'),S('lastrun')-.03,S('lastrun')+2.72,.92,21.6,.02,.02);steps(S('lastrun')+.02,13,.19,.50);[(blink_(S('lastrun')+.05+j*.27,.42,720-j*25),thump(S('lastrun')+.05+j*.27,.5,58,1.0)) for j in range(10)];whoosh(S('lastrun')+2.18,.50,.70);thump(S('lastrun')+2.72,1.1,56,1.1);hay_(S('lastrun')+2.74,.7);chain(S('lastrun')+2.74,.5,.4);blink_(S('lastrun')+2.95,.7,420)
# 7. the stone door and the nine
cueM(H,S('gate')+.05,S('nine')+.35,.50,54,.30,.40);bed('void',S('gate')-.1,Z('hand'),.34,fi=.3,fo=.8);wv('boom',S('gate')+.30,.40,d=2.4,fo=1.2,lp=260);chime(S('gate')+.55,(587,880,1175),.26);steps(S('gate')+.15,4,.45,.24)
cueM(D,S('nine')+.1,S('count')+.25,.66,30,.3,.2);[ting(S('nine')+.25+j*.27,.20,1700+70*(j%3)) for j in range(9)];hit('heart',S('nine')+2.5,.70,d=1.0)
cueM(M('yes_a'),S('count')+.1,S('count')+4.15,.34,10,.2,.15);pop(S('count')+1.9,420,.28);pop(S('count')+4.2,300,.22)
hit('hit',S('hook')+.92,.70);hit('heart',S('hook')+.5,.95,d=2.0);cueM(D,S('hook')-.05,S('door')+.1,.74,40,.05,.20);ting(S('hook')+.55,.30,900);sweep(S('hook')+.95,300,90,1.2,.30)
noise(S('note')+.18,.35,700,4200,6,.45);wv('paper',S('note')+.62,.60,d=.9);wv('paper',S('note')+1.50,.35,d=.7);hit('heart',S('note')+1.7,.95,d=1.7);hit('hit',S('note')+1.52,.45)
cueM(D,S('door')+.05,S('door')+2.70,.55,52,.15,.05);[ting(S('door')+1.20+j*.16,.18,1900+160*j) for j in range(4)];chime(S('door')+2.20,(440,660),.24);chime(S('door')+3.15,(587,880,1175,1760),.55);hit('ding',S('door')+3.10,.40);wv('gleam',S('door')+3.05,.40,d=.6)
wv('boom',S('open')+.10,.95,d=2.8,fo=1.0);noise(S('open')+.15,2.7,60,520,.35,1.0);[thump(S('open')+.2+j*.34,.55,46,1.0) for j in range(8)];cueM(M('open_a'),S('open')+.02,S('step')+.05,.62,4.2,.05,.25);wv('wind2',S('open')+.5,.30,d=2.4,fi=.5,fo=.6)
cueM(D,S('step')+.02,S('hand')+2.25,.60,8,.10,.10);[(thump(S('step')+x_+.15,.75,70,1.2),thump(S('step')+x_+.42,.65,70,1.2),noise(S('step')+x_+.15,.12,500,3000,20,.3)) for x_ in(.30,.58,.90)];hit('heart',S('step')+1.3,.75,d=1.2)
whoosh(S('hand')+.25,.55,.25,300,2200);hit('heart',S('hand')+1.8,.95,d=2.0);cueM(D,S('hand')+2.2,Z('hand'),.80,40,.08,.70);hit('riser',S('hand')+2.7,.50,o=.4,d=1.25);hit('hit',S('hand')+3.95,1.1);hit('thunder',S('hand')+3.95,.45);hit('ding',S('hand')+4.45,.28)
air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
# ---- one level per shot, so no place is dead and none shouts over the words
TGT={**{k:-22.5 for k in DUR},**dict(load=-20,goal=-23.5,dim=-17.5,sniff=-20.5,pull=-20,fork=-19,cute=-21,swarm=-19.5,bash=-18,spell=-19,king=-17.5,gulp=-17.5,help=-21,rule=-21.5,idea=-19.5,walkin=-19.5,deliver=-21,taste=-18.5,swell=-18,pop=-15.5,swap=-21.5,proud=-23.5,shard=-21,flask=-24,ask=-25.5,home=-26,tear=-20.5,lastrun=-16.5,gate=-22.5,nine=-22,count=-25,hook=-20,note=-20.5,door=-22.5,open=-20.5,step=-21,hand=-20.5)}
k2=np.ones(N);b_=mus*.75+fx*.8
for s_ in DUR:
    i0,i1=int(ST[s_]*SR),min(N,int((ST[s_]+DUR[s_])*SR));r_=20*np.log10(np.sqrt((b_[i0:i1]**2).mean())+1e-9);k2[i0:i1]=10**(np.clip(TGT[s_]-r_,-9,9)/20)
w_=int(.14*SR);c_=np.cumsum(np.pad(k2,(w_,w_),mode='edge'));k2=((c_[2*w_:]-c_[:-2*w_])/(2*w_))[:N];mus*=k2[:,None];fx*=k2[:,None]
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep04/mix4.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);bd=mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r(bd[s]),1))
for e in E:
    for k,t0 in e[2]:
        i0=int((ST[e[0]]+t0)*SR);i1=i0+int(.8*SR);d_=r(vo[i0:i1]*1.55)-r(bd[i0:i1])
        if d_<7:print('voice close to the bed',e[0],k,round(d_,1))
yy=y;w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest',sorted((v,i/2) for i,v in enumerate(lev))[:6])
z_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep04/mix4.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4');print({e[0]:round(float(20*np.log10(np.sqrt((z_[int(ST[e[0]]*SR):int(Z(e[0])*SR)]**2).mean())+1e-6))) for e in E})
