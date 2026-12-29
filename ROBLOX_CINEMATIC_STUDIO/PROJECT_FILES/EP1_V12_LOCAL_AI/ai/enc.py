# enc.py jobs.json emb.pt : text stage only (8 GB), run before img.py
import sys,json,time,torch
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import Flux2KleinPipeline
t=time.time();p=Flux2KleinPipeline.from_pretrained('/opt/models/klein',transformer=None,vae=None,torch_dtype=torch.bfloat16);print('load',round(time.time()-t,1),flush=True)
E={}
for j in json.load(open(sys.argv[1])):
    t=time.time();E[j['id']]=p.encode_prompt(prompt=j['prompt'],device='cpu',num_images_per_prompt=1,max_sequence_length=512)[0].clone();print('text',j['id'],tuple(E[j['id']].shape),round(time.time()-t,1),flush=True)
torch.save(E,sys.argv[2])
