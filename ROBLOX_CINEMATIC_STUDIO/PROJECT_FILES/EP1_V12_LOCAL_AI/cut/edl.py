"""edl.py: the edit of EP.1. every cut, voice, caption, sound and cue hangs on the cut it belongs to, so the timing can move without breaking anything"""
import json,os,cv2,numpy as np
E='/tmp/claude-0/s/924393148190/scratchpad/ep60/';FPS=30
SEG=json.load(open(E+'vox/use/seg.json'));vf=lambda i:f'{E}vox/use/{i}.wav'
D={};ORDER=[];V=[];CAP=[];SFX=[];MUS=[];_t=[0]
def cut(id,n,clip=None,**k):
    D[id]=dict(id=id,n=n,clip=clip,t0=_t[0]/FPS,f0=_t[0],**k);ORDER.append(id);_t[0]+=n
def T(c,o=0.):return D[c]['t0']+o
def vo(id,c,o,bus='dlg',g=0.,**k):V.append(dict(id=id,t=T(c,o),bus=bus,g=g,**k))
def cap(id,c,o,d,text,who='nt',kind='say',y=1440):CAP.append(dict(id=id,t0=T(c,o),t1=T(c,o+d),text=text,who=who,kind=kind,y=y))
def fx(f,c,o,g=0.,pan=0.,**k):SFX.append(dict(f=f,t=T(c,o),g=g,pan=pan,**k))
def mus(f,c0,o0,c1,o1,g=-8.,at=0.,**k):MUS.append(dict(f=f,t0=T(c0,o0),t1=T(c1,o1),g=g,at=at,**k))
_S={}
def spr(f):
    if f not in _S:
        i=cv2.imread(f,-1)
        if i.shape[2]==3:i=np.dstack([i,np.full(i.shape[:2],255,np.uint8)])
        i=i.astype(np.float32);a=i[...,3:]/255;_S[f]=np.dstack([i[...,:3]*a,a])
    return _S[f]
P=lambda n:spr(f'{E}tx/p/{n}.png')
def back(u,o=1.7):u=np.clip(u,0,1)-1;return 1+(o+1)*u**3+o*u**2
def ease(u):u=np.clip(u,0,1);return u*u*(3-2*u)
def captions(t):
    o=[]
    for c in CAP:
        if c['t0']<=t<c['t1']:a=t-c['t0'];b=c['t1']-t;z=.80+.20*back(a/.20);o.append((spr(f"{E}tx/cap/{c['id']}.png"),0,c['y']-200,min(1.,a/.07+.25,b/.10+.1),z))
    return o
