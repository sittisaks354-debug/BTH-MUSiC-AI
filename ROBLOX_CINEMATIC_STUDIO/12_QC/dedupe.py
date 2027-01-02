"""dedupe.py [go] : files with exactly the same bytes share one place on disk (hard link). No name disappears, no content changes."""
import os,sys,hashlib,collections,filecmp
go='go' in sys.argv;D=collections.defaultdict(list);X=('.webp','.png','.jpg','.wav','.mp4','.mp3','.npy')
for d,_,F in os.walk('/tmp/claude-0/s/924393148190/scratchpad'):
    if '/v8/wh' in d or 'node_modules' in d or '/ep07' in d or '/ep08' in d:continue
    for f in F:
        if not f.endswith(X):continue
        p=os.path.join(d,f)
        try:s=os.lstat(p)
        except OSError:continue
        if os.path.islink(p) or s.st_size<8000:continue
        D[s.st_size].append((p,s.st_ino))
T=0;n=0;G=collections.Counter()
for z,L in D.items():
    if len({i for _,i in L})<2:continue
    H=collections.defaultdict(list)
    for p,i in L:H[hashlib.sha256(open(p,'rb').read()).digest()].append((p,i))
    for x in H.values():
        k,ki=x[0];seen={ki}
        for p,i in x[1:]:
            if i==ki:continue
            if i not in seen:T+=z;seen.add(i)
            G[os.path.dirname(p).split('scratchpad/')[1]]+=1
            if go and filecmp.cmp(k,p,False):
                m=os.stat(p);t=p+'.lnk~';os.link(k,t);os.replace(t,p);n+=1
print('can share MB',T>>20,'done',n);print(G.most_common(14))
