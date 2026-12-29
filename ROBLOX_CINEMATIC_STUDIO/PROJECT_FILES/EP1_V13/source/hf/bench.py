import torch,time,torch.nn as nn
torch.set_num_threads(3);torch.set_grad_enabled(False);l=nn.Linear(3072,3072,bias=False);x=torch.randn(1,4096,3072)
def t(f,n=2):
    f();a=time.time();[f() for _ in range(n)];return round((time.time()-a)/n*1000)
print('fp32',t(lambda:l(x)),'ms');q=torch.ao.quantization.quantize_dynamic(nn.Sequential(l),{nn.Linear},dtype=torch.qint8);print('int8',t(lambda:q(x)),'ms',torch.backends.quantized.engine)
b=nn.Linear(3072,3072,bias=False).to(torch.bfloat16);y=x[:,:512].to(torch.bfloat16);a=time.time();b(y);print('bf16 x8',round((time.time()-a)*8000),'ms')
