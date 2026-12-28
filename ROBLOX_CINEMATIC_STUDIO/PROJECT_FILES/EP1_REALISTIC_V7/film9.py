import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v9')
from sets9 import *
import sets9,edl9
_rm=sets9._rm
film7.E=edl9.E;film7.DUR=edl9.DUR;film7.WHO[21]='นที'
def _env9(k,C={}):
    if k not in C:
        import subprocess
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+f'v9/vf/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4');n=16000//24;r=np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1));r=np.convolve(r,[.25,.5,.25],'same');C[k]=np.clip(r/(np.percentile(r,92)+1e-6),0,1)**.8
    return C[k]
import numpy as np
film7._env=_env9;D='/tmp/claude-0/s/924393148190/scratchpad/';film7.VOICEOVER={1,2,6}
FLT9.update(edge=[1.7],tower=[.5],kil1=[1.75],behind=[.75],push=[.35]);film7.FLT={}
DUR=edl9.DUR;look=film7.look;Y=X[:-3]+'v9/'
def aim(l,a,b):pos(l,*a);l.rotation_euler=(V(b)-l.location).to_track_quat('-Z','Y').to_euler() if 0 else (V((b[0],-b[2],b[1]))-l.location).to_track_quat('-Z','Y').to_euler()
A_=lambda who:film7.amp(who)
def edge():
    S=roof9();K9=killer9();ph=phoneobj(screen('mom6','แม่'));ph.scale=(1.5,)*3;rl((3.5,2.6,-9.4),(1.3,1.5,-6),60,(1,.3,.45),1.2);rl((.3,1.7,-9.2),(1.1,1.2,-7),16,(.5,.7,1),.8);rl((-1.7,4,-7.5),(2,2,-4.6),700,(.5,.65,1),1)
    def f(t,u):
        S['tick'](t);bz=math.exp(-((t%2.0)*2.2)**2)*(t<3.2);pos(ph,1.22+.012*sin(t*90)*bz,1.47,-7.12);rot(ph,.22,PI+.12+.02*sin(t*80)*bz,.05)
        q=ss(1.9,3.4,t);pos(K9['root'],2.05,0,-5.2+q*1.2);rot(K9['root'],0,PI-1.9*q,0);rot(K9['head'],.32*(1-q),.1,0)
        look((1.85-u*.2,1.5,-10.3+u*.5),(1.44,1.98,-6),40,.03,focus=lerp3((1.2,1.5,-7.1),(2.05,2.6,-5),ss(1.5,2.1,t)),f=1.1)
    return f
def lerp3(a,b,q):return tuple(x+(y-x)*q for x,y in zip(a,b))
def ride():
    wetness(1);env('rained-street',.5,1.2,cam=.7);film.street(0);n,g=riders(-14,3.6,0);k=rl((0,0,0),(0,0,1),420,(.5,.7,1),1.2);w=rl((0,0,0),(0,0,1),560,(1,.55,.26),1.2);bokeh(90,((-60,-20),(3,14),(-9,9)),e=26);h=rl((0,0,0),(0,0,1),220,(1,.9,.7),.25)
    def f(t,u):
        x=g(t);fc(n,smile=.3+.3*ss(1.6,2.4,t),brow=-.4,lx=-.2);n['head'].rotation_euler[2]+=.05*sin(t*2)-.2*bump(1.0,2.0,t);aim(k,(x-2.5,4.4,3.6),(x,2,0));aim(w,(x+3.6,3.2,-3.4),(x,2,0));aim(h,(x+1.4,1.3,0),(x+7,.2,0))
        look((x+6.2-u*2.2,.55+u*.75,2.9-u*.9),(x+.1,1.95,.1),37,.05-u*.05,focus=(x,2.5,.2),f=1.5)
    return f
def wetroad():
    for m in bpy.data.materials:
        if m.node_tree and 'ripple' in m.node_tree.nodes:
            for x in m.node_tree.nodes:
                if x.type=='MIX' and x.data_type=='RGBA' and abs(x.inputs[6].default_value[0]-.55)<.01:x.inputs[6].default_value=(.2,.2,.215,1);x.inputs[7].default_value=(.12,.125,.14,1)
                if x.type=='MAP_RANGE' and x.interpolation_type=='SMOOTHSTEP':x.inputs[1].default_value-=.10;x.inputs[2].default_value+=.06
def ride2():
    wetness(1);env('rained-street',.8,1.2,cam=1.0);L=film.street(0);wetroad();n,g=riders(-30,6.5,1);k=rl((0,0,0),(0,0,1),1300,(.5,.7,1),1.4);b2=rl((0,0,0),(0,0,1),420,(1,.65,.35),1);h=rl((0,0,0),(0,0,1),900,(1,.9,.7),.3)
    def f(t,u):
        x=g(t);fc(n);aim(b2,(x-3,5,2.6),(x,1,0));aim(k,(x+4,7,-3),(x,1,0));aim(h,(x+1.4,1.4,0),(x+8,0,0));look((x-8.5+u*3,11-u*2.6,4.2-u*1.2),(x+4.5,0,-.4),46,-.1+.12*u,focus=(x,1,0),f=5)
        for lx,b,l in L:on=abs(lx-x)<16;b['Emission Strength'].default_value=16 if on else 3;l.data.energy=420 if on else 60
    return f
def shoplight():
    n,K_=shopset();ph=phoneobj(screen('mom6','แม่'));inhand(n,ph,'armR',(.0,-.04,.06),(1.45,PI,0));return n,K_,ph
