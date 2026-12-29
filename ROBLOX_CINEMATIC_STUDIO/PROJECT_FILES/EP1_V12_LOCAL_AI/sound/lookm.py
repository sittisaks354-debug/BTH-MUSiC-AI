"""lookm.py files : quick measured view of a cue: loudness curve, onsets, tempo, brightness"""
import sys,subprocess,numpy as np
from scipy.signal import stft
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,'f4');sr=22050
    F,T,Z=stft(x,sr,nperseg=1024,noverlap=512);M=np.abs(Z);on=np.maximum(np.diff(np.log1p(200*M),axis=1),0).sum(0);on-=np.convolve(on,np.ones(20)/20,'same');on=np.maximum(on,0);fr=sr/512
    a=np.correlate(on,on,'full')[len(on)-1:];L=np.arange(len(a));bp=60*fr/np.maximum(L,1);ok=(bp>60)&(bp<180);b=bp[ok][np.argmax(a[ok])]
    k=int(sr*2.5);r=[20*np.log10(np.sqrt((x[i:i+k]**2).mean())+1e-6) for i in range(0,len(x)-k//2,k)];c=(F[:,None]*M).sum()/M.sum()
    v=M[(F>250)&(F<3500)].sum()/M.sum();print(f"{f:16s} {len(x)/sr:5.1f}s bpm~{b:.0f} centroid {c:.0f}Hz mid {v:.2f} peak {np.abs(x).max():.2f} | "+' '.join(f'{q:.0f}' for q in r))
