import json,os,subprocess,numpy as np
from edl import *
os.chdir('/tmp/claude-0/s/924393148190/scratchpad/sr')
json.dump(dict(total=TOTAL,shots=[dict(id=e[0],start=ST[e[0]],dur=e[3]) for e in E],lines=[]),open('timing.json','w'))
exec(open('../ep1/sound6.py').read().split('# rain bed per shot')[0])
V='/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/PROJECT_FILES/EP1_V2/voice/%d.wav'
rd=lambda f,ch:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','48000','-ac',str(ch),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,ch)
vo=np.zeros((N,2));duck=np.zeros(N)
for e in E:
    if e[9]:
        v=rd(V%e[9],1)[:,0];i=int((ST[e[0]]+e[10])*SR);vo[i:i+len(v)]+=v[:,None];duck[max(0,i-9600):i+len(v)+9600]=1
        # small reverb so the voice sits in the space
        ir=rg.standard_normal(int(.9*SR))*np.exp(-T(.9)*7);w=fftconvolve(v,flt(ir,'band',[300,4000]))[:N-i];w*=.10*np.abs(v).max()/np.abs(w).max();vo[i:i+len(w)]+=w[:,None]
k=int(.25*SR);c=np.cumsum(np.pad(duck,(k,0)));duck=(c[k:]-c[:-k])/k
env=np.interp(np.arange(N)/SR,[0,ST[2],ST[3],ST[9],ST[13],ST[15],ST[16],TOTAL],[.5,.4,.75,.6,.4,.6,.35,.2])
for ch in(0,1):
    n_=rg.standard_normal(N);fx[:,ch]+=(flt(n_,'band',[700,6500])*.085+flt(n_,'band',[150,500])*.05)*env
for i in range(110):
    q=T(.09);add(fx,np.sin(2*np.pi*(1500+rg.uniform(0,1600))*q*(1-q*2))*np.exp(-q*70),rg.uniform(.2,ST[16]),.045,rg.uniform(-.9,.9))
hp=lambda x,f=90:flt(x,'high',f)
for f in FL:add(fx,hp(thunder(),70),f+.2,.34,rg.uniform(-.4,.4))
def cue(f,a,b,g,o,fi,fo):
    m=rd(f,2);d=b-a;i=int(o*SR);m=m[i:i+int(d*SR)].copy();m=np.stack([flt(m[:,c],'high',110) for c in(0,1)],1);q=np.arange(len(m))/SR;m*=(np.minimum(1,q/fi)*np.minimum(1,np.maximum(0,(len(m)/SR-q)/fo)))[:,None]*g/(np.sqrt(np.mean(m**2))+1e-6)*.1
    j=int(a*SR);mus[j:j+len(m)]+=m[:N-j]
D='../script/mus/dark.audio';cue(D,0,ST[3]+.1,1.15,24,.05,.15);cue(D,ST[3]+.3,ST[7]+.9,.6,8,.8,.1);cue(D,ST[8],ST[16]+.15,1.2,30,.8,.12);cue('../script/mus/home.audio',ST[16]+1.8,TOTAL,.7,30,.3,.9)
add(fx,whoosh(1.0),0,.7);add(mus,hp(boom(2,62),45),0,.55);add(fx,whoosh(.5),ST[3]-.3,.45)
for e in E[3:]:add(fx,whoosh(.28),max(0,ST[e[0]]-.16),.16,rg.uniform(-.5,.5))   # light air on each cut
for i,f in enumerate([660,880]):add(fx,bell(f,1.2),ST[4]+.15+i*.11,.10)              # delivery-app ping
for i,f in enumerate([523,784,1046]):add(fx,bell(f),ST[5]+.05+i*.10,.08)
q=T(1.3);add(fx,flt(np.sign(np.sin(2*np.pi*(180+70*np.sin(q*6)+q*90)*q)),'band',[300,2400])*np.sin(np.pi*q/1.3)*.3,ST[7]+.3,.3)
add(mus,hp(boom(2.2,58),45),ST[7]+.95,.65);add(mus,hp(boom(1.8,58),45),ST[10],.5)
for a in np.arange(ST[8],ST[13],.86):add(fx,click(78,.2),a,.45);add(fx,click(70,.2),a+.2,.3)
for t0 in(ST[2]+.05,ST[14]+.05):add(fx,hp(whoosh(1.6),200),t0,.55);[add(fx,bell(f,1.6),t0+.1,.05) for f in(1244,1661)]
add(fx,hp(whoosh(3.2),150),ST[15]+.35,.7);add(mus,hp(boom(2.4,55),45),ST[16]-.05,.8)
add(fx,ring(),ST[16]+.3,.45);add(fx,buzz(),ST[16]+.3,.25);add(fx,ring(),ST[16]+1.1,.4)
add(fx,click(1400,.1),ST[16]+1.82,.4);gq=T(.3);add(fx,np.sign(np.sin(2*np.pi*140*gq))*rg.standard_normal(len(gq))*np.exp(-gq*9)*.3,ST[16]+2.3,.6);add(mus,hp(boom(1.6,65),45),ST[16]+2.3,.8)
bed=mus*1.0*(1-.55*duck)[:,None]+fx*(1-.45*duck)[:,None];vo=vo+.35*np.stack([flt(vo[:,c],'band',[1800,5000]) for c in(0,1)],1);y=np.tanh((vo*1.3+bed)*.8)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-15:TP=-2.5:LRA=11','-ar','48000','mix4.wav'],input=y.astype('f4').tobytes(),check=True)
r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);s=duck>.9;print(TOTAL,'voice',round(r(vo[s]),1),'bed',round(r(bed[s]),1))
