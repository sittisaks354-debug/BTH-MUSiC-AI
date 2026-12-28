import json,numpy as np
D=json.load(open('/tmp/claude-0/s/924393148190/scratchpad/g81/db.json'))
for g in('Weapons','Equipment'):
    for id,w in sorted(D[g].items()):
        P=w.get('model');
        if not P:continue
        B=[]
        for sh,s,p,r,*_ in P:
            r=r if len(r)==3 else(0,0,0);c,q=np.cos(r),np.sin(r);X=np.array([[1,0,0],[0,c[0],-q[0]],[0,q[0],c[0]]]);Y=np.array([[c[1],0,q[1]],[0,1,0],[-q[1],0,c[1]]]);Z=np.array([[c[2],-q[2],0],[q[2],c[2],0],[0,0,1]]);h=np.abs(Z@Y@X)@(np.array(s)/2);B.append((np.array(p)-h,np.array(p)+h))
        n=len(B);comp=list(range(n))
        def f(i):
            while comp[i]!=i:i=comp[i]
            return i
        for i in range(n):
            for j in range(i):
                if all(B[i][0]<=B[j][1]+.012) and all(B[j][0]<=B[i][1]+.012):comp[f(i)]=f(j)
        k=len({f(i) for i in range(n)})
        if k>1:
            G={}
            for i in range(n):G.setdefault(f(i),[]).append(i)
            print(g,id,w['name'],'แยก',k,'ชิ้น',list(G.values())[1:])
