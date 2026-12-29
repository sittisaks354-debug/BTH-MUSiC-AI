# img.py jobs.json emb.pt outdir : picture stage (transformer + vae)
import sys,json,time,os,torch
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import Flux2KleinPipeline
E=torch.load(sys.argv[2]);out=sys.argv[3];os.makedirs(out,exist_ok=True)
t=time.time();p=Flux2KleinPipeline.from_pretrained('/opt/models/klein',text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16);p.set_progress_bar_config(disable=True);print('load',round(time.time()-t,1),flush=True)
for j in json.load(open(sys.argv[1])):
    f=f"{out}/{j['id']}.png"
    if os.path.exists(f):continue
    t=time.time();im=[Image.open(x).convert('RGB') for x in j.get('ref',[])] or None
    r=p(image=im,prompt_embeds=E[j['id']],height=j.get('h',1024),width=j.get('w',576),num_inference_steps=j.get('steps',4),guidance_scale=1.0,generator=torch.Generator().manual_seed(j.get('seed',1))).images[0]
    r.save(f);print('img',j['id'],r.size,round(time.time()-t,1),flush=True)
