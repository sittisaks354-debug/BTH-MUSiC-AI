import re,subprocess
# ---------------------------------------------------------------- captions
s=open('../ep05/cap5.py').read().replace('EP.5','EP.6').replace('from edl05 import','from edl06 import').replace("cap5.ass","cap6.ass")
a=s.index('C={71:');b=s.index("i=src.index('def segs(')")
new='''C={97:['พัสดุใหม่\\\\Nกำลังเดินทางมาค่ะ'],98:['ใครส่งมาครับ'],99:['มีชื่อ',f'{O}ทุกชิ้นเลย'],100:[f'มัน{RD}กินชื่อ!'],101:[f'อันนี้{RD}ไม่ได้{W_}ครับ!'],102:['หนีสิ!',f'{RD}ไม่ใช่ของนาย{W_}สักหน่อย'],103:['ของมีชื่อ',f'ก็ต้องมี{O}คนรออยู่{W_}สิ'],104:[f'พัสดุ{O}ใกล้ถึงแล้ว{W_}ค่ะ'],105:[f'{RD}ไม่รับได้ไหม{W_}ครับ!'],106:[f'{O}ไม่ได้ค่ะ'],107:[f'{O}ขอทาง{W_}หน่อยครับ!'],108:[f'{O}ชิดซ้าย!',f'{O}ชิดขวา!'],109:[f'{RD}ถนนหมด!'],110:[f'{O}ข้ามได้ด้วย!'],111:[f'อีกนิดเดียวนะ\\\\N{O}ลูกพี่'],112:[f'ของอยู่{O}ทางโน้น{W_}ครับ!'],113:[f'{RD}ซอยตัน'],114:[f'พัสดุ{RD}มาถึงแล้ว{W_}ค่ะ'],115:['ของพวกนี้',f'มี{O}คนรออยู่{W_}นะ'],116:[f'ต้องการ{O}ส่งคืนผู้ส่ง{W_}ไหมคะ'],117:[f'{O}ส่งคืน...',f'ได้ด้วยเหรอครับ'],118:[f'{O}ได้มาตลอดค่ะ',f'แค่คุณ{V}ไม่เคยกดเลย']}
TH=dict(howl=[(1.05,2.55,'{RD}ผู้ส่งตัวใหญ่มาก','')],lamp=[(.12,1.36,'อย่างแรก {O}ต้องมีไฟ',''),(1.60,2.94,'ที่นี่คือ{O}ภูเขาของหาย','')],music=[(.12,1.48,'กล่องดนตรีของใครสักคน',''),(1.78,2.94,'{V}โน้ตตัวแรก{W}หายไป','')],lick=[(.10,1.42,'มีตัวอะไร{RD}มาเลียป้าย',''),(1.75,2.94,'{RD}ตัวหนังสือหายไป!','')],blind=[(.10,1.42,'{V}มันมองไม่เห็นผม',''),(1.60,2.74,'แต่มัน{RD}หิวชื่อ','')],all=[(.70,2.34,'{RD}พวกมันได้กลิ่น','{RD}ชื่อในเป้ผม')],
shoe=[(.15,1.62,'รองเท้าเด็ก{O}ข้างเดียว',''),(1.80,3.14,'ผม{RD}เดินต่อไม่ได้','')],sweep=[(.10,1.42,'เก็บให้หมด',''),(1.60,2.94,'{O}ทุกชื่อที่เก็บไหว','')],wolf=[(1.50,2.74,'{RD}ผู้ส่ง... มาเอง','')],slide=[(.12,1.52,'ลูกพี่ {RD}ไม่มีเบรก',''),(1.72,3.14,'{RD}มันหายใจรดหัวผม','')],lost=[(.35,1.40,'{RD}รองเท้าของอิน!',''),(2.02,2.74,'{O}รับได้!','')],rain=[(.15,1.20,'ตัวเล็ก{O}ข้ามไม่ได้',''),(1.32,2.54,'{RD}ตัวใหญ่ข้ามได้','')],
turn=[(.15,1.50,'{O}หลบเข้าซอย','')],sniff=[(.12,1.48,'{V}มันยังมองไม่เห็นผม',''),(1.65,2.94,'มันตาม{RD}กลิ่นชื่อในเป้','')],choose=[(.12,1.74,'ถ้าวางเป้ไว้','{O}ผมเดินออกไปได้เลย'),(1.92,3.34,'แต่ชื่อพวกนี้','{RD}เดินออกไปเองไม่ได้')],claw=[(.12,1.30,'{O}ผมไม่ปล่อย','')],still=[(.25,1.44,'{V}ทุกอย่าง... หยุด','')],press=[(.15,1.62,'ทั้งชีวิต','{V}ผมรับไว้เองหมด'),(2.50,3.38,'{O}ครั้งนี้ ขอส่งคืนครับ','')])
'''
s=s[:a]+new+s[b:];open('cap6.py','w').write(s)
open('capclash.py','w').write(open('../ep05/capclash.py').read().replace('cap5.ass','cap6.ass'))
# ---------------------------------------------------------------- post
p=open('../ep05/post5.py').read().replace('EP.5','EP.6').replace('scratchpad/ep05/','scratchpad/ep06/').replace('from edl05 import','from edl06 import').replace("U='ui5/'","U='ui6/'").replace('/dev/shm/fr5/','/dev/shm/fr6/').replace('tune5.py','tune6.py').replace('/dev/shm/ep5seg/','/dev/shm/ep6seg/')
def sub(a_,b_,t):
    i=p.index(a_);j=p.index(b_,i);return p[:i]+t+p[j:]
