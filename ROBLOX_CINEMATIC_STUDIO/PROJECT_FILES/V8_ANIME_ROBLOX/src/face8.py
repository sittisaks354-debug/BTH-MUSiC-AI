"""V8 anime face: a vector rig redrawn every frame. One DNA dict -> always the same person."""
import skia,numpy as np,math
S=768
def C(h,a=1.):return skia.Color((h>>16)&255,(h>>8)&255,h&255,int(255*a))
def mixc(a,b,t):
    f=lambda k:int(((a>>k)&255)*(1-t)+((b>>k)&255)*t);return f(16)<<16|f(8)<<8|f(0)
def P(c=0,a=1.,st=0,sh=None,blur=0):
    p=skia.Paint(AntiAlias=True,Color=C(c,a))
    if st:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if sh:p.setShader(sh)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def lin(y0,y1,cs,ps=None):return skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[C(c) if isinstance(c,int) else C(*c) for c in cs],ps)
def path(pts,close=False):
    """smooth curve through points (Catmull-Rom)"""
    p=skia.Path();n=len(pts);p.moveTo(*pts[0]);g=(lambda i:pts[i%n]) if close else (lambda i:pts[max(0,min(n-1,i))])
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);p.cubicTo(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c)
    if close:p.close()
    return p
def taper(cv,pts,ws,paint):
    """variable-width ink line"""
    q=np.array(pts,float);m=24;t=np.linspace(0,len(q)-1,m);x=[np.interp(t,range(len(q)),q[:,k]) for k in(0,1)];x=[np.convolve(np.r_[[v[0]]*3,v,[v[-1]]*3],np.ones(7)/7,'valid') for v in x];w=np.interp(t,range(len(ws)),ws)
    dx,dy=np.gradient(x[0]),np.gradient(x[1]);l=np.hypot(dx,dy)+1e-6;nx,ny=-dy/l,dx/l;a=[(x[0][i]+nx[i]*w[i]/2,x[1][i]+ny[i]*w[i]/2) for i in range(m)];b=[(x[0][i]-nx[i]*w[i]/2,x[1][i]-ny[i]*w[i]/2) for i in range(m)][::-1]
    p=skia.Path();p.addPoly([skia.Point(*v) for v in a+b],True);cv.drawPath(p,paint)
NEUTRAL=dict(eye=1.,eyeR=None,squint=0.,brow=0.,browY=0.,browR=None,lx=0.,ly=0.,pupil=1.,open=0.,wide=0.,smile=.25,teeth=0.,tear=0.,blush=0.,sweat=0.,gloom=0.,glow=0.,smirk=0.)
# brow: -1 worried (inner end up) .. +1 angry (inner end down)
EXPR=dict(
 neutral={},
 happy=dict(smile=1.,eye=.92,squint=.35,browY=.35,open=.35,teeth=1,blush=.35),
 sad=dict(smile=-.7,brow=-.9,eye=.72,ly=.45,browY=.1),
 angry=dict(smile=-.75,brow=1.,eye=.82,squint=.35,open=.32,teeth=1,wide=.5,browY=-.35),
 fear=dict(smile=-.5,brow=-1.,eye=1.18,pupil=.55,open=.3,wide=.7,teeth=1,browY=.6,sweat=1,gloom=.45),
 shock=dict(eye=1.25,pupil=.5,browY=1.,open=.8,smile=0,wide=-.4),
 confused=dict(brow=-.35,browR=.5,browY=.35,smile=-.25,smirk=-.6,lx=.35,ly=-.3,eyeR=.8),
 suspicious=dict(eye=.55,brow=.5,browR=-.1,browY=-.1,lx=.75,smile=-.3,smirk=.3),
 crying=dict(brow=-1.,eye=.55,tear=1.,open=.42,smile=-.8,wide=.2,blush=.5,browY=.2),
 laughing=dict(eye=0.,smile=1.1,open=.75,teeth=1,wide=.3,browY=.55,blush=.4),
 determined=dict(brow=.72,eye=.88,smile=-.12,smirk=.35,browY=-.25,squint=.15),
 embarrassed=dict(blush=1.,brow=-.55,eye=.78,lx=-.7,ly=.3,smile=.2,open=.1,smirk=-.3,sweat=.4))
