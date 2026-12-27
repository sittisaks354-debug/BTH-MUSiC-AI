import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;TM=json.load(open('timing.json'));N=int(TM['total']*SR);rg=np.random.default_rng(7)
st={s['id']:s['start'] for s in TM['shots']}
def flt(x,k,f):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def T(d):return np.arange(int(d*SR))/SR
mus=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,x,t,g=1,pan=0):
    i=int(t*SR);
    if i>=N:return
    x=x[:N-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41;b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
hz=lambda m:440*2**((m-69)/12)
def piano(m,d=3):
    t=T(d);f=hz(m);x=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(1.1+.55*k))/k**1.5 for k in range(1,8));return x*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.1)
def pad(ms,d,a=1,cut=1400,br=.0):
    t=T(d);x=np.zeros_like(t)
    for m in ms:
        for dt in(-.06,.0,.07):
            f=hz(m+dt);x+=sum(np.sin(2*np.pi*f*k*t+rg.random()*6)/k for k in range(1,9))
    x=flt(x/len(ms)/3,'low',cut);return x*np.minimum(1,t/a)*np.minimum(1,(d-t)/a)
def boom(d=2.2,f=55):
    t=T(d);return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*9))/9))*np.exp(-t*2.2)+flt(rg.standard_normal(len(t)),'low',300)*np.exp(-t*7)*.9
def thunder(d=3.4):
    t=T(d);n=rg.standard_normal(len(t));return flt(n,'low',170)*3*np.exp(-t*1.1)*(1+.6*np.sin(t*9+rg.random()*6))*np.minimum(1,t/.03)+flt(n,'high',900)*np.exp(-t*16)*.5
def whoosh(d,up=1):
    t=T(d);n=rg.standard_normal(len(t));e=np.sin(np.pi*(t/d)**(1.8 if up else .7));return (flt(n,'low',900)*(1-t/d*.5)+flt(n,'band',[700,3500])*t/d*.6)*e
def click(f=900,d=.06):
    t=T(d);return np.sin(2*np.pi*f*t)*np.exp(-t*70)
def step(wet=1):
    t=T(.16);return flt(rg.standard_normal(len(t)),'low',420)*np.exp(-t*38)*1.7+wet*flt(rg.standard_normal(len(t)),'band',[1500,5000])*np.exp(-t*30)*.22
def ring():
    t=T(.8);return (np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1108*t))*(np.sin(2*np.pi*11*t)>0)*.35*np.minimum(1,(.8-t)/.05)
def buzz():
    t=T(.35);return np.sign(np.sin(2*np.pi*150*t))*.25*np.minimum(1,(.35-t)/.05)
def bell(f,d=2.5):
    t=T(d);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*(1.6+i))*a for i,(r,a) in enumerate([(1,1),(2.01,.5),(2.98,.3),(5.4,.15)]))
# rain bed per shot
lv={1:.55,2:.3,3:.8,4:.12,5:.12,6:.6,7:.5,8:.05,9:.45,10:.4,11:.3,12:.5,13:.5,14:.85,15:.9,16:.3,17:.8,18:.95,19:.7,20:.6,21:.6,22:.75,23:.85,24:.9,25:.95,26:.8,27:.3,28:.45,29:.25}
env=np.zeros(N)
for s in TM['shots']:env[int(s['start']*SR):int((s['start']+s['dur'])*SR)]=lv.get(s['id'],0)
k=int(.12*SR);c=np.cumsum(np.pad(env,(k,0)));env=(c[k:]-c[:-k])/k
for ch in(0,1):
    n=rg.standard_normal(N);fx[:,ch]+=(flt(n,'band',[500,7000])*.085+flt(n,'low',400)*.09)*env
