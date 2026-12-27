import subprocess,numpy as np,re
from edl import *
f='EP1_realistic_v3.mp4'
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,192*108).astype(float)/255
m=v.mean(1);cuts=[round(ST[e[0]]*30) for e in E]
pk=[i for i in range(2,len(m)-2) if m[i]==m[i-2:i+3].max() and m[i]-m[max(0,i-9):i+1].min()>.05]
print('frames',len(v),'brightness peaks',[round(i/30,2) for i in pk],'most in 1 s',max(sum(0<=j-i<30 for j in pk) for i in pk) if pk else 0,'brightest frame',round(m.max(),2))
d=np.abs(np.diff(v,axis=0)).mean(1);print('frozen frames before end card',int((d[:858]<.0008).sum()))
ts=lambda s:sum(float(x)*k for x,k in zip(s.split(':'),(3600,60,1)))
C=[(ts(a),ts(b),re.sub(r'{.*?}','',t)) for a,b,t in re.findall(r'Dialogue: 0,([^,]+),([^,]+),[aki],(.*)',open('cap.ass').read())]
for e in E:
    if not e[9]:continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../EP1_V2/voice/{e[9]}.wav','-ar','1000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4');a=np.where(np.abs(x)>.03)[0]/1000+ST[e[0]]+e[10]
    c=[q for q in C if q[0]<a[-1] and q[1]>a[0]];print(e[9],'voice %.2f-%.2f'%(a[0],a[-1]),'captions',[('%.2f-%.2f'%q[:2],q[2]) for q in c],'OK' if c[0][0]<=a[0]+.1 and c[-1][1]>=a[-1]-.05 else 'MISMATCH')
