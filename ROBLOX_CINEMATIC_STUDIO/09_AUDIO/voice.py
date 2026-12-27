import certifi; certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import asyncio,edge_tts,subprocess,json,os,numpy as np
M,F="th-TH-NiwatNeural","en-US-AvaMultilingualNeural"
P={ # voice, rate, pitch, ffmpeg fx
'นที':(M,'-12%','+12Hz','anull'),
'ในใจ':(M,'-16%','+8Hz','aecho=0.8:0.5:40:0.18'),
'กันต์':(M,'-4%','+32Hz','highpass=f=350,lowpass=f=3400,volume=1.3'),
'ลูกค้า':(M,'+6%','-14Hz','volume=1.2'),
'ฆาตกร':(M,'-22%','-25Hz','asetrate=48000*0.80,aresample=48000,atempo=1.12,aecho=0.8:0.6:60|110:0.3|0.2'),
'แม่':(F,'-2%','-12Hz','highpass=f=200,lowpass=f=5500'),
'ระบบ':('en-US-EmmaMultilingualNeural','+4%','+0Hz','aecho=0.8:0.7:12|24:0.5|0.4,chorus=0.6:0.8:45:0.4:0.25:2'),
'หญิง':(F,'+14%','+18Hz','aecho=0.8:0.4:70:0.2')}
# shot, who, offset, spoken, caption
L=[(1,'ในใจ',.3,'คืนนี้ ผมส่งของชิ้นสุดท้ายในชีวิต','คืนนี้... ผมส่งของชิ้นสุดท้ายในชีวิต'),
(4,'ลูกค้า',.5,'ช้าไปห้านาที! หักดาว!',None),
(5,'นที',.2,'ขอโทษครับ คราวหน้าผมจะเร็วกว่านี้','ขอโทษครับ... คราวหน้าผมจะเร็วกว่านี้'),
(6,'แม่',1.8,'นที กินข้าวหรือยังลูก',None),
(7,'นที',.3,'กินแล้วแม่ อิ่มมากเลย',None),
(8,'แม่',.2,'แม่มะลิคนนี้รู้นะว่าลูกโกหก กลับบ้านมากินแกงจืดนะ','แม่มะลิคนนี้รู้นะว่าลูกโกหก... กลับบ้านมากินแกงจืดนะ'),
(9,'นที',.8,'เดือนหน้าครับแม่ ผมสัญญา',None),
(10,'ในใจ',.9,'อีกนิดเดียว เงินก็จะครบแล้ว','อีกนิดเดียว... เงินก็จะครบแล้ว'),
(11,'กันต์',1.1,'เฮ้ย นที! มีงานด่วน ค่าส่งห้าพัน เอาไหม','เฮ้ยนที! มีงานด่วน ค่าส่งห้าพัน เอาไหม'),
(12,'นที',.3,'ห้าพัน! ส่งของอะไรวะกันต์','ห้าพัน!? ส่งของอะไรวะกันต์'),
(13,'กันต์',.2,'แค่กล่องเล็กๆ ใบเดียว ฉันเลือกนายคนแรกเลยนะ เพื่อนรัก','แค่กล่องเล็กๆ ใบเดียว... ฉันเลือกนายคนแรกเลยนะ เพื่อนรัก'),
(14,'ในใจ',.7,'ตอนนั้นผมคิดว่า ตัวเองโชคดี','ตอนนั้นผมคิดว่า... ตัวเองโชคดี'),
(15,'นที',1.6,'ตึกนี้ ร้างไม่ใช่เหรอ','ตึกนี้... ร้างไม่ใช่เหรอ'),
(17,'นที',1.5,'สวัสดีครับ! มาส่งของครับ!',None),
(18,'นที',1.2,'มีใครอยู่ไหมครับ','มีใครอยู่ไหมครับ...'),
(19,'นที',1.8,'ชื่อผู้รับ... นที?',None),
(20,'นที',.7,'นี่มัน... ชื่อผม',None),
(21,'นที',2.0,'กล่องเปล่า?','กล่องเปล่า...?'),
(23,'นที',1.6,'คุณ... เป็นใคร',None),
(24,'ฆาตกร',1.3,'คนที่ต้องการ ชีวิตนาย','คนที่ต้องการ... ชีวิตนาย'),
(25,'นที',.4,'เดี๋ยวก่อน! ผมไม่มีเงินนะ!',None),
(26,'ฆาตกร',.6,'ฉันไม่ได้ ต้องการเงิน','ฉันไม่ได้... ต้องการเงิน'),
(28,'ในใจ',1.3,'แหวน... รูปงู',None),
(29,'นที',1.5,'แม่... ผมขอโทษ',None),
(31,'ระบบ',1.0,'ตรวจพบวิญญาณ เริ่มการเรียกข้ามโลก','ตรวจพบวิญญาณ... เริ่มการเรียกข้ามโลก'),
(32,'นที',.3,'ที่นี่... ที่ไหน',None),
(32,'ระบบ',2.5,'ค้นหาสกิล... ไม่พบสกิล',None),
(34,'หญิง',.7,'เรน! ตื่นสิ เรน!',None),
(35,'นที',1.1,'เรน? นั่นมันชื่อใคร','เรน...? นั่นมันชื่อใคร')]
base=dict(zip(range(1,36),[4,3,5,5,4,5,5,6,5,5,5,5,6,5,5,4,5,5,6,4,5,4,5,6,5,5,4,5,5,5,6,6,5,4,5]))
async def one(i,l):
  s_,w,o,sp,c=l;v,r,p,fx=P[w];fn=f'voice/{i}.mp3'
  if os.path.exists(fn) and os.path.getsize(fn)>2000: return
  for a in range(4):
    try: await asyncio.wait_for(edge_tts.Communicate(sp,v,rate=r,pitch=p).save(fn),25);return
    except Exception as e: print('retry',i,type(e).__name__); await asyncio.sleep(1.5)
  raise SystemExit(f'line {i} failed')
async def main(): await asyncio.gather(*[one(i,l) for i,l in enumerate(L)])
asyncio.run(main())
out=[]
for i,(s,w,o,sp,c) in enumerate(L):
  tr='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
  subprocess.run(['ffmpeg','-y','-v','error','-i',f'voice/{i}.mp3','-af',f'aresample=48000,{tr},{P[w][3]},loudnorm=I=-17:TP=-2,aresample=48000','-ac','1',f'voice/{i}.wav'],check=True)
  raw=subprocess.run(['ffmpeg','-v','error','-i',f'voice/{i}.wav','-f','f32le','-'],capture_output=True).stdout
  x=np.frombuffer(raw,'f4');n=2000
  env=[float(np.sqrt(np.mean(x[k:k+n]**2))) for k in range(0,len(x),n)]
  m=np.percentile(env,92); env=[round(min(1,e/m),2) for e in env]
  out.append(dict(i=i,shot=s,who=w,off=o,dur=len(x)/48000,cap=c or sp,env=env))
  base[s]=max(base[s],round((o+len(x)/48000+.3)*24)/24)
t=0;shots=[]
for s in range(1,36): shots.append(dict(id=s,start=t,dur=base[s]));t+=base[s]
for l in out: l['t']=shots[l['shot']-1]['start']+l['off']; print(l['shot'],l['who'],round(l['dur'],2),'slot',base[l['shot']])
json.dump(dict(shots=shots,lines=out,total=t),open('timing.json','w'),ensure_ascii=False)
print('TOTAL',t)
