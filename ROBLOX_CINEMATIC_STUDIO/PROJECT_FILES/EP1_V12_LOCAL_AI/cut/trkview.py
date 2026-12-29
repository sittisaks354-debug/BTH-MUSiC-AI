"""trkview.py cut [k ...]: tracked plane drawn on the raw clip frames"""
import sys,cv2,numpy as np,comp,edl,fin
from ann import A
c=edl.D[sys.argv[1]];clip=c['clip'];F=fin.load(clip);O=[]
L=[(f.get('ann',clip.split('_')[0]),None) for f in c.get('faces',[])]+[(l['name'],l) for l in c.get('locks',[])]
ks=[int(x) for x in sys.argv[2:]] or list(np.linspace(0,len(F)-1,6).astype(int));I=[F[k].copy() for k in ks]
for n,l in L:
    if l is None:a=A[n];T=comp.trk(clip,n,a['quad'],comp.feats(a),top=a.get('top',.45))
    else:T=comp.trk(clip,n,l['quad'],l.get('feats',()),top=0.,**l.get('tk',{}))
    for i,k in enumerate(ks):cv2.polylines(I[i],[np.int32(T[k]*16)],True,(0,255,0),1,cv2.LINE_AA,4)
cv2.imwrite('g.jpg',np.hstack(I),[1,90])
