# prep.py jobs.json out.pt : VAE-encode the first frames (full encoder)
import sys,json,time,torch,numpy as np
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import AutoencoderKLWan
V=AutoencoderKLWan.from_pretrained('/opt/models/wan',subfolder='vae',torch_dtype=torch.bfloat16).eval();V.decoder=None
mu=torch.tensor(V.config.latents_mean).view(1,48,1,1,1);sd=torch.tensor(V.config.latents_std).view(1,48,1,1,1);O={}
for j in json.load(open(sys.argv[1])):
    W,H=j.get('w',480),j.get('h',832);im=Image.open(j['image']).convert('RGB');a=W/H
    w,h=im.size
    if w/h>a:n=round(h*a);im=im.crop(((w-n)//2,0,(w-n)//2+n,h))
    else:n=round(w/a);im=im.crop((0,(h-n)//2,w,(h-n)//2+n))
    im=im.resize((W,H),Image.LANCZOS);x=torch.from_numpy(np.array(im)).float().permute(2,0,1)[None,:,None]/127.5-1
    O[j['id']]=(((V.encode(x.to(torch.bfloat16)).latent_dist.mode().float())-mu)/sd).half();print('enc',j['id'],tuple(O[j['id']].shape),flush=True)
torch.save(O,sys.argv[2])
