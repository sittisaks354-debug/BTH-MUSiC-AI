"""EP.2 V2 sound: our own recordings, the same owned effects as EP.1, two music beds, and built crowd / bells / steps."""
import subprocess,numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from edl5 import *
SR=48000;N=int(TOTAL*SR);rg=np.random.default_rng(6);B='/tmp/claude-0/s/924393148190/scratchpad/'
src=open(B+'v17/mix.py').read()
# reuse EP.1's sound helpers word for word
i=src.index('def flt(');j=src.index('S=lambda i:ST[i]');exec(src[i:j])
S=lambda i:ST[i];Z=lambda i:ST[i]+DUR[i]
VG={1:1.15,3:.95,9:1.0,18:.9,16:.85,23:1.1,25:1.25,24:1.1}
DEPOT=();HALL=('gui1','desk','say1','hush','pamcu','drag','fingers','clock','solve')
sp=lambda s:(2.8,.40) if s=='one' else (.45,.05) if s in DEPOT else (1.3,.13) if s in HALL else (.8,.07)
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
        if k==25:   # the one word that stops the world: slower, deeper underneath, long tail
            w_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',B+'ep02/vf/25.wav','-af','atempo=0.62','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8')[:,None];w_=flt(w_,'high',85);lw=pit(w_,.75);L_=max(len(w_),len(lw));v=np.zeros((L_,1));v[:len(w_)]+=w_;v[:len(lw)]+=.35*lw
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

M=lambda n:B+f'ep60/mus/{n}.wav'
def wv(n,t,g=1,o=0,d=None,fi=.005,fo=.12,hp=None,lp=None,pit_=1):
    """a recorded effect, starting o seconds into the file"""
    k='w_'+n
    if k not in SX:SX[k]=norm(rd(B+f'ep60/sfx/w/{n}.wav'))
    m=SX[k][int(o*SR):];m=m[:int(d*SR)] if d else m
    if pit_!=1:m=np.stack([pit(m[:,c:c+1],pit_)[:,0] for c in(0,1)],1)
    if hp:m=flt(m,'high',hp)
    if lp:m=flt(m,'low',lp)
    put(fx,fade(norm(m),fi,fo),t,g)
def squish(t,g=.7,f=1.0):
    """wet jelly: a falling tone with bubbles in it"""
    x=q(.34);p=np.cumsum((230*np.exp(-x*7)+70)*f*(1+.22*np.sin(2*np.pi*23*x)))/SR*2*np.pi;y=np.sin(p)*np.exp(-x*9);put(fx,fade(norm(st(y)),.004,.08),t,g*.8);n=flt(rg.standard_normal((len(x),2)),'band',[300*f,2300*f])*(np.exp(-x*11)*(.5+.5*np.sin(2*np.pi*31*x)))[:,None];put(fx,norm(n),t+.01,g*.45)
def boing(t,g=.8):
    x=q(1.0);p=np.cumsum((130+430*(1-np.exp(-x*7)))*(1+.09*np.exp(-x*2.5)*np.sin(2*np.pi*15*x)))/SR*2*np.pi;y=(np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p))*np.exp(-x*3.6);put(fx,fade(norm(st(y)),.004,.2),t,g)
def whoosh(t,d,g,lo=250,hi=3800):x=q(d);e=np.sin(np.pi*np.minimum(1,x/d))**2;put(fx,norm(flt(rg.standard_normal((len(x),2)),'band',[lo,hi])*e[:,None]),t,g)
def pop(t,f,g):x=q(.10);put(fx,norm(st(np.sin(np.cumsum(f*(1+1.6*x/.1))/SR*2*np.pi)*np.exp(-x*32))),t,g)
def steps(t,n,dt,g):
    for j in range(n):thump(t+j*dt,g*(1 if j%2 else .85),105,1.4);noise(t+j*dt,.05,900,5200,70,g*.35)
