"""EP.3 sound: existing recordings + free voices, the same owned effects and music as EP.1/EP.2, and built taps, hammers, ice and hay."""
import subprocess,numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from edl3 import *
B='/tmp/claude-0/s/924393148190/scratchpad/';src4=open(B+'ep02/mix4.py').read()
VG_={35:1.35,37:1.0,40:1.35,45:1.1,24:1.1,22:.95,43:.95,44:.85,5:1.0}
a=src4[src4.index('SR=48000'):src4.index('# 1. the square')]
cA=a.index('for e in E:');cB=a.index('k_=int(.22*SR)');HEAD=a
exec(HEAD[:cA].replace("i=src.index","i_=src.index").replace('src[i:j]','src[i_:j]').replace('ep02/vf/{k}','ep03/vf/{k}'))
VG=VG_;HALL='slide bring drop out thanks chair soup bread under names glad'.split()
def rev(v,d,w,lo=250,hi=5000):
    x=np.arange(int(d*SR))/SR;ir=flt(rg.standard_normal((len(x),2))*np.exp(-x*6/d)[:,None],'band',[lo,hi]);v=np.concatenate([v,np.zeros((len(x),v.shape[1]))]);return norm(np.stack([fftconvolve(v[:,c%v.shape[1]],ir[:,c])[:len(v)] for c in(0,1)],1),.105)*w
