"""exposure.py lowdir : one exposure per shot, from the small frames, so every scene sits at its own brightness target"""
import sys,glob,json,re,numpy as np
sys.path.insert(0,'../v17');from dev import dev
from edl2 import E,IN
from mix2_sets import DEPOT,HALL
o=sys.argv[1];X=json.load(open('ex.json')) if len(sys.argv)>2 and __import__('os').path.exists('ex.json') else {}
T=lambda s:.362 if s in DEPOT else .43 if s in HALL else .41 if s in('turn','slip1','vanish','slip2','look') else .44
for e in E:
    s=e[0]
    if len(sys.argv)>2 and s not in sys.argv[2:]:continue
    F=sorted(glob.glob(f'{o}/{s}_???.exr'));F=F[::max(1,len(F)//8)]
    def one(F):
        f=lambda x:float(np.mean([dev(p,x).mean() for p in F]));a,b=.40,2.2
        for _ in range(6):
            m=(a+b)/2
            if f(m)<T(s):a=m
            else:b=m
        return round((a+b)/2,3)
    k=lambda p:int(p[-7:-4]);A=[p for p in F if s in IN and k(p)<IN[s]*30];B=[p for p in F if s in IN and k(p)>=IN[s]*30]
    X[s]=[one(A),one(B)] if A and B else one(F);print(s,len(F),'exposure',X[s],flush=True)
json.dump(X,open('ex.tmp','w'));__import__('os').replace('ex.tmp','ex.json')
