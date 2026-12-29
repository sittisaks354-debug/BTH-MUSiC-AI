"""mix.py out.wav [t1]: dialogue, inner voice, real effects, music with ducking -> stereo 48 kHz, -14 LUFS, peak below -1.5 dBFS"""
import sys,json,subprocess,numpy as np,os
from scipy.signal import butter,sosfiltfilt,sosfilt,fftconvolve,resample_poly
from scipy.io import wavfile
import edl
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';SR=48000
def rd(f,ch=1,ss=0,dur=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss else [])+(['-t',str(dur)] if dur else [])+['-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'];x=np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).astype(np.float64);return x.reshape(-1,ch) if ch>1 else x
def bp(x,lo=None,hi=None,o=2,ax=0):
    if lo:x=sosfilt(butter(o,lo,'high',fs=SR,output='sos'),x,axis=ax)
    if hi:x=sosfilt(butter(o,hi,'low',fs=SR,output='sos'),x,axis=ax)
    return x
def peakq(x,f,g,q=1.):
    A=10**(g/40);w=2*np.pi*f/SR;al=np.sin(w)/2/q;b=[1+al*A,-2*np.cos(w),1-al*A];a=[1+al/A,-2*np.cos(w),1-al/A];return sosfilt(np.array([[b[0]/a[0],b[1]/a[0],b[2]/a[0],1,a[1]/a[0],a[2]/a[0]]]),x,axis=0)
def comp(x,th=-20,ra=3.,at=.004,re=.09,mk=0):
    e=np.abs(x);k=48;m=len(e)//k;p=e[:m*k].reshape(m,k).max(1);g=np.zeros(m);s=0.;aa,ar=np.exp(-k/SR/at),np.exp(-k/SR/re)
    for i,v in enumerate(p):c=aa if v>s else ar;s=c*s+(1-c)*v;g[i]=s
    db=20*np.log10(g+1e-7);gr=np.where(db>th,(th-db)*(1-1/ra),0)+mk;return x*np.interp(np.arange(len(x)),np.arange(m)*k+k/2,10**(gr/20))
def ride(x,up=7.,dn=3.,k=.62,gate=-26.):
    """a hand on the fader: quiet syllables come up, loud ones a little down, so every word stays above the rain. pauses are left alone"""
    n=int(.012*SR);m=len(x)//n;e=np.sqrt(np.convolve((x[:m*n].reshape(m,n)**2).mean(1),np.hanning(11)/np.hanning(11).sum(),'same')+1e-12);db=20*np.log10(e);ref=np.percentile(db[db>db.max()-18],70);d=ref-db
    g=np.where(db>ref+gate,np.clip(d*k,-dn,up),0);g=np.convolve(np.pad(g,4,'edge'),np.hanning(9)/np.hanning(9).sum(),'valid');return x*10**(np.interp(np.arange(len(x)),np.arange(m)*n+n/2,g[:m])/20)
_IR={}
def ir(kind):
    """small rooms made from noise: stair (concrete stairwell), alley, roof, soul (huge), head (inner voice), kitchen"""
    if kind not in _IR:
        T,pre,lo,hi,w,sd={'stair':(1.1,.016,180,5200,.20,1),'alley':(.7,.010,250,6000,.12,2),'roof':(.9,.030,200,4200,.10,3),'soul':(2.6,.035,150,6500,.30,4),'head':(.9,.006,300,5500,.16,5),'room':(.35,.006,200,7000,.12,6),'corr':(.9,.012,250,7000,.18,7),'out':(.5,.020,250,5000,.07,8)}[kind];r=np.random.default_rng(sd);n=int(T*SR);t=np.arange(n)/SR;x=r.normal(0,1,(n,2))*np.exp(-6.9*t/T)[:,None];x=bp(x,lo,hi)
        for k in range(7):d=int((pre+r.uniform(0,.045))*SR);x[d]+=r.uniform(.6,1.4)*np.float64([r.uniform(.4,1),r.uniform(.4,1)])*3
        x=np.vstack([np.zeros((int(pre*SR),2)),x]);_IR[kind]=(x/np.sqrt((x**2).sum(0).mean()),w)
    return _IR[kind]
def rev(x,kind,g=1.):
    I,w=ir(kind);return np.stack([fftconvolve(x,I[:,i]) for i in (0,1)],1)*w*g
def add(B,x,t,g=0.,pan=0.):
    if x.ndim==1:a=(pan+1)*np.pi/4;x=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.414
    i=int(round(t*SR));k=10**(g/20)
    if i<0:x=x[-i:];i=0
    n=min(len(x),len(B)-i)
    if n>0:B[i:i+n]+=x[:n]*k
def lufs(f):
    """measured as the quality gate does (EBU R128); loudnorm reads short pieces about 0.8 LU too loud"""
    import re;o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
def limit(x,ce=.80):
    a=np.abs(x).max(1);k=int(.004*SR);from scipy.ndimage import maximum_filter1d,uniform_filter1d;g=np.minimum(1,ce/np.maximum(maximum_filter1d(a,2*k+1),1e-9));return x*uniform_filter1d(g,k)[:,None]
