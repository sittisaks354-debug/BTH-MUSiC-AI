# wdec.py latfile outdir : decode video latents alone (small memory), tiled
import sys,time,os,torch,numpy as np
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import AutoencoderKLWan
V=AutoencoderKLWan.from_pretrained('/opt/models/wan',subfolder='vae',torch_dtype=torch.bfloat16).eval()
mu=torch.tensor(V.config.latents_mean).view(1,48,1,1,1);sd=torch.tensor(V.config.latents_std).view(1,48,1,1,1)
if len(sys.argv)>3 and sys.argv[3]=='tile':V.enable_tiling()
z=torch.load(sys.argv[1]).float();d=sys.argv[2];os.makedirs(d,exist_ok=True);t=time.time()
v=V.decode((z*sd+mu).to(torch.bfloat16),return_dict=False)[0].float()[0].clamp(-1,1);v=((v.permute(1,2,3,0)+1)*127.5).round().byte().numpy()
for i,f in enumerate(v):Image.fromarray(f).save(f'{d}/{i:03d}.png',compress_level=1)
import resource;print('decode',v.shape,round(time.time()-t,1),'peakGB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1),flush=True);open(d+'/done','w').write('1')