def expr(n,k=1.,**o):
    e=dict(NEUTRAL);
    for a,v in EXPR[n].items():
        b=NEUTRAL[a];e[a]=v if b is None else b+(v-b)*k
    e.update(o);return e
def mix(a,b,t):
    r={}
    for k in NEUTRAL:
        x,y=a.get(k,NEUTRAL[k]),b.get(k,NEUTRAL[k])
        if x is None and y is None:r[k]=None;continue
        m='eye' if k=='eyeR' else 'brow';x=a.get(m,NEUTRAL[m]) if x is None else x;y=b.get(m,NEUTRAL[m]) if y is None else y;r[k]=x+(y-x)*t
    return r
def eye(cv,q,d,e):
    """q=-1 viewer-left eye (character's right), +1 viewer-right. drawn with inner corner towards the nose"""
    op=e['eye'] if q<0 or e['eyeR'] is None else e['eyeR'];w,h=d.get('ew',150)*1.16,d.get('eh',190)*1.14;cx,cy=S/2+q*d.get('gap',178)*1.04,d.get('ey',418);tl=d.get('tilt',0)*18;ink=d.get('ink',0x1d1420);f=d.get('lash',0)
    cv.save();cv.translate(cx,cy);cv.scale(q,1)  # now +x = outer corner
    sq=e['squint'];o=max(0,min(1.3,op))
    top=-h*.5*(o*1.0 if o>1 else o**.8)-(h*.02);bot=h*.42*(1-.5*sq)*(1 if o>.2 else .75);mid=h*.16
    if o<=.13:   # closed: happy arc or resting lash
        up=e['smile']>.55;y=h*.12;s=-1 if up else 1;pts=[(-w*.52,y+s*-0+(18 if up else -4)),(-w*.2,y+s*20),(w*.2,y+s*22),(w*.56,y+(16 if up else -10)-tl)]
        taper(cv,pts,[4,15,17,6],P(ink))
        if f:[taper(cv,[(w*(.4+.12*i),y+(4 if up else 8)),(w*(.52+.14*i),y+(-8 if up else 24)+i*3)],[8,2],P(ink)) for i in range(2)]
        cv.restore();return
    ey=lambda v:mid+(top-mid)*v
    up=[(-w*.5,ey(.02)+tl*.6),(-w*.36,ey(.68)+tl*.3),(-w*.05,ey(1.0)),(w*.3,ey(.93)-tl*.35),(w*.53,ey(.42)-tl)];lo=[(w*.40,bot*.86-tl*.4),(w*.05,bot+2),(-w*.3,bot*.84),(-w*.46,mid*1.2+tl*.3)]
    sc=path(up+lo,True);cv.save();cv.clipPath(sc,skia.ClipOp.kIntersect,True);cv.drawPaint(P(0xfdfbfa));cv.drawRect(skia.Rect(-w,top-20,w,top+h*.2),P(0x9a8fae,.6,blur=9))
    ix=-w*.03+q*e['lx']*w*.17;iy=-h*.015+e['ly']*h*.12;r=e['pupil'];iw,ih=w*.36*(.72+.28*r),h*.43*(.76+.24*r);c1,c2=d['iris'];g=e['glow'];big=skia.Rect(ix-iw,iy-ih,ix+iw,iy+ih)
    cv.drawOval(big,P(mixc(c1,0x000008,.62)));cv.drawOval(big.makeInset(5,5),P(sh=lin(iy-ih,iy+ih,[mixc(c1,0x05020a,.55),c1,c2,mixc(c2,0xffffff,.45)],[0,.38,.74,1])))
    kind=d.get('pupil','round')
    if kind=='slit':cv.drawOval(skia.Rect(ix-iw*.17*r-3,iy-ih*.6,ix+iw*.17*r+3,iy+ih*.5),P(0x0a0410))
    elif kind=='ring':cv.drawOval(skia.Rect(ix-iw*.5*r,iy-ih*.46*r,ix+iw*.5*r,iy+ih*.46*r),P(mixc(c2,0xffffff,.2),1,7));cv.drawOval(skia.Rect(ix-iw*.26*r,iy-ih*.26*r,ix+iw*.26*r,iy+ih*.26*r),P(0x0a0410))
    else:cv.drawOval(skia.Rect(ix-iw*.42*r,iy-ih*.44*r,ix+iw*.42*r,iy+ih*.40*r),P(0x0b0610))
    cv.save();cv.translate(ix,iy);p=skia.Path();p.addArc(skia.Rect(-iw*.78,-ih*.78,iw*.78,ih*.78),25,130);cv.drawPath(p,P(mixc(c2,0xffffff,.55),.75,7));cv.restore()
    if g>0:cv.drawOval(big,P(d.get('glowc',c2),.55*g,blur=16));cv.drawOval(big.makeInset(iw*.35,ih*.35),P(0xffffff,.55*g,blur=12))
    # highlights keep to one side of the screen on both eyes, like a real key light
    hx=lambda v:v*-q
    cv.drawOval(skia.Rect.MakeXYWH(ix+hx(iw*.36)-iw*.25,iy-ih*.62,iw*.5,ih*.46),P(0xffffff));cv.drawOval(skia.Rect.MakeXYWH(ix+hx(-iw*.42)-iw*.12,iy+ih*.26,iw*.25,ih*.22),P(0xffffff,.92))
    if e['tear']>.05:cv.drawOval(skia.Rect(-w*.55,bot-h*.16*e['tear'],w*.55,bot+h*.2),P(0xcfeaff,.75));[cv.drawCircle(x,bot-h*.08,9,P(0xffffff,.9)) for x in(-w*.18,w*.2)]
    cv.restore()
    lw=d.get('lid',21);taper(cv,[(up[0][0]-6,up[0][1]+8)]+up[1:]+[(w*.62,up[-1][1]+(6 if not f else -10)-tl*.4)],[6,lw*.8,lw,lw*1.25,lw*(.9 if f else .7),3],P(ink))
    if f:
        for i in range(3):a=up[3+(i>0)];x0,y0=(w*.36,ey(.9)-tl*.4) if i==0 else (w*(.44+.07*(i-1)),ey(.72-.26*(i-1))-tl*.8);taper(cv,[(x0,y0),(x0+22+7*i,y0-22+9*i)],[13,2],P(ink))
    taper(cv,[(w*.40,bot*.9-tl*.4),(w*.05,bot+3),(-w*.26,bot*.9)],[8,5,1],P(ink,.75))
    if op<1.15 and h>120:taper(cv,[(-w*.3,ey(1.0)-lw*.95),(w*.05,ey(1.13)-lw*.95),(w*.42,ey(.95)-lw-tl*.6)],[1,5,2],P(d['skinD'],.85))
    if sq>.25:taper(cv,[(-w*.28,bot+20),(w*.05,bot+27),(w*.34,bot+18)],[1,5,1],P(d['skinD'],.7*sq))
    cv.restore()
