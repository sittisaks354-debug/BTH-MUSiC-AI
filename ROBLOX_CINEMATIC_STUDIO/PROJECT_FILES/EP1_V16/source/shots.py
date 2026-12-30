"""V15 acting and camera. Sets, cast, order of story and voice lines come from V7 (film9); every pose is re-acted on the jointed bodies."""
from eng import *
A_=lambda who:film7.amp(who)
film7.VOICEOVER={1,2,6}
import edl as EDL15
film7.E=[(e[0],e[1],e[2] if e[0]!='ringc' else [(21,.35-1.1)])+tuple(e[3:]) for e in EDL15.E]   # lips follow the V15 edit list
LK=film9.look
def T(J,x,y,z,n='torso'):return lambda:J[n].matrix_world@V((x,-z,y))
def grip(n,P,z=.80,y=.36,w=.61):
    """parcel against the chest, one palm on each side"""
    P.parent=n['torso'];P.location=(0,-z,y);P.rotation_mode='XYZ';P.rotation_euler=(-.05,0,0);P.scale=(1,1,1)
def boxhands(n,z=.80,y=.36,w=.62):
    hand(n,'L',T(n,w,y+.20,z+.06),(.28,-1,-.35));hand(n,'R',T(n,-w,y+.20,z+.06),(.28,-1,-.35))
def carry(ph,J,s,eye,up=.27,fwd=.05,tilt=0,sc=1.05):
    """phone stands in the palm and faces the point eye(); set after the hands are solved"""
    def tk(t):
        h=J['arm'+s+'H'].matrix_world.translation;e=eye() if callable(eye) else W(*eye);f=(e-h);f.normalize();u=V((0,0,1));r=u.cross(f).normalized();u=f.cross(r).normalized();r2=(r*math.cos(tilt)+u*math.sin(tilt));u=f.cross(r2).normalized();M=Matrix((r2,-f*-1,u)).transposed()
        M=Matrix((r2,-f,u)).transposed();p=h+u*up+f*fwd;ph.parent=None;ph.rotation_mode='QUATERNION';ph.matrix_world=Matrix.Translation(p)@M.to_4x4()@Matrix.Diagonal((sc,sc,sc,1));bpy.context.view_layer.update()
    LATE.append(tk)
HEAD=lambda J,x=0,y=.4,z=.5:T(J,x,y,z,'head')
MOM=lambda:phoneobj(screen('mom6','แม่'))
def dropset(n,box,seed=5,sz=.03):
    R=random.Random(seed);m=_rm('drp',0xffffff,.02,trans=1);return [tball(sz*R.uniform(.6,1.3),R.uniform(*box[0]),R.uniform(*box[1]),R.uniform(*box[2]),m,None,(1,2.6,1)) for _ in range(n)]
# ------------------------------------------------------------------ 1 falling (cold open) and its pay-off
def fallset(key=200):
    env('rooftop_59f',.22,1,RC,cam=.06);wetness(1);n=person(OUT['nt']);ph=MOM();wl=pbr('fbw','worn_brick_wall',2.6,val=.7);wn=[_rm('fwn%d'%i,c,.3,emit=e) for i,(c,e) in enumerate(((0xffb35a,3.4),(0x0a0f18,.1),(0x8ec4ff,1.8),(0xffcf80,2.0)))];st=pbr('rcp','concrete_wall_006',2,wet=.6,val=.8,world=1);G=empty();tb(1,90,26,wl,-4.6,-30,-6,0,G)
    for f_ in range(26):
        for i in range(6):z=-16+i*3.6;y=12-f_*3.3;tb(.1,1.8,1.6,wn[(f_*7+i*3)%4],-4.08,y,z,.01,G);tb(.4,.16,2.1,st,-4.0,y-1.05,z,.02,G);tb(.3,.14,1.9,st,-4.0,y+1.0,z,.02,G)
        tb(.3,.3,26,st,-4.02,12-f_*3.3+1.6,-6,.02,G)
    bokeh(760,((-30,70),(-78,-62),(-60,50)),e=22,r=(.14,.45));bokeh(320,((8,46),(-60,-14),(-44,30)),8,e=15,r=(.14,.3));rl((3.5,5.5,-3),(0,0,0),1000,(.5,.7,1),1);rl((3,-3,1),(0,0,0),620,(1,.5,.22),1.4);rl((-1.6,5.5,-.5),(.1,.4,-2.3),key,(1,.88,.78),1.6);g=rl((0,0,0),(0,0,1),40,(.75,.85,1),.4);tr=dropset(60,((-2.6,2.6),(0,1),(-5,2)))
    def base(t,sp=19):
        G.location.z=t*sp
        for i,o in enumerate(tr):o.location.z=((rnd(i+3)*9+t*(5+rnd(i)*3))%10)-3
    return n,ph,g,base
def flail(n,t,q):
    """body thrown open by the wind: every joint streams on its own beat"""
    rot(n['root'],-PI/2+.12*sin(t*1.3),0,.15+t*.12);pose(n,armR=(-2.0+sin(t*3.6)*.45,0,-.85+.2*sin(t*2.7)),elR=-.75+.5*sin(t*5.1),wrR=.3*sin(t*6),armL=(-1.7,0,.4),elL=-.5,legL=(-.95+sin(t*4.2)*.5,0,.2),knL=1.15+.5*sin(t*4.2+.8),legR=(-.45-sin(t*4.2)*.5,0,-.2),knR=.85-.5*sin(t*4.2+.8),anL=.35,anR=.4+.2*sin(t*5),head=(.05+.16*q,.35*q,.1),torso=(.08*sin(t*2),.1*sin(t*1.5),.08*sin(t*1.7)))
@shot(3.75)
def hook():
    n,ph,g,base=fallset()
    def f(t,u):
        base(t);q=ss(.5,1.5,t);use(n,.2,0,.1);flail(n,t,q);r=ss(1.0,2.2,t);P=(1.05+.10*sin(t*2)-.1*r-.34*ss(2.5,3.6,t),2.35-.25*r+.12*sin(t*2.6),-1.62-.2*r);pos(ph,*P);rot(ph,-PI/2+.16+.07*sin(t*1.8),.10*sin(t*1.4),.12+.13*sin(t*1.1));ph.scale=(1.45,)*3
        hand(n,'L',(P[0]-.22-.20*sin(t*7)*.3,P[1]-.75+.32*r,P[2]-.18),(1,.2,.3),k=ss(.5,1.3,t));aim(g,(P[0]-.1,P[1]-.1,P[2]),(.2,.3,-2.3));fc(n,'นที',eye=1.2,brow=-1.1,wet=1,smile=-.7,mouth=.35*bump(.2,1.3,t)+.2*bump(2.2,3.4,t),lx=.8*q,ly=-.3*q,nob=1)
        LK((1.7-u*.5,7.9-u*1.5,-.7-u*.35),(-.05,.5,-2.0),41,.25-u*.42,(0,0,-1),(.45,1.25,-2.2),3.2)
    return f
@shot(3.42)
def fall():
    n,ph,g,base=fallset(150)
    def f(t,u):
        base(t+2,23);q=1;use(n,.2,0,.1);flail(n,t+1.3,q);r=ss(.3,1.5,t);s=ss(1.9,3.2,t);P=(.80+.10*s,1.75+2.6*s**2+.06*sin(t*3),-1.70-.2*s);pos(ph,*P);rot(ph,-PI/2+.5+.5*s,.2*sin(t*1.4),.45+.8*s);ph.scale=(1.15,)*3
        hand(n,'L',(P[0]-.12+.02*sin(t*24),min(1.55,P[1]-.42)+.02*sin(t*21),P[2]-.12),(1,.2,.3),k=ss(.0,.6,t));aim(g,P,(.2,.5,-2.4));fc(n,'นที',eye=1.05-.35*ss(2.3,3.0,t),brow=-1.15,wet=1,smile=-.6+.8*ss(2.2,2.9,t),nob=1,lx=.6-.6*s,ly=-.2)
        def cam(_):
            h=n['head'].matrix_world@V((0,-.35,.45));x,y,z=h.x,h.z,-h.y;c=ss(1.2,3.1,t);LK((x+.55+.3*c,y+5.6-2.6*c,z+1.9-.7*c),(x+.62-.42*c,y,z+.55-.35*c),40,.32-u*.62,(0,0,-1),(x,y,z),1.6)
        LATE[:]=[cam];g.data.energy=13
    return f
# ------------------------------------------------------------------ 2 the delivery boy
def rider15(x0,v,box_):
    sc,W_=film.scooter();n=person(OUT['ride']);wetness(1);P=parcel()[0] if box_ else None
    def g(t,lean=0):
        x=x0+t*v;b=sin(t*22)*.012;pos(sc,x,b,0);sc.rotation_mode='XYZ';sc.rotation_euler=(lean,0,PI/2)
        for w in W_:w.rotation_euler=(t*v*2.4,0,0)
        use(n,x-.30,.30+sin(t*22+1)*.02+.03*bump(.2,.6,t%1.7),0,PI/2);pose(n,torso=(.26,0,lean*.6),head=(-.14,0,-lean*.5));sm=lambda x_,y,z:(lambda:sc.matrix_world@V((x_,-z,y)))
        hand(n,'L',sm(.50,1.76,.76),(.9,-.5,-.2));hand(n,'R',sm(-.50,1.76,.76),(.9,-.5,-.2))
        for s,q in(('L',1),('R',-1)):foot(n,s,sm(q*.27,.57,.12),PI/2)
        if P:pos(P,x-1.62,1.26+b,0);rot(P,0,PI/2,0);P.scale=(.7,)*3
        return x
    return n,g,sc
