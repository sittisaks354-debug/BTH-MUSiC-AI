"""V11 test: script shots 24-29 on the hotel roof. V7 set + V5 light (moon, amber lamp, blue box) + original Realistic cast"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v12')
import alley as AL
from alley import *
import sets9,film7,film,film9,blocky
_rm=film7._rm
film7.perf.KICK.clear()  # rule 52: no inherited camera shake
NUM='000-417-0060'
sets9.neon=lambda:()
def roof(mp_=(9,15,-60,5.0),seed=5):
    S=sets9.roof9();r=random.Random(seed)
    for o in bpy.data.objects:
        if o.name.startswith('bk'):pass
    sk=tb(260,150,.1,skyplane(),0,35,-90,0);sk.visible_diffuse=False;moon(*mp_)
    ms=pbr('gmoss','leafy_grass',.7,val=.42,tint=0x3f6a2c,nor=2);gm=_rm('gblade',0x35602a,.65);v=[];fs=[]
    # moss in floor cracks and real tapered blades
    for i in range(34):
        x,z=r.uniform(-4,7.5),r.uniform(-6.4,3.5)
        if r.random()<.5:z=-6.75+r.random()*.3
        tball(1,x,-.012,z,ms,None,(r.uniform(.14,.42),.045,r.uniform(.05,.14)))
        for k in range(26):
            a=r.random()*6.28;d=r.gauss(0,.13);px,pz=x+cos(a)*d*1.6,z+sin(a)*d;h=r.uniform(.07,.24);b=r.uniform(-.12,.12);c=r.uniform(-.1,.1);w=.013;t=r.random()*3.14;ux,uz=cos(t)*w,sin(t)*w;n=len(v)
            v+=[(px-ux,-(pz-uz),0),(px+ux,-(pz+uz),0),(px+b*.35+ux*.7,-(pz+c*.35+uz*.7),h*.6),(px+b*.35-ux*.7,-(pz+c*.35-uz*.7),h*.6),(px+b,-(pz+c),h)];fs+=[(n,n+1,n+2,n+3),(n+3,n+2,n+4)]
    me=bpy.data.meshes.new('gr');me.from_pydata(v,[],fs);me.materials.append(gm);blocky.link(bpy.data.objects.new('gr',me)) if hasattr(blocky,'link') else film7.rig.link(bpy.data.objects.new('gr',me))
    S['dl'].data.energy=430;S['stair'].data.energy=95
    rl((7,9,-9),(0,1,-1),1500,(.42,.62,1),2.2)
    return S
def label():
    def dr(im,d,f):
        d.rectangle([0,0,640,420],fill='#f4efe2');d.text((36,26),'เบอร์ผู้รับ',font=f(64),fill='#333');s=86
        d.text((34,130),NUM,font=f(s),fill='#111')
        for i in range(58):d.rectangle([40+i*9.6,300,40+i*9.6+1+(i*7%6),386],fill='#111')
    return painted('lab11',640,420,dr)
def scr():
    def dr(im,d,f):
        for y in range(1240):d.line([0,y,640,y],fill=(8+y//70,20+y//40,44+y//18))
        def c(s,y,z,col):b=d.textbbox((0,0),s,font=f(z));d.text((320-(b[0]+b[2])/2,y),s,font=f(z),fill=col)
        c('กำลังโทรออก',150,60,'#c8d8f0');c('เบอร์ผู้รับ',330,60,'#8fb4e8');c(NUM,420,100,'white');c('สายไม่ว่าง',620,92,'#ff6a5a');d.ellipse([245,930,395,1080],fill='#e0453a')
    return painted('scr11',640,1240,dr,emit=1.25,rough=.1)
def cast(lbl=1):
    film.LBL=label();n,P,op=film9.nbox();P.location=(0,-.98,.10);P.rotation_euler=(.10,0,0);P.scale=(.95,)*3;return n,P,op
HL=dict(armL=(-.92,0,-.20),armR=(-.92,0,.20))
def glow(P,e=15):
    g=rl((0,0,0),(0,1,0),0,(.05,.36,1),.6);m=_rm('gcore',0x000000,.4,emit=1.5);i=m.node_tree.nodes['Principled BSDF'].inputs;i['Emission Color'].default_value=(.01,.16,1,1);c=tb(.72,.02,.62,m,0,.10,0,.01,P);M=magic(.31);M.parent=P;pos(M,0,.30,0);ins=rl((0,0,0),(0,1,0),0,(.03,.30,1),.45);C=blocky.Cubes(16,.32,1.2,(0x5ac0ff,0x2a70ff),2.6,.02,5)
    m2=_rm('gwall',0x02060c,.35,emit=1.);j=m2.node_tree.nodes['Principled BSDF'].inputs;j['Emission Color'].default_value=(.004,.07,.8,1)
    W=[tb(.70,.40,.012,m2,0,.28,s*.305,0,P) for s in(-1,1)]+[tb(.012,.40,.62,m2,s*.352,.28,0,0,P) for s in(-1,1)]
    ins.parent=P;ins.location=(0,0,.62);ins.rotation_euler=(0,0,0)
    def tk(t,q,x,z,ry):
        hide(c,q<.04);[hide(o,q<.04) for o in W];i['Emission Strength'].default_value=.55*q;j['Emission Strength'].default_value=.22*q;fx,fz=sin(ry),cos(ry);aim(g,(x+fx*1.15,1.55,z+fz*1.15),(x+fx*.2,2.75,z+fz*.2));k=1+.07*sin(t*13)+.04*sin(t*21);g.data.energy=e*q*k;ins.data.energy=26*q*k;s=max(.001,q);M.scale=(s,)*3;M.children[0].rotation_euler=(PI/2,0,-t*1.2);C.tick(t*1.2,x+fx*1.0 if q>.1 else 0,1.55 if q>.1 else -40,z+fz*1.0,1.1)
    return tk
def call():
    S=roof((-13,15.5,-60,4.6));n,P,op=cast();op(0);hide(P);ph=phoneobj(scr());ph.scale=(1.15,)*3;inhand(n,ph,'armR',(0,.0,.10),(1.45,PI,0));pg=rl((0,0,0),(0,1,0),0,(.45,.68,1),.35);rl((-3.6,4.4,-4.2),(.4,2.4,-1),620,(.5,.7,1),1.);rl((3.2,3.0,1.6),(.5,2.4,-1.2),95,(1,.70,.45),1.2)
    def f(t,u):
        S['tick'](t);q=ss(-.4,.45,t);x,z,ry=.5,-1.2,.10;use(n,x,0,z,ry);d=ss(1.25,1.7,t);pose(n,armR=(-1.62-.05*sin(t*2),-.42,.10),armL=(-.35,0,-.12),torso=(.05,-.05,0),head=(.22+.10*d,-.10-.10*d+.02*sin(t*3),.05*d))
        fc(n,eye=1.0+.12*d,brow=-.75,browY=.35*d,smile=-.45,ly=.55,lx=-.35,nob=not .75<t<1.0);aim(pg,(x-.10,2.05,z+1.05),(x,2.7,z+.3));pg.data.energy=5.5
        look((1.75-u*.35,2.30+u*.05,3.35-u*.5),(.14,2.30,-1.0),40,.03-u*.02,focus=(x,2.6,z+.42),f=1.6)
    return f
def match():
    S=roof();n,P,op=cast();op(0);ph=phoneobj(scr());ph.scale=(1.12,1.12,1.0);hd=tb(.50,.26,.30,_rm('hsk',0xe2a87c,.45),.02,-.20,-.17,.07,ph);rl((-2.8,4.2,-1.0),(.5,1.5,-.4),260,(.5,.7,1),1.);rl((2.4,3.0,2.4),(.5,1.5,-.2),70,(1,.74,.5),1.1)
    def f(t,u):
        S['tick'](t);x,z=.5,-1.2;use(n,x,0,z,0);pose(n,**HL,torso=(0,0,0),head=(.45,-.1,0));fc(n,eye=1,brow=-.8,smile=-.5,ly=1,nob=1);q=ss(-.1,.55,t);pos(ph,x+.9-.90*q,2.02+.006*sin(t*17),z+1.12);rot(ph,-.04,0,.10-.13*q)
        look((x+.02+.08*(1-u),1.86,z+3.75-u*.4),(x+.0,1.66,z+.9),32,-.03+u*.02,focus=(x+.1,1.45,z+1.0),f=5.6)
    return f
def eyes():
    S=roof((-13,15.5,-60,4.6));n,P,op=cast();hide(P);rl((-3.6,4.4,-4.2),(.4,2.4,-1),620,(.5,.7,1),1.);rl((3.0,3.1,1.8),(.5,2.5,-1.2),80,(1,.72,.48),1.2);pg=rl((.3,1.7,.6),(.5,2.7,-.9),12,(.45,.68,1),.5)
    def f(t,u):
        S['tick'](t);q=ss(.35,.75,t);x,z=.5,-1.2;use(n,x,0,z,.03);pose(n,armL=(-.5,0,-.1),armR=(-.6,0,.1),torso=(.05-.10*q,0,0),head=(.20-.24*q+.012*sin(t*31)*q,.04,.03*q));fc(n,eye=lerp(.95,1.45,q),brow=lerp(-.5,-1.0,q),browY=q,smile=-.6,mouth=.42*q,ly=.7-.7*q,lx=.25*sin(t*9)*q*(t<1.4),nob=1)
        look((.42+u*.05,2.62,2.55-ss(.2,1.1,t)*.55-u*.15),(.5,2.62,-1.0),32,-.02+.05*q,focus=(x,2.62,z+.42),f=1.5)
    return f
def opn():
    S=roof();n,P,op=cast();gl=glow(P);rl((-3.4,4.4,-3.8),(.4,2.4,-1),650,(.5,.7,1),1.1);rl((3.4,3.2,1.6),(.5,2.3,-1),80,(1,.70,.45),1.2)
    def f(t,u):
        S['tick'](t);o=ss(.30,.85,t);q=ss(.40,1.15,t);x,z,ry=.5,-1.2,-.10;k=bump(.75,1.7,t);use(n,x,0,z,ry);op(o);pose(n,**HL,torso=(.10-.20*k-.06*q,0,0),head=(.40-.17*q-.08*k,.03,.04*q));fc(n,eye=lerp(.95,1.35,q),brow=-.85,browY=.9*q,smile=-.55,mouth=.30*ss(.9,1.2,t),ly=.95,nob=1);gl(t,q,x,z,ry)
        look((1.85-u*.5,3.45-u*.2,2.95-u*.45),(.42,2.02,-.75),36,-.05+u*.03,focus=(x,2.45,z+.45),f=1.9)
    return f
FLT9.update(behind2=[.50])
def behind2():
    S=roof((3.5,16,-60,4.6));n,P,op=cast();op(1);gl=glow(P,13);K9=killer9();rl((5,4.5,-1),(1.6,2.4,1.4),240,(.5,.7,1),1.);rl((3.6,3,5),(1.7,2.4,1.6),55,(1,.72,.5),1.2);rl((-6,5.6,1.5),(-3,2.2,-2.5),330,(.45,.6,1),1.)
    def f(t,u):
        S['tick'](t);rot(S['door'],0,-1.75,0);h=ss(1.35,1.7,t);x,z,ry=1.72,1.4,.22;use(n,x,0,z,ry);pose(n,**HL,torso=(.06-.08*h,0,0),head=(.30-.26*h,-.38*ss(1.5,2.1,t),.012*sin(t*30)*h));fc(n,eye=lerp(1,1.45,h),brow=-1,browY=h,smile=-.8,mouth=.25*h,ly=.9*(1-h),lx=-.9*h,nob=1);gl(t,1,x,z,ry)
        w=ss(.1,2.4,t);ph=sin(t*4);pos(K9['root'],-3.4+1.7*w,.03*abs(ph),-3.5+2.0*w);rot(K9['root'],0,.72,.02*ph);rot(K9['armL'],ph*.12,0,.08);rot(K9['armR'],-ph*.12,0,-.08);rot(K9['head'],.16,0,0)
        hide(K9['root'],t<.5);hide(K9['smile']);foc=ss(.45,.8,t)*(1-ss(1.45,1.8,t));look((3.35-u*.25,2.35,6.6-u*.5),(.02,2.35,-.2),43,.03-u*.02,focus=lerp3((x,2.6,z+.45),(-2.6,2.6,-2.4),foc),f=2.0)
    return f
def turn():
    S=roof((-1.5,27,-60,4.5));n,P,op=cast();op(1);gl=glow(P,14);K9=killer9();rl((-3.5,4.6,-4.4),(.4,2.3,-1.6),620,(.5,.7,1),1.);rl((2.6,2.8,1.6),(.3,2.3,-1.8),85,(1,.72,.5),1.1);rl((-3.6,4.8,-.6),(-.9,2.6,1.3),420,(.5,.7,1),.9);rl((-3.0,3.0,4.2),(-.9,2.4,1.2),60,(.55,.42,1),1.)
    def f(t,u):
        S['tick'](t);b=ss(.55,1.35,t);x,z=.95,-1.3-1.15*b;tn=ss(-.35,.45,t);ry=lerp(1.7,-.22,tn);use(n,x,0,z,ry);ex=ss(1.2,1.75,t);pose(n,armL=(-.92-.22*ex,0,-.20),armR=(-.92-.22*ex,0,.20),torso=(-.10*b+.16*ex,0,0),head=(-.04-.02*b,.12*(1-tn),.014*sin(t*27)));stride(n,-1.15*b,1.15,.34);pos(P,0,.10+.10*ex,.98) if 0 else None
        fc(n,eye=1.35-.12*ex,brow=-1.1,browY=.8,smile=-.8,mouth=.38*bump(1.4,2.4,t),lx=-.35,ly=-.15,nob=1);gl(t,1,x,z,ry)
        pos(K9['root'],-.98,0,1.15+.10*u);rot(K9['root'],0,PI-.38,.012*sin(t*2));rot(K9['armR'],-.05,0,-.05)
        look((.10+u*.12,3.05-u*.08,6.6-u*.45),(.12,2.35,-1.5),40,-.03+u*.02,focus=(x,2.6,z+.45),f=1.8)
    return f
def kcu2():
    S=roof((-24,31,-60,4.8));K9=killer9();rl((-3.6,5.2,-5.0),(0,2.7,-1.5),950,(.5,.7,1),.9);rl((3.4,3.0,.2),(0,2.4,-1.4),260,(1,.52,.22),.9);rl((-1.2,.9,2.4),(.2,2.2,-1.3),42,(.15,.45,1),1.2);ev=rl((0,0,0),(0,0,1),2.2,(.5,.2,1),.35);hide(K9['smile'])
    em=[m for m in bpy.data.materials if m.name.split('.')[0] in('eyeK','keye','eye','glow')]
    def f(t,u):
        S['tick'](t);z=-1.7+.55*ss(0,2.6,t);x=.05;pos(K9['root'],x,.02*abs(sin(t*2.6)),z);rot(K9['root'],0,.10,.012*sin(t*2.6));b=ss(1.2,1.9,t);rot(K9['head'],.30-.20*ss(.2,1.0,t),.10*b,.12*b);rot(K9['armR'],-1.18*ss(.9,1.8,t),.30*b,.10*b);rot(K9['armL'],.05,0,.07);aim(ev,(x,2.75,z+.75),(x,2.5,z+.2))
        look((1.15-u*.3,1.45+u*.10,4.1-u*.6),(-.20,2.40,-1.5),45,.05-u*.03,focus=(x,2.7,z+.45),f=2.0)
    return f
DUR=dict(call=2.2,match=2.0,eyes=1.8,opn=2.3,behind2=2.5,turn=2.5,kcu2=2.7);ORDER=list(DUR)
film7.DUR.update(DUR)
for k in ORDER:film7.FN[k]=globals()[k]
_o=AL._o
if __name__=='__main__':
    w,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];film7.RATE=24;HQ=spp>=12
    def su(*a):
        s=_o(*a);c=s.cycles;s.render.use_persistent_data=True;s.render.image_settings.quality=97
        c.denoising_prefilter='ACCURATE'
        return s
    film7.setup=su;out='/tmp/claude-0/s/924393148190/scratchpad/v13/'+out;os.makedirs(out,exist_ok=True)
    for a in sys.argv[4:]:
        i,q=a.split(':');N=round(DUR[i]*24)
        fr=[round(float(x)*24) for x in q.split(',')] if '/' not in q else list(range(int(q.split('/')[0]),N,int(q.split('/')[1])))
        try:film7.run(i,fr,w,spp,1,out+'/%s_%03d.jpg',0)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-1200:],flush=True)
