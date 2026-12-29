"""onset.py base.wav donor.wav t0 t1 gain_dB out.wav : gives a line its missing first consonant (breath of the same voice from another take), 12 ms cross-fade"""
import sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
b,d=rd(sys.argv[1]),rd(sys.argv[2]);t0,t1,g=map(float,sys.argv[3:6]);r=48000;c=int(.012*r);o=sosfiltfilt(butter(2,300,'high',fs=r,output='sos'),d)[int(t0*r):int(t1*r)]*10**(g/20);f=int(.02*r);o[:f]*=np.linspace(0,1,f)**2
w=np.linspace(0,1,c);y=np.concatenate([o[:-c],o[-c:]*(1-w)+b[:c]*w,b[c:]]);wavfile.write(sys.argv[6],r,y.astype(np.float32));print('added',round((len(y)-len(b))/r,3),'s, length',round(len(y)/r,2))
