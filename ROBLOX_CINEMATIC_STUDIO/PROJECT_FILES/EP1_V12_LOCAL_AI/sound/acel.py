"""acel.py jobs.json : music cues with ACE-Step 1.5 turbo (MIT) running on this machine, no quota. same job format as ace.py"""
import json,sys,os,time,torch,numpy as np,soundfile as sf
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import AceStepPipeline
t=time.time();p=AceStepPipeline.from_pretrained('/opt/models/ace',torch_dtype=torch.bfloat16);p.set_progress_bar_config(disable=True);V=p.vae.to(torch.float32);print('load',round(time.time()-t,1),flush=True)
def dec(z):
    """z: 1 x c x n latents -> audio, in overlapping pieces so it stays small in memory"""
    n=z.shape[-1];w,ov=160,16;hop=1920;o=np.zeros((2,n*hop),np.float32);g=np.zeros(n*hop,np.float32);a=0
    while a<n:
        b=min(a+w,n);x=V.decode(z[...,a:b].float()).sample[0].numpy();m=x.shape[1];f=np.ones(m,np.float32);k=ov*hop
        if a>0:f[:k]=np.linspace(0,1,k)
        if b<n:f[-k:]=np.linspace(1,0,k)
        o[:,a*hop:a*hop+m]+=x*f;g[a*hop:a*hop+m]+=f
        if b==n:break
        a=b-ov
    return o/np.maximum(g,1e-4)
for j in json.load(open(sys.argv[1])):
    f=j['name']+'.wav'
    if os.path.exists(f) or os.path.exists(j['name']+'.mp3'):continue
    t=time.time();r=p(prompt=j['tags'],lyrics=j.get('lyrics','[Instrumental]'),vocal_language=j.get('lang','unknown'),audio_duration=float(j['dur']),num_inference_steps=j.get('steps',8),shift=3.0,bpm=j['bpm'],keyscale=j['key'],timesignature=j.get('ts','4'),generator=torch.Generator().manual_seed(j.get('seed',1)),output_type='latent');z=r.audios if hasattr(r,'audios') else r[0]
    z=torch.as_tensor(z);print(j['name'],'latent',tuple(z.shape),round(time.time()-t,1),'s',flush=True)
    if z.shape[1]!=64:z=z.transpose(1,2)
    x=dec(z);x=x/max(np.abs(x).max(),1e-4)*.89;sf.write(f,x.T,48000,subtype='PCM_24');print(j['name'],'ok',round(time.time()-t,1),'s rms',round(float(np.sqrt((x**2).mean())),3),flush=True)