def shopw():
    n,K_,ph=shoplight();rl((5,6,-5),(0,2,0),500,(.5,.65,1),1);tb(.5,7,.5,_rm('fgp',0x08090c,.6),-3.3,2,8.6,.05);[tb(.9,.9,.9,_rm('fgp',0,0),2.9+i*.5,.3+i*.2,8.4,.05) for i in range(2)]
    def f(t,u):film.sit(n,.1);q=ss(.35,.8,t);rot(n['armR'],-.5-.85*q,-.3*q,.15);rot(n['armL'],-.6,0,-.3);rot(n['head'],.3-.1*q,-.2*q,0);fc(n,eye=lerp(.7,1.1,q),smile=-.2+.6*q);look((-1.3+u*.9,1.5,12.8-u*1.2),(.1,2.35,-1),33,0,focus=(0,2.4,0),f=1.6)
    return f
def eat():
    n,K_,ph=shoplight();rl((-.5,2.1,1.5),(0,2.6,0),16,(.6,.8,1),.35)
    def f(t,u):
        film.sit(n,.25);g=ss(2.55,2.7,t);rot(n['armR'],-1.3,-.3,.15);pose_=K(t,(0,(-.5,0,-.3)),(.7,(-.5,0,-.3)),(1.0,(-1.05,.5,.35)),(1.4,(-.8,.5,.2)),(1.8,(-1.05,.5,.35)),(2.55,(-1.0,.5,.35)),(2.75,(-1.2,.55,.45)));rot(n['armL'],*pose_)
        rot(n['head'],-.12*bump(.2,.9,t)+.12*g,-.12+.25*g,.08*sin(t*3)*(1-g));n['torso'].rotation_euler[0]+=-.1*bump(.8,1.6,t)+.12*g;n['torso'].rotation_euler[1]=.02*sin(t*34)*g
        fc(n,'นที',.3,**(dict(smile=-.35,brow=-1,eye=1.2,lx=.8,ly=.6) if t>2.58 else dict(smile=1.2,brow=-.4,browY=.3,eye=.95,lx=-.35)));look((2.3-u*.4,1.35+u*.15,5.0-u*.3),(.0,2.2,-.3),39,-.03,focus=(.05,2.55,.1),f=1.2)
    return f
def mom1():
    S=kit();m=person(OUT['mom']);sp=ttube([(0,0,0),(0,.5,0)],1,pbr('sp','wood_table_worn',1),None,.05);b2=_rm('band',0xf4efe4,.9);h=box((.5,.52,.1),(0,0,-.84),b2,m['armR'],.02)
    def f(t,u):
        q=ss(.1,.55,t);st=(1-q)*sin(t*5);use(m,.05,-.1,.05,.9-.75*q);a=A_('แม่');pose(m,torso=(.10-.05*q,0,.03*sin(t)),head=(.25-.25*q+.1*a,.15*q,.06*q+.04*sin(t*2)),armR=(-1.15+.1*st,.2*st,-.1),armL=K(t,(.2,(-.5,0,-.1)),(.9,(-1.35,.35,.1)),(2.2,(-1.2,.3,.05))));fc(m,'แม่',.6,smile=.2+.75*q,brow=-.35,eye=lerp(.7,1,q),lx=.2,ly=.4*(1-q));steam(S,t);pos(sp,.62+.12*sin(t*5)*(1-q),1.45,1.45+.12*cos(t*5)*(1-q));rot(sp,.25,0,-.2)
        look((3.1-u*.5,1.95+u*.15,5.2-u*.4),(.25,2.15,.4),33,.02,focus=(.1,2.7,.4),f=1.3)
    return f
def mom2():
    S=kit();m=person(OUT['mom']);b2=_rm('band',0xf4efe4,.9);h=box((.5,.52,.1),(0,0,-.84),b2,m['armR'],.02);bk=pbr('bask','weathered_brown_planks',.7)
    ttube([(-1.75,1.3,1.35),(-1.75,1.75,1.35)],[.8,1],bk,None,.55);cols=(0xd8dfe8,0x7f9cc0,0xd98a70,0xeadfc4)
    for i in range(9):tb(.8,.09,.6,pbr('lin%d'%(i%4),'rough_linen',.6,cols[i%4],nor=2),-1.75+rnd(i)*.1-.05,1.76+i*.088,1.35+rnd(i+4)*.1-.05,.03,ry=rnd(i)*.4-.2,rz=rnd(i+7)*.06-.03)
    def f(t,u):
        use(m,-.35,-.1,-.05,-.12);a=A_('แม่');d=ss(2.35,2.9,t);pose(m,torso=(.04+.06*d,0,.03*sin(t*.9)),head=(.1*a+.42*d,-.1+.1*sin(t*1.3)-.25*d,.05*sin(t*1.7)),armL=(-.9,.25,.1),armR=K(t,(0,(-.45,0,-.1)),(2.2,(-.45,0,-.1)),(2.7,(-1.25,.35,.0))));fc(m,'แม่',.6,smile=.9-1.1*d,brow=-.35-.5*d,eye=lerp(.95,.7,d),lx=-.3*d,ly=.8*d);steam(S,t)
        look((-2.6+u*.7,2.7,6.0-u*1.4),(-.45,2.15,.2),33,-.02,focus=(-.35,2.7,.4),f=1.4)
    return f
