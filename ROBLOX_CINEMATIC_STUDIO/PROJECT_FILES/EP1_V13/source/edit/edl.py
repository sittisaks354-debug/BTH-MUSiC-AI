"""edl.py (V13): the edit of the new EP.1 opening. every cut, voice, caption, panel, sound and cue hangs on the cut it belongs to
clips: v/<id>/ (576x1024, 24 fps) made from the first pictures ku/<id>.png"""
import json,os,cv2,numpy as np
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';FPS=30
SEG=json.load(open(E+'vox/use/seg.json'))
def vf(i):
    f=f'{E}vox/use13/{i}.wav';return f if os.path.exists(f) else f'{E}vox/use/{i}.wav'
D={};ORDER=[];V=[];CAP=[];SFX=[];MUS=[];_t=[0]
def cut(id,n,clip=None,**k):
    k.setdefault('pre',1.)
    D[id]=dict(id=id,n=n,clip=clip,t0=_t[0]/FPS,f0=_t[0],**k);ORDER.append(id);_t[0]+=n
def T(c,o=0.):return D[c]['t0']+o
def vo(id,c,o,bus='dlg',g=0.,**k):V.append(dict(id=id,t=T(c,o),bus=bus,g=g,**k))
def cap(id,c,o,d,text,who='nt',kind='say',y=1500):CAP.append(dict(id=id,t0=T(c,o),t1=T(c,o+d),text=text,who=who,kind=kind,y=y))
def fx(f,c,o,g=0.,pan=0.,**k):SFX.append(dict(f=f,t=T(c,o),g=g,pan=pan,**k))
def mus(f,c0,o0,c1,o1,g=-8.,at=0.,**k):MUS.append(dict(f=f,t0=T(c0,o0),t1=T(c1,o1),g=g,at=at,**k))
from ui import spr,back,ease
import hud,light
from light import GOLD,VIO,CYA,PNK
P=lambda n:spr(f'{E}tx/p/{n}.png')
def captions(t):
    o=[]
    for c in CAP:
        if c['t0']<=t<c['t1']:a=t-c['t0'];b=c['t1']-t;z=.80+.20*back(a/.20);o.append((spr(f"{E}tx/cap13/{c['id']}.png"),0,c['y']-200,min(1.,a/.07+.25,b/.10+.1),z))
    return o
