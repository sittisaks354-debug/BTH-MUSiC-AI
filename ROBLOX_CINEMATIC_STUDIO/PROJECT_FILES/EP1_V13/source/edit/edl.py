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
    """the 3D title over the living picture, behind the two people (mask = their shapes in the first picture)"""
    def __init__(s,hit=.17,y=210,mask=None,z=.92):s.h,s.y,s.m,s.z=hit,y,mask,z;s.S={}
    def __call__(s,fr,t,k,u):
        import fxl
        if t<s.h-.17:return fr
        if 'g' not in s.S:
            yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);a=np.arctan2(yy-s.y-420,xx-540);rr=np.hypot(xx-540,yy-s.y-420);s.S['ray']=(np.clip(np.sin(a*9)*.5+.5,0,1)**3*np.exp(-rr/760))[...,None];s.S['g']=np.exp(-(rr/470)**2)[...,None]
        q=t-s.h;hit=float(np.clip(q/.05,0,1));ray=cv2.warpAffine(s.S['ray'],cv2.getRotationMatrix2D((540,s.y+420),t*13,1.25),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)[...,None]
        fr=fr*(1-.20*hit*s.S['g'])+ray*np.float32([200,95,160])*.42*hit+s.S['g']*np.float32([220,70,170])*.42*hit*(1+.9*float(np.exp(-max(q,0)*5)))
        z,a=(3.2-2.2*ease((q+.17)/.17),ease((q+.17)/.12)) if q<0 else (1+.055*np.exp(-q*9)*np.cos(q*38)+.05*u,1.);t3=P('title3d')
        v=(q-.58)/.55
        if 0<v<1:
            h,w=t3.shape[:2];X=np.arange(w,dtype=np.float32)[None]-np.arange(h,dtype=np.float32)[:,None]*.45;b=np.exp(-((X-(-300+v*(w+500)))/70)**2)[...,None];t3=t3.copy();t3[...,:3]+=b*t3[...,3:]*150
        fr=fxl.over(fr,t3,0,s.y-100,float(a),float(z*s.z),540,s.y+420);return fr
