"""หามุมแขนและข้อมือของท่าหลักที่อาวุธไม่จมหัว/ลำตัว  python3 fit_poses.py out.luau"""
from pen8 import *;from mathutils import Euler
import numpy as np
base(0);d=copy.deepcopy(dna8.DNA['CH02']);d['hair']=None;d['acc']=[];d['cape']={};dna8.DNA['CH02']=d;c=Char('CH02')
G=DB['Grips'];own={}
for w in DB['Weapons'].values():own.setdefault(w['style'],w)
WP={}
for st,w in own.items():
    S_=DB['Styles'][st];WP[st]=(np.array([list(v)+[1] for v in pts(w['model'])]),[(q['hand'],np.array(T(*q['pos'])@Euler(q['rot'],'XYZ').to_matrix().to_4x4())) for q in G.get(S_.get('grip') or S_['hold'],G['R'])])
use={}
for st,S_ in DB['Styles'].items():
    if st not in WP:continue
    for g in('Guards','Blocks'):use.setdefault(f"{g}.{S_['hold']}",set()).add(st)
    for m in S_['light']+[S_['heavy'],S_['special'],S_['counter']]:
        for ph in 'whf':use.setdefault(f"Moves.{m['anim']}.{ph}",set()).add(st)
wst={w['owner']:w['style'] for w in DB['Weapons'].values() if w.get('owner')};wid={i:w['style'] for i,w in DB['Weapons'].items()}
for k in DB['Skills'].values():
    st=wst.get(k['owner']) or wid.get(k['owner'])
    if st and k['kind']!='passive':
        for ph in 'whf':use.setdefault(f"Moves.{k['anim']}.{ph}",set()).add(st)
LO=dict(head=(-.56,-.54,-.02),chest=(-.47,-.29,-.38));HI=dict(head=(.56,.52,1.06),chest=(.47,.29,.42))
SHP=('Guards.shield','Blocks.shield','Moves.bash.w','Moves.bash.h','Moves.bash.f')
def cost(p,sts,face,sh=0):
    c.pose(topose(c,p));t=0;J={k:np.linalg.inv(np.array(c.JM[k])) for k in LO};H={k:np.array(c.JM['wr'+k]) for k in 'RL'}
    for st in sts:
        P,gs=WP[st]
        for h,g in gs:
            m=H[h]@g
            for k in LO:
                x=(P@(J[k]@m).T)[:,:3];dd=np.minimum(x-LO[k],np.array(HI[k])-x).min(1);t+=np.clip(dd+.03,0,.3).sum()/len(P)*12/len(sts)**.5
            if sh and st=='shield':n=m[:3,:3]/c.S;t+=1.6*(1-min(1,-(n@(0,-1,0))[1]*-1 if 0 else (n@np.array((0,-1,0)))@np.array((0,-1,0))))+.8*(1-(n@np.array((0,0,1)))[2])
            if face:x=P@(J['head']@m).T;t+=((x[:,1]<-.4)&(abs(x[:,0])<.44)&(x[:,2]>.06)&(x[:,2]<.84)).mean()*2/len(sts)**.5
    return t
def fit(path):
    p=DB['Keys']
    for k in path.split('.'):p=p[k]
    b=dict(DB['Rest'],**p);b={k:(list(v) if isinstance(v,list) else v) for k,v in b.items()};sts=sorted(use[path]);face=path[0] in 'GB'
    left=any(h=='L' for st in sts for h,_ in WP[st][1]);right=any(h=='R' for st in sts for h,_ in WP[st][1])
    ks=(['aR','wR'] if right else [])+(['aL','wL'] if left else [])
    v0=np.concatenate([b[k] for k in ks]);lim=np.concatenate([(.35,.40,.35,.45) if k[0]=='a' else (1.1,.35,1.4) for k in ks]);wt=np.concatenate([(.5,.4,.3,.35) if k[0]=='a' else (.10,.2,.10) for k in ks])
    lo=np.maximum(v0-lim,np.concatenate([(-1.05,-.8,-.4,0) if k[0]=='a' else (-1.1,-.4,-1.4) for k in ks]));hi=np.minimum(v0+lim,np.concatenate([(3.05,1.5,1.2,2.3) if k[0]=='a' else (1.1,.4,1.4) for k in ks]))
    def ev(v):
        q=dict(b);i=0
        for k in ks:n=len(b[k]);q[k]=list(v[i:i+n]);i+=n
        return cost(q,sts,face,path in SHP)
    pen0=ev(v0)
    if pen0<.02:return None,pen0,pen0
    r=np.random.default_rng(3);f=lambda v:(e:=ev(v))+(wt*np.abs(v-v0)).sum()*.35
    best=v0;fb=f(v0);sig=(hi-lo)*.35
    for it in range(260):
        if it%65==64:sig=sig*.55
        m=r.random(len(v0))<.5;v=np.clip(best+r.normal(size=len(v0))*sig*m,lo,hi);y=f(v)
        if y<fb:best,fb=v,y
    out={};i=0
    for k in ks:out[k]=[round(float(x),3) for x in best[i:i+len(b[k])]];i+=len(b[k])
    return out,pen0,ev(best)
if __name__=='__main__':
    k,n=int(sys.argv[2]),int(sys.argv[3])
    with open(f'{sys.argv[1]}.{k}','w') as F:
        for i,path in enumerate(sorted(use)):
            if i%n!=k:continue
            o,a,b_=fit(path)
            if o:F.write('\t["%s"] = { %s },\n'%(path,', '.join('%s = { %s }'%(k_,', '.join(map(str,v))) for k_,v in o.items())))
            print(f'{path} {a:.2f}->{b_:.2f}',flush=True)