for f in[.8,5.4,68.6,71.4,83.2,86.1,103.6,112.6,123.2,127.9,131.6,137.4]:add(fx,thunder(),f+.05,.34,rg.uniform(-.5,.5))
add(fx,whoosh(4),0,.5);add(mus,boom(3),4,.9);add(fx,whoosh(.9),3.2,.6)
t=T(5);eng=lambda d,f:flt(sum(np.sin(2*np.pi*f*k*T(d)+np.sin(T(d)*40)*.3)/k for k in range(1,9)),'low',700)*np.minimum(1,T(d)/.2)*np.minimum(1,(d-T(d))/.2)
add(fx,eng(5,62),st[3],.10);add(fx,eng(5,74),st[14],.12)
t=T(.5);add(fx,(flt(rg.standard_normal(len(t)),'low',500)*np.exp(-t*18)*3+click(120,.5)*1.2),st[5]+.3,.8)
add(fx,buzz(),st[6]+.15,.5);add(fx,buzz(),st[6]+.6,.5)
t=T(1.5);add(fx,flt(np.sign(np.sin(2*np.pi*(62*t+4*np.sin(t*9)+2*np.sin(t*23)))),'low',330)*np.sin(np.pi*t/1.5)*(.6+.4*np.sin(t*31)),st[7]+2.4,.33)
add(fx,click(1400),st[10]+3.05,.35)
add(fx,ring(),st[11]+.05,.5);add(fx,click(700),st[11]+1,.5)
t=T(4);fl=np.array([.2+.8*(rg.random()>.4) for _ in range(45)]);add(fx,flt(np.sign(np.sin(2*np.pi*100*t)),'high',900)*fl[(t*11).astype(int)]*.1,st[16],.5)
t=T(.9);add(fx,flt(np.sign(np.sin(2*np.pi*(260+90*np.sin(t*7)+t*160)*t)),'band',[300,2200])*np.sin(np.pi*t/.9)*.35,st[17]+.1,.4)
add(fx,whoosh(.5),st[19]+.4,.15);add(fx,step(0),st[21]+.4,.5)
for i,f in enumerate([523,784,1046,1568]):add(fx,bell(f),st[21]+1.2+i*.12,.09)
add(mus,boom(2.6,48),st[22]+.8,1.0);add(fx,step(0),st[23]+.8,1.0)
for i in range(6):add(fx,step(),st[24]+.3+i*.79,.75)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def feet(sid,dist,stride_,wet,g,d):
    # foot contact = leg phase pi/2 + n*pi, same formula as the picture
    q=np.linspace(0,d,int(d*400));p=np.floor(dist(q)/stride_+.5)
    for i in np.nonzero(np.diff(p))[0]:add(fx,step(wet),st[sid]+q[i],g,.18*(-1)**int(p[i+1]))
L_=.98*np.pi
feet(15,lambda q:1.17*(ss(-.3,1.35,q)-ss(-.3,1.35,0)*(1-ss(0,1.35,q))),L_*np.sin(.34),1,.5,1.6)
feet(16,lambda q:1.6275*q,.7,0,.6,4);feet(17,lambda q:2.8*ss(.8,1.7,q),L_*np.sin(.46),1,.55,2)
feet(18,lambda q:2.8*ss(0,3,q),L_*np.sin(.42),1,.5,3.2);feet(25,lambda q:2.8*ss(.2,2.6,q),L_*np.sin(.44),1,.5,2.8)
def rustle(d=.32):
    t=T(d);n=rg.standard_normal(len(t));return flt(n,'band',[900,5200])*np.sin(np.pi*t/d)**1.5*(.7+.3*np.sin(t*70))*.5
def thud(g=1):
    t=T(.35);return (np.sin(2*np.pi*(62*t+4*np.exp(-t*30)))*np.exp(-t*15)+flt(rg.standard_normal(len(t)),'low',600)*np.exp(-t*40)*.8)*g
