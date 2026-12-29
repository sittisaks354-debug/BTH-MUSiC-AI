import torch,time
torch.set_num_threads(4)
def b(n,f,fl):
    f();t=time.time();k=0
    while time.time()-t<2.5:f();k+=1
    print(n,round(fl*k/(time.time()-t)/1e9),'GFLOPS',flush=True)
a=torch.randn(4096,3072).to(torch.bfloat16);l=torch.nn.Linear(3072,12288,bias=False).to(torch.bfloat16)
with torch.inference_mode():
    b('linear bf16 4096x3072x12288',lambda:l(a),2*4096*3072*12288)
    c=torch.nn.Conv2d(640,640,3,padding=1,bias=False).to(torch.bfloat16);x=torch.randn(1,640,84,48).to(torch.bfloat16);b('conv bf16',lambda:c(x),2*640*640*9*84*48)
    q=torch.randn(1,24,4096,128).to(torch.bfloat16);b('sdpa bf16',lambda:torch.nn.functional.scaled_dot_product_attention(q,q,q),4*24*4096*4096*128)
    c3=torch.nn.Conv3d(256,256,3,padding=1,bias=False).to(torch.bfloat16);y=torch.randn(1,256,4,120,68).to(torch.bfloat16);b('conv3d bf16',lambda:c3(y),2*256*256*27*4*120*68)
