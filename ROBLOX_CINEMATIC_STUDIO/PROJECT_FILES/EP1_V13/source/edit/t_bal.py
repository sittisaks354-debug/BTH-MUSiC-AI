"""t_bal.py mix.wav : for every spoken line: level of voice, effects, music (dB rms while the voice speaks) and voice over the rest"""
import sys,numpy as np,edl
from scipy.io import wavfile
b=sys.argv[1][:-4];L=lambda n:(lambda r,x:(r,(x/32768. if abs(x).max()>2 else x).mean(1)))(*(lambda q:(q[0],q[1].astype(float)))(wavfile.read(n)));r,v=L(b+'_v.wav');s=L(b+'_s.wav')[1];m=L(b+'_m.wav')[1];d=lambda x:10*np.log10((x**2).mean()+1e-9)
for q in sorted(edl.V,key=lambda q:q['t']):
    i=int(q['t']*r);j=min(i+int(q.get('dur',2.5)*r),len(v))
    if i>=len(v):continue
    k=r//50;V=v[i:j];n=len(V)//k;e=np.array([d(V[a*k:(a+1)*k]) for a in range(n)]);on=np.repeat(e>e.max()-22,k);S,M=s[i:i+len(on)][on],m[i:i+len(on)][on];VV=V[:len(on)][on];print(q.get('id') or q.get('f'),round(q['t'],2),'voice',round(d(VV),1),'fx',round(d(S),1),'music',round(d(M),1),'over',round(d(VV)-d(S+M),1))
