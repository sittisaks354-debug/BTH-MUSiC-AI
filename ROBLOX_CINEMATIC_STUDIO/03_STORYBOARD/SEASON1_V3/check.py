# check.py : ตรวจบททั้ง 60 ตอนตามกฎในคัมภีร์ (คำต้องห้าม ความยาว ความต่อเนื่อง) ใช้: python3 check.py [-v]
import re,sys,os,json
B=os.path.dirname(os.path.abspath(__file__));V='-v' in sys.argv
FREE=('นที','เรน','กันต์','อัลเดน','แม่มะลิ','น้องถึง','แม่ของหนึ่ง','หนึ่ง','แม่ในภาพลวง','เสียงแม่','เสียงระบบ','ลูกค้า','คุณป้า','ลุงร้านชำ','หมอ','คนเก็บ')
BAD=re.compile(r'(?<!ยี่)(?<!สาม)(?<!สี่)(?<!ห้า)(?<!หก)(?<!เจ็ด)(?<!แปด)(?<!เก้า)(?<!สอง)(หนึ่ง|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน|เอ็ด)')
OK=('เรียบร้อย','ผูกพัน','พันแผล','พันผ้า','พันกัน','พันคอ','พันนิ้ว','คำแสน','แสนดี','ร้อยเรียง')
def parse():
    E=[]
    for k in range(1,7):
        for b in re.split(r'\n(?=# EP\.)',open(f'{B}/act{k}.txt',encoding='utf8').read())[1:]:
            L=[l for l in b.split('\n') if l.strip()];h=[x.strip() for x in L[0][2:].split('|')]
            e=dict(n=int(h[0][3:]),title=h[1],len=h[2],w=float(h[3].split()[-1]),sent=int(h[4].split()[-1]),act=k,items=[],hook='',end='',clue='')
            for l in L[1:]:
                if l.startswith('> ฮุก:'):e['hook']=l[6:].strip()
                elif l.startswith('> ทิ้งท้าย:'):e['end']=l[11:].strip()
                elif l.startswith('> เบาะแส:'):e['clue']=l[9:].strip()
                elif l.startswith('['):p=[x.strip() for x in l.strip('[]').split('|')];e['items'].append(dict(t='scene',place=p[0],time=p[1] if len(p)>1 else '',color=p[2] if len(p)>2 else ''))
                elif l.startswith('- '):e['items'].append(dict(t='act',x=l[2:]))
                elif l.startswith('* '):e['items'].append(dict(t='hud',x=l[2:]))
                else:
                    m=re.match(r'^([^:(]+?)\s*(?:\(([^)]*)\))?:\s*(.+)$',l)
                    if not m:print('อ่านไม่ออก EP',e['n'],l);continue
                    e['items'].append(dict(t='say',who=m[1].strip(),how=m[2] or '',x=m[3]))
            E.append(e)
    return E
def sec(e):
    s=6.5
    for i in e['items']:
        if i['t']=='say':s+=len(re.sub(r'[\s.!?,"]','',i['x']))/11.5+.55
        elif i['t']=='act':s+=2.6+min(4.4,len(i['x'])/38)
        elif i['t']=='hud':s+=1.4
        else:s+=.8
    return s+3.5
if __name__=='__main__':
    E=parse();P=0;S=[];last=0
    for e in E:
        for i in e['items']:
            if i['t']!='say' or e['n']>=59 or any(i['who'].startswith(f) for f in FREE):continue
            if e['n']==58:continue
            t=i['x']
            for o in OK:t=t.replace(o,'')
            m=BAD.search(t)
            if m:P+=1;print(f"คำต้องห้าม EP{e['n']} {i['who']}: {i['x']}  <{m[1]}>")
            if re.search(r'1',i['x']):P+=1;print('เลข 1 EP',e['n'],i['x'])
        s=sec(e);S.append(s);D=[i for i in e['items'] if i['t']=='say']
        if not 120<=s<=245:P+=1;print(f"ความยาว EP{e['n']} {e['title']} ประมาณ {s:.0f} วิ (บทพูด {len(D)} ฉาก {sum(i['t']=='act' for i in e['items'])})")
        if not e['hook'] or not e['end']:P+=1;print('ขาดฮุกหรือทิ้งท้าย EP',e['n'])
        if e['sent']<last:P+=1;print('ยอดส่งถอยหลัง EP',e['n'])
        last=e['sent']
        for i in D:
            if len(i['x'])>95:P+=1;print(f"ประโยคยาว EP{e['n']} {i['who']} {len(i['x'])} ตัว: {i['x']}")
    if [e['n'] for e in E]!=list(range(1,len(E)+1)):P+=1;print('เลขตอนไม่เรียง')
    print(f"{len(E)} ตอน | บทพูด {sum(sum(i['t']=='say' for i in e['items']) for e in E)} ประโยค | รวมประมาณ {sum(S)/60:.0f} นาที | เฉลี่ย {sum(S)/len(S):.0f} วิ | ปัญหา {P}")
