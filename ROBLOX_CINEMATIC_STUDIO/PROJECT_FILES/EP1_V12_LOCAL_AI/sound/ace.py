"""ace.py jobs.json : music cues from the connected ACE-Step 1.5 Space (model MIT). job: name,tags,dur,bpm,key,ts,seed"""
import json,sys,subprocess,os,time
B='https://yuknassty-ace-step-1-5-song-maker.hf.space'
def curl(*a,t=300):return subprocess.run(['curl','-sL','-m',str(t),*a],capture_output=True).stdout
for j in json.load(open(sys.argv[1])):
    f=j['name']
    if any(os.path.exists(f+x) for x in ('.wav','.mp3','.flac')):continue
    d=dict(data=[j['tags'],j.get('lyrics','[Instrumental]'),j['dur'],j.get('seed',1),False,j['bpm'],j['key'],j.get('ts','4'),'unknown' if 'lang' not in j else j['lang'],8,3.0,1.0,True])
    t=time.time();r=curl('-X','POST',B+'/gradio_api/call/generate','-H','Content-Type: application/json','-d',json.dumps(d),t=60)
    try:e=json.loads(r)['event_id']
    except Exception:print(f,'start failed',r[:300]);continue
    r=curl('-N',B+'/gradio_api/call/generate/'+e).decode(errors='ignore');u=None
    for l in r.splitlines():
        if l.startswith('data:') and 'url' in l:
            try:u=json.loads(l[5:])[0]['url']
            except Exception:pass
    if not u:print(f,'no audio',round(time.time()-t,1),r[-400:],flush=True);continue
    x=os.path.splitext(u.split('?')[0])[1] or '.wav';open(f+x,'wb').write(curl(u));print(f,'ok',round(time.time()-t,1),'s',os.path.getsize(f+x),u[-40:],flush=True)
