import re
def ren(s):return s.replace('EP.7','EP.8').replace('edl07','edl08').replace('cap7.ass','cap8.ass').replace('post7.py','post8.py').replace('ep07','ep08').replace('ui7','ui8').replace('/dev/shm/fr7/','/dev/shm/fr8/').replace('tune7.py','tune8.py').replace('ep7seg','ep8seg').replace('frlow7','frlow8')
# ---------------------------------------------------------------- captions
s=ren(open('../ep07/cap7.py').read());a=s.index('C={119:');b=s.index("i=src.index('def segs(')")
new='''C={141:['ประตูจะเปิด',f'{O}อีกรอบเดียว{W_}ค่ะ'],142:[f'มี{O}ที่ฝากของ{W_}ด้วย!'],143:['รบกวนหน่อยนะครับ'],144:[f'ข้างใน{O}กว้างจัง{W_}เลยครับ'],145:['ข้าคือ...',f'{RD}จอมมารแห่งก้นเหว!'],146:['จงส่ง...',f'{O}ขนมมา'],147:[f'{O}ฟันหลุด{W_}ครับ'],148:[f'เจ้า{RD}ไม่กลัวข้า{W_}เลยรึ!'],149:[f'เมื่อกี้เจอ\\\\N{RD}หมาป่าเท่าบ้าน',f'คุณ{O}น่ารักกว่าเยอะ{W_}ครับ'],150:[f'{O}ครึ่งคน{W_}ครับ'],
151:[f'ข้า{RD}ไม่ได้หิว{W_}นะ!'],152:[f'นี่ {O}นายพลก้อน',f'นั่นก็ {O}นายพลก้อน'],153:[f'คุณเป็น{O}พัสดุ{W_}นี่นา'],154:['ก็คนรับ...',f'{V}ยังไม่มา{W_}นี่'],155:[f'รอมา{O}นานแค่ไหน{W_}ครับ'],156:[f'{V}สามร้อยปีเอง'],157:['เขาบอกว่า...',f'{V}เดี๋ยวมา'],158:['พัสดุนี้',f'{RD}หมดอายุวันนี้{W_}ค่ะ'],159:['ปล่อยข้าเถอะ',f'ข้า{RD}หมดอายุ{W_}แล้ว'],160:[f'ผม{O}ไม่ปล่อย{W_}ครับ!'],
161:[f'{O}หยุดครับ!'],162:['งานนี้',f'{O}ผมรับเอง{W_}ครับ!'],163:[f'กรุณา{O}ใส่ชื่อพัสดุ{W_}ค่ะ'],164:[f'{O}โมจิ!'],165:['ชื่อขนม!',f'เรียก... {O}อีกทีซิ'],166:[f'ผมส่งของมา{O}สี่พันเที่ยว',f'ไม่เคยพลาดเลย{O}สักชิ้น'],167:['เดี๋ยวผมส่งคุณ',f'{O}ให้ถึงมือเอง'],168:['พูดแล้ว',f'{O}ห้ามคืนคำ{W_}นะ'],169:['ขอบคุณนะคะ',f'{O}ขอบคุณจริง ๆ{W_}ค่ะ'],170:[f'ระบบ{O}ร้องไห้ได้ด้วย{W_}เหรอครับ'],
171:[f'{O}แค่นี้เอง'],172:[f'{V}เก็บไว้ทำไม'],173:['คนพวกนี้',f'{V}ไม่มีใครจำได้แล้ว{W_}นะ'],174:[f'แม้แต่{RD}แม่ของเขา'],175:[f'{RD}ไม่พบสิ่งกีดขวาง']}
TH=dict(stuck=[(.10,1.20,'{RD}ผมหนักเกินไป','ประตูเลยไม่ยอมเปิด')],place=[(.10,1.22,'{O}ต้องหาที่ฝากของก่อน','')],chomp=[(.42,1.16,'{RD}มันไม่ใช่กล่อง!',''),(1.30,2.50,'{V}มันเป็นปากครับ','')],inside=[(.08,1.12,'{V}ท้องของมัน กว้างเท่าท้องฟ้า','')],spit=[(1.40,2.34,'{V}ผมคงไม่อร่อยครับ','')],growl=[(.40,1.16,'เสียงท้องใครครับ?',''),(1.36,2.34,'{V}ดังไปทั้งซอกเลย','')],bread=[(.10,1.56,'ขนมปังของมิล่า','{O}เหลือครึ่งก้อนสุดท้าย')],
eat=[(1.90,3.12,'{V}ไม่ได้หิวจริง ๆ ด้วยครับ','')],bow=[(.10,1.22,'ผมเลยทักทาย{O}ตามมารยาท',''),(1.84,2.54,'{O}เขาโค้งตอบ!','')],label=[(.08,1.12,'ใต้ฝุ่นมี{O}ตัวหนังสือ','')],shadow=[(.10,1.72,'{V}มีคนวางเขาไว้ตรงนี้','แล้วเดินจากไป')],truck=[(.12,1.60,'{RD}รถเก็บของหมดอายุ',''),(1.80,2.94,'{RD}มันจะบดเขาทิ้ง!','')],suck=[(.10,1.22,'{RD}มันดูดไปทั้งอาณาจักร',''),(1.40,2.54,'{RD}นายพลก้อน!','')],
catch=[(1.68,2.94,'{O}ผมรู้ว่าโดนปล่อยมือ','มันเป็นยังไง')],job=[(.06,1.30,'ของที่{O}กำลังนำส่ง{W}','เครื่อง{RD}ห้ามแตะ')],stamp=[(1.40,2.54,'{O}หยุดพอดีเป๊ะ!','')],back=[(.12,1.52,'{V}มันขอโทษเป็นด้วย',''),(1.72,2.74,'{O}ได้นายพลคืนครบ','')],gulp=[(.10,1.16,'ท้องเขา{O}ไม่มีก้น',''),(1.30,2.40,'{O}ฝากไว้ในนี้ได้เลย!','')],light=[(.34,1.46,'{O}ตัวเบาแล้ว!',''),(1.62,2.74,'{O}ประตูเปิดพอดี','')],tags=[(.10,1.32,'{V}เขาเจอป้ายชื่อในเป้ผม','')])
'''
open('cap8.py','w').write(s[:a]+new+s[b:]);open('capclash.py','w').write(ren(open('../ep07/capclash.py').read()))
# ---------------------------------------------------------------- post
p=ren(open('../ep07/post7.py').read())
def sub(a_,b_,t):
    global p
    i=p.index(a_);j=p.index(b_,i);p=p[:i]+t+p[j:]
