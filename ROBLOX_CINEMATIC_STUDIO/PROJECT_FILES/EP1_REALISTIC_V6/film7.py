import sys,json,time,subprocess,numpy as np
from real import *
import real
sys.path.insert(0,X)
from edl6 import *
from film import squash,fc,awn,inhand,tower
import glob
SID=None;NOWT=0;ENV={}
from voice_who import WHO
def _env(k):
    if k not in ENV:
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',X+f'vf/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4');n=16000//24;r=np.sqrt((a[:len(a)//n*n].reshape(-1,n)**2).mean(1));r=np.convolve(r,[.25,.5,.25],'same');ENV[k]=np.clip(r/(np.percentile(r,92)+1e-6),0,1)**.8
    return ENV[k]
VOICEOVER={1,2,6}
def amp(w):
    for e in E:
        if e[0]==SID:
            for k,t0 in e[2]:
                i=int((NOWT-t0)*24)
                if WHO[k]==w and k not in VOICEOVER and 0<=i<len(_env(k)):return float(_env(k)[i])*.9
    return 0
film.amp=amp
class NoRain:
    def __init__(s,*a,**k):s.o=empty()
    def tick(s,*a,**k):pass
film.Rain=NoRain
FLT={'tower':[.5],'behind':[.55],'kil1':[1.9],'fall':[.1]}
def fl():
    m=0
    for f in FLT.get(SID,[]):
        d=NOWT-f
        if 0<=d<.8:m=max(m,(1-min(1,abs(d-.06)/.06)*0)*math.exp(-d*4.5)*min(1,.35+d/.08))
    return m
film.flash=fl
# photographed interiors behind the glass
def imat(n,im,crop,e,h=1):
    m=bpy.data.materials.get(n)
    if m:return m
    from PIL import Image,ImageFilter
    p=X+f'hd/{n}.png'
    if not os.path.exists(p):
        q=Image.open(glob.glob(X+'hd/pv/'+im+'*')[0]).convert('RGB');w,hh=q.size;q.crop((int(crop[0]*w),int(crop[1]*hh),int(crop[2]*w),int(crop[3]*hh))).resize((512,256)).filter(ImageFilter.GaussianBlur(1)).save(p)
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];N=t.nodes.new;L=t.links;c=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');k=N('ShaderNodeCombineXYZ');L.new(c.outputs['Generated'],s.inputs[0]);L.new(s.outputs[0],k.inputs[0]);L.new(s.outputs[2],k.inputs[1]);i=N('ShaderNodeTexImage');i.image=_i(p);L.new(k.outputs[0],i.inputs[0]);g=N('ShaderNodeGamma');g.inputs[1].default_value=1.5;L.new(i.outputs[0],g.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[7].default_value=(1,.72,.42,1);L.new(g.outputs[0],x.inputs[6]);L.new(x.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e;b.inputs['Base Color'].default_value=(.01,.01,.012,1);b.inputs['Roughness'].default_value=.06;return m
_i=real._img;_rm=real.mat
IM={'sf0':('shop-room',(0,.25,.3,.75),1.5),'sf1':('warm_rest',(.05,.35,.4,.75),1.6),'sf2':('phone_shop',(.55,.4,.95,.7),1.1),'win0':('warm_rest',(.6,.4,.75,.6),1.3),'win1':('kitchen-warm',(.3,.35,.5,.6),1.0),'win2':('kitchen_53',(.35,.3,.5,.6),.25)}
def mat(n,h,*a,**k):
    if n in IM:a_=IM[n];return imat('im_'+n,*a_)
    if n[0]=='g' and n[1:].isalnum() and len(n)>5 and h:   # shop goods: printed packaging, not toy plastic
        c=[(h>>s)&255 for s in(16,8,0)];g=sum(c)/3;h=sum(int(min(255,(x*.62+g*.38)*.72))<<s for x,s in zip(c,(16,8,0)));return _rm(n,h,.42,.25)
    if n=='backS':return _rm(n,0x6a4524,.8,emit=.1)
    if n=='nite':return _rm(n,0x0a1322,.08,emit=.35)
    if n in('lf0','lf1'):return pbr(n,'leafy_grass',.9,world=0,val=.42 if n=='lf0' else .6,tint=0x4a7034)
    if n=='gr':return pbr('gr','leafy_grass',1.2,val=.6,tint=0x5c8a38)
    if n in('rk0','rk1'):return pbr(n,'medieval_blocks_03',1.6,val=.8 if n=='rk0' else .6)
    if n in('drg','drw'):return pbr(n+'_','fabric_leather_02',1.1,tint=0x4a2a6c if n=='drg' else 0x8a3f9c,val=1.0,nor=2.5)
    if n=='lant':return _rm(n,0xff7a2a,.5,emit=14)
    return _rm(n,h,*a,**k)
