# clean.py jobs.json outdir : faceless head plates. job: id, img, box [x0,y0,size] square crop around the head (key picture pixels)
import sys,json,time,os,torch
from PIL import Image
torch.set_num_threads(4);torch.set_grad_enabled(False)
from diffusers import Flux2KleinPipeline
out=sys.argv[2];os.makedirs(out,exist_ok=True);E='clean.pt';T="Remove the eyes, the eyebrows and the mouth from the face in image 1. The face is now completely smooth empty skin without any features. Keep the hair, the head shape, the light, the shadows, the colours, the pose and the background exactly the same as in image 1."
if not os.path.exists(E):
    p=Flux2KleinPipeline.from_pretrained('/opt/models/klein',transformer=None,vae=None,torch_dtype=torch.bfloat16);torch.save(p.encode_prompt(prompt=T,device='cpu',num_images_per_prompt=1,max_sequence_length=512)[0].clone(),E);del p
e=torch.load(E);p=Flux2KleinPipeline.from_pretrained('/opt/models/klein',text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16);p.set_progress_bar_config(disable=True)
for j in json.load(open(sys.argv[1])):
    f=f"{out}/{j['id']}.png"
    if os.path.exists(f):continue
    t=time.time();a=Image.open(j['img']).convert('RGB');x,y,s=j['box'];z=j.get('z',512);c=a.crop((x,y,x+s,y+s)).resize((z,z),Image.LANCZOS);c.save(f"{out}/{j['id']}_in.png")
    r=p(image=[c],prompt_embeds=e,height=z,width=z,num_inference_steps=4,guidance_scale=1.0,generator=torch.Generator().manual_seed(j.get('seed',3))).images[0];r.save(f+'.tmp','PNG');os.replace(f+'.tmp',f);print('clean',j['id'],round(time.time()-t,1),flush=True)
print('ALLDONE',flush=True)
