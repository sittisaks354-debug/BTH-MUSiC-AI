"""three phone-size pages (1080x1920) that compare every version. own frames only"""
import cv2,numpy as np,json,os
os.makedirs('b',exist_ok=True)
def put(n,src,box=None,w=0,h=0):
    a=cv2.imread(src)
    if box:x0,y0,x1,y1=box;a=a[y0:y1,x0:x1]
    a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if a.shape[1]>w else cv2.INTER_CUBIC);cv2.imwrite(f'b/{n}.jpg',a,[1,92]);return f'file://{os.getcwd()}/b/{n}.jpg'
O='../v13/o/'
css="*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#12101f;color:#fff;font-family:Mitr;position:relative;overflow:hidden}h1{font:800 74px/1.25 Kanit}.s{color:#b9b4d8;font:400 34px/1.45 Mitr}.c{position:absolute;overflow:hidden;border-radius:26px;background:#1c1932}.c img{display:block}.t{position:absolute;left:16px;top:14px;font:800 44px/1 Kanit;background:rgba(10,8,24,.78);padding:12px 18px;border-radius:16px}"
P=[]
def page(id,html):P.append(dict(id=id,w=1080,h=1920,html=f'<style>{css}</style><div style="position:absolute;inset:0;background:#12101f"></div>'+html))
G='#8be58b';R='#ff9b8f';Y='#ffcf4a'
# ---------- page 1: verdict
a=put('real','f/REAL_0.png',None,500,889);b=put('v12','f/V12_1.png',None,500,889)
page('vs1',f'''<div style="position:absolute;left:36px;top:40px;width:1008px"><h1>v ไหนสวยที่สุด</h1><div class="s">เทียบภาพจริงจาก 12 เวอร์ชันที่เคยส่ง</div></div>
<div class="c" style="left:30px;top:236px;width:500px;height:889px"><img src="{a}"><div class="t">EP1 realistic</div></div><div class="c" style="left:550px;top:236px;width:500px;height:889px"><img src="{b}"><div class="t">V12</div></div>
<div style="position:absolute;left:30px;top:1150px;width:500px"><div style="font:700 50px/1.3 Kanit;color:{Y}">ตัวละครสวยสุด</div><div style="font:400 37px/1.5 Mitr;margin-top:8px"><span style="color:{G}">+ หน้าคม ผ้ามีเนื้อจริง</span><br><span style="color:{G}">+ มือเป็นก้อนบล็อก</span><br><span style="color:{R}">– มืดไป จอดำราว 4 ใน 10</span><br><span style="color:{R}">– ขยับน้อย</span></div></div>
<div style="position:absolute;left:550px;top:1150px;width:510px"><div style="font:700 50px/1.3 Kanit;color:{Y}">แสง สี ฉากสวยสุด</div><div style="font:400 37px/1.5 Mitr;margin-top:8px"><span style="color:{G}">+ พระจันทร์ เมฆ นีออน</span><br><span style="color:{G}">+ สีสดกว่าเกือบ 3 เท่า</span><br><span style="color:{R}">– หน้าเพี้ยน ผมเป็นน้ำตาล</span><br><span style="color:{R}">– ขยับแล้วรายละเอียดละลาย</span></div></div>
<div style="position:absolute;left:30px;top:1610px;width:1020px;border-radius:30px;background:linear-gradient(135deg,#3a2470,#7a3b1c);padding:30px 36px"><div style="font:700 50px/1.35 Kanit">ยังไม่มี v ไหนได้ครบทั้งสองอย่าง</div><div style="font:400 38px/1.5 Mitr;margin-top:8px;color:#efe9ff">V13 จึงเอาตัวละครของ EP1 realistic<br>มาใส่แสงและฉากแบบ V12 แล้วเพิ่มเอฟเฟกต์</div></div>''')
P[0]['html']+=f'<div style="position:absolute;left:30px;top:1470px;width:1020px;font:400 37px/1.5 Mitr;color:#d9d4f2"><b style="font-weight:600;color:{Y}">รองลงมา V5</b> ตัวละครเดียวกับ EP1 realistic<br>สว่างกว่าและมีเอฟเฟกต์มากกว่า แต่มีฉากเดียว</div>'
# ---------- page 2: every version
D=[('EP1 realistic','REAL_0','ตัวละครคมสุด','มืด ขยับน้อย'),('V5','V5_1','ตัวเดียวกับ EP1 แต่สว่างกว่า','มีฉากเดียว'),('V12','V12_1','แสงสีสวยสุด','หน้าเพี้ยน'),('V3','V3_1','คมเท่า EP1','มืดครึ่งจอ'),('V2','V2_0','คมเท่า EP1','มืดครึ่งจอ'),('V8','V8_0','สีสดสว่าง','เป็นหน้าอนิเมะ'),('V11','V11_0','หน้าใกล้ชัด','ผิวพลาสติก'),('V10','V10_1','กำแพงหินสวย','หน้าซีด ตัวเล็ก'),('V7','V7_1','ฉากเยอะขึ้น','ตัวแข็งทื่อ'),('V6','V6_1','เล่าเรื่องได้','ผิวเรียบ ตาเล็ก'),('V9','V9_1','ขยับเยอะสุด','หน้าไม่ใช่นที'),('V1','V1_0','ยาวครบตอน','ภาพเรียบ โล่ง')]
h='<div style="position:absolute;left:36px;top:30px;width:1008px"><h1 style="font-size:62px">เรียงจากสวยมากไปน้อย</h1><div class="s" style="font-size:31px">ความเห็นของผมจากการดูภาพเต็มจอ ไม่ใช่คะแนนจากเครื่อง</div></div>'
for i,(n,f,g,r) in enumerate(D):
    x=24+(i%4)*262;y=188+(i//4)*574;s=put(f'g{i}','f/'+f+'.png',(0,140,1080,1680),246,351)
    h+=f'<div class="c" style="left:{x}px;top:{y}px;width:246px;height:560px"><img src="{s}"><div style="position:absolute;left:0;top:0;font:800 40px/1 Kanit;background:{Y if i<3 else "#2c2750"};color:{"#1a1030" if i<3 else "#fff"};padding:12px 16px;border-radius:0 0 18px 0">{i+1}</div><div style="padding:10px 12px"><div style="font:700 36px/1.25 Kanit;white-space:nowrap;letter-spacing:-.5px">{n}</div><div style="font:400 30px/1.32 Mitr;color:{G}">+ {g}</div><div style="font:400 30px/1.32 Mitr;color:{R}">– {r}</div></div></div>'
page('vs2',h)
# ---------- page 3: V13 against the two best
f1=put('c1','f/REAL_0.png',(60,120,1080,1240),330,362);f2=put('c2','f/V12_0.png',(280,520,800,1091),330,362);f3=put('c3',O+'S03.png',(24,40,552,619),330,362)
s1=put('d1','f/REAL_1.png',None,330,587);s2=put('d2','f/V12_1.png',None,330,587);s3=put('d3',O+'S01.png',None,330,587)
h='<div style="position:absolute;left:36px;top:34px;width:1008px"><h1 style="font-size:66px">V13 เทียบกับสองตัวที่ดีที่สุด</h1><div class="s">V13 ตอนนี้ยังเป็นภาพต้นแบบ กำลังทำให้ขยับ</div></div>'
for i,(n,a,b) in enumerate((('EP1 realistic',f1,s1),('V12',f2,s2),('V13',f3,s3))):
    x=24+i*350;br=f'border:6px solid {Y};' if i==2 else ''
    h+=f'<div style="position:absolute;left:{x}px;top:212px;width:332px;text-align:center;font:700 44px/1.2 Kanit;color:{Y if i==2 else "#fff"}">{n}</div><div class="c" style="left:{x}px;top:276px;width:332px;height:364px;{br}"><img src="{a}"></div><div class="c" style="left:{x}px;top:664px;width:332px;height:589px;{br}"><img src="{b}"></div>'
h+=f'<div style="position:absolute;left:36px;top:1284px;width:1010px;font:400 39px/1.55 Mitr"><div style="font:700 48px/1.4 Kanit;color:{Y}">V13 ดีขึ้นตรงไหน</div><span style="color:{G}">+ หน้า ตา ผม แบบเดียวกับ EP1 realistic</span><br><span style="color:{G}">+ ฉากกว้างสว่างขึ้นเกือบ 2 เท่า สีสดกว่า</span><br><span style="color:{G}">+ สีหน้าเปลี่ยนตามเรื่อง ไม่ใช่หน้าเดียว</span><br><span style="color:{G}">+ พระจันทร์ เมฆ ฝน เส้นแสง ครบในภาพเดียว</span><div style="font:700 48px/1.4 Kanit;color:{Y};margin-top:20px">ที่ยังไม่รู้ผล</div><span style="color:{R}">– ตอนขยับจะคมเท่าภาพนิ่งไหม ต้องดูคลิปจริง</span></div>'
page('vs3',h)
json.dump(P,open('board.json','w'))
