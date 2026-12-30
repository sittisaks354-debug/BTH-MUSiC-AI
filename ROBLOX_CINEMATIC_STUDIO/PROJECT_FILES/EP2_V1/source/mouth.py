"""mouth opening from a recording: syllable dips (local contrast) x vowel openness (first formant band), 40 values a second"""
import numpy as np,subprocess
def track(p):
    w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4').copy()
    h=400;n=800;N=len(w)//h;W=np.pad(w,(n//2,n));win=np.hanning(n)
    S=np.abs(np.array([np.fft.rfft(W[i*h:i*h+n]*win) for i in range(N)]))**2;f=np.fft.rfftfreq(n,1/16000)
    B=lambda a,b:np.sqrt(S[:,(f>=a)&(f<b)].sum(1)+1e-12)
    e=B(250,3500);e=np.convolve(e,[.25,.5,.25],'same');loud=np.clip(e/(np.percentile(e,90)+1e-9),0,1.2)
    r=14;hi=np.array([e[max(0,i-r):i+r+1].max() for i in range(N)]);q=7;lo=np.array([e[max(0,i-q):i+q+1].min() for i in range(N)])
    c=np.clip((e-lo)/(hi-lo+1e-9),0,1)                      # 0 at the dip between two syllables, 1 at the vowel
    o=B(550,1300)/(B(180,480)+B(550,1300)+1e-9);v=o[loud>.25];o=np.clip((o-np.percentile(v,10))/(np.percentile(v,90)-np.percentile(v,10)+1e-9),0,1)
    m=(.12+.88*c)*(.62+.38*o)*np.clip(loud*1.5,0,1);m[loud<.10]=0
    m=np.convolve(m,[.15,.7,.15],'same');return np.clip(m/(np.percentile(m[m>.05],92)+1e-9),0,1)
if __name__=='__main__':
    import sys
    for k in map(int,sys.argv[1:]):
        w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vf/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4');n=400;e=np.sqrt((w[:len(w)//n*n].reshape(-1,n)**2).mean(1));e=np.convolve(e,[.2,.6,.2],'same');a=np.clip(e/(np.percentile(e,90)+1e-6),0,1)**.75
        b=track(f'vf/{k}.wav');g=lambda x:''.join(' .:-=+*#%@'[int(min(.999,v)*10)] for v in x);pk=lambda x:sum(x[i]>=x[i-1] and x[i]>x[i+1] and x[i]>.35 and x[i]-min(x[max(0,i-6):i+1].min(),1)>.2 for i in range(1,len(x)-1))
        print(k,'old',pk(a),'|'+g(a)+'|\n  new',pk(b),'|'+g(b)+'|')
