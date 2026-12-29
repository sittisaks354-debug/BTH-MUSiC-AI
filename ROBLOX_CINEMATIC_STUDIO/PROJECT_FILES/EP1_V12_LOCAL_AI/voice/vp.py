"""vp.py : chosen takes -> clean trimmed voice files use/NN.wav (48 kHz mono, same loudness) + phrase times use/seg.json"""
import subprocess,json,sys,os,numpy as np
from scipy.signal import butter,sosfiltfilt
from scipy.io import wavfile
R='/tmp/claude-0/s/924393148190/scratchpad/ep60/vox/';SR=48000
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
def env(x,w=.02):k=int(SR*w);e=np.sqrt(np.convolve(x*x,np.ones(k)/k,'same')+1e-12);return e
def tight(x,mx):
    """pauses longer than mx seconds are shortened to mx, in the quietest middle, with a soft join"""
    e=env(x);on=e>np.percentile(e,95)*.07;d=np.diff(np.concatenate([[1],on.astype(int),[1]]));st,en=np.where(d==-1)[0],np.where(d==1)[0];o=[];c=0;f=int(.015*SR);m=int(mx*SR)
    for a,b in zip(st,en):
        if b-a<=m or a<.05*SR or b>len(x)-.05*SR:continue
        i,j=a+m//2,b-(m-m//2);h=x[c:i+f].copy();n=np.linspace(1,0,f);h[-f:]=h[-f:]*n+x[j:j+f]*(1-n);o.append(h);c=j+f
    o.append(x[c:]);return np.concatenate(o)
def run(n,f,loud=-19.,sp=1.):
    x=rd(f);x=sosfiltfilt(butter(2,70,'high',fs=SR,output='sos'),x);e=env(x);p=np.percentile(e,95);on=e>p*.045;i=np.where(on)[0];a,b=max(i[0]-int(.03*SR),0),min(i[-1]+int(.10*SR),len(x));x=x[a:b];e=e[a:b]
    if abs(sp-1)>1e-3:
        y=subprocess.run(['ffmpeg','-v','error','-f','f64le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={sp}','-f','f64le','-'],input=x.tobytes(),capture_output=True).stdout;x=np.frombuffer(y,np.float64).copy();e=env(x)
    if n in GAP:x=tight(x,GAP[n]);e=env(x)
    s=x[e>e.max()*.12];g=10**(loud/20)/np.sqrt((s*s).mean());x=np.tanh(x*g*1.15)/1.15;fi=int(.008*SR);fo=int(.05*SR);x[:fi]*=np.linspace(0,1,fi);x[-fo:]*=np.linspace(1,0,fo);wavfile.write(R+f'use/{n}.wav',SR,x.astype(np.float32))
    # phrases: gaps longer than .16 s
    on=e>np.percentile(e,95)*.10;k=int(.16*SR);d=np.diff(np.concatenate([[0],on.astype(int),[0]]));st,en=np.where(d==1)[0],np.where(d==-1)[0];S=[]
    for q,w in zip(st,en):
        if S and q-S[-1][1]<k:S[-1][1]=int(w)
        else:S.append([int(q),int(w)])
    return dict(dur=round(len(x)/SR,3),seg=[[round(float(q)/SR,2),round(float(w)/SR,2)] for q,w in S if w-q>.05*SR])
T={'01':'e1v/01a','02':'e1v/02a','06':'e1v/06a','07':'t1/mom1','08':'e1v/08a','09':'e1v/09a','10':'e1v/10a','11':'e1v/11a','14':'e1v/14a','16':'e1v/16a','19':'e1v/19a','21':'e1v/21a','22':'e1v/22a'}
SPD={};GAP={}
try:from takes import T as T2,SPD,GAP;T.update(T2)
except ImportError:pass
if __name__=='__main__':
    os.makedirs(R+'use',exist_ok=True);J=json.load(open(R+'use/seg.json')) if os.path.exists(R+'use/seg.json') else {}
    for n in (sys.argv[1:] or T):J[n]=run(n,R+T[n]+'.wav',sp=SPD.get(n,1.));print(n,J[n])
    json.dump(J,open(R+'use/seg.json','w'))