def label_draw(t0):
    """printed label; the rain takes the ink away and the name appears"""
    def f(t,k):
        a=P('lab_print');n=P('lab_name');h,w=n.shape[:2];u=(t-t0)/.75;x=np.linspace(0,1,w,dtype=np.float32)[None,:,None]
        r=np.random.default_rng(3).normal(0,1,(h//40+2,w//40+2)).astype(np.float32);r=cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)[...,None]*.05
        front=.20+.62*u;m=np.clip((front-x+r)/.05,0,1);ink=n*m;ed=np.exp(-((front-x+r)/.035)**2)*n[...,3:]*(1 if 0<u<1.25 else 0);o=a*(1-ink[...,3:])+ink;gl=np.float32([255,90,190,0])[None,None]*ed*.9;return o+gl
    return f
class Title:
    """the title on one line in the sky over the living picture. rays come out of the moon, a dark glow keeps the letters readable, name of the episode on the wet floor"""
    def __init__(s,hit=.17,cy=418,z=.885,moon=(572,262),sub=(.55,1480)):s.h,s.cy,s.z,s.moon,s.sub=hit,cy,z,moon,sub;s.S={}
    def __call__(s,fr,t,k,u):
        import fxl
        if t<s.h-.17:return fr
        t3=P('title1');h,w=t3.shape[:2];y0=s.cy-h/2
        if 'g' not in s.S:
            yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);dx,dy=xx-s.moon[0],yy-s.moon[1];a=np.arctan2(dy,dx);r=np.hypot(dx,dy);s.S['ray']=(np.clip(np.sin(a*11)*.5+.5,0,1)**4*np.exp(-r/620)*np.clip((r-175)/60,0,1));s.S['g']=(np.exp(-((r-175).clip(0)/300)**2))[...,None]
            m=np.zeros((1920,1080),np.float32);y=int(y0);m[y:y+h]=t3[...,3]/255 if t3[...,3].max()>1.5 else t3[...,3];q=cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA);q=np.maximum(np.clip(cv2.GaussianBlur(q,(0,0),7)*1.5,0,1),np.clip(cv2.GaussianBlur(q,(0,0),22)*1.4,0,1)*.8);s.S['d']=cv2.resize(q,(1080,1920),interpolation=cv2.INTER_CUBIC)[...,None];s.S['d']=s.S['d']*(1-.85*np.clip((190-r)/22,0,1)[...,None])      # no grey smear on the white moon
        q=t-s.h;hit=float(np.clip(q/.05,0,1));ray=cv2.warpAffine(s.S['ray'],cv2.getRotationMatrix2D(s.moon,t*11,1.),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]
        fr=fr+ray*np.float32([215,120,175])*.50*hit+s.S['g']*np.float32([190,70,140])*.17*hit*(1+2.4*float(np.exp(-max(q,0)*5)));fr=fr*(1-.62*hit*s.S['d'])
        z,a=(3.4-2.4*ease((q+.17)/.17),ease((q+.17)/.12)) if q<0 else (1+.055*np.exp(-q*9)*np.cos(q*38)+.035*u,1.)
        v=(q-.50)/.55
        if 0<v<1:
            X=np.arange(w,dtype=np.float32)[None]-np.arange(h,dtype=np.float32)[:,None]*.45;b=np.exp(-((X-(-250+v*(w+450)))/60)**2)[...,None];t3=t3.copy();t3[...,:3]+=b*t3[...,3:]*150
        fr=fxl.over(fr,t3,0,y0,float(a),float(z*s.z),540,s.cy)
        if s.sub and t>=s.sub[0]:e=(t-s.sub[0])/.22;fr=fxl.over(fr,P('sub'),0,s.sub[1],float(np.clip(e*2.4,0,1)),float(.86+.14*back(min(e,1))),540,s.sub[1]+150)
        return fr
class Bolt:
    """a painted lightning bolt that really strikes: the bolt is taken out of the sky and comes back only for the flickers of each strike. poly = area of the bolt, trunk = middle of its glow (key pixels)"""
    def __init__(s,poly,trunk,strikes,r=62,gone=()):s.p=np.float32(poly)*1.875;s.c=np.float32(trunk)*1.875;s.s=strikes;s.r=r*1.875;s.M=None;s.gone=gone      # gone: branches that never show (one ended in his hair)
    def __call__(s,fr,t,k,u):
        if s.M is None:
            s.b=(max(int(s.p[:,0].min())-30,0),max(int(s.p[:,1].min())-30,0),min(int(s.p[:,0].max())+30,1080),min(int(s.p[:,1].max())+30,1920));x0,y0,x1,y1=s.b;m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.int32(s.p-np.float32([x0,y0]))],255);s.M=cv2.GaussianBlur(np.float32(m)/255,(0,0),6)[...,None];g=np.zeros_like(m);[cv2.fillPoly(g,[np.int32(np.float32(q)*1.875-np.float32([x0,y0]))],255) for q in s.gone];s.Gn=1-cv2.GaussianBlur(np.float32(g)/255,(0,0),9)[...,None];yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);s.G=np.exp(-((xx-s.c[0])**2+(yy-s.c[1])**2)/(2*s.r**2))[...,None]
        a=0.
        for t0,v,d in s.s:a+=v*np.exp(-(t-t0)/d) if t>=t0 else 0.
        a=float(min(a,1.25));x0,y0,x1,y1=s.b;R=fr[y0:y1,x0:x1];K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25));q=cv2.GaussianBlur(R,(0,0),1.);bg=cv2.GaussianBlur(cv2.morphologyEx(q,cv2.MORPH_OPEN,K),(0,0),5.);w=np.clip((q.mean(2)-bg.mean(2)-9)/16,0,1);w=cv2.GaussianBlur(cv2.dilate(w,np.ones((7,7))),(0,0),2.)[...,None]*s.M
        v=min(a,1.)*s.Gn;o=R*(1-w*(1-v))+bg*w*(1-v);fr=fr.copy();fr[y0:y1,x0:x1]=o;return fr*(1+s.G*(-.30+.48*a))+s.G*np.float32([70,40,52])*a*.22
