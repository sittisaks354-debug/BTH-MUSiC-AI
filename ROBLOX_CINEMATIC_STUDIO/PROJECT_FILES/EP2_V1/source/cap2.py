"""captions for EP.2: cut at the real pauses of each recording; thoughts at the same place as EP.1"""
src=open('../v17/cap.py').read()
from edl2 import *
import subprocess,numpy as np
O='{\\c&H4DB4FF&}';RD='{\\c&H6262FF&}';V='{\\c&HFFA2C9&}'
C={1:['มิล่า...',f'{RD}อย่าหันไป'],2:['ดูอะไร','ไม่เห็นมีใครเลย'],3:[f'เขารู้{RD}ชื่อจริงของผม'],4:[f'ชาม{O}เกินมาใบครับ'],5:['แปลกดี','ฉันวางผิดมั้ง'],6:[f'ฉัน{O}ร้องไห้ทำไม...'],7:[f'คุณไม่กลัว\\N{RD}เลขหมดเหรอครับ'],8:['กลัวสิ',f'ถึงแบกของทุกวันไง'],9:['เลเวล...'],10:[f'ต่ำสุดก็ {O}หนึ่ง','ใช่ไหมครับ'],11:['นึ่ง?','นึ่งอะไร',f'{O}ปลาเหรอ'],12:[f'อย่าพูดคำที่\\N{RD}ไม่มีจริงสิ!'],13:['งั้นหลังเก้า\\Nคืออะไรครับ'],14:[f'{O}ยี่สิบไง','นับเลขไม่เป็นเหรอ'],15:['หนูเก้าขวบค่ะ',f'พรุ่งนี้ก็{O}ยี่สิบ'],16:['สองมือจับกัน','สามขั้นขึ้นบันได','สี่ดาวไกล',f'{V}ห้าใครหายไป'],17:[f'{V}มีคนลบมันออกไป'],18:['ผู้กล้าอัลเดน!'],19:['นาย...',f'{O}ชื่ออะไร'],20:['เรนครับ','คนแบกของ'],21:['ทีมฉันขาด\\Nคนแบกของพอดี...',f'{RD}ไม่รับก็ได้นะ'],22:['รับครับ'],23:[f'{RD}เจอตัวแล้ว']}
TH=dict(hatcu=[(.5,2.75,'หัวลืมไปแล้ว','{O}แต่มือเธอยังจำได้')],place=[(.7,3.05,'ไม่เป็นไรครับลุง','{O}ผมจำแทนเอง')],hush=[(1.45,3.1,'ทั้งโถงเงียบ','{O}เพราะเลขตัวเดียว')],board=[(.35,2.6,'ทุกใบ','{O}ข้ามเลขเดียวกันหมด')],clock=[(1.30,2.65,'เมืองนี้','{V}ไม่มีเลขหนึ่ง')],cupfall=[(1.08,2.47,'เขาเห็นหน้าผม','{O}แล้วทำถ้วยหลุดมือ')],stare=[(.3,2.4,'เขามองเลขของผม','{V}นานเกินไป')],dejavu=[(.25,2.6,'ประโยคนี้...','{RD}ผมเคยได้ยิน')],sleeve=[(.7,2.85,'ทุกคนยิ้ม','{O}ยกเว้นมิล่า')])
i=src.index('def segs(');exec(src[i:src.index("MV=dict(")].replace('../v9/vf/','vf/'))
PS=dict(slip2='{\\an5\\pos(540,372)}')   # the slip fills the lower half: caption goes on the dark hair
MV=dict(turn=40,bowls=40,card=0,look=60,found=60)
for e in E:
    for k,t0 in e[2]:
        b=segs(k,len(C[k]))
        for i,x in enumerate(C[k]):s+=f'Dialogue: 0,{tm(ST[e[0]]+t0+b[i])},{tm(max(ST[e[0]]+t0+b[i+1]-(.02 if i<len(C[k])-1 else 0),ST[e[0]]+t0+b[i]+(.9 if len(C[k])==1 else .3)))},a,,0,0,{MV.get(e[0],0)},,{PS.get(e[0],'')}{{\\fad(50,60)\\fscx90\\fscy90\\t(0,110,\\fscx100\\fscy100)}}{x}\n'
TP=dict(hatcu='{\\an5\\pos(540,262)}',board='{\\an5\\pos(540,238)}',cupfall='{\\an5\\pos(720,1120)}')   # the lower part is the hat / the notices: these thoughts go on the empty wall above
for i_,L in TH.items():
    for a,b,*x in L:s+=f'Dialogue: 0,{tm(ST[i_]+a)},{tm(ST[i_]+b)},t,,0,0,{MV.get(i_,0)},,{TP.get(i_,"")}{{\\fad(140,120)}}'+'\\N'.join(x).replace('{O}',O).replace('{RD}',RD).replace('{V}',V)+'\n'
open('cap.ass','w').write(s);print(s.count('Dialogue'),'caption lines')
