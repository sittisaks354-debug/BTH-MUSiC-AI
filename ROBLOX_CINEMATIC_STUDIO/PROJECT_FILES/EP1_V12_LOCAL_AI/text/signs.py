import json
f=lambda fam,wt,sz,col,t,x='':f'<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;font:{wt} {sz}px {fam};color:{col};text-align:center;line-height:1.25;{x}">{t}</div>'
J=[dict(id='laundry',w=900,h=700,html=f("Mitr",600,178,'#12423f','<div>ซักอบรีด<div style="font-size:78px;font-weight:500;letter-spacing:4px">รับ-ส่งถึงบ้าน</div></div>')),
 dict(id='noodle',w=900,h=760,html=f("Pattaya",400,196,'#3a1420','<div>ก๋วยเตี๋ยว<div style="font:500 82px Mitr">เปิดถึงดึก</div></div>')),
 dict(id='ya',w=300,h=720,html=f("Kanit",800,170,'#e8186f','<div style="line-height:1.15"><svg width="170" height="170" viewBox="0 0 10 10"><path d="M3.4 0h3.2v3.4H10v3.2H6.6V10H3.4V6.6H0V3.4h3.4z" fill="#e8186f"/></svg><div>ยา</div></div>')),
 dict(id='natee',w=1000,h=760,html=f("Sriracha",400,300,'#1b2a6b','<div>นที</div>'))]
json.dump(J,open('signs.json','w'),ensure_ascii=False)