RAIN=lambda k=.7,near=.7:('rain',dict(k=k,near=near));DUST=lambda s,n=80:('dust',dict(n=n,seed=s))
SUN=dict(sat=1.03,con=1.02,vig=.08);NIGHT=dict(gam=.86,vig=.06,sat=1.04)
# ================================================================ A. cold open on the roof
def look(*K,shake=0.):
    """acting of the eyes: keys (time, x, y, size of the iris); the eyes jump from one point to the next in a tenth of a second, as real eyes do"""
    def f(t):
        g=np.float32(K[0][1:])
        for a,b in zip(K,K[1:]):v=np.clip((t-b[0])/.10,0,1);g=g*(1-v)+np.float32(b[1:])*v
        return dict(g=(float(g[0])+shake*float(np.sin(t*62)+.6*np.sin(t*97+1)),float(g[1])+shake*.5*float(np.sin(t*81+2)),float(g[2])))
    return f
from ann import A as ANN
def F(*L):return [f for f in L if f['ann'] in ANN]        # faces that are already measured on their picture
cut('A1',66,'S01',rate=.62,fx=[RAIN(.6)],faces=[dict(seed=5,exp=look((0,.1,-.1,1.),(.62,0,1.,1.)))],cam=lambda t,u:dict(z=1.02+.07*u,cx=430,cy=820),flash=[(1.28,.09,.55),(1.40,.16,.35)],grade=dict(NIGHT,veil=(.35,.30)),bloom=(.28,165))
cut('A2',66,'S02',rate=.55,fx=[RAIN(.55)],cam=lambda t,u:dict(z=1.03+.13*ease(u),cx=540,cy=1000),grade=NIGHT,bloom=(.26,165),locks=[dict(name='label',quad=[(141,376),(443,366),(446,652),(146,661)],draw=label_draw(.55),mode='ink')])
cut('A3',33,'S03',rate=.74,fx=[RAIN(.8,1.)],faces=[dict(seed=3,noblink=[(0,33)],sac=.3,exp=look((0,0,.2,1.),(.10,0,.15,.76),shake=.10))],cam=lambda t,u:dict(z=1.08+.16*u*u,cy=770),under=[light.Streaks(n=34,vp=(540,800),keep=(540,800,440,600),k=.55,v=1.5)],flash=[(.10,.09,.9),(.24,.14,.6)],shake=[(.12,14)],chroma=1.,grade=dict(gam=.74,vig=.03,sat=1.03),bloom=(.30,162))
cut('A4',75,'S04',rate=.325,fx=[RAIN(.5)],faces=[dict(seed=9,noblink=[(0,30)],exp=look((0,0,.4,.95),(.42,1.,-.4,.95)))],cam=lambda t,u:dict(z=1.02+.035*u,cy=1100),shake=[(.17,26)],flash=[(.17,.09,.8),(1.30,.13,.30)],under=[Bolt([(0,318),(30,322),(62,334),(100,338),(215,384),(215,428),(196,474),(164,490),(150,490),(116,506),(56,470),(0,470)],(64,372),[(.17,1.2,.14),(1.30,1.1,.06),(1.47,1.2,.15)],gone=[[(133,425),(168,418),(205,470),(196,500),(140,500),(138,470)]]),Title()],grade=dict(NIGHT,veil=(.45,.42)),bloom=(.28,175))
vo('01a','A1',.06,'inner');cap('c01a','A1',.06,2.12,'งานส่งชิ้นสุดท้าย<br>ใน<b>ชีวิตผม</b>',kind='inner',y=1560)
vo('01b','A2',.28,'inner');cap('c01b','A2',.28,1.85,'ชื่อผู้รับ... คือ<b>ผมเอง</b>',kind='inner',y=1620)
# ================================================================ B. the man who cannot say no
cut('B1',96,'S05',rate=.52,faces=F(dict(ann='S05',seed=31,exp=look((0,.5,-.9,1.))),dict(ann='S05b',talk=[('02',.26)],seed=32,exp=look((0,-.4,.9,1.)))),fx=[DUST(2)],cam=lambda t,u:dict(z=1.10-.05*ease(u),cy=700),top=[hud.slide('t_5h',-88,64,.10,2.2,z=.70)],tin=('white',.05),grade=SUN)
cut('B2',39,'S06',rate=.80,faces=F(dict(ann='S06',talk=[('03',.28)],seed=33,c=.9,exp=look((0,.4,-.8,1.),(.75,0,0,1.)))),fx=[DUST(3,70)],cam=lambda t,u:dict(z=1.0+.05*u,cy=880),top=[hud.mission(0.,1.,t0=.45,enter=.05,num=1)],grade=SUN)
cut('B3',32,'S07',rate=.9,faces=F(dict(ann='S07',seed=34,exp=look((0,.8,0,1.),(.35,.3,.9,.85))),dict(ann='S07b',seed=35)),fx=[DUST(4,60)],cam=lambda t,u:dict(z=1.0+.04*u,cy=900),top=[hud.mission(1.,3.,t0=.05),hud.pop('pl_plant',300,1500,.28,1.0,rise=40)],tin=('whip',1),grade=SUN)
cut('B4',32,'S08',rate=.9,faces=F(dict(ann='S08',seed=36,exp=look((0,-.8,.3,1.),(.35,-.2,-.8,.85))),dict(ann='S08b',seed=37)),fx=[DUST(5,60)],cam=lambda t,u:dict(z=1.0+.04*u,cy=900),top=[hud.mission(3.,5.,t0=.05),hud.pop('pl_bear',240,1500,.28,1.0,rise=40)],tin=('whip',1),grade=SUN)
cut('B5',87,'S10',rate=.55,faces=F(dict(ann='S10b',talk=[('04',.10)],seed=38,c=.8,exp=look((0,.8,0,1.),(1.5,.4,.9,1.))),dict(ann='S10',seed=39,exp=look((0,-.8,.1,1.),(1.5,-.6,1.,.82)))),fx=[DUST(6,60)],cam=lambda t,u:dict(z=1.0+.06*ease(u),cy=820),top=[hud.mission(5.,8.,t0=.05),hud.pop('pl_bag',270,1240,1.55,2.75,rise=30)],tin=('whip',1),grade=SUN)
cut('B6',57,'S11',rate=.76,faces=F(dict(ann='S11',talk=[('05',.38)],seed=40,exp=look((0,0,-.9,.9),(1.0,.7,.2,1.)))),fx=[DUST(7,90)],cam=lambda t,u:dict(z=1.03+.02*np.sin(t*3),rot=.8*np.sin(t*5.2)*(1-.4*u),cy=1000),shake=[(1.05,8)],grade=SUN)
cut('B7',72,'S12',rate=.60,faces=F(dict(ann='S12',seed=41,noblink=[(10,34)],exp=look((0,0,.9,1.),(.62,0,.6,.76),(1.35,0,1.,1.)))),fx=[DUST(8,50)],cam=lambda t,u:dict(z=1.0+.08*ease(u),cy=760),top=[hud.rate(.15,.62,1.05,y=1240)],shake=[(.62,12)],grade=SUN,tout=('whip',1))
vo('02','B1',.26,'phone',g=2.6);cap('c02','B1',.62,2.35,'ลิฟต์เสียนะ<br>เดินขึ้นมาเอง <b>ชั้นแปด!</b>','cust',y=1580)
vo('03','B2',.28);cap('c03','B2',.28,.98,'<b>ได้</b>ครับ','nt',y=1600)
vo('04','B5',.10,g=1.);cap('c04','B5',.12,2.6,'ขากลับ<br>ฝากทิ้ง<b>ขยะ</b>ด้วยสิจ๊ะ','auntie',y=1620)
vo('05','B6',.38);cap('c05','B6',.38,1.45,'ได้... <b>ครับ...</b>','nt',y=1620)
# ================================================================ C. the road
cut('C1',90,'S13',rate=.58,lock=0,match=.4,under=[light.Streaks(n=30,vp=(560,700),keep=(540,1010,360,620),k=.62,v=1.25)],faces=F(dict(ann='S13',seed=42,exp=look((0,0,0,1.)))),fx=[RAIN(.45,.6)],cam=lambda t,u:dict(z=1.02+.05*u,dx=5*np.sin(t*9),dy=4*np.sin(t*13+1),rot=.3*np.sin(t*4)),top=[hud.pop('ct',0,44,.30,2.9),hud.Counter(3902,4213,.42,1.15,y=168),hud.pop('ct2',0,352,1.62,2.9)],tin=('whip',1),bloom=(.28,170),grade=dict(veil=(.42,.42),vig=.06,sat=1.04))
cut('C2',108,'S14',rate=.445,faces=F(dict(ann='S14',seed=43,exp=look((0,0,.9,1.),(2.05,.2,-.3,1.),(2.9,0,.7,1.)))),fx=[RAIN(.40,.6)],top=[hud.choice(.95,2.02,y=1352)],cam=lambda t,u:dict(z=1.02+.08*ease(u),cy=840),bloom=(.28,170),grade=dict(vig=.06,sat=1.04))
vo('06a','C1',.15,'inner');cap('c06a','C1',.15,.84,'<b>สี่พันกว่า</b>เที่ยว',kind='inner',y=1640);cap('c06b','C1',1.0,1.92,'ผม<b>ไม่เคย</b>ส่งพลาดเลย',kind='inner',y=1640)
vo('06b','C2',.25,'inner');cap('c06c','C2',.25,1.6,'แล้วก็<b>ไม่เคย</b>พูดว่า',kind='inner',y=1650);cap('c06d','C2',2.02,1.45,'<b>“ไม่”</b>',kind='shout',y=1640)
# ================================================================ sound
def sounds():
    fx('rain_heavy','A1',0,-15,fi=.01,fo=.02,dur=T('A4',.17));fx('rain_roof','A1',0,-19,fi=.01,fo=.02,ss=2,dur=T('A4',.17),hi=5000)
    fx('thunder3','A1',1.0,-9,room='roof');fx('elec1','A1',.05,-20,hi=7000,dur=1.8,fo=.5);fx('gleam','A2',.55-1.35,-19);fx('elec2','A2',.55,-26,hi=6000,dur=.9)
    fx('slam','A3',.08,-9,lo=300,room='roof');fx('thunder1','A3',.10,-4,ss=.55,fo=1.2,dur=5.,lo=60);fx('boom','A3',.08,-9);fx('thunder2','A4',1.30,-1,lo=60,fo=1.,dur=1.9);fx('elec1','A4',1.28,-10,hi=8000,dur=.6,fo=.3);fx('gasp','A3',.16,-8);fx('heart','A2',.15,-13,dur=2.0,fo=.2)
    fx('wh3','A4',.17-.69,-7);fx('boom','A4',.08,.2,lo=42);fx('slam','A4',.16,-7,room='soul');fx('chup','A4',.75-.35,-21,dur=2.,fo=.8)
    fx('birds1','B1',0,-25,pan=.4,fo=.5);fx('market','B1',0,-29,hi=1800,fi=.2,fo=.4,dur=T('C1')-T('B1'));fx('wh1','B1',-.12,-18,pan=-.4);fx('stairs1','B1',.15,-22,room='stair',dur=2.7,fo=.3)
    fx('blip','B2',.10,-15);fx('chup','B2',.45,-19,dur=.8,fo=.3);fx('box1','B2',.65,-19,room='stair',dur=1.2)
    for c,s in (('B3','box2'),('B4','box1')):fx('wh2',c,-.12,-14);fx(s,c,.26,-10,room='stair',dur=1.2,fo=.3);fx('blip',c,.30,-12);fx('chup',c,.05,-21,dur=.6,fo=.2)
    fx('wh2','B5',-.24,-18);fx('door1','B5',-.58,-17,room='stair',dur=1.6,fo=.4);fx('bag','B5',.75,-12,ss=4.4,dur=1.1,fo=.2);fx('blip','B5',1.57,-11);fx('chup','B5',.05,-21,dur=.6,fo=.2)
    fx('bag','B6',.0,-17,ss=8,dur=1.6,fo=.3);fx('box2','B6',.05,-9,room='stair',dur=2.0,fo=.3);fx('stairs2','B6',.1,-17,ss=.85,dur=1.8,room='stair',fo=.3);fx('crash','B6',1.05-.37,-13,room='stair')
    fx('vib1','B7',.02,-14,dur=.5);fx('wh4','B7',.10,-15);fx('star0','B7',.60,-6);fx('chdown','B7',.98-.05,-9,dur=2.0,fo=.6)
    fx('wh3','C1',-.62,-9);fx('scooter1','C1',-.1,-11,dur=3.4,fi=.12,fo=.5,pan=-.1);fx('splash1','C1',.05,-12,pan=.3);fx('splash2','C1',1.15,-15,pan=-.4);fx('rain_win','C1',0,-19,fi=.05,fo=.5,dur=6.4);fx('chup','C1',.42,-18,dur=1.4,fo=.3);fx('star3','C1',1.57,-12)
    fx('scooter2','C2',-.15,-15,dur=3.6,fi=.2,fo=.9,pan=.15);fx('blip','C2',.95,-15);fx('chdown','C2',2.00,-12,dur=1.2,fo=.4);fx('chup','C2',2.42,-15,dur=1.,fo=.4);fx('thunder2','C2',1.90,-19,fo=.6,dur=1.7,lo=40,hi=900)
    mus('open_a','A1',.11,'A4',.10,-10,fi=.05,fo=.02);mus('open_a','A4',.10,'B1',.05,-5,at=5.49,fi=.004,fo=.35);mus('stairs_a','B1',0,'C2',3.55,-8,at=.012+3*.53575,fi=.03,fo=.6)      # the big hit of open_a (5.56 s) falls on the title
