from char8 import *
import char8
LT,LS,AK=.60,.56,.115;UA,FA=.47,.42;SPL=.86
def E3(r):return R('Z',r[2])@R('Y',r[1])@R('X',r[0])
class Strip:
    """verlet ribbon/cloth hung from a moving frame. pins: grid row of points in the frame of joint j"""
    def __init__(s,ch,j,pins,rows,drop,m,push=None,wid=None,curl=0,two=None,stiff=8,drag=.994,floor=.03,thick=.018):
        s.ch,s.j,s.push,s.floor,s.stiff,s.drag=ch,j,push,floor,stiff,drag;s.pins=np.array(pins,float);c=len(pins);s.c,s.r=c,rows;s.wid=wid;u=np.arange(rows)/(rows-1);s.drop=drop;s.rest_v=drop/(rows-1);cen=s.pins.mean(0);W=[s.pins*0+cen+(s.pins-cen)*np.array([1+(wid-1)*k if wid else 1]*3)[None] for k in u];s.rx=[np.linalg.norm(np.diff(w,axis=0),axis=1) for w in W];s.p=None
        fs=[(i*c+j_,i*c+j_+1,(i+1)*c+j_+1,(i+1)*c+j_) for i in range(rows-1) for j_ in range(c-1)];uv=np.stack([np.tile(np.arange(c)*.12,rows),np.repeat(u*drop,c)],1);s.o=obj('cloth',np.zeros((rows*c,3)),fs,m,uv=uv);q=s.o.modifiers.new('s','SOLIDIFY');q.thickness=thick
        if two:s.o.data.materials.append(two);q.material_offset=1;q.offset=0
        z=s.o.modifiers.new('d','SUBSURF');z.levels=z.render_levels=1
    def world(s):A=np.array(s.ch.JM[s.j]);return s.pins@A[:3,:3].T+A[:3,3]
    def reset(s):
        w=s.world();g=np.array(s.ch.JM['root'])[:3,:3]@np.array((0,.16,-1.));g/=np.linalg.norm(g);cen=w.mean(0);k=np.arange(s.r)/(s.r-1);s.p=np.stack([cen+(w-cen)*(1+((s.wid or 1)-1)*x)+g*x*s.drop for x in k]);s.v0=s.p.copy()
    def step(s,dt,wind):
        if s.p is None:s.reset()
        v=np.clip((s.p-s.v0)*s.drag,-.25,.25);s.v0=s.p.copy();s.p=s.p+v+(np.array((0,0,-15.))+wind*(np.linspace(0,1,s.r)[:,None,None]))*dt*dt;w=s.world()
        for _ in range(s.stiff):
            s.p[0]=w
            for a in(0,1):
                d=s.p[a+1::2]-s.p[a:-1:2];l=np.linalg.norm(d,axis=2,keepdims=True)+1e-9;e=d*(1-s.rest_v/l);s.p[a+1::2]-=e*.7;s.p[a:-1:2]+=e*.3;s.p[0]=w
            q=s.p[2:]-s.p[:-2];l=np.linalg.norm(q,axis=2,keepdims=True)+1e-9;k=np.minimum(0,1-1.7*s.rest_v/l);s.p[2:]-=q*k*.35  # resists folding back on itself
            for a in range(2):
                for j in range(a,s.c-1,2):
                    d=s.p[:,j+1]-s.p[:,j];l=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;r=np.array([x[j] for x in s.rx])[:,None];e=d*(1-r/l)*.5;s.p[:,j]+=e;s.p[:,j+1]-=e
            if s.push:s.p=s.push(s.ch,s.p)
            s.p[...,2]=np.maximum(s.p[...,2],s.floor)
        s.p[0]=w
    def update(s):s.o.data.vertices.foreach_set('co',s.p.astype('f4').ravel());s.o.data.update()
def backpush(d0=.30,wide=1.0):
    def f(ch,p):
        """keep cloth outside the body: behind the back above the hips, off the legs below"""
        for j,z0,z1,dep in(('chest',-.95,.12,d0),('hips',-.35,.3,d0)):
            A=np.array(ch.JM[j]);q=(p-A[:3,3])@A[:3,:3]/ch.S**2;k=(q[...,2]>z0)&(q[...,2]<z1)&(np.abs(q[...,0])<.62)&(q[...,1]<dep)&(q[...,1]>-.5);q[...,1]=np.where(k,dep,q[...,1]);p=q@A[:3,:3].T+A[:3,3]
        A=np.array(ch.JM['hips']);S2=ch.S**2;loc=lambda v:(v-A[:3,3])@A[:3,:3]/S2;q=loc(p);lim=np.full(q.shape[:-1],-9.)
        for n in('L','R'):
            for a,b_,r in((ch.JP['hip'+n],ch.JP['knee'+n],.24),(ch.JP['knee'+n],ch.JP['ank'+n],.24)):
                a,b_=loc(a),loc(b_);t=np.clip((a[2]-q[...,2])/max(1e-3,a[2]-b_[2]),0,1);k=(q[...,2]<=a[2]+.05)&(q[...,2]>=b_[2]-.15)&(np.abs(q[...,0]-(a[0]+(b_[0]-a[0])*t))<.24)&(q[...,1]>-.6);cy=a[1]+(b_[1]-a[1])*t;lim=np.where(k,np.maximum(lim,cy+r),lim)
        q[...,1]=np.maximum(q[...,1],lim);p=q@A[:3,:3].T+A[:3,3]
        p[1:,:,2]=np.minimum(p[1:,:,2],ch.JM['chest'].translation.z-.02*np.arange(1,len(p))[:,None])
        return p
    return f
class Skirt:
    def __init__(s,ch,w,d,L,flare,m,pleat=0,q0=.03,trim=None,gap=0,k=12,n=64):
        s.ch,s.L,s.fl,s.pl,s.k,s.n,s.q0,s.gap=ch,L,flare,pleat,k,n,q0,gap;a=np.linspace(-PI/2+gap,1.5*PI-gap,n,endpoint=not gap==0);s.a=a;c,sn=np.cos(a),np.sin(a);s.bx=np.sign(c)*np.abs(c)**.55*w/2;s.by=np.sign(sn)*np.abs(sn)**.55*d/2;s.sw=np.zeros(3);N=n if not gap else n-1
        fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)[::-1] for i in range(k-1) for j in range(N)];uv=np.stack([np.tile(np.arange(n)*.05,k),np.repeat(np.arange(k)/k*L,n)],1);s.o=obj('skirt',np.zeros((k*n,3)),fs,[m,trim or m],uv=uv);z=s.o.modifiers.new('s','SOLIDIFY');z.thickness=.02;z.offset=0
        if trim:
            mi=np.zeros(len(fs),'i4');mi[(k-2)*N:]=1;s.o.data.polygons.foreach_set('material_index',mi)
        s.o.parent=ch.J['hips']
    def update(s):
        ch=s.ch;H=np.array(ch.JM['hips'].inverted());P=[];u=np.arange(s.k)/(s.k-1);sw=ch.skw
        for t in u:
            r=1+s.fl*t**.8;pl=1+s.pl*t**.5*np.sign(np.sin(s.a*16))*.5;x=s.bx*r*pl+sw[0]*t**1.4;y=s.by*r*pl+sw[1]*t**1.4;P.append(np.stack([x,y,np.full(s.n,s.q0-t*s.L)],1))
        P=np.stack(P)
        rad=np.hypot(P[...,0],P[...,1])+1e-6;e=P[...,:2]/rad[...,None];need=rad*0
        for n in('L','R'):
            q=[H[:3,:3]@ch.JP[k+n]+H[:3,3] for k in('hip','knee','ank')];zs=P[:,0,2]
            for a,b,r in((q[0],q[1],.235*ch.lw+.05),(q[1],q[2],.205*ch.lw+.05)):
                if a[2]-b[2]<.02:b=b.copy();b[2]=a[2]-.02
                t=np.clip((a[2]-zs)/(a[2]-b[2]),0,1);ok=((zs<=a[2]+.12)&(zs>=b[2]-.16))[:,None];c=(a[None]+(b-a)[None]*t[:,None])[:,None,:2];ec=(e*c).sum(-1);ds=ec**2-(c**2).sum(-1)+r*r;need=np.maximum(need,np.where(ok&(ds>0),ec+np.sqrt(np.maximum(ds,0)),0))
        grow=np.maximum(need-rad,0);grow[0]=0
        for _ in range(4):grow=np.maximum(grow,.5*grow+.25*(np.roll(grow,1,1)+np.roll(grow,-1,1)) if not s.gap else grow)
        for i in range(1,s.k):grow[i]=np.maximum(grow[i],grow[i-1]*.86)
        P[...,:2]=e*(rad+grow)[...,None]
        s.o.data.vertices.foreach_set('co',P.astype('f4').ravel());s.o.data.update()
class Spring:
    """second-order follow: gives anticipation-free overlap and a little overshoot"""
    def __init__(s,f,z):s.w=2*PI*f;s.z=z;s.x=None
    def __call__(s,t,dt):
        t=np.asarray(t,float)
        if s.x is None:s.x=t.copy();s.v=t*0
        n=3;h=dt/n
        for _ in range(n):s.v+=((t-s.x)*s.w*s.w-2*s.z*s.w*s.v)*h;s.x=s.x+s.v*h
        return s.x
