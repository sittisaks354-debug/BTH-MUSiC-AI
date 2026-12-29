# tae.py : small open decoder for the video latents (Apache-2.0 LightTAE weights)
import torch,torch.nn as nn,torch.nn.functional as F
from safetensors.torch import load_file
def cv(a,b,**k):return nn.Conv2d(a,b,3,padding=1,**k)
class Clamp(nn.Module):
    def forward(s,x):return torch.tanh(x/3)*3
class Mem(nn.Module):
    def __init__(s,a,b):super().__init__();s.conv=nn.Sequential(cv(a*2,b),nn.ReLU(),cv(b,b),nn.ReLU(),cv(b,b));s.skip=nn.Conv2d(a,b,1,bias=False) if a!=b else nn.Identity()
    def forward(s,x):p=F.pad(x[:-1],(0,0,0,0,0,0,1,0));return F.relu(s.conv(torch.cat([x,p],1))+s.skip(x))
class Grow(nn.Module):
    def __init__(s,n,k):super().__init__();s.conv=nn.Conv2d(n,n*k,1,bias=False)
    def forward(s,x):c,h,w=x.shape[1:];return s.conv(x).reshape(-1,c,h,w)
class TAE(nn.Module):
    def __init__(s,f='/opt/models/tae/taew2_2.safetensors'):
        super().__init__();n=[256,128,64,64];U=lambda:nn.Upsample(scale_factor=2)
        s.decoder=nn.Sequential(Clamp(),cv(48,n[0]),nn.ReLU(),Mem(n[0],n[0]),Mem(n[0],n[0]),Mem(n[0],n[0]),U(),Grow(n[0],1),cv(n[0],n[1],bias=False),Mem(n[1],n[1]),Mem(n[1],n[1]),Mem(n[1],n[1]),U(),Grow(n[1],2),cv(n[1],n[2],bias=False),Mem(n[2],n[2]),Mem(n[2],n[2]),Mem(n[2],n[2]),U(),Grow(n[2],2),cv(n[2],n[3],bias=False),nn.ReLU(),cv(n[3],12))
        w={k:v.float() for k,v in load_file(f).items() if k.startswith('decoder')};s.load_state_dict(w);s.to(memory_format=torch.channels_last).eval()
    @torch.no_grad()
    def dec(s,z):
        # z: 1,48,T,H,W normalised latents -> T',3,H*16,W*16 in 0..1
        x=z[0].permute(1,0,2,3).float().contiguous(memory_format=torch.channels_last)
        with torch.autocast('cpu',torch.bfloat16):x=s.decoder(x)
        return F.pixel_shuffle(x.float(),2).clamp(0,1)[3:]
