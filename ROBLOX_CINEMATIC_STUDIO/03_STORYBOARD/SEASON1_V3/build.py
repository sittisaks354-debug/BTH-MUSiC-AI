"""build.py : เขียนความยาวที่วัดจากบทจริงลงหัวตอน แล้วสร้าง eps.json (หน้าอ่านบท) กับ SCRIPT_60EP_V3.md (อ่านรวดเดียว)"""
import re,json,os,sys
from check import parse,sec,B
E=parse();mm=lambda s:f"{int(round(s))//60}:{int(round(s))%60:02d}"
L={e['n']:mm(sec(e)) for e in E}
for k in range(1,7):
    f=f'{B}/act{k}.txt';t=open(f,encoding='utf8').read()
    n=re.sub(r'(?m)^(# EP\.(\d+) \| [^|\n]+ \| )\d+:\d\d( \|)',lambda m:m[1]+L[int(m[2])]+m[3],t)
    if n!=t:open(f,'w',encoding='utf8').write(n)
ACT=[(1,'ตีกลับ','นทีตายในงานส่งของที่จ่าหน้าถึงตัวเอง แล้วตื่นในเมืองที่ห้ามมีเลขหนึ่ง'),(2,'กล่องแรก',''),(3,'',''),(4,'',''),(5,'',''),(6,'','')]
bib=open(f'{B}/00_BIBLE.md',encoding='utf8').read()
out=[dict(n=e['n'],t=e['title'],a=e['act'],l=L[e['n']],w=e['w'],s=e['sent'],h=e['hook'],e=e['end'],c=e['clue'],i=[[{'scene':0,'act':1,'hud':2,'say':3}[i['t']]]+([i['place'],i['time'],i['color']] if i['t']=='scene' else [i['x']] if i['t']!='say' else [i['who'],i['how'],i['x']]) for i in e['items']]) for e in E]
d=sys.argv[1] if len(sys.argv)>1 else B
open(f'{d}/eps.json','w',encoding='utf8').write('[\n'+',\n'.join(json.dumps(o,ensure_ascii=False,separators=(',',':')) for o in out)+'\n]')
M=['# เลเวล -0 บทเต็มภาค 1 (V3) EP.1-60','',f"ความยาวเป็นค่าประมาณจากจำนวนคำและจังหวะภาพ รวมประมาณ {sum(sec(e) for e in E)/60:.0f} นาที",'']
for e in out:
    M+=[f"## EP.{e['n']} {e['t']} ({e['l']})",'',f"**ฮุก:** {e['h']}",'']
    for i in e['i']:
        M+=[f"### {i[1]} | {i[2]} | {i[3]}"] if i[0]==0 else [f"*{i[1]}*"] if i[0]==1 else [f"`{i[1]}`"] if i[0]==2 else [f"**{i[1]}**"+(f" ({i[2]})" if i[2] else '')+f": {i[3]}"];M.append('')
    M+=[f"**ทิ้งท้าย:** {e['e']}",'']+([f"เบาะแส: {e['c']}",''] if e['c'] else [])
open(f'{B}/SCRIPT_60EP_V3.md','w',encoding='utf8').write('\n'.join(M))
print(len(out),'ตอน',sum(sec(e) for e in E)/60,'นาที',os.path.getsize(f'{d}/eps.json')//1024,'KB')
