"""how far the middle of each hand is from the grip, per frame, for a riding cut (no rendering)"""
import sys,numpy as np,road14,set14,rig14
def run(c,every=6):
    S=set14.Stage() if hasattr(set14,'Stage') else None
    rec=[];o=rig14.Ch.grab
    def g(s,G,sd,grip,*a,**k):
        r=o(s,G,sd,grip,*a,**k);tip=k.get('tip',(0,0,-.155));rec.append((sd,np.linalg.norm((G['wr'+sd]@np.r_[np.float64(tip),1])[:3]-np.float64(grip))));return r
    rig14.Ch.grab=g;f=getattr(road14,c)(S)
    out=[]
    for k in range(0,road14.CUT[c],every):
        rec.clear();f(k/30);out.append((k,max(r[1] for r in rec if r[0]=='L'),max(r[1] for r in rec if r[0]=='R')))
    rig14.Ch.grab=o;print(c,' '.join(f'{k}:{a:.2f}/{b:.2f}' for k,a,b in out))
for c in sys.argv[1:]:run(c)
