# say.py jobs.json outdir : local Thai voices with VoxCPM2 (Apache-2.0). job: id,text,desc?,ref?,seed?,cfg?,steps?
import sys,json,os,time,types,torch,numpy as np,soundfile as sf
torch.set_num_threads(4)
from voxcpm.model.voxcpm2 import VoxCPM2Model
from voxcpm import VoxCPM
out=sys.argv[2];os.makedirs(out,exist_ok=True);t=time.time()
m=VoxCPM('/opt/models/vox',zipenhancer_model_path=None,enable_denoiser=False,optimize=False,device='cpu')
for p in m.tts_model.parameters():p.data=p.data.clone()
sr=m.tts_model.sample_rate;print('load',round(time.time()-t,1),sr,m.tts_model.config.dtype,flush=True)
for j in json.load(open(sys.argv[1])):
    f=f"{out}/{j['id']}.wav"
    if os.path.exists(f):continue
    t=time.time();torch.manual_seed(j.get('seed',1));k=dict(cfg_value=j.get('cfg',2.0),inference_timesteps=j.get('steps',10),max_len=j.get('max',160),retry_badcase=False)
    if j.get('ref'):k['reference_wav_path']=j['ref']
    if j.get('ptext'):k.update(prompt_wav_path=j['ref'],prompt_text=j['ptext'])
    w=m.generate(text=(f"({j['desc']})" if j.get('desc') else '')+j['text'],**k);sf.write(f,w,sr);print(j['id'],round(len(w)/sr,2),'s in',round(time.time()-t,1),flush=True)
