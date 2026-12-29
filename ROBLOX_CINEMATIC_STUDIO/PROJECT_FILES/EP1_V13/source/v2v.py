# v2v.py jobs.json text.pt first.pt outdir : like wan.py, but the motion comes from a 3D guide clip (job keys: src = frame glob, a = first frame index, step = frame stride, k = how many of the 4 steps to skip)
import sys,json,time,os,torch,numpy as np
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import WanTransformer3DModel
from tae import TAE
from tenc import TEN
import glob
E=torch.load(sys.argv[2]);C=torch.load(sys.argv[3]);out=sys.argv[4];os.makedirs(out,exist_ok=True)
t=time.time();T=WanTransformer3DModel.from_pretrained('/opt/models/wan',subfolder='transformer',torch_dtype=torch.bfloat16).eval()
for p in T.parameters():p.data=p.data.clone()
D=TAE();N=TEN();print('load',round(time.time()-t,1),flush=True)
def sig(steps,shift):
    s=[1-i/steps for i in range(steps)] if isinstance(steps,int) else [x/1000 for x in steps]
    return [shift*x/(1+(shift-1)*x) for x in s]
for j in json.load(open(sys.argv[1])):
    d=f"{out}/{j['id']}"
    if os.path.exists(d+'/done'):continue
    os.makedirs(d,exist_ok=True);c=C[j.get('first',j['id'])].float();H,W=c.shape[-2:];n=(j.get('f',49)-1)//4+1
    g=torch.Generator().manual_seed(j.get('seed',1));z=torch.randn(1,48,n,H,W,generator=g);mk=torch.ones(1,1,n,H,W);mk[:,:,0]=0;cond=torch.zeros_like(z);cond[:,:,:1]=c
    S=sig(j.get('steps',4),j.get('shift',5.0));t0=time.time();x0=None
    if j.get('src'):
        k=j.get('k',2);S=S[k:] if 'sig' not in j else j['sig'];fl=sorted(glob.glob(j['src']))[j.get('a',0)::j.get('step',1)][:j.get('f',49)]
        fl+= [fl[-1]]*(j.get('f',49)-len(fl));x=torch.stack([torch.from_numpy(np.array(Image.open(q).convert('RGB').resize((W*16,H*16),Image.LANCZOS))).permute(2,0,1).float()/255 for q in fl])
        if j.get('match'):
            # colour of the guide follows the finished first picture (mean and spread per channel), so the clip does not drift back to the raw 3D colours
            r=torch.from_numpy(np.array(Image.open(j['match']).convert('RGB').resize((W*16,H*16),Image.LANCZOS))).permute(2,0,1).float()/255;a_,b_=x[0].mean((1,2),keepdim=True),x[0].std((1,2),keepdim=True);x=((x-a_)/b_*r.std((1,2),keepdim=True)+r.mean((1,2),keepdim=True)).clamp(0,1)
        x=N.enc(x);z=(1-S[0])*x+S[0]*z;print(j['id'],'guide',tuple(x.shape),'start',round(S[0],3),flush=True)
    if os.path.exists(d+'/lat.pt'):x0=torch.load(d+'/lat.pt').float();S=[]
    for i,s in enumerate(S):
        t=time.time();ts=s*1000;inp=(1-mk)*cond+mk*z;tt=(mk[0,0][:,::2,::2]*ts).flatten()[None]
        v=T(hidden_states=inp.to(torch.bfloat16),timestep=tt,encoder_hidden_states=E[j.get('emb',j['id'])],return_dict=False)[0].float()
        x0=z-s*v
        if i+1<len(S):
            q=S[i+1];eta=j.get('eta',1.0);eps=(z-(1-s)*x0)/s if s<1 else z
            ns=torch.randn(z.shape,generator=g);e2=eta*ns+(1-eta**2)**.5*eps;z=(1-q)*x0+q*e2
        print(j['id'],'step',i,round(s,3),round(time.time()-t,1),flush=True)
    z=(1-mk)*cond+mk*x0;torch.save(z.half(),d+'/lat.pt');v=(D.dec(z).permute(0,2,3,1)*255).round().byte().numpy()
    for i,f in enumerate(v):Image.fromarray(f).save(f'{d}/{i:03d}.png',compress_level=1)
    print(j['id'],'all',len(v),round(time.time()-t0,1),flush=True);open(d+'/done','w').write('1')
