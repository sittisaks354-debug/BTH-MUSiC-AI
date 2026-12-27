"""ด่านตรวจคุณภาพ: python3 quality_gate.py video.mp4 [จุดตัด,จุดตัด,...]  ออกด้วยรหัส 1 เมื่อมีข้อไม่ผ่าน"""
import subprocess as sp,numpy as np,sys,json,re
f=sys.argv[1];w,h,F=90,160,30
info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]));V=[s for s in info['streams'] if s['codec_type']=='video'][0]
v=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps={F},scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,h,w).astype('f4')/255
d=np.abs(np.diff(v,axis=0)).mean((1,2));m=v.mean((1,2));dur=len(v)/F
if len(sys.argv)>2:cuts=[float(x) for x in sys.argv[2].split(',') if float(x)>.05]
else:cuts=[(i+1)/F for i in range(1,len(d)-1) if d[i]>.06 and d[i]>3*max(d[i-1],d[i+1])]
e=[0]+cuts+[dur];shots=np.diff(e)
pk=[i for i in range(3,len(m)-3) if m[i]==m[i-3:i+4].max() and m[i]-m[max(0,i-10):i].min()>.08 and m[i]-m[i:i+10].min()>.08]
strobe=max([sum(0<=j-i<F for j in pk) for i in pk] or [0])
run=best=0
for x in d:run=run+1 if x<.0006 else 0;best=max(best,run)
a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
P=(np.abs(np.fft.rfft(a[:len(a)//4096*4096].reshape(-1,4096)*np.hanning(4096),axis=1))**2).sum(0);q=np.fft.rfftfreq(4096,1/16000);low=P[q<200].sum()/P.sum()
L=sp.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L)[-1]);K=float(re.findall(r'Peak:\s+(-?[\d.]+)',L)[-1]);step=max(1,F//10);mo=np.median(np.abs(np.diff(v[::step],axis=0)).mean((1,2)))
R=[('ขนาด 1080x1920',f"{V['width']}x{V['height']}",(V['width'],V['height'])==(1080,1920)),
('ความสว่างเฉลี่ย 0.22-0.50',round(float(v.mean()),3),.22<=v.mean()<=.5),
('พื้นที่มืดสนิทไม่เกิน 35%',f'{(v<.1).mean():.0%}',(v<.1).mean()<=.35),
('การเคลื่อนไหวอย่างน้อย 0.020',round(float(mo),4),mo>=.02),
('ความยาวช็อตเฉลี่ยไม่เกิน 2.6 วิ',round(float(shots.mean()),2),shots.mean()<=2.6),
('ช็อตยาวสุดไม่เกิน 4.5 วิ',round(float(shots.max()),2),shots.max()<=4.5),
('แสงกระพริบไม่เกิน 2 ครั้ง/วิ',strobe,strobe<=2),
('ภาพค้างไม่เกิน 0.4 วิ',round(best/F,2),best/F<=.4),
('เฟรมแรกไม่มืด',round(float(m[0]),2),m[0]>=.12),
('ความดัง -14 ±1 LUFS',I,-15<=I<=-13),('ยอดเสียงไม่เกิน -1 dBFS',K,K<=-1),
('เสียงทุ้มไม่เกิน 55%',f'{low:.0%}',low<=.55)]
for n,x,ok in R:print('ผ่าน   ' if ok else 'ไม่ผ่าน',n,'=',x)
print('สรุป',sum(r[2] for r in R),'/',len(R));sys.exit(0 if all(r[2] for r in R) else 1)