# ---------------------------------------------------------------- drawings that belong to one cut
def label_draw(t0):
    def f(t,k):
        a=P('lab_print');n=P('lab_name');h,w=n.shape[:2];u=(t-t0)/.75;x=np.linspace(0,1,w,dtype=np.float32)[None,:,None]
        r=np.random.default_rng(3).normal(0,1,(h//40+2,w//40+2)).astype(np.float32);r=cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC)[...,None]*.05
        front=.20+.62*u;m=np.clip((front-x+r)/.05,0,1);ink=n*m;ed=np.exp(-((front-x+r)/.035)**2)*n[...,3:]*(1 if 0<u<1.25 else 0);o=a*(1-ink[...,3:])+ink;gl=np.float32([255,90,190,0])[None,None]*ed*.9;o=o+gl;return o
    return f
def app_draw(t0):
    def f(t,k):return P(f'app{int(np.clip((t-t0)*30,0,35)):02d}')
    return f
def slide(n,x,y,t0,t1,side=-1):
    from fxl import over
    def g(fr,t,k,u):
        if t<t0 or t>t1+.25:return fr
        a=ease((t-t0)/.28);b=ease((t-t1)/.22) if t>t1 else 0;s=P(n);return over(fr,s,x+side*(1-a)*700+side*b*700,y,min(1,(t-t0)/.1+.2)*(1-b*.6))
    return g
def title_base():
    S={}
    def f(t,k,u):
        import fxl
        if 'b' not in S:
            i=cv2.imread(E+'e1/ku/S03.png').astype(np.float32);i=cv2.GaussianBlur(i,(0,0),16);y=i.mean(2,keepdims=True);S['b']=(y+(i-y)*1.25)*np.float32([1.06,.84,.98])*.86+np.float32([30,10,18])
            yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);a=np.arctan2(yy-820,xx-540);rr=np.hypot(xx-540,yy-820);S['ray']=(np.clip(np.sin(a*9)*.5+.5,0,1)**3*np.exp(-rr/900))[...,None];S['glow']=np.exp(-(rr/520)**2)[...,None];S['t']=P('title3d')
            S['d']=fxl.Dust(150,seed=4,size=(2,11),v=(14,-150),col=(120,200,255),k=.8)
        fr=fxl.cam(S['b'],1.04+.17*u,rot=1.6*u,cy=820);hit=np.clip((t-.17)/.05,0,1);q=cv2.warpAffine(S['ray'],cv2.getRotationMatrix2D((540,820),t*13,1.25),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)[...,None];li=.9*np.exp(-((t-1.45)/.05)**2)+.6*np.exp(-((t-1.62)/.10)**2);fr=fr*(1+li);fr=fr+q*np.float32([200,95,160])*(.46+.2*np.sin(t*3.2))*hit+S['glow']*np.float32([220,70,170])*.52*hit*(1+.9*np.exp(-max(t-.17,0)*5))
        fr=S['d'].draw(fr,t,hit)
        if t<.17:z=3.2-2.2*ease(t/.17);a=ease(t/.12)
        else:v=t-.17;z=1+.055*np.exp(-v*9)*np.cos(v*38)+.075*u;a=1.
        s=S['t'];x,y=0,300
        # light sweep over the letters
        q=(t-.75)/.55
        if 0<q<1:
            h,w=s.shape[:2];X=np.arange(w,dtype=np.float32)[None]-np.arange(h,dtype=np.float32)[:,None]*.45;b=np.exp(-((X-(-300+q*(w+500)))/70)**2)[...,None];s=s.copy();s[...,:3]+=b*s[...,3:]*150
        fr=fxl.over(fr,s,x,y,a,z,540,520)
        if t>.52:v=(t-.52)/.22;fr=fxl.over(fr,P('sub'),0,1330+int(46*(1-ease(v))),ease(v),.9+.1*back(v))
        return fr
    return f
# ================================================================ A. cold open
FLOOR=[(0,1190),(1080,1130),(1080,1920),(0,1920)]
cut('A1',78,'S02',rate=.40,fx=[('rain',dict(k=.85)),('splash',dict(poly=FLOOR,rate=170))],cam=lambda t,u:dict(z=1.0+.075*u,cx=560,cy=960),flash=[(1.30,.09,.60),(1.42,.16,.38)])
cut('A2',75,'S01',rate=.62,locks=[dict(name='label',quad=[[160,366],[400,355],[441,577],[150,593]],draw=label_draw(.55),mode='ink')],fx=[('rain',dict(k=.62,near=.7))],cam=lambda t,u:dict(z=1.16+.16*ease(u),cx=560,cy=800,dy=70-30*u),grade=dict(gam=.80,vig=.06,sat=1.03),bloom=(.26,165))
cut('A3',40,'S03',rate=.75,fx=[('rain',dict(k=1.))],cam=lambda t,u:dict(z=1.02+.15*u*u,cx=540,cy=760),flash=[(.10,.09,1.1),(.24,.14,.7)],shake=[(.12,16)],chroma=1.2,bloom=(.34,160))
cut('A4',78,None,base=title_base(),shake=[(.17,30)],flash=[(.17,.09,.9)],grade=dict(vig=.22,sat=1.1),bloom=(.26,185))
vo('01','A1',.42,'inner');cap('c01a','A1',.42,2.0,'งานส่งชิ้นสุดท้าย<br>ใน<b>ชีวิตผม</b>',kind='inner');cap('c01b','A2',.24,1.75,'จ่าหน้าถึง<b>ตัวผมเอง</b>',kind='inner',y=1500)
# ================================================================ B. the man who cannot say no
SUN=dict(sat=1.02,con=1.02,vig=.10)
cut('B1',96,'S05',rate=.50,still=dict(poly=[[(0,0),(576,0),(576,548),(0,548)]],soft=20),fx=[('dust',dict(n=80,seed=2))],cam=lambda t,u:dict(z=1.13-.06*ease(u),cy=700,dy=26*(1-u)),top=[slide('t_5h',30,190,.12,2.3)],tin=('white',.05),grade=SUN)
cut('B2',48,'S07',rate=.80,faces=[dict(talk=[('03',.36)],seed=7,c=.5)],fx=[('dust',dict(n=70,seed=3))],cam=lambda t,u:dict(z=1.0+.05*u,cy=880),grade=SUN)
# the doorway stays the clean painted one; only the auntie moves in front of it
DOOR=dict(bg='S08_bg',poly=[[(0,0),(576,0),(576,398),(78,398),(78,528),(0,528)],[(0,964),(576,964),(576,1024),(0,1024)]],soft=16,ride=dict(ann='S08',inner=[(206,266),(221,241),(250,223),(302,214),(358,218),(389,241),(402,290),(403,338),(394,367),(374,394),(420,420),(420,470),(190,470),(190,420),(234,394),(209,364),(204,318)],outer=[(196,255),(216,226),(250,206),(302,199),(362,204),(402,230),(416,290),(416,345),(404,376),(390,398),(430,410),(430,470),(180,470),(180,410),(218,398),(196,366),(191,318)],key=(95,135),si=4))
cut('B3',40,'S08',rate=.64,still=DOOR,faces=[dict(talk=[('04',.10)],seed=5,c=.6,noblink=[(0,99)])],fx=[('dust',dict(n=60,seed=4))],cam=lambda t,u:dict(z=1.0+.05*ease(u),cy=700),grade=SUN)
cut('B3b',41,'S08',start=8,rate=.42,still=DOOR,faces=[dict(talk=[('04',.10-40/30)],seed=6,c=.6)],fx=[('dust',dict(n=60,seed=14))],cam=lambda t,u:dict(z=1.78+.10*ease(u),cx=580,cy=560,dx=-20,dy=270),grade=SUN)
cut('B4',64,'S09',rate=.76,faces=[dict(talk=[('05',.42)],seed=9)],fx=[('dust',dict(n=90,seed=5))],cam=lambda t,u:dict(z=1.04+.02*np.sin(t*3),rot=.9*np.sin(t*5.2)*(1-.4*u),cy=1000),shake=[(1.05,9)],grade=SUN)
cut('B5',64,'S10',rate=.60,still=dict(poly=[[(0,0),(576,0),(576,257),(0,257)]],soft=10),locks=[dict(name='phone',quad=[[166,272],[440,272],[440,830],[166,830]],inner=[[177,283],[428,283],[428,819],[177,819]],r=46,notch=(280,40),draw=app_draw(.20))],cam=lambda t,u:dict(z=1.0+.07*ease(u),cy=1050),shake=[(.56,9)],grade=SUN,tout=('whip',1))
vo('02','B1',.18,'phone',g=1.8);cap('c02','B1',.62,2.2,'ลิฟต์เสียนะ<br>เดินขึ้นมาเอง <b>ชั้นแปด!</b>','cust')
vo('03','B2',.36);cap('c03','B2',.36,1.2,'<b>ได้</b>ครับ','nt')
vo('04','B3',.10);cap('c04','B3',.10,2.55,'ขากลับ<br>ฝากทิ้ง<b>ขยะ</b>ด้วยสิจ๊ะ','auntie')
vo('05','B4',.42);cap('c05','B4',.42,1.55,'ได้... <b>ครับ...</b>','nt')
SIGNS=[dict(name='laundry',tex='ku',quad=[[52,42],[152,193],[149,291],[47,167]],tk=dict(grid=True,free=True,U=3,sr=4,step=11)),dict(name='noodle',tex='ku',quad=[[449,247],[550,72],[553,192],[450,337]],tk=dict(grid=True,free=True,U=3,sr=4,step=11)),dict(name='ya',tex='ku',until=30,quad=[[393,313],[430,313],[430,404],[392,404]],tk=dict(grid=True,free=True,U=3,sr=4,step=9))]
cut('B6',96,'S11',rate=.80,lock=0,match=.4,locks=SIGNS,faces=[dict(seed=3,lit=.42)],fx=[('rain',dict(k=.55,near=.7))],cam=lambda t,u:dict(z=1.02+.05*u,dx=6*np.sin(t*9),dy=5*np.sin(t*13+1),rot=.35*np.sin(t*4)),tin=('whip',1),bloom=(.30,170),grade=dict(gam=.90,vig=.10))
vo('06','B5',1.72,'inner');cap('c06a','B5',1.72,1.18,'<b>สี่พันกว่า</b>เที่ยว',kind='inner');cap('c06b','B6',.95,1.25,'ผม<b>ไม่เคย</b>ส่งพลาด',kind='inner')
# ================================================================ B7 the word he never says
SIGNB=[dict(name='laundry',tex='ku',quad=[[51,41],[147,195],[145,292],[47,166]],tk=dict(grid=True,free=True,U=3,sr=4,step=11)),dict(name='noodle',tex='ku',quad=[[444,253],[546,76],[550,194],[446,340]],tk=dict(grid=True,free=True,U=3,sr=4,step=11)),dict(name='ya',tex='ku',quad=[[388,318],[425,317],[426,410],[389,411]],tk=dict(grid=True,free=True,U=3,sr=4,step=9))]
cut('B7',90,'S11b',rate=.52,locks=SIGNB,fx=[('rain',dict(k=.45,near=.6))],cam=lambda t,u:dict(z=1.12-.09*ease(u),cy=900),bloom=(.30,170),tout=('black',.18))
cap('c06c','B6',2.72,1.30,'แล้วก็<b>ไม่เคย</b>พูดว่า',kind='inner');cap('c06d','B7',1.52,1.25,'<b>“ไม่”</b>',kind='shout')
# ================================================================ sound of A and B
fx('rain_heavy','A1',0,-13,fi=.01,fo=.02,dur=T('A4',.17)-T('A1'));fx('rain_roof','A1',0,-19,fi=.01,fo=.02,ss=2,dur=T('A4',.17)-T('A1'),hi=5000)
fx('thunder3','A1',.98,-9,room='roof');fx('gleam','A2',.55-1.35,-19);fx('elec2','A2',.55,-26,hi=6000,dur=.9)
fx('slam','A3',.08,-9,lo=300,room='roof');fx('thunder1','A3',.10,-3,ss=.55,fo=1.2,dur=5.);fx('boom','A3',.08,-9);fx('wind1','A3',0,-18,ss=11,dur=1.4)
fx('wh3','A4',.17-.69,-7);fx('boom','A4',.08,1.5);fx('slam','A4',.16,-7,room='soul');fx('chup','A4',.75-.35,-21,dur=2.,fo=.8)
fx('birds1','B1',0,-25,pan=.4,fo=.5);fx('market','B1',0,-29,hi=1800,fi=.2,fo=.4,dur=T('B6')-T('B1'));fx('wh1','B1',.10,-14,pan=-.4);fx('stairs1','B1',.15,-22,room='stair',dur=2.7,fo=.3)
fx('box1','B2',-.55,-19,room='stair',dur=1.4);fx('cloth','B2',.75,-20,ss=4.6,dur=.7,lo=200)
fx('door1','B3',-.70,-13,room='stair',dur=1.8,fo=.4);fx('bag','B3',.45,-12,ss=4.4,dur=1.1,fo=.2)
fx('bag','B4',.0,-17,ss=8,dur=1.6,fo=.3);fx('box2','B4',.05,-9,room='stair',dur=2.0,fo=.3);fx('stairs2','B4',.1,-17,ss=.85,dur=1.9,room='stair',fo=.3);fx('crash','B4',1.05-.37,-13,room='stair')
fx('wh4','B5',0,-14);fx('chdown','B5',.55-.60,-9,dur=2.2,fo=.6);fx('paper','B5',.88,-16)
fx('wh3','B6',-.62,-9);fx('scooter1','B6',-.1,-11,dur=3.6,fi=.12,fo=.5,pan=-.1);fx('splash1','B6',.05,-12,pan=.3);fx('splash2','B6',.95,-15,pan=-.4);fx('rain_win','B6',0,-19,fi=.05,fo=.4,dur=6.2);fx('wh2','B6',1.6,-17,pan=.6)
mus('open_a','A1',1.05,'B1',.05,-6,fo=.35);mus('stairs_a','B1',0,'B7',2.95,-8,at=.012+3*.53575,fi=.03,fo=.5)
fx('scooter2','B7',-.15,-15,dur=3.,fi=.2,fo=.9,pan=.15);fx('thunder2','B7',1.35,-17,fo=.6,dur=1.7,lo=40,hi=900)
from quads import QUAD,NUMS
_src=compile(open(E+'e1/edl_ch.py').read(),'edl_ch.py','exec');_n=(_t[0],len(ORDER),len(V),len(CAP),len(SFX),len(MUS));_T=T;T=lambda c,o=0.:(D[c]['t0'] if c in D else 0.)+o
exec(_src);T=_T;_t[0]=_n[0];del ORDER[_n[1]:],V[_n[2]:],CAP[_n[3]:],SFX[_n[4]:],MUS[_n[5]:]     # first pass only learns where every cut lies
exec(_src)
END=_t[0]/FPS
def build():
    import capt;capt.make(CAP);print('cuts',len(ORDER),'length',round(END,2),'s','longest',max(D[c]['n'] for c in ORDER)/30,'mean',round(END/len(ORDER),2))
    for c in ORDER:print(c,D[c]['clip'],round(D[c]['t0'],2),D[c]['n'])
if __name__=='__main__':build()
