"""cast14.py : the people of EP.1. all from the same blocks, so hands, feet and faces always belong to one world"""
from rig14 import *
def hair_nathi(s,m,seed=5,crown=1):
    r=random.Random(seed);H='head'
    s.add(rb((1.10,1.02,.42),(0,.035,2.985),.17,(5,5,3)),m,H);s.add(rb((1.09,.62,.66),(0,.235,2.74),.14,(5,4,4)),m,H)
    def lock(p,w,t,o,n=10,tip=.06):
        u=np.linspace(0,1,n);k=np.where(u<.42,.72+.28*np.sin(u/.42*math.pi/2),np.maximum(tip,(1-((u-.42)/.58)**1.9)));s.add(loft(curve(p,n),w*k,t*k,o,10,.85),m,H)
    T=[(-.50,.40,.02,.080),(-.40,.30,.07,.098),(-.27,.35,.06,.105),(-.15,.27,.03,.090),(-.04,.36,-.03,.100),(.09,.28,.03,.095),(.20,.34,-.05,.105),(.32,.27,-.06,.095),(.43,.35,-.05,.098),(.52,.42,-.02,.078)]
    for i,(x,L,sw,w) in enumerate(T):      # fringe: thick clay locks, uneven, tips end above the eyes
        o=-.018*(i%2);lock([(x*.45,-.02,3.17),(x*.90,-.36,3.16),(x*1.02,-.545+o,3.02),(x+sw*.5,-.555+o,3.02-L*.55),(x+sw*1.5,-.500+o,3.02-L)],w,.066,(0,-1,.2),12,.05)
    for x,L,sw in((-.33,.22,-.05),(-.10,.20,.05),(.14,.21,-.04),(.38,.20,.04)):lock([(x*.5,-.1,3.19),(x*.9,-.40,3.17),(x,-.585,3.03),(x+sw*.5,-.600,2.93),(x+sw,-.575,3.03-L-.04)],.070,.045,(0,-1,.2))
    for q in(-1,1):
        for i,y in enumerate(np.linspace(-.44,.42,8)):
            y+=[.02,-.03,.03,0,-.02,.03,-.03,0][i];L=([.46,.66,.40,.70,.52,.62,.44,.68] if q<0 else [.58,.42,.68,.50,.72,.46,.64,.54])[i];w=[.075,.09,.08,.095,.08,.10,.085,.09][i];lock([(q*.2,y*.5,3.17),(q*.47,y*.9,3.10),(q*.575,y,2.92),(q*.585,y+.01,2.92-L*.6),(q*.535,y+.03,2.92-L)],w*1.08,.074+.022*(i%2),(q,0,.2))
    for i,x in enumerate(np.linspace(-.5,.5,9)):
        lock([(x*.5,.1,3.17),(x*.9,.45,3.08),(x,.56,2.85),(x*.98,.565,2.55),(x*.9,.50,2.30+.05*(i%2))],.082,.055,(0,1,.2))
    for ring,(m0,L0,h0,a0) in enumerate(() if not crown else ((11,.47,.045,8),(9,.36,.105,24),(6,.24,.15,5))):      # crown: three layers of short clay spikes that lie on the head, tips flick up
        for i in range(m0):
            a=rad(a0+i*360/m0+r.uniform(-9,9));L=L0*r.uniform(.88,1.14);dx,dy=math.cos(a),math.sin(a)*.95;h=h0*r.uniform(.8,1.25);tw=r.uniform(-.10,.10);lock([(dx*.03,dy*.03,3.14+h*.5),(dx*L*.40,dy*L*.40,3.175+h),(dx*L*.80-dy*tw*.5,dy*L*.80+dx*tw*.5,3.165+h*.92),(dx*L*1.16-dy*tw,dy*L*1.16+dx*tw,3.17+h*1.15)],.098-.010*ring,.060,(0,0,1),tip=.04)
