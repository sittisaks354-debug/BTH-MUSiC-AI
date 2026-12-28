"""V9: every shot = V7 photographed set + V8 acting + V8.1 gear. python3 film11.py SHOT w spp frames outdir threads"""
from br import *
from edl11 import D as DU,N_,VO,FPS as _f
import numpy as np
P7=lambda x,y,z:V((x,-z,y));Look=F7.look;pos=F7.pos;rl=F7.rl;pbr=F7.pbr;tb=F7.tb
WH={1:'CH01',2:'CH01',3:'CH03',4:'CH01',5:'CH03',6:'CH01',7:'CH04',8:'CH01',9:'CH04',10:'CH01',11:'CH01',12:'CH01',13:'CH05',14:'CH01',15:'CH05',16:'CH01',18:'CH01',19:'CH09',20:'CH02',21:'CH01'}
SID='';ST_=None
def stage(sid,fn=None):
    global ST_;ST_=Stage(sid,W_,SPP,TH,fn);return ST_
LP={}
def talk(f,t,g=.85):
    for k,t0 in VO[SID]:
        if k in(1,2,6,17):continue
        if k not in LP:LP[k]=Lips(k,t0)
        f=LP[k].on(f,t,g)
    return f
def ld(t):  # loudness of the line being spoken
    return max([LP[k](t)[0] for k,_ in VO[SID] if k in LP]+[0])
def std(c,t,x,z,yaw,y=0.,k=1.,spread=0.,stag=0.):
    p=idle(c,t,k);f=feet(c,x,-z,yaw,spread,stag)
    if y:f={a:(V(v[0])+V((0,0,y)),v[1],v[2]) for a,v in f.items()}
    p.update(root=(x,-z,y),yaw=yaw,**f);return p
def go(c,s,x,z,yaw,run=0.,**k):return locomote(c,s,yaw,(x,-z,0),run,**k)
def sit(c,t,x,z,yaw,seat=.52,fw=.62):
    """hips on the seat, soles on the floor"""
    p=idle(c,t,.4);o=V((x,-z,0));f=V((sin(yaw),-cos(yaw),0));r=V((cos(yaw),sin(yaw),0));w=.23*c.S;p.update(root=(x,-z,0),yaw=yaw,hip=(0,0,(seat+.17)/c.S-c.HZ+.004*sin(t*1.9)));p['footL']=(o+f*fw+r*w,yaw+.12,0.);p['footR']=(o+f*(fw-.05)-r*w,yaw-.12,0.);p['armL']=(.45,.08,.35,.75);p['armR']=(.45,.08,.35,.75);return p
def free(c,H,yaw,rx,L=(.12,-.1,-1.1),R_=(-.12,-.1,-1.1),ry=0.,pit=None):
    """a body in the air: hip point, lean, and where each sole sits below the hip"""
    q=R('Z',yaw)@R('X',rx)@R('Y',ry);H=V(H);p=dict(root=(H.x,H.y,H.z-c.HZ*c.S),yaw=yaw,hipr=(rx,ry,0));pt=rx if pit is None else pit;p['footL']=(H+q@(V(L)*c.S),yaw+.1,pt);p['footR']=(H+q@(V(R_)*c.S),yaw-.1,pt);return p
def kneel(c,t,x,z,yaw,one=0):
    p=idle(c,t,.3);o=V((x,-z,0));f=V((sin(yaw),-cos(yaw),0));r=V((cos(yaw),sin(yaw),0));w=.20*c.S;p.update(root=(x,-z,0),yaw=yaw,hip=(0,.05,.70-c.HZ));p['footL']=(o-f*.50*c.S+r*w,yaw,1.15);p['footR']=(o-f*.50*c.S-r*w,yaw,1.15);return p
def reach(c,p,sd,tg,w=1.,pole=None):
    g=1 if sd=='L' else -1;p['ik'+sd]=(V(tg),pole or (g*.7,.3,-1),clamp(w))
def pov(c,on):
    st=[c.J['head'],c.J['neck']]
    while st:
        o=st.pop();st+=list(o.children)
        if o.type!='EMPTY':o.hide_render=on
def JP(c,j,q):return c.JM[j]@V(q) if j in c.JM else V((0,0,2))
class Box:
    def __init__(s,k=.74):s.P,s.op=FV7.parcel();s.k=k;s.P.rotation_mode='XYZ'
    def at(s,M_):s.P.matrix_basis=M_@M.Scale(s.k,4)
    def carry(s,c,p,down=-.50,out=-.60,tilt=0.):
        ch=c.JM.get('chest')
        if ch is None:return
        y=p['yaw'];o=ch.translation+R('Z',y)@V((0,out,down));s.at(T(*o)@R('Z',y)@R('X',tilt));h=.40*s.k+.05
        for sd,g in(('L',1),('R',-1)):reach(c,p,sd,o+R('Z',y)@V((g*h,-.02,.17)),1.,(g*1.,.3,-.6));p['wr'+sd]=(.35,0,-.2);p['curl'+sd]=.22
def hat(c):
    h=c.hair;b=h.base;m=b[:,2]>.70;b[m,0]=np.clip(b[m,0],-.55,.55);b[m,1]=np.clip(b[m,1],-.53,.55);b[m,2]=np.minimum(b[m,2],.90);h.w[m]*=0
    g=grp();g.parent=c.J['head'];o_=mat('htO',0xf26a1b,'cloth',rough=.35,coat=.5);n_=mat('htN',0x263042,'cloth',rough=.4);w_=mat('htW',0xf4f1ea,rough=.35,coat=.4);A=lambda sz,l,m_,q,ro=(0,0,0):bx(sz,l,m_,r=q,par=g,rot=ro)
    A((1.14,1.10,.62),(0,.03,.90),o_,.24);A((1.155,1.115,.09),(0,.03,.72),n_,.04);A((.20,1.12,.50),(0,.03,.965),w_,.09);A((.98,.36,.055),(0,-.62,.715),n_,.025,(.16,0,0));A((.30,.05,.15),(0,-.525,.86),w_,.03);A((.15,.055,.07),(0,-.54,.86),o_,.015);return g
DB=G8.DB
def phoneR(c,sd='R'):
    held(c,phone(),sd);o=c.J['wr'+sd].children[-1];o.location=((.10 if sd=='R' else -.10),-.02,-.27);o.rotation_euler=(0,0,0 if sd=='R' else PI);return o
def ear(c,p,sd,w=1.):
    g=1 if sd=='L' else -1;reach(c,p,sd,JP(c,'head',(g*.66,-.16,.10)),w,(g*.6,.2,-1));p['wr'+sd]=(0,0,.3);p['curl'+sd]=.55