for sid,ts in{4:[0,1.7,2.6],5:[.35,2.75],6:[.55],7:[.1,2.5],8:[2.3],9:[1.2,3.4],12:[.08,.34],13:[.2],17:[.5,2.6,3.6],20:[.25],21:[.3,1.35],23:[.05,.35],24:[1.9,2.45],25:[.2,2.5],27:[.6,1.6],29:[.5],34:[1.6]}.items():
    for x in ts:add(fx,rustle(.26+.1*rg.random()),st[sid]+x,.42,rg.uniform(-.25,.25))
add(fx,thud(),st[12]+.78,.8);add(fx,thud(),st[23]+.8,.5);add(fx,whoosh(.35),st[23]+.28,.4);add(fx,whoosh(.5),st[24]+2.35,.35)
for sid,x in((4,.6),(10,.5),(14,.5)):add(fx,bell(1046,.6),st[sid]+x,.06);add(fx,bell(1568,.7),st[sid]+x+.08,.05)
def wind(a,b,g):
    d=b-a;t=T(d);n=flt(rg.standard_normal(len(t)),'band',[140,700])*(.6+.4*np.sin(t*.9+np.sin(t*.37)*2));add(fx,n*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8),a,g)
wind(st[15],st[16],.16);wind(st[17],st[28],.2);wind(st[28],st[30],.4);wind(st[35],st[35]+5,.1)
def heart():
    t=T(.5);x=np.sin(2*np.pi*48*t)*np.exp(-t*16);y=x.copy();j=int(.18*SR);y[j:]+=x[:-j]*.7;return y
for i in range(5):add(fx,heart(),st[26]+i*1.0,1.0)
add(fx,heart(),st[27]+.3,1.5);add(fx,whoosh(1.6),st[27]+2.2,.8);add(mus,boom(2.6,44),st[28],1.1);add(fx,whoosh(5,0),st[28],.45);add(fx,whoosh(4.6,0),st[29],.22)
add(fx,flt(ring(),'low',2500),st[30]+.5,.35);add(fx,flt(ring(),'low',1600),st[30]+2.1,.22)
add(fx,whoosh(2),st[31]-.3,.4)
for i,f in enumerate([392,587,784,1174]):add(fx,bell(f,3),st[31]+.3+i*.18,.11)
for tt in(st[31]+1.1,st[32]+2.2,st[33]+.1):add(fx,bell(1318,.8),tt,.12);add(fx,bell(1760,.8),tt+.09,.1)
add(fx,bell(220,1),st[32]+4,.25)
t=T(.65);add(fx,flt(np.sign(np.sin(2*np.pi*np.repeat(rg.uniform(80,1900,40),800)[:len(t)]*t))*.6+rg.standard_normal(len(t))*.5,'band',[200,6000]),st[33]+1.9,.35)
add(fx,whoosh(1.2),st[33]+4,.6)
for i in range(16):
    t=T(.09);b=2600+rg.random()*1800;add(fx,np.sin(2*np.pi*(b*t+2500*t*t*rg.choice([-1,1])))*np.sin(np.pi*t/.09),st[34]+.3+rg.random()*8,.07,rg.uniform(-.8,.8))
t=T(1.9);add(fx,flt(np.sign(np.sin(2*np.pi*(95*t-14*t*t)))+rg.standard_normal(len(t)),'band',[90,1100])*np.sin(np.pi*(t/1.9)**.6),st[35]+.9,.3,.3)
# music
add(mus,pad([38,45,50],4.2,.3,700),0,.5);add(mus,pad([38,41,45,50,57],3.2,.2,2200),4,.45)
for i,m in enumerate([62,65,69,74]):add(mus,piano(m),4.2+i*.3,.14)
ch=[[53,57,60,64],[48,55,60,64],[50,57,60,65],[46,53,58,62]];mel=[72,69,67,64,67,72,69,65,74,72,69,65,70,69,65,62]
a=st[3];b=st[11];bar=(b-a)/12
for i in range(12):
    c=ch[i%4];add(mus,pad([x for x in c[:3]],bar+.6,.5,800),a+i*bar,.16)
    for j in range(8):add(mus,piano(c[[0,2,3,2,1,2,3,2][j]],2.2),a+(i+j/8)*bar,.055)
    if i>=3:
        for j in range(2):add(mus,piano(mel[(i*2+j)%16],3),a+(i+j/2)*bar,.13)