def base(name,o):
    """o: skin, top(material), pants, shoe, sleeve..."""
    s=Ch(name);sk=mat('skin%x'%o['skin'],o['skin'],.5,coat=.06,spec=.35);H='head';b=o.get('fat',1.)
    s.sk=sk;s.add(rb((1.0,.90,.97),(0,0,2.60),.115,(7,6,7),bulge=.012),sk,H)
    for q in(-1,1):s.add(rb((.10,.17,.22),(q*.525,.03,2.52),.05,(2,3,3)),sk,H)
    s.build_face(sk,**o.get('face',{}));s.add(rb((.44,.40,.30),(0,.03,2.10),.10,(3,3,3)),sk,'chest')
    top,pn=o['top'],o['pants'];s.add(rb((1.02*b,.62*b,1.13),(0,0,1.545),.11,(6,5,14),taper=(.93,.90)),top,TOR)
    s.add(rb((1.0*b,.60*b,.34),(0,0,1.03),.10,(5,4,4)),pn,'hips')
    for sd,q in(('R',-1),('L',1)):
        x=q*.245;s.add(rb((.475,.53,.94),(x,0,.60),.09,(4,4,16),taper=(1.02,1.03)),pn,bend('hp'+sd,'kn'+sd,.62,.13));sh=o['shoe'];so=mat('sole%x'%o.get('sole',0xa9adb6),o.get('sole',0xa9adb6),.6)
        s.add(rb((.455,.67,.20),(x,-.06,.175),.075,(4,6,3),taper=(.93,.93)),sh,'an'+sd);s.add(rb((.485,.71,.10),(x,-.06,.05),.028,(4,6,1)),so,'an'+sd);s.add(rb((.46,.27,.10),(x,-.27,.135),.045,(4,3,2)),so,'an'+sd);s.add(rb((.40,.40,.22),(x,.05,.27),.07,(3,3,2)),sh,'an'+sd)
        ax=q*.60;A=bend('sh'+sd,'el'+sd,1.50,.12);sl=o.get('sleeve',top);s.add(rb((.40,.44,.80 if not o.get('short') else .42),(ax,0,1.62 if not o.get('short') else 1.81),.10,(4,4,16),taper=(1.0,1.0)),sl,A)
        if o.get('short'):s.add(rb((.32,.35,.66),(ax,0,1.43),.09,(3,3,14)),sk,A)
        s.add(rb((.355,.40,.36),(ax,-.005,.985),.095,(4,4,4),taper=(.94,.94)),sk,'wr'+sd);s.add(rb((.13,.15,.19),(ax-q*.135,-.165,1.015),.055,(2,2,2),rot=(14,q*-10,0)),sk,'wr'+sd)
    return s
