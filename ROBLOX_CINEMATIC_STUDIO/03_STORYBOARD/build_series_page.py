import html,json
e=html.escape;A=[];n=0;tot=0
for l in open('series.txt'):
    l=l.strip()
    if l[0]=='#':A.append([*l[1:].split('|'),[]]);continue
    n+=1;p=l.split('|');assert len(p)==9,(n,len(p));m,s=map(int,p[1].split(':'));assert 120<=m*60+s<=240;tot+=m*60+s
    A[-1][2].append((n,p))
assert n==60 and [len(a[2]) for a in A]==[8,10,11,11,10,10]
print(tot//60,'min',tot//8,'clips8s')
MEM=[('EP.7-8','ชื่อแม่'),('EP.27','รสแกงจืดของแม่'),('EP.40','บ้านและถนนในโลกเดิม'),('EP.48','ใบหน้าแม่'),('EP.58','ทุกอย่างที่เหลือ'),('EP.60','จำได้ทั้งหมดอีกครั้ง')]
CAST=[('เรน / นที','จากคนที่ยอมทุกคน เป็นคนที่เลือกเองว่าจะเสียสละเพื่อใคร'),('กันต์ / อัลเดน','คนป่วยใกล้ตายที่แลกเพื่อนรักกับชีวิตใหม่ และไม่เคยหลับสบายอีกเลย'),('ไอริส','คนที่จำแทนเขา ไม่ใช่คนที่รอให้เขาช่วย'),('โมจิ','ตัวฮาที่เหงาที่สุดในเรื่อง'),('ลิเวีย','คนที่เห็นแล้วเงียบ จนวันที่เลิกเงียบ'),('เซเรน่า','ถูกตีราคาตั้งแต่เด็ก จึงตีราคาคนอื่นต่อ'),('โอเรียน','สร้างตัวเลขขึ้นมา เพราะกลัวว่าตัวเองไม่มีค่า'),('มิล่า','คนแรกที่ช่วยเรนโดยไม่ขออะไรตอบแทน')]
md=['# เลเวล -0 บทโครงละเอียด EP.1-60','']
b=''
for i,(t,w,E) in enumerate(A):
    b+=f'<section id="a{i+1}"><h2>องก์ {i+1} {e(t)}</h2><p class="w">{e(w)}</p>';md+=[f'## องก์ {i+1} {t}','',w,'']
    for k,p in E:
        L=[x.split(': ',1) for x in p[6:8]]
        b+=f'<details id="e{k}"{" open" if k==1 else ""}><summary><b>EP.{k}</b><span>{e(p[0])}</span><small>{p[1]}</small></summary><p class="h"><b>เปิดเรื่อง:</b> {e(p[2])}</p><ol>'+''.join(f'<li>{e(x)}</li>' for x in p[3:6])+'</ol>'+''.join(f'<p class="d"><b>{e(a)}</b> “{e(c)}”</p>' for a,c in L)+f'<p class="c"><b>ทิ้งท้าย:</b> {e(p[8])}</p></details>'
        md+=[f'### EP.{k} {p[0]} ({p[1]})',f'เปิดเรื่อง: {p[2]}','']+[f'{j}. {x}' for j,x in enumerate(p[3:6],1)]+['']+[f'- {a}: "{c}"' for a,c in L]+['',f'ทิ้งท้าย: {p[8]}','']
    b+='</section>'
open('SERIES_SCRIPT_60EP.md','w').write('\n'.join(md))
nav=''.join(f'<a href="#a{i+1}">องก์ {i+1}</a>' for i in range(6))
open('s.html','w').write(f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>บทเลเวล -0 ครบ 60 ตอน</title><meta name="claude:search" content="Thai series bible with detailed treatments for all 60 episodes of a fantasy cartoon about a delivery rider reborn in another world. Each episode opens to show its hook, three story beats, key dialogue and cliffhanger. Dark violet and orange look. Also a season outline, story plan or episode guide."><link href="https://fonts.googleapis.com/css2?family=Kanit:wght@400;600;700&display=swap" rel="stylesheet"><style>
:root{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:70px}}body{{margin:0;background:#17131f;color:#f3eef8;font:400 16px/1.65 Kanit,"Noto Sans Thai",sans-serif}}
header{{background:#5b3fc4;padding:40px max(5vw,16px)}}header>*,section{{max-width:900px;margin-inline:auto}}h1{{font-size:clamp(32px,7vw,52px);line-height:1.12;margin-block:0 14px}}header p{{margin-block:0 10px}}
nav{{position:sticky;top:0;z-index:1;display:flex;gap:8px;overflow-x:auto;padding:10px max(5vw,16px);background:#0d0a14}}nav a{{flex:none;color:#f3eef8;background:#2d2440;border-radius:8px;padding:9px 14px;text-decoration:none;min-height:44px}}:focus-visible{{outline:3px solid #ff9a5c}}
section{{padding:36px 16px 0}}h2{{font-size:27px;line-height:1.25;margin:0 0 6px}}.w{{color:#c9bcdc;margin:0 0 14px}}details{{background:#241d31;border-radius:12px;margin-bottom:10px;padding:0 16px}}details[open]{{padding-bottom:14px}}summary{{display:grid;grid-template-columns:58px minmax(0,1fr) auto;gap:8px;align-items:center;min-height:52px;cursor:pointer;font-size:18px;list-style:none}}summary::-webkit-details-marker{{display:none}}summary b{{color:#ff9a5c}}summary small{{color:#b9aec9;font-size:14px}}details p{{margin:8px 0}}ol{{padding-left:22px;margin:8px 0}}li{{margin-bottom:6px}}.d{{font-size:18px;color:#ffd9bf}}.d b{{color:#c3a6ff;font-size:15px}}.c{{border-top:1px solid #453a58;padding-top:10px}}
dl{{display:grid;grid-template-columns:110px minmax(0,1fr);gap:8px 14px;margin:0}}dt{{font-weight:600;color:#ff9a5c}}dd{{margin:0}}footer{{height:60px}}</style></head><body>
<header><h1>เลเวล -0 ครบ 60 ตอนจบ</h1><p>คนที่โลกให้ค่าเท่ากับศูนย์ ถูกคนที่รักที่สุดส่งไปตาย แล้วพบว่าพลังของเขาคือสิ่งที่โลกนับไม่ได้ แต่ทุกครั้งที่ใช้ เขาจะลืมบ้านไปทีละเรื่อง</p><p>แตะชื่อตอนเพื่อเปิดอ่าน เนื้อเรื่องมีเฉลยครบถึงตอนจบ</p></header><nav aria-label="องก์"><a href="#x">แกนเรื่อง</a>{nav}</nav>
<section id="x"><h2>ความทรงจำที่เรนเสียไป</h2><p class="w">เส้นหลักที่ทำให้คนดูกลัวทุกครั้งที่เขาชนะ</p><dl>{''.join(f'<dt>{a}</dt><dd>{c}</dd>' for a,c in MEM)}</dl></section><section><h2>หัวใจของตัวละคร</h2><dl>{''.join(f'<dt>{a}</dt><dd>{c}</dd>' for a,c in CAST)}</dl></section>{b}<footer></footer></body></html>''')
