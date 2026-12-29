"""w_snr.py stem t0 t1 : how far the voice stands above everything else (300 to 4000 Hz)"""
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
p,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);r,v=wavfile.read(p+'_v.wav');s=wavfile.read(p+'_s.wav')[1];m=wavfile.read(p+'_m.wav')[1];sos=butter(4,[300,4000],'band',fs=r,output='sos');f=lambda x:sosfiltfilt(sos,x[int(a*r):int(b*r)].mean(1).astype(float))
V,S,M=f(v),f(s),f(m);n=int(r*.1);d=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-7);R=[]
for i in range(0,len(V)-n,n):
    x,y=d(V[i:i+n]),d(S[i:i+n]+M[i:i+n])
    if x>-44:R.append((round(a+i/r,1),round(x-y,1)))
print(R);print('median',np.median([q for _,q in R]),'share above 6 dB',round(np.mean([q>6 for _,q in R]),2))