@shot(3.33)
def ride():
    wetness(1);env('rained-street',.8,1.2,cam=1.0);film.street(0);n,g,sc=rider15(-14,3.6,0);k=rl((0,0,0),(0,0,1),620,(.5,.7,1),1.2);w=rl((0,0,0),(0,0,1),800,(1,.55,.26),1.2);bokeh(110,((-60,-20),(3,14),(-9,9)),e=30);h=rl((0,0,0),(0,0,1),320,(1,.9,.7),.25);C=blocky.Cubes(26,1.6,1.2,(0xbfe0ff,0xffe0a0),3,.022,3)
    def f(t,u):
        l=.07*sin(t*1.7-.4);x=g(t,l);pos(C.o,0,0,0) if hasattr(C,'o') else None;C.tick(t*2.2,x-1.4,.1,0,1.4);n['head'].rotation_euler[1]+=-.35*bump(1.1,2.3,t);n['head'].rotation_euler[0]+=-.12*bump(1.9,2.9,t);fc(n,smile=.4+.6*ss(1.7,2.5,t),brow=-.45,lx=-.2-.5*bump(1.1,2.3,t),eye=lerp(1,.95,u));aim(k,(x-2.5,4.4,3.6),(x,2,0));aim(w,(x+3.6,3.2,-3.4),(x,2,0));aim(h,(x+1.4,1.3,0),(x+7,.2,0))
        LK((x+6.2-u*2.4,.5+u*.85,2.9-u*1.1),(x+.05,2.0,.1),38,.06-u*.07,focus=(x,2.5,.2),f=1.6)
    return f
@shot(1.92)
def ride2():
    wetness(1);env('rained-street',1.0,1.2,cam=1.2);L=film.street(0);wetroad()
    for o in bpy.data.objects:
        if o.type=='MESH' and o.matrix_basis.translation.y<-3.2 and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('pole','lm'):o.hide_render=True
    n,g,sc=rider15(-30,7.5,1);k=rl((0,0,0),(0,0,1),1700,(.5,.7,1),1.4);b2=rl((0,0,0),(0,0,1),620,(1,.65,.35),1);h=rl((0,0,0),(0,0,1),1100,(1,.9,.7),.3)
    def f(t,u):
        z=.5*sin(t*2.4);x=g(t,.12*cos(t*2.4));aim(b2,(x-3,5,2.6),(x,1,0));aim(k,(x+4,7,-3),(x,1,0));aim(h,(x+1.4,1.4,0),(x+8,0,0));LK((x+4.6-u*3.4,1.15+u*.75,6.4-u*.9),(x+.45-.35*u,1.95,-.6),40,.05-.09*u,focus=(x,2.2,.2),f=2.4)
        for lx,b,l in L:on=abs(lx-x)<16;b['Emission Strength'].default_value=16 if on else 3;l.data.energy=460 if on else 80
    return f
# ------------------------------------------------------------------ 3 the shop steps and the kitchen: one phone call
def sitdown(n,yaw=0,sw=0,x=0):
    """on the crate bench, both soles on the shop step"""
    use(n,x,-.2,-.42,yaw);pose(n)
    for s,q in(('R',-1),('L',1)):foot(n,s,(x+q*.27+.20*math.sin(yaw),.32,.18),yaw*.6+q*.12,0)
def shop15(ph_=1):
    n,K_=shopset();K_.data.energy=520;rl((4.2,3.6,5.5),(0,2,0),260,(1,.78,.52),1.6);ph=MOM() if ph_ else None;return n,K_,ph
def fg():tb(.5,7,.5,_rm('fgp',0x08090c,.6),-3.3,2,8.6,.05)
@shot(1.67)
def shopw():
    n,K_,ph=shop15();rl((5,6,-5),(0,2,0),700,(.5,.65,1),1);fg();carry(ph,n,'R',HEAD(n,.0,.5,.6))
    def f(t,u):
        sitdown(n,.1);q=ss(.3,.85,t);pose(n,torso=(.16-.14*q,0,0),head=(.38-.3*q,-.22*q,0),elL=-.9,armL=(-.35,0,-.1))
        for s,z in(('R',-1),('L',1)):foot(n,s,(z*.27,.32,.18),z*.12)
        hand(n,'R',lerp3((-.5,1.12,.45),(-.66,1.86,.80),q),(.9,-.8,0),wr=(.15,1,.35));hand(n,'L',(.38,1.12,.2),(1,-.3,-.3));fc(n,eye=lerp(.7,1.15,q),smile=-.3+1.1*q,lx=-.3,ly=.5);LK((-1.9+u*1.5,1.75,8.9-u*1.7),(.02,2.12,-1),36,.02-u*.03,focus=(0,2.4,0),f=1.8)
    return f
def kit15():
    S=kit();rl((2.8,3.6,5.2),(0,2.2,.5),300,(1,.86,.68),1.5);rl((-3.6,3.2,3.4),(0,2.2,.4),220,(1,.72,.45),1);m=person(OUT['mom']);b2=_rm('band',0xf4efe4,.9)
    for s in'LR':box((.5,.52,.1),(0,0,-.12),b2,m['wr'+s],.02) if s=='R' else None
    return S,m
@shot(2.42)
def mom1():
    S,m=kit15();sp=ttube([(0,0,0),(0,1.05,0)],1,pbr('sp','wood_table_worn',1),None,.055);tball(.12,0,1.05,0,pbr('sp',0,0),sp,(1,.5,1));ph=phoneobj(screen('nt6','นที'));carry(ph,m,'R',HEAD(m,-.2,.45,.7),tilt=.15);st=[]
    def spoon(t):
        h=m['armLH'].matrix_world.translation+V((0,0,.05));e=W(.62+.2*cos(t*4.2),1.62,1.3+.14*sin(t*4.2));d=(e-h);sp.location=h-d.normalized()*.12;sp.rotation_mode='QUATERNION';sp.rotation_quaternion=V((0,0,1)).rotation_difference(d)
    LATE.append(spoon)
    def f(t,u):
        steam(S,t);a=A_('แม่');use(m,.0,-.1,.05,.35);q=ss(.1,.6,t);w=ss(1.3,1.8,t);pose(m,torso=(.08,.0,.04*sin(t*2)),head=(.16-.14*q+.1*a,-.25*q+.1*w,.1*q+.06*sin(t*3)));stand(m,0,.05,.35,y=0)
        hand(m,'L',(.84+.10*cos(t*4.2),1.90,.74+.08*sin(t*4.2)),(1,-.9,-.4));hand(m,'R',(-.62,1.90+.02*sin(t*3),.60),(.9,-.9,0),wr=(0,1,.2));fc(m,'แม่',.6,smile=.5+.6*q,brow=-.35,eye=1,lx=-.35,ly=.15)
        for i,o in enumerate(st):y=(t*.5+i/12)%1;pos(o,.62+.25*sin(i*2+t)*(.4+y),1.85+y*1.3,1.4+.1*cos(i));k=.6+1.3*y;o.scale=(k,k,k*(1-y)+.001)
        LK((2.7-u*.6,2.15+u*.1,5.6-u*.5),(.12,2.2,.5),34,.02,focus=(.05,2.7,.4),f=1.6)
    return f
@shot(3.25)
def eat():
    n,K_,ph=shop15();carry(ph,n,'R',HEAD(n,.0,.5,.6))
    def f(t,u):
        sitdown(n,.22);g=ss(2.5,2.68,t);pat=abs(sin(max(0,t-.75)*7.0))*(.75<t<2.4);pose(n,torso=(-.10*bump(.7,1.9,t)+.16*g+.05*pat*(1-g),.02*sin(t*34)*g,.05*sin(t*2)),head=(-.16*bump(.2,1.2,t)+.16*g,-.14+.3*g,.10*sin(t*3)*(1-g)))
        for s,z in(('R',-1),('L',1)):foot(n,s,(z*.27+.04,.32,.18),z*.12+.1,-.22*abs(sin(t*4))*(z>0)*(1-g))
        hand(n,'R',(-.46,2.02+.03*sin(t*3),.60),(.9,-.8,0),wr=(.1,1,.3));hand(n,'L',T(n,.12+.10*(1-g),.50+.02*g,.44+(.30*pat)*(1-g)),(1,-.5,-.6),wr=lambda:V((-.8,-.3,0)))
        fc(n,'นที',.3,**(dict(smile=-.45,brow=-1,browY=.4,eye=1.22,lx=.9,ly=.7) if t>2.55 else dict(smile=1.2,brow=-.35,browY=.35,eye=.92 if t<2.1 else .2,lx=-.35)));LK((2.2-u*.5,1.75+u*.1,5.2-u*.45),(.02,2.15,-.3),38,-.03,focus=(.05,2.55,.1),f=1.4) if t<2.5 else LK((.95-(u-.77)*.4,2.25,3.7-(u-.77)*.8),(.03,2.32,-.1),32,.03,focus=(.05,2.55,.1),f=1.3)
    return f
@shot(3.42)
def mom2():
    S,m=kit15();cols=(0xd8dfe8,0x7f9cc0,0xd98a70,0xeadfc4);bk=pbr('bask','weathered_brown_planks',.7);ttube([(-1.7,1.3,1.25),(-1.7,1.75,1.25)],[.8,1],bk,None,.5)
    for i in range(8):tb(.74,.09,.56,pbr('lin%d'%(i%4),'rough_linen',.6,cols[i%4],nor=2),-1.7+rnd(i)*.1-.05,1.76+i*.088,1.25+rnd(i+4)*.1-.05,.03,ry=rnd(i)*.4-.2)
    cl=pbr('lin1',0,0);tb(.50,.07,.60,cl,.02,1.34,1.25,.02);fl_=empty();pos(fl_,-.23,1.385,1.25);tb(.46,.06,.56,cl,.23,0,0,.02,fl_);ph=phoneobj(screen('nt6','นที'));pos(ph,.78,1.66,1.95);rot(ph,-.3,PI-.35,0);tb(.34,.2,.1,_rm('phst',0x8a5a34,.7),.78,1.36,2.0,.02)
    def f(t,u):
        steam(S,t);a=A_('แม่');d=ss(2.2,2.7,t);q=ss(.15,.80,t);use(m,-.05,-.1,.12,-.05);pose(m,torso=(.06,0,.03*sin(t*1.4)),head=(.06+.10*a+.34*d,-.12+.16*sin(t*1.5)-.05*d,.05*sin(t*1.7)+.08*d));stand(m,-.05,.12,-.05);A=PI*q;rot(fl_,0,0,A);fl_.scale=(1,1,1);ex,ey=-.23+.46*cos(A),1.40+.24*sin(A)
        lp=lambda a_,b_,k:tuple(i+(j-i)*k for i,j in zip(a_,b_));e=ss(1.35,1.8,t);R0=lp((ex+.14,ey+.04,1.22),(.02,1.46,1.20),e);hand(m,'L',lp(R0,(.14,1.62,.80),d),(1,-.5,-.4),k=ss(0,.2,t+.2));hand(m,'R',lp((-.56,1.46,1.16),(-.16,1.60,.92),d),(1,-.6,-.4))
        fc(m,'แม่',.6,smile=1.0-1.2*d,brow=-.35-.55*d,eye=lerp(1,.75,d),lx=-.35+.3*d,ly=.35+.5*d);LK((-1.5+u*.5,3.25,5.5-u*.9),(-.02,2.12,.35),34,-.02,focus=(-.05,2.7,.4),f=1.6) if t<2.05 else LK((-.95+u*.3,2.85,3.7-u*.35),(-.03,2.20,.45),36,.03,focus=(-.05,2.35,.7),f=1.7)
    return f
