# klein.py jobs.json outdir   jobs: [{"id","prompt","ref":[paths],"w","h","seed","steps"}]
import sys,json,time,os,gc,torch
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import Flux2KleinPipeline
M='/opt/models/klein';jobs=json.load(open(sys.argv[1]));out=sys.argv[2];os.makedirs(out,exist_ok=True)
t=time.time();p=Flux2KleinPipeline.from_pretrained(M,torch_dtype=torch.bfloat16);print('load',round(time.time()-t,1),flush=True)
E={}
for j in jobs:
    t=time.time();E[j['id']]=p.encode_prompt(prompt=j['prompt'],device='cpu',num_images_per_prompt=1,max_sequence_length=512)[0];print('text',j['id'],round(time.time()-t,1),flush=True)
p.text_encoder=None;gc.collect()
for j in jobs:
    t=time.time();im=[Image.open(x).convert('RGB') for x in j.get('ref',[])] or None
    r=p(image=im,prompt_embeds=E[j['id']],height=j.get('h',1024),width=j.get('w',576),num_inference_steps=j.get('steps',4),guidance_scale=1.0,generator=torch.Generator().manual_seed(j.get('seed',1))).images[0]
    r.save(f"{out}/{j['id']}.png");print('img',j['id'],r.size,round(time.time()-t,1),flush=True)