for M in(blocky,film,rig,perf,lib,real):M.mat=mat
def look(p,l,fov=42,roll=0,up=(0,1,0),focus=None,f=2.8):
    if f and f<2:f*=.55
    return perf.look(p,l,fov,roll,up,focus,f,now=NOWT+hash_(SID))
hash_=lambda s:sum(map(ord,s))%17
def boxhold(n,P,z=-1.0,y=.42,s=1.0):P.parent=n['torso'];P.location=(0,z,y);P.scale=(s,)*3;P.rotation_mode='XYZ';P.rotation_euler=(-.05,0,0)
RATE=12
HB=dict(armL=(-1.1,0,-.16),armR=(-1.1,0,.16))
RC=(.42,.68,1.25)
def clean(names):
    for o in list(bpy.data.objects):
        if o.data and getattr(o.data,'materials',None) and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in names:o.hide_render=True
# ------------------------------------------------ shots
def screen(name,who,img=None):
    def dr(im,d,f):
        from PIL import Image,ImageDraw,ImageFilter
        for y in range(1240):d.line([0,y,640,y],fill=(30+y//30,38+y//22,60+y//14))
        d.ellipse([190,250,450,510],fill='#f0c898');d.pieslice([190,230,450,470],180,360,fill='#2a2028');d.ellipse([270,190,370,280],fill='#2a2028')
        for q in(-1,1):d.ellipse([320+q*55-14,370,320+q*55+14,404],fill='#2a1a14')
        d.arc([275,390,365,460],20,160,fill='#8a3a30',width=7)
        a=f(110);b=d.textbbox((0,0),who,font=a);d.text((320-(b[0]+b[2])/2,560),who,font=a,fill='white');a=f(46);b=d.textbbox((0,0),'กำลังโทรเข้า',font=a);d.text((320-(b[0]+b[2])/2,720),'กำลังโทรเข้า',font=a,fill='#c8d4e4')
        d.ellipse([90,960,230,1100],fill='#e0453a');d.ellipse([410,960,550,1100],fill='#2fbf5a')
    return painted(name,640,1240,dr,emit=1.5,rough=.08)
def phone():
    env('rooftop_59f',.25,1,RC,cam=.05);wetness(1);G=empty();tb(1.5,2.95,.14,_rm('phb',0x0b0c10,.18,1),0,0,0,.12,G);tb(1.54,2.99,.06,_rm('phr',0x9aa2b0,.2,metal=1),0,0,0,.13,G);card(1.36,2.72,screen('mom6','แม่'),0,0,.075,G);dp=_rm('dropg',0xffffff,.02,trans=1);R=random.Random(3)
    for i in range(46):tball(R.uniform(.012,.035),R.uniform(-.66,.66),R.uniform(-1.32,1.32),.082,dp,G,(1,1.15,.45))
    bokeh(420,((-30,30),(-46,46),(-62,-40)),e=26,r=(.12,.32));rl((-4,3,2),(0,0,0),260,(.5,.7,1),1.5);rl((3,-3,2.5),(0,0,0),160,(1,.5,.22),1.2);D_=[tball(R.uniform(.02,.05),0,0,0,dp,None,(1,2.2,1)) for _ in range(26)];S_=[(R.uniform(-2,2),R.uniform(-4,4),R.uniform(-1.5,3),R.uniform(.5,1.4)) for _ in D_]
    def f(t,u):
        rot(G,-.5+u*.75,.75-u*1.05,.42-u*.62);pos(G,.1-u*.15,.15,0)
        for o,(x,y,z,v) in zip(D_,S_):pos(o,x,(y+t*v*2.2+4)%8-4,z)
        look((0,0,6.6-u*1.9),(0,0,0),36,.1-u*.2,focus=(0,0,.1),f=.9)
    return f
def riders(x0,v,b):
    n,g=film.rider(x0,v,b);wetness(1);return n,g
def ride():
    wetness(1);env('rained-street',.55,1.2,cam=.9);film.street(0);n,g=riders(-14,3.4,0);k=rl((0,0,0),(0,0,0),420,(.55,.72,1),1.2);w=rl((0,0,0),(0,0,0),480,(1,.58,.28),1.2);bokeh(60,((10,60),(3,14),(-9,7)),e=30)
    def f(t,u):
        x=g(t);fc(n,smile=.35,brow=-.4,lx=.5);n['F']
        for l,o in((k,(-3.2,4.6,3.6)),(w,(3.6,3.4,-3.4))):pos(l,x+o[0],o[1],o[2]);l.rotation_euler=(V((x,0,1.9))-l.location).to_track_quat('-Z','Y').to_euler()
        look((x+3.7-u*1.1,1.15+u*.3,6.6),(x+.25,1.75,0),35,-.02,focus=(x-.1,2.4,.3),f=1.4)
    return f
def ride2():
    wetness(1);env('rained-street',1.0,1.2,cam=1.4);L=film.street(0);n,g=riders(-30,5.5,1);k=rl((0,0,0),(0,0,0),1500,(.5,.7,1),1.4);bokeh(90,((40,75),(2,16),(-8,8)),e=30)
    b2=rl((0,0,0),(0,0,0),190,(1,.6,.35),1.6)
    def f(t,u):
        x=g(t);fc(n);pos(b2,x-5,3.4,2.6);b2.rotation_euler=(V((x,0,1.8))-b2.location).to_track_quat('-Z','Y').to_euler();pos(k,x+4,5,-3);k.rotation_euler=(V((x,0,1.8))-k.location).to_track_quat('-Z','Y').to_euler();look((x-7.4+u*.8,1.0+u*.5,1.5-u*.7),(x+4,2.1,-.2),42,.02,focus=(x-1,2,0),f=2)
        for lx,b,l in L:on=lx>x+3;b['Emission Strength'].default_value=16 if on else .2;l.data.energy=420 if on else 0
    return f
def kit():
    env('warm_restaurant',.05,1);S=film.kitchen();clean(['curt']);[o.data.__setattr__('energy',o.data.energy*.42) for o in bpy.data.objects if o.type=='LIGHT'];rl((-3.2,4.6,2.4),(-.3,2.2,0),260,(1,.66,.36),.6);rl((1.6,4.4,-2.4),(-.3,2.4,0),120,(.4,.6,1),1.6);return S
def steam(S,t):
    for i,p in enumerate(S):hide(p)
def mom(who):
    S=kit();m=person(OUT['mom']);bd=_rm('band',0xf4efe4,.9)
    h=box((.5,.52,.1),(0,0,-.84),bd,m['armR'],.02)
    def f(t,u):
        use(m,-.35,-.1,0,.12);a=amp('แม่');pose(m,torso=(.04+.03*sin(t*1.2),0,.03*sin(t*.9)),head=(.1*a+(.12 if who else .02),-.12+sin(t*1.3)*.07,.05*sin(t*1.7)),armL=(-.75,0,-.1),armR=(-1.0+.12*sin(t*3),.1*sin(t*3),-.2));fc(m,'แม่',.6,smile=.9 if not who or t<2 else .2,brow=-.35,eye=.95,lx=.35,ly=.25);steam(S,t)
        if who:look((-1.5+u*.3,2.55,5.6-u*.5),(-.15,2.35,0),27,focus=(-.35,2.75,.4),f=1.2)
        else:look((1.5-u*.5,2.75,8.2-u*.5),(.1,2.1,0),29,focus=(-.3,2.7,.4),f=1.5)
    return f
def mom1():return mom(0)
def mom2():return mom(1)
def shopset():
    wetness(0);env('night-place',.22,2,cam=.4);k,n,r=awn()
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.data.energy*=.8
    k.data.energy=0;K=rl((-3.4,3.8,4.2),(0,2.2,-.2),330,(.52,.7,1),1.0);rl((1.8,2.3,6.5),(0,2.5,0),120,(1,.8,.6),1.6);return n,K
def eat():
    n,K=shopset();ph=phoneobj();inhand(n,ph,'armR',(.0,-.04,.06),(1.45,PI,0));g=rl((-.5,2.3,1.5),(0,2.6,0),14,(.6,.8,1),.35)
    def f(t,u):film.sit(n,.18);g=t>1.9;rot(n['armR'],-1.35,-.3,.15);rot(n['armL'],-.55,0,-.35);fc(n,'นที',.3,**(dict(smile=-.3,brow=-1,eye=1.1,lx=.7,ly=.5) if g else dict(smile=1.1,brow=-.5,eye=.98,lx=-.35)));n['torso'].rotation_euler[1]=sin(t*30)*.015 if g else 0;look((1.5-u*.3,2.45,7.0-u*.6),(.05,2.0,-.35),27,focus=(.1,2.55,.1),f=1.2)
    return f
def sad():
    n,K=shopset();ph=phoneobj();inhand(n,ph,'armR',(.0,-.04,.06),(1.45,PI,0));g=rl((-.6,1.9,1.5),(0,2.5,0),20,(.5,.74,1),.35);K.data.energy=200
    def f(t,u):film.sit(n,-.15);rot(n['armR'],-1.15,-.3,.15);rot(n['head'],.2-.14*ss(1.6,2.4,t),.12-.2*ss(1.6,2.4,t),0);fc(n,smile=-.45+.8*ss(2.0,2.8,t),brow=-1,eye=.95,lx=-.4,ly=.7-.7*ss(1.6,2.4,t),nob=0);look((-1.4+u*.5,2.35,5.2-u*.7),(.05,2.3,-.3),25,-.02,focus=(0,2.55,.15),f=1.0)
    return f
def kan(p):
    env('vignaioli_night',.3,2.6 if p else 1.7,cam=1.5);tb(30,.2,30,pbr('kf','stone_pavers',2.4,world=1,puddle=.3),0,-.1,0,0);k=person(OUT['kan']);bokeh(40,((-12,12),(2.5,8),(-26,-18)),e=10,r=(.06,.12));pk=mat('pantsK',0,0)
    for n in('armL','armR'):[hide(o) for o in k[n+'P']]
    rl((-3.5,4.5,3.5),(0,2.2,0),230,(1,.75,.5),1);rl((3.6,4,-3),(0,2.2,0),520,(.5,.68,1),1.2);rl((3,2.4,5),(0,2,0),60,(.7,.8,1),2)
    def f(t,u):
        a=amp('กันต์');use(k,0,0,0,.2 if not p else -.25);q=ss(1.3,2.1,t)*p;pose(k,armL=(.42,0,.12),armR=(.42,0,-.12),torso=(.05+.05*a,0,.03*sin(t*1.6)),head=(.03+.1*a+.12*q,-.1+.1*sin(t*1.1)+.55*q,.05*sin(t*1.7)));fc(k,'กันต์',2,**(dict(smile=1.1,brow=-.2,browY=.4) if not p else dict(smile=.3-.9*q,brow=-.7,lx=.7*q,ly=.3*q)))
        if p:look((-.8+u*.2,2.35,5.4-u*.7),(.05,2.35,0),26,focus=(0,2.6,.35),f=1.0)
        else:look((1.0-u*.4,2.2,7.8-u*.6),(0,2.0,0),29,focus=(0,2.6,.35),f=1.2)
    return f
def kan1():return kan(0)
def kan2():return kan(1)
def jump():
    n,K=shopset();ph=phoneobj();inhand(n,ph,'armR',(.08,.14,-.05),(0,1.2,0))
    def f(t,u):
        j=ss(.15,.45,t);use(n,0,lerp(-.2,.33,j)+sin(clamp((t-.15)/.45)*PI)*.4,lerp(-.42,.65,j),.1);pose(n,legL=(-1.32*(1-j),0,.08),legR=(-1.32*(1-j),0,-.08),armR=(-2.5,0,.02),armL=(-.6*j-1.1*bump(.2,1,t),0,.4*j+.5*bump(.2,1,t)),torso=(.3*bump(-.1,.25,t)+.15*bump(.6,.95,t),0,0),head=(-.1*j,0,0));squash(n,.12*bump(0,.25,t)-.09*bump(.2,.6,t)+.13*bump(.55,.85,t));fc(n,'นที',eye=1.3,browY=1.4,brow=-.3,smile=.7,nob=1);look((1.2-u*.4,2.2,8.6-u*.6),(0,2.15,.4),30,.02,focus=(0,2.9,1.0),f=1.6)
    return f
def tower_():
    wetness(1);env('rooftop_59f',.13,2.6,RC,cam=.11);g=film.s15();clean(['faint']);[o.data.__setattr__('energy',o.data.energy*.5) for o in bpy.data.objects if o.type=='LIGHT']
    rl((.4,3.9,-2.0),(.4,0,1),260,(1,.5,.2),.4)
    return g
def roofset(rotz,cam=.06,s=.2,bk=1):
    wetness(1);b=env('rooftop_59f',s,rotz,RC,cam=cam);D_=rooftop();fz=rl((0,16,6),(0,0,0),0,(.7,.82,1),5)
    if bk:bokeh(260,((-60,60),(-16,12),(-95,-60)));bokeh(160,((-90,-60),(-16,12),(-50,50)),2);bokeh(160,((60,90),(-16,12),(-50,50)),4)
    rl((0,3.5,-4.9),(0,0,-2.5),220,(1,.5,.2),.5)
    def b_():q=fl();fz.data.energy=9000*q
    return b_
def door():
    b=roofset(3.6);n=person(OUT['nt']);P,_=parcel();boxhold(n,P);k=rl((-5,5,-4.5),(0,2,-2),1300,(.5,.7,1),1.2);rl((4.6,3.6,3),(0,1.8,-2),420,(.75,.82,1),1.6)
    def f(t,u):
        b();w=ss(0,1.4,t);z=lerp(-4.4,-1.4,w);a=sin(ss(1.2,2.9,t)*PI*1.6);use(n,-.2,0,z,.1);pose(n,**HB,head=(0,a*.5,0));stride(n,3*w,3,.46);fc(n,'นที',brow=-.6,smile=.3,lx=a*.8);look((2.6-u*1.0,1.0+u*.3,8.6-u*.6),(-.1,2.0,-2),34,.02,focus=(-.2,2.6,z+.5),f=1.8)
    return f
def nt_glow(z=-.6):
    n=person(OUT['nt']);P,op=parcel();boxhold(n,P);return n,P,op
def label():
    b=roofset(3.6);n,P,op=nt_glow();rl((-4.5,5,-4.5),(-.8,2,-.6),1400,(.5,.7,1),1.2);rl((2.8,2.6,4),(-.5,2,-.4),150,(1,.8,.6),.9)
    def f(t,u):b();q=ss(.5,1.1,t);use(n,-.5,0,-.6,.22);pose(n,**HB,head=(.32-.18*q,-.05,0),torso=(.05-.08*q,0,0));fc(n,'นที',eye=lerp(1,1.3,q),brow=-.8,browY=q,smile=-.7,ly=1-.9*q,nob=1);look((.35,1.95,6.4-u*1.4),(-.35,2.2,-.4),23,.02,focus=(-.4,2.65,.0),f=1.6)
    return f
def open_():
    b=roofset(3.6);n,P,op=nt_glow();rl((-4.5,5,-4.5),(-.8,2,-.6),1100,(.5,.7,1),1.2);rl((3.5,3,4),(-.6,1.8,-.4),90,(1,.75,.5),1.2);g=rl((0,0,0),(0,1,0),0,(.12,.5,1),.5);C=blocky.Cubes(60,.5,2.6,((.0),),2,.035) if 0 else None;M=magic(.42);M.parent=P;pos(M,0,.56,0)
    def f(t,u):
        b();o=ss(.2,.8,t);q=ss(.6,1.3,t);use(n,-.5,0,-.6,.3);pose(n,**HB,head=(.34-.16*ss(.9,1.2,t),-.05,0),torso=(.06-.16*bump(.8,1.6,t),0,0));op(o);fc(n,eye=lerp(1,1.25,q),brow=-.9,browY=q*.6,smile=-.7,ly=.9,lx=-.2,nob=1);pos(g,-.2,1.75,.45);g.rotation_euler=(V((-.45,-.1,2.9))-g.location).to_track_quat('-Z','Y').to_euler();g.data.energy=60*q;s=max(.001,q*(1+.1*sin(t*7)));M.scale=(s,s,s);M.children[0].rotation_euler=(PI/2,0,-t*1.4);look((.9-u*.3,2.55,7.6-u*.8),(-.3,2.05,-.4),26,focus=(-.4,2.6,.0),f=1.6)
    return f
def behind():
    b=roofset(3.6,s=.14);n,P,op=nt_glow();op(1);K=mkkiller();K['armR'].children[-1] ;g=rl((.55,1.8,2.2),(.6,3,1.3),30,(.12,.5,1),.4);rl((-5,5,-6),(-1,2.4,-2),1500,(.5,.7,1),1);rl((3.5,3,5),(.6,2,1),70,(.6,.75,1),1.2);smallring(K)
    def f(t,u):
        b();use(n,.75,0,1.2,.12);pose(n,**HB,head=(.28-.22*ss(1.1,1.5,t),.35*ss(1.3,1.8,t),0));fc(n,eye=lerp(1,1.35,ss(1.1,1.4,t)),ly=1-ss(1.1,1.5,t),lx=-1*ss(1.2,1.6,t),brow=-1,browY=ss(1.1,1.5,t),smile=-.8,nob=1);pos(K['root'],-1.05,0,-1.7+u*.35);rot(K['root'],0,.15,0);hide(K['root'],t<.55);hide(K['smile']);foc=ss(.6,1.0,t)*(1-ss(1.3,1.7,t));look((.35,2.05,9.4-u*1.2),(-.05,2.1,0),27,focus=(lerp(.7,-1,foc),2.6,lerp(1.7,-1.3,foc)),f=1.6)
    return f
def smallring(K):K['ring'].scale=(.98,)*3;[o.__setattr__('scale',(1.05,.9,1.05)) for o in K['ring'].children if o.type=='EMPTY'];hide(K['smile'])
def kil(p):
    b=roofset(2.2 if not p else 3.0,s=.12,cam=.045);K=mkkiller();smallring(K);rl((-4,5.5,-6),(0,2.2,-2),3000,(.5,.68,1),1.0);rl((3.5,3.8,-5.5),(0,2.2,-2),800,(1,.5,.22),.6);rl((-3.4,2.6,1.6),(0,2.4,-2),130,(.5,.45,1),.9);gl=rl((0,0,0),(0,0,1),0,(.5,.12,1),.5);R=blocky.Ribbons(8,2.6,4,[0x8a20ff,0x5a10ff,0xb060ff]) if p else None
    def f(t,u):
        b();z=-3.4+u*.9;pos(K['root'],0,0 if p else abs(sin(t*4))*.03,z if not p else -2.2);a=amp('ฆาตกร')
        if not p:rot(K['armL'],sin(t*3)*.1,0,.04);rot(K['armR'],-sin(t*3)*.1,0,-.06);rot(K['head'],.1-.12*u+.04*a,0,.05);look((.75-u*.4,.55,3.6),(0,2.15,-2.4),37,.05,focus=(0,2.8,z+.5),f=1.6)
        else:
            q=ss(.6,1.7,t);h=(.0-.72,2.35,-2.2+1.15);rot(K['armR'],-1.75*q-.03*sin(t*21)*q,0,.1*q);rot(K['head'],.06+.05*a,-.1,.05*q);R.tick(max(0,t-.9)*1.2,-.72,1.9,-1.3,.42*q+.001);gl.location=(-.72,.6,2.5);gl.data.energy=150*q*(.85+.15*sin(t*17));look((-1.1+u*.5,2.0,5.0-u*.9),(-.25,2.35,-2.0),33,-.04,focus=(-.4,2.6,-1.4),f=1.6)
    return f
def kil1():return kil(0)
def kil2():return kil(1)
def beg():
    b=roofset(.6,s=.16,cam=.07);n=person(OUT['nt']);K=mkkiller();smallring(K);ev=tb(.62,.4,.05,_rm('envl',0xd9b98a,.8),0,0,0,.01);ev.parent=n['armR'];ev.location=(0,-.1,-1.0);rl((4,4.6,-2),(0,2.2,1),900,(.55,.72,1),1);rl((-2.6,3.0,6.4),(0,2.4,.5),430,(1,.72,.48),1)
    def f(t,u):b();q=ss(.2,.8,t);use(n,.15,0,.2,.12);sh=sin(t*26)*.012;pose(n,armR=(-1.35*q+sh,0,.12),armL=(-.35,0,-.25),head=(.05+.16*ss(2.2,3,t),-.08,0),torso=(.12*q,0,0));fc(n,'นที',brow=-1.1,smile=-.8,eye=1.05,wet=t>1.9,ly=.2*ss(2.2,3,t));pos(K['root'],-1.75,0,3.6);rot(K['root'],0,PI-.35,0);look((-.25+u*.35,2.6,8.4-u*.8),(.0,2.2,0),27,focus=(.15,2.65,.6),f=1.5)
    return f
def fall():
    env('rooftop_59f',.2,1,RC,cam=.05);wetness(1);n=person(OUT['nt']);bokeh(700,((-46,46),(-70,-55),(-60,44)),e=16,r=(.12,.4));ph=phoneobj(screen('mom6','แม่'));rl((-3.5,3.5,-3),(0,0,0),650,(.5,.7,1),1);rl((3,-2.5,1),(0,0,0),330,(1,.5,.22),1.4);g=rl((0,0,0),(0,0,0),30,(.75,.85,1),.4)
    for x in range(-3,4):tb(.35,.05,120,_rm('rd',0xff9a40,.5,emit=.5),x*13,-72,0,0);tb(120,.05,.35,_rm('rd',0,0),0,-72,x*13,0)
    def f(t,u):use(n,.2,0,.1);rot(n['root'],-PI/2,0,.1+u*.25);film.fallpose(n,t);rot(n['armR'],-2.0-ss(.4,2,t)*.4,0,.1);fc(n,'นที',eye=1.0,brow=-1.1,wet=1,smile=-.6,nob=1,lx=-.7);pos(ph,-.95,1.7+u*.35,-1.25);rot(ph,-PI/2+.2+sin(t)*.1,0,.35+t*.35);ph.scale=(1.35,)*3;look((-.1,7.6-u*.4+0,-2.2),(-.1,0,-2.1),38,.12-u*.25,(0,0,-1),(0,.6,-2.3),.45)
    return f
def voidset(near):
    env('drachenfels_cellar',.02,0,(.3,.5,1),cam=.003);A=magic(5);C=magic(9);m=_rm('mir',0x04060c,.04,1);tb(90,.1,90,pbr('vfl','medieval_blocks_03',3,world=1,puddle=1.6,val=.25),0,-2.6,0,0);n=person(OUT['nt']);n_=blocky.Ribbons(12,7,5,[0x1a80ff,0x40c8ff,0x6a30ff]);Q=blocky.Cubes(120,5.5,8,(0x7fd8ff,0x4a90ff,0xb090ff),3,.05,5)
    pl=pbr('pill','medieval_blocks_03',2.2,val=.35)
    for i in [0,1,2,3,4,5,6,7,8,9]:
        a=PI+(i+.5)/10*PI;tb(1.9,26,1.9,pl,19*cos(a),8,19*sin(a)-6,.05)
    rl((0,-.6,1.2),(0,3,0),300,(.2,.6,1),3.2);rl((-4,6.5,-5),(0,2.2,0),900,(.35,.6,1),1.2);rl((4,3.6,5),(0,2.2,0),130,(.8,.88,1),1.4)
    def tk(t,u,k):
        s=max(.001,k);A.scale=(s,)*3;pos(A,0,-.55,0);C.scale=(s,)*3;pos(C,0,-2.35,0);spin(A,-t*.4);spin(C,t*.22);n_.tick(min(t*1.1,1.7),0,-2.2,-4.6 if near else 0,1.35);n_.g.rotation_euler=(0,0,t*.9);Q.tick(t,0,-2.4,0,.7);use(n,0,.15+sin(t*1.4)*.1,0,.05);film.soul(n,t)
    return n,tk
def void1():
    n,tk=voidset(0)
    def f(t,u):tk(t,u,ss(0,.9,t));rot(n['head'],.25,0,.05);fc(n,eye=0,smile=-.2,brow=-.6);look((2.2-u*2.4,3.2+u*1.2,14.5-u*2.2),(0,1.6,0),36,.03,focus=(0,2,0),f=3)
    return f
def void2():
    n,tk=voidset(1)
    def f(t,u):tk(t+2.5,u,1);k=ss(1.2,1.5,t);rot(n['head'],.2-.2*k,0,0);fc(n,eye=k*1.05,smile=-.4,brow=-.8,nob=1);look((-1.3+u*.6,2.9,8.6-u*1.4),(0,2.2,0),32,focus=(0,2.7,.4),f=1.8)
    return f
def void3():
    n,tk=voidset(1);rl((-2.5,3,3.6),(0,2.7,0),60,(.5,.8,1),.8)
    def f(t,u):tk(t+5,u,1);rot(n['head'],.08,.12,0);fc(n,'นที',brow=-1.1,smile=-.7,wet=1,lx=.4,nob=0);look((.55-u*.2,2.7,4.7-u*.5),(0,2.65,0),24,focus=(0,2.75,.4),f=1.1)
    return f
def meadow(rotz,nb=5200):
    wetness(0);env('gruntowa-meadow-after',1.0,rotz,cam=.9);tb(300,.2,300,pbr('gg','leafy_grass',2.2,world=1,val=.75,tint=0x5c8a38),0,-.1,0,0);R=random.Random(4);vs=[];fs=[]
    for i in range(nb):
        x,z=R.uniform(-6,6),R.uniform(-9,6);h=R.uniform(.12,.4);w=.018;a=R.uniform(0,PI);dx,dz=w*cos(a),w*sin(a);l=R.uniform(-.12,.12);k=len(vs);vs+=[(x-dx,-z+dz,0),(x+dx,-z-dz,0),(x+l+dx*.4,-z,h*.7),(x+l*1.8,-z+l,h)];fs.append((k,k+1,k+2,k+3))
    d=bpy.data.meshes.new('gr');d.from_pydata(vs,[],fs);m=_rm('blade',0x4c7a2a,.55);m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0;d.materials.append(m);link(bpy.data.objects.new('gr',d))
    fm=[_rm('fw%d'%i,c,.6) for i,c in enumerate((0xf4f0e0,0xf2c640,0xc070d0))]
    for i in range(70):x,z=R.uniform(-5,5),R.uniform(-8,4);h=R.uniform(.2,.42);tb(.09,.05,.09,fm[i%3],x,h,z,.02)
    l=bpy.data.lights.new('s','SUN');l.energy=3.4;l.color=(1,.9,.74);l.angle=.03;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(.85,.3,.6)
def wake():
    meadow(1.0);n=person(OUT['ren']);[hide(o) for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('scarf') and max(o.dimensions)<.93];print('SC',[(o.name,tuple(round(x,2) for x in o.dimensions)) for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('scarf')]);rl((-4,4,-3),(0,1.6,0),200,(1,.9,.7),2)
    def f(t,u):
        q=ss(.7,1.5,t);use(n,0,lerp(-.35,-.62,q),0,.25);rot(n['root'],-1.15*(1-q),.25,0);pose(n,legL=(-1.45*q-.1,0,.12),legR=(-1.4*q-.05,0,-.12),armL=(-.35*q+.25*(1-q),0,.3),armR=(-.4*q+.25*(1-q),0,-.35),head=(.15*bump(1.2,2,t),.5*sin(ss(1.7,2.9,t)*PI*1.5),0));fc(n,eye=ss(.45,.8,t)*1.1,brow=-.5,browY=ss(1.4,1.8,t),smile=-.2,lx=sin(ss(1.7,2.9,t)*PI*1.5),nob=1);look((1.9-u*.7,1.25+u*.2,8.2-u*1.0),(0,lerp(.9,1.55,q),0),30,focus=(0,lerp(1,2.1,q),.3),f=1.5)
    return f
def dragon():
    D_=film.skyset();clean(['cloud','m1','m2','mo','wfall']);meadow(1.0,3600);n=person(OUT['ren'])
    for o in bpy.data.objects:
        if o.data and getattr(o.data,'materials',None) and len(o.data.materials) and o.data.materials[0] and o.data.materials[0].name in('m1','m2'):o.hide_render=True
    def f(t,u):
        use(n,-.35,-.05,.6,PI-.5);pose(n,head=(-.42,.1,0),torso=(-.08,0,0),armL=(-.1,0,.15),armR=(-1.2-ss(.6,1.2,t)*.3,0,-.4));fc(n,'นที',eye=1.3,brow=-.3,browY=1)
        for i,(G,y) in enumerate(D_['isl']):G.location.z=y+sin(t*.8+i*2)*.3-20
        d=D_['d'];q=u;e_=ss(0,1,q);pos(d,lerp(-24,7,q),lerp(26,17,e_)+sin(t*2.6)*.7,lerp(-52,-21,q));rot(d,.12,.95-.25*e_,-.22*sin(q*PI));d.scale=(2.5,)*3
        for w,s in D_['w']:rot(w,0,0,s*(sin(t*5.2)*.55+.1))
        look((.9-u*.4,1.5,9.4),(.3+u*.6,6.0+u*.8,-6),54,.02,focus=(0,16,-30),f=11)
    return f
FN={e[0]:globals()[{'tower':'tower_','open':'open_'}.get(e[0],e[0])] for e in E}
def run(sid,frames,w,spp,th,out,exr=1):
    global SID,NOWT
    SID=sid;film.SH={};s=setup(w,spp,th);wetness(0);D=DUR[sid];film.NOW=0;f=FN[sid]();n=0
    v=s.view_layers[0];setattr(v,'use_pass_depth' if hasattr(v,'use_pass_depth') else 'use_pass_z',True)
    if exr:s.render.image_settings.media_type='MULTI_LAYER_IMAGE';s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA'
    else:s.render.image_settings.file_format='JPEG'
    for k in frames:
        p=out%(sid,k)
        if os.path.exists(p):continue
        t=min(k/RATE,D);t0=time.time()
        def setn(q):global NOWT;NOWT=q;film.NOW=q
        perf.perform(f,t,D,setn);NOWT=t;ripple(t);tmp=p.replace(sid,'tmp_'+sid);s.render.filepath=tmp;bpy.ops.render.render(write_still=True);os.replace(tmp,p);n+=1
        print('OK',sid,k,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[3:]:
            i,q=(a.split(':')+['.55'])[:2]
            try:run(i,[round(DUR[i]*12*float(q))],int(sys.argv[2]),10,1,X+'st4/%s_%03d.jpg',0)
            except Exception:import traceback;print('ERR',i,traceback.format_exc()[-700:],flush=True)
