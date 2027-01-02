"""redmix(TH, list) : a whole red line is hard to read on brown and dark blue -> first part white, last part red. '|' marks the change"""
def redmix(TH,L):
    L=list(L)
    for k in TH:
        for i,e in enumerate(TH[k]):
            e=list(e)
            for j in range(2,len(e)):
                for t in L[:]:
                    a,b=t.split('|')
                    if e[j]=='{RD}'+a+b:e[j]=a+'{RD}'+b;L.remove(t);break
            TH[k][i]=tuple(e)
    if L:raise SystemExit('redmix: not found '+str(L))