def face(d,e,arr=False):
    """d: DNA, e: expression values -> RGBA float array, bottom row first (Blender order)"""
    e={**NEUTRAL,**e};sf=skia.Surface(S,S);cv=sf.getCanvas();cv.clear(0);sk=d['skin'];d={**d};d.setdefault('skinD',mixc(sk,0x8a2c28,.42));ink=d.get('ink',0x1d1420);m0=S/2;my=d.get('my',596)
    if e['gloom']>.02:cv.drawRect(skia.Rect(0,0,S,430),P(sh=skia.GradientShader.MakeLinear([skia.Point(0,120),skia.Point(0,430)],[C(0x2a1c50,.62*e['gloom']),C(0x2a1c50,0)])))
    bl=max(e['blush'],d.get('blush0',0))
    for q in(-1,1):
        x=m0+q*232
        if bl>.02:cv.drawOval(skia.Rect(x-76,505,x+76,575),P(0xff5a5a,.42*bl,blur=20))
        if e['blush']>.55:[taper(cv,[(x-34+i*26,552),(x-22+i*26,526)],[2,6,2],P(0xd8403c,.6)) for i in range(3)]
        for i,(a,b) in enumerate(((-38,8),(-6,20),(26,6),(8,-8))[:4 if d.get('freckle') else 0]):cv.drawCircle(x+a,530+b,6,P(mixc(sk,0x8a3a18,.6),.8))
    for x in d.get('marks',[]):
        k=x[0]
        if k=='scar':taper(cv,x[1],x[2],P(mixc(sk,0xc0504a,.55)));
        if k=='paint':cv.drawPath(path(x[1],True),P(x[2],.95))
        if k=='mole':cv.drawCircle(*x[1],7,P(0x3a1c18))
        if k=='plaster':
            cv.save();cv.translate(*x[1]);cv.rotate(x[2]);cv.drawRoundRect(skia.Rect(-50,-19,50,19),16,16,P(0xf0cf9e));cv.drawRect(skia.Rect(-17,-19,17,19),P(0xfbe9cc));[cv.drawCircle(a,b,3,P(0xc99b62)) for a in(-34,34) for b in(-7,7)];cv.restore()
    taper(cv,[(m0-4,506),(m0+10,522),(m0-6,528)],[1,7,3],P(d['skinD'],.9));cv.drawCircle(m0-9,498,5,P(0xffffff,.45,blur=2))
    for q in(-1,1):eye(cv,q,d,e)
    # brows: angry pulls the inner end down, worry lifts it
    bw=d.get('bw',21);bc=d.get('browc',0x241a22);by=d.get('ey',418)-d.get('eh',190)*.57-d.get('bgap',46)
    for q in(-1,1):
        b=e['brow'] if q<0 or e['browR'] is None else e['browR'];cv.save();cv.translate(m0+q*d.get('gap',178),by-e['browY']*34+max(0,b)*16+max(0,.75-e['eye'])*26);cv.scale(q,1);t=d.get('btilt',0)
        taper(cv,[(-74,b*38+10-max(0,-b)*4),(-18,b*10-10),(34,-b*10-14-t),(82,-b*20+8-t)],[bw*.45,bw*1.1,bw*.95,bw*.2],P(bc));cv.restore()
        if q<0 and b>.6 or q>0 and b>.6:taper(cv,[(m0+q*20,by+44),(m0+q*15,by+72)],[1,6,1],P(d['skinD'],.8*b))
    # mouth
    o=e['open'];sm=e['smile'];w=(82+40*max(-.6,min(1,e['wide']))+26*max(0,sm)*(.4+o))*d.get('mw',1);sk_=e['smirk']*16;co=-sm*24
    L=(m0-w,my+co+sk_);R_=(m0+w,my+co-sk_)
    if o<.07:
        dip=sm*17;taper(cv,[L,(m0-w*.45,my+dip*.75+sk_*.4),(m0+w*.45,my+dip*.75-sk_*.4),R_],[6,13,13,6],P(ink));
        if d.get('lip'):taper(cv,[(m0-w*.4,my+dip+17),(m0+w*.4,my+dip+17)],[1,7,1],P(d['lip'],.7))
    else:
        h=22+126*min(1.1,o);u=my-6-12*o-(6*sm);b=u+h*(1.0+.12*max(0,sm));k=max(0,sm)
        q=path([L,(m0-w*.5,u+4*k),(m0,u+9*k-5*max(0,-sm)),(m0+w*.5,u+4*k),R_,(m0+w*(.66-.1*o),b-h*.26),(m0,b),(m0-w*(.66-.1*o),b-h*.26)],True)
        cv.save();cv.clipPath(q,skia.ClipOp.kIntersect,True);cv.drawPaint(P(0x5a1220));cv.drawRect(skia.Rect(0,u-40,S,u+h*.25),P(0x2c0610,.8,blur=10));cv.drawOval(skia.Rect(m0-w*.52,b-h*.36,m0+w*.52,b+h*.4),P(0xe8606c));cv.drawOval(skia.Rect(m0-w*.3,b-h*.32,m0+w*.2,b-h*.12),P(0xff9aa0,.6,blur=5))
        th=min(24,h*.32)*(1 if e['teeth']>.3 or o>.3 else .0)
        if th>2:
            tp=skia.Path();tp.addPoly([skia.Point(m0-w,u-30),skia.Point(m0+w,u-30),skia.Point(m0+w,u+th),skia.Point(m0,u+th+7),skia.Point(m0-w,u+th)],True);cv.drawPath(tp,P(0xfffdf8))
        if d.get('fang'):
            for q2 in((-1,1) if d['fang']>1 else (1,)):f=skia.Path();x=m0+q2*w*.48;f.addPoly([skia.Point(x-11,u+th-8),skia.Point(x+11,u+th-8),skia.Point(x,u+th+18)],True);cv.drawPath(f,P(0xfffdf8))
        if e['teeth']>.6 and sm<0:cv.drawRect(skia.Rect(m0-w,b-h*.24,m0+w,b+5),P(0xf5efe8))
        cv.restore();cv.drawPath(q,P(ink,1,9))
    if d.get('beard'):
        c=d['beard'];cv.drawPath(path([(150,560),(210,640),(300,my+26),(m0,my+40),(468,my+26),(558,640),(618,560),(640,768),(128,768)],True),P(c));taper(cv,[(m0-120,my-14),(m0-60,my-46),(m0,my-34),(m0+60,my-46),(m0+120,my-14)],[8,34,26,34,8],P(c))
    for q in(-1,1):
        if e['tear']>.35:
            x=m0+q*(d.get('gap',178)+18);y=d.get('ey',418)+72;l=150*(e['tear']-.35)/.65;taper(cv,[(x,y),(x+q*7,y+l*.5),(x+q*4,y+l)],[13,16,21],P(0xbfe4ff,.9));cv.drawCircle(x+q*4,y+l,13,P(0xd8f0ff,.95));cv.drawCircle(x+q*4-4,y+l-4,4,P(0xffffff))
    if e['sweat']>.1:
        x,y=m0+268,300;p=skia.Path();p.moveTo(x,y-40);p.cubicTo(x+30,y+5,x+22,y+30,x,y+30);p.cubicTo(x-22,y+30,x-30,y+5,x,y-40);cv.drawPath(p,P(0xc8ecff,.95*min(1,e['sweat'])));cv.drawPath(p,P(0x6aa8d0,.8,4))
    im=sf.makeImageSnapshot()
    a=im.toarray(colorType=skia.kRGBA_8888_ColorType);return a if arr else a[::-1]
if __name__=='__main__':
    import sys,cv2;from dna8 import DNA
    rows=[]
    for c in sys.argv[2:]:
        d=DNA[c]['face'];row=[]
        for n in EXPR:
            a=face(d,expr(n),True).astype('f4')/255;bg=np.array([(d['skin']>>k)&255 for k in(16,8,0)],'f4')/255;im=a[...,:3]*a[...,3:]+bg*(1-a[...,3:]);row.append(cv2.resize((im[:,:,::-1]*255).astype('u1'),(230,230),interpolation=3))
        rows.append(np.hstack(row))
    cv2.imwrite(sys.argv[1],np.vstack(rows))