sounds()
if os.environ.get('FULL'):        # the whole episode: scenes C to H follow the opening
    from quads import QUAD,NUMS
    _src=compile(open(E+'e13/edl_ch13.py').read(),'edl_ch13.py','exec');_n=(_t[0],len(ORDER),len(V),len(CAP),len(SFX),len(MUS));_T=T;T=lambda c,o=0.:(D[c]['t0'] if c in D else 0.)+o
    exec(_src);T=_T;_t[0]=_n[0];del ORDER[_n[1]:],V[_n[2]:],CAP[_n[3]:],SFX[_n[4]:],MUS[_n[5]:]     # first pass only learns where every cut lies
    exec(_src)
# shots acted with the sharp puppet (fx/puppet.py) instead of an AI clip
if not os.environ.get('NOPUP'):
    import pup13;pup13.VF=vf
    for _c in pup13.ACT:
        if _c in D:D[_c].update(base=pup13.base(_c),clip0=D[_c].get('clip'),clip=None,faces=[])
END=_t[0]/FPS
def build():
    import capt;capt.make(CAP);print('cuts',len(ORDER),'length',round(END,2),'s','longest',max(D[c]['n'] for c in ORDER)/30,'mean',round(END/len(ORDER),2))
    for c in ORDER:print(c,D[c]['clip'],round(D[c]['t0'],2),D[c]['n'])
if __name__=='__main__':build()
