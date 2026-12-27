import json,numpy as np,subprocess
sh=json.load(open('shots.json'));t=0;ss_=[]
for x in sh:x['st']=t;t+=x['dur'];ss_.append(dict(id=x['n'],start=x['st'],dur=x['dur']))
json.dump(dict(total=t,shots=ss_,lines=[]),open('timing.json','w'))
src=open('../ep1/sound6.py').read().split('# rain bed per shot')[0];exec(src)
X={x['n']:x for x in sh}
rd=lambda f,ch:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','48000','-ac',str(ch),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,ch)
off={1:.5,9:.3,16:.8,18:1.2,25:2.6,29:1.2,31:1.4,33:2.2,34:1.4,36:1.6,26:1.6,24:2.8,28:1.6,40:1.4,41:.5,8:.3,30:1.2,39:2,38:1,35:1.2}
vo=np.zeros((N,2));duck=np.zeros(N)
for n,x in X.items():
    if not x['l']:continue
    v=rd(f'voice/{n}.wav',1)[:,0];o=min(off.get(n,.6),x['dur']-x['len']-.25);x['vt']=x['st']+max(.1,o);i=int(x['vt']*SR);v=v[:N-i];vo[i:i+len(v)]+=v[:,None];duck[max(0,i-9600):i+len(v)+9600]=1
k=int(.25*SR);c=np.cumsum(np.pad(duck,(k,0)));duck=(c[k:]-c[:-k])/k
lv={1:.6,3:.8,4:.15,5:.15,6:.4,7:.4,8:.35,9:.1,10:.35,11:.05,12:.35,13:.25,14:.15,15:.5,16:.15,17:.45,18:.15,19:.8,20:.85,21:.3,22:.85,23:.75,24:.6,25:.55,26:.5,27:.8,28:.75,29:.7,30:.7,31:.35,32:.6,33:.5}
env=np.zeros(N)
for s in TM['shots']:env[int(s['start']*SR):int((s['start']+s['dur'])*SR)]=lv.get(s['id'],0)
k=int(.15*SR);c=np.cumsum(np.pad(env,(k,0)));env=(c[k:]-c[:-k])/k
for ch in(0,1):
    n_=rg.standard_normal(N);fx[:,ch]+=(flt(n_,'band',[500,7000])*.085+flt(n_,'low',400)*.09)*env
S_=lambda n:X[n]['st']
def cue(f,a,b,g,o=0,fi=.8,fo=1.2):
    m=rd(f,2);d=b-a;i=int(o*SR);m=m[i:i+int(d*SR)].copy();q=np.arange(len(m))/SR;m*=(np.minimum(1,q/fi)*np.minimum(1,np.maximum(0,(len(m)/SR-q)/fo)))[:,None]*g/ (np.sqrt(np.mean(m**2))+1e-6)*.1
    j=int(a*SR);mus[j:j+len(m)]+=m[:N-j]
H,K='mus/home.audio','mus/dark.audio'
cue(H,S_(9),S_(10)+1.5,.8,0,.8,.4);cue(H,S_(12),S_(14),.9,8);cue(H,S_(17),S_(18),.7,20)
cue(K,S_(18)+2,S_(20)+3,.6,0,2,2);cue(K,S_(22),S_(27),.8,8,3,.1);cue(K,S_(29),S_(32)+3.8,1.1,24,1,.1)
cue(H,S_(34),S_(35),.7,30,.5,1.5);cue(H,S_(40),S_(41)+1,1.05,0,.4,.8)
for a in(1,2,32.4,33,):add(fx,ring(),(S_(int(a))+(.4 if a==32.4 else .3)) if a!=2 else 1.5,.4)
add(fx,ring(),S_(33)+1.2,.32);add(mus,boom(3),S_(2),.9);add(fx,whoosh(.8),S_(2)-.7,.5)
eng=lambda d,f:flt(sum(np.sin(2*np.pi*f*k*T(d)+np.sin(T(d)*40)*.3)/k for k in range(1,9)),'low',700)*np.minimum(1,T(d)/.2)*np.minimum(1,(d-T(d))/.2)
add(fx,eng(4,62),S_(3),.1);add(fx,eng(5,74),S_(19),.1)
q=T(.5);slam=flt(rg.standard_normal(len(q)),'low',500)*np.exp(-q*18)*3+click(120,.5)*1.2
add(fx,slam,S_(5)+.2,.7);add(fx,buzz(),S_(6)+.2,.4);add(fx,click(420,.2),S_(6)+.6,.4)
q=T(1.5);add(fx,flt(np.sign(np.sin(2*np.pi*(62*q+4*np.sin(q*9)+2*np.sin(q*23)))),'low',330)*np.sin(np.pi*q/1.5)*(.6+.4*np.sin(q*31)),X[8]['vt']+X[8]['len']+.3,.4)
add(fx,bell(2200,.8),S_(13)+4.6,.12);add(fx,ring(),S_(14)-.1,.35);add(fx,slam,S_(15)+.4,.35);add(fx,whoosh(.7),S_(15)+.5,.3)
add(fx,click(700),S_(18)+4.3,.5)
for i in range(6):add(fx,click(240-i*12,.15),S_(19)+.5+i*.75,.35)
for a in(S_(20)+.8,S_(22)+.2,S_(27)+.15,S_(31)+.2):add(fx,thunder(),a,.3)
for i in range(6):add(fx,step(0),S_(21)+.3+i*.6,.55,.2*(-1)**i)
for i in range(6):add(fx,click(900+130*(i%4),.09),S_(23)+2.75+i*.18,.25)
for i in range(4):add(fx,np.sin(2*np.pi*425*T(.4))*.2*np.minimum(1,(.4-T(.4))/.02),S_(24)+.2+i*.7,.6)
for i,f in enumerate([262,392,523]):add(fx,bell(f),S_(26)+1+i*.15,.09)
add(mus,boom(2.6,48),S_(27)+.2,.9)
for a in np.arange(S_(28),S_(31),1.05):add(fx,click(55,.25),a,.6);add(fx,click(50,.25),a+.22,.4)
for i,f in enumerate([659,880,1318]):add(fx,bell(f),S_(35)+.2+i*.1,.1)
g=T(.35);add(fx,np.sign(np.sin(2*np.pi*90*g))*rg.standard_normal(len(g))*.2,S_(36)+.8,.5);add(fx,whoosh(1.6),S_(37)+2.4,.5)
wind=flt(rg.standard_normal(int(21*SR)),'band',[200,1200])*.06;add(fx,wind,S_(38),.8)
for i in range(16):
    q=T(.14);add(fx,np.sin(2*np.pi*(3000+rg.uniform(-500,900))*q+6*np.sin(q*90))*np.sin(np.pi*q/.14),S_(38)+rg.uniform(0,18),.05,rg.uniform(-.8,.8))
add(mus,boom(2,60),S_(41)+4.2,1)
# full second of silence after mother's voicemail
i=int((X[34]['vt']+X[34]['len']+.35)*SR);e=int(S_(35)*SR);w=np.linspace(1,0,min(9600,e-i));mus[i:i+len(w)]*=w[:,None];mus[i+len(w):e]=0;fx[i:e]*=0
bed=mus*1.15*(1-.5*duck)[:,None]+fx*(1-.4*duck)[:,None];y=np.tanh((vo*1.1+bed)*.8)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','mix.wav'],input=y.astype('f4').tobytes(),check=True)
json.dump(sh,open('shots.json','w'),ensure_ascii=False);r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);a=duck>.9
print('len',t,'voice dB',round(r(vo[a]),1),'bed under voice dB',round(r(bed[a]),1))