# 1. the square: it stands behind him, and leaves a parcel
cueM(D,0,Z('fade2')+.1,.80,30,.02,.35);bed('void',0,Z('vanish')-.4,.55,fi=.05,fo=.5);hit('hit',.10,1.0);hit('riser',S('turn')+.1,.35,o=1.0,d=1.4);hit('heart',S('turn')+.4,.9,d=2.3);hit('hit',S('slip1')+.05,.6);hit('heart',S('slip1')+2.45,.8,d=1.1);noise(S('slip1')+2.42,.22,900,6500,16,.45)
hit('glitch',S('vanish')+.25,.55,d=1.2);sweep(S('vanish')+.3,480,60,1.3,.45);hit('fall',S('vanish')+1.3,.5,d=.7);hit('hit',S('vanish')+1.62,.5);noise(S('slip2')+.12,.30,900,7000,12,.40);hit('hit',S('slip2')+.35,.55);hit('heart',S('slip2')+.9,.8,d=2.0)
wv('paper',S('flip')+.40,.75);whoosh(S('flip')+.38,.42,.25,600,5000);hit('riser',S('flip')+.45,.40,o=.9,d=1.0);stamp(S('flip')+1.44,1.15);hit('glitch',S('flip')+1.46,.45,d=.5);bell(S('flip')+1.46,196,.50,1.6);hit('heart',S('flip')+1.75,.9,d=1.2)
hit('glitch',S('fade2')+.68,.6,d=.9);wv('glass',S('fade2')+.70,.30,o=.2,d=1.1,hp=1800);sweep(S('fade2')+.7,900,240,.9,.22);hit('heart',S('fade2')+1.0,.7,d=1.4);chime(S('fade2')+1.55,(1568,1175),.16)
# 2. the strong man and the box
cueM(M('yes_a'),S('lift')+.02,Z('lift')+.05,.62,6,.03,.25);thump(S('lift')+.10,.5,60,1.2)
for j in range(9):noise(S('lift')+.42+j*.115,.09,140+20*j,900,26,.26)
whoosh(S('lift')+1.48,.24,.35);thump(S('lift')+1.76,1.05,58,1.0);noise(S('lift')+1.76,.35,200,2600,12,.5);wv('gasp',S('lift')+2.98,.22,o=2.45,d=.8);whoosh(S('lift')+2.84,.36,.35);chime(S('lift')+3.14,(1047,1319,1568,2093),.40);pop(S('lift')+2.36,420,.35)
# 3. the hall: stamps, and the silence
bell(S('gui1')+.05,392,.45);bell(S('gui1')+.75,523,.40);cueM(H,S('gui1')-.1,S('hush')+.62,.60,12,.15,.03);put(fx,fade(walla(S('hush')+.62-S('gui1'),3,3200),.3,.03),S('gui1'),.42);steps(S('gui1')+.2,6,.35,.26)
for t0 in(.12,.82):stamp(S('desk')+t0,.80)
hit('ding',S('say1')+.95,.35);hit('riser',S('say1')+1.3,.4,o=1.0,d=1.3);glass(S('hush')+1.34,.9);thump(S('hush')+1.34,.8,90,1.2);sweep(S('hush')+.5,420,50,.55,.35);hit('heart',S('hush')+1.5,.95,d=.9)
x=q(1.0);put(fx,fade(st(np.sin(2*np.pi*3900*x))*.006,.3,.4),S('hush')+1.45);bed('void',S('hush')+1.35,S('pamcu')+.4,.34,fi=.2,fo=.5)
cueM(M('yes_a'),S('pamcu')+.32,S('clock')+.36,.44,10,.05,.05);put(fx,fade(walla(S('clock')-S('pamcu')-.2,9,1800),.6,.4),S('pamcu')+.3,.15);pop(S('pamcu')+.36,520,.4);pop(S('pamcu')+.55,700,.3)
for j in range(6):thump(S('drag')+.03+j*.085,.32,115,1.3)
noise(S('drag')+.02,.35,300,3000,8,.35);hit('ding',S('fingers')+2.2,.3)
for j in range(5):pop(S('fingers')+.62+j*.21,500+70*j,.20)
cueM(D,S('clock')+.36,S('solve')+2.1,.66,8,.05,.10);hit('glitch',S('clock')+.38,.7,d=.7);hit('hit',S('clock')+.40,1.0)
for j in range(4):thump(S('clock')+.75+j*.27,.30,900,2.0)
for t0,d_ in((.55,.28),(.80,.22),(.95,.28)):noise(S('solve')+t0,d_,1800,7600,6,.34)
hit('ding',S('solve')+.82,.35);hit('ding',S('solve')+1.22,.45);hit('riser',S('solve')+.9,.5,o=.6,d=1.1);chime(S('solve')+2.12,(1047,1319,1568,2093),.34);hit('hit',S('solve')+1.95,.8)
# the evening bell: every number it loses
for a_,n_ in HUD:
    if n_ in('x',''):continue
    v_=int(n_);w_=.62 if v_==40 else .24 if v_>28 else .30 if v_>=20 else .60;bell(a_,220 if v_>=20 else 174,w_,2.0 if v_==40 or v_<20 else 1.1)
    if v_>=20 and v_<40:thump(a_+HQ/2,.16,900,2.2)
