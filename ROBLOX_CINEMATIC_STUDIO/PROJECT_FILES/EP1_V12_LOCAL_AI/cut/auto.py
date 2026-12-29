"""auto.py : finds eyes, lashes, mouth and face plane from a rough hint (centre x, centre y, face width in key pixels)
usage: python3 auto.py sheet.jpg ID x y w [ID x y w ...]   -> prints annotation lines and draws a check sheet"""
import sys,cv2,numpy as np
S=1.875
def poly(x,y):return np.stack([np.ones_like(x),x,y,x*y,x*x,y*y],-1)
def find(img,cx,cy,w,F=320,dbg=None):
    z=F/(w*S);x0,y0=cx-.8*w,cy-.85*w;n=int(1.6*F);m=int(1.7*F);M=np.float32([[z,0,-x0*S*z],[0,z,-y0*S*z]]);I=cv2.warpAffine(img,M,(n,m),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);I=cv2.GaussianBlur(I,(0,0),1.)
    L=cv2.cvtColor(np.float32(I)/255,cv2.COLOR_BGR2Lab);C=np.array([.8*F,.85*F]);yy,xx=np.mgrid[0:m,0:n].astype(np.float32);u=(xx-C[0])/F;v=(yy-C[1])/F
    reg=(np.abs(u)<.40)&(v>-.16)&(v<.40);W=reg.copy();A=poly(u,v)
    for it in range(12):
        P=A[W];K,_,_,_=np.linalg.lstsq(P,L[W],rcond=None);fit=A@K;D=np.sqrt((((L-fit)*np.float32([.8,1.1,1.1]))**2).sum(2));t=max(np.median(D[W])*2.6,4.);W=reg&(D<t)
        if W.sum()<200:break
    s=max(np.median(D[W]),1.2);N=(D>max(min(6*s,9.),4.5));dark=(L[...,0]<fit[...,0]*.62)
    out={}
    E=[]
    for sg in(-1,1):
        win=(np.abs(u-sg*.235)<.17)&(v>-.34)&(v<.20);col=(np.abs(u-sg*.235)<.07);r=(N&col).sum(1)/col[0].sum();rows=np.where((np.abs((yy[:,0]-C[1])/F+.02)<.20))[0]
        # the eye is the tall block nearest to the expected row
        b=(r>.45).astype(int);d=np.diff(np.r_[0,b,0]);st,en=np.where(d==1)[0],np.where(d==-1)[0];c=[(a,q) for a,q in zip(st,en) if q-a>.035*F and (q-C[1])/F>-.22 and (q-C[1])/F<.22]
        if not c:return None
        a,q=max(c,key=lambda t:min(t[1],C[1]+.2*F)-max(t[0],C[1]-.25*F));q0=q
        # below: skin starts. above: a solid dark bar is the lash
        dr=(dark&col).sum(1)/col[0].sum();lo=a
        rr=range(a,q);bar=[i for i in rr if dr[i]>.70]
        # lowest solid dark run that is followed by something bright (white or iris)
        runs=[];p=None
        for i in range(a,q+1):
            if i<q and dr[i]>.70:
                if p is None:p=i
            elif p is not None:runs.append((p,i));p=None
        runs=[g for g in runs if g[1]-g[0]>=2 and q-g[1]>.03*F]
        if runs:lt,lb=runs[-1]
        else:lt,lb=a,a
        # columns of the eye below the lash
        body=N[lb:q];cw=np.where(np.abs(u[0]-sg*.235)<.20)[0];cr=body[:,cw].mean(0);cc=cw[cr>.45]
        if len(cc)<4:return None
        d=np.diff(cc);k=np.where(d>3)[0];gs=np.split(cc,k+1);g=max(gs,key=len);E.append(dict(x0=g[0],x1=g[-1]+1,lt=lt,y0=lb,y1=q,lb_ok=int(bool(runs))))
    h=[e['y1']-e['y0'] for e in E]
    if abs(h[0]-h[1])>.12*max(h):        # one side was cut by a strand of hair or a highlight: the taller, cleaner side decides
        i=int(np.argmax([e['lb_ok']*100+hh for e,hh in zip(E,h)]));o=E[i];q=E[1-i]
        if abs(q['y1']-o['y1'])<.14*F:q['y0']=o['y0'] if abs(q['y0']-o['y0'])<.12*F else q['y1']-h[i]
    for e in E:e['lt']=max(e['lt'],e['y0']-.27*(e['y1']-e['y0']));e['lt']=min(e['lt'],e['y0']-.17*(e['y1']-e['y0']))
    out['eyes']=E
    ex=(E[0]['x0']+E[0]['x1']+E[1]['x0']+E[1]['x1'])/4;ey=max(E[0]['y1'],E[1]['y1']);dist=(E[1]['x0']+E[1]['x1']-E[0]['x0']-E[0]['x1'])/2
    # mouth: thin dark line under the eyes
    dk=(fit[...,0]-L[...,0]);mw=(np.abs(xx-ex)<.42*dist)&(yy>ey+.10*dist)&(yy<ey+.64*dist);lim=max(9.,.35*np.percentile(dk[mw],99.7));B=(mw&(dk>lim)).astype(np.uint8);n_,lab,st,ce=cv2.connectedComponentsWithStats(B,connectivity=8);best=None
    for i in range(1,n_):
        X,Y,WW,HH,AA=st[i]
        if WW<.08*dist or AA<12 or WW<HH or WW>.70*dist or Y+HH>=ey+.63*dist:continue
        sc=WW*(1-min(abs(ce[i][0]-ex)/dist*2.2,.95))
        if best is None or sc>best[0]:best=(sc,i)
    if best is None:out['mouth']=None
    else:
        X,Y,WW,HH,AA=st[best[1]];q=lab==best[1];cen=lambda a,b:float((yy[:,a:b][q[:,a:b]]).mean()) if q[:,a:b].any() else Y+HH/2
        e=max(2,int(WW*.10));p=[(X,cen(X,X+e)),(X+WW/2,cen(int(X+WW/2)-e,int(X+WW/2)+e)),(X+WW,cen(X+WW-e,X+WW))];th=np.median([q[:,c].sum() for c in range(X+e,X+WW-e)] or [3]);out['mouth']=p;out['ml']=th/z/S
    k=lambda x,y:(x/z/S+x0,y/z/S+y0)
    ee=[[*k(e['x0'],e['y0']),*k(e['x1'],e['y1'])] for e in E];lash=float(np.mean([(e['y0']-e['lt'])/z/S for e in E]))
    cL,cR=[np.float32([(e[0]+e[2])/2,(e[1]+e[3])/2]) for e in ee];mo=np.float32([k(*p) for p in out['mouth']]) if out['mouth'] else None;mc=mo.mean(0) if mo is not None else (cL+cR)/2+np.float32([-(cR-cL)[1],(cR-cL)[0]])*.62
    A3=cv2.getAffineTransform(np.float32([[.235,.52],[.705,.52],[.47,.815]]),np.float32([cL,cR,mc]));Q=(A3@np.float32([[0,1,1,0],[0,0,1,1],[1,1,1,1]])).T
    return dict(quad=[[round(float(a)),round(float(b))] for a,b in Q],eyes=[[round(float(t)) for t in e] for e in ee],lash=round(max(lash,2.),1),mouth=[[round(float(a),1),round(float(b),1)] for a,b in mo] if mo is not None else None,ml=round(float(np.clip(out.get('ml',2.),1.4,5.)),1))