@shot(4.0)
def sad():
    n,K_,ph=shop15();carry(ph,n,'R',HEAD(n,.0,.5,.6));rl((-.7,1.9,1.6),(0,2.5,0),42,(.5,.74,1),.35);K_.data.energy=300;rl((3,3.4,-1),(0,2.6,0),260,(1,.6,.3),.6);dr=[]
    def f(t,u):
        for i,o in enumerate(dr):o.location.z=4.3-((t*1.3+rnd(i)*3)%1.6)**2*2.2
        sitdown(n,-.2);w=ss(1.35,1.7,t)*(1-ss(2.35,2.75,t));q=ss(2.6,3.2,t);wp=.10*sin((t-1.5)*9)*w;pose(n,torso=(.20-.18*q,0,0),head=(.36-.18*w-.34*q,.12-.22*q,.08-.10*q+.05*wp))
        for s,z in(('R',-1),('L',1)):foot(n,s,(z*.27-.04,.32,.18),z*.12-.1)
        hand(n,'R',lerp3((-.52,1.22,.55),(-.60,1.34,.58),q),(.9,-.8,0),wr=(.1,1,.3))
        g_=n['head'];hand(n,'L',lambda:(n['torso'].matrix_world@V((.42,-.42,.18))).lerp(g_.matrix_world@V((.34+wp,-.74,.30)),w),(1,-.4,.1),wr=lambda:V((-1,-.1,.15)) if w>.5 else V((-.6,-.8,0)))
        fc(n,smile=-.55+1.25*q,brow=-1.05+.4*q,eye=.8 if t<1.45 else (.2 if t<2.45 else lerp(.7,1.05,q)),lx=-.35+.3*q,ly=.8-.9*q,wet=t>.8,nob=0);LK((-1.7+u*.7,2.1+u*.12,5.0-u*.6),(.03,2.18,-.2),32,-.03,focus=(0,2.6,.15),f=1.4) if t<2.45 else LK((1.15-u*.5,2.35,3.7-u*.3),(.02,2.36,-.1),31,.02,focus=(0,2.6,.15),f=1.2)
    return f
# ------------------------------------------------------------------ 4 the friend with the parcel (face to face this time)
def kanin():
    n,K_,_=shop15(0);k=person(OUT['kan']);P,op=parcel();rl((5.5,4.2,1.0),(1.5,2.2,1.2),420,(.55,.72,1),1);rl((-1.5,3.8,5.5),(1.4,2.2,1.2),260,(1,.82,.6),1.4);return n,k,P,op
def boxk(k,P,z=.74,y=.30,rx=0):
    P.parent=k['torso'];P.location=(0,-z,y);P.rotation_mode='XYZ';P.rotation_euler=(rx,0,0);P.scale=(1,)*3
KX,KZ,KY=1.12,1.62,-1.30
@shot(3.5)
def kan1():
    n,k,P,op=kanin();ph=phoneobj();carry(ph,n,'R',HEAD(n,.0,.4,.6))
    def f(t,u):
        a=A_('กันต์');NX=-.62;sitdown(n,.30,x=NX);h=ss(.45,.9,t);pose(n,torso=(.14-.12*h,.22*h,0),head=(.30-.36*h,.42*h,.04*sin(t*2)))
        for s,z in(('R',-1),('L',1)):foot(n,s,(NX+z*.27+.05,.32,.18),z*.12+.2)
        hand(n,'R',lerp3((NX-.36,1.70,.55),(NX-.42,1.25,.45),h),(.7,-.9,0),wr=(.1,1,.3));hand(n,'L',lerp3((NX+.36,1.12,.25),(NX+.45,1.25,.50),h),(.8,-.6,-.3));fc(n,eye=lerp(.85,1.15,h),smile=-.2+1.1*h,browY=.8*h,brow=-.3,lx=.8*h,ly=.1)
        D_=1.5;d=D_*ss(-.35,1.3,t);x0,z0=KX-D_*math.sin(KY),KZ-D_*math.cos(KY);st=ss(1.2,1.6,t);use(k,0,0,0,KY);pose(k,torso=(.03+.05*a,.38*st+.12*(1-st),0),head=(.02+.08*a,.22*st+.10*sin(t*2),.10*sin(t*2.4)))
        if t<1.3:walk(k,x0,z0,KY,d,arms=0)
        else:pos(k['root'],KX,-.035+.02*sin(t*5)*a,KZ);stand(k,KX,KZ,KY,lead=.16)
        lift_=bump(2.0,3.2,t)*.12;boxk(k,P,.74,.30+lift_);hand(k,'R',T(k,-.60,.46+lift_,.80),(.28,-1,-.35));wv=ss(.15,.45,t)*(1-ss(1.3,1.6,t));tap=.12*abs(sin((t-1.9)*8))*(1.9<t<3.1)
        hand(k,'L',lambda:(k['torso'].matrix_world@V((.60,-.80,.50+lift_+tap))).lerp(k['torso'].matrix_world@V((1.12+.16*sin(t*13),-.30,1.62)),wv),(.8,-.7,-.2))
        fc(k,'กันต์',2,smile=1.1,brow=-.2,browY=.3+.5*bump(1.9,3.2,t),lx=-.45,ly=.05)
        if t<1.9:LK((.75-u*.4,1.7+u*.1,9.0-u*.6),(.22,1.78,.4),40,.02,focus=(.6,2.3,1.2),f=3)
        else:LK((-.35+(u-.54)*.5,2.05,6.0-(u-.54)*.8),(.72,2.05,1.4),33,-.03,focus=(KX,2.6,KZ+.2),f=1.6)
    return f
@shot(2.92)
def jump():
    n,k,P,op=kanin();ph=phoneobj();carry(ph,n,'R',HEAD(n,.0,.4,.6))
    def f(t,u):
        NX=-.72;use(k,KX,-.03,KZ,KY);sq=bump(.35,.9,t);pose(k,torso=(-.10*sq,.25,0),head=(-.12*sq-.08,.10+.05*sin(t*3),.05));stand(k,KX,KZ,KY,lead=.16);boxk(k,P);boxh2(k)
        fc(k,smile=1.0-.5*ss(1.6,2.4,t),brow=-.3,browY=.5*sq,eye=1.05,lx=-.4)
        j=ss(.12,.34,t);z=lerp(-.42,.55,ss(.12,.5,t));y=lerp(-.2,.30,j)+.62*math.sin(clamp((t-.16)/.5)*PI);sp=ss(1.35,1.65,t);use(n,NX,y-.03-.10*bump(.0,.2,t)-.14*bump(.62,.95,t),z,.30)
        pose(n,torso=(.38*bump(-.1,.22,t)+.22*bump(.62,.98,t)-.10*sp,.10*sin(t*9)*sp,.05*sin(t*5)*sp),head=(-.18*j+.05*sp,.32*ss(.9,1.3,t),.10*sin(t*6)*sp),legL=(-.9*(1-j)-.5*bump(.18,.62,t),0,.1),knL=1.2*bump(.12,.62,t)+.6*(1-j),legR=(-.9*(1-j)-.2*bump(.18,.62,t),0,-.1),knR=.9*bump(.12,.62,t)+.6*(1-j))
        if t<.16 or t>.66:
            for s,q in(('R',-1),('L',1)):foot(n,s,(NX+q*(.27 if t<.2 else .33),.32,.18 if t<.16 else .57),q*.12+.25)
        up=ss(.10,.32,t)*(1-ss(1.05,1.35,t));w=.10*sin(t*11)*sp
        def hp(q):
            M=n['torso'].matrix_world;return (M@V((q*.62,-.55,.45))).lerp(M@V((q*.95,-.20,1.85)),up).lerp(M@V((q*1.42,-.55,.95+w*q)),sp)
        hand(n,'R',lambda:hp(-1),(.7,-1,0));hand(n,'L',lambda:hp(1),(.7,-1,0))
        fc(n,'นที',eye=1.38-.2*sp,browY=1.4-.5*sp,brow=-.25,smile=.8,nob=1,lx=.5*ss(.9,1.3,t));LK((-1.2+u*.7,1.25+u*.2,9.0-u*.7),(-.04,1.95+.25*bump(.1,.75,t),.4),42,-.04,focus=(-.6,2.7,.9),f=3)
    return f
def boxh2(k):hand(k,'L',T(k,.60,.46,.80),(.28,-1,-.35));hand(k,'R',T(k,-.60,.46,.80),(.28,-1,-.35))
@shot(2.75)
def kan2():
    """he hands it over smiling, then looks away from นที: only we see his face fall"""
    n,k,P,op=kanin()
    def f(t,u):
        a=A_('กันต์');q=ss(1.35,1.85,t);g=ss(.1,.7,t);bk=.12*bump(.85,1.45,t);x,z,yw=1.10,1.62,-1.15;use(k,x,-.03,z,yw);pose(k,torso=(.10*g+.04*a-.03*q,.10+.20*q,.02*sin(t*2)),head=(.03+.06*a+.02*q,.10+.62*q,.03-.03*q));stand(k,x,z,yw,lead=.14);y=.72+.26*g-bk;boxk(k,P,y,.36);hand(k,'L',T(k,.60,.52,y-.02),(.28,-1,-.35));hand(k,'R',T(k,-.60,.52,y-.02),(.28,-1,-.35))
        fc(k,'กันต์',2,smile=.5-1.3*q,brow=-.6-.45*q,eye=1-.25*q,lx=-.5+.7*q,ly=.5*q)
        r=ss(.40,.95,t);nx,nz=-.86,1.50;use(n,nx,-.03,nz,1.22);pose(n,torso=(.06+.16*r,-.10,0),head=(.10+.10*r,-.18+.05*sin(t*2),.05*sin(t*3)));stand(n,nx,nz,1.22,lead=.16);B=lambda x_,y_,z_:P.matrix_world@V((x_,y_,z_))
        hand(n,'R',lambda:(n['torso'].matrix_world@V((-.66,-.45,.2))).lerp(B(.30,-.46,.16),r),(.3,-1,-.3));hand(n,'L',lambda:(n['torso'].matrix_world@V((.66,-.45,.2))).lerp(B(-.30,-.46,.16),r),(.3,-1,-.3));fc(n,smile=.9,brow=-.3,browY=.4,lx=.4,ly=.5)
        if t<1.3:LK((.55-u*.4,2.0,7.6-u*.7),(.16,1.92,1.4),38,.02,focus=(.8,2.4,1.7),f=2.6)
        else:LK((.10+(u-.47)*.3,2.45,5.9-(u-.47)*.9),(1.02,2.38,1.6),30,-.02,focus=(1.1,2.65,1.8),f=1.3)
    return f
