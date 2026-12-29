# fvae.py : own fast CPU version of the official video decoder (same weights, same maths), frames stay in one memory layout all the way
# python fvae.py outdir id [id...]   reads outdir/id/lat.pt, writes outdir/id/000.png ...
import torch,torch.nn.functional as F,json,sys,os,time
from safetensors import safe_open
torch.set_grad_enabled(False)
CL=torch.channels_last_3d;B=torch.bfloat16
def ns(x,g,act=True,step=1<<15):
    """RMS norm over the channels, gain, SiLU; done in small pieces so that everything stays in the cache"""
    n,c,t,h,w=x.shape;y=x.permute(0,2,3,4,1).reshape(-1,c);o=torch.empty_like(y);step=max(1024,(1<<22)//c)
    for i in range(0,y.shape[0],step):
        f=y[i:i+step].float();f*=g/torch.linalg.vector_norm(f,dim=1,keepdim=True).clamp_min_(1e-12)
        if act:F.silu(f,inplace=True)
        o[i:i+step]=f
    return o.view(n,t,h,w,c).permute(0,4,1,2,3)
class Conv:
    def __init__(s,d,k,kt=3):
        s.w=d[k+'.weight'];s.b=d[k+'.bias'];s.k=s.w.shape[-1];s.kt=s.w.shape[2];s.w=s.w.contiguous(memory_format=CL);s.c=None
    def reset(s):s.c=None
    def __call__(s,x):
        if s.kt>1:
            if s.c is None:s.c=torch.zeros(x.shape[0],x.shape[1],2,*x.shape[3:],dtype=x.dtype).contiguous(memory_format=CL)
            x=torch.cat([s.c,x],2);s.c=x[:,:,-2:].contiguous(memory_format=CL).clone(memory_format=CL)
        p=s.k//2;return F.conv3d(x.contiguous(memory_format=CL),s.w,s.b,padding=(0,p,p))
class Res:
    def __init__(s,d,k):
        g=lambda n:d[f'{k}.{n}.gamma'].float().flatten();s.g1=g('norm1');s.g2=g('norm2');s.g1=s.g1*len(s.g1)**.5;s.g2=s.g2*len(s.g2)**.5
        s.c1=Conv(d,k+'.conv1');s.c2=Conv(d,k+'.conv2');s.sc=Conv(d,k+'.conv_shortcut') if k+'.conv_shortcut.weight' in d else None
    def __call__(s,x):
        h=x if s.sc is None else s.sc(x);x=s.c1(ns(x,s.g1));x=s.c2(ns(x,s.g2));return x.add_(h)
def near(x,rt=1):
    """nearest neighbour x2 in height and width"""
    n,c,t,h,w=x.shape;y=x.permute(0,2,3,4,1).reshape(n*t,h,1,w,1,c).expand(n*t,h,2,w,2,c).reshape(n,t,h*2,w*2,c);return y.permute(0,4,1,2,3)
class Up:
    def __init__(s,d,k,i):
        s.r=[Res(d,f'{k}.resnets.{j}') for j in range(3)];s.up=None;s.tc=None
        if f'{k}.upsampler.resample.1.weight' in d:
            q=dict(d);q['u.weight']=d[f'{k}.upsampler.resample.1.weight'].unsqueeze(2);q['u.bias']=d[f'{k}.upsampler.resample.1.bias'];s.up=Conv(q,'u')
        if f'{k}.upsampler.time_conv.weight' in d:s.tc=Conv(d,f'{k}.upsampler.time_conv');s.tw=s.tc
        s.tcache=None
    def reset(s):s.tcache=None
    def time(s,x,first):
        if first:return x
        if s.tcache is None:s.tcache=torch.zeros(x.shape[0],x.shape[1],2,*x.shape[3:],dtype=x.dtype).contiguous(memory_format=CL)
        y=torch.cat([s.tcache,x],2);s.tcache=y[:,:,-2:].contiguous(memory_format=CL).clone(memory_format=CL)
        y=F.conv3d(y.contiguous(memory_format=CL),s.tc.w,s.tc.b);n,c2,t,h,w=y.shape;c=c2//2;y=y.permute(0,2,3,4,1).reshape(n,t,h,w,2,c).permute(0,1,4,2,3,5).reshape(n,t*2,h,w,c);return y.permute(0,4,1,2,3)
    def __call__(s,x,first):
        x0=x
        for r in s.r:x=r(x)
        if s.up is None:return x
        if s.tc is not None:x=s.time(x,first)
        x=s.up(near(x));n,ci,t,h,w=x0.shape;co=x.shape[1]
        if ci==co:
            y=near(x0)
            if s.tc is not None and not first:y=y.repeat_interleave(2,2)
        else:   # half the channels: even rows take channel 2k, odd rows 2k+1
            q=x0.permute(0,2,3,4,1).reshape(n,t,h,w,co,2).permute(0,1,2,5,3,4).unsqueeze(5).expand(n,t,h,2,w,2,co).reshape(n,t,h*2,w*2,co);y=q.permute(0,4,1,2,3)
        return x.add_(y)
class FVAE:
    def __init__(s,root='/opt/models/wan/vae'):
        c=json.load(open(root+'/config.json'));s.mu=torch.tensor(c['latents_mean']).view(1,48,1,1,1);s.sd=torch.tensor(c['latents_std']).view(1,48,1,1,1);d={}
        with safe_open(root+'/diffusion_pytorch_model.safetensors','pt') as f:
            for k in f.keys():
                if k.startswith('decoder.'):d[k[8:]]=f.get_tensor(k).to(B)
                elif k.startswith('post_quant'):d[k]=f.get_tensor(k).to(B)
        s.d=d;s.pq=(d['post_quant_conv.weight'],d['post_quant_conv.bias']);s.ci=Conv(d,'conv_in');s.m0=Res(d,'mid_block.resnets.0');s.m1=Res(d,'mid_block.resnets.1');s.u=[Up(d,f'up_blocks.{i}',i) for i in range(4)];s.co=Conv(d,'conv_out')
        g=lambda k:(lambda v:v*len(v)**.5)(d[k].float().flatten());s.go=g('norm_out.gamma');a='mid_block.attentions.0.';s.ga=g(a+'norm.gamma');s.qkv=(d[a+'to_qkv.weight'].flatten(1).float(),d[a+'to_qkv.bias'].float());s.pj=(d[a+'proj.weight'].flatten(1).float(),d[a+'proj.bias'].float())
        s.all=[s.ci,s.co]+[c for r in [s.m0,s.m1]+[q for u in s.u for q in u.r] for c in (r.c1,r.c2)]
    def reset(s):
        for c in s.all:c.reset()
        for u in s.u:u.reset()
    def attn(s,x):
        n,c,t,h,w=x.shape;y=ns(x,s.ga,False).permute(0,2,3,4,1).reshape(n*t,h*w,c).float();q,k,v=F.linear(y,*s.qkv).chunk(3,-1);y=F.linear(F.scaled_dot_product_attention(q[:,None],k[:,None],v[:,None])[:,0],*s.pj)
        return x+y.to(B).view(n,t,h,w,c).permute(0,4,1,2,3)
    def frames(s,z):
        """z: 1,48,T,H,W normalised latents -> yields uint8 arrays T',H*16,W*16,3 one latent step at a time"""
        s.reset();z=F.conv3d((z.float()*s.sd+s.mu).to(B),*s.pq)
        for i in range(z.shape[2]):
            f=i==0;x=s.ci(z[:,:,i:i+1].contiguous(memory_format=CL));x=s.m1(s.attn(s.m0(x)))
            for u in s.u:x=u(x,f)
            x=s.co(ns(x,s.go)).float()[0].permute(1,0,2,3)            # T,12,h,w -> unpatchify: channel order c,w,h
            t,c,h,w=x.shape;x=x.reshape(t,3,2,2,h,w).permute(0,4,3,5,2,1).reshape(t,h*2,w*2,3);yield ((x.clamp(-1,1)+1)*127.5).round().byte().numpy()
        s.reset()
if __name__=='__main__':
    import numpy as np
    from PIL import Image
    torch.set_num_threads(int(os.environ.get('TH','4')));V=FVAE();out=sys.argv[1]
    for id in sys.argv[2:]:
        d=f'{out}/{id}';k=0;t=time.time()
        if os.path.exists(d+'/full'):continue
        for a in V.frames(torch.load(d+'/lat.pt')):
            for f in a:Image.fromarray(f).save(f'{d}/{k:03d}.png',compress_level=1);k+=1
        open(d+'/full','w').write('1');print('full',id,k,round(time.time()-t,1),flush=True)
