"""ตัดคลิปสั้น ~20-28 วิ จาก duo_full / duo_full2 (2 มุก/คลิป) + ปกตัวหนังสือใหญ่ 0.4 วิแรก"""
import json, importlib.util, subprocess, os
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '../../..'))
SH = [  # (id, src, bit indices (1-based, 13=bonus), tag, lines)
 ('dq1', 'duo_full', [1, 2], 'คำถามกวนๆ 🤬', ['เลิกงาน =', 'เลิกกับงาน?!']),
 ('dq2', 'duo_full', [3, 4], 'คำถามกวนๆ 🤬', ['ลาป่วยแล้ว', 'ป่วยไม่ยอมลา!']),
 ('dq3', 'duo_full', [5, 6], 'คำถามกวนๆ 🤬', ['ประชุม ย่อมาจาก', 'อะไร?!']),
 ('dq4', 'duo_full', [7, 8], 'คำถามกวนๆ 🤬', ['ถามแบบนี้', 'เพื่อนระเบิด!']),
 ('dq5', 'duo_full', [9, 10], 'คำถามกวนๆ 🤬', ['งานด่วน =', 'รถด่วน?!']),
 ('dq6', 'duo_full', [11, 12, 13], 'คำถามกวนๆ 🤬', ['ถามจน', 'เพื่อนเดินหนี!']),
 ('dq7', 'duo_full2', [1, 2], 'คำถามกวนๆ ภาค 2', ['สะดวกซื้อ', 'แต่ไม่สะดวกจ่าย!']),
 ('dq8', 'duo_full2', [3, 4], 'คำถามกวนๆ ภาค 2', ['ตั้งปลุกไว้', 'แต่ไม่ตั้งใจตื่น!']),
 ('dq9', 'duo_full2', [5, 6], 'คำถามกวนๆ ภาค 2', ['ไลน์กลุ่ม', 'ครอบครัว 🤣']),
 ('dq10', 'duo_full2', [7, 8], 'คำถามกวนๆ ภาค 2', ['ข้าวผัด', 'ไม่ใส่ผัก?!']),
 ('dq11', 'duo_full2', [9, 10], 'คำถามกวนๆ ภาค 2', ['เปิดแอร์', '250 องศา?!']),
 ('dq12', 'duo_full2', [11, 12, 13], 'คำถามกวนๆ ภาค 2', ['พลอยถามกลับ', 'ต้นไปไม่เป็น!']),
]
def bits(n):
    s = importlib.util.spec_from_file_location('e', f'{ROOT}/episodes/{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    tl = json.load(open(f'{ROOT}/revideo/src/timelines/{n}.json')); cuts = json.load(open(f'{ROOT}/revideo/src/timelines/{n}_cuts.json'))
    sh = tl['shots']; out = []; i = 0
    for _, lines in m.BITS:
        a = i; i += len(lines)
        out.append((sh[a]['start'], sh[i]['start'] if i < len(sh) else tl['total'],
                    [sh[k]['start'] + 0.35 for k in range(a, i) if cuts[k].get('cam') == 'PP']))
    return out
B = {n: bits(n) for n in ('duo_full', 'duo_full2')}
items = []
for sid, src, ix, tag, lines in SH:
    b = B[src]; st = b[ix[0]][0]; en = b[ix[-1]][1] + 0.3
    rage = (b[ix[0]][2] or b[ix[-1]][2] or [st + 3])[0]
    v = f'{ROOT}/output/{src}_revideo_9x16.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(rage), '-i', v, '-frames:v', '1', f'{R}/bg_{sid}.png'], check=True)
    items.append({'bg': f'{R}/bg_{sid}.png', 'tag': tag, 'lines': lines, 'pos': 'bottom', 'out': f'{R}/cover_{sid}.png', '_sid': sid, '_v': v, '_st': st, '_en': en})
json.dump(items, open(f'{R}/items.json', 'w'), ensure_ascii=False)
subprocess.run(['node', f'{ROOT}/output/covers/cover.js', f'{R}/items.json'], check=True, cwd=f'{ROOT}/output/covers')
for it in items:
    o = f"{R}/short_{it['_sid']}.mp4"
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f"{it['_st']:.3f}", '-to', f"{it['_en']:.3f}", '-i', it['_v'], '-i', it['out'],
        '-filter_complex', "[1:v]scale=1080:1920[c];[0:v][c]overlay=0:0:enable='lt(t,0.4)',fade=t=out:st=%.2f:d=0.25" % (it['_en'] - it['_st'] - 0.25),
        '-af', 'afade=t=out:st=%.2f:d=0.25' % (it['_en'] - it['_st'] - 0.25),
        '-c:v', 'libx264', '-crf', '20', '-maxrate', '6M', '-bufsize', '8M', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', o], check=True)
    print(it['_sid'], round(it['_en'] - it['_st'], 1), round(os.path.getsize(o) / 1e6, 1), 'MB')