# ------------------------------------------------------------------ 5 the dead hotel and its roof
@shot(3.83)
def tower():
    wetness(1);env('rooftop_59f',.22,2.6,RC,cam=.18);film7.SID='tower';g=film.s15();clean(['faint']);wetroad();[o.data.__setattr__('energy',o.data.energy*.8) for o in bpy.data.objects if o.type=='LIGHT'];nn=perf.CH[-1];nn['_ik']=[]
    ir=pbr('rir','green_metal_rust',1.2,wet=.4);cp=pbr('rcp','concrete_wall_006',2,wet=.6,val=.65,world=1)
    for k in range(5):tb(9.1,.22,.5,cp,0,5.35+k*2.45,-2.85,.03)
    for q in(-1,1):tb(.6,24,.5,cp,q*4.25,12,-2.8,.04)
    def dr(im,d,f):
        d.rectangle([0,0,420,1500],fill='#08060c');d.rectangle([12,12,408,1488],outline='#36d2ff',width=10)
        for i,w in enumerate(('โรง','แรม','จัน','ทรา')):
            b=d.textbbox((0,0),w,font=f(190));d.text(((420-b[2]-b[0])/2,60+i*350),w,font=f(190),fill='#ff3f7a',stroke_width=2,stroke_fill='#ff9ab8')
    tb(2.3,8.0,.4,ir,2.75,11.2,-1.9,.03);card(2.1,7.5,painted('neonv',420,1500,dr,emit=3.0),2.75,11.2,-1.67);[tb(.12,.12,1.2,ir,2.75+q,y,-2.4,.01) for q in(-.8,.8) for y in(8,11.2,14.4)]
    N=[rl((2.6,11,-1.0),(-1.5,5,-2.6),1300,(1,.16,.36),6,2),rl((2.0,7.5,-.8),(.2,0,3.4),900,(1,.2,.42),2),rl((2.9,15,-1),(0,12,-3),420,(.15,.65,1),4,1)];wl=rl((-1.7,9.2,-2.6),(-1.7,8.6,2),60,(1,.72,.38),1);win=tb(1.1,1.55,.06,_rm('winlit',0xffb35a,.4,emit=4.5),-1.7,9.15,-2.87,.01)
    fz=rl((3,20,9),(0,0,3),0,(.75,.85,1),5);rl((-4,3,9.5),(.35,1.6,4.6),800,(.55,.72,1),1);rl((4,3.2,8.5),(-.3,1.8,4.6),340,(1,.7,.45),1);B0=[l.data.energy for l in N];P,_=parcel();grip(nn,P)
    def f(t,u):
        g(t,u);nn['_ik']=[];fz.data.energy=9000*fl9();k=.3 if t<.35 or .5<t<.62 else 1
        for l,e in zip(N,B0):l.data.energy=e*k
        hide(win,t<2.0);wl.data.energy=60*(t>=2.0);use(nn,0,0,0,PI-.25);r=ss(.9,1.4,t);j=bump(2.0,2.45,t);pose(nn,head=(-.12-.42*r,.14*sin(t*2)*(1-r),0),torso=(-.05-.10*r-.10*j,0,0));yaw=PI-.18
        if t<1.3:walk(nn,-.55,6.5,yaw,1.5*ss(-.5,1.3,t),arms=0)
        else:pos(nn['root'],-.55+math.sin(yaw)*1.5,-.03,6.5+math.cos(yaw)*1.5);stand(nn,-.55+math.sin(yaw)*1.5,6.5+math.cos(yaw)*1.5+.10*j,yaw,lead=.12)
        boxhands(nn);fc(nn,'นที',brow=-.8,browY=.6,eye=1.2);LK((-1.7+u*.35,.6,10.0-u*.5),(.35,4.6+u*1.6,-1.5),62,.05-u*.03,focus=(-.35,2.6,4.8),f=5)
    return f
def roof15(fill=420):
    S=roof9();bpy.context.scene.world.node_tree.nodes['Background'];env('rooftop_59f',.17,3.6,RC,cam=.10);S['moon'].data.energy=1000;rl((3.5,5,7),(0,1,-3),fill,(1,.72,.5),4);return S
def nb15():
    n=person(OUT['nt']);P,op=parcel();grip(n,P);return n,P,op
@shot(2.92)
def door():
    S=roof15();n,P,_=nb15();rl((2.5,3.4,4.5),(-2.5,2,-3),950,(.6,.74,1),1.4)
    def f(t,u):
        S['tick'](t);rot(S['door'],0,-1.75*ss(-.9,.15,t),0);w=ss(-.9,1.6,t);s=sin(ss(1.45,2.9,t)*PI*1.5);d=4.2*w;yaw=PI/2-.12;use(n,0,0,0,yaw);pose(n,torso=(0,.16*s,0),head=(-.05,s*.75,.05*s))
        if t<1.6:walk(n,-5.9,-3.8,yaw,d,arms=0,head=.6)
        else:
            x,z=-5.9+4.2*math.sin(yaw),-3.8+4.2*math.cos(yaw);pos(n['root'],x+.05*s,-.035,z);stand(n,x,z,yaw,lead=.14)
        boxhands(n);fc(n,'นที',brow=-.6,smile=.2 if t<1.5 else -.3,lx=s*.8,eye=1.1);x=n['root'].location.x;LK((3.0-u*1.0,1.15+u*.35,2.6-u*.3),(-1.75+u*.9,2.2,-4.0),47,.03,focus=(x,2.5,-3.2),f=2.8)
    return f
@shot(2.75)
def label():
    S=roof15();n,P,op=nb15();rl((-3.5,4.2,-3.8),(0,2.2,-.6),760,(.5,.7,1),1.2);rl((2.4,1.6,2.8),(0,2.2,-.4),170,(1,.75,.55),.9)
    def f(t,u):
        S['tick'](t);q=ss(.55,1.15,t);li=ss(.1,.6,t)*(1-ss(.75,1.25,t));x,z=.6,-1.4;use(n,x,-.03-.03*q,z-.06*q,-.18);pose(n,torso=(.12-.16*q,0,.02*sin(t*22)*q),head=(.48-.30*q,.05+.04*sin(t*26)*q,.10*q));stand(n,x,z,-.18,lead=.08);P.location=(0,-.80,.32+.08*li);P.rotation_euler=(-.05-.42*li,0,0);hand(n,'L',T(n,.62,.44+.08*li,.86),(.28,-1,-.35));hand(n,'R',T(n,-.62,.44+.08*li,.86),(.28,-1,-.35))
        fc(n,'นที',eye=lerp(.95,1.36,q),brow=-.8,browY=1.1*q,smile=-.75,ly=1-.75*q,nob=1);LK((-.75+u*.45,1.45+u*1.15,3.9-u*.55),(.55,2.05+u*.16,-1.2),35,.06-u*.04,focus=(.6,lerp(1.9,2.65,q),-.7),f=1.6)
    return f
@shot(2.0)
def open():
    S=roof15();n,P,op=nb15();rl((-3.5,4.2,-3.8),(0,2.2,-.6),760,(.5,.7,1),1.2);rl((3,2,2.4),(.6,2.3,-1.2),120,(1,.72,.5),.9);g=rl((0,0,0),(0,1,0),0,(.12,.5,1),.5);M_=magic(.42);M_.parent=P;pos(M_,0,.60,0);C=blocky.Cubes(70,.5,2.0,(0x7fd8ff,0x4a90ff,0xffffff),3,.032,6);R=blocky.Ribbons(5,1.6,4,[0x2a90ff,0x40c8ff,0x7a40ff])
    def f(t,u):
        S['tick'](t);o=ss(.12,.5,t);q=ss(.35,.8,t);x,z=.6,-1.4;b=ss(.4,.72,t)*(1-.35*ss(1.1,1.7,t));use(n,x,-.03-.05*b,z-.16*ss(.4,.8,t),-.18);pose(n,torso=(.10-.34*b,0,.015*sin(t*30)*q),head=(.42-.18*q-.25*b,.05,0));stand(n,x,z,-.18,lead=.16);boxhands(n);op(o);fc(n,eye=lerp(1,1.38,q),brow=-.9,browY=q,smile=-.7,mouth=.45*bump(.45,1.6,t),ly=.45,nob=1)
        pos(g,.75,1.85,-.25);g.rotation_euler=(V((.55,1.3,3.0))-g.location).to_track_quat('-Z','Y').to_euler();g.data.energy=44*q;s=max(.001,q*(1+.1*sin(t*7)));M_.scale=(s,s,s);M_.children[0].rotation_euler=(PI/2,0,-t*1.4) if M_.children else (0,0,0);C.tick(t*1.6,.72 if q>.1 else 0,1.75 if q>.1 else -40,-.45,1.2);R.tick(max(0,t-.35)*1.3,.72,1.75,-.5,.22*q+.001)
        LK((2.7-u*.6,3.9-u*.45,3.0-u*.6),(.58,2.05,-1.0),34,-.05,focus=(.6,2.45,-.8),f=1.9)
    return f
