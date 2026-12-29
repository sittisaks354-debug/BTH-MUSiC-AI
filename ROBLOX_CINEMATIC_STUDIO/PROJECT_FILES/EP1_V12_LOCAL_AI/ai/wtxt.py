# wtxt.py jobs.json out.pt : UMT5 text stage streamed block by block (needs ~1.5 GB)
import sys,json,time,re,gc,torch,numpy as np
torch.set_num_threads(4);torch.set_grad_enabled(False)
from gguf import GGUFReader,dequantize
from transformers import UMT5Config,AutoTokenizer
from transformers.models.umt5.modeling_umt5 import UMT5Block,UMT5LayerNorm
t0=time.time();cfg=UMT5Config.from_pretrained('/opt/models/wan/text_encoder');cfg.is_decoder=False;cfg.use_cache=False;cfg._attn_implementation='eager'
R={'attn_q':'layer.0.SelfAttention.q','attn_k':'layer.0.SelfAttention.k','attn_v':'layer.0.SelfAttention.v','attn_o':'layer.0.SelfAttention.o','attn_norm':'layer.0.layer_norm','attn_rel_b':'layer.0.SelfAttention.relative_attention_bias','ffn_gate':'layer.1.DenseReluDense.wi_0','ffn_up':'layer.1.DenseReluDense.wi_1','ffn_down':'layer.1.DenseReluDense.wo','ffn_norm':'layer.1.layer_norm'}
T={x.name:x for x in GGUFReader('/opt/models/umt5/umt5-xxl-encoder-Q5_K_M.gguf').tensors}
def W(n,dt=torch.bfloat16):x=T[n];return torch.from_numpy(np.array(dequantize(x.data,x.tensor_type),dtype=np.float32)).to(dt)
J=json.load(open(sys.argv[1]));tk=AutoTokenizer.from_pretrained('/opt/models/wan/tokenizer');em=T['token_embd.weight'];H={}
for j in J:
    ids=tk(' '.join(j['prompt'].split()),max_length=512,truncation=True).input_ids
    H[j['id']]=torch.from_numpy(np.array(dequantize(em.data[np.array(ids)],em.tensor_type),dtype=np.float32))[None]
print('embed',round(time.time()-t0,1),{k:tuple(v.shape) for k,v in list(H.items())[:2]},flush=True)
b=UMT5Block(cfg,has_relative_attention_bias=True).to(torch.bfloat16).eval() if 'has_relative_attention_bias' in UMT5Block.__init__.__code__.co_varnames else UMT5Block(cfg).to(torch.bfloat16).eval()
P=dict(b.named_parameters())
for i in range(cfg.num_layers):
    for k,v in R.items():P[v+'.weight'].copy_(W(f'enc.blk.{i}.{k}.weight').reshape(P[v+'.weight'].shape))
    for k in H:
        o=b(H[k].to(torch.bfloat16));H[k]=(o if torch.is_tensor(o) else o[0]).float()
ln=W('enc.output_norm.weight',torch.float32);E={}
for k,h in H.items():
    h=h*torch.rsqrt(h.pow(2).mean(-1,keepdim=True)+cfg.layer_norm_epsilon)*ln;z=torch.zeros(1,512,4096);z[:,:h.shape[1]]=h;E[k]=z.to(torch.bfloat16)
torch.save(E,sys.argv[2]);print('all',len(E),round(time.time()-t0,1),float(h.std()),flush=True)