def sad():
    n,K_,ph=shoplight();g=rl((-.7,1.9,1.6),(0,2.5,0),26,(.5,.74,1),.35);K_.data.energy=120;rl((3,3.4,-1),(0,2.6,0),130,(1,.6,.3),.6);dr=[tball(.025,0,0,0,_rm('drp',0xffffff,.02,trans=1),None,(1,2.4,1)) for _ in range(7)]
    def f(t,u):
        for i,o in enumerate(dr):pos(o,-1.7+i*.33,4.3-((t*1.3+rnd(i)*3)%1.6)**2*2.2,1.15+rnd(i)*.4)
        film.sit(n,-.25);w=bump(1.5,2.7,t);rot(n['armR'],-1.15+.3*w,-.3,.15);rot(n['armL'],*K(t,(1.4,(-.5,0,-.2)),(1.85,(-2.15,.55,.45)),(2.3,(-2.1,.65,.35)),(2.8,(-.6,0,-.2))));q=ss(2.6,3.2,t);rot(n['head'],.32-.05*w-.3*q,.15-.25*q,.08-.1*q);n['torso'].rotation_euler[0]+=.1-.12*q
        fc(n,smile=-.5+1.0*q,brow=-1+.3*q,eye=.8 if t<1.6 else lerp(.45,1,q),lx=-.5+.3*q,ly=.9-.9*q,wet=t>1.0,nob=0);look((-2.5+u*.7,2.15+u*.15,4.1-u*.5),(.05,2.45,-.2),28,-.03,focus=(0,2.6,.15),f=1.0)
    return f
def kanset(p):
    env('vignaioli_night',.3,1.9 if p else 1.7,cam=.55,tint=(.75,.85,1.1));tb(30,.2,30,pbr('kf','stone_pavers',2.4,world=1,puddle=.4),0,-.1,0,0);k=person(OUT['kan']);pass
    rl((-3.5,4.5,3.5),(0,2.2,0),210,(1,.75,.5),1);rl((3.6,4,-3),(0,2.2,0),620,(.5,.68,1),1.2);rl((3,2.4,5),(0,2,0),50,(.7,.8,1),2);[hide(o) for o in k['armRP']];return k
def kan1():
    k=kanset(0);ph=phoneobj();inhand(k,ph,'armL',(.0,.12,-.02),(0,1.3,0))
    def f(t,u):
        a=A_('กันต์');use(k,0,0,0,-.35+.2*ss(0,.5,t));pose(k,armR=(.5,0,-.2),armL=K(t,(0,(-.4,0,.1)),(.35,(-2.55,0,.12)),(3.6,(-2.45,0,.1))),torso=(.02+.06*a,0,.05*sin(t*1.8)),head=(.0+.1*a,.12*sin(t*1.5),.1*sin(t*1.9)-.05));fc(k,'กันต์',2,smile=1.1,brow=-.2,browY=.5*bump(1.9,3.2,t)+.2,lx=.4*bump(1.1,1.9,t))
        look((-1.9+u*.7,1.25+u*.2,6.4-u*.5),(.22,2.35,0),38,.05-u*.03,focus=(0,2.6,.35),f=1.2)
    return f
def kan2():
    k=kanset(1);ph=phoneobj();inhand(k,ph,'armL',(.0,.12,-.02),(0,1.3,0))
    def f(t,u):
        a=A_('กันต์');q=ss(1.25,1.8,t);use(k,0,0,0,.35);pose(k,armR=(.5,0,-.2),armL=(-2.5+1.3*q,0,.1),torso=(.05+.05*q,0,0),head=(.05+.1*a+.18*q,.1+.25*q,.04));fc(k,'กันต์',2,smile=.35-1.1*q,brow=-.7+1.0*q,eye=1-.25*q,lx=-.3+.9*q,ly=.5*q);look((1.7-u*.5,2.5-u*.1,4.4-u*1.0),(.05,2.45,.05),27,-.03,focus=(0,2.6,.35),f=1.0)
    return f
def jump():
    n,K_,ph=shoplight();inhand(n,ph,'armR',(.08,.14,-.05),(0,1.2,0))
    def f(t,u):
        j=ss(.18,.48,t);use(n,0,lerp(-.2,.33,j)+sin(clamp((t-.18)/.45)*PI)*.55,lerp(-.42,.75,j),.1+.2*ss(1.2,1.6,t));sh=K(t,(1.2,(-.6,0,.4)),(1.55,(-1.05,.2,-.35)),(1.9,(-.85,.1,-.3)),(2.3,(-1.1,.2,-.35)),(3,(-.85,.1,-.3)));pose(n,legL=(-1.32*(1-j)+.5*bump(.3,.65,t),0,.12),legR=(-1.32*(1-j)-.4*bump(.3,.65,t),0,-.12),armR=(-2.5+1.5*ss(1.2,1.6,t),0,.02),armL=(-.6*j-1.9*bump(.18,.9,t),0,.4*j+.5*bump(.2,1,t)) if t<1.2 else sh,torso=(.35*bump(-.1,.25,t)+.2*bump(.62,.98,t)+.05,0,.06*sin(t*5)*(t>1.2)),head=(-.15*j+.1*bump(1.2,1.6,t),0,.12*sin(t*4)*(t>1.2)));squash(n,.16*bump(0,.26,t)-.12*bump(.2,.6,t)+.16*bump(.58,.88,t))
        fc(n,'นที',eye=1.35-.2*ss(1.2,1.5,t),browY=1.4-.8*ss(1.2,1.6,t),brow=-.3,smile=.7,nob=1);look((-2.4+u*.7,1.05,7.4-u*.8),(0,2.3,.4),36,-.05,focus=(0,2.9,1.0),f=1.8)
    return f