hit('riser',S('solve')+2.35,.55,o=.5,d=1.25)
# 4. the chase
cueM(M('theme_a'),S('burst')-.02,S('slam')+.86,.92,17.6,.02,.02);hit('hit',S('burst')+.02,.9);wv('slam',S('burst')+.0,.55,d=.9);steps(S('burst')+.06,13,.235,.55);put(fx,fade(walla(2.6,6,4200),.05,.5),S('burst')+.1,.40);wv('gasp',S('burst')+.5,.25,o=2.45,d=1.0);whoosh(S('burst')+.75,.5,.25);whoosh(S('burst')+1.5,.5,.25)
sweep(S('slam')+.25,1500,160,.60,.42);whoosh(S('slam')+.35,.52,.5,200,2600);wv('boom',S('slam')+.84,1.25,d=2.2,fo=.8);hit('hit',S('slam')+.86,1.1);squish(S('slam')+.87,1.1,.8);noise(S('slam')+.88,.7,120,1800,6,.6);wv('crash',S('slam')+.62,.45,d=1.5)
for j,t0 in enumerate((1.28,1.66,2.02,2.36)):squish(S('slam')+t0,.55-.09*j,.7+.06*j)
cueM(D,S('slam')+1.05,S('guard')+.1,.72,40,.10,.1);wv('growl',S('slam')+1.55,.42,d=1.1,pit_=.8)
for j in range(4):squish(S('eyes')+.10+j*.30,.20,1.4)
pop(S('eyes')+.66,300,.45);wv('growl',S('eyes')+.92,.75,d=1.2,pit_=.72);squish(S('eyes')+1.0,.4,.9);wv('swallow',S('eyes')+.85,.35,o=.8,d=.8);squish(S('eyes')+1.55,.6,.9);squish(S('eyes')+2.0,.8,.7);hit('heart',S('eyes')+.7,.7,d=1.4)
cueM(M('open_a'),S('guard')-.02,S('guard')+1.42,.80,4.6,.02,.02);steps(S('guard')+.42,3,.15,.5);whoosh(S('guard')+.45,.4,.35);squish(S('guard')+.02,.7,.8);thump(S('guard')+.71,1.0,55,1.0);squish(S('guard')+.71,.9,.75);hit('riser',S('guard')+.3,.6,o=.7,d=1.1);squish(S('guard')+1.42,1.2,.9);wv('splash2',S('guard')+1.38,.6,o=.5,d=.55);thump(S('guard')+1.42,.9,62,1.0)
for j in range(4):squish(S('guard')+1.62+j*.25,.34-.06*j,1.2+.1*j)
hit('heart',S('guard')+1.95,.5,d=.8)
cueM(M('yes_a'),S('blind')+.30,S('tick')+1.15,.60,4.2,.10,.02)
for t0,f in((.70,520),(1.42,560),(3.12,480)):pop(S('blind')+t0,f,.40);pop(S('blind')+t0+.10,f*1.3,.30)
pop(S('blind')+1.17,300,.45);chime(S('blind')+1.20,(1319,988),.26)
for j in range(4):whoosh(S('blind')+2.12+j*.21,.18,.16,800,5200)
squish(S('blind')+3.02,.75,1.5);squish(S('blind')+3.24,.5,1.7);squish(S('blind')+3.45,.3,1.9);chime(S('blind')+3.55,(1047,1568),.22)
# he hears her answer again, and understands it one beat too late
e_=rd(B+'ep02/vf/14.wav')[:int(1.02*SR),:1];e_=flt(e_,'band',[420,3400]);e_=fade(norm(e_*np.ones((1,2)),.10),.01,.08);put(vo,e_,S('tick')+.40,.78);put(vo,e_[:,::-1],S('tick')+.52,.30);i=int((S('tick')+.40)*SR);duck[i:i+int(.9*SR)]=1
sweep(S('tick')+1.10,900,60,.35,.5);hit('hit',S('tick')+1.15,1.2);bell(S('tick')+1.15,131,.9,2.2);hit('glitch',S('tick')+1.17,.6,d=.6);hit('heart',S('tick')+1.35,.95,d=1.0);hit('riser',S('tick')+1.3,.45,o=.8,d=1.1)
cueM(M('theme_a'),S('bounce')-.02,S('fly')+.12,.95,21.6,.02,.10);steps(S('bounce')+.02,5,.18,.6);whoosh(S('bounce')+.84,.46,.4);squish(S('bounce')+1.32,1.1,.75);sweep(S('bounce')+1.36,260,70,.42,.45);boing(S('bounce')+1.92,1.0);wv('wh3',S('bounce')+1.86,.6,o=.3,d=.9);whoosh(S('bounce')+1.95,.8,.5,300,5200);squish(S('bounce')+2.0,.6,1.3)
cueM(M('city_a'),S('fly')-.05,S('skid')+.42,1.0,14.0,.10,.02);wv('wind1',S('fly')-.1,.55,o=10.5,d=3.6,fi=.3,fo=.3);chime(S('fly')+1.75,(1568,1976,2349),.22);wv('flap' if 0 else 'wh1',S('fly')+.4,.2);whoosh(S('fly')+2.5,1.1,.35,300,2600)
sweep(S('skid')+.02,1300,300,.40,.35);wv('boom',S('skid')+.40,.8,d=1.2,fo=.5);wv('crash',S('skid')+.05,.6,d=1.6);noise(S('skid')+.45,1.2,350,3600,2.6,.55)
for t0,g in((.873,.9),(1.326,.7),(1.78,.5)):thump(S('skid')+t0,g,92,1.0);noise(S('skid')+t0,.12,300,3200,35,g*.7)
noise(S('skid')+1.45,.6,700,4200,4,.30);hit('heart',S('skid')+1.7,.7,d=.9);bed('void',S('skid')+.5,S('one'),.55,fi=.5,fo=.05)
cueM(M('death_a'),S('fadem')-.35,S('dive')+.15,.95,31,.35,.15);hit('glitch',S('fadem')+.20,.42,d=.5);hit('heart',S('fadem')+.3,.95,d=2.8);wv('glass',S('fadem')+.6,.20,o=.2,d=2.4,hp=2200,fi=.6,fo=.5);sweep(S('fadem')+.4,1100,300,2.4,.14);wv('soul',S('fadem')+1.7,.35,o=1.2,d=1.6,fi=.3,fo=.4)
cueM(M('open_a'),S('dive')-.02,S('one')+.02,.85,4.2,.03,.02);steps(S('dive')+.03,4,.15,.7);whoosh(S('dive')+.58,.7,.5,250,3600);hit('riser',S('dive')+.7,.75,o=.35,d=1.7);hit('heart',S('dive')+1.2,.9,d=1.2);hit('glitch',S('dive')+2.03,.6,d=.4)
# 5. the second nobody else has: the whole town holds its breath
hit('hit',S('one')+.0,.9);x=q(1.5);put(fx,fade(st(np.sin(2*np.pi*3300*x))*.010,.15,.4),S('one')+.05);hit('heart',S('one')+.32,.95,d=1.0);sweep(S('one')+1.36,60,42,1.4,.85);wv('boom',S('one')+1.42,.55,d=1.6,fo=.8,lp=420);x=q(1.55);put(fx,fade(st(sum(np.sin(2*np.pi*f*x+i_)*a for i_,(f,a) in enumerate(((392,.5),(587,.35),(784,.3),(1175,.18)))))*.05,.6,.05),S('one')+1.45);hit('riser',S('one')+1.85,.6,o=1.0,d=1.15)
wv('boom',S('deliver')+.22,1.2,d=2.6,fo=1.0);hit('hit',S('deliver')+.24,1.3);thump(S('deliver')+.24,1.2,52,.8);chime(S('deliver')+.26,(784,988,1175,1568,1976),.5);noise(S('deliver')+.26,.6,120,1500,5,.5);cueM(M('theme_a'),S('deliver')+.22,S('deliver')+1.95,1.0,25.6,.01,.12);wv('gleam',S('deliver')+.1,.35,o=1.4,d=2.0);whoosh(S('deliver')+.44,.32,.3,900,6000);chime(S('deliver')+.70,(2093,2637),.22)
cueM(M('bo_a'),S('deliver')+1.88,Z('deliver')+.1,.70,2.0,.08,.2);hit('heart',S('deliver')+2.05,.6,d=1.1);wv('shatter',S('deliver')+2.60,.42,o=.0,d=1.3,hp=700);sweep(S('deliver')+3.12,900,120,.5,.35);thump(S('deliver')+3.45,.5,70,1.0)
cueM(M('stairs_a'),S('saved')-.05,S('horn')+.12,.88,16.0,.10,.25);steps(S('saved')+.05,2,.30,.35);chime(S('saved')+.40,(988,1319,1568),.30);noise(S('saved')+1.42,.10,700,5200,55,.75);thump(S('saved')+1.42,.5,170,1.4)
# 6. the hero
horn(S('horn')+.03,(196,294,392),.62,.62);horn(S('horn')+.70,(262,392,523),1.35,.66);horn(S('hero')+.2,(294,440,587),1.1,.42)
put(fx,fade(walla(S('see')+1.0-S('horn'),7,5000),.3,.15),S('horn')+.2,.55);put(fx,fade(claps(S('see')+.9-S('hero'),13,10),.2,.15),S('hero')+.1,.38);cueM(H,S('horn')+.2,S('see')+1.05,.72,54,.2,.05)
for j in range(6):thump(S('horn')+.55+j*.13,.3,75,1.1)
for j in range(5):thump(S('hero')+.2+j*.62,.42,85,.7)
hit('hit',S('see')+1.0,.9);sweep(S('see')+1.0,360,60,.7,.35);hit('heart',S('see')+1.2,.8,d=1.3)
for t0,g in((.0,.45),(.38,.8),(.76,.75),(1.14,.65),(1.42,.4)):bell(S('cupfall')+t0,1480,g*.55,.5);thump(S('cupfall')+t0,g*.45,160,1.0)
cueM(D,S('cupfall')-.1,S('offer')+.1,.55,8,.4,.6);bed('void',S('cupfall')+1.2,S('name')+.35,.60,fi=.4,fo=.4);hit('heart',S('cupback')+.05,.45,d=1.2);hit('heart',S('cupback')+1.2,.7,d=2.2);hit('ding',S('stare')+.5,.35);hit('riser',S('stare')+.4,.4,o=.6,d=1.8)
cueM(H,S('offer'),S('dejavu')+.05,.52,30,.3,.05);hit('hit',S('dejavu')+.05,.85);hit('glitch',S('dejavu')+.3,.45,d=.7);bed('void',S('dejavu'),Z('dejavu'),.6,fi=.1,fo=.2);hit('heart',S('dejavu')+.35,.95,d=2.0)
cueM(H,S('take')+.05,S('found')+.7,.75,54,.05,.9);put(fx,fade(walla(1.9,8,5000),.10,1.0),S('take')+.9,.70);put(fx,fade(claps(2.2,11,12),.1,1.2),S('take')+.95,.42);chime(S('take')+.95,(784,988,1175,1568),.35)
cueM(D,S('found')+.1,Z('found'),.80,30,.8,.9);hit('heart',S('found')+.3,.55,d=1.7);hit('hit',S('found')+1.5,.55);hit('riser',S('found')+2.4,.55,o=.7,d=1.2);bed('void',S('found')+2.4,Z('found'),.65,fi=.8,fo=.8);hit('hit',S('found')+3.58,1.15);hit('thunder',S('found')+3.58,.6);hit('heart',S('found')+3.7,.8,d=2.0,fo=.6);hit('ding',S('found')+4.35,.35)
# light air so no place is dead silent
air=flt(rg.standard_normal((N,2)),'band',[250,1600]);mus+=norm(air)*.05
tl=np.arange(N)/SR;pts=[(0,1),(S('flip'),1.2),(S('fade2'),1.4),(S('lift'),1.55),(S('gui1')+.1,1.5),(S('hush')+.6,1.3),(S('hush')+1.3,1.3),(S('hush')+1.6,2.0),(S('pamcu'),1.5),(S('clock'),1.6),(S('solve')+1.9,1.4),(S('burst'),1.35),(S('slam')+.7,1.3),(S('slam')+1.0,1.1),(S('guard'),1.4),(S('blind'),1.6),(S('tick')+1.1,1.3),(S('tick')+1.2,1.0),(S('fly'),1.0),(S('skid')+.5,1.1),(S('fadem')+.3,1.6),(S('dive'),1.1),(S('one'),1.0),(S('one')+.4,1.5),(S('one')+2.8,1.4),(S('deliver')+.2,1.0),(S('deliver')+1.8,1.0),(S('deliver')+2.2,1.7),(S('saved'),1.55),(S('horn')-.1,1.4),(S('horn')+.2,1.15),(S('see')+1.0,1.2),(S('cupfall'),2.0),(S('cupback'),1.7),(S('stare'),2.2),(S('offer')+.2,1.5),(S('dejavu')+.1,1.6),(S('take')+.3,1.4),(S('take')+1.0,1.1),(S('found')+.5,1.9),(S('found')+3.4,1.5),(S('found')+3.7,1.1),(TOTAL,1.2)]
gn=np.interp(tl,*zip(*pts))[:,None];mus*=gn;fx*=gn
for b_ in(mus,fx):lo=flt(b_,'low',150);b_-=lo*.45   # not boomy on a phone
y=vo*1.55+mus*(1-.62*duck)[:,None]*.75+fx*(1-.45*duck)[:,None]*.8;y=np.tanh(y*1.9)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','highpass=f=32,loudnorm=I=-14.3:TP=-2:LRA=11','-ar','48000',B+'ep02/mix4.wav'],input=y.astype('f4').tobytes(),check=True)
s=duck>.9;r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);print('voice',round(r(vo[s]*1.55),1),'bed under voice',round(r((mus*(1-.62*duck)[:,None]*.75+fx*(1-.45*duck)[:,None]*.8)[s]),1))
yy=np.abs(y).max(1);w=SR//2;lev=[round(r(y[i:i+w]),0) for i in range(0,N-w,w)];print('quietest half seconds',sorted((v,i/2) for i,v in enumerate(lev))[:8])

P_=lambda a,b:round(20*np.log10(np.sqrt((np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',B+'ep02/mix4.wav','-f','f32le','-ac','1','-'],capture_output=True).stdout,'f4')**2).mean())+1e-6),1)
print({e[0]:P_(S(e[0]),Z(e[0])) for e in E})