S='stuck place open chomp inside spit king voice tooth fear cute growl bread eat army bow label wait years shadow alarm truck suck catch let hold block job name stamp back candy vow hide cry gulp light tags hook'.split()
sub("HALL=[]","GLOOM=NIGHT","HALL=[];NIGHT='%s'.split()\n"%' '.join(S))
sub('SIGN=dict(','for s_ in SIGN.get','''SIGN=dict(stuck=[('title',-9,1.16,540,250,'z')],place=[('L','c1',.22,1.24)],chomp=[('w1',.36,.98,720,520,'x')],spit=[('w2',.42,1.06,360,560,'x'),('w3',1.28,1.90,760,1330,'x')],king=[('L','d1',1.55,9)],tooth=[('w4',.62,1.24,760,560,'x')],growl=[('w5',.34,1.16,500,560,'x')],eat=[('w1',1.73,2.35,760,560,'x')],bow=[('w3',1.87,2.45,300,1240,'x')],truck=[('w6',.30,1.55,540,1250,'x')],suck=[('w7',.30,1.20,420,1420,'x')],catch=[('w8',.95,1.58,300,560,'x')],
 hold=[('w9',1.79,2.45,760,520,'x')],job=[('wa',.98,1.34,330,1330,'x')],stamp=[('wb',.40,1.12,540,470,'x'),('wc',1.22,1.85,300,760,'x')],back=[('wd',.20,1.30,540,1060,'x')],gulp=[('we',1.50,2.38,700,480,'x')],light=[('m1',1.70,9,540,1525,'p')],hook=[('next',4.90,9,540,300,'z')])
''')
p=re.sub(r"HITS=dict\(.*?\n","HITS=dict(chomp=[(.36,18)],spit=[(.42,10),(1.28,16)],king=[(.95,10)],growl=[(.34,8),(1.25,8)],eat=[(1.73,10)],bow=[(1.87,10)],truck=[(.8,8),(1.7,12)],suck=[(.3,6)],catch=[(.95,14)],hold=[(1.79,24)],block=[(1.5,6)],job=[(.98,10)],name=[(2.38,12)],stamp=[(.40,22),(1.45,26)],back=[(1.86,8),(2.06,8),(2.32,10)],gulp=[(1.64,4),(1.84,4),(2.04,4),(2.24,4),(2.44,8)],light=[(.92,8)])\n",p,1)
p=re.sub(r"FL=dict\(.*?\)\.get","FL=dict(hold=[(1.79,.10)],job=[(.98,.06)],stamp=[(.40,.12)]).get",p,1)
p=re.sub(r"RW=dict\(.*?\]\);","RW=dict(hold=[(1.79,1300)],stamp=[(.40,1000)]);",p,1)
sub('# ---- the way out: two doors','def frame(k):','''# ---- the gate opens once more: light runs along the line until it is full
KT=[ST['stuck']+1.3,ST['light']+1.5];KV=[.10,1.0]
SHOW='place spit tooth cute growl bread army bow label hold candy vow cry gulp'.split();HX={k:(540,172) for k in SHOW}
HB={q:rd_(q).astype('f4')/255 for q in('hb','hg')} if HX.get(sid) else None
def hud(im,g):
    f=min(1,max(0,(g-ST['place']-.10)/.25))
    if f<=0:return
    q=float(np.interp(g,KT,KV));cx,cy=HX[sid];hot=q>=.72;blit(im,HB['hb'],cx,cy,1,f);pu=.5+.5*np.sin(g*(7 if hot else 3));x0,x1=cx-284,int(cx-284+494*q);y0,y1=cy+10,cy+44
    im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-f)+np.array((.36,.78,1.0) if not hot else (.45,.88,1.0),'f4')*(.84+.16*pu)*f;im[y0:y0+9,x0:x1]=np.clip(im[y0:y0+9,x0:x1]+.18*f,0,1)
    if hot:blit(im,HB['hg'],cx,cy,1,f*(.35+.6*pu))
''')
p=p.replace("if sid=='shut' and t>dur-.30:","if sid=='hook' and t>dur-.30:")
open('post8.py','w').write(p)
open('lay.py','w').write(ren(open('../ep07/lay.py').read()))
g=[S[i:i+7] for i in range(0,len(S),7)]
open('laybg.sh','w').write('cd /tmp/claude-0/s/924393148190/scratchpad/ep08; F=${1:-/dev/shm/frlow8/}\n'+''.join(f"nice python3 lay.py q/l{'abcdef'[i]}.jpg $F {' '.join(x)}\n" for i,x in enumerate(g))+'echo done\n')
# ---------------------------------------------------------------- signs
h=open('../ep04/ui4.html').read();css=h[:h.index('</style>')+8]
chip=lambda i,a,b:f'<div class=b id={i} style="padding:20px"><div class=w>{a} <i>{b}</i></div></div>'
pan=lambda i,t,*r:f'<div class=b id={i}><div class=p><h3>{t}</h3>'+''.join(f'<div class=r><span>{a}</span><span style="color:{c}">{b_}</span></div>' for a,b_,c in r)+'</div></div>'
word=lambda i,w,c,z=200:f'<div class=b id={i} style="padding:80px"><span class=x style="color:{c};font-size:{z}px">{w}</span></div>'
RD,YE,GR='#ff6b6b','#ffd27a','#8ff0b0'
I=[('title','<div class=b id=title><div class=n style="font-size:92px;color:#cfa8ff">เลเวล −0<span style="color:#fff;font-size:62px"> · EP.8</span><b style="font-size:92px;color:#ffb060;white-space:nowrap">กล่องที่ไม่มีใครมารับ</b></div></div>'),
('c1',chip('c1','ก้นเหว','ซอกข้างประตู')),('d1',chip('d1','จอมมารแห่งก้นเหว','เขาบอกเอง')),
('m1',pan('m1','ประตูทางออก',('น้ำหนัก','ผ่าน',GR),('โมจิ','กำลังนำส่ง',YE))),
('w1',word('w1','งั่ม!','#ffb0d0')),('w2',word('w2','ถุย!','#cfe0ff')),('w3',word('w3','ตุ้บ!','#ffd27a',170)),('w4',word('w4','ป๊อก','#fff2d0',160)),('w5',word('w5','โครกกก','#ffb44d',180)),('w6',word('w6','ครืนนน','#ff8a6b',190)),('w7',word('w7','ฟู่ววว','#cfe0ff',180)),('w8',word('w8','หมับ!','#ffd27a',220)),('w9',word('w9','ตึง!','#ffb44d',230)),('wa',word('wa','ติ๊ง','#ffe08a',160)),('wb',word('wb','ปั๊ม!','#ff6b6b',250)),('wc',word('wc','เอี๊ยด!','#cfe0ff',180)),('wd',word('wd','ปี๊บ ปี๊บ','#ffd27a',150)),('we',word('we','งั่ม งั่ม','#ffb0d0',160)),
('next','<div class=b id=next><div class=n>ติดตามต่อ EP.9<b style="font-size:104px;color:#ffb060;white-space:nowrap">แม้แต่แม่ก็ลืม</b></div></div>'),
('hb','<div class=b id=hb style="padding:0"><div style="position:relative;width:640px;height:138px"><svg width=640 height=138><rect x=5 y=5 width=630 height=128 rx=24 fill="#17304a" fill-opacity=".90" stroke="#58c4ff" stroke-width=4 /><rect x=30 y=75 width=506 height=42 rx=8 fill="#0c1a2c"/><path d="M556 120 V84 Q556 58 582 58 Q608 58 608 84 V120 Z" fill="#8a84d0"/><path d="M564 120 V86 Q564 66 582 66 Q600 66 600 86 V120 Z" fill="#ffd89a"/><path d="M564 120 V86 Q564 74 573 69 V120 Z" fill="#a8783c"/></svg><div style="position:absolute;left:0;top:8px;width:640px;text-align:center;color:#fff;font-size:40px;font-weight:700;-webkit-text-stroke:6px #0b0b13;paint-order:stroke fill">ประตูเปิดอีก <b style="color:#ffd27a">รอบเดียว</b></div></div></div>'),
('hg','<div class=b id=hg style="padding:0"><svg width=640 height=138><rect x=5 y=5 width=630 height=128 rx=24 fill="none" stroke="#ffd27a" stroke-width=8 /></svg></div>')]
open('ui8.html','w').write(css+'<div style="height:70px"></div>'.join(x for _,x in I))
js=open('../ep04/ui4.js').read().replace('ui4','ui8');js=re.sub(r"of \[.*?\]\)await","of %s)await"%[k for k,_ in I],js,1).replace('height:8200','height:9000');open('ui8.js','w').write(js)
