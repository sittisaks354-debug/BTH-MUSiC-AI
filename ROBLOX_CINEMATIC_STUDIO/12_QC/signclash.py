"""signclash.py ep : captions that are on screen at the same time and place as a sign (panel, word, chip)"""
import sys,re,os,cv2
e=sys.argv[1];os.chdir(f'/tmp/claude-0/s/924393148190/scratchpad/ep0{e}');sys.path.insert(0,'.')
m=__import__(f'edl0{e}' if e!='4' else 'edl4');src=open(f'post{e}.py').read();i=src.index('SIGN=dict(');j=src.index('for s_ in SIGN.get');SIGN=eval(src[i+5:j].strip());tune=f'tune{e}.py'
if os.path.exists(tune) and 'SIGN' in open(tune).read():print('tune changes SIGN: check by eye')
from PIL import ImageFont
F=[f for f in __import__('glob').glob('../ai/fonts/*') if 'anit' in f];f=sorted(F)[-1];sec=lambda q:sum(float(a)*b for a,b in zip(q.split(':'),(3600,60,1)));C=[]
for x in open(f'cap{e}.ass'):
    if not x.startswith('Dialogue'):continue
    p=x.rstrip('\n').split(',',9);t=re.sub(r'\{.*?\}','',p[9]).split('\\N');sz,mv=(116,350) if p[3]=='a' else (96,130);mv=int(p[7]) or mv
    w=max(ImageFont.truetype(f,int(sz*.66)).getlength(q) for q in t);h=sz*.72*len(t);q=re.search(r'pos\((\d+),(\d+)\)',p[9]);cy=int(q[2]) if q else 1920-mv-h/2;cx=int(q[1]) if q else 540;C.append((sec(p[1]),sec(p[2]),cx-w/2,cx+w/2,cy-h/2,cy+h/2,' '.join(t)))
n=0
for s,L in SIGN.items():
    for g in L:
        if g[0]=='L':nm,a,b=g[1:4];P=cv2.imread(f'ui{e}/{nm}.png',-1);h,w=P.shape[:2];cx,cy=40+w/2,(g[4] if len(g)>4 else 110)
        else:nm,a,b,cx,cy=g[:5];P=cv2.imread(f'ui{e}/{nm}.png',-1);h,w=P.shape[:2]
        al=P[...,3]>60;ys,xs=al.any(1).nonzero()[0],al.any(0).nonzero()[0];x0,x1,y0,y1=cx-w/2+xs[0],cx-w/2+xs[-1],cy-h/2+ys[0],cy-h/2+ys[-1]
        if x0<20 or x1>1060:print('sign near the edge',s,nm,round(x0),round(x1))
        a_,b_=m.ST[s]+max(a,0),m.ST[s]+min(b,m.DUR[s])
        for c in C:
            d=min(b_,c[1])-max(a_,c[0]);ox=min(x1,c[3])-max(x0,c[2]);oy=min(y1,c[5])-max(y0,c[4])
            if d>.12 and ox>10 and oy>12:n+=1;print(s,nm,f'{d:.2f}s overlap {ox:.0f}x{oy:.0f} sign y {y0:.0f}-{y1:.0f}',c[6])
# the bar at the top (HUD) against chips and panels
HX={}
for l in src.split('\n'):
    if l.startswith('SHOW=') or l.startswith('HX='):
        try:exec(l)
        except Exception as x_:print('HX?',x_)
if HX and os.path.exists(f'ui{e}/hb.png'):
    P=cv2.imread(f'ui{e}/hb.png',-1);H_,W_=P.shape[:2];al=P[...,3]>60;ys,xs=al.any(1).nonzero()[0],al.any(0).nonzero()[0]
    for s,L in SIGN.items():
        if s not in HX:continue
        hx,hy=HX[s];B=(hx-W_/2+xs[0],hy-H_/2+ys[0],hx-W_/2+xs[-1],hy-H_/2+ys[-1])
        for g in L:
            if g[0]=='L':nm=g[1];Q=cv2.imread(f'ui{e}/{nm}.png',-1);h,w=Q.shape[:2];cx,cy=40+w/2,(g[4] if len(g)>4 else 110)
            else:nm,cx,cy=g[0],g[3],g[4];Q=cv2.imread(f'ui{e}/{nm}.png',-1);h,w=Q.shape[:2]
            a2=Q[...,3]>60;y2,x2=a2.any(1).nonzero()[0],a2.any(0).nonzero()[0];R=(cx-w/2+x2[0],cy-h/2+y2[0],cx-w/2+x2[-1],cy-h/2+y2[-1])
            ox=min(R[2],B[2])-max(R[0],B[0]);oy=min(R[3],B[3])-max(R[1],B[1])
            if ox>10 and oy>4:n+=1;print('HUD',s,nm,f'overlap {ox:.0f}x{oy:.0f}')
print('ep',e,n,'overlaps')