def tower_():
    """the dead hotel: he is small, the building leans over him, and its sign is lit"""
    wetness(1);env('rooftop_59f',.13,2.6,RC,cam=.11);film7.SID='tower';g=film.s15();clean(['faint']);wetroad();[o.data.__setattr__('energy',o.data.energy*.6) for o in bpy.data.objects if o.type=='LIGHT'];nn=perf.CH[-1]
    ir=pbr('rir','green_metal_rust',1.2,wet=.4);cp=pbr('rcp','concrete_wall_006',2,wet=.6,val=.65,world=1)
    for k in range(5):tb(9.1,.22,.5,cp,0,5.35+k*2.45,-2.85,.03)
    for q in(-1,1):tb(.6,24,.5,cp,q*4.25,12,-2.8,.04)
    def dr(im,d,f):
        d.rectangle([0,0,420,1500],fill='#08060c');d.rectangle([12,12,408,1488],outline='#36d2ff',width=10)
        for i,w in enumerate(('โรง','แรม','จัน','ทรา')):
            b=d.textbbox((0,0),w,font=f(190));d.text(((420-b[2]-b[0])/2,60+i*350),w,font=f(190),fill='#ff3f7a',stroke_width=2,stroke_fill='#ff9ab8')
    tb(2.3,8.0,.4,ir,2.75,11.2,-1.9,.03);card(2.1,7.5,painted('neonv',420,1500,dr,emit=3.0),2.75,11.2,-1.67);[tb(.12,.12,1.2,ir,2.75+q,y,-2.4,.01) for q in(-.8,.8) for y in(8,11.2,14.4)]
    N=[rl((2.6,11,-1.0),(-1.5,5,-2.6),900,(1,.16,.36),6,2),rl((2.0,7.5,-.8),(.2,0,3.4),650,(1,.2,.42),2),rl((2.9,15,-1),(0,12,-3),260,(.15,.65,1),4,1)];wl=rl((-1.7,9.2,-2.6),(-1.7,8.6,2),26,(1,.72,.38),1);win=tb(1.1,1.55,.06,_rm('winlit',0xffb35a,.4,emit=3.2),-1.7,9.15,-2.87,.01)
    fz=rl((3,20,9),(0,0,3),0,(.75,.85,1),5);rl((-4,3,9.5),(.35,1.6,4.6),420,(.5,.68,1),1);B0=[l.data.energy for l in N]
    def f(t,u):
        g(t,u);fz.data.energy=9000*fl9();k=.25 if t<.35 or .5<t<.62 else 1
        for l,e in zip(N,B0):l.data.energy=e*k
        hide(win,t<2.0);wl.data.energy=26*(t>=2.0)
        use(nn,-.35,0,5.4-.7*ss(-.5,1.1,t),PI-.28);pose(nn,armL=(-.95,0,0),armR=(-.95,0,0),head=(-.5*ss(.4,1.2,t),.12*sin(t*2)-.2*ss(2.0,2.4,t),0),torso=(-.1*ss(.4,1.2,t),0,0));fc(nn,'นที',brow=-.8,browY=.6,eye=1.2)
        look((-1.9+u*.35,.55,9.6-u*.5),(.35,5.0+u*1.5,-1.5),62,.05-u*.03,focus=(-.35,2.6,4.8),f=5)
    return f
def nbox(b=1):
    n=person(OUT['nt']);P,op=parcel();boxhold(n,P);return n,P,op
def door():
    S=roof9();n,P,_=nbox();rl((2.5,3.4,4.5),(-2.5,2,-3),700,(.6,.74,1),1.4)
    def f(t,u):
        S['tick'](t);rot(S['door'],0,-1.75*ss(-.9,.15,t),0);w=ss(-.75,1.5,t);x=lerp(-6.0,-1.2,w);s=sin(ss(1.5,2.9,t)*PI*1.5);use(n,x,0,-3.8+w*1.0,PI/2-.75*ss(1.0,1.8,t));pose(n,**HB,head=(-.05,s*.7,0));stride(n,4.8*w,4.8,.46);fc(n,'นที',brow=-.6,smile=.2,lx=s*.8,eye=1.05);look((3.4-u*1.1,1.15+u*.35,3.6-u*.4),(-1.75+u*.6,2.35,-4.4),52,.03,focus=(x,2.5,-3.4),f=2.4)
    return f
def label():
    S=roof9();n,P,op=nbox();rl((-3.5,4.2,-3.8),(0,2.2,-.6),900,(.5,.7,1),1.2);rl((2.4,1.6,2.8),(0,2.2,-.4),90,(1,.75,.55),.9)
    def f(t,u):S['tick'](t);q=ss(.55,1.2,t);use(n,.6,0,-1.4,-.18);n['body'].location.z+=0;pose(n,**HB,head=(.42-.25*q+.03*sin(t*22)*q,.05,.05*q),torso=(.08-.13*q,0,0));fc(n,'นที',eye=lerp(.95,1.35,q),brow=-.8,browY=q,smile=-.7,ly=1-.7*q,nob=1);look((-.3+u*.35,1.2+u*1.5,2.9-u*.55),(.55,2.05+u*.2,-1.2),33,.06-u*.04,focus=(.6,lerp(1.75,2.65,q),-.7),f=1.3)
    return f
def open_():
    S=roof9();n,P,op=nbox();rl((-3.5,4.2,-3.8),(0,2.2,-.6),900,(.5,.7,1),1.2);g=rl((0,0,0),(0,1,0),0,(.12,.5,1),.5);M=magic(.42);M.parent=P;pos(M,0,.60,0);C=blocky.Cubes(46,.42,1.7,(0x7fd8ff,0x4a90ff),3,.03,5)
    def f(t,u):
        S['tick'](t);o=ss(.15,.7,t);q=ss(.5,1.1,t);use(n,.6,0,-1.4,-.18);pose(n,**HB,head=(.42-.12*q,.05,0),torso=(.08-.2*bump(.65,1.4,t),0,0));op(o);fc(n,eye=lerp(1,1.35,q),brow=-.9,browY=q*.7,smile=-.7,ly=.9,nob=1);pos(g,.75,1.75,-.25);g.rotation_euler=(V((.55,1.3,3.0))-g.location).to_track_quat('-Z','Y').to_euler();g.data.energy=70*q;s=max(.001,q*(1+.1*sin(t*7)));M.scale=(s,s,s);M.children[0].rotation_euler=(PI/2,0,-t*1.4) if M.children else (0,0,0);C.tick(t*1.6,.75 if q>.1 else 0,1.7 if q>.1 else -40,-.4,1.2)
        look((2.5-u*.5,4.3-u*.35,2.3-u*.5),(.55,1.95,-1.0),32,-.05,focus=(.6,2.4,-.8),f=1.7)
    return f
