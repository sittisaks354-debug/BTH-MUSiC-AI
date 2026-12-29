# pic.py jobs.json emb.pt outdir : klein pictures; location refs (full keyframes) are passed small to save time
import sys,json,time,os,torch
from PIL import Image
sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep60/ai');import noamx;torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import Flux2KleinPipeline
E=torch.load(sys.argv[2]);out=sys.argv[3];os.makedirs(out,exist_ok=True)
t=time.time();p=Flux2KleinPipeline.from_pretrained('/opt/models/klein',text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16);p.set_progress_bar_config(disable=True);print('load',round(time.time()-t,1),flush=True)
def ld(x):
    x,_,w=x.partition('@');a=Image.open(x).convert('RGB')
    if w:w=float(w);w=int(w) if w>2 else round(a.width*w/16)*16;a=a.resize((w,round(a.height*w/a.width/16)*16),Image.LANCZOS)      # 'path@288' = a small copy, for the place and its light only
    return a
for j in json.load(open(sys.argv[1])):
    f=f"{out}/{j['id']}.png"
    if os.path.exists(f):continue
    if os.environ.get('STOP') and os.path.exists(os.environ['STOP']):print('STOPPED before',j['id'],flush=True);break      # more urgent work is waiting
    miss=[x for x in j.get('ref',[]) if not os.path.exists(x.partition('@')[0])]
    if miss:print('MISSING',j['id'],miss,flush=True);continue
    t=time.time();im=[ld(x) for x in j.get('ref',[])] or None
    r=p(image=im,prompt_embeds=E[j['id']],height=j.get('h',1024),width=j.get('w',576),num_inference_steps=j.get('steps',4),callback_on_step_end=lambda P,i,tt,k:(print('step',i,round(time.time()-t,1),flush=True),k)[1],guidance_scale=1.0,generator=torch.Generator().manual_seed(j.get('seed',1))).images[0]
    r.save(f+'.tmp','PNG');os.replace(f+'.tmp',f);print('img',j['id'],r.size,round(time.time()-t,1),flush=True)
print('ALLDONE',flush=True)