def cuff(s,m,bone,c,size,r=.03,rot=(0,0,0)):s.add(rb(size,c,r,(4,4,1),rot=rot),m,bone)
def nathi(helmet=False):
    jk=mat('jk',0xb8601c,.8,weave=.9,wscale=34,blotch=.3,c2=0x8c3c08,bump=.5);hd=mat('jkh',0x9c4a14,.8,weave=.9,wscale=34,blotch=.3,c2=0x7a3207,bump=.5);pn=mat('pn',0x1a2a50,.82,weave=.9,wscale=38,blotch=.3,c2=0x101c3a,bump=.5);wh=mat('refl',0xf4f5f4,.45);br=mat('brl',0x5a2c18,.42,blotch=.4,coat=.2,bump=.3);bk=mat('bkl',0x1c1a20,.38,coat=.25,bump=.25);bl=mat('strap',0x1d3f7c,.75,weave=1.,wscale=30,bump=.4);sv=mat('sv',0xb9bcc4,.32,metal=1);st=mat('st',0xf0d9a8,.75);pk=mat('pk',0x12151f,.8,weave=.8,wscale=34);ye=mat('ye',0xf6dc3a,.5,emit=.12);pa=mat('patch',0xc9b88e,.85,weave=1.,wscale=30,bump=.5);wt=mat('cord',0xf7f6f2,.6);zp=mat('zip',0x4a2a1a,.6);sho=mat('shoe',0xe4e3de,.5,coat=.15)
    s=base('nathi',dict(skin=0xe89c6c,top=jk,pants=pn,shoe=sho,face={}));F=-.318;hm=mat('hair',0x09080b,.36,coat=.22,spec=.5)
    k0=len(s.P);hair_nathi(s,hm,crown=not helmet)
    if helmet:
        for q in s.P[k0:]:V=q[0];z=sm((V[:,2]-2.72)/.20);V[:,0]*=1-.17*z;V[:,1]*=1-.17*z      # hair lies flat under the shell
    # hood collar: a thick soft ring that opens at the front
    u=np.linspace(-90+13,270-13,44);k=np.sin(np.clip((u+77)/334,0,1)*math.pi)**.35;P=[(.455*np.sign(math.cos(rad(t)))*abs(math.cos(rad(t)))**.72,.015+.395*np.sign(math.sin(rad(t)))*abs(math.sin(rad(t)))**.72,2.055+.10*math.sin(rad(t))-.05*(1-kk)) for t,kk in zip(u,k)];s.add(loft(P,.085+.035*k,.10+.055*k,(0,0,1),18,1.),hd,'chest');s.add(rb((.80,.30,.42),(0,.36,1.94),.13,(4,3,3),rot=(-10,0,0)),hd,'chest')
    s.add(rb((.05,.02,.96),(0,F-.0,1.50),.008,(1,1,12)),zp,TOR);s.add(rb((.055,.03,.12),(0,F-.012,1.86),.012,(1,1,2)),sv,'chest');[stitch(s,(q*.055,F-.004,1.05),(q*.055,F+.012,1.95),15,st,TOR) for q in(-1,1)]
    s.add(rb((1.045,.645,.10),(0,0,1.02),.035,(5,4,1)),jk,TOR);stitch(s,(-.44,F-.012,1.085),(.44,F-.012,1.085),16,st,TOR)
    for q in(-1,1):
        s.add(rb((.135,.03,.84),(q*.285,F-.008,1.55),.012,(2,1,12)),bl,TOR);s.add(rb((.175,.045,.085),(q*.285,F-.02,1.52),.014,(2,1,1)),sv,TOR);s.add(rb((.12,.014,.05),(q*.285,F-.044,1.52),.004,(1,1,1)),bk,TOR)
        s.add(loft(curve([(q*.115,-.40,2.0),(q*.135,-.43,1.90),(q*.125,-.40,1.78),(q*.14,-.375,1.67)],9),np.full(9,.019),np.full(9,.019),(0,-1,0),8),wt,'chest');s.add(rb((.05,.05,.06),(q*.14,-.375,1.65),.018,(1,1,1)),wt,'chest')
    s.add(rb((.115,.03,.115),(-.255,F-.045,1.74),.012,(1,1,1),rot=(0,45,0)),ye,'chest')
    for sd,q in(('R',-1),('L',1)):
        x=q*.60;A=bend('sh'+sd,'el'+sd,1.50,.12);cuff(s,wh,'sh'+sd,(x,0,1.68),(.415,.455,.055),.015);cuff(s,br,'el'+sd,(x,0,1.335),(.435,.475,.115),.045);cuff(s,bk,'el'+sd,(x,0,1.225),(.455,.495,.125),.055);stitch(s,(x-.15,-.226,1.90),(x+.15,-.226,1.90),6,st,'sh'+sd);stitch(s,(x+q*.205,-.15,1.90),(x+q*.205,.15,1.90),6,st,'sh'+sd)
        lx=q*.245;s.add(rb((.515,.57,.13),(lx,0,.235),.05,(4,4,2)),pn,'kn'+sd);s.add(rb((.33,.04,.26),(lx,-.27,.53),.018,(3,1,3)),pk,'kn'+sd);[stitch(s,(lx-.14,-.293,z),(lx+.14,-.293,z),6,st,'kn'+sd,.010) for z in(.635,.425)];s.add(rb((.07,.34,.30),(lx+q*.245,0,.70),.03,(1,3,3)),pn,'hp'+sd);stitch(s,(lx+q*.284,-.13,.80),(lx+q*.284,.13,.80),5,st,'hp'+sd,.010)
        for j in range(3):s.add(rb((.24,.05,.028),(lx,-.115-j*.075,.262-.012*j*j),.01,(1,1,1),rot=(12+6*j,0,0)),wt,'an'+sd)
    s.add(rb((.17,.016,.17),(.60,-.226,1.735),.006,(2,1,2),rot=(0,6,0)),pa,'shL');[stitch(s,a,b,5,st,'shL',.008) for a,b in(((.53,-.236,1.81),(.67,-.236,1.80)),((.53,-.236,1.665),(.67,-.236,1.655)))]
    if helmet:
        hw=mat('helm',0xf3f1ec,.16,coat=.8);ho=mat('helmo',0xe06a1c,.2,coat=.8);hk=mat('helmk',0x101014,.3,coat=.4);H='head'
        V,F=rb((1.36,1.36,1.62),(0,.02,0),.40,(1,8,6),k=8);ex=np.unique(np.round(V[:,0],5));V2=V.copy();V=np.float64(V);x=V[:,0]
        for q in(-1,1):e=ex[np.argmin(abs(ex-q*.28))];V[abs(x-e)<1e-4,0]=q*.14          # two clean edges for the stripe
        V[:,2]=np.maximum(V[:,2]+2.76,2.93);mx=np.abs(V[F][:,:,0]).max(1)<=.1401;s.add((V,F[~mx]),hw,H);s.add((V.copy(),F[mx]),ho,H)
        a=np.linspace(0,2*math.pi,49);c=lambda v:np.sign(v)*abs(v)**.62;s.add(loft([(.675*c(math.cos(q)),.02+.675*c(math.sin(q)),2.93) for q in a],np.full(49,.055),np.full(49,.045),(0,0,1),10),hk,H);[s.add(rb((.10,.66,.86),(q*.625,.26,2.70),.05,(1,4,4)),hw,H) for q in(-1,1)];[s.add(rb((.05,.09,.84),(q*.60,-.06,2.42),.02,(1,1,4)),hk,H) for q in(-1,1)];s.add(rb((1.22,.20,.80),(0,.58,2.72),.09,(5,2,4)),hw,H);[s.add(rb((.05,.20,.20),(q*.69,.0,3.06),.02,(1,1,1)),hk,H) for q in(-1,1)]
    return s.done()

