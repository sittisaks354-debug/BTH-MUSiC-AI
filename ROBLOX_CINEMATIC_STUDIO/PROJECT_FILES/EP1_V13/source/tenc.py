# tenc.py : fast encoder for the video latents (same open TAE weights) : frames -> normalised latents aligned with tae.TAE.dec
import torch,torch.nn as nn,torch.nn.functional as F
from safetensors.torch import load_file
from tae import cv,Mem
class Pool(nn.Module):
    def __init__(s,n,k):super().__init__();s.k=k;s.conv=nn.Conv2d(n*k,n,1,bias=False)
    def forward(s,x):c,h,w=x.shape[1:];return s.conv(x.reshape(-1,s.k*c,h,w))
class TEN(nn.Module):
    def __init__(s,f='/opt/models/tae/taew2_2.safetensors'):
        super().__init__();n=64;D=lambda:nn.Conv2d(n,n,3,stride=2,padding=1,bias=False)
        s.encoder=nn.Sequential(cv(12,n),nn.ReLU(),Pool(n,2),D(),Mem(n,n),Mem(n,n),Mem(n,n),Pool(n,2),D(),Mem(n,n),Mem(n,n),Mem(n,n),Pool(n,1),D(),Mem(n,n),Mem(n,n),Mem(n,n),cv(n,48))
        s.load_state_dict({k:v.float() for k,v in load_file(f).items() if k.startswith('encoder')});s.eval()
    @torch.no_grad()
    def enc(s,x):
        # x: T,3,H,W in 0..1 with T=4n+1 ; first frame is repeated so that latent k covers frames 4k-3..4k
        x=torch.cat([x[:1]]*3+[x]);x=F.pixel_unshuffle(x.float(),2)
        return s.encoder(x).permute(1,0,2,3)[None]
