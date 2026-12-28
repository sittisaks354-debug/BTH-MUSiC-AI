"""เขียนเอกสาร V8_1_*.md จากข้อมูลจริง: python3 gen_docs.py db.json tests_dir out_dir   (ห้ามแก้ตารางในเอกสารด้วยมือ)"""
import json,sys,re,glob,os
D=json.load(open(sys.argv[1]));TD=sys.argv[2];O=sys.argv[3]
W,E_,Ou,Sk,El,Cl,St,Fm,It,En,Bo,Sty=[D[k] for k in('Weapons','Equipment','Outfits','Skills','Elements','Classes','Status','Forms','Items','Enemies','Bosses','Styles')]
P=D['Progression'];U=D['UI'];Ch=D['Characters'];Q=D['Quests'];FX=D['Effects'];AU=D['Audio']
RAR=P['Rarity'];hx=lambda n:'#%06X'%n
ELN=lambda e:El[e]['name'] if e in El else '-'
GR=dict(melee='ระยะใกล้',ranged='ระยะไกล',fantasy='แฟนตาซี',tech='เทคโนโลยี')
def who(i):return Ch[i]['name'] if i in Ch else (Cl[i]['name'] if i in Cl else (W[i]['name'] if i in W else i))
def nm(i):
    for d in(W,E_,Ou,It,Sk,Bo,En,St,Q['List'],Q['Places'],Ch):
        if i in d:return d[i] if isinstance(d[i],str) else d[i]['name']
    return i
def tb(h,rows):return '| '+' | '.join(h)+' |\n|'+'---|'*len(h)+'\n'+'\n'.join('| '+' | '.join(str(c).replace('|','/').replace('\n',' ') for c in r)+' |' for r in rows)+'\n'
def tests(*n):
    out=[]
    for k in n:
        for l in open(f'{TD}/{k}.txt'):
            if l[:4] in('PASS','FAIL'):out.append(l.rstrip()[:330])
    return out
def ev(name,keys):
    r=[l for l in tests(*name) if any(k in l for k in keys)]
    return '\n## หลักฐานทดสอบ\n\n'+'\n'.join('- '+l for l in r)+'\n'
def doc(n,title,body):
    open(f'{O}/V8_1_{n}.md','w').write(f'# {title}\n\n> สร้างจากข้อมูลใน `src/shared` ด้วย `tools/gen_docs.py` ตัวเลขทุกค่าตรงกับที่โค้ดใช้\n\n{body}')
def give(d):return ' + '.join(f'{nm(k)} x{v}' for k,v in (d or {}).items()) or '-'
def unl(u):
    if not isinstance(u,dict):return u or '-'
    return ' '.join({'level':'เลเวล %s','quest':'ภารกิจ %s','boss':'ชนะ %s','craft':'สร้าง: %s','start':'เริ่มต้น'}.get(k,k+' %s')%((give(v) if k=='craft' else nm(str(v))),) if k!='start' else 'มีตั้งแต่แรก' for k,v in u.items())