for e in E:
    for k,t0 in e[2]:
        v=vox(k);r=np.sqrt((v**2).mean());v=np.tanh(v/r*.12*1.6)/1.6;d,w=(1.2,.12) if e[0] in HALL else (.8,.07)
        if k in(37,40):   # the door speaks out of a brass eye: a little metal in it
            v=.72*v+.45*flt(v,'band',[900,3400]);m=np.arange(len(v))/SR;v=v*(1+.10*np.sin(2*np.pi*62*m))[:,None];d,w=1.0,.16
        if k==44:         # from under the water
            L_=pit(v,.78);v=np.concatenate([v,np.zeros((max(0,len(L_)-len(v)),1))]);v[:len(L_)]+=.75*L_;v=flt(v,'low',3600);d,w=2.6,.42
        if k==5:d,w=1.8,.22   # remembered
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
# 1. the yard in the morning: a knee on the ground, and a lot of shouting
cueM(M('stairs_a'),0,S('gork')+.30,.95,16,.02,.04);wv('birds1',0,.16,d=6,fi=.2,fo=1);noise(.35,.30,1200,6000,9,.22);noise(1.05,.25,1200,6000,9,.20);chime(1.62,(1047,1319,1568),.28)
thump(S('gork')+.28,.8,70,1.2);cueM(M('yes_a'),S('gork')+.34,S('demo')-.05,.66,4.2,.03,.08);steps(S('gork')+.05,2,.24,.4);tap(S('boss')+.28,.45);chime(S('boss')+2.3,(1319,1568),.16)
whoosh(S('pot')+.12,.25,.3);thump(S('pot')+.42,.95,82,1.2);ting(S('pot')+.45,.20,1300);hit('ding',S('pot')+3.80,.40);chain(S('pot')+3.9,.9,.30)
wv('fire' if 0 else 'wh1',S('stake')+.05,.15);noise(S('stake')+.45,.35,1500,7000,10,.25);puff(S('stake')+.48,.25);hit('ding',S('stake')+.32,.32);hit('riser',S('ser')+.9,.28,o=1.0,d=1.4);thump(S('ser')+2.40,.6,64,1.1)
# 2. how the hammers work
cueM(M('theme_a'),S('demo')-.03,S('whack')+1.17,.78,17.6,.03,.01);[thump(S('demo')+.55+j*.45,.55,60,1.0) for j in range(3)];thump(S('demo')+1.72,.7,56,1);chain(S('whack')+.35,.8,.55)
wv('boom',S('whack')+1.15,1.15,d=1.5,fo=.6);hit('hit',S('whack')+1.19,1.2);thump(S('whack')+1.19,1.1,50,1.0);sweep(S('whack')+1.22,1400,320,.5,.32);hay_(S('whack')+1.75,1.0);wv('birds1',S('whack')+1.95,.30,o=1.0,d=2.2,fi=.2,fo=.5)
cueM(M('yes_a'),S('think')+.05,S('gate1')+.1,.42,10,.3,.4);pop(S('think')+.16,480,.35);pop(S('think')+1.0,380,.35)
# 3. and he walks in
cueM(D,S('gate1')-.1,S('gate1')+3.34,.62,8,.3,.06);steps(S('gate1')+.1,5,.38,.32);hit('riser',S('gate1')+.9,.40,o=.6,d=1.5);chain(S('gate1')+1.35,.7,.6);sweep(S('gate1')+2.0,240,70,.5,.40);thump(S('gate1')+2.36,.5,50,.6);hit('heart',S('gate1')+2.45,.8,d=.9);ting(S('gate1')+3.44,.55)
cueM(M('city_a'),S('stroll')-.02,S('stroll')+1.40,.72,14.0,.03,.03);steps(S('stroll')+.05,4,.33,.30);sweep(S('stroll')+1.35,500,900,.18,.2)
cueM(M('open_a'),S('ice')-.05,S('door')-.55,.85,4.2,.05,.35);thump(S('ice')+.55,.55,95,1.2);ice(S('ice')+.62,1.5,.75);wv('wh2',S('ice')+.5,.25,d=1);noise(S('ice')+1.7,.6,500,3500,4,.35)
squish(S('spill')+.60,.7,1.2);whoosh(S('spill')+.55,.6,.5,200,3000);sweep(S('spill')+.62,260,900,.75,.28);sweep(S('spill')+1.5,900,300,1.6,.16);wv('splash1',S('spill')+.60,.35,d=.7);hit('heart',S('spill')+1.7,.75,d=1.3)
whoosh(S('catch')+.4,.8,.45,200,2600);squish(S('catch')+1.30,1.0,.8);wv('splash2',S('catch')+1.28,.5,o=.5,d=.6);[pop(S('catch')+1.45+j*.13,420+60*j,.34) for j in range(7)];pop(S('catch')+2.62,900,.45);ting(S('catch')+2.66,.30,1700);chime(S('catch')+2.72,(1047,1319,1568,2093),.32)
# 4. the door that sees nobody
bed('void',S('door')-.2,S('stuck')+1.4,.32,fi=.4,fo=.4);chime(S('door')+.62,(880,1175),.45);sweep(S('door')+1.85,700,1100,.25,.20);chime(S('door')+3.62,(660,494),.40);[tap(S('door')+.20+j*.16,.30) for j in range(3)]
cueM(M('yes_a'),S('laughs')+.02,S('laughs')+2.75,.42,10,.05,.1);chime(S('laughs')+.12,(2093,2637),.12)
for j in range(5):thump(S('stuck')+.08+j*.26,.30,900,2.0)
cueM(D,S('stuck'),S('idea')+.1,.55,40,.1,.12);hit('heart',S('stuck')+.2,.8,d=1.2);puff(S('stuck')+.5,.12)
hit('ding',S('idea')+1.42,.55);chime(S('idea')+1.5,(1047,1319,1568,2093),.34);cueM(M('yes_a'),S('idea')+1.48,S('sniff')+.72,.62,4.2,.04,.02);wv('birds1',S('idea')+1.55,.20,o=1.0,d=1.4)
ting(S('aroma')+.55,.35,1500);wv('boil',S('aroma')+.6,.35,d=2.0,fi=.2,fo=.5);whoosh(S('aroma')+.7,1.2,.28,300,2400);sweep(S('aroma')+.9,420,760,1.2,.12)
noise(S('sniff')+.10,.16,900,4200,8,.40);noise(S('sniff')+.38,.24,900,4200,6,.55);wv('growl',S('sniff')+.42,.50,d=.6,pit_=.62);hay_(S('sniff')+.80,1.0);hit('hit',S('sniff')+.82,.7)
cueM(M('theme_a'),S('sniff')+.80,S('launch')+1.70,.95,21.6,.02,.02);[thump(S('charge')+.05+j*.19,.80,54,1.0) for j in range(11)];noise(S('charge')+.1,1.9,120,900,.8,.35);[thump(S('launch')+.04+j*.18,.85,54,1.0) for j in range(5)];whoosh(S('launch')+.55,.35,.45);chain(S('launch')+.70,.35,.7)
wv('boom',S('launch')+.96,1.2,d=1.1,fo=.5);hit('hit',S('launch')+.98,1.2);sweep(S('launch')+1.0,1500,300,.62,.36);wv('slam',S('launch')+1.63,1.1,d=1.0);hit('hit',S('launch')+1.67,1.1);chime(S('launch')+1.80,(880,1175,1568),.45);sweep(S('launch')+2.1,900,300,.8,.10);wv('door1',S('launch')+2.75,.55,d=.9);whoosh(S('launch')+2.8,.5,.4)
cueM(M('yes_a'),S('idea')-.05,S('idea')+1.44,.40,24,.10,.02);[thump(S('idea')+.05+j*.26,.34,900,2.0) for j in range(5)]
# 5. delivery
cueM(M('theme_a'),S('slide')-.02,S('slide')+1.72,.85,25.6,.02,.02);whoosh(S('slide')+.0,1.7,.55,150,2600);noise(S('slide')+.05,1.7,250,1800,.8,.45);wv('crash',S('slide')+.55,.6,d=1.6);[(noise(S('slide')+x_,.10,1500,7000,30,.5),ting(S('slide')+x_,.20,1800+150*i_)) for i_,x_ in enumerate((.30,.45,.62,.82,1.05,1.32))];thump(S('slide')+1.75,.9,66,1.0);ting(S('slide')+2.15,.30,2600);pop(S('slide')+2.5,420,.25)
cueM(H,S('bring')-.05,S('drop')+.05,.62,12,.15,.05);steps(S('bring')+.05,4,.38,.35);thump(S('bring')+2.42,1.0,72,1.1);ting(S('bring')+2.44,.22,1300);chime(S('bring')+2.75,(1047,1319,1568,2093),.40)
cueM(D,S('drop')+.0,S('drop')+2.62,.70,30,.03,.03);hit('heart',S('drop')+.15,.9,d=1.4);drip(S('drop')+1.52,.45);sweep(S('drop')+1.55,900,260,1.05,.22);hit('riser',S('drop')+1.3,.42,o=.7,d=1.3);drip(S('drop')+2.62,.75);puff(S('drop')+2.95,.18)
cueM(H,S('drop')+2.66,S('out')+1.32,.62,30,.10,.10);puff(S('out')+.68,.65);noise(S('out')+.74,.7,3000,9000,6,.18);cueM(H,S('out')+1.3,S('thanks')+1.10,.72,54,.10,.35);chime(S('out')+1.72,(784,988,1175,1568),.46);hit('ding',S('out')+1.72,.30);tap(S('out')+1.36,.5)
cueM(D,S('thanks')+1.0,S('chair')+.05,.45,8,.4,.3);noise(S('thanks')+1.0,.35,800,3800,8,.14)
# 6. a place at the table
noise(S('chair')+.25,.62,220,1500,1.2,.50);thump(S('chair')+.88,.45,95,1.0);cueM(M('mom_a'),S('chair')+.4,S('bread')+.75,.80,6,.6,.7);chime(S('chair')+1.62,(988,1319),.14)
ting(S('soup')+.30,.16,3100);noise(S('soup')+.88,.30,900,3800,9,.24);wv('swallow',S('soup')+1.05,.20,o=.8,d=.6);noise(S('bread')+.55,.22,700,5200,14,.50);cueM(M('mom_a'),S('bread')+.10,S('under')+.42,.70,20,.6,.05);pop(S('bread')+3.2,620,.2)
ting(S('under')+.42,.50,2900);ting(S('under')+.66,.30,3150);ting(S('under')+.82,.16,3300);cueM(D,S('under')+.7,S('glad')+.2,.66,30,.4,.3);bed('void',S('names')+.1,S('names')+2.4,.42,fi=.3,fo=.3);[noise(S('names')+.35+j*.17,.13,900,5200,16,.20) for j in range(9)];hit('hit',S('names')+2.32,.75);hit('heart',S('names')+2.5,.85,d=1.6)
cueM(H,S('glad')+.05,S('shove')-.05,.55,30,.15,.35);hit('heart',S('glad')+1.3,.5,d=1.2)
# 7. that night
cricket(S('shove')-.1,S('mask')+.1,1.0);cueM(M('bo_a'),S('shove')+.1,S('shove')+1.60,.52,2.0,.2,.02);[tap(S('shove')+x_,.75) for x_ in(.42,.76,1.10)];whoosh(S('shove')+1.58,.26,.5);whoosh(S('shove')+1.72,.5,.4);hay_(S('shove')+2.32,1.0);hit('hit',S('shove')+2.34,.6)
cueM(M('yes_a'),S('again')-.02,S('again')+3.15,.58,4.2,.02,.15);[(whoosh(S('again')+x_-.35,.33,.4),hay_(S('again')+x_,.9)) for x_ in(.40,1.50)];whoosh(S('again')+2.25,.3,.4);hay_(S('again')+2.58,.6);chime(S('again')+2.70,(1319,1568,2093),.30)
cueM(M('mom_a'),S('moon')-.05,S('moon')+1.45,.50,34,.3,.2);cueM(D,S('moon')+1.4,S('mask')+.1,.66,8,.3,.2);hit('heart',S('moon')+1.6,.55,d=1.8);noise(S('knife')+.35,.5,1800,7000,4,.16);ting(S('knife')+.30,.18,3300);wv('splash1',S('knife')+1.36,.85,d=1.2);drip(S('knife')+1.95,.4);drip(S('knife')+2.4,.3)
bed('void',S('mask')-.1,Z('crack'),.60,fi=.3,fo=.6);wv('boom',S('mask')+.05,.55,d=2.4,fo=1.0,lp=300);sweep(S('mask')+.05,110,55,1.6,.45);hit('heart',S('mask')+.3,.95,d=2.3)
cueM(D,S('mask')+.4,Z('crack'),.72,40,.6,.8);wv('glass',S('crack')+1.29,.46,o=.2,d=.9,hp=1500);[noise(S('crack')+x_,.07,1500,8000,60,.45) for x_ in(1.30,1.44,1.62,1.86)];hit('heart',S('crack')+.4,.8,d=1.6);noise(S('crack')+2.35,.3,300,2200,8,.25);thump(S('crack')+3.30,.6,110,1.6);hit('riser',S('crack')+2.5,.45,o=.7,d=1.2);hit('hit',S('crack')+3.70,1.1);hit('thunder',S('crack')+3.70,.45);hit('ding',S('crack')+4.2,.30)
air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
# ---- one level per shot, so no place is dead and none shouts over the words
TGT={**{k:-22.5 for k in DUR},**dict(whack=-17,launch=-15.5,slide=-17,charge=-17,spill=-19,catch=-19.5,sniff=-19,demo=-19,gate1=-23.5,think=-25,door=-25,laughs=-24,stuck=-22,thanks=-25,soup=-23,bread=-24,moon=-25,shove=-21,again=-19.5,crack=-20.5,mask=-21,drop=-22,lace=-20.5)}
k2=np.ones(N);b_=mus*.75+fx*.8
for s_ in DUR:
    i0,i1=int(ST[s_]*SR),min(N,int((ST[s_]+DUR[s_])*SR));r_=20*np.log10(np.sqrt((b_[i0:i1]**2).mean())+1e-9);k2[i0:i1]=10**(np.clip(TGT[s_]-r_,-9,9)/20)
w_=int(.14*SR);c_=np.cumsum(np.pad(k2,(w_,w_),mode='edge'));k2=((c_[2*w_:]-c_[:-2*w_])/(2*w_))[:N];mus*=k2[:,None];fx*=k2[:,None]
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep03/mix3.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);bd=mus*(1-.62*duck)[:,None]*.75+fx*(1-.42*duck)[:,None]*.8
print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r(bd[s]),1))
for e in E:
    for k,t0 in e[2]:
        i0=int((ST[e[0]]+t0)*SR);i1=i0+int(.8*SR);d_=r(vo[i0:i1]*1.55)-r(bd[i0:i1])
        if d_<7:print('voice close to the bed',e[0],k,round(d_,1))
yy=y;w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest',sorted((v,i/2) for i,v in enumerate(lev))[:6])
z_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep03/mix3.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'f4');print({e[0]:round(float(20*np.log10(np.sqrt((z_[int(ST[e[0]]*SR):int(Z(e[0])*SR)]**2).mean())+1e-6))) for e in E})