for i in range(4):
    c=ch[i%2];p=(st[13]+2.3-st[11])/16
    for j in range(4):add(mus,piano(c[j]+12,.9),st[11]+(i*4+j)*p,.08)
drone=lambda a,b,ms,g,cut:add(mus,pad(ms,b-a,1.2,cut),a,g)
t0=st[13]+3.4;t=T(3.5);add(mus,flt(sum(np.sin(2*np.pi*hz(m)*t*(1-.012*t)) for m in(60,63,66)),'low',900)*np.exp(-t*.7),t0,.14)
drone(t0,st[17],[33,40,45],.42,420);drone(st[17],st[22]+.8,[33,34,45],.38,520)
for i in range(9):add(mus,piano([69,70][i%2],3),st[14]+1+i*3.2,.07)
drone(st[23],st[27],[31,37,43,44],.5,650)
n=0;x=st[24]
while x<st[27]:add(mus,boom(.5,60),x,.32+.2*(n%4==0));x+=.55-.012*n*(n<15);n+=1
t=T(st[27]-st[25]);add(mus,flt(sum(np.sin(2*np.pi*(hz(m)*t*(1+t/len(t)*0)+18*t*t)) for m in(57,58,63)),'low',2600)*(t/t[-1])**2,st[25],.16)
for i,m in enumerate([72,69,65,62,69,65]):add(mus,piano(m,4),st[28]+1.2+i*1.35,.15)
drone(st[28]+.3,st[30]+1,[50,57,62],.2,800)
drone(st[31],st[34],[38,45,50,57,64],.42,2000);
for i in range(30):add(mus,bell(hz([74,81,86,88,81][i%5]),1.6),st[31]+.8+i*.52,.028,(-1)**i*.5)
for i,c in enumerate([[50,57,62,66],[55,59,62,67],[57,61,64,69],[50,57,62,66,74]]):add(mus,pad(c,2.9 if i<3 else 3,.25,3200),st[34]+.3+i*2.05,.42)
for i,m in enumerate([74,78,81,86,83,79,81,85,88,86]):add(mus,piano(m,2.5),st[34]+.4+i*.78,.15)
add(mus,boom(2.5,58),st[35]+3,.7)
# reverb on music
t=T(1.8)
for ch_ in(0,1):
    ir=rg.standard_normal(len(t))*np.exp(-t*3.6);ir/=np.sqrt((ir**2).sum());mus[:,ch_]+=fftconvolve(mus[:,ch_],flt(ir,'low',4500))[:N]*.28
# voice
vo=np.zeros((N,2));duck=np.zeros(N)
for l in TM['lines']:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"voice/{l['i']}.wav",'-f','f32le','-'],capture_output=True).stdout,'f4');add(vo,x,l['t'],1)
    a=int((l['t']-.12)*SR);duck[max(0,a):int((l['t']+l['dur']+.15)*SR)]=1
k=int(.15*SR);c=np.cumsum(np.pad(duck,(k//2,k-k//2)));duck=((c[k:]-c[:-k])/k)[:N,None]
rms=lambda x:np.sqrt((x[np.abs(x).max(1)>.01]**2).mean())
mus*=.085/rms(mus);fx*=.075/rms(fx)
mix=vo*1.25+mus*(1-.6*duck)+fx*(1-.45*duck)
s=int(st[30]*SR);mus_=0
f=int(.7*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];mix=np.tanh(mix*1.05)
print('rms vo',rms(vo),'peak',np.abs(mix).max())
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:a','pcm_s16le','mix6.wav'],input=mix.astype('f4').tobytes(),check=True)
