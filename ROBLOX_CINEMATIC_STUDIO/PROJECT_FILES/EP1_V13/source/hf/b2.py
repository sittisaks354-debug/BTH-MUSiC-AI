import torch,time,torch.nn.functional as F
torch.set_num_threads(4);torch.set_grad_enabled(False)
x=torch.randn(1,256,1,128,72).contiguous(memory_format=torch.channels_last_3d);w=torch.randn(256,256,3,3,3)
for n,d in(('fp32',torch.float32),('bf16',torch.bfloat16)):
    a,b=torch.cat([x]*3,2).to(d),w.to(d);F.conv3d(a,b,padding=(0,1,1));t=time.time();F.conv3d(a,b,padding=(0,1,1));print('conv',n,round((time.time()-t)*1000),'ms',flush=True)