def behind():
    S=roof9();n,P,op=nbox();op(1);K9=killer9();g=rl((2.05,1.8,2.6),(1.75,3,1.7),24,(.12,.5,1),.4);rl((4,4,3),(1.2,2,1),130,(.6,.75,1),1.2)
    def f(t,u):
        S['tick'](t);rot(S['door'],0,-1.75,0);use(n,1.75,0,1.7,.35);pose(n,**HB,head=(.28-.24*ss(1.3,1.6,t),-.45*ss(1.45,1.9,t),0),torso=(-.06*ss(1.3,1.6,t),0,0));fc(n,eye=lerp(1,1.4,ss(1.3,1.6,t)),ly=1-ss(1.3,1.6,t),lx=1*ss(1.4,1.7,t),brow=-1,browY=ss(1.3,1.6,t),smile=-.8,nob=1)
        w=ss(.1,2.3,t);pos(K9['root'],-4.3+2.0*w,.03*abs(sin(t*4)),-3.7+2.6*w);rot(K9['root'],0,.8,.02*sin(t*4));foc=ss(.7,1.05,t)*(1-ss(1.6,1.95,t));look((3.9-u*.25,2.2,5.4-u*.35),(-.75,2.4,-.9),38,.03,focus=lerp3((1.75,2.6,2.0),(-3.4,2.7,-2.4),foc),f=1.5)
    return f
def kil1():
    S=roof9();K9=killer9();rl((-3,5,-6.8),(0,2.5,-2),1500,(.5,.66,1),1);rl((4,1.2,1),(0,2.4,-2),190,(1,.25,.4),1);rl((-3.0,1.6,2.5),(0,2.4,-1.5),110,(.5,.5,1),1)
    def f(t,u):
        S['tick'](t);w=ss(-.4,3.6,t);z=-4.2+3.0*w;ph=sin(t*4.2);pos(K9['root'],.35,.035*abs(ph),z);rot(K9['root'],0,-.1,.02*ph);a=A_('ฆาตกร');rot(K9['armL'],ph*.16,0,.08);rot(K9['armR'],-ph*.12,0,-.1);rot(K9['head'],.22-.05*a+.12*bump(1.7,2.5,t),-.1*ss(1.8,2.6,t),.04*sin(t*1.4));look((-1.35+u*.5,.42,1.9+u*.5),(.45,2.55,-3),50,.07-u*.05,focus=(.3,2.6,z+.4),f=2.0)
    return f
def beg():
    S=roof9();n=person(OUT['nt']);K9=killer9();ev=tb(.62,.4,.05,_rm('envl',0xd9b98a,.8),0,0,0,.01);ev.parent=n['armR'];ev.location=(0,-.1,-1.0);rl((-3.5,4.2,-6.6),(0,2.2,-4),900,(.5,.7,1),1);rl((-1.8,2.6,-.2),(.3,2.4,-4.5),170,(1,.7,.5),.8)
    def f(t,u):
        S['tick'](t);b=ss(2.0,3.3,t);z=-3.9-1.75*b;use(n,.45,0,z,-.12);sh=sin(t*28)*.014;q=ss(.1,.6,t);pose(n,armR=(-1.4*q+sh+.25*bump(2.2,2.9,t),0,.12),armL=K(t,(0,(-.3,0,-.2)),(.7,(-.9,0,-.45)),(2.2,(-1.0,0,-.5)),(3.0,(.35,0,-.75)),(4,(.4,0,-.7))),head=(.02+.12*bump(1.7,2.3,t)-.08*b,-.1+.1*sin(t*2.6)+.3*bump(3.3,4.0,t),.03*sin(t*21)),torso=(.14*q-.24*b,0,.03*sin(t*26)*.4));stride(n,-1.75*b,1.75,.36)
        fc(n,'นที',brow=-1.15,smile=-.85,eye=1.15,browY=.3,wet=t>1.6,lx=-.2);pos(K9['root'],-1.15,0,-.15-.6*b);rot(K9['root'],0,PI-.25,0);rot(K9['armR'],-.1,0,-.05);look((.35-u*.3,2.35,3.6-u*1.3),(.25,2.3,-4.6),31,-.02,focus=(.45,2.65,z+.35),f=1.5)
    return f
def ringc():
    S=roof9();n=person(OUT['nt']);rl((-2.4,3.8,-7.0),(.4,2.5,-5.6),420,(.5,.7,1),.8);r=rl((1.6,1.8,-3.4),(.4,2.6,-5.6),36,(1,.12,.1),.4);rl((-1.6,3,-2.6),(.4,2.5,-5.6),60,(.7,.6,1),.8)
    def f(t,u):S['tick'](t);q=ss(.25,.6,t);use(n,.45,0,-5.65,.12);pose(n,armL=(.4,0,-.7),armR=(.2,0,.6),torso=(-.16,0,0),head=(-.02+.1*q,.12-.18*q,.025*sin(t*24)));fc(n,'นที',brow=-1+.5*q,browY=q,eye=.9+.55*q,smile=-.6,wet=1,lx=-.6*q,ly=.6*q,nob=1);r.data.energy=36*(.6+.4*sin(t*9));look((.1+u*.2,2.35,-2.5-u*.45),(.42,2.62,-5.4),25,.05,focus=(.45,2.7,-5.2),f=1.0)
    return f
