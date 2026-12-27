import certifi; certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
import asyncio,edge_tts,subprocess,json,os,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('ep1.py').read())
shots=[dict(x,dur=d[0]) for s,o in zip(S,out) for x,d in zip(o['L'],s[2])]
M,F="th-TH-NiwatNeural","en-US-AvaMultilingualNeural"
P={'นที':(M,-10,12,'anull'),'นที (ในใจ)':(M,-18,6,'aecho=0.8:0.5:40:0.18'),'กันต์':(M,-2,32,'highpass=f=350,lowpass=f=3400,volume=1.3'),'ลูกค้า':(M,8,-14,'volume=1.2'),
'ฆาตกร':(M,-24,-25,'asetrate=48000*0.80,aresample=48000,atempo=1.12,aecho=0.8:0.6:60|110:0.3|0.2'),'แม่มะลิ':(F,-6,-12,'highpass=f=200,lowpass=f=5500'),
'ระบบ':('en-US-EmmaMultilingualNeural',2,0,'aecho=0.8:0.7:12|24:0.5|0.4,chorus=0.6:0.8:45:0.4:0.25:2'),'หญิงสาว':(F,12,18,'aecho=0.8:0.4:70:0.2')}
# per-line direction: rate, pitch offsets
D={5:(-4,-2),6:(-4,-4),8:(12,14),10:(-10,-4),12:(-8,-2),15:(10,16),16:(-18,-10),17:(10,12),18:(-14,-8),25:(-6,-2),26:(-16,-6),27:(-14,-6),29:(-10,2),31:(-6,2),33:(-10,-2),34:(-6,-2),37:(-14,-6),39:(4,6),40:(-10,-2),41:(8,6)}
fx={'(':'' }
async def part(txt,v,r,p,fn):
  for a in range(4):
    try: await asyncio.wait_for(edge_tts.Communicate(txt,v,rate=f'{r:+d}%',pitch=f'{p:+d}Hz').save(fn),25);return
    except Exception as ex: print('retry',fn,type(ex).__name__,flush=True);await asyncio.sleep(1.5)
  raise SystemExit('fail '+fn)
sem=asyncio.Semaphore(6);jobs=[];Q={}
for x in shots:
  if not x['l']: continue
  v,r,p,f=P[x['w']];dr,dp=D.get(x['n'],(0,0));t=x['l'].replace('ดี ๆ','ดีดี')
  ps=[q.strip() for q in t.split('...') if re.sub(r'[ ?!.]','',q)]
  Q[x['n']]=[f"voice/{x['n']}_{i}.mp3" for i in range(len(ps))]
  for q,fn in zip(ps,Q[x['n']]): jobs.append((q,v,r+dr,p+dp,fn))
async def one(j):
  async with sem: await part(*j)
async def main(): await asyncio.gather(*[one(j) for j in jobs])
asyncio.run(main())
tr='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
for x in shots:
  if not x['l']: continue
  fs=Q[x['n']];gap=.45 if x['w'] not in('ฆาตกร','นที (ในใจ)') else .7
  if x['n']==16:gap=.8
  a=''.join(f"[{i}:a]aresample=48000,{tr}"+(f",apad=pad_dur={gap}" if i<len(fs)-1 else '')+f"[a{i}];" for i in range(len(fs)))
  a+=''.join(f'[a{i}]' for i in range(len(fs)))+f"concat=n={len(fs)}:v=0:a=1,{P[x['w']][3]},loudnorm=I=-17:TP=-2,aresample=48000"
  subprocess.run(['ffmpeg','-y','-v','error',*sum([['-i',f] for f in fs],[]),'-filter_complex',a,'-ac','1',f"voice/{x['n']}.wav"],check=True)
  x['len']=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f"voice/{x['n']}.wav"]))
  print(x['n'],x['w'],round(x['len'],2),'/',x['dur'],'LONG' if x['len']>x['dur']-.4 else '')
json.dump(shots,open('shots.json','w'),ensure_ascii=False)
