"""signs of EP.5 in V18's look -> ui5/*.png"""
import re,subprocess
h=open('../ep04/ui4.html').read();css=h[:h.index('</style>')+8].replace('<meta charset=utf-8>','<meta charset=utf-8>')
chip=lambda i,a,b:f'<div class=b id={i} style="padding:20px"><div class=w>{a} <i>{b}</i></div></div>'
pan=lambda i,t,*r:f'<div class=b id={i}><div class=p><h3>{t}</h3>'+''.join(f'<div class=r><span>{a}</span><span style="color:{c}">{b}</span></div>' for a,b,c in r)+'</div></div>'
word=lambda i,w,c:f'<div class=b id={i} style="padding:80px"><span class=x style="color:{c}">{w}</span></div>'
RD,YE='#ff6b6b','#ffd27a'
slab=lambda y,a,b,c,i:f'<g transform="translate({(-3,4,-2,3,-4,2)[i]} {y})"><path d="M22 0h106l10 9-8 11H18L10 9z" fill="{a}" stroke="#0b0b13" stroke-width=5 stroke-linejoin=round /><path d="M26 5h96" stroke="{b}" stroke-width=4 stroke-linecap=round /><path d="M60 13h28" stroke="{c}" stroke-width=5 stroke-linecap=round /></g>'
stack=lambda a,b,c:'<svg width=150 height=230>'+''.join(slab(36+i*28,a,b,c,i) for i in range(6))+'</svg>'
I=[('title','<div class=b id=title><div class=n style="font-size:92px;color:#cfa8ff">เลเวล −0<span style="color:#fff;font-size:62px"> · EP.5</span><b style="font-size:112px;color:#ffe08a;white-space:nowrap">มือที่ปล่อย</b></div></div>'),
('c1',chip('c1','หลังประตูหิน','เหวไม่มีก้น')),('c2',chip('c2','วงพร','อีกฝั่งของเหว')),('c3',chip('c3','ก้นเหว','ไม่มีใครเคยกลับขึ้นไป')),('c4',chip('c4','แอปส่งของ','ถึงมือ')),
('d1',chip('d1','พัสดุชิ้นแรก','กอร์ก · หนักมาก')),('d2',chip('d2','ชิ้นที่สอง','เซเรน่า · ห้ามโยน')),('d3',chip('d3','ชิ้นที่สาม','ลิเวีย · แตกง่าย')),('d4',chip('d4','ชิ้นสุดท้าย','อัลเดน · เบาผิดปกติ')),
('m1',pan('m1','ภารกิจ: ข้ามไปให้ถึงวงพร',('ต้องถึงก่อน','หินร่วงหมด',RD),('ถึงแล้วได้','ขอพรหนึ่งข้อ'.replace('หนึ่งข้อ','ได้เลย'),YE))),
('m2',pan('m2','กติกาของสะพาน',('เลขยิ่งสูง','หินยิ่งร่วงเร็ว',RD),('ใต้สะพาน','เหวไม่มีก้น',RD))),
('m3',pan('m3','ส่งถึงมือแล้ว',('ครบ 4 ชิ้น','แตกเสียหาย: ไม่มี',YE))),
('w1',word('w1','วูบ!','#cfa8ff')),('w2',word('w2','ตึง!','#ffb44d')),('w3',word('w3','ครืน!','#ff9a6a')),('w4',word('w4','เปรี๊ยะ!','#ff8a6a')),('w5',word('w5','ฟุ่บ!','#cfe0ff')),
('next','<div class=b id=next><div class=n>ติดตามต่อ EP.6<b style="font-size:104px;white-space:nowrap">ภูเขาของไม่มีเจ้าของ</b></div></div>'),
('hb',re.search(r'<div class=b id=hb.*?</div>',h).group(0)),('hm',f'<div class=b id=hm style="padding:0">{stack("#a99be8","#e6deff","#ffe08a")}</div>'),('hd',f'<div class=b id=hd style="padding:0">{stack("#343b52","#46506c","#3c4560")}</div>'),('hg',re.search(r'<div class=b id=hg.*?</svg></div>',h).group(0).replace('#6ffbe6','#b9a4ff'))]
open('ui5.html','w').write(css+'<div style="height:90px"></div>'.join(x for _,x in I))
js=open('../ep04/ui4.js').read().replace('ui4','ui5');js=re.sub(r"of \[.*?\]\)await","of %s)await"%[k for k,_ in I],js,1);open('ui5.js','w').write(js)