SL=dict(head='ศีรษะ',face='ใบหน้า',eyes='ตา',ears='หู',neck='คอ',hands='มือ',arms='แขน',waist='เอว',back='หลัง',cloak='ไหล่',feet='เท้า',trinket='ของติดตัว',comm='สื่อสาร',tech='เทคโนโลยี',magic='เวท',guard='ป้องกัน')
def stt(s):return ', '.join(f'{k} +{v:g}' if v>=1 or k in('def','bag') else f'{k} +{v*100:g}%' for k,v in (s or {}).items()) or '-'
doc('EQUIPMENT_SYSTEM','V8.1 ระบบอุปกรณ์',f'''อุปกรณ์ {len(E_)} ชิ้น ครอบคลุม {len({e['kind'] for e in E_.values()})} ประเภท ภาพทุกชิ้นบนตัวละคร: `previews/equipment.jpg`

{tb(['ID','ชื่อ','ประเภท','ช่อง','วัสดุ','ความหายาก','โบนัส','ผล','ท่าใช้','ชนกับ'],[(i,e['name'],e['kind'],SL.get(e['slot'],e['slot']),e['material'],RAR[e['rarity']-1],stt(e.get('stats')),e['effect'],e['use'],', '.join(e['blocks']) if e['blocks'] else '-') for i,e in sorted(E_.items())])}
## กติกา
- โมเดลเป็นรายการชิ้นส่วน เชื่อมกับข้อต่อเดียวกันทั้ง Blender (`gear8.py`) และ Roblox (`Systems/Build.luau`)
- หยิบ `take` → สวม → ใช้ (`touch lift push hold` ฯลฯ) → ถอด `stow` ท่าอยู่ใน `Animations.Uses`
- ช่องละหนึ่งชิ้น ชิ้นที่กินพื้นที่เดียวกันใส่พร้อมกันไม่ได้ เช่นเป้กับผ้าคลุม
- อุปกรณ์แก้ค่า DNA ไม่ได้ (`Loadout.identity` ตรวจทุกครั้ง)
- โบนัสรวมทุกชิ้นไม่เกินเพดานใน `Progression.Cap`: {stt(P['Cap'])}
'''+ev(['data','systems','build'],['อุปกรณ์','เป้','ข้อต่อปลาย','ซ้อน','เพดาน']))
def mv(m):return f"{m['anim']} {m['startup']:g}/{m['active']:g}/{m['recovery']:g} วิ ระยะ {m['range']:g} มุม {m['arc']:g}° x{m['mult']:.2f}"
dps=dict()
doc('WEAPON_DATABASE','V8.1 ฐานข้อมูลอาวุธ',f'''อาวุธ {len(W)} ชิ้น รูปแบบการต่อสู้ {len(Sty)} แบบ ภาพโมเดล: `previews/weapons.jpg` ภาพท่า: `previews/weapon_styles_*.jpg`

## อาวุธ
{tb(['ID','ชื่อ','หมวด','แบบต่อสู้','เจ้าของ','รูปลักษณ์','ยาว','วัสดุ','สี','ความหายาก','ธาตุ','ความสามารถ','VFX','SFX','วิธีใช้','ปลดล็อก'],[(i,w['name'],GR[w['group']],Sty[w['style']]['name'],who(w['owner']) if w.get('owner') else '-',w['look'],f"{w['size']:g}",w['material'],' '.join(hx(c) for c in w['colors']),RAR[w['rarity']-1],ELN(w.get('element')),Sk[w['skill']]['name'] if w.get('skill') else '-',w['vfx'],w['sfx'],w['use'],unl(w['unlock'])) for i,w in sorted(W.items())])}
## ท่าของแต่ละแบบ
เวลาเป็น เริ่ม/ปะทะ/ฟื้นตัว ดาเมจคำนวณจากเวลาและระยะ ไม่ได้พิมพ์มือ จึงไม่มีอาวุธที่ช้ากว่าแต่แรงเท่าเดิม

{tb(['แบบ','ความรู้สึก','คอมโบเบา','หนัก','พิเศษ','สวน','หลบ','บล็อกเหลือ','ช่องปัดป้อง'],[(s['name'],s['feel'],'<br>'.join(mv(m) for m in s['light']),mv(s['heavy']),mv(s['special']),mv(s['counter']),s['dodge'],f"{s['block']*100:.0f}%",f"{s['parry']:g} วิ") for k,s in sorted(Sty.items())])}
ทุกแบบมีคลิปครบ 13 ชนิด: Draw Equip Unequip Idle Attack Heavy Combo Block Parry Dodge Special Impact Recovery
'''+ev(['data','combat','build'],['ท่าเหมือน','ดาบทุก','13 ชนิด','ข้อต่อครบ','อาวุธทุก','ปลายดาบ','ชิ้นส่วน']))
doc('OUTFIT_DATABASE','V8.1 ฐานข้อมูลชุด',f'''ชุด {len(Ou)} ชุด ครอบคลุม {len({o['kind'] for o in Ou.values()})} ประเภท ภาพหน้า-หลังทุกชุด: `previews/outfits_*.jpg`

{tb(['ID','ตัวละคร','ชื่อ','ประเภท','สีหลัก','สีรอง','วัสดุ','ด้านหน้า','ด้านหลัง','เครื่องประดับ','ใช้เมื่อ'],[(i,who(o['who']),o['name'],o['kind'],hx(o['main']),hx(o['second']),o['material'],o['front'],o['back'],', '.join(o['accessories']) if o['accessories'] else '-',o['when']) for i,o in sorted(Ou.items())])}
## กติกา
- ชุดเปลี่ยนได้เฉพาะ เสื้อ กางเกง รองเท้า ถุงมือ เครื่องแต่งกาย ผ้าคลุม แตะหน้า ผม สัดส่วน ท่าเดินไม่ได้ ถ้าข้อมูลชุดแอบแก้ ระบบหยุดทันที
- ทุกชุดใช้กับท่า idle walk run combat sit ได้ เพราะใช้โครงข้อต่อเดียวกัน
- `Loadout.scenes` ตรวจลำดับฉาก เปลี่ยนชุดในตอนเดียวกันโดยไม่มีเหตุผลจะถูกรายงาน
- ชุดคือ Preset ของตัวละคร เลือกจากหน้า "ชุด" ใน UI
'''+ev(['data','systems'],['ชุด','ตัวตน']))
sk=lambda f:[(i,s['name'],who(s['owner']),s['level'],ELN(s.get('element')),f"{s['power']:g}",f"{s['range']:g}",f"{s['cooldown']:g}",s['focus'] or (f"เกจ {s['meter']}" if s['meter'] else '-'),', '.join(St[k]['name'] for k in s['status']) if s['status'] else '-',s['desc'],s['cond'],s['limit'],s['anim'],s['vfx'],s['sfx']) for i,s in sorted(Sk.items()) if f(s)]
H=['ID','ชื่อ','เจ้าของ','เลเวล','ธาตุ','แรง','ระยะ','คูลดาวน์','ใช้','สถานะ','คำอธิบาย','เงื่อนไข','ข้อจำกัด','ท่า','VFX','SFX']
KN=dict(passive='ติดตัว',active='กดใช้',ultimate='ไม้ตาย',special='พิเศษ')
doc('SKILL_DATABASE','V8.1 ฐานข้อมูลสกิล',f'''สกิล {len(Sk)} แบบ คูลดาวน์และค่าใช้จ่ายคำนวณจากมูลค่าของผล ไม่ได้ตั้งเอง

'''+''.join(f"## {KN[k]}\n{tb(H,sk(lambda s,k=k:s['kind']==k))}\n" for k in KN)+f'''## ผังสกิล
- ต่อสายละ ติดตัว → กดใช้ → พิเศษ → ไม้ตาย ต้องเรียนขั้นก่อนหน้าและถึงเลเวล ข้ามไม่ได้
- 1 แต้มต่อเลเวล สกิลสูงสุดขั้น {P['SkillMax']} แรงขึ้นขั้นละ {P['SkillPerLevel']*100:g}%
'''+ev(['combat','systems'],['สกิล','ผัง','ลำดับ','ใบ้']))
ids=list(El)
def mul(a,b):return '1.25' if b in El[a]['beats'] else '0.8' if a in El[b]['beats'] else '1'
doc('ELEMENTAL_SYSTEM','V8.1 ระบบธาตุ',f'''12 ธาตุ ทุกธาตุชนะ 2 แพ้ 2 คูณ 1.25 เมื่อชนะ 0.8 เมื่อแพ้ จึงไม่มีธาตุที่ดีที่สุด

{tb(['ธาตุ','สี','ท่าโจมตี','การป้องกัน','สถานะ','ชนะเพราะ','ข้อดี','ข้อเสีย','VFX','SFX'],[(e['name'],hx(e['color']),e['attack'],e['guard'],St[e['status']]['name'] if e.get('status') in St else '-','<br>'.join(f"{El[b]['name']}: {t}" for b,t in e['beats'].items()),e['pro'],e['con'],e['vfx'],e['sfx']) for e in El.values()])}
## ตารางคูณ (แถว = ผู้โจมตี)
{tb(['']+[El[i]['name'] for i in ids],[[El[a]['name']]+[mul(a,b) for b in ids] for a in ids])}'''+ev(['data','combat'],['ธาตุ','ไฟกับ']))
doc('CHARACTER_CLASS','V8.1 สายตัวละคร',f'''ทุกสายมีแต้มรวมเท่ากัน 110 แต้ม: พลังชีวิต/10 + โจมตี×4 + ป้องกัน + ความเร็ว + แรง/5 + พลังใจ/5

{tb(['สาย','บทบาท','ชีวิต','โจมตี','ป้องกัน','เร็ว','แรง','ใจ','แบบอาวุธที่ใช้ได้','สกิลสาย','จุดเด่น','จุดด้อย','ชุด','ท่าทาง'],[(c['name'],c['role'],c['stats']['hp'],c['stats']['atk'],c['stats']['def'],c['stats']['speed'],c['stats']['stamina'],c['stats']['focus'],', '.join(Sty[w]['name'] for w in c['weapons'] if w in Sty),Sk[c['skill']]['name'],c['pro'],c['con'],c['outfit'],c['anim']) for c in Cl.values()])}
## ตัวละครกับสาย
{tb(['ID','ตัวละคร','บทบาท','สาย','อาวุธ','ท่าประจำตัว'],[(i,c['name'],c['role'],Cl[c['class']]['name'],nm(c['weapon']),c['pose']) for i,c in sorted(Ch.items())])}'''+ev(['data','boss'],['110','หลายสาย']))
def cnd(c):
    M=dict(level='เลเวล %s',hpBelow='ชีวิตต่ำกว่า %s',hpAbove='ชีวิตสูงกว่า %s',phase='ช่วงที่ %s',bond='คู่หู %s อยู่ใกล้')
    return ', '.join(M[k]%(f'{v*100:g}%' if k.startswith('hp') else who(v) if k=='bond' else v) for k,v in c.items())