def aim7(l,a,b):l.location=P7(*a);l.rotation_euler=(P7(*b)-l.location).to_track_quat('-Z','Y').to_euler()
_rm=Rain.__init__
def _ri(self,*a,**k):   # drops closer than ~2.6 m to the lens become a grey veil over a face, so they fade out
    _rm(self,*a,**k);m=self.o.data.materials[0];t=m.node_tree
    if t.nodes.get('cd'):return
    o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');src=o.inputs[0].links[0].from_socket;c=t.nodes.new('ShaderNodeCameraData');c.name='cd';mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=1.9;mr.inputs[2].default_value=3.2;tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');L=t.links.new;L(c.outputs['View Distance'],mr.inputs[0]);L(mr.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(src,mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
Rain.__init__=_ri
def rain7(x,z,rx=6,rz=6,n=800,H=8):return Rain(x,-z,rx,rz,n,H)
def nrg(k,flt=None):
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.data.energy*=k
perf.KICK[:]=[]   # V7 camera hits belong to V7's timeline
def shake(t,t0,a=.06,d=6):
    q=t-t0;return (0,0) if q<0 else (a*math.exp(-q*d)*sin(q*97),a*math.exp(-q*d)*sin(q*71+1))
def mxe(a,b,w):return mx(a if isinstance(a,dict) else ex(a),b if isinstance(b,dict) else ex(b),clamp(w))
# ------------------------------------------------------------------ act 1
def edge():
    s=stage('edge');K9=Char('CH05');rn=rain7(1.4,-6.5,4,5)
    def f(t,dt,u,R_):
        q=ss(2.2,3.4,t);p=std(K9,t,2.0,-5.15,PI-.25*q,k=.4);p['head']=(.42-.30*q,-.15*q,.10*ss(1.8,2.3,t));p['armR']=(.35,.12,.2,.5);p['spine']=(.12-.06*q,0,0);p['face']=ex('neutral');K9.pose(p,dt);rn.tick(t)
        if t<1.75:Look((2.35-u*.5,1.72,-9.6+u*.6),(1.42,1.62,-7),30,.04,focus=(1.2,1.5,-7.1),f=1.0)
        else:Look((1.25+u*.2,1.22,-9.9+u*.3),(1.66,1.98,-5.6),44,-.05,focus=(2.05,2.5,-5.4),f=1.4)
    return [K9],f
def riding(sid,box=1,wet=1):
    s=stage(sid);A=Char('CH01');hat(A);return s,A
def ridepose(A,t,x,lean=.24):
    b=.010*sin(t*22+1);p=idle(A,t,.3);h=V((x-.30,0,1.245+.17+b));p.update(root=(h.x,0,h.z-A.HZ*A.S),yaw=PI/2,hip=(0,0,0),hipr=(.06,0,0),spine=(lean,.02*sin(t*2.1),0),head=(-.20,.03*sin(t*1.3),.02*sin(t*1.7)))
    p['footL']=(V((x+.34,.22,.575)),PI/2+.05,0.);p['footR']=(V((x+.30,-.22,.575)),PI/2-.05,0.)
    for sd,g in(('L',1),('R',-1)):reach(A,p,sd,V((x+.60,g*.44,1.74+b)),1.,(g*.8,.2,-.7));p['curl'+sd]=1.;p['wr'+sd]=(-.5,0,0)
    return p
def ride():
    s,A=riding('ride');rn=Rain(0,0,5,5,900);k=area((0,0,0),(0,0,0),70,(.65,.8,1),1.6)
    def f(t,dt,u,R_):
        x=-14+3.6*t;p=ridepose(A,t,x);p['head']=add3(p['head'],(.0,K(t,(.9,0),(1.5,-.42),(2.4,-.35),(3.0,-.05)),0));p['face']=mxe('determined',ex('happy',.75),ss(1.4,2.1,t));p['face']['open']=0;A.wind=np.array((-4.5,0,0));A.pose(p,dt);rn.o.location.x=x+2;rn.tick(t);rn.o.location.x=x+2;k.location=(x+3.2,-3,3);k.rotation_euler=(V((x,0,2.1))-k.location).to_track_quat('-Z','Y').to_euler()
        Look((x+6.1-u*1.4,1.05+u*.55,3.3-u*.4),(x-.02,2.22,.0),45,.06-u*.06,focus=(x-.1,2.4,.2),f=1.6)
    return [A],f
def ride2():
    s,A=riding('ride2');rn=Rain(0,0,6,6,900)
    def f(t,dt,u,R_):
        x=-30+6.5*t;p=ridepose(A,t,x,.34);p['head']=(-.28,0,0);p['face']=ex('determined');A.wind=np.array((-7.,0,0));A.pose(p,dt);rn.tick(t);rn.o.location.x=x+1
        Look((x-6.8+u*3.4,8.6-u*3.6,3.6-u*1.6),(x+3.4,.4,-.3),48,-.1+.12*u,focus=(x,1.6,0),f=5)
    return [A],f
def ride3():
    """second ride: the box is on the seat, the street is empty and the dead sign waits ahead"""
    s=stage('ride2');nrg(.7);A=Char('CH01');hat(A);rn=Rain(0,0,6,6,1100);k=area((0,0,0),(0,0,0),150,(.5,.66,1),1.6)
    def f(t,dt,u,R_):
        x=-30+6.5*t;p=ridepose(A,t,x,.30);p['head']=(-.10,K(t,(.5,0),(1.1,.5),(1.8,.4)),0);p['face']=mxe('determined','suspicious',ss(.6,1.2,t));p['face']['lx']=.4*ss(.6,1.1,t);A.wind=np.array((-6.,0,0));A.pose(p,dt);rn.tick(t);rn.o.location.x=x;k.location=(x+2.6,2.6,3.4);k.rotation_euler=(V((x,0,2))-k.location).to_track_quat('-Z','Y').to_euler()
        Look((x+3.7-u*1.2,.80+u*.2,-4.8+u*.4),(x-.05,2.08,0),50,-.07+.05*u,focus=(x,2.2,-.2),f=2.2)
    return [A],f
def shoplit(sid):
    s=stage(sid);A=Char('CH01');nm=[o for o in bpy.data.objects if o.type=='LIGHT'];return s,A
def shopw():
    s,A=shoplit('shopw');phoneR(A)
    def f(t,dt,u,R_):
        q=ss(.35,.85,t);p=sit(A,t,0,-.3,.12);p['spine']=(.24-.14*q,0,0);p['head']=(.32-.22*q,-.12*q,.05*q);reach(A,p,'R',JP(A,'chest',(-.20,-.68,-.30)).lerp(JP(A,'chest',(-.30,-.5,-.6)),1-q),1.);p['wrR']=(.4,0,1.2);p['curlR']=.6;p['face']=mxe('sad',ex('happy',.6),q);p['face']['open']=0;A.pose(p,dt)
        Look((-1.5+u*.8,1.25,9.4-u*1.2),(.05,1.75,-.6),30,.0,focus=(0,2.0,0),f=1.8)
    return [A],f
def eat():
    s,A=shoplit('eat');phoneR(A);b=bread(1);area((1.3,-2.9,2.6),(0,0,2.),26,(1,.85,.7),1.2)
    def f(t,dt,u,R_):
        g=ss(2.4,2.6,t);p=sit(A,t,0,-.3,.22);ear(A,p,'R');bite=K(t,(0,0),(.6,0),(.95,1),(1.25,1),(1.6,.2),(2.0,.9),(2.3,.2));tg=JP(A,'chest',(.26,-.55,-.18)).lerp(JP(A,'head',(.16,-.66,.10)),bite);reach(A,p,'L',tg);p['wrL']=(-.2,0,.9);p['curlL']=.45
        p['spine']=(.10+.04*sin(t*6)*(1-g)+.10*g,.02*sin(t*3),-.05);p['head']=(-.05*bump(.1,.8,t)+.05+.13*g,-.08+.2*g,.10*sin(t*3.2)*(1-g));p['shrug']=K(t,(.1,0),(.5,.6),(1.4,.1),(2.5,.7));e=mxe(ex('happy',1.),ex('embarrassed',.9),g);e['open']=0;e['lx']=-.2+.7*g;e['ly']=.4*g;p['face']=talk(e,t);A.pose(p,dt);b.matrix_basis=A.JM['wrL']@T(-.03,-.05,-.26)@R('X',.4)
        if t<2.4:Look((1.9-u*.8,1.75+u*.1,4.6-u*.5),(-.02,1.72,-.2),34,-.03,focus=(.05,1.95,.1),f=1.3)
        else:Look((-1.0,1.05,3.3-u*.2),(.05,1.35,-.1),40,.06,focus=(0,1.3,.1),f=1.6)
    return [A],f
def bump(a,b,t):return F7.bump(a,b,t)
def momset(sid):
    s=stage(sid);A=Char('CH03');return s,A
def mom1():
    s,A=momset('mom1');la=held(A,G8.model(DB['Weapons']['WP_23']['model']));la.rotation_euler=(PI*.98,0,0);la.location=(.05,-.02,-.2);area((1.8,-2.8,3.2),(0,0,2.3),40,(1,.86,.66),1.2)
    def f(t,dt,u,R_):
        q=ss(.15,.6,t);p=std(A,t,.05,.05,.10,y=.38);p['spine']=(.18-.12*q,0,-.10*q);c_=JP(A,'chest',(-.30,-.62,-.42))+V((.07*cos(t*5.5),.05*sin(t*5.5),0))*(1-.8*q);reach(A,p,'R',c_);p['wrR']=(.5,0,0);p['curlR']=1.;p['armL']=K(t,(.2,(.35,.12,.4,1.2)),(.9,(.9,.08,.8,1.75)),(2.2,(.75,.10,.8,1.7)));p['head']=(.22-.24*q+.05*ld(t),.10+.12*q,K(t,(.3,0),(.8,.12),(1.6,-.04),(2.2,.08)));e=mxe(ex('happy',.7),ex('happy',1.),q);e['open']=0;e['ly']=.4*(1-q);e['lx']=.2;p['face']=talk(e,t);A.pose(p,dt)
        Look((2.6-u*.5,2.35+u*.1,5.0-u*.5),(.18,2.12,.2),34,.02,focus=(.1,2.5,.4),f=1.3)
    return [A],f
def mom2():
    s,A=momset('mom2');area((-2.2,-3.0,3.4),(0,0,2.4),44,(1,.86,.66),1.2);la=held(A,G8.model(DB['Weapons']['WP_23']['model']),'R');la.rotation_euler=(PI*.98,0,0);la.location=(.05,-.02,-.2)
    def f(t,dt,u,R_):
        d=ss(2.3,2.8,t);p=std(A,t,-.35,-.05,-.12,y=.38);p['spine']=(.05+.08*d,.02*sin(t*2),.08*sin(t*1.3));p['head']=(-.04+.08*ld(t)+.30*d,-.10+.14*sin(t*1.3)*(1-d)-.12*d,.07*sin(t*1.9)*(1-d)+.10*d);p['armL']=K(t,(.1,(.8,.10,.7,1.6)),(.8,(1.05,.35,.4,1.2)),(1.6,(.8,.08,.8,1.7)),(2.4,(.85,.02,1.0,1.95)));p['armR']=K(t,(.2,(.7,.12,.3,1.0)),(1.2,(.9,.2,.3,1.1)),(2.3,(.6,.1,.4,1.1)));p['curlR']=1.;p['curlL']=.4;e=mxe(ex('happy',.95),ex('sad',.75),d);e['open']=0;e['ly']=.55*d;p['face']=talk(e,t);A.pose(p,dt)
        if t<2.3:Look((-2.3+u*.8,2.45,5.4-u*.9),(-.38,2.2,.1),34,-.02,focus=(-.35,2.55,.4),f=1.4)
        else:Look((.60-u*.3,2.70,4.0-u*.25),(-.33,2.28,.2),34,.05,focus=(-.35,2.5,.35),f=1.1)
    return [A],f
def sad():
    s,A=shoplit('sad');phoneR(A);area((-1.4,-2.8,2.4),(0,0,2.),30,(.6,.78,1),1.);rn=Rain(0,-2.6,3,.6,260,5)
    def f(t,dt,u,R_):
        w=bump(1.3,2.6,t);q=ss(2.6,3.2,t);p=sit(A,t,0,-.3,-.18);p['spine']=(.30-.16*q,0,.05);dr=ss(0,.9,t);reach(A,p,'R',JP(A,'head',(-.63,-.30,.10)).lerp(JP(A,'chest',(-.12,-.60,-.42)),dr));p['wrR']=(.3*dr,0,.3+.9*dr);p['curlR']=.6
        p['armL']=(.55,.06,.5,1.1);reach(A,p,'L',JP(A,'chest',(.25,-.45,-.7)).lerp(JP(A,'head',(.24+.14*sin(t*4),-.56,.33)),ss(1.5,1.95,t)*(1-ss(2.3,2.75,t))));p['wrL']=(-.2,0,.6);p['curlL']=.5
        p['head']=(.30-.05*w-.34*q,.10-.10*q,.10-.12*q);p['shrug']=.5*w;e=mxe('sad',ex('determined',.7),q);e['tear']=ss(.6,1.4,t)*(1-.6*q);e['ly']=.8*(1-q);e['open']=0
        if 1.75<t<2.4:e['eye']=.1
        p['face']=e;A.pose(p,dt);rn.tick(t)
        if t<2.0:Look((-2.6+u*.9,1.55,4.2-u*.4),(.02,1.7,-.2),33,-.03,focus=(0,1.95,.1),f=1.2)
        else:Look((.95-u*.25,1.62+u*.1,3.7-u*.35),(.0,1.84,-.15),34,.03,focus=(0,2.0,.1),f=1.0)
    return [A],f
def kanset(sid):
    s=stage(sid);A=Char('CH04');return s,A
def kan1():
    s,A=kanset('kan1');phoneR(A,'L')
    def f(t,dt,u,R_):
        p=std(A,t,0,0,-.25+.2*ss(0,.5,t));ear(A,p,'L',ss(-.4,.3,t));p['armR']=K(t,(.3,(.2,.15,.3,.6)),(.8,(.95,.45,.3,1.3)),(1.5,(.8,.3,.5,1.5)),(1.9,(1.25,.35,.2,.9)),(2.7,(1.1,.4,.2,1.1)),(3.2,(.4,.2,.3,.8)));p['curlR']=K(t,(1.5,.4),(1.9,.05),(2.8,.05),(3.2,.4));p['spine']=(.03+.05*ld(t),.05*sin(t*2),.08*sin(t*1.8));p['head']=(-.03+.08*ld(t),.12*sin(t*1.5),K(t,(0,.12),(.9,-.10),(1.9,.12),(3,-.05)));e=ex('happy',.95);e['open']=0;e['lx']=.3*bump(1.1,1.9,t);p['face']=talk(e,t);A.pose(p,dt)
        if t<1.75:Look((-2.4+u*1.0,1.05,5.8-u*.4),(.05,1.75,0),36,.05,focus=(0,2.3,.35),f=1.5)
        else:Look((1.5-u*.4,2.25,4.1-u*.3),(.10,2.18,0),35,-.04,focus=(0,2.4,.35),f=1.1)
    return [A],f
def kan2():
    s,A=kanset('kan2');phoneR(A,'L')
    def f(t,dt,u,R_):
        q=ss(1.3,1.9,t);p=std(A,t,0,0,.30);ear(A,p,'L',1-.0*q);p['spine']=(.06+.10*q,0,.05);p['head']=(.02+.06*ld(t)+.20*q,.05+.30*q,.05*(1-q)-.08*q);p['armR']=K(t,(.4,(.2,.15,.3,.6)),(1.2,(.6,.1,.8,1.6)),(2.2,(.3,.05,.6,1.2)));e=mxe(ex('happy',.35),ex('sad',.8),q);e['open']=0;e['lx']=-.2+.8*q;e['ly']=.45*q;p['face']=talk(e,t);A.pose(p,dt)
        Look((1.6-u*.5,2.35-u*.1,4.7-u*.7),(.14,2.20,.05),36,-.03,focus=(0,2.4,.35),f=1.0)
    return [A],f
def kan3():
    """he hangs up; someone has been standing behind him all along"""
    s,A=kanset('kan2');phoneR(A,'L');K9=Char('CH05')
    def f(t,dt,u,R_):
        q=ss(.1,.7,t);p=std(A,t,-.62,.3,.18);tg=JP(A,'head',(.63,-.30,.10)).lerp(JP(A,'chest',(.20,-.58,-.30)),q);reach(A,p,'L',tg);p['wrL']=(.3,0,.3+.8*q);p['curlL']=.6;p['spine']=(.10+.12*q,0,0);p['head']=(.10+.20*q-.32*ss(1.2,1.6,t),.1+.0*q,-.06);p['shrug']=.8*ss(1.2,1.6,t);e=mxe('sad',ex('fear',.8),ss(1.15,1.5,t));e['open']=0;e['ly']=.5*(1-ss(1.1,1.4,t));e['lx']=.8*ss(1.15,1.4,t);p['face']=e;A.pose(p,dt)
        k=std(K9,t,1.62,-3.4,-.30,k=.3);k['head']=(.10,0,.10*ss(1.3,1.9,t));k['face']=ex('neutral');K9.pose(k,dt);w=ss(1.0,1.45,t)
        Look((-1.35+u*.25,2.0,4.9-u*.35),(.05,2.08,-.6),38,.03,focus=(lerp(-.62,1.62,w),2.35,lerp(.6,-2.9,w)),f=1.0)
    return [A,K9],f
def jump():
    s,A=shoplit('jump');phoneR(A);rn=Rain(0,-3.2,3,.5,200,5)
    def f(t,dt,u,R_):
        j=ss(.12,.42,t);a=sit(A,t,0,-.3,.1);b=std(A,t,0,.35,.1,spread=.05);air=sin(clamp((t-.16)/.42)*PI);p=dict(b);rt=V(a['root']).lerp(V(b['root']),j);p['root']=tuple(rt);p['hip']=(0,0,lerp(a['hip'][2],-.03,j)+.0-.16*bump(.52,.95,t));p['footL']=step(a['footL'],b['footL'],t,.16,.56,.34);p['footR']=step(a['footR'],b['footR'],t,.19,.58,.30);p['root']=(rt.x,rt.y,.20*air)
        ear(A,p,'R');p['armL']=K(t,(.1,(.4,.1,.3,.7)),(.4,(1.5,1.15,.2,.5)),(1.0,(1.2,.95,.3,1.0)),(1.5,(.9,.65,.3,1.5)),(2.0,(1.0,.75,.3,1.4)),(2.6,(.7,.6,.3,1.6)));p['curlL']=K(t,(.3,.3),(.5,.0),(3,.05));p['spine']=(K(t,(0,.35),(.35,-.10),(.7,.18),(1.2,.05)),.05*sin(t*5)*(t>1.2),0);p['head']=(-.10*j+.05*ld(t),.05,.10*sin(t*4)*(t>1.2));p['shrug']=K(t,(1.1,0),(1.5,1.),(2.2,.7),(2.8,.2));e=mxe(ex('shock',1.),mxe('confused',ex('laughing',.35),.4),ss(1.1,1.6,t));e['open']=0;p['face']=talk(e,t,1.);A.pose(p,dt);rn.tick(t)
        if t<1.3:Look((-2.4+u*1.2,.75,5.6-u*.3),(.05,1.75,.1),42,-.06,focus=(0,2.2,.5),f=2.)
        else:Look((1.35-u*.3,2.0,4.7-u*.3),(.02,1.98,.3),37,.04,focus=(0,2.3,.7),f=1.3)
    return [A],f
def tower():
    s=stage('tower');A=Char('CH01');B_=Box();rn=rain7(-.3,3.5,6,6,1100,12);area((-2.2,-3.0,3.6),(-.3,-4.6,2),90,(.6,.75,1),1.6)
    def f(t,dt,u,R_):
        if t<2.1:
            p=go(A,1.15*ss(-.8,1.6,t)*1.3+.2,-.35,6.3,PI-.12);B_.carry(A,p);p['head']=add3(p['head'],(-.34*ss(.3,1.1,t),.10*sin(t*2),0));p['face']=ex('fear',.4);A.pose(p,dt);Look((-1.7+u*.7,.55,9.4-u*.8),(.3,4.9+u*1.0,-1.5),60,.05,focus=(-.35,2.4,4.8),f=5)
        else:
            q=t-2.1;p=std(A,t,-.35,4.7,-.15+.0*q);B_.carry(A,p);p['head']=(-.22-.05*q,-.10+.18*ss(.3,1.1,q),.05);p['spine']=(-.05,0,0);e=mxe('suspicious',ex('fear',.7),ss(.3,.8,q));e['open']=0;e['ly']=-.5;p['face']=talk(e,t);A.pose(p,dt);Look((.65-q*.12,1.55,8.9-q*.35),(-.32,1.95,4.7),37,-.04,focus=(-.35,2.35,5.1),f=1.4)
        rn.tick(t)
    return [A],f
def door():
    s=stage('door');A=Char('CH01');B_=Box();rn=rain7(-1,-2,6,6,900)
    def f(t,dt,u,R_):
        v=1.55*t-.10*t*t+.2;p=go(A,v,-5.1,-3.75,PI/2-.30);B_.carry(A,p);h=sin(ss(1.2,2.8,t)*PI*1.6);p['head']=add3(p['head'],(-.06+.05*ld(t),-.30-.55*h,.05*h));e=mxe('confused',ex('happy',.35),ss(.6,.9,t)*(1-ss(2.1,2.6,t)));e['open']=0;e['lx']=-.4*h;p['face']=talk(e,t,1.);A.pose(p,dt);rn.tick(t);x=p['root'][0]
        Look((2.0-u*.7,.95+u*.5,1.4-u*.4),(x*.55-.75,1.85,-3.4),50,.03,focus=(x,2.2,-3.2),f=2.4)
    return [A],f
def boxed(sid,rainy=1,fn=None):
    s=stage(sid,fn);A=Char('CH01');B_=Box();rn=rain7(.6,-1.2,5,5,700) if rainy else None;return s,A,B_,rn
def label():
    s,A,B_,rn=boxed('label');area((-1.4,.2,2.8),(.6,1.4,2.),34,(.8,.88,1),1.2)
    def f(t,dt,u,R_):
        q=ss(.7,1.3,t);p=std(A,t,.6,-1.4,-.14);B_.carry(A,p,-.52,-.62,-.22*(1-q));p['spine']=(.10-.12*q,0,0);p['head']=(.34-.26*q+.02*sin(t*24)*q,.04,.05*q);p['shrug']=.8*q;e=mxe(ex('suspicious',.6),ex('shock',.8),q);e['open']=0;e['ly']=.9-.75*q;e['lx']=0;e['noblink']=t>.8;e['smile']=-.55;p['face']=talk(e,t);A.pose(p,dt);rn.tick(t)
        Look((.05+u*.25,1.55+u*.75,3.5-u*.8),(.58,lerp(1.78,2.12,ss(.5,1.6,t)),-1.0),35,.06-u*.04,focus=(.6,lerp(1.65,2.35,ss(.7,1.2,t)),-.75),f=1.3)
    return [A],f
def open_():
    s,A,B_,rn=boxed('open',fn=F9.FN['label']);g=point((0,0,0),0,(.25,.6,1),.12);Cb=blocky_cubes(46,.35,1.6,(0x7fd8ff,0x4a90ff),3);Mg=FV7.magic(.30);Mg.rotation_mode='XYZ'
    def f(t,dt,u,R_):
        q=ss(.45,1.0,t);o=ss(.12,.65,t);p=std(A,t,.6,-1.4,-.14);B_.carry(A,p,-.46,-.62);B_.op(o);p['spine']=(.12-.24*bump(.55,1.5,t),0,0);p['head']=(.40-.20*q,.04,.0);p['shrug']=q;e=mxe('suspicious',ex('shock',1.),q);e['ly']=.9;e['lx']=0;e['noblink']=1;e['smile']=-.55;p['face']=e;A.pose(p,dt);c=B_.P.matrix_basis.translation;g.location=c+V((0,-.02,.42));g.data.energy=15*q*(1+.15*sin(t*21));Mg.location=c+V((0,0,.44));k=max(.001,q);Mg.scale=(k,k,k);Mg.rotation_euler=(0,0,t*1.5);Cb.tick(t*1.5,c.x,(c.z+.35) if q>.1 else -40,-c.y,1.2);rn.tick(t)
        Look((2.1-u*.5,3.5-u*.3,2.5-u*.4),(.55,1.98,-1.0),38,-.05,focus=(.6,2.3,-.9),f=1.7)
    return [A],f
def blocky_cubes(n,R0,h,col,seed=3,size=.045):
    import blocky;return blocky.Cubes(n,R0,h,col,seed,size,5)
def ghostlight(s,k):pass
def behind():
    s,A,B_,rn=boxed('behind');B_.op(1);K9=Char('CH05');area((-3.0,1.2,4.2),(-2.8,2.6,2.),170,(.55,.7,1),1.4)
    def f(t,dt,u,R_):
        a=ss(1.3,1.6,t);p=std(A,t,1.55,1.5,.30);B_.carry(A,p,-.46,-.62);p['head']=(.26-.24*a,-.62*ss(1.45,1.9,t),.0);p['spine']=(-.05*a,0,-.12*a);p['shrug']=a;e=mxe(ex('shock',.7),ex('fear',1.),a);e['open']=.2*a;e['ly']=.9-1.*a;e['lx']=-.9*ss(1.4,1.7,t);e['noblink']=1;p['face']=e;A.pose(p,dt)
        k=go(K9,.95*t,-3.3,-4.2,.42);k['head']=(.10,0,0);k['face']=ex('neutral');K9.pose(k,dt);rn.tick(t);w=ss(.7,1.05,t)*(1-ss(1.6,1.95,t))
        Look((3.0-u*.25,2.05,4.5-u*.35),(-.35,2.0,-.6),40,.03,focus=(lerp(1.55,-2.8,w),2.3,lerp(1.9,-2.9,w)),f=1.4)
    return [A,K9],f
def kil1():
    s=stage('kil1');K9=Char('CH05');rn=rain7(.3,-2.5,5,5,900)
    def f(t,dt,u,R_):
        p=go(K9,.88*t+.1,.35,-4.3,0);p['head']=add3(p['head'],(.12-.05*ld(t)+.08*bump(1.8,2.6,t),0,K(t,(1.7,0),(2.3,.16),(3.1,.12))));p['armR']=K(t,(1.5,p['armR']),(2.3,(.95,.18,.2,.55)));p['curlR']=K(t,(1.6,.4),(2.4,.0));p['wrR']=(0,0,-1.2*ss(1.6,2.3,t));p['face']=ex('neutral');K9.pose(p,dt);rn.tick(t);z=-p['root'][1]
        if t<1.7:Look((-1.3+u*.5,.42,1.7),(.38,2.35,-3),50,.07-u*.05,focus=(.3,2.5,z+.4),f=2.)
        else:Look((1.55-u*.4,1.95,z+4.3-u*.2),(.35,2.08,z),39,-.05,focus=(.35,2.55,z+.5),f=1.3)
    return [K9],f
class Chain:
    """V8.1 โซ่มืด: glowing links that fly from a hand and close round a target"""
    def __init__(s,n,h=0x9a4cff):
        a=mat('chn',0x2a2238,metal=.9,rough=.3);b=glow('chg%x'%h,h,4.);s.L=[]
        for i in range(n):o=tubem([(cos(x)*.040,0,sin(x)*.075) for x in np.linspace(0,2*PI,13)],.018,b if i%4==0 else a,6);s.L.append(o)
    def tick(s,a,b,e,sag=.25,t=0,wob=.10):
        a,b=V(a),V(b);n=len(s.L);d=(b-a);sd=d.cross(V((0,0,1))).normalized();P=[a+d*(q*e)+V((0,0,-sag*4*q*(1-q)*e))+sd*wob*sin(q*9-t*16)*(1-q*.4) for q in np.linspace(0,1,n+1)]
        for i,o in enumerate(s.L):v=P[i+1]-P[i];o.location=(P[i]+P[i+1])/2;o.rotation_euler=(v.to_track_quat('Z','Y').to_matrix()@R('Z',PI/2*(i%2)+.3).to_3x3()).to_euler();k=max(.2,v.length/.125);o.scale=(1,1,min(k,1.6));o.hide_render=e<.02 or v.length<.012
    def ring(s,c,r,t,z=.0,on=1.,ph=0):
        n=len(s.L)
        for i,o in enumerate(s.L):a=i/n*2*PI+ph;o.location=V(c)+V((cos(a)*r*on,sin(a)*r*.75*on,z+.05*sin(a*2)));o.rotation_euler=(R('Z',a+PI/2)@R('Y',PI/2)@R('Z',PI/2*(i%2))).to_euler();o.scale=(1,1,1);o.hide_render=on<=0
def chain():
    """he runs; the dark chain is faster"""
    s=stage('beg');A=Char('CH01');K9=Char('CH05');rn=rain7(0,-3.5,6,6,900);C1=Chain(46);C2=Chain(28);C3=Chain(28);gl=point((0,0,0),0,(.6,.3,1),.2);sp=Sparks(30,0xb070ff,4)
    def f(t,dt,u,R_):
        hi=.98;s_=4.2*min(t,hi)+(0 if t<hi else .10*(1-math.exp(-(t-hi)*9)));p=go(A,s_,1.75,.6,PI+.30,1.);p['face']=ex('fear',1.);p['head']=add3(p['head'],(-.1,K(t,(.3,0),(.65,.5),(.95,.1)),0));A.wind=np.array((0,0,0))
        if t>=hi:
            q=t-hi;w=ss(0,.22,q);p['spine']=add3(p['spine'],(-.55*w+.25*ss(.4,1.,q),0,.10*sin(q*22)*(1-ss(.5,1.2,q))));p['armL']=tuple(lerp(a,b,w) for a,b in zip(p['armL'],(.15,.18,.3,.55)));p['armR']=tuple(lerp(a,b,w) for a,b in zip(p['armR'],(.15,.18,.3,.55)));p['head']=(-.35*w+.2*ss(.5,1.,q),.45*w,.1*sin(q*19)*(1-ss(.5,1.1,q)));p['face']=mxe('fear','shock',.5)
        p['face'].update(smile=-1.,open=.32,wide=.6);A.pose(p,dt);k=std(K9,t,-1.15,1.2,PI-.42,spread=.08,stag=.12);k['armR']=K(t,(.1,(.2,.2,.2,.6)),(.45,(-.5,.5,.2,1.0)),(.75,(1.62,.10,.05,.10)),(1.25,(1.55,.10,.05,.15)),(1.6,(1.2,.15,.1,.9)));k['curlR']=K(t,(.5,.9),(.72,0),(1.1,.2),(1.3,1.));k['spine']=(K(t,(.3,0),(.45,-.08),(.75,.22),(1.6,.02)),0,K(t,(.3,0),(.45,-.4),(.8,.35),(1.6,-.1)));k['head']=(.05,.1,0);k['face']=ex('neutral');K9.pose(k,dt)
        h=K9.JM['wrR']@V((0,0,-.25));ch=A.JM['chest'].translation+V((0,0,-.30));e=ss(.70,hi,t)**1.2;C1.tick(h,ch,e,.10+.2*(1-e),t,.16*(1-ss(hi,hi+.25,t)));on=t>=hi-.02;C2.ring(ch,.56,t,0,1. if on else 0,t*1.5);C3.ring(ch+V((0,0,-.30)),.54,t,0,1. if on else 0,-t*1.3);gl.location=ch+V((0,.0,.9));gl.data.energy=(160*math.exp(-max(0,t-hi)*5)+12)*(t>=hi);sp.tick(t-hi if t>hi else -1,ch);rn.tick(t);sx_,sy_=shake(t,hi)
        if t<1.2:Look((.1+u*.4+sx_,2.2+sy_,7.0-u*.8),(.38,1.55,-1.6),47,-.06,focus=(1.2,2,-1.6) if t>.8 else (-1.3,2.4,.8),f=2.2)
        else:x,z=A.JM['head'].translation.x,-A.JM['head'].translation.y;Look((x-1.0+u*.3,1.35,z-3.3+u*.2),(x,1.88,z),42,.07,focus=(x,2.3,z-.4),f=1.5)
    return [A,K9],f
def beg():
    s=stage('beg');A=Char('CH01');K9=Char('CH05');rn=rain7(.4,-4,5,5,800);C2=Chain(16);ky=area((0,0,0),(0,0,0),38,(1,.78,.62),1.2);ev=bx((.30,.02,.18),(0,0,0),mat('env',0xd9b98a),r=.008)
    def f(t,dt,u,R_):
        b=ss(2.3,3.7,t);p=go(A,1.35*(1-b)+.2,.42,-5.55,-.06);z0=.18*math.sin(t*26)*.08;p['spine']=(.20-.26*b+.02*sin(t*23),0,.05);p['armR']=K(t,(.05,(.3,.1,.3,.8)),(.6,(1.25,.05,.30,.45)),(2.0,(1.30,.05,.30,.40)),(2.6,(.95,.05,.5,1.2)),(3.4,(.8,.05,.8,1.7)));p['curlR']=.8;p['armL']=K(t,(.2,(.3,.2,.3,.8)),(.8,(.95,.45,.3,1.3)),(2.2,(1.0,.5,.3,1.3)),(3.0,(.85,.05,.8,1.75)));p['curlL']=.1;p['head']=(.02+.06*ld(t)+.10*bump(1.7,2.3,t),.05+.10*sin(t*2.6),.03*sin(t*21));p['shrug']=.5+.3*sin(t*7);e=mxe('fear',ex('crying',.9),ss(1.6,2.6,t));e['open']=0;p['face']=talk(e,t);A.pose(p,dt);ev.matrix_basis=A.JM['wrR']@T(.02,-.10,-.26)@R('X',.3);ev.hide_render=t>2.35
        k=std(K9,t,-1.05,-1.0-.7*b,PI-.22);k['armR']=(.2,.12,.2,.4);k['face']=ex('neutral');K9.pose(k,dt);rn.tick(t);z=-p['root'][1];aim7(ky,(1.7,2.7,z+2.2),(.42,2.2,z))
        if t<2.2:Look((.85-u*.5,2.15,1.6-u*.6),(.12,2.05,-4.2),36,-.02,focus=(.42,2.35,z+.4),f=1.5)
        else:Look((1.3-u*.25,1.55,z+3.4-u*.2),(.42,1.98,z),38,.05,focus=(.42,2.3,z+.4),f=1.1)
    return [A,K9],f
def ringc():
    s=stage('ringc',F9.FN['kil1']);ky=area((-1.6,4.2,3.0),(.45,5.75,2.2),42,(.8,.86,1),1.2);rd=area((1.5,4.3,1.6),(.45,5.6,2.2),6,(1,.2,.15),.6);A=Char('CH01');K9=Char('CH05');rn=rain7(.4,-4.6,3,3,500)
    def f(t,dt,u,R_):
        q=ss(.25,.65,t);p=std(A,t,.45,-5.75,.08);p['spine']=(-.10,0,0);p['head']=(.02+.05*q,-.14*q,.02*sin(t*24)+.05*q);p['armL']=(.75,.1,.6,1.6);p['armR']=(.7,.1,.6,1.6);p['shrug']=.7;e=mxe(ex('fear',.9),ex('shock',.8),q);e['open']=0;e['tear']=.8;e['lx']=-.55*q;e['ly']=.65*q;e['noblink']=1;p['face']=talk(e,t);A.pose(p,dt)
        k=std(K9,t,-.75,-3.4,PI-.35);reach(K9,k,'R',P7(.02,1.92+.02*sin(t*2),-4.05));k['wrR']=(.3,0,.2);k['curlR']=.35;k['face']=ex('neutral');K9.pose(k,dt);rn.tick(t);hp=K9.JM['wrR']@V((0,-.03,-.19));hx,hy,hz=hp.x,hp.z,-hp.y
        if .95<=t<1.7:Look((hx+.55,hy+.28,hz-1.05+.12*(t-.95)),(hx,hy+.02,hz),34,.05,focus=(hx,hy,hz-.08),f=1.6)
        else:Look((.75+u*.12,2.22,-2.0-u*.4),(.42,2.08,-5.4),33,.04,focus=(.45,2.3,-5.35),f=1.0)
    return [A,K9],f
def kil2():
    s=stage('kil2');s.nofx=('rb','cb');K9=Char('CH05');wp=G8.grab(K9,'WP_10');rn=rain7(0,.5,5,5,700);gl=point((0,0,0),0,(.6,.25,1),.15);Cb=blocky_cubes(60,1.1,2.6,(0xb060ff,0xe0c0ff),6,.05)
    def f(t,dt,u,R_):
        e=ss(1.5,2.3,t);p=std(K9,t,0,0,.12,spread=.07);p['armR']=K(t,(.2,(.15,.25,.2,.35)),(1.0,(.35,.45,.2,.9)),(1.6,(.5,.5,.2,1.1)),(2.4,(1.25,1.62,.1,.35)),(3.4,(1.35,1.66,.1,.30)));p['wrR']=(K(t,(1.4,-.3),(2.3,-.7)),0,0);p['curlR']=1.;p['armL']=K(t,(.2,(.1,.15,.2,.4)),(.9,(1.15,.15,.2,.8)),(1.7,(.9,.25,.2,.9)),(2.4,(-.2,.5,.3,.7)));p['curlL']=.1+.6*e;p['wrL']=(0,0,-1.1*(1-e));p['spine']=(.05+.05*ld(t)-.10*e,0,-.15*e);p['head']=(.10+.05*ld(t),-.08,.13*bump(.3,2.0,t));f_=ex('neutral');f_['glow']=e;p['face']=f_;K9.pose(p,dt);wp();rn.tick(t);h=K9.JM['wrR']@V((0,0,-.2));gl.location=h+V((.3,-.4,.8));gl.data.energy=90*e*(.85+.15*sin(t*19));Cb.tick(t*1.4,0,.0 if e>.05 else -40,0,1.3)
        if t<1.6:Look((-1.3+u*.4,2.45,4.5-u*.3),(-.02,2.28,0),37,-.05,focus=(0,2.6,.45),f=1.2)
        else:Look((-1.5+u*.5,.5,5.3-u*.2),(-.42,2.40,0),56,-.08,focus=(0,2.6,.4),f=2.)
    return [K9],f
def push():
    s=stage('push');s.nofx=('rb','cb');A=Char('CH01');K9=Char('CH05');rn=rain7(1,-4,5,5,800);gl=point((0,0,0),0,(.6,.3,1),.3);sp=Sparks(70,0xc090ff,7);wv=[tubem([(cos(a),0,sin(a)) for a in np.linspace(0,2*PI,41)],.018,glow('wv',0xa060ff,5.),6) for _ in range(3)];h=.26;ph=FV7.phoneobj(F7.screen('mom6','แม่'));ph.scale=(.6,)*3
    def f(t,dt,u,R_):
        d=max(0,t-h);q=ss(h,h+.7,t);H=P7(1.55,1.26+2.6*d-1.75*d*d,-5.6-3.3*min(1,d*.85)**.85);p=free(A,H,.18,-1.15*q,(.16,-.1-.45*q,-1.18+.25*q),(-.18,-.05-.25*q,-1.18+.12*q));p['spine']=(-.1+.65*bump(h,h+.5,t)+.15*q,0,0);p['armL']=tuple(lerp(a,b,q) for a,b in zip((.7,.1,.6,1.5),(1.75,.25,.1,.35)));p['armR']=tuple(lerp(a,b,q) for a,b in zip((.7,.1,.6,1.5),(1.55,.45,.1,.45)));p['curlL']=p['curlR']=.05;p['head']=(.25*q,0,.1*q);e=mxe('fear','shock',.6);e['noblink']=1;e['tear']=.8;p['face']=e;A.pose(p,dt)
        if t<h:p2=feet(A,1.55,5.6,.18)
        k=std(K9,t,.55,-2.7,PI-.16,spread=.1,stag=.2);k['armR']=K(t,(0,(.9,.2,.1,1.5)),(.16,(.6,.35,.1,1.9)),(h,(1.62,.02,.02,.05)),(1.7,(1.55,.05,.05,.15)));k['curlR']=0.;k['wrR']=(-1.1*ss(.1,h,t),0,0);k['spine']=(K(t,(0,0),(.16,-.1),(h,.25),(1.2,.12)),0,K(t,(0,0),(.16,-.3),(h,.3),(1.4,.1)));k['armL']=(-.4,.3,.2,.8);k['face']=ex('neutral');K9.pose(k,dt);c=P7(1.0,2.0,-3.9);gl.location=c;gl.data.energy=520*math.exp(-d*3.5)*(t>=h-.03);sp.tick(d if d>0 else -1,c)
        for i,o in enumerate(wv):w=(d-i*.07)/.45;o.hide_render=not 0<w<1;k_=.25+1.35*max(0,w)**.7;o.location=c+V((.35*w,1.4*w,0));o.scale=(k_,max(.05,1-w)*2,k_)
        ph.location=P7(2.05+.5*d,2.1+2.5*d-1.7*d*d,-5.2-1.6*d);ph.rotation_mode='XYZ';ph.rotation_euler=(d*5,d*2,1+d*3);rn.tick(t);a,b=shake(t,h,.09)
        Look((2.9-u*.5+a,1.35+u*.4+b,-.3-u*.5),(1.45,2.05+.5*min(1,d),-5.4),50,.08-u*.05,focus=(1.5,2.2,-5.6),f=3)
    return [A,K9],f
def fall():
    s=stage('fall');s.tick(.1,.1);bpy.context.view_layer.update();[setattr(c,'hide_render',True) for e in bpy.data.objects if e.type=='EMPTY' and abs(e.scale[0]-1.3)<.01 for c in e.children_recursive];PH=FV7.phoneobj(F7.screen('mom6','แม่'));PH.scale=(.62,)*3;PH.rotation_mode='XYZ';A=Char('CH01');area((1.5,3.6,3.0),(.2,1.2,.3),60,(.75,.86,1),1.4)
    def f(t,dt,u,R_):
        q=ss(.9,2.0,t);H=P7(.2,.25,-1.0);p=free(A,H,.0+.10*sin(t*1.3),-PI/2+.10,(.22,-.32+.10*sin(t*2.6),-1.08),(-.20,-.12+.10*cos(t*2.2),-1.14),.12+u*.3);p['spine']=(-.12+.05*sin(t*2),.05*sin(t*1.7),0);p['armR']=(1.0+.15*sin(t*3.1),.85,.1,.35);p['armL']=(1.0+.55*q,.65-.45*q,.1,.3-.15*q+.08*sin(t*3));p['curlL']=.1+.1*sin(t*3);p['curlR']=.2;p['head']=(.18+.10*q,.28*q,.1);e=mxe(ex('fear',.6),ex('crying',.9),ss(.8,1.8,t));e=mxe(e,ex('sad',.6),ss(2.4,3.,t));e['tear']=1.;e['open']=0;e['lx']=.5*q;e['noblink']=1;p['face']=talk(e,t);A.wind=np.array((0,0,26.));A.pose(p,dt);PH.location=A.JM['wrL']@V((0,-.1,-.62-.18*sin(t*2.2)-.45*u));PH.rotation_euler=(-PI/2+.35+.2*sin(t),.15*sin(t*2),.2+t*.35)
        if t<1.9:Look((1.6-u*.8,6.6-u*1.2,-.9-u*.3),(-.15,.4,-1.7),46,.2-u*.35,(0,0,-1),(.1,.8,-2.1),1.4)
        else:Look((.65-u*.15,4.1-u*.5,-1.9),(.16,.5,-2.02),42,-.10+u*.1,(0,0,-1),(.15,.9,-2.1),1.0)
    return [A],f
def mom3():
    """soup for two, a phone that nobody answers"""
    s=stage('mom2');nrg(.50);A=Char('CH03');phoneR(A,'R');bw=mat('bowl',0xf3ead8,rough=.25,coat=.5);sp_=mat('soup',0xe0b860,rough=.1,coat=.6)
    for i,x in enumerate((-.95,.25)):
        o=tubem([(0,0,0),(0,0,.03),(0,0,.16)],[.10,.15,.25],bw,20);o.location=P7(x,1.43,1.75);o=tubem([(0,0,0),(0,0,.01)],[.22,.22],sp_,20);o.location=P7(x,1.592,1.75)
        for j in range(3):bx((.06,.06,.04),P7(x-.08+j*.08,1.60,1.72+.05*(j%2)),mat('tofu',0xfffaf0),r=.01)
    area((2.0,-2.6,3.2),(-.3,0,2.4),34,(.55,.7,1),1.3)
    def f(t,dt,u,R_):
        d=ss(1.9,2.5,t);p=std(A,t,-.35,-.05,-.05,y=.38,k=.6);reach(A,p,'R',JP(A,'head',(-.63,-.30,.10)).lerp(JP(A,'chest',(-.12,-.62,-.42)),d));p['wrR']=(.3*d,0,.3+.9*d);p['curlR']=.6;p['armL']=(.8,.05,.9,1.8);p['curlL']=.6;p['spine']=(.05+.10*d,0,0);p['head']=(.03+.26*d,K(t,(.3,.05),(1.2,-.45),(1.9,-.10)),.06);e=mxe(ex('happy',.35),ex('sad',.95),ss(.9,1.8,t));e['open']=0;e['lx']=K(t,(.5,.2),(1.1,-.6),(1.9,0));e['ly']=.7*d;e['tear']=.5*ss(2.6,3.2,t);p['face']=e;A.pose(p,dt)
        if t<1.7:Look((.95-u*.5,2.35,4.9-u*.4),(-.36,2.05,.4),36,.02,focus=(-.35,2.5,.4),f=1.3)
        else:Look((-1.35+u*.25,2.45,5.4-u*.3),(-.30,1.85,1.0),39,-.05,focus=(lerp(.0,-.35,ss(2.0,2.6,t)),lerp(1.45,2.45,ss(2.0,2.6,t)),lerp(1.8,.35,ss(2.0,2.6,t))),f=1.0)
    return [A],f
def soul(A,t,z=-2,yaw=.05,dy=0):
    p=free(A,P7(0,1.62+sin(t*1.4)*.10+dy,z),yaw+.06*sin(t*.7),.04*sin(t*1.1),(.20,-.14,-1.10),(-.20,.12,-1.02),pit=.75);p['armL']=(.10+.05*sin(t),.62,.2,.35);p['armR']=(.10-.05*sin(t),.62,.2,.35);p['curlL']=p['curlR']=.15;p['spine']=(-.05,0,0);p['br']=sin(t*1.5);return p
def halls(sid):s=stage(sid);A=Char('CH01');area((-2.0,-1.6,3.9),(0,2,2.6),130,(.72,.88,1),1.6);area((2.4,-.4,3.2),(0,2,2.6),60,(1,.72,.5),1.2);return s,A
def void1():
    s,A=halls('void1')
    def f(t,dt,u,R_):
        p=soul(A,t);p['head']=(.30,0,.05);e=ex('sad',.4);e['eye']=0;e['open']=0;p['face']=e;A.wind=np.array((0,0,7.));A.pose(p,dt);Look((3.0-u*2.8,.6+u*1.5,11.5-u*3.6),(0,2.9-u*.3,-8),50,.05-u*.05,focus=(0,2,-2),f=4)
    return [A],f
def void2():
    s,A=halls('void2')
    def f(t,dt,u,R_):
        k=ss(1.2,1.6,t);p=soul(A,t+2.8);p['head']=(.30-.36*k,.28*sin(max(0,t-1.6)*2.2),0);p['armR']=K(t,(1.7,(.10,.62,.2,.35)),(2.4,(1.0,.2,.3,1.2)));p['wrR']=(0,0,-1.*ss(1.8,2.4,t));e=mxe(ex('sad',.4),ex('shock',.55),k);e['eye']=k*1.12;e['open']=.12*k;p['face']=e;A.wind=np.array((0,0,7.));A.pose(p,dt);Look((-1.9+u*.9,1.15+u*.35,3.6-u*.5),(0,2.62,-2.4),46,-.04,focus=(0,2.7,-1.6),f=2)
    return [A],f
def void3():
    s,A=halls('void3')
    def f(t,dt,u,R_):
        q=ss(1.3,1.9,t);p=soul(A,t+6,yaw=.0);p['head']=(.22-.24*q,.28-.24*q,.06);reach(A,p,'L',JP(A,'chest',(.10,-.36,-.22)),ss(.3,.9,t));p['curlL']=.7;e=mxe('sad','crying',ss(.3,1.4,t));e['open']=0;e['lx']=.4-.4*q;e['ly']=.6-.7*q;p['face']=talk(e,t,.5);A.wind=np.array((0,0,7.));A.pose(p,dt);Look((.95-u*.45,2.55,1.35-u*.45),(0,2.62,-1.9),35,.03,focus=(0,2.7,-1.6),f=1.1)
    return [A],f
def body():
    """another body is waiting in the light"""
    s,A=halls('void2');B=G8.dress('CH02','OF_CH02_B');k_=area((-2.4,-.4,4.2),(0,4.2,2.4),240,(.6,.85,1),1.6);area((2.2,2.2,4.),(0,4.2,2.5),160,(1,.62,.3),1.2);Cb=blocky_cubes(90,1.2,3.4,(0xff9a40,0xffd090),5,.05)
    def f(t,dt,u,R_):
        dr=ss(.2,2.6,t);p=soul(A,t+9,z=-1.2-1.0*dr,yaw=PI-.30);p['root']=add3(p['root'],(-.95,0,0));p['footL']=(V(p['footL'][0])+V((-.95,0,0)),*p['footL'][1:]);p['footR']=(V(p['footR'][0])+V((-.95,0,0)),*p['footR'][1:]);p['armR']=K(t,(.2,(.1,.5,.2,.4)),(1.2,(1.45,.12,.1,.25)),(2.4,(1.62,.05,.05,.05)));p['curlR']=.05;p['head']=(0,.05,0);p['face']=ex('shock',.5);A.wind=np.array((0,-6.,4.));A.pose(p,dt)
        b=soul(B,t+3,z=-4.2,yaw=.05,dy=.05);e=ex('neutral');e['eye']=ss(1.95,2.15,t)*1.1;b['head']=(.26-.26*ss(1.7,2.1,t),0,0);b['armR']=(.1,.5,.2,.35);b['face']=e;B.wind=np.array((0,0,8.));B.pose(b,dt);Cb.tick(t*1.6,0,.4,-4.2,1.6)
        Look((-.35+u*.25,2.25+u*.15,3.2-u*2.1),(-.12,2.35,-4.),42,.04-u*.04,focus=(0,2.8,lerp(-1.0,-3.8,ss(.5,1.1,t))),f=1.6)
    return [A,B],f
def lie(A,t,x,z,yaw,q):
    """from flat on the grass to sitting up"""
    p=free(A,P7(x,.24,z),yaw,lerp(-1.32,-.18,q),(.17,-.78,-.16),(-.17,-.84,-.14));f=V((sin(yaw),-cos(yaw),0));r=V((cos(yaw),sin(yaw),0));o=P7(x,0,z);p['footL']=(o+f*lerp(1.12,.86,q)+r*.20,yaw+.25,lerp(-.9,-.25,q));p['footR']=(o+f*lerp(1.12,.98,q)-r*.20,yaw-.25,lerp(-.9,-.3,q));p['spine']=(.05+.35*q,0,0);return p
def wake():
    s=stage('wake');A=G8.dress('CH02','OF_CH02_B');Mi=Char('CH09')
    def f(t,dt,u,R_):
        q=ss(1.15,1.9,t);sk=bump(.1,1.2,t);p=lie(A,t,.45,.2,.35,q);p['spine']=add3(p['spine'],(0,.05*sin(t*17)*sk,0));p['head']=(.10*(1-q)-.05,-.75*ss(1.9,2.4,t),.06*sin(t*17)*sk);p['armL']=tuple(lerp(a,b,q) for a,b in zip((.1,.45,.2,.3),(-.55,.35,.2,.15)));p['armR']=tuple(lerp(a,b,q) for a,b in zip((.1,.45,.2,.3),(-.55,.35,.2,.15)));e=mxe(ex('neutral'),ex('confused',.9),ss(1.8,2.3,t));e['eye']=max(.1,ss(.85,1.15,t)*1.05);e['noblink']=t<1.4;e['eyeR']=None if t>1.4 else e['eye'];e['open']=0;e['lx']=-.6*ss(1.9,2.3,t);p['face']=e;A.pose(p,dt)
        m=kneel(Mi,t,-.85,.35,1.15);a=1-ss(1.2,1.6,t);sh=JP(A,'chest',(-.36,-.12,-.10));reach(Mi,m,'L',sh+V((.06*sin(t*17)*sk,.02,.10)),a);reach(Mi,m,'R',sh+V((-.08+.06*sin(t*17)*sk,-.26,.0)),a);m['armL']=(.75,.05,.8,1.7);m['armR']=(.75,.05,.8,1.7);m['spine']=(.42-.30*q,0,0);m['head']=(.05+.05*ld(t),.12,.08*sin(t*3));e=mxe(ex('fear',.5),ex('happy',1.),q);e['open']=0;m['face']=talk(e,t,1.);Mi.pose(m,dt)
        if t<1.6:Look((1.7-u*.6,1.75,5.5-u*.6),(-.18,.95,.1),38,.03,focus=(-.6,1.6,.4),f=1.6)
        else:Look((1.75-u*.2,1.35,4.6-u*.4),(.02,1.28,.1),38,-.03,focus=(.2,1.6,.3),f=1.6)
    return [A,Mi],f
def JQ(A):h=A.JM['wrL']@V((0,0,-.2));return (h.x,h.z,-h.y)
def hands():
    """these are not my hands"""
    s=stage('wake');A=G8.dress('CH02','OF_CH02_B');Mi=Char('CH09')
    def f(t,dt,u,R_):
        p=lie(A,t,.45,.2,.10,1.);p['head']=(.02 if t<1.2 else .30-.26*ss(1.5,2.1,t),.02,.05*sin(t*3));tr=.012*sin(t*31)
        for sd,g in(('L',1),('R',-1)):reach(A,p,sd,JP(A,'chest',(g*.21,-.78,-.34+tr)));p['wr'+sd]=(-.6,0,1.35*K(t,(.1,-1),(.8,1),(1.2,1)));p['curl'+sd]=K(t,(.7,.1),(1.0,.8),(1.3,.1))
        e=mxe(ex('confused',.8),ex('shock',.8),ss(1.0,1.5,t));e['ly']=.9*(1-ss(1.5,2.,t));e['lx']=0;e['open']=.05+.2*ss(1.2,1.6,t);e['smile']=-.5;pov(A,t<1.2);p['face']=e;A.pose(p,dt);m=kneel(Mi,t,-1.0,.0,1.1);m['head']=(.0,.0,.18);m['armL']=(.75,.05,.8,1.7);m['armR']=(.75,.05,.8,1.7);m['face']=mxe('neutral','confused',ss(.8,1.4,t));Mi.pose(m,dt)
        if t<1.2:Look((.50,1.92+u*.05,.60),(.55,.92,1.12),62,.04,focus=JQ(A),f=1.6)
        else:Look((1.05-u*.25,1.42,3.9-u*.35),(.38,1.42,.2),38,-.03,focus=(.45,1.7,.5),f=1.1)
    return [A,Mi],f
def dragon():
    s=stage('dragon');A=G8.dress('CH02','OF_CH02_B');Mi=Char('CH09');k=area((-1.8,3.0,3.2),(-.3,0,2.2),50,(1,.9,.75),1.4);area((2.6,3.9,3.4),(0,0,2.1),150,(1,.90,.76),2.);WD=[n.inputs[3] for n in s.sc.world.node_tree.nodes if n.type=='MIX' and n.data_type=='FLOAT']
    def f(t,dt,u,R_):
        q=ss(.4,1.1,t)
        if t<1.55:ya,ym=PI-.25,PI+.3
        else:ya,ym=PI-.25,PI+.25
        xa,xm=(-1.0,1.0) if t<1.55 else (-.58,.62);WD[0].default_value=.9 if t<1.55 else .60;p=std(A,t,xa,.2,ya);p['head']=(-.38*q*(1-ss(1.6,1.9,t)),K(t,(1.5,.1),(1.9,.0),(2.9,.35)),.05);p['armL']=K(t,(.4,(.05,.12,.15,.25)),(1.0,(1.9,.45,.2,1.5)),(1.5,(.4,.2,.3,.8)));p['spine']=(-.10*q,0,0);e=mxe(ex('shock',.7),ex('confused',.95),ss(1.5,1.9,t));e['open']=0;e['smile']=-.35;p['face']=talk(e,t);A.pose(p,dt)
        m=std(Mi,t,xm,0.,ym);m['head']=(-.32*q*(1-ss(1.6,1.9,t)),K(t,(1.5,0),(2.0,-.75)),.06);m['armR']=K(t,(.5,(.05,.1,.2,.3)),(1.1,(2.5,.25,.1,.2)),(1.6,(.8,.05,.8,1.7)));m['curlR']=.15;e=mxe(ex('happy',.9),ex('confused',.7),ss(2.6,3.2,t));e['open']=.3*(t<1.6);e['lx']=-.5*(t>1.8);m['face']=e;Mi.pose(m,dt)
        if t<1.55:Look((.3-u*.3,1.75+u*.5,6.4),(.05,5.2-u*.4,-9),60,.03,focus=(0,6,-14),f=9)
        else:Look((2.95-u*.45,1.75+u*.1,-4.5+u*.1),(.0,1.88,0),44,.03,focus=(-.58,2.3,-.25),f=1.2)
    return [A,Mi],f
def note():
    """EP.1 ends on the page he must not lose"""
    s=stage('wake');A=G8.dress('CH02','OF_CH02_B')
    def dr(im,d,f):
        d.rectangle([0,0,900,640],fill='#efe2c4')
        for i in range(7):d.line([40,110+i*80,860,110+i*80],fill='#cdbb96',width=3)
        d.text((70,150),'ห้ามลืม',font=f(170),fill='#2a1c14');d.text((70,350),'ชื่อแม่',font=f(210),fill='#b03020')
    pg=FV7.card(.62,.44,F7.painted('note',900,640,dr,rough=.85),0,0,0);pg.rotation_mode='XYZ';bd=bx((.66,.48,.03),(0,0,0),mat('bdn',0x6a4426,'leather'),r=.01);pc=tubem([(0,0,0),(0,0,.05),(0,0,.30)],[.004,.016,.016],mat('pcl',0x2a2420),8)
    def f(t,dt,u,R_):
        p=lie(A,t,.45,.2,.10,1.);p['head']=(.02 if t<1.7 else .36-.28*ss(1.9,2.5,t),0,.04);c=P7(.45,.98,1.08);Q=T(*c)@R('Z',PI+.05)@R('X',.55);bd.matrix_basis=Q;pg.matrix_basis=Q@T(0,0,.022)@R('X',-PI/2);w=min(1,t/1.5);tip=Q@V((-.20+.42*w,-.185+.008*sin(t*40)*(w<1),.03));lift=ss(1.5,1.8,t);tip=tip+V((-.12,.05,.02))*lift;pc.matrix_basis=T(*tip)@R('Y',-.5)@R('X',.35)
        reach(A,p,'R',tip+V((-.09,.14,.17)));p['curlR']=.8;p['wrR']=(.3,0,.5);reach(A,p,'L',Q@V((-.52,.10,-.03)));p['curlL']=.5;e=mxe(ex('sad',.9),ex('determined',1.),ss(1.8,2.5,t));e['open']=0;e['ly']=.9*(1-ss(1.8,2.3,t));e['tear']=.9;p['face']=e;pov(A,t<1.7);A.pose(p,dt)
        if t<1.7:Look((.47-u*.06,1.97-u*.12,.50),(.45,1.00,1.10),58,.05,focus=(.45,1.0,1.08),f=3.)
        else:Look((-.45+u*.2,1.45,4.0-u*.3),(.42,1.40,.2),38,.03,focus=(.45,1.7,.5),f=1.1)
    return [A],f
# ------------------------------------------------------------------ act 2 : the dungeon to come
def dungeon():
    F7.wetness(0);F7.env('drachenfels_cellar',.10,.4,(.45,.62,1),cam=.03);st=pbr('dst','medieval_blocks_03',2.2,world=1,val=.75,wet=.25);rk=pbr('drk','mossy_rock',2.2,world=1,val=.55,wet=.3);tb(26,.3,50,pbr('dfl','stone_pavers',2.6,world=1,puddle=.9,val=.55),0,-.15,-6,0);r=random.Random(5);L=[]
    for sd in(-1,1):
        tb(1,12,50,st,sd*7.2,6,-6,.02)
        for i in range(6):
            z=5-i*5;x=sd*5.0;tb(1.1,7.4,1.1,st,x,3.7,z,.04);tb(1.6,.5,1.6,st,x,.25,z,.05);tb(1.5,.45,1.5,st,x,7.2,z,.05)
            for k in range(7):a=PI/2*(k+.5)/7;tb(1.0,.95,1.0,st,sd*(5-5*(1-cos(a))),7.4+4.2*sin(a),z,.04,rz=sd*a*.9)
            if i%2==0 or 1:
                tb(.12,.9,.12,F7._rm('tor',0x3a2416,.8),x-sd*.72,2.5,z,.02,rz=sd*.25);fl=FV7.ttube([(x-sd*.84,2.95,z),(x-sd*.85,3.15,z),(x-sd*.86,3.5,z)],[.6,1,.05],F7._rm('flm',0xff8a2a,.4,emit=16),None,.13);l=rl((x-sd*1.15,3.3,z),(0,1.2,z+.5),240,(1,.52,.22),.5);L.append((fl,l,r.uniform(0,9)))
    for i in range(26):q=r.uniform(.3,1.1);tb(q,q*r.uniform(.5,1.2),q,rk,r.choice((-1,1))*r.uniform(3.3,6.4),q*.3,r.uniform(-20,4),.08,rx=r.random(),ry=r.random()*3)
    tb(15,14,.6,st,0,7,-23,.02);w_=F7._rm('dgw',0x3a90ff,.4,emit=3.2);tb(3.4,6.0,.1,F7._rm('dgd',0x1a3a80,.4,emit=.9),0,3.0,-22.65,0);[tb(.16,6.2,.3,w_,q*1.75,3.1,-22.6,.02) for q in(-1,1)];tb(3.6,.16,.3,w_,0,6.2,-22.6,.02);g_=FV7.magic(2.3);pos(g_,0,9.6,-22.5);g_.rotation_mode='XYZ';g_.rotation_euler=(PI/2,0,0);[tb(.9,5-abs(q),.1,F7._rm('dgv',0x2a60c0,.4,emit=1.3),q*3.9,4.6,-22.65,0) for q in(-1,1)]
    rl((0,5,-21),(0,.5,-8),2600,(.25,.5,1),4);rl((0,9,-22),(0,1.5,0),1500,(.25,.5,1),6);rl((0,8,5),(0,1,-3),260,(.6,.72,1),4)
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.energy>=1000:o.visible_glossy=False
    def f(t,u):
        for o,l,p in L:q=1+.16*sin(t*11+p)+.10*sin(t*23+p*2);l.data.energy=240*q;o.scale=(1,1,1)
    return f
def cry7(n,zr,seed=1,h=0x3ae8ff):
    crystals(n,((-4.6,-3.4),(-zr[1],-zr[0]),(0,.2)),h,4.,seed);crystals(n,((3.4,4.6),(-zr[1],-zr[0]),(0,.2)),h,4.,seed+1)
def hero(form=0):return G8.dress('CH02','OF_FORM_REN' if form else 'OF_CH02_D','FM_REN' if form else None)
class Crate:
    """EN_CRATE กล่องฟันหลอ"""
    def __init__(s,k=1.):
        w=mat('crw',0x7a4a26,'wood');w2=mat('crw2',0x5a3418,'wood');g=mat('crg',0xb98a3a,metal=1,rough=.35);tn=mat('crt',0xf6ecd2,rough=.4);gu=mat('cru',0x8a2436,rough=.35,coat=.4);ey=glow('cre',0xffb040,7.);s.k=k;s.b=grp();s.l=grp();s.l.parent=s.b;s.l.location=(0,.36,.62);A=lambda sz,l,m,p,r=.02,ro=(0,0,0):bx(sz,l,m,r=r,par=p,rot=ro)
        A((1.05,.78,.60),(0,0,.32),w,s.b,.05);A((.92,.60,.06),(0,-.02,.625),gu,s.b);[A((.10,.82,.64),(q*.44,0,.32),g,s.b,.02) for q in(-1,1)];A((1.08,.05,.09),(0,-.385,.12),w2,s.b);A((1.08,.05,.09),(0,-.385,.50),w2,s.b)
        for i in range(6):
            if i not in(2,):A((.10,.07,.17),(-.36+i*.145,-.33,.70),tn,s.b,.02)
        A((1.07,.80,.34),(0,-.37,.20),w,s.l,.09);[A((.11,.84,.38),(q*.44,-.37,.20),g,s.l,.03) for q in(-1,1)]
        for i in range(6):
            if i not in(4,):A((.10,.07,.16),(-.36+i*.145,-.72,-.03),tn,s.l,.02)
        for q in(-1,1):A((.19,.05,.11),(q*.22,-.775,.24),ey,s.l,.02,(0,q*.35,0))
        A((.30,.62,.05),(0,-.45,.68),mat('crl',0xd84a5a,rough=.3,coat=.6),s.b,.03,(.12,0,0))
        s.fr=[bx((r_.uniform(.12,.34),r_.uniform(.06,.2),r_.uniform(.10,.3)),(0,0,-9),m,r=.02) for r_ in[random.Random(int(k*100))] for m in(w,w2,g,w,tn,w,g,w2,w,tn,w,w2,g,w)];s.R=random.Random(int(k*77))
        s.v=[V((s.R.uniform(-2.6,2.6),s.R.uniform(-1,3.2),s.R.uniform(1.5,5))) for _ in s.fr]
    def tick(s,t,x,z,yaw,jaw=.4,y=0.,tilt=0.,dead=None):
        """dead: seconds since it broke"""
        if dead is not None and dead>0:
            s.b.location=(0,0,-40)
            for i,(o,v) in enumerate(zip(s.fr,s.v)):
                h=.5+.0;zz=h+v.z*dead-6*dead*dead;o.location=(x+v.x*dead,-z+v.y*dead,max(.08,zz));k=min(dead,.8);o.rotation_euler=(v.x*k*3,v.y*k*3,v.z*k)
            return
        s.b.location=(x,-z,y);s.b.rotation_euler=(tilt,0,yaw);s.b.scale=(s.k,)*3;s.l.rotation_euler=(-jaw,0,0)
class Golem:
    """EN_GOLEM โกเลมหนี้: stacked stone, a stamped bill on its chest"""
    def __init__(s):
        m=F8.tex('glm','mossy_rock',1.4,0x8a86a0,wet=.3);d=F8.tex('glm2','rock_wall_10',1.2,0x6a6478) if os.path.exists('/tmp/claude-0/s/924393148190/scratchpad/v8/tx/rock_wall_10') else m;e=glow('gle',0xff5a2a,6.);A=lambda sz,l,mt,p,r=.12,ro=(0,0,0):bx(sz,l,mt,r=r,par=p,rot=ro);s.g=grp();s.t=grp();s.t.parent=s.g;s.t.location=(0,0,1.5);s.h=grp();s.h.parent=s.t;s.h.location=(0,-.35,1.75)
        for q in(-1,1):A((.85,.95,1.0),(q*.75,0,.95),m,s.g);A((1.05,1.2,.55),(q*.8,-.1,.28),d,s.g)
        A((2.6,1.5,1.5),(0,0,.95),m,s.t,.2);A((1.7,1.2,.6),(0,0,.05),d,s.t,.12);A((1.1,1.0,.95),(0,-.15,.42),m,s.h,.14);[A((.26,.06,.12),(q*.25,-.67,.50),e,s.h,.02,(0,q*.3,0)) for q in(-1,1)];A((.7,.08,.10),(0,-.66,.20),mat('glk',0x120e14),s.h,.02);[A((.5,.5,.5),(q*1.15,.1,1.85),d,s.t,.1,(.3,.4*q,.2)) for q in(-1,1)]
        def dr(im,dd,f):dd.rectangle([0,0,500,360],fill='#d8c9a0');dd.rectangle([16,16,484,344],outline='#a02a1a',width=12);dd.text((70,60),'ค้างชำระ',font=f(110),fill='#a02a1a');dd.text((150,200),'หนี้ -0',font=f(90),fill='#40201a')
        c=FV7.card(.95,.68,F7.painted('bill',500,360,dr,rough=.8),0,0,0);c.parent=s.t;c.rotation_mode='XYZ';c.location=(.35,-.79,1.0);c.rotation_euler=(0,.10,0);s.arm=[]
        for q in(-1,1):
            a=grp();a.parent=s.t;a.location=(q*1.65,0,1.45);A((.75,.75,1.2),(q*.1,0,-.55),m,a);f=grp();f.parent=a;f.location=(q*.1,0,-1.15);A((.95,.95,1.2),(0,0,-.55),d,f,.16);A((.98,.06,.10),(0,-.47,-.35),e,f,.02);s.arm.append((a,f))
    def tick(s,t,x,z,yaw,up=0.,slam=0.,lean=0.,k=1.):
        s.g.location=(x,-z,0);s.g.rotation_euler=(0,0,yaw);s.g.scale=(k,)*3;s.t.rotation_euler=(lean,.03*sin(t*1.6),0);s.h.rotation_euler=(-lean*.6,0,.06*sin(t*2))
        for i,(a,f) in enumerate(s.arm):a.rotation_euler=(-(.15+up*(1. if i==0 else .75)),(-.12 if i==0 else .12),0);f.rotation_euler=(-.35-.5*(up>1)*0,0,0)
def twalk():
    fn=dungeon;s=stage('twalk',fn);A=hero();I=Char('CH07');wa=G8.grab(A,'WP_02');wi=G8.grab(I,'WP_03');cry7(5,(-14,2));fl=[area((0,0,0),(0,0,0),120,(1,.72,.45),1.8),area((0,0,0),(0,0,0),90,(.5,.7,1),1.8)];mo=motes(50,((-3,3),(-2,12),(.3,4)),0xffa050,6.)
    def f(t,dt,u,R_):
        v=1.45
        for c,x,ph,i in((A,-.62,.2,0),(I,.66,.55,1)):
            p=go(c,v*t+ph,x,-8,0);p['curlL']=p['curlR']=1. if i else .6;p['curlR']=1.;p['wrR']=(-.55,0,0)
            if i:p['wrL']=(-.55,0,0);p['armL']=(p['armL'][0]*.6,.28,.2,.35)
            p['armR']=(p['armR'][0]*.6-.05,.28,.2,.35);p['face']=mxe('determined','neutral',.2);p['head']=add3(p['head'],(-.03,K(t,(1.4,0),(2.0,(.34 if i==0 else -.34)),(2.8,0)),0));p['face']['lx']=K(t,(1.4,0),(1.9,(.5 if i==0 else -.5)),(2.8,0));c.wind=np.array((.8*sin(t*2),2.6,0));c.pose(p,dt)
        wa();wi();y=A.JM['root'].translation.y;fl[0].location=(-2.8,y-2.6,3.4);fl[1].location=(2.8,y-2.0,3.6)
        for l in fl:l.rotation_euler=(V((0,y,2))-l.location).to_track_quat('-Z','Y').to_euler()
        mo(t);Look((.55-u*.6,.72+u*.5,-y+5.9-u*.8),(.02,1.70+u*.10,-y),43,.03-u*.03,focus=(0,2.2,-y+.4),f=2.4)
    return [A,I],f
def tfoe():
    s=stage('tfoe',dungeon);Gm=Golem();Cr=[Crate(1.),Crate(.86),Crate(1.12),Crate(.8)];cry7(4,(-12,0));l=area((-3,-1.5,2.6),(0,5,2),260,(1,.6,.35),2);sp=Sparks(40,0xff8040,3)
    def f(t,dt,u,R_):
        r=ss(.1,1.2,t);Gm.tick(t,.2,-6.2,.05,up=K(t,(.6,0),(1.3,1.9),(1.75,1.9),(1.95,.2)),lean=K(t,(0,.55),(1.1,-.10),(1.7,-.12),(1.95,.35)));sx_,sy_=shake(t,1.92,.10,5)
        for i,(c,x,z,ph) in enumerate(zip(Cr,(-1.6,1.55,-.45,2.4),(-3.6,-4.0,-3.0,-5.6),(0,.33,.6,.2))):
            w=(t*1.9+ph)%1;h=max(0,sin(w*PI))*.42*(t>.35+ph*.6);c.tick(t,x+.25*sin(t+i),z+.55*t*(t>.4),(-x)*.12,jaw=.15+.75*abs(sin(t*7+ph*5))*(t>.3),y=h,tilt=.12*cos(w*PI)*(h>0))
        sp.tick(t-1.95 if t>1.95 else -1,P7(.3,.2,-4.9));Look((-.9+u*.5+sx_,.60+u*.15+sy_,2.6-u*.3),(.05,1.95,-4),54,.04,focus=(-.4,.9,-1.4) if t<.8 else (0,2.6,-5.6),f=2.8)
    return [],f
def fight(sid):
    s=stage(sid,dungeon);cry7(4,(-10,2));area((-3.5,-4,4.6),(0,0,1.6),420,(1,.72,.45),2.6);area((3.8,2.6,4.6),(0,0,1.8),330,(.45,.65,1),2.4);return motes(50,((-4,4),(-3,6),(.2,4)),0xffa050,6.)
def clip(st,nm,fr):
    C_=DB['Clips'][st][nm];x=max(0,min(len(C_)-1.001,fr));i=int(x);a,b=C_[i],C_[min(i+1,len(C_)-1)];w=x-i;return {k:(tuple(p+(q-p)*w for p,q in zip(a[k],b[k])) if isinstance(a[k],list) else a[k]+(b[k]-a[k])*w) for k in a}
class Steps:
    """a planted foot never moves; when the body has gone too far it takes a real step with the foot in the air"""
    def __init__(s,lim=.17,T_=.15,h=.13):s.F={};s.lim,s.T,s.h=lim,T_,h;s.last=None
    def __call__(s,p,dt):
        if dt is None or not s.F:
            for k in('footL','footR'):s.F[k]=[V(p[k][0]),p[k][1],None,None,0.,p[k][2]]
        g={k:p[k] for k in('footL','footR')};dt=dt or 0
        def off(k):return (V(g[k][0])-s.F[k][0]).length+.12*abs(sin((g[k][1]-s.F[k][1])/2))*2
        idle=all(s.F[k][2] is None for k in s.F)
        if idle:
            k=max(s.F,key=off)
            if off(k)>s.lim or(off(k)>.05 and s.last is not None and s.last!=k and s.calm>3):s.F[k][2:5]=[V(s.F[k][0]),s.F[k][1],0.];s.last=k
        s.calm=getattr(s,'calm',0)+1 if idle else 0
        for k,f in s.F.items():
            if f[2] is not None:
                f[4]+=dt/s.T;w=min(1,f[4]);e=w*w*(3-2*w);P=f[2].lerp(V(g[k][0]),e);f[0]=V((P.x,P.y,g[k][0][2]+s.h*sin(w*PI)));f[1]=f[3]+(g[k][1]-f[3])*e;pt=.35*sin(w*PI)
                if w>=1:f[2]=None;f[0]=V((P.x,P.y,g[k][0][2]))
                p[k]=(V(f[0]),f[1],pt)
            else:p[k]=(V(f[0]),f[1],0)
        return p
def abd(a,x):return (a[0]-1.6*x,a[1]+x,a[2],a[3]*(1-x))
def tclash():
    mo=fight('tclash');A=hero();wa=G8.grab(A,'WP_02');arc=Arc(0xff8a30,3.2);S1=Sparks(50,0xffa040,3);S2=Sparks(50,0xffa040,5);C=[Crate(1.),Crate(.95),Crate(1.1)];St=Steps();fsh=point((0,0,0),0,(1,.6,.25),.3)
    def swm_():return bpy.data.objects and next(g for g in GR['A']).matrix_basis
    GR['A']=[o for o in bpy.data.objects if o.type=='EMPTY' and o.children and any('gleather' in (c.data.materials[0].name if c.type=='MESH' and c.data.materials else '') for c in o.children)][-1:]
    def f(t,dt,u,R_):
        fr=(t-.35)*24*.95;yaw=PI/2-.55;x0=-1.05
        if t<.35:p=G8.topose(A,clip('edge','Idle',0),x0,0,yaw);p['spine']=add3(p['spine'],(.25*ss(0,.3,t),0,0));p['hip']=add3(p['hip'],(0,0,-.12*ss(0,.3,t)))
        elif fr<41:p=G8.topose(A,clip('edge','Combo',fr),x0,0,yaw)
        else:p=G8.topose(A,clip('edge','Recovery',fr-41),x0,0,yaw)
        p=St(p,dt);p['armR']=abd(p['armR'],.30*(bump(.90,1.18,t)+bump(1.22,1.70,t)))
        p['face']=ex('angry',.85);p['face']['open']=.5*(.4<t<1.9);A.wind=np.array((-2.,1,0));A.pose(p,dt);wa();m=GR['A'][0].matrix_basis;arc.tick(m,1.02,1.36,.35<t<2.1);r=V(p['root']);hits=(.72,1.12,1.68)
        for i,(c,h,(x,z)) in enumerate(zip(C,hits,((.55,.55),(.85,-.55),(1.35,.25)))):
            a=max(0,t-h+.35)/.35;c.tick(t,lerp(x+1.6,x,min(1,a)),z,-PI/2+.3,jaw=.9*abs(sin(t*9+i)),y=.45*sin(min(1,a)*PI*.8)*(a<1.25),dead=t-h)
        S1.tick(t-hits[0] if t>hits[0] else -1,P7(.55,.7,.55));S2.tick(t-hits[1] if hits[1]<t<hits[1]+.5 else t-hits[2] if t>hits[2] else -1,P7(.85,.7,-.55) if t<hits[2] else P7(1.35,.8,.25));lh=max([h for h in hits if h<=t]+[-9]);fsh.location=P7(.8,1.2,.3);fsh.data.energy=420*math.exp(-(t-lh)*10);a,b=shake(t,lh,.05,8);mo(t)
        Look((1.7-u*1.6+a,1.0+u*.35+b,6.2-u*.5),(-.30+u*.30,1.50,0),46,.05-u*.08,focus=(-1.0+u,1.8,.2),f=3.2)
    return [A],f
GR={}
def tiris():
    mo=fight('tiris');I=Char('CH07');wi=G8.grab(I,'WP_03');C=[Crate(1.),Crate(.9)];St=Steps(.17,.13);S1=Sparks(50,0xff70a0,3);S2=Sparks(50,0xff70a0,6);A=[Arc(0xff5a90,3.),Arc(0x3aeeb0,3.)];G=[o for o in bpy.data.objects if o.type=='EMPTY' and len(o.children)==9][-2:]
    def f(t,dt,u,R_):
        fr=t*24*.98;cl=clip('dual','Combo',fr) if fr<40 else clip('dual','Recovery',fr-40);cl['yaw']=lerp(cl['yaw'],2*PI,ss(20.5,29.5,fr)) if fr<21 else lerp(-.17,2*PI,ss(20.5,29.5,fr)) if fr<30 else 0;p=G8.topose(I,cl,.80,0,-PI/2+.55);hp_=.34*bump(23/24,34/24,t);p=St(p,dt) if hp_==0 else p;p['root']=add3(p['root'],(0,0,hp_));p.update({k:(V(p[k][0])+V((0,0,hp_)),*p[k][1:]) for k in('footL','footR')} if hp_ else {});St.F={} if hp_ else St.F;p['armR']=abd(p['armR'],.3*bump(.18,.50,t));p['armL']=abd(p['armL'],.3*bump(.22,.52,t));p['face']=ex('angry',.7);p['face']['open']=.25;p['wag']=1.5;I.wind=np.array((2.,1,0));I.pose(p,dt);wi();hits=(.42,1.22)
        for a,g in zip(A,G):a.tick(g.matrix_basis,.78,1.0,.12<t<1.8)
        for i,(c,h,(x,z)) in enumerate(zip(C,hits,((-.62,.45),(-.85,-.5)))):q=max(0,t-h+.4)/.4;c.tick(t,lerp(x-1.7,x,min(1,q)),z,PI/2-.3,jaw=.9*abs(sin(t*9+i)),y=.5*sin(min(1,q)*PI*.8)*(q<1.25),dead=t-h)
        S1.tick(t-hits[0] if t>hits[0] else -1,P7(-.62,.8,.45));S2.tick(t-hits[1] if t>hits[1] else -1,P7(-.85,.8,-.5));lh=max([h for h in hits if h<=t]+[-9]);a,b=shake(t,lh,.05,8);mo(t);Look((-1.9+u*1.5+a,1.75-u*.7+b,5.7-u*.4),(.10,1.55,0),44,-.05+u*.08,focus=(1.0,2.,.2),f=3.)
    return [I],f
def tgolem():
    mo=fight('tgolem');A=hero();wa=G8.grab(A,'WP_02');Gm=Golem();arc=Arc(0xff8a30,4.);sp=Sparks(90,0xffa040,3);gw=GR.setdefault('g',[]);gw[:]=[o for o in bpy.data.objects if o.type=='EMPTY' and len(o.children)==12][-1:];fsh=point((0,0,0),0,(1,.6,.25),.4);dst=[(bx((1,1,1),(0,0,-9),mat('dust',0xb0a090,alpha=.11),r=.3),random.Random(i).uniform(-2.2,2.2),random.Random(i+50).uniform(-1.4,1.4),random.Random(i+90).uniform(.3,.7)) for i in range(22)];IM=1.62
    def f(t,dt,u,R_):
        sl=.62;Gm.tick(t,1.9,-.3,-PI/2+.35,up=K(t,(0,2.4),(.35,2.5),(sl,.9),(1.2,.7),(IM,.7),(2.0,-.3)),lean=K(t,(0,-.15),(.35,-.2),(sl,.50),(1.3,.35),(IM,.2),(1.95,-.40)),k=.95)
        yaw=PI/2-.35
        if t<.9:p=G8.topose(A,dict(clip('edge','Dodge',(t-.35)*24),mv=0),-.2,0,yaw);d=ss(.35,.75,t);dx=-1.1*d;p['root']=add3(p['root'],(dx,0,.16*sin(d*PI)));p['footL']=(V(p['footL'][0])+V((dx,0,.24*sin(d*PI))),*p['footL'][1:]);p['footR']=(V(p['footR'][0])+V((dx,0,.24*sin(d*PI))),*p['footR'][1:])
        else:
            q=clamp((t-.9)/.62);H=P7(lerp(-1.3,.35,q),1.15+2.3*sin(q*PI*.62)-.9*ss(.8,1.,q)+0,-.05);
            if t<IM+.05:p=free(A,H,yaw,lerp(-.25,.35,q),(.2,-.25+.3*q,-.85),(-.2,.35,-.80),pit=.6);w=ss(.60,1.,q);p['armR']=tuple(lerp(a,b,w) for a,b in zip((2.0,.55,.0,.1),(1.0,.05,.2,.1)));p['wrR']=(lerp(-.8,-.1,w),0,0);p['curlR']=1.;p['armL']=(1.0,.5,.2,.9);p['spine']=(lerp(-.25,.4,w),0,lerp(-.4,.3,w));p['head']=(-.1,-.2,0)
            else:q2=ss(IM+.05,IM+.4,t);p=std(A,t,.35-.1*q2,.05,yaw,spread=.1,stag=.25);p['root']=add3(p['root'],(0,0,1.45*(1-ss(IM+.05,IM+.35,t))));p['footL']=(V(p['footL'][0])+V((0,0,1.45*(1-ss(IM+.05,IM+.35,t)))),*p['footL'][1:]);p['footR']=(V(p['footR'][0])+V((0,0,1.45*(1-ss(IM+.05,IM+.35,t)))),*p['footR'][1:]);p['hip']=(0,0,-.30*bump(IM+.2,IM+.9,t)-.12);p['spine']=(.30,0,.1);p['armR']=(.5,.5,.2,.4);p['wrR']=(-.4,0,0);p['curlR']=1.;p['head']=(-.2,-.2,0)
        p['face']=ex('angry',.95);p['face']['open']=.6*(t>1.1);A.wind=np.array((-2,1.,2 if t>.9 else 0));A.pose(p,dt);wa();arc.tick(gw[0].matrix_basis,.95,1.36,1.25<t<IM+.12);c=P7(1.25,2.4,.35);sp.tick(t-IM if t>IM else -1,c);fsh.location=c+V((-.4,-.5,0));fsh.data.energy=1100*math.exp(-max(0,t-IM)*7)*(t>=IM)
        for o,x,z,q in dst:
            w=(t-sl)/.9;o.hide_render=not 0<w<1
            if 0<w<1:k=q*(.3+1.3*w)*(1-w)**.5;o.location=P7(-.1+x*(.4+w),.12+.6*w*q,z+.2);o.scale=(k,)*3
        a,b=shake(t,sl if t<IM else IM,.10,6);mo(t);Look((-1.9+u*1.2+a,1.05+.7*ss(.9,1.5,t)+b,6.6-u*.6),(lerp(-.75,.05,ss(.95,1.6,t))-.45*bump(.3,1.2,t),1.80+.95*bump(.9,1.95,t),-.1),54,-.05+u*.07,focus=(-.3,2,.2),f=3.6)
    return [A],f
def talden():
    s=stage('void1');nrg(.7);A=Char('CH08');wa=G8.grab(A,'WP_04');area((-2.6,-1.6,4.0),(0,2,2.4),330,(1,.84,.6),2.2);area((2.4,4.4,4.2),(0,2,2.6),330,(.7,.55,1),1.8);mo=motes(60,((-2.5,2.5),(-1,6),(.3,5)),0xffe2a0,5.);fl=pbr('afl','monastery_stone_floor',2.2,world=1,puddle=.7,val=.6);tb(9,.3,30,fl,0,-.15,-8,.02)
    def f(t,dt,u,R_):
        d=ss(1.5,2.2,t);p=go(A,1.35*t*.9+.2,0,-4.2,0);p['armR']=(p['armR'][0]*.4-.08,.26,.2,.3);p['wrR']=(-.75,0,0);p['curlR']=1.;p['head']=add3(p['head'],(.02+.10*d,0,.12*d));e=mxe(ex('happy',.55),ex('happy',.35),d);e['open']=0;e['glow']=.9*d;e['noblink']=t>1.4;p['face']=e;A.wind=np.array((1.5*sin(t*1.4),3.,0.));A.pose(p,dt);wa();mo(t);z=-A.JM['root'].translation.y;Look((-.85+u*.5,.9+u*1.05,z+5.2-u*1.7),(.0,1.90+u*.34,z),41,-.05+u*.05,focus=(0,2.4,z+.45),f=1.8)
    return [A],f
def tform():
    mo=fight('tform');A=hero(1);wa=G8.grab(A,'WP_02');au=[(bx((.035,.035,random.Random(i).uniform(.12,.45)),(0,0,-9),glow('auR',0xff8a30,7.),r=.008),random.Random(i+9).uniform(0,2*PI),random.Random(i+70).uniform(.75,1.7),random.Random(i+33).uniform(0,1),random.Random(i+5).uniform(.8,2.)) for i in range(60)];L=[point(q,0,(1,.5,.18),.5) for q in((-1.4,.9,1.2),(1.4,.9,2.4),(0,-1.2,.2))];Mg=FV7.magic(2.1);Mg.location=(0,0,.05);Mg.rotation_mode='XYZ'
    for m in bpy.data.materials:
        if m.name.startswith('mag'):
            for n in m.node_tree.nodes:
                if n.type=='VALTORGB':n.color_ramp.elements[0].color=(1,.16,.01,1);n.color_ramp.elements[1].color=(1,.5,.12,1)
    def f(t,dt,u,R_):
        e=ss(.35,1.0,t);p=std(A,t,0,0,.12,spread=.14);p['spine']=(K(t,(0,.42),(.45,.50),(.95,-.12),(2.4,-.04)),0,0);p['hip']=(0,0,K(t,(0,-.22),(.45,-.26),(1.,-.05)));p['armL']=K(t,(0,(.45,.15,.5,1.5)),(.45,(.6,.1,.6,1.7)),(1.0,(-.35,.80,.2,.45)),(2.4,(-.25,.65,.2,.5)));p['armR']=K(t,(0,(.35,.15,.4,.9)),(.45,(.5,.1,.5,1.1)),(1.0,(-.20,.75,.2,.35)),(2.4,(-.1,.55,.2,.4)));p['wrR']=(-.5,0,0);p['curlL']=p['curlR']=1.;p['head']=(K(t,(0,.40),(.45,.48),(1.0,-.16),(1.7,.02)),0,0);f_=mxe(ex('neutral'),ex('angry',.8),e);f_['eye']=lerp(.05,1.,ss(.55,.9,t));f_['open']=.55*bump(.6,1.7,t);f_['glow']=.35*e;p['face']=f_;A.wind=np.array((sin(t*5),1.5,24*e));A.pose(p,dt);wa()
        for o,a,r,ph,v in au:q=(t*v+ph)%1;o.location=(cos(a+t)*r,abs(sin(a+t))*r*.8+.35,q*3.8 if e>.1 else -9);k=e*sin(q*PI);o.scale=(k,k,k)
        for l,b in zip(L,(330,330,60)):l.data.energy=b*e*(.88+.12*sin(t*23))
        k=max(.001,e);Mg.scale=(k,k,k);Mg.rotation_euler=(0,0,t*.8);mo(t);a,b=shake(t,.8,.05,4);Look((-.6+u*.6+a,1.15+u*.6+b,5.6-2.3*ss(.6,2.6,t)),(0,1.75+.35*ss(.6,2.4,t),0),42,.04-u*.04,focus=(0,2.3,.4),f=2.)
    return [A],f
def tend():
    mo=fight('tend');A=hero();I=Char('CH07');wa=G8.grab(A,'WP_02');wi=G8.grab(I,'WP_03');Gm=Golem();Gm.tick(0,.2,-4.6,.1,up=-.2,lean=1.05,k=.95);r=random.Random(9);rk=F7.pbr('drk','mossy_rock',2.2,world=1,val=.55,wet=.3)
    for i in range(14):q=r.uniform(.25,.7);tb(q,q*.8,q,rk,r.uniform(-2.8,2.8),q*.25,r.uniform(-3.2,-1.2),.06,rx=r.random(),ry=r.random()*3)
    area((0,3.6,4.8),(0,0,2),420,(1,.5,.2),2.6)
    def f(t,dt,u,R_):
        p=std(A,t,-.48,.05,-.55,spread=.07,stag=.05);p['armR']=K(t,(0,(.5,.35,.2,.8)),(1.0,(.12,.38,.2,.35)));p['wrR']=(-.55,0,0);p['curlR']=1.;p['head']=(-.03,.42,0);p['face']=ex('determined');A.wind=np.array((-1.2,1.5,0));A.pose(p,dt);wa()
        q=std(I,t+1,.48,.0,.55,spread=.07,stag=.05);q['armR']=(.12,.48,.2,.45);q['armL']=(.15,.42,.2,.5);q['wrL']=(-.4,0,0);q['wrR']=(-.45,0,0);q['curlL']=q['curlR']=1.;q['head']=(-.03,-.42,0);q['face']=mxe('determined','suspicious',.35);q['face']['lx']=0;q['wag']=.9;I.wind=np.array((-1.2,1.5,0));I.pose(q,dt);wi();mo(t);Look((-.5+u*.5,1.25+u*.35,4.9+u*1.6),(0,1.95+u*.55,0),44,.0,focus=(0,2.2,.5),f=2.6)
    return [A,I],f
FN={k:globals()['open_' if k=='open' else k] for k in N_ if ('open_' if k=='open' else k) in globals()}
# ------------------------------------------------------------------ runner
def main():
    global SID,W_,SPP,TH,ST_
    SID,W_,SPP,fr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];out=B+'v11/'+sys.argv[5];TH=int(sys.argv[6]) if len(sys.argv)>6 else 4;os.makedirs(out,exist_ok=True);n=N_[SID]
    F=sorted({min(n-1,round(float(x)*24)) for x in fr.split(',')}) if ':' not in fr else list(range(n))[slice(*[int(x) if x else None for x in fr.split(':')])]
    F=[k for k in F if not os.path.exists(f'{out}/{SID}_{k:03d}.jpg')]
    if not F:print('DONE',SID,'nothing');return
    T0=time.time();C_,f=FN[SID]();cy=bpy.context.scene.cycles;cy.max_bounces=3;cy.diffuse_bounces=1;cy.glossy_bounces=2;D_=N_[SID]/24;s=bpy.context.scene;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.render.resolution_x=W_;s.render.resolution_y=W_*16//9;print('build',round(time.time()-T0,1),flush=True);hx=getattr(ST_,'nofx',());T1=time.time()
    f(0,None,0,0);f(0,None,0,0)
    for k in range(-10,max(F)+1):
        t=max(0,k)/24;ren=k in F
        if ren:
            ST_.tick(t,t/D_)
            for o in bpy.data.objects:
                if hx and o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0] and any(o.data.materials[0].name.startswith('v7_'+h) for h in hx):o.hide_render=True
        f(t,1/24,t/D_,ren)
        if ren:
            for c in C_:c.apply(t+1.)
            if hx and k==F[0]:print('HIDDEN',sum(o.hide_render for o in bpy.data.objects),[o.data.materials[0].name for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and ('ph' in o.data.materials[0].name or 'mom' in o.data.materials[0].name)][:9])
            p=f'{out}/{SID}_{k:03d}.jpg';s.cycles.seed=k;s.render.filepath=p[:-4]+f'.t{os.getpid()}.jpg';bpy.ops.render.render(write_still=True);os.replace(s.render.filepath,p)
    print('DONE',SID,len(F),'sec/frame',round((time.time()-T1)/len(F),2),flush=True)
if __name__=='__main__':main()
