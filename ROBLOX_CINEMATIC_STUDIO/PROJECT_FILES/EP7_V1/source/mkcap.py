import re
def ren(s):return s.replace('EP.6','EP.7').replace('edl06','edl07').replace('cap6.ass','cap7.ass').replace('post6.py','post7.py').replace('ep06','ep07').replace('ui6','ui7').replace('/dev/shm/fr6/','/dev/shm/fr7/').replace('tune6.py','tune7.py').replace('ep6seg','ep7seg').replace('frlow6','frlow7')
# ---------------------------------------------------------------- captions
s=ren(open('../ep06/cap6.py').read());a=s.index('C={97:');b=s.index("i=src.index('def segs(')")
new='''C={119:['มี...',f'{O}มีของมาส่ง{W_}ครับ'],120:[f'{O}ทางออก!'],121:['ผู้รับให้คะแนน',f'{RD}ดาวเดียว{W_}ค่ะ'],122:['เมื่อกี้...',f'{O}ผมทำเหรอ'],123:['ก่อนใช้งาน',f'กรุณาอ่านข้อตกลง\\\\N{RD}เก้าร้อยหน้า{W_}ค่ะ'],124:[f'มี{O}ฉบับย่อ{W_}ไหมครับ!'],125:[f'{O}ต้องรับก่อน',f'ถึงจะ{O}คืนได้{W_}ค่ะ'],126:['ขออภัยค่ะ',f'เรา{O}ไม่ทำร้ายใครก่อน'],127:['อ๋อ!',f'{O}ต้องรับก่อน'],128:[f'{O}เข้าแถว{W_}ครับ!','รับบัตรคิวด้วย'],129:[f'{O}คิวต่อไป{W_}ครับ!'],130:['ของค้างส่ง',f'{RD}ยังมีอีกเยอะเลย{W_}ค่ะ'],131:['อันนี้...',f'{V}ไว้ก่อน{W_}นะครับ'],132:[f'{RD}ไม่ต้องดัน{W_}ครับ!'],133:[f'เขา{RD}โดนล่าม{W_}ไว้'],134:[f'{RD}หนักเกินไป{W_}ค่ะ',f'หลบเถอะ{O}ลูก...',f'ลูกค้า!'],135:['ผมแบกของหนัก\\\\Nมาทั้งชีวิต',f'แค่นี้... {O}ได้ครับ'],136:[f'{O}มีของมาส่ง{W_}ครับ'],137:[f'{O}เซ็นรับ...','ด้วยครับ'],138:['เก่งขึ้นตั้งเยอะ',f'{V}เลขเท่าเดิมเลย'],139:['ระบบไม่รู้',f'{V}จะเขียนยังไงค่ะ'],140:[f'{RD}น้ำหนักเกิน{W_}ค่ะ']}
TH=dict(fly=[(.12,1.36,'{RD}แรงของมัน','{O}วิ่งกลับไปหามันเอง')],gate=[(.15,1.62,'กำแพงของหาย {O}ทะลุเป็นทาง','')],star=[(.10,1.12,'{V}มันเจ็บ เลยหนีไป','')],short=[(.06,.96,'{RD}ฝูงเงามาแล้ว!','')],punch=[(.10,1.45,'งั้นลองต่อยดู',''),(1.68,2.94,'{V}นุ่มเหมือนหมอน','')],slap=[(.10,1.06,'พอผม{RD}โดนตบ','')],num=[(.10,1.16,'ยิ่งรับมา {O}เลขยิ่งขึ้น',''),(1.50,2.54,'{O}ไม่เคยสูงขนาดนี้เลย','')],pile=[(.10,1.38,'{RD}แซงคิวกันหมดเลย!',''),(1.58,2.54,'{V}ผมอยู่ข้างล่างครับ','')],boom=[(.10,.94,'{O}รับครบทุกตัวแล้ว',''),(1.45,2.74,'{O}ขอส่งคืนครับ!','')],old=[(.06,.90,'กล่องพวกนี้...','')],small=[(.10,1.06,'{V}กล่องที่เล็กที่สุด','')],quake=[(.12,1.24,'{RD}พื้นสั่น!',''),(1.45,2.54,'พวกนี้ {O}หลบหลังผมเฉยเลย','')],giant=[(.12,1.60,'ภูเขา{RD}ลุกขึ้นมา',''),(2.00,3.14,'{RD}มันมีตา!','')],hide=[(.08,1.26,'ตีผมมาทั้งวัน','{O}ตอนนี้ให้ผมออกหน้า')],wrist=[(.10,1.20,'ข้อมือเขา{RD}มีโซ่','')],
fist=[(.12,1.36,'{RD}เขาถูกสั่งให้เฝ้าประตู',''),(1.50,2.54,'{RD}หมัดใหญ่เท่าบ้าน','')],stand=[(.25,1.52,'{O}ผมยังยืนอยู่',''),(1.72,3.14,'{RD}แต่เข่าสั่นมากครับ','')],crack=[(.10,.92,'{RD}ระบบเขียนไม่ทัน','')],open=[(.10,1.16,'{O}รับแล้ว ก็ต้องส่งคืน','')],ret=[(1.95,2.94,'{O}โซ่ขาดหมดแล้ว','')],free=[(.15,1.50,'เขาไม่ได้ร้าย',''),(1.70,3.14,'{O}แค่ไม่เคยมีใครปลดโซ่ให้','')],tap=[(1.62,2.74,'{O}ห้าดาวแรกในชีวิต','')],lift=[(.12,1.50,'{O}เขายกผมไปส่งถึงประตู',''),(1.72,2.94,'ช่องแสง{RD}เหลือนิดเดียว','')],step=[(.12,2.05,'{O}อีกก้าวเดียว...','')],drop=[(1.88,3.34,'{RD}ของจากสี่คนนั้น','ผมยังแบกไว้อยู่')],black=[(.10,1.00,'{RD}ยังมีอีกกล่อง',''),(1.72,3.14,'{RD}ใครส่งมา?','')],shut=[(1.70,3.04,'ทางออกอยู่ตรงหน้า','{RD}แต่ผมหนักเกินไป')])
'''
open('cap7.py','w').write(s[:a]+new+s[b:]);open('capclash.py','w').write(ren(open('../ep06/capclash.py').read()))
# ---------------------------------------------------------------- post
p=ren(open('../ep06/post6.py').read())
def sub(a_,b_,t):
    global p
    i=p.index(a_);j=p.index(b_,i);p=p[:i]+t+p[j:]
