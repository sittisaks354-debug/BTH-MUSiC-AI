"""msg.py id : same request over the queue interface, which gives the full text of a refusal; saves the clip if it works"""
import sys,json,subprocess,re,os,random
B='https://zerogpu-aoti-wan2-2-fp8da-aoti-faster.hf.space/gradio_api/';i=sys.argv[1];j=[x for x in json.load(open('jobs.json')) if x['id']==i][0];sec=float(sys.argv[2]) if len(sys.argv)>2 else j['s'];st=int(sys.argv[3]) if len(sys.argv)>3 else 6
CJ=f'cj{os.getpid()}';c=lambda *a:subprocess.run(['curl','-sS','-b',CJ,'-c',CJ,*a],capture_output=True,text=True).stdout
cf=json.loads(c('-m','30',B[:-11]+'config'));dep=[d for d in cf['dependencies'] if 'generate' in str(d['api_name'])][0]
E=json.loads(c('-m','30',B+'info'))['named_endpoints'];ep=[k for k in E if 'generate' in k][0];U=json.loads(c('-m','60','-F',f'files=@../v13/o/{i}.png;filename=frame.png',B+'upload'))[0]
v=dict(input_image={'path':U,'meta':{'_type':'gradio.FileData'}},prompt=j['p'],duration_seconds=sec,steps=st,seed=int(os.environ.get('SEED','3')),randomize_seed=False);d=[v.get(q['parameter_name'],q.get('parameter_default')) for q in E[ep]['parameters']];h=f's{random.random()}'[2:14]
print(c('-m','30','-H','Content-Type: application/json','-d',json.dumps(dict(data=d,fn_index=dep['id'],session_hash=h)),B+'queue/join')[:120]);r=c('-N','-m','280',B+'queue/data?session_hash='+h)
for l in r.splitlines():
    if 'process_completed' in l or '"log"' in l:print(l[:420])
m=re.search(r'"url": ?"(https://[^"]+\.mp4)"',r)
if m:c('-m','60','-o',f'c/{i}.mp4',m[1]);print('SAVED')