def kil2():
    S=roof9();K9=killer9();rl((-3,5,-1.8),(0,2.4,0),1400,(.5,.66,1),1);rl((3.2,2,3.5),(0,2.3,.5),120,(1,.25,.4),1);gl=rl((0,0,0),(0,0,1),0,(.5,.12,1),.5);R=blocky.Ribbons(7,1.3,4,[0x8a20ff,0x5a10ff,0xb060ff]);C=blocky.Cubes(50,1.0,1.8,(0xb060ff,0xff4060),6,.03,5);rg=rl((-1.4,1.4,2.6),(-.7,2.1,1.2),60,(.9,.9,1),.4)
    def f(t,u):
        S['tick'](t);a=A_('ฆาตกร');pos(K9['root'],0,0,0);rot(K9['root'],0,.12,0);q=K(t,(.15,0),(.45,-.12),(1.25,1.0),(2.5,1.0),(2.75,1.18),(3.6,1.12));rot(K9['armR'],-1.12*q-.02*sin(t*23)*max(0,q),.0,.30*q);rot(K9['armL'],.25*q,0,.12);rot(K9['head'],.10+.06*a,-.12*q,.06*q+.03*sin(t*1.7));e=ss(1.7,3.0,t);R.tick(max(0,t-1.7)*.9,-.62,1.3,.95,.26*e+.001);C.tick(t*1.4,-.6 if e>.02 else 0,1.4 if e>.02 else -40,.9,1.4);pos(gl,-.8,2.1,1.9);aim(gl,(-1.0,1.6,2.2),(-.2,2.6,.2));gl.data.energy=130*e*(.85+.15*sin(t*19))
        look((-1.35+u*.3,2.75-u*.1,4.9-u*.7),(-.32,2.25,0),33,-.06,focus=lerp3((-.65,1.7,.95),(0,2.7,.4),ss(1.5,1.9,t)*(1-ss(2.6,2.9,t))),f=1.5)
    return f
def push():
    S=roof9();n=person(OUT['nt']);K9=killer9();ph=phoneobj(screen('mom6','แม่'));B=blocky.Ribbons(10,2.2,9,[0xa040ff,0x7a20ff,0xd0a0ff]);C=blocky.Cubes(90,1.4,2.4,(0xb060ff,0xe0c0ff),6,.05,6);gl=rl((0,0,0),(0,0,1),0,(.55,.2,1),.6);rl((-3,3.5,-3),(1,2,-5.5),420,(.5,.7,1),1)
    def f(t,u):
        S['tick'](t);h=.28;q=ss(h,h+.5,t);d=max(0,t-h);z=-5.5-3.0*min(1,d*.8)**.85*(d>0);y=3.0*d-1.55*d*d;use(n,1.55,max(-3,y),z,.25);rot(n['root'],-1.35*ss(h,h+1.1,t),.1,.25*q);pose(n,armL=(.4-2.6*q,0,-.7+1.2*q),armR=(.2-2.5*q,0,.6-1.1*q),legL=(-.9*q,0,.15),legR=(-.5*q,0,-.15),torso=(-.16+.5*bump(h,h+.5,t),0,0),head=(-.02+.35*q,0,0));fc(n,brow=-1,eye=1.3,browY=1,smile=-.9,wet=1,mouth=.7*q,nob=1)
        pos(ph,2.0+.5*d,2.4+2.6*d-1.8*d*d,-5.2-1.6*d);rot(ph,d*5,1+d*3,0);pos(K9['root'],.75,0,-1.7);rot(K9['root'],0,PI-.12,0);rot(K9['armR'],-1.75-.2*q,0,-.1);rot(K9['armL'],.3,0,.2);e=ss(h-.12,h+.1,t);B.g.rotation_mode='XYZ';B.tick(d*3.4,1.5,2.0,-3.6,.34*e*math.exp(-d*1.3)+.001);B.g.rotation_euler=(PI/2,0,t*3);C.tick(t*3,1.5 if e>.1 else 0,1.0 if e>.1 else -40,-4.6,1.3);aim(gl,(1.2,2.0,-3.0),(1.5,2.6,-6));gl.data.energy=900*e*math.exp(-d*1.6)
        look((3.0-u*.4,1.5+u*.5,1.9+u*.2),(1.45,2.35+.55*max(0,y)*.8,-5.6),48,.08-u*.05,focus=(1.5,2.6,-5.8),f=3)
    return f
