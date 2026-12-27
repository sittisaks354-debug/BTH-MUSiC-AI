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
env=np.interp(np.arange(N)/SR,[0,.8,ST[5],ST[7],ST[8]+3,ST[10]-.4,ST[10]-.05,TOTAL],[0,.75,.75,.6,.35,.6,0,0])
for ch in(0,1):
    n_=rg.standard_normal(N);fx[:,ch]+=(flt(n_,'band',[500,7000])*.085+flt(n_,'low',400)*.09)*env
for i in range(70):
    q=T(.09);add(fx,np.sin(2*np.pi*(1500+rg.uniform(0,1600))*q*(1-q*2))*np.exp(-q*70),rg.uniform(.5,ST[10]-.6),.035,rg.uniform(-.9,.9))
for f in FL:add(fx,thunder(),f+.25,.32,rg.uniform(-.4,.4))
def cue(f,a,b,g,o,fi,fo):
    m=rd(f,2);d=b-a;i=int(o*SR);m=m[i:i+int(d*SR)].copy();q=np.arange(len(m))/SR;m*=(np.minimum(1,q/fi)*np.minimum(1,np.maximum(0,(len(m)/SR-q)/fo)))[:,None]*g/(np.sqrt(np.mean(m**2))+1e-6)*.1
    j=int(a*SR);mus[j:j+len(m)]+=m[:N-j]
D='../script/mus/dark.audio';cue(D,0,ST[3]+1,.55,8,2,.15);cue(D,ST[5],ST[10]-.1,1.0,24,1.2,.1)
for i,f in enumerate([262,392,523]):add(fx,bell(f),ST[1]+2.0+i*.15,.09)
q=T(1.5);add(fx,flt(np.sign(np.sin(2*np.pi*(180+70*np.sin(q*6)+q*90)*q)),'band',[300,2200])*np.sin(np.pi*q/1.5)*.3,ST[3]+.5,.22)
add(mus,boom(2.6,48),ST[3]+1.3,.9);add(mus,boom(2.6,44),ST[5],.6)
for a in np.arange(ST[4],ST[8],.95):add(fx,click(55,.25),a,.6);add(fx,click(50,.25),a+.22,.4)
add(fx,whoosh(3.2),ST[8]+.6,.4);add(fx,whoosh(3.4),ST[9]+.5,.6);add(mus,boom(3,40),ST[10]-.6,1.1)
add(fx,ring(),ST[10]+.35,.4);add(fx,ring(),ST[10]+1.25,.3)
bed=mus*1.1*(1-.5*duck)[:,None]+fx*(1-.4*duck)[:,None];y=np.tanh((vo*1.1+bed)*.8)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','mix2.wav'],input=y.astype('f4').tobytes(),check=True)
r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9);s=duck>.9;print(TOTAL,'voice',round(r(vo[s]),1),'bed',round(r(bed[s]),1))
