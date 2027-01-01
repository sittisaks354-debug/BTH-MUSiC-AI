s=open('../ep04/cap4.py').read().replace('EP.4','EP.5').replace('from edl4 import','from edl05 import').replace("cap4.ass","cap5.ass")
a=s.index('C={51:');b=s.index("i=src.index('def segs(')")
new='''W_='{\\\\c&HFFFFFF&}'
C={71:['จับมืออาจหลุดครับ',f'{O}ผูกเชือกดีกว่า'],72:['ถึงวงพรก่อนหินร่วงหมด',f'พร{O}เป็นของเรา'],73:[f'ฉัน{O}ตั้งใจกระโดด{W_}ย่ะ!'],74:[f'มัน{O}อ่านเลข{W_}ค่ะ!',f'เลขยิ่งสูง\\\\N{RD}ยิ่งร่วงเร็ว!'],75:[f'อ้าว {V}ไม่ร่วงครับ'],76:[f'งั้น {O}ผมส่งให้เองครับ'],77:['อย่าบอกใครนะ'],78:['เบา ๆ สิ',f'ชุดฉัน{O}แพงนะ'],79:['คุณอัลเดน',f'{V}เบาจังครับ'],80:[f'ถึงมือครบ{O}สี่ชิ้น{W_}ครับ\\\\Nไม่มีแตก!'],
81:[f'ราคาของพร\\\\Nคือ{RD}ผู้แบก'],82:['อ๋อ ค่าแบกเหรอครับ',f'{O}ผมไม่คิดเงินครับ'],83:[f'ของหนัก{RD}ก็ต้องทิ้ง{W_}\\\\Nเป็นธรรมดา'],84:['อย่าร้องล่ะ','ฉันเกลียดเสียงดัง'],85:[f'ผมทำ{RD}อะไรผิด{W_}\\\\Nหรือเปล่าครับ'],86:['บอกผมได้นะ',f'{O}ผมแก้ได้'],87:[f'หิน{V}มองไม่เห็นเขา',f'ต้องมีคน\\\\N{RD}ปล่อยมือเอง'],88:[f'ถ้าฉัน{RD}ปล่อยมือ'],89:[f'นายจะ{O}โกรธฉันไหม'],
90:[f'ขอบคุณ{O}สำหรับแกง{W_}นะครับ'],91:[f'{O}อร่อยมากเลย'],92:['สอง... สาม'],93:[f'{V}ได้ครับ'],94:[f'ทำไม\\\\Nผมต้อง{O}เกรงใจ',f'คนที่{RD}ปล่อยมือผม{W_}ด้วย'],95:[f'{RD}เจ็บนะเว้ย!'],96:[f'ติ๊ง! {O}คุณมีพัสดุใหม่ค่ะ']}
TH=dict(tie=[(.10,1.30,'ผูกให้แน่นทุกคน',''),(1.80,2.56,'{RD}เอ่อ... แน่นไป','')],tread=[(.10,1.38,'เธอขอ{O}เป็นคนแรก',''),(1.50,2.56,'{RD}หินอ่านเลขเธอ!','')],drop=[(1.38,2.56,'ดีนะที่{O}ผูกเชือกไว้','')],haul=[(.10,1.25,'ผม{O}สาวเชือก{W}สุดแรง','')],pan=[(.55,1.35,'{O}กระทะผม!',''),(1.45,2.56,'ผมวิ่งตาม{V}โดยลืมคิด','')],zero=[(.15,1.32,'หินอ่านเลขผม','{V}แล้วก็ดับ')],
gride=[(.15,1.85,'คนตัวใหญ่ที่สุด','{O}อายที่สุด')],lride=[(.20,1.32,'เธอร้องไห้อีกแล้ว',''),(1.45,2.56,'ผม{O}ไม่หันไปมอง','')],aride=[(2.20,3.72,'ทำไมเขาบีบไหล่ผม','{V}สามครั้ง')],dash=[(.10,1.55,'สะพาน{RD}ถล่มไล่หลัง!',''),(1.70,3.12,'วิ่ง! {O}อย่ามองข้างล่าง','')],leap=[(1.60,2.74,'{O}ถึงวงพรแล้ว!','')],done=[(2.38,3.15,'{O}ทุกคนหัวเราะ','')],fee=[(2.62,3.55,'{RD}ทำไมไม่มีใครขำ','')],
trail=[(.20,1.85,'เชือกที่ผมผูกไว้','{RD}ขาดหมดเลย'),(2.00,3.52,'ไม่ได้ขาด','{RD}มีคนตัด')],half=[(.15,1.35,'ลิเวียก้าวมาหา{O}ครึ่งก้าว',''),(1.48,2.56,'แล้ว{RD}ชักมือกลับ','')],noread=[(.15,1.15,'{RD}หินใต้เท้าผมสั่น',''),(1.30,2.56,'แต่มัน{V}มองไม่เห็นผม','')],take=[(.15,1.65,'คนเดียวที่ให้ผม','{O}นั่งโต๊ะด้วย'),(1.85,3.30,'{O}ผมไว้ใจมือนี้','')],nine=[(.62,1.55,'{RD}เขาเหยียบหิน!','')],
catch=[(.15,1.28,'{O}เขาจับผมไว้!',''),(1.45,2.74,'กระดาษเตือนแล้ว','{RD}อย่าจับมือ')],squeeze=[(.20,1.62,'เขา{V}บีบมือผมสามครั้ง',''),(3.05,3.95,'{O}ลมกลบเสียงเขา','')],letgo=[(.15,1.15,'นิ้ว{RD}คลายทีละนิ้ว','')],fall=[(2.45,4.30,'คำที่ผมพูด','{V}มาทั้งชีวิต')],land=[(1.05,2.34,'ผม{O}ยังไม่ตายเหรอ','')],eyes=[(.95,2.60,'แต่ผม{RD}ไม่ได้อยู่คนเดียว','')])
'''
s=s[:a]+new+s[b:];open('cap5.py','w').write(s)
c=open('../ep04/capclash.py').read().replace('cap4.ass','cap5.ass');open('capclash.py','w').write(c)
p=open('../ep04/post4.py').read()
import re
p=p.replace('EP.4','EP.5').replace("scratchpad/ep04/","scratchpad/ep05/").replace('from edl4 import','from edl05 import').replace("U='ui4/'","U='ui5/'").replace('/dev/shm/fr4/','/dev/shm/fr5/').replace('tune4.py','tune5.py').replace('/dev/shm/ep4seg/','/dev/shm/ep5seg/')
p=re.sub(r"HALL='gate.*?\n","HALL='done price fee trail thud back wrong half noread voice take nine catch ask thanks squeeze letgo'.split();NIGHT='land eyes ting'.split()   # HALL = the golden ring\n",p)
p=re.sub(r"GLOOM='help rule'.split\(\)","GLOOM='fall why shout land eyes ting drop'.split()",p)
p=p.replace("TB=.445 if sid not in HALL else .435","TB=.40 if sid in NIGHT else .435 if sid in HALL else .445")
a=p.index('SIGN=dict(');b=p.index('for s_ in SIGN.get')
p=p[:a]+'''SIGN=dict(rope=[('title',-9,1.62,540,300,'z')],goal=[('L','c1',.10,1.66),('m1',2.10,9,540,1560,'p')],tie=[('m1',-9,.08,540,1560,'o')],tread=[('w1',2.00,2.56,300,620,'x')],drop=[('w2',.32,.90,780,560,'x')],rule=[('m2',2.62,9,540,1590,'p')],pan=[('m2',-9,.45,540,1590,'o')],
 gride=[('L','d1',.15,3.1)],sride=[('L','d2',.10,2.5)],lride=[('L','d3',.10,2.35)],aride=[('L','d4',.10,2.4)],dash=[('w3',.42,1.10,300,600,'x')],leap=[('L','c2',1.62,9)],done=[('m3',2.10,9,415,212,'q')],thud=[('w2',.62,1.20,800,1050,'x')],nine=[('w4',.66,1.28,330,1240,'x')],
 land=[('w5',.44,1.00,300,700,'x'),('L','c3',1.05,9)],eyes=[('L','c3',-9,.9)],ting=[('L','c4',.85,2.55),('next',2.85,9,540,300,'z')])
'''+p[b:]
p=re.sub(r"HITS=dict\(.*?\n","HITS=dict(rope=[(1.95,5)],tie=[(.60,4),(1.25,4),(1.88,9)],tread=[(1.05,4),(1.98,10)],drop=[(.30,34)],haul=[(1.50,9)],rule=[(.52,14)],pan=[(.74,8)],dash=[(.5,10),(1.1,10),(1.7,12),(2.3,12),(2.9,12)],leap=[(.62,14),(1.50,30)],price=[(.95,16)],thud=[(.62,40)],noread=[(.20,10)],voice=[(.18,8)],nine=[(.54,20),(1.50,34)],catch=[(.02,16)],squeeze=[(.34,4),(.80,4),(1.26,4)],letgo=[(1.14,12)],shout=[(.80,44)],land=[(.42,40)],ting=[(.52,8)])\n",p,1)
p=re.sub(r"FL=dict\(.*?\)\.get","FL=dict(price=[(.95,.16)],shout=[(.80,.35)],ting=[(.52,.18)]).get",p)
p=re.sub(r"CD=\[.*?\n","CD=[(ST['tread']+.05,1.0),(ST['tread']+1.98,1.0),(ST['tread']+2.1,.93),(ST['rule']+.52,.93),(ST['rule']+.7,.84),(ST['gride'],.70),(ST['sride'],.60),(ST['lride'],.50),(ST['aride'],.40),(ST['dash'],.28),(ST['leap'],.09),(ST['leap']+.64,.06),(ST['leap']+.75,0),(TOTAL,0)]\n",p)
p=re.sub(r"HX=\{.*?\n","HX={**{k:(975,250) for k in list(DUR)[list(DUR).index('tread'):list(DUR).index('done')]},**globals().get('HPOS',{})}\n",p).replace("(ST['gate']-g)/.25","(ST['done']-g)/.25")
p=p.replace("if sid=='hand' and t>dur-.30:","if sid=='ting' and t>dur-.30:").replace("if sid=='pop' and .46<=t<1.25:q_=np.hypot(xx-540,(yy-900)*.9);r_=(t-.46)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-.46)/.7)*.45)","if sid=='shout' and .80<=t<1.55:q_=np.hypot(xx-540,(yy-800)*.9);r_=(t-.80)*1700;im=im+(np.exp(-((q_-r_)/60)**2)*max(0,1-(t-.80)/.7)*.40)")
p=p.replace("elif sid not in GLOOM:im=im+rays(im,W*.80,-80,.10,(1.0,1.02,.90),.78)","elif sid not in GLOOM:im=im+rays(im,W*.80,-80,.08,(1.0,.97,.92),.80)").replace("SPC=(1,.90,.74) if sid in HALL else (.72,1,.94)","SPC=(1,.90,.74) if sid in HALL else (.82,.84,1)")
p=p.replace("if en in'zfpq':al=min(1,(t-a_)/.15,(b_-t)/.15)","if en in'zfpq':al=min(1,(t-a_)/.15,(b_-t)/.15)")
open('post5.py','w').write(p)
for f,g in(('lay.py','lay.py'),):
    s=open('../ep04/'+f).read().replace('edl4','edl05').replace('cap4.ass','cap5.ass').replace('post4.py','post5.py');open(g,'w').write(s)
S='rope goal tie tread drop haul rule pan zero offer gride sride lride aride dash leap done price fee trail thud back wrong half noread voice take nine catch ask thanks squeeze letgo fall why shout land eyes ting'.split()
g=[S[i:i+7] for i in range(0,len(S),7)]
open('laybg.sh','w').write('cd /tmp/claude-0/s/924393148190/scratchpad/ep05; F=${1:-/dev/shm/frlow5/}\n'+''.join(f"nice python3 lay.py q/l{'abcdef'[i]}.jpg $F {' '.join(x)}\n" for i,x in enumerate(g))+'echo done\n')