def vote(img,x,y,w):
    """the hint is only a guess: try it with small changes and keep what most tries agree on"""
    R=[]
    for dx in(-.05,0,.05):
        for dy in(-.05,0,.05):
            for k in(.94,1.,1.07):
                try:r=find(img,x+dx*w,y+dy*w,w*k)
                except Exception:r=None
                if r:R.append(r)
    if not R:return None
    m=[r for r in R if r['mouth']] or R;v=np.float32([np.ravel(r['eyes']) for r in m]);c=np.median(v,0);ok=np.abs(v-c).max(1)<max(.05*w,2.5);m=[r for r,o in zip(m,ok) if o] or m;med=lambda k:np.median(np.float32([r[k] for r in m]),0)
    o=dict(quad=[[int(round(float(t))) for t in p] for p in med('quad')],eyes=[[int(round(float(t))) for t in p] for p in med('eyes')],lash=round(float(med('lash')),1));o['mouth']=[[round(float(t),1) for t in p] for p in med('mouth')] if m[0]['mouth'] else None;o['ml']=round(float(med('ml')),1);o['_n']=(len(m),len(R));return o
def draw(img,a,box):
    x,y,w=box;p=img.copy();f=lambda q:tuple(int(round(t*S)) for t in q)
    cv2.polylines(p,[np.int32(np.float32(a['quad'])*S)],True,(255,120,0),1,cv2.LINE_AA)
    for e in a['eyes']:cv2.rectangle(p,f(e[:2]),f(e[2:]),(0,255,0),1);cv2.rectangle(p,f((e[0],e[1]-a['lash'])),f((e[2],e[1])),(0,255,255),1)
    if a['mouth']:cv2.polylines(p,[np.int32(np.float32(a['mouth'])*S)],False,(255,0,255),2,cv2.LINE_AA)
    X0,Y0,X1,Y1=[int(t*S) for t in(x-.75*w,y-.75*w,x+.75*w,y+.75*w)];X0,Y0=max(X0,0),max(Y0,0);return p[Y0:Y1,X0:X1],img[Y0:Y1,X0:X1]
if __name__=='__main__':
    a=sys.argv[2:];o=[]
    for i in range(0,len(a),4):
        n,x,y,w=a[i],*map(float,a[i+1:i+4]);im=cv2.imread(f'ku/{n.split(":")[0]}.png');r=vote(im,x,y,w)
        if r is None:print(f"# {n}: nothing found");continue
        print(f"'{n.split(':')[-1]}':dict("+','.join(f'{k}={v}' for k,v in r.items() if k!='_n')+'),  # agree',r['_n']);p,q=draw(im,r,(x,y,w));f=lambda t:cv2.copyMakeBorder(cv2.resize(t,(360,360)),0,0,0,0,cv2.BORDER_CONSTANT);t=np.vstack([f(q),f(p)]);cv2.putText(t,n,(8,24),0,.8,(0,0,0),4);cv2.putText(t,n,(8,24),0,.8,(255,255,255),2);o.append(t)
    while len(o)%6:o.append(o[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)]),[1,88])