# ------------------------------------------------------------------ supporting cast
def locks(s,m,front=.34,side=.42,back=.75,part=0,n=9,w=.09,seed=2,top=1,zt=3.13):
    """short, tidy hair for the others: same clay locks as the hero, other cut"""
    r=random.Random(seed);H='head';s.add(rb((1.09,1.0,.40),(0,.035,2.985),.17,(5,5,3)),m,H);s.add(rb((1.07,.62,.62),(0,.225,2.76),.14,(5,4,4)),m,H)
    def lock(p,w,t,o,n=10,tip=.10):u=np.linspace(0,1,n);k=np.where(u<.45,.75+.25*np.sin(u/.45*math.pi/2),np.maximum(tip,(1-((u-.45)/.55)**2.2)));s.add(loft(curve(p,n),w*k,t*k,o,10,.85),m,H)
    for i,x in enumerate(np.linspace(-.48,.48,n)):
        L=front*(1+.25*math.sin(i*2.3+seed));q=part-x;lock([(part*.8+x*.25,.0,zt+.05),(x*.85+part*.15,-.34,zt+.03),(x*1.02,-.545,3.0),(x-q*.05,-.550,3.0-L*.6),(x-q*.13,-.50,3.0-L)],w,.06,(0,-1,.2))
    for q in(-1,1):
        for i,y in enumerate(np.linspace(-.42,.42,7)):L=side*(1+.18*math.sin(i*1.9+q+seed));lock([(q*.2,y*.5,zt+.04),(q*.47,y*.9,3.09),(q*.565,y,2.92),(q*.572,y+.01,2.92-L*.6),(q*.535,y+.02,2.92-L)],.098,.075+.02*(i%2),(q,0,.2))
    for i,x in enumerate(np.linspace(-.48,.48,8)):lock([(x*.5,.1,zt+.04),(x*.9,.45,3.08),(x,.56,2.85),(x*.98,.56,2.55),(x*.9,.50,2.9-back+.05*(i%2))],.09,.05,(0,1,.2))
    if top:
        for i in range(8):a=rad(i*45+20);dx,dy=math.cos(a),math.sin(a);lock([(dx*.05,dy*.05,zt+.03),(dx*.2,dy*.2,zt+.10),(dx*.36,dy*.36,zt+.08),(dx*.50,dy*.48,zt-.01)],.12,.05,(0,0,1))
def buttons(s,c,n=4,z0=1.15,z1=1.85,y=-.325):[s.add(rb((.055,.03,.055),(0,y,z),.02,(1,1,1)),c,TOR) for z in np.linspace(z0,z1,n)]
def collar(s,m,z=2.05):
    for q in(-1,1):s.add(rb((.30,.09,.15),(q*.17,-.30,z-.05),.03,(2,1,2),rot=(-14,q*8,q*-16)),m,'chest')
    s.add(rb((.70,.62,.14),(0,.02,z+.02),.05,(3,3,1)),m,'chest')
def cloth(n,c,**k):k={**dict(rough=.82,weave=.8,wscale=34,blotch=.14,bump=.4),**k};return mat(n,c,**k)
def customer():
    t=cloth('cu_t',0xe9ece2);g=cloth('cu_g',0x4f9a68);s=base('cust',dict(skin=0xdf9a66,top=t,pants=cloth('cu_p',0x4c5a44),shoe=mat('cu_s',0x4a3428,.5),face=dict(iris=0x4a2a18,brow=(.29,.085)),fat=1.06));locks(s,mat('cu_h',0x1a1210,.38,coat=.2),front=.20,side=.26,back=.55,part=.25,seed=4);collar(s,g);s.add(rb((.20,.03,1.0),(0,-.325,1.55),.01,(2,1,10)),g,TOR);buttons(s,mat('btn',0xf6f6f2,.4),4,y=-.345)
    for sd,q in(('R',-1),('L',1)):cuff(s,g,'el'+sd,(q*.60,0,1.255),(.42,.46,.13),.04)
    return s.done()
