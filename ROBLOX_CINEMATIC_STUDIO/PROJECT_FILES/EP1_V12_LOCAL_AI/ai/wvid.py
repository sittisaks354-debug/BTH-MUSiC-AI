# wvid.py jobs.json emb.pt outdir : image -> video latents (4 steps) -> frames
import sys,json,time,os,torch,numpy as np
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import WanTransformer3DModel,AutoencoderKLWan,UniPCMultistepScheduler
M='/opt/models/wan';E=torch.load(sys.argv[2]);out=sys.argv[3];os.makedirs(out,exist_ok=True)
t=time.time();T=WanTransformer3DModel.from_pretrained(M,subfolder='transformer',torch_dtype=torch.bfloat16).eval();V=AutoencoderKLWan.from_pretrained(M,subfolder='vae',torch_dtype=torch.bfloat16).eval()
for p in list(T.parameters())+list(V.parameters()):p.data=p.data.clone()
print('load',round(time.time()-t,1),flush=True)
mu=torch.tensor(V.config.latents_mean).view(1,48,1,1,1);sd=torch.tensor(V.config.latents_std).view(1,48,1,1,1)
def enc(x):return ((V.encode(x.to(torch.bfloat16)).latent_dist.mode().float())-mu)/sd
for j in json.load(open(sys.argv[1])):
    d=f"{out}/{j['id']}";W,H,F=j.get('w',480),j.get('h',832),j.get('f',49);n=(F-1)//4+1
    if os.path.exists(d+'/done'):continue
    os.makedirs(d,exist_ok=True);t=time.time();im=Image.open(j['image']).convert('RGB').resize((W,H),Image.LANCZOS);x=torch.from_numpy(np.array(im)).float().permute(2,0,1)[None,:,None]/127.5-1
    c=enc(x);print('enc',round(time.time()-t,1),flush=True)
    s=UniPCMultistepScheduler.from_pretrained(M,subfolder='scheduler',flow_shift=j.get('shift',5.0));s.set_timesteps(j.get('steps',4))
    g=torch.Generator().manual_seed(j.get('seed',1));z=torch.randn(1,48,n,H//16,W//16,generator=g);mk=torch.ones(1,1,n,H//16,W//16);mk[:,:,0]=0;cond=torch.zeros_like(z);cond[:,:,:1]=c
    for i,ts in enumerate(s.timesteps):
        t=time.time();inp=(1-mk)*cond+mk*z;tt=(mk[0,0][:,::2,::2]*ts).flatten()[None]
        e=T(hidden_states=inp.to(torch.bfloat16),timestep=tt,encoder_hidden_states=E[j.get('emb',j['id'])],return_dict=False)[0].float();z=s.step(e,ts,z,return_dict=False)[0];print('step',i,round(time.time()-t,1),flush=True)
    z=(1-mk)*cond+mk*z;torch.save(z.half(),d+'/lat.pt');t=time.time()
    v=V.decode((z*sd+mu).to(torch.bfloat16),return_dict=False)[0].float()[0].clamp(-1,1);v=((v.permute(1,2,3,0)+1)*127.5).round().byte().numpy()
    for i,f in enumerate(v):Image.fromarray(f).save(f'{d}/{i:03d}.png',compress_level=1)
    print('decode',len(v),round(time.time()-t,1),flush=True);open(d+'/done','w').write('1')