def fall():
    env('rooftop_59f',.16,1,RC,cam=.04);wetness(1);n=person(OUT['nt']);ph=phoneobj(screen('mom6','แม่'));wl=pbr('fbw','worn_brick_wall',2.6,val=.55);wn=[_rm('fwn%d'%i,c,.3,emit=e) for i,(c,e) in enumerate(((0xffb35a,3),(0x0a0f18,.1),(0x8ec4ff,1.4),(0x0a0f18,.1)))];st=pbr('rcp','concrete_wall_006',2,wet=.6,val=.65,world=1)
    # the hotel front rushes past; street and city far below
    G=empty()
    for s in(-1,):
        tb(1,90,26,wl,-4.6,-30,-6,0,G)
        for f_ in range(26):
            for i in range(6):z=-16+i*3.6;y=12-f_*3.3;tb(.1,1.8,1.6,wn[(f_*7+i*3)%4],-4.08,y,z,.01,G);tb(.4,.16,2.1,st,-4.0,y-1.05,z,.02,G);tb(.3,.14,1.9,st,-4.0,y+1.0,z,.02,G)
            tb(.3,.3,26,st,-4.02,12-f_*3.3+1.6,-6,.02,G)
    bokeh(700,((-30,70),(-78,-62),(-60,50)),e=18,r=(.14,.45));bokeh(300,((8,46),(-60,-14),(-44,30)),8,e=12,r=(.14,.3));tr=[tball(.035,0,0,0,_rm('drp',0xffffff,.02,trans=1),None,(1,1.5,1)) for _ in range(40)]
    rl((3.5,5.5,-3),(0,0,0),800,(.5,.7,1),1);rl((3,-3,1),(0,0,0),420,(1,.5,.22),1.4);g=rl((0,0,0),(0,0,1),34,(.75,.85,1),.4)
    def f(t,u):
        G.location.z=t*19;use(n,.2,0,.1);rot(n['root'],-PI/2+.12*sin(t*1.3),0,.15+u*.45);q=ss(.9,2.2,t);pose(n,armR=(-2.3+sin(t*3.1)*.15,0,-.75),armL=(-1.9-.9*q+.08*sin(t*3),0,.35-.2*q),legL=(-.6+sin(t*2.6)*.2,0,.15),legR=(-.25+cos(t*2.2)*.2,0,-.15),head=(.05+.12*q,.35*q,.1),torso=(.05*sin(t*2),0,.05*sin(t*1.7)));fc(n,'นที',eye=1.15-.25*ss(2.2,2.9,t),brow=-1.15,wet=1,smile=-.5+.6*ss(2.1,2.8,t),nob=1,lx=.7*q)
        bpy.context.view_layer.update();h_=n['armLH'].matrix_world.translation;s_=(n['armL'].matrix_world.translation);dv=(h_-s_).normalized();pv=h_+dv*(.42+.22*sin(t*2.2)+.35*u);pos(ph,pv.x,pv.z+.15,-pv.y);rot(ph,-PI/2+.2+sin(t)*.12,.1,.3+t*.4);ph.scale=(1.3,)*3;aim(g,(-1.0,2.2,-2.4),(.2,.3,-2.2))
        for i,o in enumerate(tr):pos(o,rnd(i)*4-2,((rnd(i+3)*9+t*(5+rnd(i)*3))%10)-3,rnd(i+7)*7-5)
        look((1.5-u*.5,7.6-u*1.2,-.8-u*.4),(-.3,.4,-2.2),44,.2-u*.35,(0,0,-1),(.1,.7,-2.3),.8)
    return f
def soulset():
    H=hall();n=person(OUT['nt']);Rb=blocky.Ribbons(12,7,5,[0x1a80ff,0x40c8ff,0x6a30ff]);Q=blocky.Cubes(130,6,9,(0x7fd8ff,0x4a90ff,0xb090ff),3,.05,5);A=magic(4.6)
    def tk(t,z=-2):
        H['tick'](t);k=max(.001,ss(0,1.0,t));A.scale=(k,)*3;pos(A,0,-2.42,z);spin(A,t*.25);Rb.tick(min(t*1.1,1.7),0,-2.2,z-5.2,1.2);Rb.g.rotation_euler=(0,0,t*.8);Q.tick(t,0,-2.4,z,.7);use(n,0,.35+sin(t*1.4)*.12,z,.05);film.soul(n,t)
    return n,tk
def void1():
    n,tk=soulset()
    def f(t,u):tk(t);rot(n['head'],.3,0,.05);fc(n,eye=0,smile=-.2,brow=-.6);look((3.2-u*3.4,1.0+u*1.6,14.0-u*3.4),(0,3.3-u*.4,-8),52,.05-u*.05,focus=(0,2,-2),f=4)
    return f
def void2():
    n,tk=soulset();rl((-2.5,3,3.6),(0,2.7,-2),130,(.5,.8,1),.8)
    def f(t,u):tk(t+2.83);k=ss(1.3,1.7,t);rot(n['head'],.3-.35*k,.25*sin(max(0,t-1.7)*2.2),0);rot(n['armR'],*K(t,(1.7,(-.25,0,-.4)),(2.4,(-1.25,.2,.1))));fc(n,eye=k*1.15,smile=-.4,brow=-.8,browY=.6*k,nob=1);look((-2.0+u*.8,1.0+u*.35,4.6-u*.8),(0,2.75,-2.6),40,-.04,focus=(0,2.9,-1.6),f=2)
    return f
def void3():
    n,tk=soulset();rl((-2.2,3.2,1.6),(0,2.9,-2),75,(.5,.8,1),.8);rl((2.6,2.4,.5),(0,2.9,-2),40,(1,.6,.35),.6)
    def f(t,u):tk(t+6);q=ss(1.4,2.0,t);rot(n['head'],.25-.28*q,.35-.3*q,.05);rot(n['armL'],*K(t,(.2,(-.3,0,.4)),(.9,(-1.35,.5,.35)),(2.8,(-1.4,.55,.4))));fc(n,'นที',brow=-1.15,smile=-.7,wet=1,lx=.5-.5*q,ly=.6-.7*q,eye=.85+.2*q,nob=0);look((1.15-u*.5,2.75,2.3-u*.5),(0,2.95,-1.9),25,.03,focus=(0,3.0,-1.6),f=1.1)
    return f
def mila():
    OUT['mila']=dict(OUT['mom'],k='M2',hair=0x7a2f1c,shirt=0x3f6f62,trim=0x29463e,pants=0x5a4632,eye=0x2f7a4a);OUT['mila'].pop('apron',None);return person(OUT['mila'])