def render(out,T=None,stems=False):
    T=T or edl.END;N=int(T*SR);V,S,M=np.zeros((N,2)),np.zeros((N,2)),np.zeros((N,2));duck=np.zeros(N)
    for v in edl.V:
        x=rd(edl.vf(v['id']))
        if v['bus']=='phone':x=bp(x,250,4300,3);x=peakq(x,1700,3.5);x=comp(x*1.6,-22,3.5)
        elif v['bus']=='call':x=bp(x,170,6200,2);x=peakq(x,1500,3.);x=peakq(x,420,-2.);x=comp(x*1.3,-22,3.,mk=1.)       # friend on a video call: small speaker, still clear
        else:x=bp(x,75);x=peakq(x,260,-2.,1.);x=peakq(x,3400,2.6,.9);x=comp(ride(x),-21,2.6,mk=2.)
        x=x*10**(v['g']/20);room=v.get('room','head' if v['bus']=='inner' else 'room');add(V,x,v['t'],pan=v.get('pan',0.));add(V,rev(x,room,v.get('wet',1.)),v['t']);i=int(v['t']*SR);e=np.abs(x);n=min(len(e),N-i)
        if n>0:duck[i:i+n]=np.maximum(duck[i:i+n],e[:n])
    k=480;d=np.array([duck[i:i+k].max() for i in range(0,N,k)]);s=0;L=[]
    for q in d:c=.35 if q>s else .985;s=c*s+(1-c)*q;L.append(s)
    vo=np.clip(np.interp(np.arange(N),np.arange(len(L))*k,np.array(L))/.10,0,1)
    from scipy.ndimage import maximum_filter1d as mx,uniform_filter1d as uf;p=int(.16*SR);vo=uf(mx(vo,p,origin=-(p//2-1) if p%2==0 else -(p//2)),int(.05*SR))      # everything steps back a moment before the first word, not after it
    for f in edl.SFX:
        p=E+'sfx/w/'+f['f']+'.wav';x=rd(p,2,f.get('ss',0),f.get('dur'))
        if f.get('rate',1.)!=1.:x=resample_poly(x,1000,int(1000*f['rate']),axis=0)
        if f.get('lo') or f.get('hi'):x=bp(x,f.get('lo'),f.get('hi'))
        if f.get('norm',1):x=x/max(np.percentile(np.abs(x),99.8),1e-4)*.35
        a,b=f.get('fi',.004),f.get('fo',.05);n=len(x);x=x.copy();ia,ib=min(int(a*SR),n//2),min(int(b*SR),n//2);x[:ia]*=np.linspace(0,1,ia)[:,None];x[n-ib:]*=np.linspace(1,0,ib)[:,None];pn=f['pan'];x=x*np.float64([np.cos((pn+1)*np.pi/4),np.sin((pn+1)*np.pi/4)])*1.414;add(S,x,f['t'],f['g'])
        if f.get('room'):add(S,rev(x.mean(1),f['room'],f.get('wet',1.)),f['t'],f['g'])
    for m in edl.MUS:
        x=rd(E+'mus/'+m['f']+'.mp3' if os.path.exists(E+'mus/'+m['f']+'.mp3') else E+'mus/'+m['f']+'.wav',2,m['at'],m['t1']-m['t0']);n=len(x);r=np.sqrt((x**2).mean());x=x/max(r,1e-4)*.11;ia,ib=min(int(m.get('fi',.02)*SR),n//2),min(int(m.get('fo',.4)*SR),n//2);x[:ia]*=np.linspace(0,1,ia)[:,None]**.7;x[n-ib:]*=np.linspace(1,0,ib)[:,None]**1.3;add(M,x,m['t0'],m['g'])
    # the music makes room for speech: level and presence band
    lo=bp(M,None,900);hi=M-lo;M=lo*(1-.58*vo)[:,None]+hi*(1-.76*vo)[:,None];lo=bp(S,None,260);S=lo+(S-lo)*(1-.62*vo)[:,None]
    mix=V+S+M;mix=bp(mix,28);b=bp(mix,None,140);mix=mix-b*float(os.environ.get("BASS",".60"))
    for _ in range(3):
        y=limit(np.tanh(mix*1.02)/1.02);wavfile.write(out,SR,y.astype(np.float32));i,tp=lufs(out);g=10**((-14.2-i)/20);mix=mix*g
        if abs(-14.2-i)<.25:break
    f=np.abs(np.fft.rfft(y.mean(1)))**2;q=np.fft.rfftfreq(len(y),1/SR);print(out,'LUFS',i,'TP',tp,'bass<200',round(float(f[q<200].sum()/f.sum()),2));
    if stems:
        for n,x in (('v',V),('s',S),('m',M)):wavfile.write(out[:-4]+'_'+n+'.wav',SR,x.astype(np.float32))
if __name__=='__main__':render(sys.argv[1],float(sys.argv[2]) if len(sys.argv)>2 else None,stems=True)