S='back fly gate star me terms short law punch sorry slap queue next num pile boom old small quake giant hide wrist fist warn arms hit stand crack open ret free sign tap lift less step drop black shut'.split()
sub("HALL='","GLOOM=NIGHT","HALL=[];NIGHT='%s'.split()\n"%' '.join(S))
sub('SIGN=dict(','for s_ in SIGN.get','''SIGN=dict(back=[('title',-9,1.38,540,300,'z'),('m1',1.90,9,540,1560,'p')],fly=[('w1',.14,.58,300,620,'x'),('w1',.66,1.10,790,820,'x'),('w1',1.18,1.40,540,560,'x')],gate=[('L','c1',.35,1.68)],punch=[('w2',.58,1.30,760,820,'x')],slap=[('w3',.50,1.05,660,760,'x')],next=[('w3',.18,.64,760,1180,'x'),('w4',.74,1.18,800,620,'x'),('w5',1.28,1.60,760,1180,'x')],
 boom=[('w6',1.00,1.90,540,1180,'x')],old=[('L','d1',.30,1.58)],quake=[('w7',.15,1.22,540,1230,'x')],giant=[('L','d2',2.05,9)],hit=[('w8',.74,1.70,540,620,'x')],crack=[('w9',.95,1.66,540,1130,'x'),('m2',1.70,9,540,1560,'p')],ret=[('wa',1.92,2.70,540,1180,'x')],tap=[('wb',.92,1.46,760,760,'x')],
 drop=[('wc',.34,.72,250,880,'x'),('wc',.74,1.12,840,760,'x'),('wc',1.14,1.52,250,640,'x')],black=[('w8',1.05,1.58,540,1180,'x'),('m3',1.90,9,540,1560,'p')],shut=[('next',3.30,9,540,300,'z')])
''')
p=re.sub(r"HITS=dict\(.*?\n","HITS=dict(back=[(1.72,18),(2.62,14)],fly=[(.14,12),(.40,14),(.66,14),(.92,14),(1.18,18)],punch=[(.58,3)],slap=[(.50,12),(.96,8)],queue=[(.30,14)],next=[(.18,8),(.74,8),(1.28,8)],num=[(.30,5),(.72,6),(1.14,7),(1.56,9)],pile=[(1.45,12)],boom=[(1.0,26)],quake=[(.15,14),(.75,12),(1.40,14),(2.0,12)],giant=[(.9,8)],fist=[(1.7,5)],hit=[(.72,34)],stand=[(1.95,8),(2.35,9),(2.75,12)],crack=[(.95,16)],ret=[(.42,26),(1.92,20)],free=[(.34,14)],tap=[(.92,10)],drop=[(.34,10),(.74,12),(1.14,14),(1.54,16)],black=[(1.05,20)],shut=[(1.18,18)])\n",p,1)
p=re.sub(r"FL=dict\(.*?\)\.get","FL=dict(back=[(1.72,.10)],boom=[(1.0,.14)],hit=[(.72,.18)],crack=[(.95,.10)],ret=[(.42,.16),(1.92,.10)]).get",p,1)
sub('# ---- the parcel that is on its way','def frame(k):','''# ---- the way out: two doors that come closer and closer together
CD=[('gate',1.0),('star',.85),('me',.84),('terms',.80),('short',.76),('law',.72),('punch',.68),('sorry',.65),('slap',.62),('queue',.58),('next',.55),('num',.52),('pile',.48),('boom',.45),('old',.42),('small',.40),('quake',.36),('giant',.34),('hide',.32),('wrist',.31),('fist',.305),('warn',.30),('arms',.298),('hit',.295),('ret',.29),('free',.285),('sign',.28),('tap',.27),('lift',.26),('step',.235),('drop',.21),('shut',.20)];KT=[ST[a] for a,_ in CD];KV=[b for _,b in CD]
SHOW='gate star short punch slap queue next num pile quake fist lift step'.split();HX={k:(540,172) for k in SHOW}
HB={q:rd_(q).astype('f4')/255 for q in('hb','hg','hd','hp')} if HX.get(sid) else None
def hud(im,g):
    f=min(1,(g-ST['gate']-1.95)/.25)
    if f<=0:return
    q=float(np.interp(g,KT,KV));cx,cy=HX[sid];hot=q<=.37;blit(im,HB['hb'],cx,cy,1,f);hw=8+196*q;pu=.5+.5*np.sin(g*(8 if hot else 4));y0,y1=cy+6,cy+48
    x0,x1=int(cx-hw),int(cx+hw);im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-f)+np.array((.42,.80,1.0) if not hot else (.35,.55,1.0),'f4')*(.86+.14*pu)*f
    for s_ in(-1,1):blit(im,HB['hd'][:,::s_],cx+s_*(hw+43),cy+27,1,f)
    if hot:blit(im,HB['hg'],cx,cy,1,f*(.35+.6*pu))
''')
p=p.replace("if sid=='press' and t>dur-.30:","if sid=='shut' and t>dur-.30:")
sub("    if sid=='press' and 2.44<=t<3.2:","    for t0,a_ in FL:","""    for w0,wy in RW.get(sid,[]):
        if w0<=t<w0+.7:q_=np.hypot(xx-540,(yy-wy)*.9);r_=(t-w0)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-w0)/.7)*.34)[...,None]*np.array((.35,.65,1),'f4')
""")
p=p.replace("PUSH={};WT={}","RW=dict(boom=[(1.0,1000)],hit=[(.72,1150)],ret=[(.42,900)]);PUSH={};WT={}",1)
open('post7.py','w').write(p)
open('lay.py','w').write(ren(open('../ep06/lay.py').read()))
g=[S[i:i+7] for i in range(0,len(S),7)]
open('laybg.sh','w').write('cd /tmp/claude-0/s/924393148190/scratchpad/ep07; F=${1:-/dev/shm/frlow7/}\n'+''.join(f"nice python3 lay.py q/l{'abcdef'[i]}.jpg $F {' '.join(x)}\n" for i,x in enumerate(g))+'echo done\n')
# ---------------------------------------------------------------- signs
h=open('../ep04/ui4.html').read();css=h[:h.index('</style>')+8]
chip=lambda i,a,b:f'<div class=b id={i} style="padding:20px"><div class=w>{a} <i>{b}</i></div></div>'
pan=lambda i,t,*r:f'<div class=b id={i}><div class=p><h3>{t}</h3>'+''.join(f'<div class=r><span>{a}</span><span style="color:{c}">{b_}</span></div>' for a,b_,c in r)+'</div></div>'
word=lambda i,w,c,z=200:f'<div class=b id={i} style="padding:80px"><span class=x style="color:{c};font-size:{z}px">{w}</span></div>'
RD,YE='#ff6b6b','#ffd27a'
I=[('title','<div class=b id=title><div class=n style="font-size:92px;color:#cfa8ff">เลเวล −0<span style="color:#fff;font-size:62px"> · EP.7</span><b style="font-size:128px;color:#ffb060;white-space:nowrap">ส่งคืนผู้ส่ง</b></div></div>'),
('c1',chip('c1','ก้นเหว','ซอยของหาย')),('d1',chip('d1','ของค้างส่ง','จากชีวิตก่อน')),('d2',chip('d2','ยักษ์เฝ้าประตู','เลเวล 888')),
('m1',pan('m1','ส่งคืนผู้ส่ง',('ผู้รับ','หมาป่าเงา','#fff'),('สถานะ','กำลังนำส่ง',YE))),('m2',pan('m2','ข้อความจากระบบ',('รับไว้แล้ว','เกิน 999',YE),('เลเวล','เขียนไม่ได้',RD))),('m3',pan('m3','พัสดุชิ้นที่ห้า',('ผู้ส่ง','ไม่ทราบชื่อ',RD),('น้ำหนัก','วัดไม่ได้',RD))),
('w1',word('w1','ตึง!','#cfe0ff')),('w2',word('w2','ปุ๊','#ffb0d0',150)),('w3',word('w3','เพียะ!','#ffd27a',170)),('w4',word('w4','โป๊ก!','#ffb44d',170)),('w5',word('w5','งั่ม!','#ffb0d0',170)),('w6',word('w6','ตู้ม!','#ffb44d',260)),('w7',word('w7','ครืนนน','#cfa8ff',170)),('w8',word('w8','ตูม!','#ff6b6b',260)),('w9',word('w9','เพล้ง!','#ffe08a')),('wa',word('wa','เคร้ง!','#cfe0ff',220)),('wb',word('wb','ติ๊ง','#ffe08a',150)),('wc',word('wc','ตุ้บ!','#ffd27a',150)),
('next','<div class=b id=next><div class=n>ติดตามต่อ EP.8<b style="font-size:84px;color:#ffb060;white-space:nowrap">กล่องที่ไม่มีใครมารับ</b></div></div>'),
('hb','<div class=b id=hb style="padding:0"><div style="position:relative;width:640px;height:138px"><svg width=640 height=138><rect x=5 y=5 width=630 height=128 rx=24 fill="#17304a" fill-opacity=".90" stroke="#58c4ff" stroke-width=4 /><rect x=34 y=74 width=572 height=44 rx=8 fill="#0c1a2c"/></svg><div style="position:absolute;left:0;top:8px;width:640px;text-align:center;color:#fff;font-size:40px;font-weight:700;-webkit-text-stroke:6px #0b0b13;paint-order:stroke fill">ประตูทางออก <b style="color:#ffd27a">กำลังปิด</b></div></div></div>'),
('hg','<div class=b id=hg style="padding:0"><svg width=640 height=138><rect x=5 y=5 width=630 height=128 rx=24 fill="none" stroke="#ff5a5a" stroke-width=8 /></svg></div>'),
('hp','<div class=b id=hp style="padding:0"><svg width=8 height=8></svg></div>'),
('hd','<div class=b id=hd style="padding:0"><svg width=86 height=48><rect x=2 y=2 width=82 height=44 rx=6 fill="#a8783c" stroke="#3a2410" stroke-width=4 /><path d="M4 16 H82 M4 31 H82" stroke="#7a5426" stroke-width=3 /><rect x=3 y=3 width=10 height=42 rx=3 fill="#8a84d0"/></svg></div>')]
open('ui7.html','w').write(css+'<div style="height:70px"></div>'.join(x for _,x in I))
js=open('../ep04/ui4.js').read().replace('ui4','ui7');js=re.sub(r"of \[.*?\]\)await","of %s)await"%[k for k,_ in I],js,1).replace('height:8200','height:9000');open('ui7.js','w').write(js)