@shot(2.33)
def behind():
    S=roof15();n,P,op=nb15();op(1);K9=killer9();g=rl((2.05,1.8,2.6),(1.75,3,1.7),15,(.12,.5,1),.4);rl((4,4,3),(1.2,2,1),260,(.6,.75,1),1.2);rl((-1.2,4.5,-5.5),(-3.2,2.4,-2.5),900,(.55,.6,1),1)
    def f(t,u):
        S['tick'](t);rot(S['door'],0,-1.75,0);q=ss(1.2,1.5,t);use(n,1.65,-.03,1.5,.35);pose(n,head=(.30-.26*q,-.62*ss(1.35,1.8,t),0),torso=(-.05*q,-.22*ss(1.4,1.9,t),.012*sin(t*28)*q));stand(n,1.65,1.5,.35);boxhands(n);fc(n,eye=lerp(1,1.4,q),ly=1-q,lx=-1*ss(1.3,1.6,t),brow=-1,browY=q,smile=-.8,nob=1)
        w=ss(.0,2.3,t);pos(K9['root'],-3.9+2.45*w,.04*abs(sin(t*5)),-3.7+3.1*w);rot(K9['root'],0,.8,.03*sin(t*5));rot(K9['armR'],-.45*w+.12*sin(t*5),0,-.1);rot(K9['elR'],-1.0*w-.2,0,0);rot(K9['armL'],.15*sin(t*5),0,.1);foc=ss(.6,.95,t)*(1-ss(1.6,1.95,t));LK((3.4-u*.35,2.15,6.5-u*.5),(-.22,2.30,-.9),51,.03,focus=lerp3((1.65,2.6,1.8),(-3.0,2.7,-2.0),foc),f=2.8)
    return f
@shot(3.25)
def kil1():
    S=roof15(120);K9=killer9();rl((-3,5,-6.8),(0,2.5,-2),1500,(.5,.66,1),1);rl((4,1.2,1),(0,2.4,-2),240,(1,.25,.4),1);rl((-3.0,1.6,2.5),(0,2.4,-1.5),90,(.5,.5,1),1);C=blocky.Cubes(40,1.8,2.4,(0xa050ff,0x6a30ff),4,.03,5)
    def f(t,u):
        S['tick'](t);w=ss(-.4,2.4,t);z=-4.4+3.0*w;ph=sin(t*4.6)*(1-ss(2.2,2.6,t));pos(K9['root'],.35,.05*abs(ph),z);rot(K9['root'],0,-.1+.05*ph,.03*ph);a=A_('ฆาตกร');r=ss(1.75,2.5,t);rot(K9['armL'],ph*.30,0,.10);rot(K9['elL'],-.35-.2*abs(ph),0,0);rot(K9['armR'],-ph*.25*(1-r)-1.05*r,0,-.1+.25*r);rot(K9['elR'],-.35-.95*r,0,0);rot(K9['wrR'],.25*sin(t*5)*r,0,0);rot(K9['head'],.22-.06*a+.12*bump(1.7,2.5,t),-.1*ss(1.8,2.6,t),.05*sin(t*1.4)+.08*r);C.tick(t,.3,.1,z,1);LK((-1.65+u*.9,.42,2.7-u*.85),(.42,2.25+.10*u,-3),50,.09-u*.12,focus=(.3,2.6,z+.4),f=2.4)
    return f
def envdr(im,d,f):
    d.rectangle([0,0,600,360],fill='#e2c594');d.rectangle([14,14,586,346],outline='#a9804a',width=5);b=d.textbbox((0,0),'8,600',font=f(170));d.text(((600-b[2]-b[0])/2,40),'8,600',font=f(170),fill='#4a2410');d.text((225,245),'บาท',font=f(76),fill='#4a2410')
@shot(4.08)
def beg():
    S=roof15();n=person(OUT['nt']);K9=killer9();ev=tb(.66,.42,.05,_rm('envl',0xd9b98a,.8),0,0,0,.01);card(.60,.36,signm('envt','8,600฿','#5a2a10',600,360,bg='#e6cc9c') if 0 else painted('envt',600,360,envdr),0,0,.03,ev);rl((-3.5,4.2,-6.6),(0,2.2,-4),1200,(.5,.7,1),1);rl((-1.8,2.6,-.2),(.3,2.4,-4.5),330,(1,.72,.52),.8)
    def env_(t):h=n['armRH'].matrix_world;ev.parent=None;ev.rotation_mode='QUATERNION';ev.matrix_world=Matrix.Translation(h.translation+V((0,-.14,.10)))@Matrix.Rotation(-.12,4,'Y')
    LATE.append(env_)
    def f(t,u):
        S['tick'](t);b=ss(2.0,3.3,t);D_=1.5;z0=-3.9;yaw=-.12;sh=sin(t*28)*.014;q=ss(.05,.5,t);use(n,.45,0,z0,yaw);pose(n,head=(.02-.30*bump(.95,1.9,t)+.14*bump(1.7,2.3,t)-.08*b,-.1+.1*sin(t*2.6)+.3*bump(3.3,4.0,t),.03*sin(t*21)),torso=(.20*q+.42*bump(.35,1.75,t)-.28*b,.10*sin(t*1.9)*(t<2.2),.012*sin(t*26)))
        if t<2.0:pos(n['root'],.45,-.05,z0);stand(n,.45,z0,yaw,lead=-.14)
        else:walk(n,.45,z0,yaw,-D_*b,L=.42,arms=0,lift=.10,head=0);n['torso'].rotation_euler[0]-=.07
        g_=q*(1-.45*ss(3.0,3.6,t));M=n['torso']
        hand(n,'R',lambda:M.matrix_world@V((-.42+sh,-.30-.52*g_,.42+.30*g_)),(1,-.8,-.2),wr=lambda:V((0,-1,.1)));w=ss(.7,1.1,t);y=.08*sin(t*5.5)*(t<2.2);hand(n,'L',lambda:M.matrix_world@V((.55-.12*w,-.30-.45*w,.30+.55*w+y+.25*bump(3.2,4.2,t))),(1,-.6,-.3),wr=lambda:V((-.2,-.5,1)))
        fc(n,'นที',brow=-1.15,smile=-.85,eye=1.2,browY=.4,wet=t>1.6,lx=-.2);r=ss(1.6,3.2,t);pos(K9['root'],-1.62,.03*abs(sin(t*4))*(2<t<3.4),-.15-.7*b);rot(K9['root'],0,PI-.25,.02*sin(t*4)*b);rot(K9['armR'],-.1-.5*r,0,-.05);rot(K9['elR'],-.3-.7*r,0,0);LK((.35-u*.3,2.35,3.9-u*1.0),(.12,2.18,-4.6),34,-.02,focus=(.45,2.65,n['root'].location.y*-1+.35),f=1.9) if t<2.42 else LK((1.15-(u-.6)*.5,2.75,-.3-(u-.6)*1.2),(.30+.12*ss(2.8,3.8,t),2.36,-4.9),35,.03,focus=(.45,2.65,n['root'].location.y*-1+.35),f=1.6)
    return f
@shot(1.1)
def ring0():
    """insert: the red-eyed ring on his fist, the hood soft behind it"""
    S=roof15(120);K9=killer9();rl((-3,5,-6.8),(0,2.5,-2),1300,(.5,.66,1),1);rl((-1.8,3.4,1.6),(-.4,2.4,-1.0),150,(.75,.82,1),.5);r=rl((-.2,2.0,.6),(-.4,2.5,-.8),26,(1,.14,.10),.3);C=blocky.Cubes(26,.9,1.4,(0xff5040,0xa050ff),4,.016,5)
    def f(t,u):
        S['tick'](t);pos(K9['root'],.35,0,-1.4);rot(K9['root'],0,-.1,0);rot(K9['armR'],-.42-.12*u,0,.05);rot(K9['elR'],-.42-.10*u,0,0);rot(K9['wrR'],.10*sin(t*2.4),.12*sin(t*3),0);rot(K9['armL'],-.1,0,.1);rot(K9['elL'],-.4,0,0);rot(K9['head'],.22,-.05,.04+.05*u);r.data.energy=26*(.6+.4*sin(t*11))
        bpy.context.view_layer.update();h=K9['ring'].matrix_world@V((0,-.38,0));x,y,z=h.x,h.z,-h.y;C.tick(t,x,y-.7,z+.2,1);LK((x-.55+.35*u,y+1.05-.10*u,z+2.0-.30*u),(x+.04,y-.06,z),32,.08-.10*u,focus=(x,y,z+.03),f=1.3)
    return f
@shot(1.6)
def ringc():
    S=roof15();n=person(OUT['nt']);rl((-2.4,3.8,-7.0),(.4,2.5,-5.6),520,(.5,.7,1),.8);r=rl((1.6,1.8,-3.4),(.4,2.6,-5.6),60,(1,.12,.1),.4);rl((-1.6,3,-2.6),(.4,2.5,-5.6),170,(.75,.68,1),.8);rl((-.6,3.0,-1.4),(-.3,1.9,-3.2),46,(1,.8,.85),.5)
    def f(t,u):
        S['tick'](t);q=ss(.25,.6,t);use(n,.42,-.04,-5.65,-.10);pose(n,torso=(-.10-.10*q,0,.01*sin(t*26)),head=(-.02+.14*q,.10-.30*q,.03*sin(t*24)));stand(n,.42,-5.65,-.10,lead=.2);w=.02*sin(t*23);hand(n,'L',T(n,.45+w,.55,.62),(1,-.7,-.3),wr=lambda:V((-.4,-.3,1)));hand(n,'R',T(n,-.5+w,.35,.55),(1,-.7,-.3),wr=lambda:V((.4,-.3,1)));fc(n,'นที',brow=-1+.5*q,browY=q,eye=.9+.55*q,smile=-.6,wet=1,lx=-.7*q,ly=.55*q,nob=1);r.data.energy=60*(.6+.4*sin(t*9))
        LK((-.25+u*.25,2.35,-1.5-u*.55),(.38,2.42,-5.3),29,.04,focus=(.42,2.7,-5.2),f=1.4)
    return f
