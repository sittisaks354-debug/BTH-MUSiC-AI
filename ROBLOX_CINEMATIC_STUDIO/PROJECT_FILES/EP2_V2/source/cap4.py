"""captions for EP.2 V2: cut at the real pauses of each recording; thoughts at the same place as EP.1"""
src=open('../v17/cap.py').read()
from edl5 import *
import subprocess,numpy as np
O='{\\c&H4DB4FF&}';RD='{\\c&H6262FF&}';V='{\\c&HFFA2C9&}'
C={1:['มิล่า...',f'{RD}อย่าหันไป'],2:['ดูอะไร','ไม่เห็นมีใครเลย'],3:[f'เขารู้{RD}ชื่อจริงของผม'],4:[f'ชาม{O}เกินมาใบครับ'],5:['แปลกดี','ฉันวางผิดมั้ง'],6:[f'ฉัน{O}ร้องไห้ทำไม...'],7:[f'คุณไม่กลัว\\N{RD}เลขหมดเหรอครับ'],8:['กลัวสิ',f'ถึงแบกของทุกวันไง'],9:['เลเวล...'],10:[f'ต่ำสุดก็ {O}หนึ่ง','ใช่ไหมครับ'],11:['นึ่ง?','นึ่งอะไร',f'{O}ปลาเหรอ'],12:[f'อย่าพูดคำที่\\N{RD}ไม่มีจริงสิ!'],13:['งั้นหลังเก้า\\Nคืออะไรครับ'],14:[f'{O}ยี่สิบไง','นับเลขไม่เป็นเหรอ'],15:['หนูเก้าขวบค่ะ',f'พรุ่งนี้ก็{O}ยี่สิบ'],16:['สองมือจับกัน','สามขั้นขึ้นบันได','สี่ดาวไกล',f'{V}ห้าใครหายไป'],17:[f'{V}มีคนลบมันออกไป'],18:['ผู้กล้าอัลเดน!'],19:['นาย...',f'{O}ชื่ออะไร'],20:['เรนครับ','คนแบกของ'],21:['ทีมฉันขาด\\Nคนแบกของพอดี...',f'{RD}ไม่รับก็ได้นะ'],22:['รับครับ'],23:[f'{RD}เจอตัวแล้ว'],24:['มาส่งของครับ!'],25:[f'{O}หนึ่ง']}
TH=dict(fade2=[(.95,2.5,'เธอไม่รู้ตัวเลย','{RD}ว่ากำลังหายไป')],lift=[(2.95,4.1,'{V}เลเวล -0','ยกสบาย')],clock=[(.42,1.75,'เลขเดียวกัน','{V}ก็โดนขูดทิ้ง')],solve=[(2.0,3.5,'ขั้นที่หายไป','{O}คือขั้นที่หนึ่ง!')],
 burst=[(.2,2.2,'ต้องถึงบันได','{RD}ก่อนระฆังเงียบ')],eyes=[(.65,2.1,'มันเลือกกิน','{RD}เลเวลต่ำสุดก่อน')],blind=[(1.25,2.55,'มันมองไม่เห็นผม',''),(2.62,3.92,'เพราะ {V}-0','ไม่มีใครนับ')],tick=[(1.22,2.34,'เมืองนี้ข้าม','{RD}เลขสิบกว่าหมดเลย!')],
 dive=[(.10,1.12,'หลังเลขสอง',''),(1.15,2.32,'เมืองนี้คือ','{RD}ศูนย์')],one=[(.12,1.22,'แต่ผมรู้จัก','{V}อีกเลข'),(2.20,3.20,'เวลาเพิ่มมา','{O}แค่วินาทีเดียว')],
 cupfall=[(.75,2.45,'ไม่มีใครเห็นขั้นนั้น','{O}ยกเว้นเขา')],stare=[(.25,2.1,'เขามองเลขของผม','{V}นานเกินไป')],dejavu=[(.2,2.32,'ประโยคนี้...','{RD}ผมเคยได้ยิน')])
i=src.index('def segs(');exec(src[i:src.index("MV=dict(")].replace('../v9/vf/','vf/'))
PS={'slip2':'{\\an5\\pos(540,372)}',('solve',0):'{\\an5\\pos(540,196)}'}   # the slip fills the lower half: caption goes on the dark hair
MV=dict(turn=40,found=60)
for e in E:
    for k,t0 in e[2]:
        b=segs(k,len(C[k]))
        for i,x in enumerate(C[k]):s+=f'Dialogue: 0,{tm(ST[e[0]]+t0+b[i])},{tm(max(ST[e[0]]+t0+b[i+1]-(.02 if i<len(C[k])-1 else 0),ST[e[0]]+t0+b[i]+(.9 if len(C[k])==1 else .3)))},a,,0,0,{MV.get(e[0],0)},,{PS.get((e[0],i),PS.get(e[0],''))}{{\\fad(50,60)\\fscx90\\fscy90\\t(0,110,\\fscx100\\fscy100)}}{x}\n'
TP=dict(cupfall='{\\an5\\pos(720,1120)}',one='{\\an5\\pos(540,1500)}')
for i_,L in TH.items():
    for a,b,*x in L:s+=f'Dialogue: 0,{tm(ST[i_]+a)},{tm(ST[i_]+b)},t,,0,0,{MV.get(i_,0)},,{TP.get(i_,"")}{{\\fad(140,120)}}'+'\\N'.join(y for y in x if y).replace('{O}',O).replace('{RD}',RD).replace('{V}',V)+'\n'
s+=f'Dialogue: 0,{tm(ST["tick"]+.42)},{tm(ST["tick"]+1.14)},t,,0,0,0,,{{\\fad(120,60)\\i1}}{V}(ยี่สิบไง...)\n'
# no line may still be up when the next one starts
_h,_d=[x for x in s.split('\n') if not x.startswith('Dialogue')],sorted([x.split(',',3) for x in s.split('\n') if x.startswith('Dialogue')],key=lambda p:p[1])
for _a,_b in zip(_d,_d[1:]):
    if _b[1]<_a[2]:_a[2]=_b[1]
s='\n'.join(x for x in _h if x)+'\n'+'\n'.join(','.join(p) for p in _d)+'\n'
open('cap4.ass','w').write(s);print(s.count('Dialogue'),'caption lines')
