"""captions that are on screen at the same time"""
import re
L=[]
for x in open('cap7.ass'):
    if not x.startswith('Dialogue'):continue
    p=x.split(',',9);f=lambda s:sum(float(a)*b for a,b in zip(s.split(':'),(3600,60,1)));L.append((f(p[1]),f(p[2]),re.sub(r'\{.*?\}','',p[9]).strip()))
L.sort();n=0
for i,a in enumerate(L):
    for b in L[i+1:]:
        if b[0]<a[1]-.001:n+=1;print('CLASH',a,b)
    if a[1]-a[0]<.55:print('SHORT',a)
print(len(L),'lines',n,'clashes')