@shot(3.5)
def kil2():
    S=roof15(90);S['moon'].data.energy=500;K9=killer9();rl((-3,5,-1.8),(0,2.4,0),900,(.5,.66,1),1);rl((3.4,2.4,-.8),(0,2.3,.0),260,(1,.25,.45),1);rl((3.2,2,3.5),(0,2.3,.5),45,(1,.4,.6),1);gl=rl((0,0,0),(0,0,1),0,(.5,.12,1),.5);R=blocky.Ribbons(9,1.6,4,[0x8a20ff,0x5a10ff,0xb060ff,0xff40a0]);C=blocky.Cubes(46,.8,1.7,(0xb060ff,0xff4060,0xe0b0ff),6,.03,5);rl((-1.8,1.4,2.6),(-.7,2.1,1.2),36,(.8,.8,1),.4)
    def f(t,u):
        S['tick'](t);a=A_('ฆาตกร');pos(K9['root'],0,.015*sin(t*2),0);rot(K9['root'],0,.12,.02*sin(t*1.5));q=K(t,(.15,0),(.45,-.12),(1.1,1.0),(2.5,1.0),(2.75,1.22),(3.6,1.15));rot(K9['armR'],-1.05*q-.02*sin(t*23)*max(0,q),.0,.30*q);rot(K9['elR'],-.25-.95*q*(1-.75*ss(2.5,2.75,t)),0,0);rot(K9['wrR'],-.25*q+.15*sin(t*4),0,0);rot(K9['armL'],.10*q,0,.22);rot(K9['elL'],-.75,0,0);rot(K9['head'],.10+.07*a,-.12*q,.10*q+.04*sin(t*1.7))
        e=ss(1.5,2.8,t);H=K9['ring'].matrix_world.translation;hx,hy,hz=H.x,H.z,-H.y;R.tick(max(0,t-1.5)*.9,hx,hy-.55,hz,.30*e+.001);C.tick(t*1.4,hx if e>.02 else 0,hy-.6 if e>.02 else -40,hz,1.4);aim(gl,(hx-.3,hy+.2,hz+1.0),(-.1,2.7,.2));gl.data.energy=240*e*(.85+.15*sin(t*19));LK((-1.45+u*.3,2.6-u*.1,5.6-u*.8),(-.26,2.15,0),35,-.06,focus=lerp3((hx,hy,hz),(0,2.7,.4),ss(1.3,1.7,t)*(1-ss(2.5,2.8,t))),f=1.7)
    return f
@shot(1.4)
def push():
    S=roof15();n=person(OUT['nt']);K9=killer9();ph=MOM();B=blocky.Ribbons(12,2.2,9,[0xa040ff,0x7a20ff,0xd0a0ff,0xff50b0]);C=blocky.Cubes(70,1.5,2.4,(0xb060ff,0xe0c0ff),6,.05,6);gl=rl((0,0,0),(0,0,1),0,(.55,.2,1),.6);rl((-3,3.5,-3),(1,2,-5.5),620,(.5,.7,1),1);rl((4,4,0),(1.5,2.4,-5.5),420,(1,.75,.6),1)
    def f(t,u):
        S['tick'](t);h=.28;q=ss(h,h+.35,t);d=max(0,t-h);z=-5.5-3.0*min(1,d*.8)**.85*(d>0);y=3.5*d-3.3*d*d;use(n,1.55,max(-6,y),z,.25);rot(n['root'],-1.35*ss(h,h+1.1,t),.1,.25*q);w=sin(t*13)*.25*q;pose(n,armL=(-.5-1.6*q+w,0,-.5+1.1*q),elL=-1.3+.8*q,armR=(-.5-1.5*q-w,0,.5-1.0*q),elR=-1.3+.7*q,legL=(-1.2*q,0,.2),knL=1.1*q,legR=(-.7*q,0,-.2),knR=.7*q,torso=(-.16+.55*bump(h,h+.5,t),0,0),head=(-.02+.40*q,0,0))
        if t<h:stand(n,1.55,-5.5,.25,lead=.15)
        fc(n,brow=-1,eye=1.35,browY=1,smile=-.9,wet=1,mouth=.8*q,nob=1);pos(ph,2.0+.5*d,2.2+2.6*d-1.8*d*d,-5.2-1.6*d);rot(ph,d*5,1+d*3,0);hide(ph,t<h);pos(K9['root'],-.35,0,-2.3);rot(K9['root'],.10*q,PI-.35,0);rot(K9['armR'],-1.35-.3*q,0,-.1);rot(K9['elR'],-.9*(1-q),0,0);rot(K9['armL'],.3+.3*q,0,.2);rot(K9['elL'],-.6,0,0);e=ss(h-.12,h+.1,t);B.g.rotation_mode='XYZ';B.tick(d*3.4,1.5,2.0,-3.6,.34*e*math.exp(-d*1.3)+.001);B.g.rotation_euler=(PI/2,0,t*3);C.tick(t*3,1.5 if e>.1 else 0,1.0 if e>.1 else -40,-4.6,1.3);aim(gl,(1.2,2.0,-3.0),(1.5,2.6,-6));gl.data.energy=1300*e*math.exp(-d*1.6)
        LK((3.0-u*.4,1.5+u*.5,1.9+u*.2),(1.45,2.35+.55*max(0,y)*.8,-5.6),48,.08-u*.05,focus=(1.5,2.6,-5.8),f=3)
    return f
# ------------------------------------------------------------------ 6 the Hall of Souls
def soul15():
    n,tk=soulset();rl((3.2,3.4,2.5),(0,2.4,-2),240,(1,.62,.36),1);env('drachenfels_cellar',.10,0,(.3,.5,1),cam=.03);m_=bpy.data.materials.new('deep');m_.use_nodes=True;t_=m_.node_tree;b_=t_.nodes['Principled BSDF'];b_.inputs['Base Color'].default_value=(0,0,0,1);g_=t_.nodes.new('ShaderNodeTexGradient');g_.gradient_type='SPHERICAL';c_=t_.nodes.new('ShaderNodeTexCoord');q_=t_.nodes.new('ShaderNodeMapping');q_.inputs['Scale'].default_value=(.030,.030,.030);t_.links.new(c_.outputs['Object'],q_.inputs[0]);t_.links.new(q_.outputs[0],g_.inputs[0]);r_=t_.nodes.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].color=(.012,.022,.075,1);r_.color_ramp.elements[1].color=(.10,.30,.75,1);t_.links.new(g_.outputs[0],r_.inputs[0]);t_.links.new(r_.outputs[0],b_.inputs['Emission Color']);b_.inputs['Emission Strength'].default_value=1.0;w_=tb(150,90,.2,m_,0,6,-52,0);w_.visible_diffuse=False
    for i in range(7):
        for s_ in(-1,1):rl((s_*2.2,4.5,1-i*5.4),(s_*5.2,4,-1-i*5.4),260,(.30,.55,1),2)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('hs2') and abs(o.location.x)<3.2 and -6<-o.location.y<3:o.hide_render=True
    def g(t,pull=0):
        tk(t);n['_ik']=[];s=sin;pose(n,torso=(.10+.05*s(t*.9),.06*s(t*.7),.05*s(t*1.1)),head=(.3,0,.05),armL=(-.35+.12*s(t*1.1),0,.62),elL=-.55-.2*s(t*1.3),wrL=.25*s(t*1.6),armR=(-.35+.12*s(t*1.2+1),0,-.62),elR=-.55-.2*s(t*1.2+2),wrR=.25*s(t*1.5+1),legL=(-.35+.12*s(t*.9),0,.10),knL=.75+.15*s(t*1.1),legR=(-.12+.12*s(t*.9+1.5),0,-.10),knR=.55+.15*s(t+1),anL=.45,anR=.5)
    return n,g
@shot(2.83)
def void1():
    n,g=soul15()
    def f(t,u):g(t);fc(n,eye=0,smile=-.2,brow=-.6);LK((3.0-u*3.2,1.0+u*1.6,12.6-u*3.6),(0,3.1-u*.4,-8),52,.05-u*.05,focus=(0,2,-2),f=4)
    return f
@shot(2.83)
def void2():
    n,g=soul15();rl((-2.5,3,3.6),(0,2.7,-2),260,(.5,.8,1),.8)
    def f(t,u):
        g(t+2.83);k=ss(1.3,1.7,t);j=bump(1.3,2.0,t);n['torso'].rotation_euler[0]-=.25*j;n['head'].rotation_euler[0]=.3-.35*k;n['head'].rotation_euler[1]=0;n['head'].rotation_euler[2]=.32*sin(max(0,t-1.7)*2.4);w=ss(1.75,2.4,t);hand(n,'R',lambda:n['torso'].matrix_world@V((-.38,-.70,.62+.03*sin(t*9))),(1,-.7,-.3),k=w,wr=lambda:V((.1,-.3,1)));hand(n,'L',lambda:n['torso'].matrix_world@V((.38,-.70,.60-.03*sin(t*9))),(1,-.7,-.3),k=w,wr=lambda:V((-.1,-.3,1)));fc(n,eye=k*1.2,smile=-.5,brow=-.8,browY=.7*k,mouth=.4*j,ly=.7*w,nob=1);LK((-2.0+u*.8,1.15+u*.35,4.9-u*.8),(0,2.55,-2.6),42,-.04,focus=(0,2.9,-1.6),f=2.2);bpy.context.scene.camera.data.clip_start=2.6
    return f
@shot(3.0)
def void3():
    n,g=soul15();rl((-2.2,3.2,1.6),(0,2.9,-2),170,(.55,.82,1),.8);rl((2.6,2.4,.5),(0,2.9,-2),90,(1,.6,.35),.6)
    def f(t,u):
        g(t+6);q=ss(1.4,2.0,t);n['head'].rotation_euler[0]=.25-.30*q;n['head'].rotation_euler[2]=-.3+.3*q;w=ss(.1,.8,t);hand(n,'L',lambda:n['torso'].matrix_world@V((.10,-.42,.62)),(1,-.6,-.6),k=w,wr=lambda:V((-1,-.1,.3)));hand(n,'R',lambda:n['torso'].matrix_world@V((-.42,-.62,.50+.10*q)),(1,-.6,-.6),k=w,wr=lambda:V((.2,-.6,.8)));fc(n,'นที',brow=-1.15,smile=-.7,wet=1,lx=.5-.5*q,ly=.6-.8*q,eye=.85+.25*q,nob=0);LK((1.25-u*.5,2.75,2.7-u*.5),(0,2.80,-1.9),29,.03,focus=(0,3.0,-1.6),f=1.4);bpy.context.scene.camera.data.clip_start=2.0
    return f
