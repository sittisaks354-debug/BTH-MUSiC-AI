"""weapon vs head/torso/leg boxes for every clip of every style, no rendering. python3 pen8.py"""
from gear8 import *
def pts(parts):
    o=[]
    for sh,sz,p,r,k,c in parts:
        from mathutils import Euler
        R=Euler(tuple(r) if len(r)==3 else (0,0,0)).to_matrix();n=max(2,int(max(sz)/.08));ax=int(np.argmax(sz))
        for i in range(n):
            v=[0,0,0];v[ax]=(i/(n-1)-.5)*sz[ax];o.append(V(p)+R@V(v))
    return o
BOX=dict(head=((-.50,-.46,.06),(.50,.46,1.0)),chest=((-.42,-.24,-.35),(.42,.24,.38)))
def run(only=None):
    from mathutils import Euler
    base(0);d=copy.deepcopy(dna8.DNA['CH02']);d['hair']=None;d['acc']=[];d['cape']={};dna8.DNA['CH02']=d;c=Char('CH02');G=DB['Grips'];res={}
    own={w['style']:w for w in DB['Weapons'].values()}
    for st,w in sorted(own.items()):
        if only and st not in only:continue
        S_=DB['Styles'][st];P=np.array([list(v)+[1] for v in pts(w['model'])]);g=G.get(S_.get('grip') or S_['hold'],G['R'])
        for cl,fr in DB['Clips'][st].items():
            for f,p in enumerate(fr[::4]):
                c.pose(topose(c,p));bad=None
                for q in g:
                    m=c.JM['wr'+q['hand']]@T(*q['pos'])@Euler(q['rot'],'XYZ').to_matrix().to_4x4()
                    m=np.array(m);IH=np.linalg.inv(np.array(c.JM['head']))@m
                    for j,(lo,hi) in BOX.items():
                        x=(P@(np.linalg.inv(np.array(c.JM[j]))@m).T)[:,:3];n=int(((x>lo)&(x<hi)).all(1).sum())
                        if n:e=res.setdefault((st,cl,j),[0,0]);e[0]+=1;e[1]=max(e[1],n/len(P))
                    if cl in('Idle','Block'):
                        x=(P@IH.T);n=int(((x[:,1]<-.46)&(abs(x[:,0])<.4)&(x[:,2]>.12)&(x[:,2]<.8)).sum())
                        if n:e=res.setdefault((st,cl,'FACE'),[0,0]);e[0]+=1;e[1]=max(e[1],n/len(P))
    return res
if __name__=='__main__':
    r=run([k for i,k in enumerate(sorted(DB['Styles'])) if i%2==int(sys.argv[1])]);from collections import defaultdict;d=defaultdict(list)
    for (s,cl,j),(n,m) in r.items():
        if m>.12:d[cl,j].append(f'{s}:{n}f/{m:.0%}')
    for k,v in sorted(d.items()):print(k,' '.join(v))
    print('รวมเฟรมที่จม',sum(n for (s,c_,j),(n,m) in r.items() if j!='FACE' and m>.12))
