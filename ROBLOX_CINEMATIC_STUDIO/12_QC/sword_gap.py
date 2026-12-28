"""ตรวจดาบจมหัวหรือลำตัว ทุกเฟรมของช็อตต่อสู้"""
import sys,film8;from film8 import *
import film8 as F;H=[];o=F.held
def h(ch,*a,**k):r=o(ch,*a,**k);H.append((ch,r));return r
F.held=h
for sh in sys.argv[1:]:
    H.clear();scene(64,112,1,1);D,A,tick=getattr(F,'shot_'+sh)();tick(0,None);tick(0,None);bad={}
    for k in range(-14,round(D*24)):
        tick(k/24 if k>0 else k/24*(.35 if sh not in('run','clash') else 0),1/24) if sh not in('run','clash') or k>0 else tick(0.,1/24)
        if k<0:continue
        for ch,sw in H:
            M=F.swm(ch,sw)
            for c in A:
                for nm,j,lo,hi in(('หัว','head',(-.50,-.44,.03),(.50,.44,1.0)),('ตัว','chest',(-.34,-.20,-.5),(.34,.20,.0))):
                    I=c.JM[j].inverted();n=sum(all(l<v<u for v,l,u in zip(I@(M@V((0,0,z))),lo,hi)) for z in np.linspace(.18,1.45,28))
                    if n:bad.setdefault((ch.id,c.id,nm),[]).append(k)
    print(sh,'ดาบของ->ตัวที่โดน',{k:(len(v),v[0],v[-1]) for k,v in bad.items()} or 'ไม่มี',flush=True)