# ------------------------------------------------------------------ 7 the other world
def field(nb):
    meadow(1.0,nb);ruins9();w=bpy.context.scene.world.node_tree;R=random.Random(11);fm=[_rm('fw%d'%i,c,.6) for i,c in enumerate((0xf4f0e0,0xf2c640,0xc070d0))]
    for i in range(90):x,z=R.uniform(-6,6),R.uniform(-9,5);h=R.uniform(.22,.5);tb(.02,h,.02,_rm('stem',0x3f7a2a,.7),x,h/2,z,0);[tb(.07,.035,.07,fm[i%3],x+a*.06,h,z+b*.06,.01) for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1))]
@shot(3.0)
def wake():
    field(5200);n=person(OUT['ren']);noscarf();m=mila();rl((-4,4,3.5),(0,1.6,0),380,(1,.86,.66),2);PT=blocky.Cubes(40,3.2,3.5,(0xfff0c0,0xffffff),3,.03,1)
    def f(t,u):
        q=ss(1.05,1.8,t);PT.tick(t*.35,0,0,0,.6);use(n,.45,lerp(-.33,-.62,q),0,.25);rot(n['root'],-1.25*(1-q),.35,0);pose(n,legL=(-1.25*q-.15,0,.16),knL=.95*q+.15,legR=(-1.0*q-.05,0,-.14),knR=.45*q+.1,torso=(.12*bump(1.2,2.0,t)+.05*q,-.2*ss(2.0,2.5,t),0),head=(.20*bump(1.6,2.3,t),-.55*ss(2.0,2.5,t),.06*sin(t*3)),armL=(.35,0,.35),elL=-.25);hand(n,'R',lambda:(n['torso'].matrix_world@V((-.75,.25,.05))).lerp(n['head'].matrix_world@V((-.42,-.60,.80)),bump(1.7,3.2,t)),(1,-.2,-.2),k=ss(1.1,1.6,t))
        fc(n,eye=ss(.8,1.1,t)*1.25,brow=-.5,browY=ss(1.9,2.3,t),smile=-.25,lx=-.9*ss(1.9,2.3,t),nob=1);use(m,-1.45,-.52,.45,1.10);sk=bump(.0,1.05,t);pose(m,legL=(-1.45,0,.08),knL=1.75,legR=(-.2,0,-.05),knR=1.5,torso=(.36-.26*q,0,.03*sin(t*17)*sk),head=(.12-.1*q+.1*A_('มิล่า'),.1,.10*sin(t*3)));sx=.05*sin(t*17)*sk
        sh=lambda x,y,z:(lambda:n['torso'].matrix_world@V((x,-z,y)))
        hand(m,'R',lambda:n['torso'].matrix_world@V((-.66+sx,-.30,.80)),(1,-.6,-.2),k=1-ss(1.6,2.1,t));hand(m,'L',lambda:(n['torso'].matrix_world@V((-.40+sx,-.42,.55))).lerp(m['torso'].matrix_world@V((.30,-.55,.75)),q),(1,-.6,-.2));fc(m,'มิล่า',1,smile=-.2+1.2*q,brow=-.85+.55*q,browY=.5,eye=1.12,lx=.4,ly=.4*(1-q));LK((1.1-u*.6,1.55+u*.25,7.9-u*.7),(-.30,lerp(1.0,1.42,q),0),42,.03,focus=(-.3,1.8,.3),f=2)
    return f
def dbox(p,m,x,y,z,w,h,d,tf=(1,1),tb=(1,1),bev=.05,dy=0):
    """bevelled box in stage coords (x, up, forward). tf / tb = width,height factor of the front / back face, dy lifts the front"""
    me=bpy.data.meshes.new('db');vs=[]
    for zz,(a,b),l in((-.5,tb,0),(.5,tf,dy)):
        for xx,yy in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)):vs.append((x+xx*w*a,-(z+zz*d),y+yy*h*b+l))
    me.from_pydata(vs,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);me.materials.append(m);o=bpy.data.objects.new('db',me);bpy.context.scene.collection.objects.link(o);o.parent=p
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    return o
def dragon15(D):
    """block dragon: jaw, teeth, horns, eyes, plated belly, legs with claws, spines, jointed tail; keeps the two wing joints of the old one"""
    old=D['d'];wings=[w for w,_ in D['w']]
    for o in list(old.children):
        if o not in wings:o.hide_render=True;o.scale=(0,0,0)
    wm=bpy.data.materials['drw'] if 'drw' in bpy.data.materials else None
    K_=film.mat('dg1',0x5b3a9c,.5,bump=.5,bs=5);K2=film.mat('dg2',0x3a2468,.5,bump=.5,bs=5);BE=film.mat('dg3',0xe0a868,.6,bump=.3,bs=6);IV=film.mat('dg4',0xf2e6cc,.4);EY=film.mat('dg5',0xffc020,.3,emit=5);FI=film.mat('dg6',0xb81c20,.4,emit=.7);TH=film.mat('dg9',0xff7a18,.4,emit=6);DK=film.mat('dg7',0x20122c,.6)
    if wm:
        for w in wings:
            for o in w.children:
                if o.type=='MESH' and o.name.startswith('wg'):o.data.materials[0]=film.mat('dg8',0xb04a78,.55,bump=.3,bs=3)
                else:o.data.materials[0]=K2
    G=empty(old)
    dbox(G,K_,0,.05,.95,1.5,1.35,1.7,tf=(.72,.72),bev=.10,dy=.12);dbox(G,K_,0,0,-.75,1.45,1.25,1.8,tb=(.62,.62),bev=.10)
    for k,(z,w) in enumerate(((1.55,.80),(1.05,.98),(.5,1.08),(-.05,1.08),(-.6,1.0),(-1.15,.80))):dbox(G,BE,0,-.62+(.10 if k in(0,5) else 0),z,w,.20,.48,bev=.05)
    for k in range(5):dbox(G,K2,0,.78-.06*abs(k-1.5),1.3-k*.62,.16,.50,.42,tf=(1,.25),bev=.03)
    N=empty(G,(0,-1.7,.18));dbox(N,K_,0,.18,.42,.95,.90,1.0,tf=(.85,.85),bev=.08,dy=.2);dbox(N,BE,0,-.28,.42,.55,.16,.8,bev=.04,dy=.2);dbox(N,K2,0,.78,.35,.14,.42,.38,tf=(1,.3),bev=.03)
    H=empty(N,(0,-.95,.45));dbox(H,K_,0,.18,.42,1.12,.88,1.05,tf=(.9,.85),bev=.09);dbox(H,K_,0,.10,1.28,.80,.46,.85,tf=(.82,.75),bev=.07);dbox(H,K2,0,.40,1.58,.50,.14,.24,bev=.04)
    for s in(-1,1):
        dbox(H,EY,s*.50,.30,.80,.14,.17,.30,bev=.03);dbox(H,DK,s*.53,.30,.86,.12,.17,.07,bev=0);dbox(H,K2,s*.44,.50,.72,.34,.14,.60,bev=.04).rotation_euler=(0,0,0)
        ttube([(s*.36,.55,.10),(s*.55,.95,-.35),(s*.62,1.10,-.95),(s*.52,1.30,-1.45)],[1,.8,.5,.08],IV,H,.15);dbox(H,K2,s*.66,.15,.12,.30,.36,.22,tf=(.6,.6),bev=.03)
        for k in range(3):dbox(H,IV,s*.30,-.17,1.05+k*.24,.10,.17,.10,bev=.01)
        dbox(H,DK,s*.20,.34,1.69,.10,.08,.05,bev=0)
    J_=empty(H,(0,-.55,-.20));dbox(J_,K_,0,-.10,.55,.74,.20,1.15,tf=(.82,.9),bev=.05);dbox(J_,FI,0,.02,.50,.46,.06,.85,bev=0);dbox(J_,film.mat('dg10',0xe8607a,.5),0,.08,.48,.26,.07,.80,tf=(.6,1),bev=.02);dbox(H,TH,0,-.12,.42,.44,.30,.10,bev=0)
    for s in(-1,1):
        for k in range(2):dbox(J_,IV,s*.27,.06,.75+k*.25,.09,.16,.09,bev=.01)
    L=[]
    for z,q in((.85,.85),(-1.05,1.1)):
        for s in(-1,1):
            g=empty(G,(s*.78,-z,-.35));dbox(g,K_,0,-.25,0,.46*q,.72*q,.58*q,bev=.07);b=empty(g,(0,0,-.60*q));dbox(b,K_,0,-.02,-.30,.34*q,.34*q,.70*q,bev=.05);dbox(b,K2,0,-.10,-.72,.44*q,.26*q,.34*q,bev=.05);[dbox(b,IV,x*.14*q,-.20,-.92,.09,.10,.22,tf=(1,1),tb=(.3,.3),bev=.01) for x in(-1,0,1)];L.append((g,b,s,z))
    T_=[];p=G;zz=-1.55
    for k in range(7):
        w=.86*.80**k;g=empty(p,(0,-zz,0));dbox(g,K_,0,0,-.42,w,w*.86,.95,tb=(.80,.80),bev=.05);dbox(g,K2,0,w*.55,-.42,.12,.34*.86**k,.36,tf=(1,.3),bev=.02);T_.append(g);p=g;zz=-.84
    dbox(p,K2,0,0,-1.15,.95,.14,.80,tb=(.15,1),tf=(.35,1),bev=.03)
    return dict(neck=N,head=H,jaw=J_,legs=L,tail=T_)
