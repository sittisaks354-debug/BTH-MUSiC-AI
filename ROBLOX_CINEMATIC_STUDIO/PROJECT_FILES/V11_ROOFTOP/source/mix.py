import re
s=open('../v12/mix.py').read()
h,t=s.split("X=B+'v8/sx/'\n");t=t[t.index("e=np.minimum(1,(N"):]
h=h.replace("D=8.4","D=16.0")
ST=dict(match=2.208,eyes=4.208,opn=6.0,behind2=8.292,turn=10.792,kcu2=13.292)
b='''X=B+'v8/sx/'
r=rd(X+'rain.mp3');put(np.vstack([r,r,r])[:N],0,.40,.3,.9,0)
v=rd(X+'void.mp3');put(np.vstack([v]*3)[:int(S*10)],6.0,.32,1.5,1,0)
t=np.arange(N)/S;dr=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.4*t+np.sin(t)))*np.clip((t-4)/10,0,1)**1.2*.07;o+=dr[:,None]
# sad three-note piano figure, stops at the reveal
def pn(f,t0,g):
    n=int(2.2*S);q=np.arange(n)/S;w=sum(np.sin(2*np.pi*f*k*q)*a*np.exp(-q*(1.6+k*.9)) for k,a in((1,1),(2,.45),(3,.2),(4,.08)))*np.minimum(1,q*250);put(np.stack([w,w],1),t0,g,.002,.4)
for f,q in((440,.15),(523.25,.75),(659.26,1.35),(587.33,2.25),(523.25,2.95),(440,3.6)):pn(f,q,.10)
# engaged tone (Thai busy: 400 Hz, .5 on .5 off), phone-speaker band
for k in range(4):
    q=np.arange(int(.38*S))/S;w=np.sin(2*np.pi*400*q)+.2*np.sin(2*np.pi*1200*q);put(np.stack([w,w],1),.35+k*.75,.085,.01,.02)
# breaths made from filtered noise
def br(t0,d,g,inh=1):
    n=int(d*S);w=np.random.RandomState(int(t0*100)).randn(n);F=np.fft.rfft(w);f=np.fft.rfftfreq(n,1/S);F*=np.exp(-((f-(1700 if inh else 1100))/900)**2)+.35*np.exp(-((f-3300)/700)**2);w=np.fft.irfft(F,n);q=np.linspace(0,1,n);w*=(q**1.4*(1-q)**.35 if inh else q**.3*(1-q)**1.3);put(np.stack([w,w],1),t0,g,.02,.05)
br(1.45,.5,.10,0);br(4.50,.38,.24);br(5.1,.6,.10,0);br(6.95,.4,.16);br(9.65,.35,.26);br(11.6,.3,.16);br(12.0,.35,.10,0);br(12.5,.3,.14)
put(rd(X+'vib.mp3')[:int(.5*S)],2.45,.10)
put(rd(X+'box.mp3'),6.25,.30);q=rd(X+'riser.mp3');put(q[:int(1.6*S)],7.0,.12,.4,.4)
g=t-6.5;sh=sum(np.sin(2*np.pi*f*t)*a for f,a in((523,.5),(784,.35),(1175,.2)))*np.clip(g/.8,0,1)*np.exp(-np.clip(g-1.3,0,9)*.8)*.02;o+=sh[:,None]
put(rd(X+'thunder.mp3')[:int(4*S)],8.80,.42,.01,1.5)
for k in range(9):
    n=int(.16*S);w=np.random.RandomState(k).randn(n)*np.exp(-np.arange(n)/S*38);w=np.convolve(w,np.ones(28)/28,'same');put(np.stack([w,w],1),(9.2,9.75,10.3,11.42,11.72,12.05,13.45,14.0,14.7)[k],(.16,.19,.22,.16,.16,.16,.2,.18,.15)[k])
hh=rd(X+'heart.mp3');put(np.vstack([hh]*3)[:int(4.6*S)],10.6,.22,.4,.5)
o*=np.where(t>13.45,.72,1)[:,None]
vo=rd(B+'v9/vf/13.wav');put(vo,13.62,.80,.01,.05)
'''
exec(h+b+t)