REST=dict(root=(0,0,0),yaw=0.,hip=(0,0,0),hipr=(0,0,0),spine=(.02,0,0),head=(0,0,0),armL=(.06,.10,.15,.22),armR=(.06,.10,.15,.22),wrL=(0,0,0),wrR=(0,0,0),curlL=.35,curlR=.35,footL=None,footR=None,ikL=None,ikR=None,face=None,shrug=0.,br=0.,kneeL=0.,kneeR=0.)
FREQ=dict(spine=(5.5,.78),head=(4.6,.72),armL=(4.8,.70),armR=(4.6,.70),wrL=(4.,.6),wrR=(4.,.6),hipr=(6.,.85),hip=(7.,.9),curlL=(6,.8),curlR=(6,.8),shrug=(5,.8))
class Char:
    def __init__(s,id,sheet=False):
        d=s.d=DNA[id];s.id=id;b=d['build'];s.S=b['h'];s.rm=random.Random(sum(map(ord,id))*7);w=s.bw=b['w'];fem=b.get('fem',0);s.lw=lerp(1,w,.55);s.aw=b.get('arm',lerp(1,w,.7));s.hw=b['hip'];s.J={};s.JM={};s.JP={};s.soft=[];s.strips=[];s.skirts=[];s.sp=Spine(SPL);s.sps={};s.skw=np.zeros(3);s.hsw=None;s.wind=np.array((0.,0,0));s.att=[]
        s.HZ=(LT+LS+AK-.018);s.lx=.165*s.hw+.02*(w>1.2);s.cw=.80*w;s.cd=.40*lerp(1,w,.6);s.ww=(.60 if fem else .70)*w;s.sx=s.cw/2+.115*s.aw-.015
        for n in('root','hips','chest','neck','head','shL','shR','elL','elR','wrL','wrR','hpL','hpR','knL','knR','ftL','ftR'):s.J[n]=s._e()
        s.bL,s.bR=Bend(LT,LS,.30),Bend(LT,LS,.30);s.aL,s.aR=Bend(UA,FA,.24),Bend(UA,FA,.24);s._tq=[];s.build(fem);s.fbuf=None
    def _e(s):e=bpy.data.objects.new('j',None);bpy.context.collection.objects.link(e);return e
    # -- attachment helpers
    def on(s,j,o,loc=(0,0,0),rot=(0,0,0)):
        if isinstance(j,float):
            for q,e in s._tq:
                if abs(q-j)<1e-4:break
            else:e=s._e();s._tq.append((j,e))
            p=e
        else:p=s.J[j]
        o.parent=p;o.location=loc;o.rotation_euler=rot;return o
    def bx(s,j,sz,loc,m,r=.03,rot=(0,0,0),tp=(1,1),shear=(0,0)):return s.on(j,boxm(sz,m,r,tp,shear),loc,rot)
    def limb(s,sd,arm,prof,m,seed=0,**k):
        o=Soft(getattr(s,('a' if arm else 'b')+sd),prof,m,seed=seed+(sd=='R')*2.3,**k);o.o.parent=s.J[('sh' if arm else 'hp')+sd];s.soft.append(o);return o
    def tor(s,prof,m,**k):o=Torso(s.sp,prof,m,**k);o.o.parent=s.J['hips'];s.soft.append(o);return o
    def shell(s,q0,q1,g,m,**k):
        """a garment layer that hugs the torso between two heights"""
        x=[a[0] for a in s.tp];I=lambda q,c:float(np.interp(q,x,[a[c] for a in s.tp]));return s.tor([(q,I(q,1)+g,I(q,2)+g,I(q,3)) for q in np.linspace(q0,q1,8)],m,k=max(5,int((q1-q0)*26)),**k)
    def fr(s,q):x=[a[0] for a in s.tp];return float(np.interp(q,x,[a[2] for a in s.tp]))/2-float(np.interp(q,x,[a[3] for a in s.tp]))
    def build(s,fem):
        d=s.d;w=s.bw;f=d['face'];top,leg,sho=d['top'],d['legs'],d['shoes'];k=top['kind'];C1,C2,C3=top['c'],top.get('c2'),top.get('c3',top.get('c2'));sk=skinmat(f['skin']);aw=s.aw;lw=s.lw
        void=f.get('void');gold=lambda h:mat('gold',h,metal=1,rough=.28);stl=lambda h:mat('steel',h,metal=.9,rough=.34)
        # torso shape
        cd=s.cd;hipw=.60*s.hw*lerp(1,w,.4);s.tp=[(-.10,hipw*.98,cd*.94,0),(.05,hipw,cd*.95,0),(.26,s.ww,cd*.84,0),(.56,s.cw*(.93 if fem else .97),cd*(1.06 if fem else .99),-.015 if fem else 0),(.74,s.cw,cd*.98,0),(.855,s.cw*.90,cd*.82,.01)]
        fab={'courier':'cloth','rogue':'linen','ranger':'cloth','hero_armor':'plain','shroud':'linen','baker':'linen','priest':'linen','heavy':'leather','mage':'cloth','shirt':'linen','vest':'linen','uniform':'linen','leather':'linen','gladiator':'leather','robe':'cloth'}[k];mt=mat('top',C1,fab,1);m2=mat('t2',C2,fab if fab!='plain' else 'cloth',1);m3=mat('t3',C3,'cloth',1);r2=mat('t2r',C2,'cloth');r3=mat('t3r',C3,'leather' if k in('rogue','baker','leather','vest','heavy') else 'cloth');r1=mat('t1r',C1,fab)
        base=mt if k not in('gladiator','leather','vest') else (sk if k=='gladiator' else mt);s.tor(s.tp,base,seed=s.rm.random()*6)
        # neck + collarless opening
        s.on('neck',tubem([(0,.0,-.10),(0,0,.12)],[.125*lerp(1,w,.4)]*2,sk,14))
        # ---- arms ----
        slv=dict(baker='puff',gladiator='bare',robe='bell',mage='bell',priest='bell',leather='short',heavy='short',vest='roll',shirt='roll').get(k,'long')
        for sd,g in(('L',1),('R',-1)):
            A=.255*aw;D=.255*aw
            if slv in('bare','short','roll','puff'):s.limb(sd,1,[(-.02,A*.93,D*.93),(.2,A*.9,D*.92),(UA,A*.82,D*.84),(.62,A*.84,D*.84),(.88,A*.68,D*.68)],sk,fold=.002)
            if slv=='long':s.limb(sd,1,[(-.09,A*1.02,D*1.0),(.06,A*1.10,D*1.10),(.3,A*1.0,D*1.0),(UA,A*.98,D),(.7,A*1.0,D*1.0),(.84,A*.94,D*.94)],mt,seed=1.7)
            if slv=='bell':s.limb(sd,1,[(-.09,A,D),(.06,A*1.06,D*1.06),(UA,A*.95,D*.95),(.62,A*1.12,D*1.12),(.86,A*1.65,D*1.7)],mt,seed=1.7,cap=(1,0));s.limb(sd,1,[(.80,A*1.60,D*1.64),(.875,A*1.78,D*1.82)],mat('trim',C3,'plain',1),cap=(0,0),fold=.003);s.limb(sd,1,[(UA,A*.7,D*.7),(.9,A*.62,D*.62)],sk,fold=.0)
            if slv in('short','roll'):e=.30 if slv=='short' else .50;s.limb(sd,1,[(-.09,A*1.02,D),(.06,A*1.1,D*1.1),(e,A*1.10,D*1.10)],mt,seed=.6,cap=(1,0));s.limb(sd,1,[(e-.05,A*1.15,D*1.15),(e+.04,A*1.17,D*1.17)],mt if slv=='roll' else m2,cap=(1,1),fold=.004)
            if slv=='puff':s.limb(sd,1,[(-.09,A*1.05,D),(.03,A*1.42,D*1.36),(.17,A*1.48,D*1.42),(.29,A*1.05,D*1.05)],mt,seed=.6,fold=.02);s.limb(sd,1,[(.26,A*1.08,D*1.08),(.33,A*1.06,D*1.06)],m2,cap=(1,1),fold=.0)
            if k=='courier':s.limb(sd,1,[(.11,A*1.12,D*1.12),(.19,A*1.09,D*1.09)],m2,cap=(0,0),fold=.004);s.limb(sd,1,[(.205,A*1.09,D*1.09),(.235,A*1.08,D*1.08)],m3,cap=(0,0),fold=.004);s.limb(sd,1,[(.76,A*1.04,D*1.04),(.88,A*.98,D*.98)],m3,fold=.006)
            if k=='uniform':s.limb(sd,1,[(.76,A*1.02,D*1.02),(.86,A*1.02,D*1.02)],m2,fold=.0)
            if k in('rogue','ranger','leather','heavy','gladiator','hero_armor'):   # bracers
                bm={'rogue':r3,'ranger':r2,'leather':mat('br',0x5a3420,'leather'),'heavy':stl(C1),'gladiator':mat('br',C2,'leather'),'hero_armor':mat('plate',C1,rough=.25,coat=.6)}[k];s.on('el'+sd,tubem([(0,0,-.04),(0,0,-.09),(0,0,-.30),(0,0,-.34)],[A*.60,A*.69,A*.60,A*.60],bm,8),(0,0,0),(0,0,PI/8));tm=gold(C3 if k in('ranger','gladiator') else C2) if k!='heavy' else mat('br3',C3,'leather');[s.on('el'+sd,tubem([(0,0,z),(0,0,z-.035)],[A*.70]*2,tm,8),(0,0,0),(0,0,PI/8)) for z in(-.07,-.29)]
                if k=='hero_armor':s.limb(sd,1,[(.18,A*1.06,D*1.06),(.40,A*1.02,D*1.02)],mat('sl2',C3,'cloth',1),fold=.012)
            if k=='shroud':s.limb(sd,1,[(.74,A*1.15,D*1.15),(.86,A*1.35,D*1.35)],m2,cap=(0,0))
            s.hand(sd,g,sk)
        # ---- legs + shoes ----
        lk=leg['kind'];LM=mat('leg',leg['c'],{'cargo':'denim','slim':'cloth','tights':'knit','armor':'cloth'}[lk],1);p0={'cargo':1.12,'slim':.98,'tights':.84,'armor':.95}[lk]*.325*lw
        for sd,g in(('L',1),('R',-1)):
            s.limb(sd,0,[(-.07,p0*1.04,p0*1.10),(.10,p0*1.06,p0*1.12),(.35,p0*1.0,p0*1.03),(LT,p0*.93,p0*.95),(.9,p0*(.96 if lk=='cargo' else .84),p0*(.96 if lk=='cargo' else .86)),(1.12,p0*(.94 if lk=='cargo' else .78),p0*(.94 if lk=='cargo' else .78))],LM,seed=3.1,fold=.012 if lk!='tights' else .004)
            if lk=='cargo':s.on('hp'+sd,boxm((.05,.20,.20),mat('pk',leg['c2'],'denim'),.02),(g*p0*.52,0,-.36));s.on('hp'+sd,boxm((.06,.215,.05),mat('pk',leg['c2'],'denim'),.015),(g*p0*.525,0,-.27));s.limb(sd,0,[(1.04,p0*1.0,p0*1.0),(1.13,p0*.96,p0*.96)],mat('cuf',leg['c2'],'denim',1),fold=.004)
            sh=sho['kind'];u=mat('sho',sho['c'],'leather' if sh!='greave' and sho['c']<0xd00000 else 'plain',rough=None if sh!='greave' else .3,coat=.4 if sh=='greave' else 0);u2=mat('sho2',sho['c2'],'plain') if sh not in('greave','tall') else gold(sho['c2']);so=mat('sole',sho['sole'],rough=.8);F=.285*lerp(1,lw,.8);j='ft'+sd
            s.bx(j,(F,.50,.16),(0,-.075,-.022),u,.055,tp=(.88,.80),shear=(0,.045));s.bx(j,(F*1.06,.53,.05),(0,-.078,-.09),so,.02);s.bx(j,(F*1.02,.13,.095),(0,-.285,-.045),u2 if sh=='sneaker' else u,.04,tp=(.9,.6),shear=(0,.02))
            if sh=='sneaker':[s.bx(j,(F*.52,.03,.018),(0,-.185+i*.052,.040+i*.013),mat('lace',0xffffff if sho['c']<0xd00000 else 0x9aa4b8),.008,(.35,0,0)) for i in range(3)];s.bx(j,(F*1.03,.10,.05),(0,.10,.0),u2,.02)
            else:
                hi={'boot':.86,'tall':.70,'greave':.80}[sh];q=p0*(.94 if lk!='tights' else 1.0);s.limb(sd,0,[(hi,q*1.12,q*1.12),(hi+.12,q*1.06,q*1.06),(1.14,q*.96,q*1.0)],mat('bt',sho['c'],'leather' if sh!='greave' else 'plain',1,rough=None if sh!='greave' else .3),fold=.008 if sh!='greave' else 0);s.limb(sd,0,[(hi-.02,q*1.17,q*1.17),(hi+.035,q*1.17,q*1.17)],u2,fold=0,cap=(0,0))
                if sh=='boot':s.on('kn'+sd,boxm((q*.84,q*.90,.045),mat('stp',sho['sole'],'leather'),.015),(0,0,-.42));s.on('kn'+sd,boxm((.07,.03,.065),gold(sho['c2']),.01),(0,-q*.52,-.42))
                if sh=='tall':s.bx(j,(F*.7,.13,.07),(0,.12,-.10),so,.02);[s.on('kn'+sd,boxm((q*.55,.02,.018),u2,.006),(0,-q*.55,-.26-.09*i)) for i in range(3)]
                if sh=='greave':s.on('kn'+sd,boxm((q*1.0,.07,.36),u,.03,(.8,1)),(0,-q*.55,-.32),(.02,0,0));s.on('kn'+sd,boxm((q*.95,.13,.17),u,.05,(.8,.8)),(0,-q*.50,-.03));s.on('kn'+sd,boxm((q*.5,.03,.05),u2,.01),(0,-q*.62,-.03),(0,PI/4*0,0));s.bx(j,(F*.9,.30,.05),(0,-.13,.075),u,.02,(.25,0,0))
        # ---- head ----
        s.headmesh(sk);s.hx=[]
        if d.get('hair'):
            h,ex=hairdo(d['hair'],s.rm);s.hair=h;h.o.parent=s.J['head'];hr=vmatc(d['hair']['c'])
            if d['hair']['style'] not in('mohawk','topknot'):zb=dict(hero=.40,iris=.42,prince=.30,buns=.46,bob=.34,witch=.36,lowbun=.44,pigtail=.52,braid=.40,ponytail=.46,sidepart=.46,cap=.52,turban=.52,feather=.36,curly=.40)[d['hair']['style']];s.skull(hr,1.045,.80,zb+.14,zb)
            for e in ex:
                if e[0]=='ball':o=boxm((e[2]*2,)*3,vmatc(e[3]),e[2]*.6);s.on('head',o,e[1])
                if e[0]=='ring':o=tubem([(0,-.035,0),(0,.035,0)],[e[2]]*2,mat('tie',e[3],'cloth'),16);s.on('head',o,e[1])
                if e[0]=='ring2':o=tubem([(-.03,0,0),(.03,0,0)],[e[2]]*2,mat('tie',e[3],'cloth'),16);s.on('head',o,e[1],(0,e[4]*.6,0))
                if e[0]=='fuzz':s.skull(mat('fuzz',e[1],'knit'),1.02,.82,.50,.30)
                if e[0]=='capH':m=mat('capm',e[1],'cloth');s.skull(m,1.30,.86,.74,.68,.05);s.bx('head',(.78,.36,.05),(0,-HD-.25,HH*.93),m,.025,(.22,0,0),(.8,1));s.bx('head',(.08,.08,.05),(0,0,HH+.17),m,.02)
                if e[0]=='turbH':
                    m=mat('turb',e[1],'cloth');s.skull(m,1.12,.86,.72,.66,.06)
                    for q in range(4):s.on('head',tubem([(cos(a)*(HW+.07-.03*q),sin(a)*(HD+.08-.03*q)+.02,HH*.88+.10*q+.05*sin(a+q*1.7)) for a in np.linspace(0,2*PI,26)],.085,m,10))
                    s.bx('head',(.12,.07,.15),(0,-HD-.17,HH*.99),mat('gold',e[2],metal=1,rough=.25),.03);s.on('head',tubem([(0,-HD-.15,HH+.08),(.02,-HD-.12,HH+.30),(.08,-HD-.05,HH+.44)],[.03,.05,.008],mat('fea',0xfff6e0,'plain'),8,.4))
                if e[0]=='bardH':
                    m=mat('bard',e[1],'cloth');n=30;vs=[(cos(a)*(HW+.30),sin(a)*(HD+.30),.16*max(0,cos(a))**2+.03*sin(a)) for a in np.linspace(0,2*PI,n,endpoint=False)]+[(cos(a)*HW*.95,sin(a)*HD*.95,.03) for a in np.linspace(0,2*PI,n,endpoint=False)];o=obj('brim',vs,[(q,(q+1)%n,n+(q+1)%n,n+q) for q in range(n)],m);w_=o.modifiers.new('s','SOLIDIFY');w_.thickness=.04;s.on('head',o,(0,0,HH+.02),(-.06,.06,0));s.on('head',tubem([(0,0,0),(0,0,.14),(0,.02,.24)],[.47,.42,.30],m,18),(0,0,HH+.02),(-.06,.06,0))
                    for q in range(9):t_=q/8;s.bx('head',(.03,.11*(1-t_*.7),.10),(.40+.10*t_,-.05+.42*t_,HH+.18+.42*t_-.25*t_*t_),mat('fea',e[2],'plain'),.012,(-.9-.7*t_,.2,0))
        else:s.hair=None
        if not({'skirt','longskirt'}&set(d['acc'])) and k in('shirt','vest','uniform','leather','mage','heavy','gladiator'):s.shell(-.14,.03,.045,LM,cap=(1,0),fold=.006)
        s.outfit(k,C1,C2,C3,mt,m2,m3,r1,r2,r3,gold,stl,sk,fem)
        for a in d['acc']:getattr(s,'acc_'+a,lambda:None)()
    def hand(s,sd,g,sk):
        h=s.d['hands'];gl=h.get('glove');half=h.get('half');j='wr'+sd;w=lerp(1,s.aw,.7);gm=mat('glv',gl,'leather') if gl else sk;fm=gm if gl and not half else sk;s.fg=getattr(s,'fg',{});L=[]
        s.bx(j,(.135*w,.20*w,.185),(0,0,-.075),gm,.045,tp=(1,.94))
        if gl:s.bx(j,(.155*w,.215*w,.05),(0,0,.005),mat('glvb',mixc(gl,0xffffff,.16),'leather'),.018)
        for i in range(4):
            y=(-.075+i*.05)*w;a=s._e();a.parent=s.J[j];a.location=(0,y,-.155);z=.075*(1,1.08,1.02,.86)[i];p=boxm((.085*w,.046*w,z+.02),gm if gl else fm,.02);p.parent=a;p.location=(0,0,-z/2);b=s._e();b.parent=a;b.location=(0,0,-z);q=boxm((.078*w,.043*w,z),fm,.02);q.parent=b;q.location=(0,0,-z/2+.008);L.append((a,b))
        t=s._e();t.parent=s.J[j];t.location=(-g*.02,-.095*w,-.055);p=boxm((.07*w,.058*w,.125),gm if gl else fm,.024);p.parent=t;p.location=(0,-.012,-.05);s.fg[sd]=(L,t,g)
        if h.get('bandage'):[s.bx(j,(.14*w,.206*w,.022),(0,0,-.05-.03*i),mat('bnd',0xf6f0e4,'linen'),.008,(0,.1*(-1)**i,0)) for i in range(3)]
        if h.get('ring') and sd=='R':s.bx(j,(.11,.062,.035),(0,-.025,-.19),mat('sil',0xcfd6e6,metal=1,rough=.2),.012);s.bx(j,(.03,.055,.05),(.06,-.025,-.19),mat('sil',0xcfd6e6,metal=1,rough=.2),.012);s.bx(j,(.012,.02,.02),(.078,-.025,-.185),mat('rub',0xff2a3a,emit=3),.004)
    def headmesh(s,sk):
        """rounded block head, chin a touch narrower, face painted on the front"""
        n=44;K=26;p=.30;sec=section(n,p);vs=[];z=[];t=np.linspace(0,1,K)
        for u in t:
            e=min(u,1-u);r=.16;c=1 if e*HH>=r else math.sqrt(max(0,1-((r-e*HH)/r)**2));sh=1-(1-c)*.42;ch=1-.075*(1-clamp(u/.45))**1.6;z=u*HH;vs.append(np.stack([sec[:,0]*HW*sh*ch,sec[:,1]*HD*sh*(1-.03*(1-clamp(u/.4))),np.full(n,z)],1))
        P=np.concatenate(vs);fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((K-1)*n,K*n))];uv=np.stack([(P[:,0]+HW)/(2*HW),P[:,2]/HH],1)
        nm='face'+s.id+str(len(bpy.data.images));im=s.img=bpy.data.images.new(nm,face8.S,face8.S,alpha=True);im.alpha_mode='STRAIGHT'
        m=skinmat(s.d['face']['skin']).copy();m.name='F'+s.id;tr=m.node_tree;L=tr.links.new;N=tr.nodes.new;b=tr.nodes['Principled BSDF'];i=N('ShaderNodeTexImage');i.image=im;i.extension='CLIP';x=N('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=rgb(s.d['face']['skin']);L(i.outputs[0],x.inputs[7]);L(i.outputs[1],x.inputs[0]);L(x.outputs[2],b.inputs['Base Color']);h=N('ShaderNodeMath');h.operation='MULTIPLY';L(i.outputs[1],h.inputs[0]);h.inputs[1].default_value=.05 if not s.d['face'].get('void') else 6.;L(i.outputs[0],b.inputs['Emission Color']);L(h.outputs[0],b.inputs['Emission Strength'])
        o=s.on('head',obj('head',P,fs,[sk,m],uv=uv));mi=np.array([1 if P[list(q)].mean(0)[1]<-HD*.80 else 0 for q in fs],'i4');o.data.polygons.foreach_set('material_index',mi)
        for g in(-1,1):s.bx('head',(.07,.13,.17),(g*(HW+.012),.02,.36),sk,.035,(0,g*.1,0))
        if s.d['face'].get('glasses'):
            gm=mat('gls',0x2a2430,rough=.3)
            for g in(-1,1):
                c=(g*.205,-HD-.035,.385);[s.bx('head',(.30,.018,.02),(c[0],c[1],c[2]+q*.115),gm,.008) for q in(-1,1)];[s.bx('head',(.02,.018,.25),(c[0]+q*.145,c[1],c[2]),gm,.008) for q in(-1,1)];s.bx('head',(.018,.42,.02),(g*(HW-.005),-HD+.17,.44),gm,.006)
            s.bx('head',(.12,.018,.02),(0,-HD-.035,.41),gm,.008)
    def skull(s,m,g=1.03,zf=.80,zs=.46,zb=.26,lift=0.):
        """hair or hat base cut from the head shape itself, so it can never look like a box on top"""
        n=48;K=22;sec=section(n,.30);vs=[];u=np.linspace(0,1,K)
        for t in u:
            for q in range(n):
                x,y=sec[q];h=lerp(zf,zs,ss(-.98,-.72,y)) if y<0 else lerp(zs,zb,ss(.3,.95,y));z=(h+(1-h)*t)*HH;e=HH-z;r=.16;c=1 if e>=r else math.sqrt(max(0,1-((r-e)/r)**2));sh=(1-(1-c)*.42)*g;vs.append((x*HW*sh,y*HD*sh,z*1.0+(g-1)*HH*.55*t+lift*t))
        o=obj('skull',vs,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(K-1) for j in range(n)]+[tuple(range((K-1)*n,K*n))],m);return s.on('head',o)
    # ---- clothes ----
    def outfit(s,k,C1,C2,C3,mt,m2,m3,r1,r2,r3,gold,stl,sk,fem):
        f=s.fr;w=s.cw;W=s.bw;B=s.bx
        def collar(m,h=.13,g=.05,op=.10,flare=1.1):
            a=w*.33+g;n=22;vs=[];z=[(-.03,1.),(h*.5,1.03),(h,flare)]
            for zz,q in z:
                for i in range(n):t=lerp(-PI/2+op,1.5*PI-op,i/(n-1));vs.append((cos(t)*a*q*(1 if abs(cos(t))<.8 else 1),sin(t)*(s.cd*.44+g)*q+.01,zz+ .035*max(0,sin(t))))
            o=obj('col',vs,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(2) for i in range(n-1)],m);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.035;q.offset=0;return s.on('neck',o,(0,0,-.03))
        def zipl(q0,q1,m,ww=.02,x=0):
            for q in np.linspace(q0,q1,8):B(float(round(q,3)),(ww,.016,(q1-q0)/7.5),(x,-f(q)-.006,0),m,.005)
        def lapel(m,q0=.44,q1=.84,wd=.17,x=.13):
            for g in(-1,1):B(float((q0+q1)/2),(wd,.03,q1-q0),(g*x,-f((q0+q1)/2)-.02,0),m,.012,(0,g*-.32,g*.10),tp=(1.0,1))
        if k=='courier':
            s.shell(.60,.862,.028,m2,cap=(0,1));s.shell(-.13,-.01,.05,m3,cap=(1,1),fold=.012);collar(r2,.17,.06,.30,1.22);collar(r1,.13,.075,.42,1.24);zipl(.02,.80,mat('zip',0xd8dde6,metal=1,rough=.3));s.shell(.555,.60,.034,m3,cap=(0,0))
            for g in(-1,1):B(.18,(.20,.028,.17),(g*.20*W,-f(.18)-.008,0),r1,.012,(0,g*.12,0));B(.27,(.21,.036,.045),(g*.20*W,-f(.27)-.012,0),r3,.010,(0,g*.12,0))
            B(.68,(.16,.03,.14),(.20,-f(.68)-.026,0),r1,.012);B(.755,(.17,.036,.035),(.20,-f(.755)-.028,0),r3,.01);B(.69,(.085,.02,.085),(-.20,-f(.69)-.028,0),mat('bdg',0xffc83a,metal=.6,rough=.3),.012,(0,PI/4,0))
            s.shell(.33,.385,.022,mat('refl',0xf4f6ee,rough=.3,uv=1,emit=.25),cap=(0,0))
        if k=='rogue':
            s.shell(-.13,.04,.06,mt,cap=(1,0),fold=.016);collar(r1,.12,.05,.35);s.shell(.70,.862,.025,m3,cap=(0,1))
            for g in(1,):[B(float(round(q,3)),(.085,.03,.085),(lerp(-.26,.24,(q-.12)/.7)*W,-f(q)-.022,0),mat('bel',0x5a3420,'leather'),.012,(0,-.62,0)) for q in np.linspace(.12,.80,11)]
            B(.46,(.12,.035,.10),(0,-f(.46)-.04,0),gold(C2),.015,(0,-.62,0));lapel(r3,.50,.82,.14,.19);[B(.30-.13*i,(.26,.018,.022),(.0,-f(.30-.13*i)-.012,0),mat('tr',C2,'plain'),.006) for i in range(2)]
            B(.80,(.30,.34,.10),(.36*W,.0,.04),mat('pad',0x5a3420,'leather'),.04,(0,.28,0));B(.80,(.24,.36,.05),(.40*W,.0,-.02),mat('pad',0x5a3420,'leather'),.02,(0,.5,0))
        if k=='ranger':
            s.shell(.20,.46,.022,mat('crs',0x4a2f26,'leather',1),cap=(0,0),fold=.003);[B(.24+.09*i,(.12,.018,.02),(0,-f(.24+.09*i)-.022,0),gold(C3),.006) for i in range(3)];collar(r1,.17,.055,.34,1.25);collar(r2,.12,.03,.30,1.1);lapel(r2,.50,.84,.15,.14);[B(.52+.10*i,(.036,.02,.036),(g*.055,-f(.52+.1*i)-.032,0),gold(C3),.012) for i in range(3) for g in(-1,1)]
            B(.72,(.09,.03,.09),(0,-f(.80)-.05,.06),mat('gem',0x18e0a0,rough=.1,coat=1,emit=.8),.02,(0,PI/4,0));p=mat('plt',0xf3f1ea,rough=.3,coat=.4);B('shL',(.33,.36,.10),(.045,0,.035),p,.045,(0,.42,0));B('shL',(.30,.33,.08),(.085,0,-.055),p,.03,(0,.55,0));B('shL',(.34,.37,.03),(.05,0,-.01),gold(C3),.012,(0,.42,0))
            s.strips.append(Strip(s,'hips',[(x,.225+.02*cos(x*4),.06) for x in np.linspace(-.27,.27,7)],10,.62,mat('ctl',C1,'cloth',1),backpush(.235),1.5,two=mat('ctl2',C2,'cloth',1)))
        if k=='hero_armor':
            p=mat('plate',C1,rough=.22,coat=.7);g2=gold(C2);s.shell(.30,.835,.055,mat('plateu',C1,uv=1,rough=.22,coat=.7),cap=(1,1),fold=0,p=.42);s.shell(.27,.315,.075,mat('goldu',C2,uv=1,metal=1,rough=.28),cap=(0,0),fold=0,p=.42);s.shell(.80,.845,.062,mat('goldu',C2,uv=1,metal=1,rough=.28),cap=(0,0),fold=0,p=.42)
            B(.58,(.05,.04,.42),(0,-f(.58)-.045,0),g2,.015);[B(.62,(.30,.03,.035),(g*.17,-f(.62)-.04,.06),g2,.01,(0,g*-.5,0)) for g in(-1,1)];[B(.46,(.24,.03,.025),(g*.15,-f(.46)-.04,.0),g2,.01,(0,g*.35,0)) for g in(-1,1)];B(.66,(.12,.05,.12),(0,-f(.66)-.065,.02),mat('gemv',0x8a4bff,rough=.08,coat=1,emit=1.4),.025,(0,PI/4,0));B(.66,(.165,.035,.165),(0,-f(.66)-.05,.02),g2,.02,(0,PI/4,0))
            collar(p,.17,.06,.24,1.18);collar(g2,.05,.075,.24,1.02)
            for sd,g in(('L',1),('R',-1)):
                for i,(sz,x,z,a) in enumerate(((.40,.03,.07,.30),(.37,.085,-.035,.50),(.33,.12,-.13,.66))):B('sh'+sd,(sz,.42-.03*i,.10),(g*x,0,z),p,.045,(0,g*a,0));B('sh'+sd,(sz*1.02,.43-.03*i,.028),(g*(x+.012),0,z-.045),g2,.01,(0,g*a,0))
                B('sh'+sd,(.05,.07,.20),(g*.10,0,.19),g2,.02,(0,g*.5,0),tp=(.2,.3));B('hips',(.23,.05,.30),(g*.20,-s.cd*.52,-.10),p,.03,(-.16,g*-.10,0),tp=(1.1,1));B('hips',(.24,.055,.035),(g*.215,-s.cd*.52-.025,-.235),g2,.012,(-.16,g*-.10,0));B('hips',(.05,.30,.28),(g*.34,0,-.09),p,.025,(0,g*-.22,0))
            s.shell(-.13,.03,.05,mat('fld',C3,'cloth',1),cap=(1,0));s.strips.append(Strip(s,'hips',[(x,-.245,.02) for x in(-.085,-.03,.03,.085)],9,.62,mat('tab',C3,'cloth',1),None,1.1,two=mat('tab',C3,'cloth',1)))
        if k=='shroud':
            s.skirts.append(Skirt(s,.66*s.hw+.06,s.cd+.06,1.10,.55,mat('rob',C1,'linen',1),trim=mat('robt',C2,'plain',1)));[B(float(round(q,3)),(.07,.028,.09),(lerp(.28,-.24,(q-.1)/.7),-f(q)-.02,0),mat('strp',0x0c0a14,'leather'),.012,(0,.6,0)) for q in np.linspace(.1,.80,10)];collar(r1,.12,.10,.2)
            for sd,g in(('L',1),('R',-1)):
                for i in range(3):B('sh'+sd,(.40-.04*i,.42-.03*i,.10),(g*(.03+.05*i),0,.07-.10*i),mat('irn',0x3a3d4e,metal=.9,rough=.38),.04,(0,g*(.3+.18*i),0))
                B('sh'+sd,(.06,.08,.24),(g*.10,0,.20),mat('irn',0x3a3d4e,metal=.9,rough=.38),.02,(0,g*.5,0),tp=(.15,.2))
            [s.on(.62,tubem([(0,0,-.03),(0,0,.03)],[.02,.02],mat('sil',C3,metal=1,rough=.25),8),(x,-f(.62)-.045,.06-.12*(1-(x/.26)**2)),(0,PI/2*0+x*2,0)) for x in np.linspace(-.26,.26,9)]
        if k=='baker':
            s.shell(.16,.64,.024,mat('vst',C3,'cloth',1),cap=(0,0));[B(.24+.09*i,(.13,.016,.02),(0,-f(.24+.09*i)-.024,0),mat('lac',C2,'plain'),.006,(0,.35*(-1)**i,0)) for i in range(5)];collar(r1,.07,.06,.5,1.35);B(.82,(.12,.08,.09),(0,-f(.84)-.05,-.01),r2,.03);[B(.72,(.12,.03,.20),(g*.055,-f(.72)-.045,0),r2,.015,(.05,g*-.30,0),tp=(.55,1)) for g in(-1,1)]
        if k=='priest':
            collar(mat('trm',C3,metal=.8,rough=.35),.10,.05,.02,1.05);[[B(float(round(q,3)),(.13,.025,.10),(g*.15,-f(q)-.014,0),r2,.008) for q in np.linspace(.08,.80,9)] for g in(-1,1)];[B(.12,(.09,.03,.10),(g*.15,-f(.12)-.024,0),mat('trm',C3,metal=.8,rough=.35),.012,(0,PI/4,0)) for g in(-1,1)];s.shell(.21,.29,.035,mat('sash',C3,'cloth',1),cap=(0,0));B(.62,(.13,.04,.13),(0,-f(.62)-.03,0),mat('trm',C3,metal=.8,rough=.35),.02,(0,PI/4,0));B(.62,(.075,.05,.075),(0,-f(.62)-.045,0),mat('gemb',0x4f9fff,rough=.08,coat=1,emit=1.),.02,(0,PI/4,0))
            for g in(-1,1):s.strips.append(Strip(s,'hips',[(g*.15+x,-.235,.06) for x in(-.065,0,.065)],9,.66,mat('stl',C2,'linen',1),None,1.05,two=mat('stl',C2,'linen',1)))
        if k=='heavy':
            P=stl(C1);s.shell(.30,.83,.07,mat('stu',C1,uv=1,metal=.9,rough=.36),cap=(1,1),fold=0,p=.45);[B(q,(.045,.03,.045),(x*W,-f(q)-.05,0),gold(0xb08a4a),.018) for q in(.38,.76) for x in(-.3,-.1,.1,.3)];B(.58,(.34,.05,.30),(0,-f(.58)-.045,0),r2,.03,(0,PI/4*0,0),tp=(1,1));B(.58,(.16,.04,.16),(0,-f(.58)-.075,0),P,.02,(0,PI/4,0))
            for g in(-1,1):B(.14,(.16,.03,.10),(g*.22*W,-f(.14)-.02,0),r3,.012)
            for sd,g in(('L',1),('R',-1)):
                for i in range(2):B('sh'+sd,(.46-.05*i,.48-.04*i,.15),(g*(.03+.07*i),0,.06-.13*i),P,.06,(0,g*(.3+.2*i),0))
                [B('sh'+sd,(.07,.07,.13),(g*(.02+.10*i),0,.17-.05*i),gold(0xb08a4a),.02,(0,g*(.3+.3*i),0),tp=(.2,.2)) for i in range(2)]
            s.on('chest',boxm((1.25,.10,1.35),P,.06,(1,1)),(0,.46,-.42));s.on('chest',boxm((1.05,.05,1.15),r2,.04),(0,.525,-.42));s.on('chest',boxm((.42,.09,.42),P,.05),(0,.555,-.42),(0,PI/4,0));[s.on('chest',boxm((.09,.06,.09),gold(0xb08a4a),.03),(x*.54,.525,-.42+z*.58)) for x in(-1,1) for z in(-1,1)]
        if k=='mage':
            s.shell(.19,.30,.035,mat('sash',C3 if s.id=='BG09' else C2,'cloth',1),cap=(0,0));collar(gold(C3),.07,.05,.05,1.05);[B(.50,(.035,.025,.44),(g*.13,-f(.52)-.012,.0),gold(C3),.008,(0,g*-.28,0)) for g in(-1,1)];B(.80,(.10,.04,.12),(0,-f(.80)-.03,.0),mat('gema',C2,rough=.08,coat=1,emit=1.2),.025,(0,PI/4,0));s.shell(.70,.862,.03,m2,cap=(0,1));B(.25,(.13,.04,.13),(0,-f(.25)-.035,0),gold(C3),.02,(0,PI/4,0))
        if k in('shirt','vest','uniform'):
            collar(r1,.085,.05,.32,1.25)
            [B(.80,(.15,.03,.09),(g*.085,-f(.82)-.035,.01),r1,.012,(.25,g*.45,0)) for g in(-1,1)]
            if k!='uniform':[B(float(round(q,3)),(.026,.016,.026),(0,-f(q)-(.034 if k=='vest' else .012),0),mat('btn',C2,rough=.3),.009) for q in np.linspace(.10,.70,6)]
            if k=='shirt':zipl(.03,.78,r1,.07);B(.62,(.17,.022,.16),(.19*W,-f(.62)-.008,0),r1,.01);B(.695,(.18,.028,.035),(.19*W,-f(.695)-.01,0),r1,.008)
            if k=='vest':s.shell(.02,.70,.026,mat('vs',C2,'cloth',1),cap=(1,0));[B(.76,(.17,.03,.22),(g*.25*W,-f(.76)-.004,0),r2,.012,(0,g*-.12,0)) for g in(-1,1)];B(.80,(.13,.05,.07),(0,-f(.82)-.05,-.02),mat('bow',C3,'cloth'),.02)
            if k=='uniform':
                s.shell(.0,.60,.024,mat('vs',C2,'knit',1),cap=(1,0));B(.79,(.09,.05,.09),(0,-f(.82)-.05,-.01),mat('bow',C3,'cloth'),.02)
                if fem:[B(.78,(.16,.04,.11),(g*.11,-f(.80)-.045,-.005),mat('bow',C3,'cloth'),.025,(0,g*.2,0)) for g in(-1,1)]
                else:B(.58,(.10,.025,.40),(0,-f(.58)-.03,-.02),mat('bow',C3,'cloth'),.012,tp=(.65,1))
                B(.50,(.11,.02,.12),(.21*W,-f(.5)-.02,0),mat('crest',C3,metal=.4,rough=.4),.02)
        if k=='leather':
            s.shell(.10,.70,.035,mat('cu',C1,'leather',1),cap=(1,1),fold=.003);collar(r2,.12,.06,.3,1.2);[B(.20+.15*i,(s.ww*.9,.03,.05),(0,-f(.2+.15*i)-.022,0),mat('stp2',0x3a2418,'leather'),.012) for i in range(3)];[B(.20+.15*i,(.06,.04,.075),(.12,-f(.2+.15*i)-.035,0),stl(C3),.012) for i in range(3)];[B('sh'+sd,(.34,.36,.11),(g*.05,0,.03),mat('ppd',C1,'leather'),.045,(0,g*.42,0)) for sd,g in(('L',1),('R',-1))];s.sheath()
        if k=='gladiator':
            [B(float(round(q,3)),(.12,.035,.10),(lerp(-.34,.30,(q-.1)/.72)*W,-f(q)-.018,0),mat('gst',C2,'leather'),.015,(0,-.6,0)) for q in np.linspace(.1,.82,11)];s.shell(-.13,.16,.05,mat('gsh',C1,'linen',1),cap=(1,1),fold=.014);B('shL',(.42,.44,.13),(.05,0,.05),gold(C3),.055,(0,.4,0));B('shL',(.38,.40,.10),(.11,0,-.07),gold(C3),.04,(0,.6,0));B(.45,(.15,.05,.15),(0,-f(.45)-.045,0),gold(C3),.03,(0,PI/4,0));s.skirts.append(Skirt(s,.66*s.hw+.08,s.cd+.08,.42,.22,mat('gsk',C1,'linen',1),trim=mat('gst1',C3,'plain',1)))
        if k=='robe':
            s.shell(.20,.33,.04,m2,cap=(0,0));[B(.58,(.10,.03,.52),(g*.10,-f(.58)-.012,0),r2,.012,(0,g*-.25,0)) for g in(-1,1)];collar(r2,.10,.06,.3,1.15);s.skirts.append(Skirt(s,.62*s.hw+.12,s.cd+.12,.85,.18,mat('top',C1,'cloth',1),trim=m2));[s.on('neck',boxm((.075,.06,.075),gold(0xf0c040),.03),(x*.30,-.27-.03*(1-x*x),-.10-.13*(1-x*x))) for x in np.linspace(-1,1,9)]
    # ---- accessories ----
    def sheath(s):
        m=mat('shth',0x3a2418,'leather');s.on('hips',boxm((.055,.11,.95),m,.02),(s.lx+.27,.12,-.28),(.5,0,0));s.on('hips',boxm((.075,.13,.06),mat('gold',0xc8a050,metal=1,rough=.3),.015),(s.lx+.27,-.105,.115),(.5,0,0));s.on('hips',boxm((.045,.06,.24),mat('grip',0x2a1a14,'leather'),.02),(s.lx+.27,-.18,.25),(.5,0,0))
    def acc_bag(s):
        m=mat('bag',0x33405f,'cloth');c=mat('bagc',0xf26a1b,'cloth');st=mat('strap',0x1f273d,'cloth')
        for q in np.linspace(.03,.84,13):
            q=float(round(q,3));x=lerp(.30,-.25,(q-.03)/.81);s.bx(q,(.095,.03,.10),(x,-s.fr(q)-.030,0),st,.010,(0,-.58,0));s.bx(q,(.095,.03,.10),(x,s.fr(q)+.030,0),st,.010,(0,-.58,0))
        s.bx(.46,(.13,.045,.06),(.01,-s.fr(.46)-.055,0),mat('buc',0xd8dde6,metal=1,rough=.3),.015,(0,-.58,0));G=(s.lx+.30,.16,-.16);s.on('hips',boxm((.24,.52,.40),m,.05),G,(0,.10,0));s.on('hips',boxm((.265,.54,.20),c,.045),(G[0]+.012,G[1],G[2]+.11),(0,.10,0));s.on('hips',boxm((.02,.20,.11),mat('refl2',0xf4f6ee,rough=.3,emit=.25),.01),(G[0]+.148,G[1],G[2]+.09),(0,.10,0));s.on('hips',boxm((.04,.07,.10),mat('buc',0xd8dde6,metal=1,rough=.3),.012),(G[0]+.125,G[1],G[2]-.02),(0,.10,0))
    def acc_headphones(s):
        m=mat('hph',0x23283a,rough=.35,coat=.3);o=mat('hpo',0xff7a1f,rough=.35,coat=.3)
        s.on('neck',tubem([(cos(a)*.35,.03+sin(a)*.31,.10+.02*sin(a)) for a in np.linspace(-.35,PI+.35,16)],.032,m,8))
        for g in(-1,1):s.on('neck',tubem([(-.045,0,0),(.045,0,0)],[.105,.095],m,18),(g*.35,-.13,.06),(0,0,g*.45));s.on('neck',tubem([(-.012,0,0),(.012,0,0)],[.062]*2,o,16),(g*.395,-.152,.06),(0,0,g*.45))
    def acc_band(s):s.bx('elL',(.265*s.aw,.265*s.aw,.05),(0,0,-.30),mat('wb',0xffc83a,'cloth'),.02)
    def acc_belt(s):
        c=s.d['shoes'].get('c2',0xc9a063);s.shell(.0,.085,.055,mat('blt',0x3a2418,'leather',1),cap=(0,0),fold=0);s.bx(.045,(.13,.045,.12),(0,-s.fr(.045)-.04,0),mat('gold',0xd8a94a,metal=1,rough=.3),.02)
        if s.d['top']['kind'] in('rogue','leather','heavy'):s.on('hips',boxm((.16,.12,.17),mat('pch',0x5a3420,'leather'),.035),(-s.lx-.12,-.20,.0),(0,0,.3));s.on('hips',boxm((.17,.13,.06),mat('pchd',0x3a2418,'leather'),.02),(-s.lx-.12,-.205,.055),(0,0,.3))
    def acc_scarf(s):
        m=mat('scf',0xff7a1f,'knit');mu=mat('scf',0xff7a1f,'knit',1)
        for i,(r,z,t) in enumerate(((.36,-.02,.095),(.33,.075,.085))):s.on('neck',tubem([(cos(a)*r*1.03,sin(a)*r*.84-.01,z+.022*sin(a*3+i)+.03*sin(a)) for a in np.linspace(0,2*PI,26)],t,m,10,.8))
        for x,dr in((.16,.95),(.27,.78)):s.strips.append(Strip(s,'neck',[(x+q,.30,.03) for q in(-.09,-.03,.03,.09)],12,dr,mu,backpush(.30),1.25,two=mu,drag=.995))
    def acc_cloak(s):
        m=mat('clk',0x59657f,'linen',1);p=[(lerp(-.50,.18,t),.10+.20*sin(PI*min(1,t*1.25)),-.02-.05*abs(t-.5)) for t in np.linspace(0,1,8)];s.strips.append(Strip(s,'neck',p,15,1.50,m,backpush(.30),1.45,two=mat('clk2',0x23283a,'linen',1)))
        s.on('neck',boxm((.42,.44,.06),mat('clkp',0x59657f,'linen'),.03),(-.33*s.bw,.02,-.075),(0,-.30,0))
    def acc_cape(s):
        c=s.d['cape'];p=[(lerp(-1,1,t)*(.44*s.bw),.16+.12*sin(PI*t),-.05-.05*abs(2*t-1)) for t in np.linspace(0,1,11)];s.strips.append(Strip(s,'neck',p,17,1.95,mat('cp',c['c'],'cloth',1),backpush(.32),1.55,two=mat('cpl',c['lin'],'cloth',1),drag=.995,floor=.05));g=mat('gold',c['trim'],metal=.8,rough=.35)
        if s.d['top']['kind']!='shroud':
            for q in(-1,1):s.on('neck',boxm((.13,.05,.13),g,.03),(q*.27,-.20,-.055),(0,PI/4,0))
            s.on('neck',tubem([(x*.27,-.245-.02*(1-x*x),-.055-.09*(1-x*x)) for x in np.linspace(-1,1,11)],.014,g,6))
            fur=mat('fur',0xfffdf8,'knit');[s.on('neck',boxm((.17,.17,.12),fur,.055),(cos(a)*.40*s.bw,.03+sin(a)*.25,.0+.03*sin(a)),(0,0,a)) for a in np.linspace(-.45,PI+.45,13)]
    def acc_crown(s):
        g=mat('gold',0xe8b84a,metal=1,rough=.22)
        s.on('head',tubem([(sin(a)*(HW+.055),-cos(a)*(HD+.075),HH*.80+.05*abs(sin(a))) for a in np.linspace(-1.75,1.75,21)],.018,g,6));[s.on('head',boxm((.05,.03,.12-.03*abs(i)),g,.012,(.25,1)),(i*.13,-HD-.085+.012*i*i,HH*.80+.06),(-.12,i*.14,0)) for i in(-1,0,1)];s.on('head',boxm((.05,.035,.05),mat('gemv',0x8a4bff,rough=.08,coat=1,emit=1.4),.012),(0,-HD-.105,HH*.80),(0,PI/4,0))
    def acc_hood(s):
        m=mat('hood',0x1d1a2b,'linen');n=30;vs=[];Rn=[(-HD-.15,1.02,-.02),(-HD-.09,1.12,.02),(-.1,1.17,.05),(.22,1.12,.07),(.44,.86,.06),(.60,.42,.0)]
        for y,q,z in Rn:
            for i in range(n):
                a=lerp(-.95*PI/2-.35,PI+.95*PI/2+.35-.0,i/(n-1));c,sn=cos(a),sin(a);x=math.copysign(abs(c)**.7,c)*HW*q*1.05;zz=HH*.50+math.copysign(abs(sn)**.75,sn)*(HH*.62)*q+z+(.10*max(0,sn)**8 if y<0 else 0);vs.append((x,y+.05*(1-sn)*.5,max(zz,-.20)))
        o=obj('hood',vs,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(Rn)-1) for i in range(n-1)]+[tuple((len(Rn)-1)*n+i for i in range(n))],m);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.05;z=o.modifiers.new('d','SUBSURF');z.levels=z.render_levels=1;s.on('head',o);s.on('neck',tubem([(cos(a)*.46,.02+sin(a)*.34,-.02) for a in np.linspace(0,2*PI,24)],.10,m,10))
    def acc_skirt(s):
        t=s.d['top'];K=t['kind'];c,tr=(t['c2'],0xd8a94a) if K=='ranger' else (t['c2'],0xffffff) if K=='baker' else (t['c2'],t['c3']);s.skirts.append(Skirt(s,.62*s.hw+.02,s.cd+.02,.46 if K!='baker' else .62,.75 if K!='baker' else .95,mat('skt',c,'cloth',1),pleat=.07 if K!='baker' else 0,trim=mat('sktt',tr,'plain',1)))
        if K=='ranger':s.shell(-.03,.06,.05,mat('blt',0x3a2418,'leather',1),cap=(0,0),fold=0);s.bx(.015,(.11,.045,.10),(0,-s.fr(.02)-.04,0),mat('gold',0xd8a94a,metal=1,rough=.3),.02);s.sheath()
    def acc_longskirt(s):t=s.d['top'];s.skirts.append(Skirt(s,.62*s.hw+.02,s.cd+.02,1.02,.80 if t['kind']!='mage' else .60,mat('lsk',t['c'],'linen' if t['kind']!='mage' else 'cloth',1),trim=mat('lskt',t['c2'],'plain',1),k=16))
    def acc_apron(s):
        c=0xfffaf0 if s.id=='CH09' else s.d['top']['c2'];m=mat('apr',c,'linen',1);r=mat('aprr',c,'linen');s.strips.append(Strip(s,'hips',[(x,-s.cd/2-.05,.10) for x in np.linspace(-.22,.22,7)],10,.52,m,legfront,1.45,two=m));s.shell(.08,.15,.04,m,cap=(0,0),fold=0);s.bx(.36,(.36,.022,.36),(0,-s.fr(.36)-.035,0),r,.02,tp=(.8,1))
        [s.on('hips',boxm((.16,.05,.12),r,.03),(g*.09,s.cd/2+.06,.10),(0,g*.35,0)) for g in(-1,1)]
        if s.id=='CH09':s.bx(.10,(.10,.03,.10),(-.13,-s.fr(.10)-.05,-.10),mat('pks',0xffc02e,'cloth'),.015)
    def acc_cuff(s):
        m=mat('irn2',0x5a5f70,metal=1,rough=.42);s.on('elR',tubem([(0,0,-.31),(0,0,-.39)],[.155]*2,m,12));s.chain=[s._e() for _ in range(1)]
        for i in range(4):s.on('wrR',tubem([(cos(a)*.030,0,sin(a)*.042) for a in np.linspace(0,2*PI,11)],.011,m,6),(-.10,.03,.0-.065*i),(0,.1,(i%2)*PI/2))
    def acc_tail(s):s.tail=1;m=mat('tl',0x3a2436,'leather',1);s.tl=[s._e() for _ in range(11)];[setattr(boxm((.07-.004*i,.07-.004*i,.115),mat('tlr',0x3a2436,'leather'),.03),'parent',e) for i,e in enumerate(s.tl)];sp=boxm((.17,.04,.17),mat('tlt',0xe05a8c,'plain',rough=.4),.03);sp.parent=s.tl[-1];sp.location=(0,0,-.10);sp.rotation_euler=(0,PI/4,0)
    def acc_veil(s):
        m=mat('veil',0xf7f7fb,'linen',1);t=mat('trm',0xe0b456,metal=.8,rough=.35);s.strips.append(Strip(s,'head',[(cos(a)*(HW+.11),.02+sin(a)*(HD+.12),HH*.93+.03*sin(a)) for a in np.linspace(-.12*PI,1.12*PI,13)],12,1.12,m,headpush,1.05,two=m,stiff=5));s.skull(mat('veilr',0xf7f7fb,'linen'),1.25,.90,.80,.76,.03);s.on('head',tubem([(sin(a)*(HW+.075),-cos(a)*(HD+.10),HH*.93+.02) for a in np.linspace(-1.9,1.9,23)],.024,t,6));s.on('head',boxm((.07,.03,.09),mat('gemb',0x4f9fff,rough=.08,coat=1,emit=1.),.015),(0,-HD-.125,HH*.93),(0,PI/4,0))
    def acc_hat(s):
        m=mat('hat',0x2a1a42,'cloth');b=mat('hatb',0xb04ad8,'cloth');n=30;vs=[(cos(a)*(HW+.42),sin(a)*(HD+.42)+.02,.02*cos(2*a)*3) for a in np.linspace(0,2*PI,n,endpoint=False)]+[(cos(a)*(HW*.9),sin(a)*(HD*.95)+.02,.05) for a in np.linspace(0,2*PI,n,endpoint=False)];o=obj('brim',vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.045;s.on('head',o,(0,.02,HH+.03),(-.12,.05,0));s.on('head',tubem([(0,.02,0),(0,.05,.18),(.02,.14,.42),(.10,.30,.66),(.24,.40,.74),(.36,.44,.66)],[.53,.47,.33,.19,.09,.02],m,18),(0,.02,HH+.03),(-.12,.05,0));s.on('head',tubem([(0,.02,.02),(0,.04,.12)],[.545,.51],b,18),(0,.02,HH+.03),(-.12,.05,0));s.on('head',boxm((.12,.05,.14),mat('gold',0xe0b456,metal=1,rough=.25),.02),(.0,-HD-.12,HH+.06),(-.12,0,0))
    def acc_fur(s):m=mat('furb',0x8a6a4a,'knit');[s.on('neck',boxm((.22,.20,.17),m,.07),(cos(a)*.52,.04+sin(a)*.33,.0),(0,0,a*1.7)) for a in np.linspace(-.6,PI+.6,15)]
    def acc_backpack(s):
        c=0x8a4a3a if s.id=='BG02' else 0x4a6a4a;m=mat('bp',c,'cloth');y=s.cd/2;s.bx(.45,(.52,.24,.56),(0,y+.14,0),m,.07);s.bx(.36,(.38,.10,.24),(0,y+.28,0),mat('bp2',mixc(c,0,.2),'cloth'),.04);[[s.bx(float(round(q,3)),(.08,.03,.12),(g*.23,-s.fr(q)-.034,0),mat('bp2',mixc(c,0,.2),'cloth'),.012) for q in np.linspace(.34,.80,5)] for g in(-1,1)]
    def acc_horns(s):
        h=s.d.get('horns')
        for g in(-1,1):
            P=[(g*.24,-.22,HH+.0),(g*.36,-.24,HH+.16),(g*.47,-.13,HH+.30),(g*.49,.03,HH+.42),(g*.43,.12,HH+.53)];r=[.085,.078,.06,.038,.008];s.on('head',tubem(P,r,mat('hrn',h['c'],rough=.35,coat=.3),10));s.on('head',tubem(P[3:],[.040,.012],mat('hrnt',h['tip'],rough=.3,emit=.35),10));[s.on('head',tubem([V(P[i])*.55+V(P[i+1])*.45,V(P[i])*.40+V(P[i+1])*.60],[(r[i]+r[i+1])/2*1.16]*2,mat('hrnr',mixc(h['c'],0xffffff,.18),rough=.4),10)) for i in range(3)]
    # ================= motion =================
    def solve(s,A,Tg,pole,L,bend,sg):
        """two-bone reach for a soft limb. returns world matrix of the root of the limb"""
        A,Tg=V(A),V(Tg);d=Tg-A;D=d.length/s.S;d.normalize();th=.3
        for _ in range(12):
            bend.th=sg*th;a,b=bend.eff();c=clamp((a*a+b*b-D*D)/(2*a*b),-1,1);n=PI-math.acos(c);th=th*.4+clamp(n,.02,2.6)*.6
        bend.th=sg*th;a,b=bend.eff();ca=clamp((a*a+D*D-b*b)/(2*a*max(D,1e-4)),-1,1);p=V(pole);p=(p-d*p.dot(d)).normalized();u=d*ca+p*math.sqrt(max(0,1-ca*ca));f=d*D-u*a;pr=f-u*f.dot(u)
        if pr.length<1e-5:pr=-p
        pr.normalize();z=-u;y=-pr if sg>0 else pr;x=y.cross(z);m=M((x,y,z)).transposed().to_4x4();m.translation=A;return m
    def expand(s,p):
        q=dict(REST);q.update(p);return q
    def pose(s,p,dt=None):
        """dt None = snap (stills); otherwise springs give overlap and follow-through"""
        p=s.expand(p)
        if dt:
            for k,(f,z) in FREQ.items():
                v=p[k]
                if k not in s.sps:s.sps[k]=Spring(f,z)
                x=s.sps[k](v,dt);p[k]=float(x) if np.ndim(x)==0 else tuple(x)
        JM,JP=s.JM,s.JP;S=M.Scale(s.S,4);x,y,z=p['root'];rt=T(x,y,z)@R('Z',p['yaw']);JM['root']=rt@S;H=JM['root']@T(p['hip'][0],p['hip'][1],s.HZ+p['hip'][2])@E3(p['hipr']);JM['hips']=H;s.sp.v=tuple(p['spine']);s.sp.br=p['br'];JM['chest']=H@s.sp.at(SPL);JM['neck']=JM['chest']@T(0,-.0,.0)
        hd=p['head'];JM['head']=JM['chest']@T(0,-.01,.045)@R('Z',hd[1]*.35)@R('X',hd[0]*.35)@T(0,0,.035)@R('Z',hd[1]*.65)@R('Y',hd[2])@R('X',hd[0]*.65)
        for q,e in s._tq:JM[q]=H@s.sp.at(q)
        for sd,g in(('L',1),('R',-1)):
            fp=p['foot'+sd];hp=H@V((g*s.lx,0,.0))
            if fp is None:fp=((JM['root']@V((g*(s.lx+.03),0,0))),p['yaw']+g*s.d['gait']['toe'],0.)
            pos,fy,pt=fp;pos=V(pos);FM=T(*pos)@R('Z',fy)@S
            # pitch >0: heel up, turning on the toes; <0: toes up, turning on the heel
            pv=V((0,-.30,0)) if pt>0 else V((0,.16,0));FM=FM@T(*pv)@R('X',pt)@T(*-pv)@T(0,0,AK);ank=FM.translation.copy();kd=R('Z',fy+g*p['knee'+sd])@V((0,-1,0));kd=kd+V((0,0,.0));b=getattr(s,'b'+sd);m=s.solve(hp,ank,kd,0,b,-1);JM['hp'+sd]=m@S;JM['kn'+sd]=m@S@b.end(LT+LS)@T(0,0,LS);KN=(m@S@b.end(LT)).translation;JM['ft'+sd]=FM;e=(JM['hp'+sd]@b.end(LT+LS)).translation;JP['hip'+sd]=np.array(hp);JP['knee'+sd]=np.array(KN);JP['ank'+sd]=np.array(ank);s.slip=(e-ank).length
            a=p['arm'+sd];b=getattr(s,'a'+sd);sh=JM['chest']@T(g*s.sx,.0,-.115+p['shrug']*.09)
            ik=p['ik'+sd]
            if ik is not None:
                tg,pole=ik[:2];w=ik[2] if len(ik)>2 else 1.;b.th=a[3];mf=sh@R('Y',-g*a[1])@R('X',-a[0])@R('Z',-g*a[2])
                hf=(mf@b.end(UA+FA)).translation;tg=hf.lerp(V(tg),w);m=s.solve(sh.translation,tg,JM['chest'].to_3x3()@V(pole),0,b,1)@S
            else:b.th=a[3];m=sh@R('Y',-g*a[1])@R('X',-a[0])@R('Z',-g*a[2])
            JM['sh'+sd]=m;JM['el'+sd]=m@b.end(UA+FA)@T(0,0,FA);w_=p['wr'+sd];JM['wr'+sd]=m@b.end(UA+FA)@R('Z',-g*w_[2])@R('X',-w_[0])@R('Y',-g*w_[1])
        s.p=p;s.dt=dt;s.dyn(dt);return s
    def dyn(s,dt):
        hm=s.JM['head'];pt=np.array(hm@V((0,.35,.35)));hp=np.array(s.JM['hips']@V((0,0,-.3)))
        if s.hsw is None or not dt:s.hs=Spring(2.3,.32);s.ks=Spring(2.6,.45);s.hs(pt,1e-3);s.ks(hp,1e-3);s.hsw=1
        else:s.hs(pt,dt);s.ks(hp,dt)
        g=np.array(hm.to_3x3().inverted()@V((0,0,-1)));g/=np.linalg.norm(g)+1e-9;lag=np.array(hm.to_3x3().inverted()@V(s.hs.x-pt))+np.array(hm.to_3x3().inverted()@V(s.wind*.012));l=np.linalg.norm(lag);lag=lag/(1+l*1.4);s.sway=lag+(g+np.array((0,0,1)))*np.array((.55,.55,.2));s.sway[1]=max(s.sway[1],-.10);lg=np.array(s.JM['hips'].to_3x3().inverted()@V(s.ks.x-hp));s.skw=np.clip(lg*1.1,-.22,.22)
        if dt:[q.step(dt/3,s.wind) for _ in range(3) for q in s.strips]
        elif s.strips:
            for q in s.strips:
                q.reset()
                for _ in range(45):q.step(1/48,s.wind)
        if getattr(s,'tail',0):
            H=s.JM['hips'];t=getattr(s,'tt',0)+(dt or 0);s.tt=t;m=H@T(0,.20,.02)@R('X',.95);w=s.p.get('wag',.35);s.TM=[]
            for i in range(11):s.TM.append(m@T(0,0,-.045));m=m@T(0,0,-.095)@R('X',(-.10 if i<4 else -.32))@R('Y',w*.22*sin(t*3.1-i*.45)+s.skw[0]*.6)
    def apply(s,t=0,wind=None):
        """write the pose into Blender"""
        for n,e in s.J.items():e.matrix_basis=s.JM[n]
        for q,e in s._tq:e.matrix_basis=s.JM[q]
        for o in s.soft+s.skirts+s.strips:o.update()
        if s.hair:s.hair.update(s.sway)
        for sd in('L','R'):
            L,th,g=s.fg[sd];c=s.p['curl'+sd]
            for i,(a,b) in enumerate(L):k=clamp(c+.05*i*(c<.9),-.1,1.15);a.rotation_euler=(0,g*k*1.35,0);b.rotation_euler=(0,g*k*1.6,0)
            th.rotation_euler=(-.55+.35*c,g*c*.9,0)
        if getattr(s,'tail',0):
            for e,m in zip(s.tl,s.TM):e.matrix_basis=m
        s.setface(s.p['face'] or {},t)
    def setface(s,e,t):
        d=s.d['face'];e={**face8.NEUTRAL,**e}
        if not e.get('noblink'):
            c=(t+(sum(map(ord,s.id))%17)*.23)%3.3;bl=0 if c>.24 else ss(0,.07,c)*(1-ss(.12,.24,c));e['eye']*=1-bl
            if e['eyeR'] is not None:e['eyeR']*=1-bl
        a=face8.face(d,e).astype('f4')/255;l=a[...,:3].mean(-1,keepdims=True);a[...,:3]=np.clip(l+(a[...,:3]-l)*1.28,0,1)**1.12
        if d.get('void'):a=a.copy();a[...,3]=0;a=voideyes(d,e)
        # Blender expects scene colours in the image's own space (sRGB): straight copy
        s.img.pixels.foreach_set(a.ravel());s.img.update();s.img.update_tag();[m.node_tree.update_tag() or m.update_tag() for m in bpy.data.materials if m.use_nodes and any(getattr(n,"image",None)==s.img for n in m.node_tree.nodes)]
def voideyes(d,e):
    import skia;S=face8.S;sf=skia.Surface(S,S);cv=sf.getCanvas();cv.clear(0);C=face8.C;o=clamp(e['eye'])
    for q in(-1,1):
        cv.save();cv.translate(S/2+q*150,400);cv.scale(q,1);p=skia.Path();h=34*o+3;p.addPoly([skia.Point(-82,18+h*.5),skia.Point(88,-30-h*.35),skia.Point(96,-16+h*.4),skia.Point(-60,24+h)],True);cv.drawPath(p,face8.P(0x9a5cff,.8,blur=14));cv.drawPath(p,face8.P(0xe6d4ff));cv.restore()
    return sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[::-1].astype('f4')/255
def vmatc(h):
    n='hairC%06x'%h;m=bpy.data.materials.get(n)
    if m:return m
    m=mat('hairC',h,rough=.5);m.name=n;return m
def legfront(ch,p):
    A=np.array(ch.JM['hips']);S2=ch.S**2;loc=lambda v:(v-A[:3,3])@A[:3,:3]/S2;q=loc(p);lim=np.full(q.shape[:-1],-ch.cd/2-.075)
    for n in('L','R'):
        for a,b,r in((ch.JP['hip'+n],ch.JP['knee'+n],.23),(ch.JP['knee'+n],ch.JP['ank'+n],.21)):
            a,b=loc(a),loc(b);t=np.clip((a[2]-q[...,2])/max(1e-3,a[2]-b[2]),0,1);k=(q[...,2]<=a[2]+.05)&(q[...,2]>=b[2]-.12);cy=a[1]+(b[1]-a[1])*t;lim=np.where(k,np.minimum(lim,cy-r),lim)
    q[...,1]=np.minimum(q[...,1],lim);return q@A[:3,:3].T+A[:3,3]
def headpush(ch,p):
    A=np.array(ch.JM['head']);q=(p-A[:3,3])@A[:3,:3]/ch.S**2;k=(q[...,2]>-.1);e=np.maximum(np.abs(q[...,0])/(HW+.08),np.abs(q[...,1]-.03)/(HD+.09));f=np.where(k&(e<1),1/np.maximum(e,.2),1.);q[...,0]*=f;q[...,1]=(q[...,1]-.03)*f+.03;p=q@A[:3,:3].T+A[:3,3];return backpush(.28)(ch,p)