@shot(2.75)
def dragon():
    """it comes from behind the castle, over the two of them, mouth open"""
    D_=film.skyset();clean(['cloud','m1','m2','mo','wfall']);field(3800);castle9();n=person(OUT['ren']);m=mila();[o.data.__setattr__('energy',o.data.energy*.75) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'];PT=blocky.Cubes(50,3.4,4,(0xfff0c0,0xffffff),3,.03,1);B_=dragon15(D_);rl((0,5.5,-7),(0,11,-9),420,(1,.85,.65),4)
    for G,y in D_['isl']:G.location.z=y-300
    def f(t,u):
        q=ss(.35,1.1,t);PT.tick(t*.5,0,.1,1,.7+1.5*ss(1.9,2.6,t));w=u;g=ss(1.5,2.0,t);d=1.0*ss(-.6,.9,t);z_=1.0-.35*0
        use(n,0,0,0,PI-.2);pose(n,head=(-.42*q-.14*g,.1-.15*g,0),torso=(-.14*q-.10*g,-.10*g,0));walk(n,-1.15,1.1,PI-.12,d,arms=.4,head=.5) if t<.9 else (pos(n['root'],-1.15+math.sin(PI-.12),-.03-.10*g,1.1+math.cos(PI-.12)),stand(n,-1.15+math.sin(PI-.12),1.1+math.cos(PI-.12),PI-.12,lead=.1))
        hand(n,'L',lambda:n['head'].matrix_world@V((.40,-.66,.92)),(1,-.3,0),k=max(q*(1-.0*g),0));use(m,1.2,-.03,.0,PI+.30);pose(m,head=(-.36*q-.12*g,-.1+.12*g,.05*sin(t*3)),torso=(-.08*q-.08*g,.1*g,0));pos(m['root'],1.2,-.03-.10*g,0);stand(m,1.2,0,PI+.3);pt=ss(.45,.85,t);hand(m,'L',lambda:(m['torso'].matrix_world@V((.75,-.2,.1))).lerp(m['torso'].matrix_world@V((.55,-.62,1.35)),pt),(1,-.4,-.3))
        D=D_['d'];a=max(0,min(1,t/2.75));e=a**1.25;pos(D,K(a,(0,-9),(.45,4.0),(1,.6)),K(a,(0,21),(.5,17.0),(1,8.2))+.35*sin(t*7),lerp(-62,-4.2,e));rot(D,.16+.10*sin(t*7),K(a,(0,.55),(.5,.10),(1,-.05)),K(a,(0,-.45),(.45,-.10),(.7,.30),(1,.06)));D.scale=(1.95,)*3
        for W_,s in D_['w']:rot(W_,0,0,s*(sin(t*7.2)*.62+.16))
        r=ss(.45,.75,t);rot(B_['jaw'],.10+.62*r+.04*sin(t*40)*r,0,0);rot(B_['neck'],.10-.16*r+.06*sin(t*7+1),.10*sin(t*2.2),0);rot(B_['head'],.12+.34*ss(.5,1.6,t)+.05*sin(t*7+2),-.10*sin(t*2.2),0)
        for k,g_ in enumerate(B_['tail']):rot(g_,.10*sin(t*7-k*.7),.20*sin(t*3.4-k*.65),0)
        for g_,b_,s,z in B_['legs']:rot(g_,.55+.10*sin(t*7+z),0,s*.12);rot(b_,.35+.10*sin(t*7+z+1),0,0)
        fc(n,eye=1.2);fc(m,'มิล่า',1);LK((.35-u*.3,2.0+u*.25,7.6),(.10,4.9+1.0*ss(.55,1,u),-9),58,.03+.02*sin(t*30)*ss(1.8,2.3,t),focus=(0,6,-14),f=9)
    return f
@shot(4.0)
def who():
    """new last shot: he looks at hands that are not his; the level panel is added in the edit"""
    field(4200);castle9();n=person(OUT['ren']);noscarf();m=mila();rl((-3.2,3.6,4),(0,2.3,0),260,(1,.88,.7),1.6);rl((3,3,-2.5),(0,2.4,0),500,(.7,.85,1),1);hud=rl((1.3,2.7,2.0),(.1,2.5,.2),0,(.2,.75,1),.8);PT=blocky.Cubes(40,2.4,3,(0xfff0c0,0xffffff),3,.024,1)
    def f(t,u):
        PT.tick(t*.4,0,.6,0,.6);q=ss(1.05,1.5,t);r=ss(2.2,2.6,t);use(n,.35,-.03,0,.12);pose(n,torso=(.12-.12*q-.08*r,-.10*q,.02*sin(t*2)),head=(.42-.36*q-.04*r,.05-.42*q+.62*r,.06*sin(t*2.2)));stand(n,.35,0,.12,lead=.08);w=.02*sin(t*5)
        c=ss(1.05,1.55,t)*(1-ss(2.1,2.5,t));tw=.10*sin(t*3.2)*(1-q);hand(n,'R',lambda:(n['torso'].matrix_world@V((-.40,-.70-.05*sin(t*2),.32+w+tw))).lerp(n['torso'].matrix_world@V((-.10,-.56,.60)),c),(.3,-1,-.2),wr=lambda:V((.35,-.8+.5*c,.45+.5*c)));hand(n,'L',T(n,.40,.28-w-tw+.10*r,.72),(.3,-1,-.2),wr=lambda:V((-.35,-.8,.45)));fc(n,'นที',eye=lerp(1.0,1.2,q)+.15*r,brow=-.6-.3*q,browY=.4+.8*q,smile=-.35,lx=-.7*q+1.4*r,ly=.9-1.0*q-.2*r,nob=t>2)
        use(m,-1.35,-.03,-.75,.75);pose(m,torso=(.05,0,.03*sin(t*1.6)),head=(.02,.05,.10*sin(t*1.8)-.10*q));stand(m,-1.35,-.75,.75);hand(m,'R',T(m,-.20,.62,.42),(.6,-1,-.2));hand(m,'L',T(m,.20,.58,.46),(.6,-1,-.2));fc(m,smile=-.1-.4*q,brow=-.7,browY=.6*q,lx=.4);hud.data.energy=20*r
        LK((-.55+u*.55,2.55-u*.12,6.7-u*1.7),(.08,2.10+.12*u,-.1),37,.02,focus=(.35,2.65,.3),f=1.7)
    return f
@shot(3.8)
def eye():
    """closing hook: a cloud covers the sun and the hood from the roof is standing behind them"""
    field(4200);castle9();n=person(OUT['ren']);noscarf();m=mila();K9=killer9();SUN=[(o.data,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'];BG=[x for x in bpy.context.scene.world.node_tree.nodes if x.type=='BACKGROUND'];B0=[x.inputs['Strength'].default_value for x in BG]
    key=rl((-2.6,3.4,5.0),(0,2.3,0),150,(1,.86,.72),1.6);k2=rl((2.6,3.2,4.6),(.8,2.2,0),90,(.75,.85,1),1.2);rim=rl((2.8,5.2,-8.5),(0,2.4,-5),0,(.62,.30,1),1.2);fr_=rl((-1.6,2.6,-1.6),(.05,2.5,-5),0,(.70,.55,1),.7);red=rl((-.5,2.0,-3.3),(-.4,2.2,-4.6),0,(1,.12,.08),.3);C=blocky.Cubes(70,1.7,3.0,(0xa050ff,0x6a30ff,0xe0b0ff),5,.04,5);PT=blocky.Cubes(36,2.6,3,(0xfff0c0,0xffffff),3,.024,1)
    def f(t,u):
        d=ss(.75,1.45,t);k=1-.62*d
        for l,e in SUN:l.energy=e*k
        for x,e in zip(BG,B0):x.inputs['Strength'].default_value=e*(1-.45*d)
        a=ss(1.0,1.5,t);rim.data.energy=1500*a;fr_.data.energy=130*a;red.data.energy=45*a*(.7+.3*sin(t*11));PT.tick(t*.4+1.6*ss(.8,1.6,t),0,.6,0,.6)
        r=ss(1.55,1.95,t);use(n,-1.02,-.03,1.0,.62);pose(n,torso=(.02-.08*r,.10*r,.02*sin(t*2)),head=(.03-.05*r,-.05+.10*sin(t*1.7)*(1-r)+.55*r,.05*sin(t*2)));stand(n,-1.02,1.0,.62,lead=.06);hand(n,'R',T(n,-.42,.30+.10*r,.70),(.3,-1,-.2));hand(n,'L',T(n,.42,.26+.12*r+.03*sin(t*3),.72),(.3,-1,-.2));fc(n,eye=1.0+.36*r,brow=-.5-.4*r,browY=.3+.9*r,smile=.15-.8*r,lx=.5-1.2*r,nob=t>1.4)
        b=1-ss(.9,1.4,t);use(m,1.10,-.03,.8,-.60);pose(m,torso=(.04,0,.05*sin(t*2.4)*b),head=(.02+.05*sin(t*5)*b,-.05,.07*sin(t*2.6)*b));stand(m,1.10,.8,-.60);hand(m,'L',T(m,.52,.42+.12*sin(t*5)*b,.74),(.6,-1,-.2));hand(m,'R',T(m,-.30,.40,.60),(.6,-1,-.2));fc(m,smile=.9-1.0*(1-b),brow=-.3-.5*(1-b),browY=.5,mouth=(.30+.25*sin(t*17))*(t<1.0),lx=-.3)
        w=ss(.95,2.5,t);g_=ss(1.55,2.15,t);pos(K9['root'],.05,.04*abs(sin(t*4))*(t<2.3)-6*(t<.9),-6.0+2.5*w);rot(K9['root'],0,0,.03*sin(t*4));rot(K9['armR'],-1.15*g_-.05,0,.12*g_);rot(K9['elR'],-.3-1.0*g_,0,0);rot(K9['armL'],.1*sin(t*4),0,.12);rot(K9['elL'],-.3,0,0);rot(K9['head'],.14+.10*A_('ฆาตกร'),.0,.06*g_+.03*sin(t*1.6));C.tick(t*1.2,.05 if a>.1 else 0,.2 if a>.1 else -40,-5.4,1)
        v=ss(1.25,1.7,t);LK((.10-.10*u,2.05,8.9-u*.9),(.05,2.30+.05*u,-1),37,.02-u*.04,focus=lerp3((-1.0,2.6,1.4),(.05,2.6,-3.3),v),f=2.2)
    return f
if __name__=='__main__':
    # shots.py out_dir w,spp,th  shot:sec,sec  (stills)   |  shot:a-b (frames)
    o=sys.argv[1];os.makedirs(o,exist_ok=True);w,s,th=map(int,sys.argv[2].split(','))
    for a in sys.argv[3:]:
        i,q=a.split(':');fr=[round(float(x)*30) for x in q.split(',')] if '-' not in q else list(range(int(q.split('-')[0]),int(q.split('-')[1])+1))
        try:render(i,fr,o+'/%s_%03d.exr',w,s,th,skip='SKIP' in os.environ)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-900:],flush=True)