p=re.sub(r"HALL='.*?\n","HALL='still ask can always'.split();NIGHT='parcel who howl lamp names music lick eat blind pack all flee shoe mine sweep near nope wolf case slide lean lost end glide rain wheel decoy turn dead here sniff choose hug claw press'.split()   # HALL = when time has stopped\n",p,1)
p=re.sub(r"GLOOM='.*?\n","GLOOM=NIGHT+HALL\n",p,1)
p=p.replace("TB=.40 if sid in NIGHT else .435 if sid in HALL else .445","TB=.415")
p=sub('SIGN=dict(','for s_ in SIGN.get','''SIGN=dict(parcel=[('title',-9,1.72,540,300,'z'),('m1',1.95,9,540,1560,'p')],who=[('m1',-9,.10,540,1560,'o'),('m2',1.72,9,540,1560,'p')],howl=[('w1',.58,1.50,560,760,'x')],lamp=[('L','c1',1.58,9)],lick=[('L','d1',.55,9)],eat=[('w7',.62,1.25,770,1180,'x')],all=[('w2',.62,1.30,560,820,'x')],
 sweep=[('m3',1.62,9,540,1590,'p')],wolf=[('w3',1.62,2.55,540,980,'x'),('L','d2',.55,1.38)],case=[('L','d3',1.05,9)],end=[('w4',1.66,2.34,300,1180,'x')],glide=[('w5',.46,1.10,790,1180,'x')],wheel=[('w6',.66,1.30,780,1180,'x')],turn=[('w8',.40,1.15,760,1160,'x')],here=[('L','d2',2.05,9)],
 claw=[('w9',1.20,1.80,540,900,'x')],press=[('next',3.46,9,540,300,'z')])
''')
p=re.sub(r"HITS=dict\(.*?\n","HITS=dict(howl=[(.55,10)],eat=[(1.1,6)],pack=[(1.30,10)],all=[(.45,8)],mine=[(1.60,16)],sweep=[(2.48,10)],wolf=[(.45,16),(1.55,26)],case=[(.90,16)],slide=[(.3,6),(.8,6),(1.3,6),(2.28,20)],lean=[(.95,14),(1.75,14),(2.5,14)],lost=[(1.95,10)],end=[(1.62,10)],glide=[(.46,18)],rain=[(1.25,14)],wheel=[(.62,14),(1.95,20)],turn=[(.40,10),(1.72,18)],here=[(1.35,8),(1.95,8),(2.55,8)],hug=[(2.9,8)],claw=[(1.44,30)],press=[(1.72,10),(2.44,24)])\n",p,1)
p=re.sub(r"FL=dict\(.*?\)\.get","FL=dict(claw=[(1.44,.14)],press=[(2.44,.24)]).get",p,1)
p=sub('# ---- the mushroom','def frame(k):','''# ---- the parcel that is on its way: how many steps are left
CD=[(ST['flee'],800),(ST['shoe'],600),(ST['mine'],500),(ST['sweep'],400),(ST['near'],200),(ST['nope'],200),(ST['wolf'],90),(ST['case']+.6,60),(ST['slide']+.6,30),(ST['lean'],60),(ST['lost'],50),(ST['end'],30),(ST['glide']+.6,90),(ST['rain']+1.2,60),(ST['wheel']+1.7,20),(ST['decoy']+.6,60),(ST['turn'],50),(ST['dead']+.4,30),(ST['here'],20),(ST['here']+.45,0)]
SHOW='flee shoe mine sweep near nope wolf case slide lean lost end glide rain wheel decoy turn dead here'.split();HX={k:(540,172) for k in SHOW}
HB={q:rd_(q).astype('f4')/255 for q in ['hb','hi','hg']+['s%d'%v for v in sorted({v for _,v in CD})]} if HX.get(sid) else None
P_=lambda d:1-(d/900)**.5
def hud(im,g):
    f=min(1,(g-CD[0][0])/.25);f=min(f,(ST['here']+1.75-g)/.25)
    if f<=0:return
    i=max(j for j,(a,_) in enumerate(CD) if g>=a);d=CD[i][1];d0=CD[i-1][1] if i else 900;u=min(1,(g-CD[i][0])/.45);u=1-(1-u)**3;q=P_(d0)+(P_(d)-P_(d0))*u;cx,cy=HX[sid];hot=d<=60;blit(im,HB['hb'],cx,cy,1,f);x0,x1=cx-252,cx+236;X=x0+(x1-x0)*q
    cv2.line(im,(int(x0),cy+30),(int(X),cy+30),(.18*f,.48*f,1.0*f) if not hot else (.30,.30,1.0),9,cv2.LINE_AA);blit(im,HB['hi'],X,cy+28-4*abs(np.sin(g*6)),.9,f,5*np.sin(g*6));bp=1+.16*np.exp(-(g-CD[i][0])*7) if i else 1;blit(im,HB['s%d'%d],cx,cy-22,bp,f)
    if hot:k=.5+.5*np.sin(g*8);blit(im,HB['hg'],cx,cy,1,f*(.35+.6*k))
''')
p=p.replace("if sid=='ting' and t>dur-.30:","if sid=='press' and t>dur-.30:")
p=p.replace("if sid=='shout' and .80<=t<1.55:q_=np.hypot(xx-540,(yy-800)*.9);r_=(t-.80)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-.80)/.7)*.40)","if sid=='press' and 2.44<=t<3.2:q_=np.hypot(xx-540,(yy-1080)*.9);r_=(t-2.44)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-2.44)/.7)*.40)").replace("*np.array((1,.62,.85),'f4')","*np.array((.35,.65,1),'f4')")
# when time stops the colour goes cold and the edges fall quiet
p=p.replace("    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*1.05\n","    l_=im.mean(2,keepdims=True);im=l_+(im-l_)*(1.05 if sid!='still' else 1.05-.45*max(0,1-t/2.2) if t<2.2 else 1.05)\n")
p=p.replace("SPC=(1,.90,.74) if sid in HALL else (.82,.84,1)","SPC=(1,.84,.60) if sid in HALL else (.82,.84,1)")
p=p.replace("    for sx,sy,sv,sr,sp in SP:","    for sx,sy,sv,sr,sp in ([] if sid in('still','ask','can','always') else SP):")
open('post6.py','w').write(p)
open('lay.py','w').write(open('../ep05/lay.py').read().replace('edl05','edl06').replace('cap5.ass','cap6.ass').replace('post5.py','post6.py'))
S='parcel who howl lamp names music lick eat blind pack all flee shoe mine sweep near nope wolf case slide lean lost end glide rain wheel decoy turn dead here sniff choose hug claw still ask can always press'.split()
g=[S[i:i+7] for i in range(0,len(S),7)]
open('laybg.sh','w').write('cd /tmp/claude-0/s/924393148190/scratchpad/ep06; F=${1:-/dev/shm/frlow6/}\n'+''.join(f"nice python3 lay.py q/l{'abcdef'[i]}.jpg $F {' '.join(x)}\n" for i,x in enumerate(g))+'echo done\n')
# ---------------------------------------------------------------- signs
h=open('../ep04/ui4.html').read();css=h[:h.index('</style>')+8]
chip=lambda i,a,b:f'<div class=b id={i} style="padding:20px"><div class=w>{a} <i>{b}</i></div></div>'
pan=lambda i,t,*r:f'<div class=b id={i}><div class=p><h3>{t}</h3>'+''.join(f'<div class=r><span>{a}</span><span style="color:{c}">{b_}</span></div>' for a,b_,c in r)+'</div></div>'
word=lambda i,w,c:f'<div class=b id={i} style="padding:80px"><span class=x style="color:{c}">{w}</span></div>'
RD,YE='#ff6b6b','#ffd27a'
box='<svg width=84 height=80><g transform="translate(6 6)"><path d="M4 22 L-3 10 M68 22 L75 10" stroke="#ffb060" stroke-width=8 stroke-linecap=round /><rect x=4 y=16 width=64 height=50 rx=9 fill="#ff8a2a" stroke="#0b0b13" stroke-width=4 /><rect x=29 y=16 width=14 height=17 fill="#fff4e0"/><rect x=20 y=38 width=8 height=13 rx=3 fill="#4a1c08"/><rect x=44 y=38 width=8 height=13 rx=3 fill="#4a1c08"/><path d="M30 54 q6 6 12 0" stroke="#4a1c08" stroke-width=3 fill="none"/></g></svg>'
steps=[800,600,500,400,200,90,60,50,30,20]
I=[('title','<div class=b id=title><div class=n style="font-size:92px;color:#cfa8ff">เลเวล −0<span style="color:#fff;font-size:62px"> · EP.6</span><b style="font-size:104px;color:#ffe08a;white-space:nowrap">ภูเขาของไม่มีเจ้าของ</b></div></div>'),
('c1',chip('c1','ก้นเหว','ภูเขาของไม่มีเจ้าของ')),('d1',chip('d1','ตัวกินชื่อ','ตัวเล็ก แต่มากันทั้งฝูง')),('d2',chip('d2','หมาป่าเงา','กินทุกอย่างที่มีชื่อ')),('d3',chip('d3','ลูกพี่','กระเป๋าคู่ใจ ไม่มีเบรก')),
('m1',pan('m1','คุณมีพัสดุใหม่',('สถานะ','กำลังเดินทาง',YE),('ระยะทาง','อีก 900 ก้าว',RD))),('m2',pan('m2','รายละเอียดพัสดุ',('ผู้รับ','เรน','#fff'),('ผู้ส่ง','กำลังหิว',RD))),('m3',pan('m3','ป้ายชื่อในเป้',('เก็บได้แล้ว','240 ชื่อ',YE))),
('w1',word('w1','โฮกกก!','#cfa8ff')),('w2',word('w2','พรึบ!','#ff8a8a')),('w3',word('w3','โฮก!!!','#ff6b6b')),('w4',word('w4','ฟิ้ว!','#cfe0ff')),('w5',word('w5','พึ่บ!','#ff9a9a')),('w6',word('w6','เป๊าะ!','#ffd27a')),('w7',word('w7','งั่ม','#ffb0d0')),('w8',word('w8','เอี๊ยด!','#ffb44d')),('w9',word('w9','ฉัวะ!','#e0d6ff')),
('next','<div class=b id=next><div class=n>ติดตามต่อ EP.7<b style="font-size:128px;color:#ffb060;white-space:nowrap">ส่งคืนผู้ส่ง</b></div></div>'),
('hb','<div class=b id=hb style="padding:0"><svg width=640 height=128><rect x=5 y=5 width=630 height=118 rx=24 fill="#17304a" fill-opacity=".90" stroke="#58c4ff" stroke-width=4 /><path d="M68 94 H556" stroke="#2c4a68" stroke-width=9 stroke-linecap=round /><circle cx=584 cy=92 r=15 fill="#cfa8ff" stroke="#0b0b13" stroke-width=4 /></svg></div>'),
('hg','<div class=b id=hg style="padding:0"><svg width=640 height=128><rect x=5 y=5 width=630 height=118 rx=24 fill="none" stroke="#ff5a5a" stroke-width=8 /></svg></div>'),('hi',f'<div class=b id=hi style="padding:0">{box}</div>')]
I+=[(f's{v}',f'<div class=b id=s{v} style="padding:6px"><span style="font-size:46px;color:#fff;font-weight:700;-webkit-text-stroke:8px #0b0b13;paint-order:stroke fill">พัสดุอยู่ห่าง <b style="color:{RD if v<=60 else YE}">{v} ก้าว</b></span></div>') for v in steps]+[('s0',f'<div class=b id=s0 style="padding:6px"><span style="font-size:50px;color:{RD};font-weight:700;-webkit-text-stroke:8px #0b0b13;paint-order:stroke fill">ถึงแล้วค่ะ!</span></div>')]
open('ui6.html','w').write(css+'<div style="height:70px"></div>'.join(x for _,x in I))
js=open('../ep04/ui4.js').read().replace('ui4','ui6');js=re.sub(r"of \[.*?\]\)await","of %s)await"%[k for k,_ in I],js,1).replace('height:8200','height:9000');open('ui6.js','w').write(js)