doc('TRANSFORMATION_SYSTEM','V8.1 ระบบแปลงร่าง',f'''{len(Fm)} ร่าง {len({f['kind'] for f in Fm.values()})} แบบ ภาพก่อน-หลัง: `previews/forms.jpg`

{tb(['ID','ตัวละคร','ชื่อ','แบบ','เงื่อนไข','นาน (วิ)','คูลดาวน์','โจมตี','เร็ว','ป้องกัน','ตา','ปลายผม','ออร่า','ผลหลังหมดเวลา','ข้อจำกัด'],[(i,who(f['who']),f['name'],f['kind'],cnd(f['cond']),f['duration'],f['cooldown'],f"x{f['mods']['attack']:g}",f"x{f['mods']['speed']:g}",f"x{f['mods']['defense']:g}",hx(f['eyes']),hx(f['hairTip']),hx(f['aura']),St[f['after']['id']]['name'] if f['after'].get('id') in St else '-',f['limit']) for i,f in sorted(Fm.items())])}
## รักษาตัวตน
เปลี่ยนได้แค่ ชุดร่าง สีตา ปลายผม และออร่า ใบหน้า ทรงผม ส่วนสูง สัดส่วน เหมือนเดิม
'''+ev(['systems','combat'],['ร่าง','ความทรงจำ']))
CAT={}
for i,x in It.items():CAT.setdefault(x['cat'],[]).append(x['name'])
doc('INVENTORY_SYSTEM','V8.1 ระบบกระเป๋า',f'''โค้ด: `Systems/Inventory.luau`

- ความจุ 40 ช่อง เพิ่มได้จากเป้ สูงสุด 60
- ของซ้อนได้: {', '.join(f'{k} ({len(v)})' for k,v in CAT.items())} ส่วนอาวุธ ชุด อุปกรณ์ เป็นชิ้นเดี่ยวมีเลขประจำชิ้น
- ให้ของทุกครั้งต้องมีเลขธุรกรรม เลขเดิมให้ซ้ำไม่ได้ จึงไม่งอกเมื่อเน็ตส่งซ้ำ
- ให้หลายอย่างพร้อมกันแบบได้ทั้งหมดหรือไม่ได้เลย เต็มแล้วของรางวัลไปรอใน "กล่องรับของ" ไม่หาย
- ตรวจความเข้ากันก่อนสวม: สายอาวุธ เจ้าของชุด ช่องที่ชนกัน
- ค้นหาด้วยชื่อไทย กรองหมวด เรียงตามความหายากหรือชื่อ
- `audit` ตรวจข้อมูลทั้งกระเป๋า เซิร์ฟเวอร์ไม่บันทึกทับถ้าผิด

## ไอเทม
{tb(['ID','ชื่อ','หมวด','ความหายาก','ซ้อน','คำอธิบาย'],[(i,x['name'],x['cat'],RAR[x['rarity']-1],x['maxStack'],x['desc']) for i,x in sorted(It.items())])}'''+ev(['systems'],['ของ','ธุรกรรม','กระเป๋า','สุ่ม','ค้นหา','กรอง','เรียง','จำนวนแปลก','ทิ้ง','กล่อง']))
xp=D['Need'];cum=[0]
for v in xp:cum.append(cum[-1]+v)
doc('PROGRESSION_SYSTEM','V8.1 ระบบเติบโต',f'''- เลเวลสูงสุด {P['MaxLevel']} (ในเรื่องเรนยังโชว์ "-0" เสมอ หน้าโปรไฟล์แยกค่าที่โชว์กับค่าจริง)
- สเตตัสโตเลเวลละ {P['StatPerLevel']*100:g}% ความชำนาญอาวุธสูงสุด {P['MasteryMax']} ขั้น ขั้นละ {P['MasteryPerLevel']*100:g}% ตีบวกสูงสุด +{P['GearMax']} ขั้นละ {P['GearPerLevel']*100:g}%
- เพดานโบนัสรวม: {stt(P['Cap'])}

## ค่าประสบการณ์
{tb(['เลเวล','ต้องใช้ในเลเวลนี้','สะสม'],[(l,xp[l-1],cum[l]) for l in(1,5,10,15,20,30,40,50,59)])}
## ตีบวก
{tb(['ขั้น','วัสดุ'],[(f'+{i+1}',give(c)) for i,c in enumerate(P['GearCost'])])}
## ความสำเร็จ
{tb(['ID','ชื่อ','นับจาก','ครบที่','รางวัล'],[(i,a['name'],a['stat'],a['need'],give(a['reward'])) for i,a in sorted(P['Achievements'].items())])}'''+ev(['systems'],['เลเวล','โบนัส','ความสำเร็จ','ลำดับ']))
doc('COMBAT_SYSTEM','V8.1 ระบบต่อสู้','''โค้ด: `Systems/Combat.luau` ไม่แตะ Roblox API จึงทดสอบนอก Studio ได้

| ระบบ | กติกา |
|---|---|
| ตีเบา / คอมโบ | กดต่อภายใน .9 วิ ได้ท่าถัดไป รับคำสั่งล่วงหน้าได้หลังช่วงปะทะ |
| ตีหนัก | ช้ากว่า แรงกว่า เปลืองแรง 1.8 เท่าของค่าอาวุธ |
| พิเศษ | ท่าเฉพาะอาวุธ คูลดาวน์ 5 วิ |
| บล็อก | รับจากด้านหน้า ดาเมจลดตามอาวุธ แรงหมดแล้วเกราะแตก |
| ปัดป้อง | กดบล็อกพอดีจังหวะ ไม่เสียเลือด อีกฝ่ายมึน .9 วิ กดรัวไม่ได้ช่องใหม่ภายใน .6 วิ กระสุนปัดไม่ได้ |
| สวนกลับ | หลังปัดป้อง กดตีหนักภายใน .9 วิ หรือตีตอนอีกฝ่ายง้าง แรง 1.5 เท่า |
| หลบ | ไม่โดนตี .26 วิ ใช้แรง 22 คูลดาวน์ .75 วิ ท่าหลบต่างกันตามอาวุธ |
| มึน / กระเด็น | ติดซ้ำเวลาลดครึ่ง ครั้งที่สามไม่ติด |
| เกราะบอส | ตีจนหมดแล้วล้ม 2.2 วิ |
| ไม้ตาย | ใช้เกจ 100 เต็มจากการสู้ |

ดาเมจ = โจมตี × ตัวคูณท่า × สถานะ/ร่าง × ธาตุ × 100/(100+ป้องกัน)

## เซิร์ฟเวอร์เป็นคนตัดสิน
- ผู้เล่นส่งได้แค่ชื่อการกระทำกับรหัสเดียว ไม่มีช่องให้ส่งดาเมจ ตำแหน่ง หรือจำนวน
- จำกัด 14 คำขอต่อวินาที ตำแหน่งอ่านจากเซิร์ฟเวอร์ วาร์ปถูกดึงกลับ เปลี่ยนของระหว่างสู้ไม่ได้
'''+ev(['combat','server'],['ตี','บล็อก','ปัด','สวน','หลบ','คอมโบ','แรง','โกง','จำกัด','วาร์ป','กลางการ','ระยะ','ดาเมจ']))
doc('STATUS_EFFECTS','V8.1 สถานะผิดปกติ',f'''{tb(['ID','ชื่อ','ชนิด','นาน (วิ)','ซ้อน','เกิดเมื่อ','ผล','ล้างด้วย','ไอคอน'],[(i,s['name'],dict(buff='ช่วย',debuff='เสีย',control='คุม').get(s['kind'],s['kind']),s['duration'],s['maxStack'],s['when'],s['out'],', '.join(St[c]['name'] for c in s['clearedBy']) if s.get('clearedBy') else '-',s['icon']) for i,s in sorted(St.items())])}
'''+ev(['combat'],['สถานะ','มึน','ไฟกับ','ใบ้']))
doc('UI_UX_SYSTEM','V8.1 หน้าจอ',f'''โค้ด: `src/client/Main.client.luau` สร้างหน้าจอจากข้อมูล `Data/UI.luau`

{tb(['ID','หน้า','เข้าจาก'],[(s['id'],s['name'],'แถบเมนู' if s['tab'] else 'หน้าอื่น') for s in U['Screens']])}
- เปิด {U['Motion']['open']} วิ ปิด {U['Motion']['close']} วิ ปุ่มยุบตอบสนอง {U['Motion']['press']} วิ
- เมนูขึ้นจากล่าง 62% ของจอ และเปิดไม่ได้ระหว่างต่อสู้
- ปุ่มสัมผัสเล็กสุด {U['Theme']['minTouch']} จุด โซนกลางบน (กว้าง {U['Safe']['x0']}–{U['Safe']['x1']} สูง {U['Safe']['y0']}–{U['Safe']['y1']}) ห้ามมีปุ่ม เพื่อไม่บังตัวละคร
- แถบสีแยกชีวิต แรง ใจ เกจ และชื่อท่าบอสพร้อมคำตอบ เช่น "กลิ้งหลบแล้วสวน"

## ปุ่ม
{tb(['การกระทำ','มือถือ (x, y ของจอ)','คอมพิวเตอร์'],[(k,f"{U['Touch'][k]['x']:g}, {U['Touch'][k]['y']:g}" if k in U['Touch'] else '-',v) for k,v in U['Keys'].items()])}
ยังไม่ได้ดูหน้าตาจริงใน Roblox Studio หรือบนมือถือจริง'''+ev(['client','data'],['หน้าจอ','ปุ่ม','เมนู','ผัง','โซน','ผู้เล่น']))
VB=dict(defeat='ชนะ',collect='เก็บ',reach='ไปที่',talk='คุย',protect='ปกป้อง',escort='พาไป',give='ให้')
doc('QUEST_WORLD_SYSTEM','V8.1 ภารกิจและโลกที่มีชีวิต',f'''{tb(['ID','ชื่อ','แบบ','ตอน','ผู้ให้','ต้องจบก่อน','ขั้นตอน','รางวัล','XP'],[(i,q['name'],q['kind'],q['episode'],who(q['giver']) if q.get('giver') else '-',nm(q['need']) if q.get('need') else '-','<br>'.join(f"{n+1}. {s['text']}" for n,s in enumerate(q['steps'])),give(q.get('reward')),q['xp']) for i,q in sorted(Q['List'].items(),key=lambda x:x[1]['episode'])])}
## ชาวเมืองทำอะไรตอนไหน
{tb(['ใคร','ตาราง'],[(who(i),'<br>'.join(f"{int(h):02d}:00 {nm(v[0])}: {v[1]}" for h,v in sorted(s.items(),key=lambda x:int(x[0])))) for i,s in sorted(Q['Schedule'].items())])}
ตาราง NPC มีข้อมูลและฟังก์ชันแล้ว แต่ยังไม่มีแผนที่และตัว NPC เดินจริงใน Studio'''+ev(['systems'],['ภารกิจ','NPC']))
def at(a):return f"{a['name']} (เตือน {a['startup']:g} วิ ระยะ {a['range']:g})"+(f" → {a['answer']}" if a.get('answer') else '')
doc('BOSS_ENEMY_SYSTEM','V8.1 ศัตรูและบอส',f'''ทุกท่าเตือนอย่างน้อย .55 วิ และมีช่องให้สวน ลำดับท่าตายตัว จึงเรียนรู้ได้ ไม่ใช่แค่เพิ่มเลือด

## ศัตรู
{tb(['ID','ชื่อ','ระดับ','หน้าตา','ธาตุ','ชีวิต','โจมตี','พฤติกรรม','ท่า','จุดอ่อน','ของตก'],[(i,e['name'],e['tier'],e['look'],ELN(e.get('element')),e['stats']['hp'],e['stats']['atk'],e['behavior'],'<br>'.join(at(a) for a in e['attacks']),e['weak'],', '.join(f"{nm(k)} {v*100:g}%" for k,v in e['drop'].items())) for i,e in sorted(En.items())])}
## บอส
'''+''.join(f"### {b['name']} ({b['tier']})\n{b['look']} ธาตุ{ELN(b.get('element'))} ชีวิต {b['stats']['hp']} จุดอ่อน: {b['weak']}\n\n{b['behavior']}\n\n"+tb(['ช่วง','เลือดเหลือ','ท่าและคำตอบ'],[(n+1,f"{p['at']*100:g}%",'<br>'.join(at(a) for a in p['attacks'])) for n,p in enumerate(b['phases'])])+'\n' for i,b in sorted(Bo.items(),key=lambda x:x[1]['xp']))+'รูปร่างศัตรูทั่วไปและผู้เฝ้าก้นเหวเป็นคำบรรยาย ยังไม่ได้ทำโมเดล 3 มิติ\n'+ev(['boss','data'],['วิ เหลือ','ศัตรู','บอส','หลายสาย']))
print('docs ok')