RAIN=lambda k=.7,near=.7:('rain',dict(k=k,near=near));DUST=lambda s,n=80:('dust',dict(n=n,seed=s))
SUN=dict(sat=1.03,con=1.02,vig=.08);NIGHT=dict(gam=.86,vig=.06,sat=1.04)
# ================================================================ A. cold open on the roof
cut('A1',66,'S01',rate=.62,fx=[RAIN(.6)],cam=lambda t,u:dict(z=1.02+.07*u,cx=430,cy=820),flash=[(1.28,.09,.55),(1.40,.16,.35)],grade=NIGHT,bloom=(.28,165))
cut('A2',66,'S02',rate=.55,fx=[RAIN(.55)],cam=lambda t,u:dict(z=1.03+.13*ease(u),cx=540,cy=1000),grade=NIGHT,bloom=(.26,165),locks=[dict(name='label',quad=[(141,376),(443,366),(446,652),(146,661)],draw=label_draw(.55),mode='ink')])
cut('A3',33,'S03',rate=.80,fx=[RAIN(.8,1.)],cam=lambda t,u:dict(z=1.02+.12*u*u,cy=860),flash=[(.10,.09,.9),(.24,.14,.6)],shake=[(.12,14)],chroma=1.,grade=NIGHT,bloom=(.30,162))
cut('A4',75,'S04',rate=.55,fx=[RAIN(.5)],cam=lambda t,u:dict(z=1.02+.06*u,cy=1300),shake=[(.17,26)],flash=[(.17,.09,.8)],under=[Title()],grade=NIGHT,bloom=(.28,175))
vo('01a','A1',.22,'inner');cap('c01a','A1',.22,1.9,'งานส่งชิ้นสุดท้าย<br>ใน<b>ชีวิตผม</b>',kind='inner',y=1560)
vo('01b','A2',.18,'inner');cap('c01b','A2',.18,1.85,'ชื่อผู้รับ... คือ<b>ผมเอง</b>',kind='inner',y=1620)
# ================================================================ B. the man who cannot say no
cut('B1',96,'S05',rate=.52,fx=[DUST(2)],cam=lambda t,u:dict(z=1.10-.05*ease(u),cy=700),top=[hud.slide('t_5h',0,96,.10,2.2)],tin=('white',.05),grade=SUN)
cut('B2',39,'S06',rate=.80,fx=[DUST(3,70)],cam=lambda t,u:dict(z=1.0+.05*u,cy=880),top=[hud.mission(0.,1.,t0=.45,enter=.05,num=1)],grade=SUN)
cut('B3',32,'S07',rate=.9,fx=[DUST(4,60)],cam=lambda t,u:dict(z=1.0+.04*u,cy=900),top=[hud.mission(1.,3.,t0=.05),hud.pop('pl_plant',300,1500,.28,1.0,rise=40)],tin=('whip',1),grade=SUN)
cut('B4',32,'S08',rate=.9,fx=[DUST(5,60)],cam=lambda t,u:dict(z=1.0+.04*u,cy=900),top=[hud.mission(3.,5.,t0=.05),hud.pop('pl_bear',240,1500,.28,1.0,rise=40)],tin=('whip',1),grade=SUN)
cut('B5',87,'S10',rate=.55,fx=[DUST(6,60)],cam=lambda t,u:dict(z=1.0+.06*ease(u),cy=820),top=[hud.mission(5.,8.,t0=.05),hud.pop('pl_bag',270,1240,1.55,2.75,rise=30)],tin=('whip',1),grade=SUN)
cut('B6',57,'S11',rate=.76,fx=[DUST(7,90)],cam=lambda t,u:dict(z=1.03+.02*np.sin(t*3),rot=.8*np.sin(t*5.2)*(1-.4*u),cy=1000),shake=[(1.05,8)],grade=SUN)
cut('B7',72,'S12',rate=.60,fx=[DUST(8,50)],cam=lambda t,u:dict(z=1.0+.08*ease(u),cy=760),top=[hud.rate(.15,.62,1.05,y=1240)],shake=[(.62,12)],grade=SUN,tout=('whip',1))
vo('02','B1',.18,'phone',g=1.8);cap('c02','B1',.55,2.35,'ลิฟต์เสียนะ<br>เดินขึ้นมาเอง <b>ชั้นแปด!</b>','cust',y=1580)
vo('03','B2',.28);cap('c03','B2',.28,.98,'<b>ได้</b>ครับ','nt',y=1600)
vo('04','B5',.10);cap('c04','B5',.10,2.55,'ขากลับ<br>ฝากทิ้ง<b>ขยะ</b>ด้วยสิจ๊ะ','auntie',y=1620)
vo('05','B6',.38);cap('c05','B6',.38,1.45,'ได้... <b>ครับ...</b>','nt',y=1620)
# ================================================================ C. the road
cut('C1',90,'S13',rate=.58,lock=0,match=.4,under=[light.Streaks(n=30,vp=(560,700),keep=(540,1010,360,620),k=.62,v=1.25)],fx=[RAIN(.45,.6)],cam=lambda t,u:dict(z=1.02+.05*u,dx=5*np.sin(t*9),dy=4*np.sin(t*13+1),rot=.3*np.sin(t*4)),top=[hud.pop('ct',0,80,.30,2.9),hud.Counter(3902,4213,.42,1.15,y=236),hud.pop('ct2',0,440,1.62,2.9)],tin=('whip',1),bloom=(.28,170),grade=dict(vig=.06,sat=1.04))
cut('C2',108,'S14',rate=.445,fx=[RAIN(.40,.6)],top=[hud.choice(.95,2.02,y=1190)],cam=lambda t,u:dict(z=1.02+.08*ease(u),cy=840),bloom=(.28,170),grade=dict(vig=.06,sat=1.04))
vo('06a','C1',.15,'inner');cap('c06a','C1',.15,1.15,'<b>สี่พันกว่า</b>เที่ยว',kind='inner',y=1640);cap('c06b','C1',1.42,1.3,'ผม<b>ไม่เคย</b>ส่งพลาด',kind='inner',y=1640)
vo('06b','C2',.25,'inner');cap('c06c','C2',.25,1.5,'แล้วก็<b>ไม่เคย</b>พูดว่า',kind='inner',y=1560);cap('c06d','C2',1.95,1.5,'<b>“ไม่”</b>',kind='shout',y=1560)
# ================================================================ sound
def sounds():
    fx('rain_heavy','A1',0,-13,fi=.01,fo=.02,dur=T('A4',.17));fx('rain_roof','A1',0,-19,fi=.01,fo=.02,ss=2,dur=T('A4',.17),hi=5000)
    fx('thunder3','A1',1.0,-9,room='roof');fx('elec1','A1',.05,-20,hi=7000,dur=1.8,fo=.5);fx('gleam','A2',.55-1.35,-19);fx('elec2','A2',.55,-26,hi=6000,dur=.9)
    fx('slam','A3',.08,-9,lo=300,room='roof');fx('thunder1','A3',.10,-3,ss=.55,fo=1.2,dur=5.);fx('boom','A3',.08,-9);fx('gasp','A3',.16,-8)
    fx('wh3','A4',.17-.69,-7);fx('boom','A4',.08,1.5);fx('slam','A4',.16,-7,room='soul');fx('chup','A4',.75-.35,-21,dur=2.,fo=.8)
    fx('birds1','B1',0,-25,pan=.4,fo=.5);fx('market','B1',0,-29,hi=1800,fi=.2,fo=.4,dur=T('C1')-T('B1'));fx('wh1','B1',.10,-14,pan=-.4);fx('stairs1','B1',.15,-22,room='stair',dur=2.7,fo=.3)
    fx('blip','B2',.10,-15);fx('chup','B2',.45,-19,dur=.8,fo=.3);fx('box1','B2',.65,-19,room='stair',dur=1.2)
    for c,s in (('B3','box2'),('B4','box1')):fx('wh2',c,-.12,-14);fx(s,c,.26,-10,room='stair',dur=1.2,fo=.3);fx('blip',c,.30,-12);fx('chup',c,.05,-21,dur=.6,fo=.2)
    fx('wh2','B5',-.12,-14);fx('door1','B5',-.45,-14,room='stair',dur=1.6,fo=.4);fx('bag','B5',.75,-12,ss=4.4,dur=1.1,fo=.2);fx('blip','B5',1.57,-11);fx('chup','B5',.05,-21,dur=.6,fo=.2)
    fx('bag','B6',.0,-17,ss=8,dur=1.6,fo=.3);fx('box2','B6',.05,-9,room='stair',dur=2.0,fo=.3);fx('stairs2','B6',.1,-17,ss=.85,dur=1.8,room='stair',fo=.3);fx('crash','B6',1.05-.37,-13,room='stair')
    fx('vib1','B7',.02,-14,dur=.5);fx('wh4','B7',.10,-15);fx('star0','B7',.60,-6);fx('chdown','B7',.98-.05,-9,dur=2.0,fo=.6)
    fx('wh3','C1',-.62,-9);fx('scooter1','C1',-.1,-11,dur=3.4,fi=.12,fo=.5,pan=-.1);fx('splash1','C1',.05,-12,pan=.3);fx('splash2','C1',1.15,-15,pan=-.4);fx('rain_win','C1',0,-19,fi=.05,fo=.5,dur=6.4);fx('chup','C1',.42,-18,dur=1.4,fo=.3);fx('star3','C1',1.57,-12)
    fx('scooter2','C2',-.15,-15,dur=3.6,fi=.2,fo=.9,pan=.15);fx('blip','C2',.95,-15);fx('chdown','C2',2.00,-12,dur=1.2,fo=.4);fx('chup','C2',2.42,-15,dur=1.,fo=.4);fx('thunder2','C2',1.90,-19,fo=.6,dur=1.7,lo=40,hi=900)
    mus('open_a','A1',.9,'B1',.05,-6,fo=.35);mus('stairs_a','B1',0,'C2',3.55,-8,at=.012+3*.53575,fi=.03,fo=.6)
sounds()
END=_t[0]/FPS
def build():
    import capt;capt.make(CAP);print('cuts',len(ORDER),'length',round(END,2),'s','longest',max(D[c]['n'] for c in ORDER)/30,'mean',round(END/len(ORDER),2))
    for c in ORDER:print(c,D[c]['clip'],round(D[c]['t0'],2),D[c]['n'])
if __name__=='__main__':build()