def grandpa():
    b=cloth('gp_b',0x7fb2dc);s=base('grandpa',dict(skin=0xeaa67c,top=b,pants=cloth('gp_p',0x5b4230),shoe=mat('gp_s',0x5a3520,.45),face=dict(hairc=0xe6e4e0,iris=0x5a3a22,brow=(.27,.085)),fat=1.05));h=mat('gp_h',0xe4e3e2,.45,coat=.15);locks(s,h,front=.17,side=.36,back=.62,part=-.3,seed=7);collar(s,b);buttons(s,mat('btn',0xf6f6f2,.4),5)
    ck=mat('cheek',0xe07a62,.6);[s.add(rb((.15,.012,.06),(q*.33,-.452,2.33),.005,(1,1,1)),ck,'head') for q in(-1,1)];[s.add(rb((.12,.05,.045),(q*.085,-.47,2.325),.02,(2,1,1),rot=(0,q*12,0)),h,'head') for q in(-1,1)]
    for sd,q in(('R',-1),('L',1)):cuff(s,b,'el'+sd,(q*.60,0,1.235),(.425,.465,.10),.035)
    return s.done()
def girl():
    y=cloth('gi_y',0xf0bd2e,bump=.6,wscale=20);s=base('girl',dict(skin=0xf0b288,top=y,pants=cloth('gi_p',0x33477c),shoe=mat('gi_s',0x7a3a2a,.45),face=dict(iris=0x5a3018,brow=(.22,.055),lash=.05)));h=mat('gi_h',0x24140f,.36,coat=.25);locks(s,h,front=.26,side=.52,back=.62,part=.1,seed=11);s.add(rb((.40,.38,.36),(0,.08,3.40),.14,(3,3,3)),h,'head');s.add(rb((.30,.29,.09),(0,.08,3.21),.03,(2,2,1)),mat('gi_r',0xe8505a,.5),'head');s.add(rb((.86,.52,.16),(0,0,2.06),.07,(4,3,1)),y,'chest');ck=mat('cheek',0xe07a62,.6);[s.add(rb((.13,.012,.06),(q*.34,-.452,2.33),.005,(1,1,1)),ck,'head') for q in(-1,1)]
    for sd,q in(('R',-1),('L',1)):cuff(s,y,'el'+sd,(q*.60,0,1.235),(.425,.465,.12),.05)
    return s.done(.80)
def auntie():
    p=cloth('au_p',0xe58aa0);a=cloth('au_a',0x8fd0b4);h=mat('au_h',0x8e8a90,.45,coat=.15);s=base('aunt',dict(skin=0xeba880,top=p,pants=cloth('au_q',0x3f4f86),shoe=mat('au_s',0x3a7fa8,.5),face=dict(hairc=0x6c6668,iris=0x5a3a22,brow=(.24,.06)),fat=1.08));locks(s,h,front=.19,side=.40,back=.60,part=.35,seed=13);s.add(rb((.42,.40,.36),(0,.14,3.38),.15,(3,3,3)),h,'head');collar(s,p)
    s.add(rb((.74,.05,.62),(0,-.335,1.62),.02,(4,1,8)),a,TOR);s.add(rb((1.02,.06,.62),(0,-.335,1.06),.03,(4,1,4)),a,'hips');s.add(rb((1.13,.70,.09),(0,0,1.32),.02,(5,4,1)),a,TOR);[s.add(rb((.09,.05,.42),(q*.30,-.32,2.0),.015,(1,1,3)),a,'chest') for q in(-1,1)];s.add(rb((.44,.03,.26),(0,-.375,1.08),.02,(2,1,2)),mat('au_k',0x74b89a,.8),'hips');ck=mat('cheek',0xe07a62,.6);[s.add(rb((.15,.012,.06),(q*.33,-.452,2.33),.005,(1,1,1)),ck,'head') for q in(-1,1)]
    for sd,q in(('R',-1),('L',1)):cuff(s,p,'el'+sd,(q*.60,0,1.255),(.425,.465,.12),.04)
    return s.done(.92)
