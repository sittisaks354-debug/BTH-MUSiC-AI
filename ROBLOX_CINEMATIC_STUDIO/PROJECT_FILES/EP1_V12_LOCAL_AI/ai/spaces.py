import os,time,shutil,sys
os.environ.setdefault('SSL_CERT_FILE','/root/.ccr/ca-bundle.crt')
from gradio_client import Client
P="Premium stylized 3D animated film still, blocky toy character world, rainy rooftop of an old concrete apartment at night, puddles, giant moon behind clouds, distant city windows, water tank, laundry line, soft volumetric light, vertical, no people"
def one(n,h,api,kw):
    t=time.time()
    try:
        c=Client(h,verbose=False);r=c.predict(api_name=api,**kw);r=r[0] if isinstance(r,(list,tuple)) else r;r=r['path'] if isinstance(r,dict) else r;shutil.copy(r,n+os.path.splitext(r)[1]);print(n,'ok',round(time.time()-t,1),r)
    except Exception as e:print(n,'FAIL',type(e).__name__,str(e)[:300],round(time.time()-t,1))
if sys.argv[1]=='q':one('qwen','https://mcp-tools-qwen-image-fast.hf.space/','/generate_image',dict(prompt=P,seed=5,randomize_seed=False,aspect_ratio='9:16',guidance_scale=1,num_inference_steps=8))
if sys.argv[1]=='f':
    c=Client('https://mcp-tools-flux-1-krea-dev.hf.space/',verbose=False);print(c.view_api(return_format='str')[:1500])
    one('flux','https://mcp-tools-flux-1-krea-dev.hf.space/','/infer',dict(prompt=P,seed=5,randomize_seed=False,width=768,height=1344,guidance_scale=4.5,num_inference_steps=28))
