"""wanhf.py picture.png prompt out.mp4 seconds steps seed : one clip on the public free Wan 2.2 page; prints the plain answer of the service"""
import sys,json,subprocess,re
B='https://zerogpu-aoti-wan2-2-fp8da-aoti-faster.hf.space/gradio_api/';u,p,o,s,st,sd=sys.argv[1:7]
import os;CJ=f'/tmp/claude-0/s/924393148190/scratchpad/ep60/hf/cj{os.getpid()}'
c=lambda *a:subprocess.run(['curl','-sS','-b',CJ,'-c',CJ,*a],capture_output=True,text=True)
U=json.loads(c('-m','60','-F',f'files=@{u};filename=frame.png',B+'upload').stdout)[0]
print(U)
i=c('-m','30',B+'info').stdout
try:E=json.loads(i)['named_endpoints']
except Exception:print('INFO',i[:300]);sys.exit(1)
ep=[k for k in E if 'generate' in k][0];v=dict(input_image={'path':U,'meta':{'_type':'gradio.FileData'}},prompt=p,duration_seconds=float(s),steps=int(st),seed=int(sd),randomize_seed=False);d=[v.get(q['parameter_name'],q.get('parameter_default')) for q in E[ep]['parameters']]
r=c('-m','30','-H','Content-Type: application/json','-d',json.dumps({'data':d}),B+'call'+ep).stdout;print(r[:200]);e=json.loads(r)['event_id'];r=c('-N','-m','240',B+f'call{ep}/{e}').stdout;m=re.search(r'"url": ?"(https://[^"]+)"',r);print(r[-500:])
if m:print(c('-m','60','-o',o,m[1]).stderr,'saved')
