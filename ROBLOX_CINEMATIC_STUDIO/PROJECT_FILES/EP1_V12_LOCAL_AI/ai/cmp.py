import sys,time,torch,numpy as np,os
from PIL import Image
torch.set_num_threads(4)
from tae import TAE
z=torch.load('v1/w1/lat.pt')
for f in ('lighttaew2_2_v2','taew2_2'):
    m=TAE(f'/opt/models/tae/{f}.safetensors');t=time.time();v=m.dec(z);print(f,tuple(v.shape),round(time.time()-t,1),flush=True)
    d='v1/'+f;os.makedirs(d,exist_ok=True)
    for i,x in enumerate(v):Image.fromarray((x.permute(1,2,0)*255).round().byte().numpy()).save(f'{d}/{i:03d}.png',compress_level=1)
L=[0,12,24,36,48];s=Image.new('RGB',(480*5,832*1))
for i,k in enumerate(L):s.paste(Image.open(f'v1/w1/{k:03d}.png'),(480*i,0))
s.save('v1/sheet.jpg',quality=90)
s=Image.new('RGB',(480*3,832))
for i,d in enumerate(('w1','lighttaew2_2_v2','taew2_2')):s.paste(Image.open(f'v1/{d}/030.png'),(480*i,0))
s.save('v1/dec.jpg',quality=93)
