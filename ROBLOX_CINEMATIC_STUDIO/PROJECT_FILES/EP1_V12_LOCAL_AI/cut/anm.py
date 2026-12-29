"""anm.py cue.wav.. : what a cue does over time: level per half second, brightness, tempo, onsets"""
import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x);k=11025;e=[20*np.log10(np.sqrt((x[i:i+k]**2).mean())+1e-6) for i in range(0,n-k+1,k)]
    F=np.abs(np.lib.stride_tricks.sliding_window_view(x,1024)[::256]*np.hanning(1024));F=np.abs(np.fft.rfft(F,axis=1)) if 0 else np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x,1024)[::256]*np.hanning(1024),axis=1));o=np.maximum(np.diff(np.log1p(F*20),axis=0),0).sum(1);o=o-np.convolve(o,np.ones(40)/40,'same');fr=22050/256;ac=[(60*fr/l,float((o[l:]*o[:-l]).mean())) for l in range(int(fr*60/190),int(fr*60/50))];ac.sort(key=lambda q:-q[1]);q=np.fft.rfftfreq(1024,1/22050);c=[(F[i:i+43]*q).sum()/F[i:i+43].sum() for i in range(0,len(F)-43,43)]
    print(f.split('/')[-1],'dur',round(n/22050,1),'tempo',[round(a[0],1) for a in ac[:4]]);print('  dB',' '.join(f'{v:.0f}' for v in e));print('  Hz',' '.join(f'{v:.0f}' for v in c[::1]))
