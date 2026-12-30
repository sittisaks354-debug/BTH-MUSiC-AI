import subprocess
from edl import *
O='{\\c&H4DB4FF&}';RD='{\\c&H6262FF&}';V='{\\c&HFFA2C9&}'
C={1:[f'แม่โทรมา...',f'ตอนที่ผม{RD}รับสายไม่ได้แล้ว'],2:['ผมเป็นคนส่งของ',f'ที่{O}ไม่เคยปฏิเสธใคร'],3:[f'นที... {O}กินข้าวหรือยังลูก'],4:['กินแล้วแม่!',f'อิ่มจน{O}พุงจะแตก'],5:['แม่ทำแกงจืดไว้นะ',f'{O}กลับบ้าน{{\\c&HFFFFFF&}}เมื่อไหร่ก็ได้'],6:[f'อีก{O}สี่ร้อยบาท','แม่ก็จะไม่ต้อง\\Nซักผ้าด้วยมืออีก'],7:['เฮ้ยเพื่อน!','มีงานด่วน กล่องเดียว',f'{O}ห้าพันบาท'],8:[f'{O}ห้าพันบาท!','ให้ไปส่งช้างเหรอวะ'],9:[f'แต่นาย{RD}ไม่รับ{{\\c&HFFFFFF&}}ก็ได้นะ'],10:['โรงแรมนี้ร้างมาสิบปี...',f'แล้ว{RD}ใครเปิดไฟ'],11:['มาส่งของครับ!','มีใครอยู่ไหมครับ'],12:['ชื่อผู้รับ...',f'มัน{RD}ชื่อผมนี่'],13:['ของที่สั่ง...',f'{V}มาถึงแล้ว'],14:[f'ผมมีเงิน{O}แปดพันหก','เอาไปเลยครับ...',f'ขอผม{O}กลับบ้าน'],15:['นายไม่ผิดหรอก...',f'นายแค่{RD}ถูกเลือก'],16:[f'แม่... {O}ผมขอโทษนะ'],17:['ตรวจพบวิญญาณ',f'{RD}ไม่พบสกิล','ประเมินมูลค่า...',f'{O}ศูนย์'],18:['ผมแค่อยาก...',f'{O}กลับบ้าน'],19:[f'{O}เรน! {{\\c&HFFFFFF&}}ตื่นได้แล้ว เรน!'],21:[f'{RD}แหวนนั่น...'],20:['เรนเหรอ?',f'{V}เรนคือใคร']}
import numpy as np
def segs(k,n):  # cut the line at its real pauses, falling back to even text shares
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../v9/vf/{k}.wav','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4');D=len(a)/16000;h=160;r=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1));q=r<.012*1.6;L=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]:j+=1
        if j-i>=9 and i>10 and j<len(q)-8:L.append(((j-i),i/100,j/100))
        i=max(j,i+1)
    import re
    c=[len(re.sub(r'\{.*?\}|\\N|[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e .!?]','',x)) for x in C[k]];cu=np.cumsum(c)/sum(c)*D;out=[];used=set()
    for m in cu[:-1]:
        b=[g for g in L if g not in used and abs((g[1]+g[2])/2-m)<.62];g=min(b,key=lambda g:abs((g[1]+g[2])/2-m)-g[0]*.012) if b else None
        if g:used.add(g);out.append(g[2]-.04)
        else:out.append(m)
    return [0]+out+[D+.12]
def tm(t):return f'0:{int(t//60):02d}:{t%60:05.2f}'
s='''[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: a,KanitX,116,&H00FFFFFF,&H00130B0B,&H90000000,-1,8,4,2,40,40,350
Style: t,KanitX,96,&H00FFFFFF,&H00130B0B,&H90000000,-1,7,4,2,40,40,130
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
'''
MV=dict(kan1=150,beg=150,hook=40,sad=90,void3=90,ring0=90,kan2=60,label=60,fall=40,who=105,eye2=60,why=1570,mom1=50,mom2=50,eat=1010)
for e in E:
    for k,t0 in e[2]:
        b=segs(k,len(C[k]))
        for i,x in enumerate(C[k]):s+=f'Dialogue: 0,{tm(ST[e[0]]+t0+b[i])},{tm(ST[e[0]]+t0+b[i+1]-(.02 if i<len(C[k])-1 else 0))},a,,0,0,{MV.get(e[0],0)},,{{\\fad(50,60)\\fscx90\\fscy90\\t(0,110,\\fscx100\\fscy100)}}{x}\n'
for i_,L in TH.items():
    for a,b,*x in L:s+=f'Dialogue: 0,{tm(ST[i_]+a)},{tm(ST[i_]+b)},t,,0,0,{MV.get(i_,0)},,{{\\fad(140,120)}}'+'\\N'.join(x).replace('{O}',O).replace('{R}',RD).replace('{V}',V)+'\n'
open('cap.ass','w').write(s)