def castle9():
    st=pbr('cst','medieval_blocks_03',3.2,world=1,val=1.1);rf=pbr('crf','rough_linen',2,0x5a3f86,nor=2);C=[]
    for i,(x,z,h,w) in enumerate(((0,-74,21,7),(-8,-70,14,4.6),(8,-70,15,4.6),(-15,-66,10,4),(15,-66,9.5,4),(3.5,-68,17,3.2))):
        tb(w,h,w,st,x,h/2,z,.1);[tb(w/6,1,.7,st,x-w/2+w/12+j*w/5.5,h+.4,z+w/2-.2,.04) for j in range(6)];ttube([(x,h+.2,z),(x,h+w*1.25,z)],[1,.02],rf,None,w*.62);[tb(.5,1.3,.1,_rm('cwn',0xffcf80,.4,emit=2),x+q,h*r,z+w/2+.02,.02) for q in(-w*.2,w*.2) for r in(.45,.7,.86)]
    tb(34,6.5,2.4,st,0,3.2,-64,.1);[tb(1.1,1.1,2.6,st,-16.5+i*2.2,7,-64,.05) for i in range(16)];tb(4.2,5.2,.5,_rm('blk',0x030405,.9),0,2.6,-62.7,.02)
def ruins9():
    st=pbr('rst','mossy_rock',2.2,val=.95);s2=pbr('rs2','medieval_blocks_03',1.8,val=1)
    for x,z,h in((-3.4,-3.2,3.6),(-5.4,-1.2,2.2),(4.2,-4.6,4.6),(5.8,-1.6,1.6)):
        for i in range(int(h/.62)):tb(1.0-.03*i,.6,.95-.02*i,s2 if i%3 else st,x+rnd(i+x)*.08,.3+i*.62,z,.05,ry=rnd(i*3+x)*.16)
    for i in range(14):tb(.4+rnd(i)*.7,.3+rnd(i+4)*.4,.4+rnd(i+2)*.6,st,-6+rnd(i*5)*12,.12,-6+rnd(i*7)*4,.07,ry=rnd(i)*3)
def wake():
    meadow(1.0);ruins9();n=person(OUT['ren']);noscarf();m=mila();rl((-4,4,-3),(0,1.6,0),200,(1,.9,.7),2)
    def f(t,u):
        q=ss(1.15,1.95,t);use(n,.35,lerp(-.33,-.62,q),0,.25);rot(n['root'],-1.25*(1-q),.35,0);pose(n,legL=(-1.45*q-.1,0,.12),legR=(-1.4*q-.05,0,-.12),armL=(-.35*q+.25*(1-q),0,.3),armR=(-.4*q+.25*(1-q),0,-.35),head=(.15*bump(1.7,2.4,t),-.65*ss(2.0,2.5,t),0));fc(n,eye=ss(.9,1.2,t)*1.2,brow=-.5,browY=ss(1.9,2.3,t),smile=-.2,lx=-.9*ss(1.9,2.3,t),nob=1)
        use(m,-1.75,-.62,.35,1.05);sk=bump(.1,1.1,t);pose(m,legL=(-1.5,0,.05),legR=(-1.5,0,-.05),torso=(.3-.22*q,0,0),head=(.15-.1*q+.1*A_('มิล่า'),.1,.08*sin(t*3)),armL=(-1.35-.12*sin(t*17)*sk+.6*q,.1,0),armR=(-1.0+.5*q,0,.1));fc(m,'มิล่า',1,smile=-.1+1.0*q,brow=-.8+.5*q,browY=.4,eye=1.1,lx=.4)
        look((1.2-u*.7,1.55+u*.25,8.6-u*1.0),(-.72,lerp(1.0,1.45,q),0),39,.03,focus=(-.3,1.8,.3),f=1.6)
    return f
def noscarf():[hide(o) for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('scarf') and max(o.dimensions)<.93]
def dragon():
    D_=film.skyset();clean(['cloud','m1','m2','mo','wfall']);meadow(1.0,3600);castle9();ruins9();n=person(OUT['ren']);m=mila();[o.data.__setattr__('energy',o.data.energy*.6) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN']
    for G,y in D_['isl']:G.location.z=y-300
    def f(t,u):
        q=ss(.5,1.3,t);use(n,-1.15,-.02,.2,PI-.3);pose(n,head=(-.55*q,.1,0),torso=(-.14*q,0,0),armL=(-.2-1.6*q,0,.25),armR=(-.1,0,-.25+.0*q),legR=(.18*q,0,-.05));use(m,1.3,-.02,0,PI+.35);pose(m,head=(-.5*q,-.1,0),torso=(-.1*q,0,0),armR=(-.2,0,-.15),armL=(-2.35*ss(1.2,1.8,t),0,.1))
        d=D_['d'];w=ss(-.4,1,u)*0+u;x=K(w,(0,3.5),(.5,1.5),(1,-3));pos(d,x,lerp(12.5,25,w)+.6*sin(t*5),lerp(15,-44,w**.85));rot(d,-.12,PI-.12,.18*sin(t*2));d.scale=(2.3,)*3
        for W_,s in D_['w']:rot(W_,0,0,s*(sin(t*6.4)*.6+.12))
        look((.35-u*.3,2.2+u*.5,8.0),(.15,5.6-u*.4,-9),60,.03,focus=(0,6,-14),f=9)
    return f
FN={e[0]:globals()[{'tower':'tower_','open':'open_'}.get(e[0],e[0])] for e in edl9.E}
film7.FN=FN
def run(*a,**k):film7.run(*a,**k)
if __name__=='__main__':
    import os,traceback
    out=Y+sys.argv[2]+'/%s_%03d.jpg';os.makedirs(Y+sys.argv[2],exist_ok=True)
    for a in sys.argv[3:]:
        i,q=(a.split(':')+['.55'])[:2]
        try:run(i,[round(DUR[i]*12*float(q))],int(sys.argv[1]),6,1,out,0)
        except Exception:print('ERR',i,traceback.format_exc()[-600:],flush=True)
