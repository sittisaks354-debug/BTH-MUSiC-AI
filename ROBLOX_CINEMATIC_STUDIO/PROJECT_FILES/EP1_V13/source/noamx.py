"""noamx.py : on a processor without AMX the half precision matrix products crawl; do them in full precision one layer at a time (weights stay small in memory)"""
import torch,torch.nn as nn,torch.nn.functional as F
if 'amx_bf16' not in open('/proc/cpuinfo').read():
    def lin(s,x):return F.linear(x.float(),s.weight.float(),None if s.bias is None else s.bias.float()).to(x.dtype)
    nn.Linear.forward=lin;_s=F.scaled_dot_product_attention
    def sdpa(query,key,value,attn_mask=None,**a):
        q,k,v=query,key,value
        d=q.dtype;m=attn_mask.float() if attn_mask is not None and attn_mask.is_floating_point() else attn_mask;return _s(q.float(),k.float(),v.float(),attn_mask=m,**a).to(d)
    F.scaled_dot_product_attention=sdpa;torch.nn.functional.scaled_dot_product_attention=sdpa;print('full precision mode (no AMX)',flush=True)
    for _C in(nn.Conv2d,):
        def cf(s,x,w,b,_o=_C._conv_forward):
            d=x.dtype;return F.conv2d(F.pad(x.float(),s._reversed_padding_repeated_twice,mode=s.padding_mode) if s.padding_mode!='zeros' else x.float(),w.float(),None if b is None else b.float(),s.stride,(0,0) if s.padding_mode!='zeros' else s.padding,s.dilation,s.groups).to(d)
        _C._conv_forward=cf
