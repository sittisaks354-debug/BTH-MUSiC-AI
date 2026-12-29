"""sr.py: Real-ESRGAN general x4v3 (BSD-3) in bf16 on the CPU"""
import torch,torch.nn as nn,numpy as np,cv2,time,os
from safetensors.torch import load_file
class Net(nn.Module):
    def __init__(s,nf=64,nc=32,up=4):
        super().__init__();s.up=up;b=[nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)]
        for _ in range(nc):b+=[nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        b+=[nn.Conv2d(nf,3*up*up,3,1,1)];s.body=nn.ModuleList(b);s.ps=nn.PixelShuffle(up)
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return s.ps(o).float()+nn.functional.interpolate(x.float(),scale_factor=s.up,mode='nearest')
N=None
def net():
    global N
    if N is None:
        torch.set_num_threads(int(os.environ.get('TH','4')));N=Net();sd=load_file('/opt/models/sr/model.safetensors');sd=sd.get('params',sd);N.load_state_dict(sd);N=N.to(torch.bfloat16).to(memory_format=torch.channels_last).eval()
    return N
@torch.inference_mode()
def up(im,size=(1080,1920),pre=1.0,mix=.35):
    """im BGR uint8/float 0..255 -> float32 BGR at size"""
    m=net();q=im if pre==1 else cv2.resize(im,None,fx=pre,fy=pre,interpolation=cv2.INTER_AREA)
    x=torch.from_numpy(np.ascontiguousarray(np.float32(q)[...,::-1])).permute(2,0,1)[None]/255
    y=m(x.to(torch.bfloat16).to(memory_format=torch.channels_last))[0].permute(1,2,0).numpy()[...,::-1]*255
    y=cv2.resize(np.clip(y,0,255),size,interpolation=cv2.INTER_AREA)
    if mix:        # keep the real pores, cloth and paper of the picture, and its own slow colours
        l=cv2.resize(np.float32(im),size,interpolation=cv2.INTER_LANCZOS4);y=y*(1-mix)+(l+.55*(l-cv2.GaussianBlur(l,(0,0),1.6)))*mix
        q=(size[0]//4,size[1]//4);d=cv2.resize(l,q,interpolation=cv2.INTER_AREA)-cv2.resize(y,q,interpolation=cv2.INTER_AREA);y=y+cv2.resize(cv2.GaussianBlur(d,(0,0),4),size,interpolation=cv2.INTER_LINEAR)
    return np.clip(y,0,255)
if __name__=='__main__':
    import sys
    a=cv2.imread('../p1/v/k36/030.png')[:,6:474];net()
    for p in (1.0,.75,.5):
        t=time.time();y=up(a,pre=p);t2=time.time();y=up(a,pre=p);print(p,y.shape,round(t2-t,2),round(time.time()-t2,2));cv2.imwrite(f'sr{p}.png',y)
    l=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_LANCZOS4);cv2.imwrite('srl.png',l)
    bx=(slice(330,1130),slice(300,900));S=[cv2.imread(f)[bx] for f in ('srl.png','sr0.5.png','sr0.75.png','sr1.0.png')];cv2.imwrite('sr.jpg',np.hstack(S),[1,93])
