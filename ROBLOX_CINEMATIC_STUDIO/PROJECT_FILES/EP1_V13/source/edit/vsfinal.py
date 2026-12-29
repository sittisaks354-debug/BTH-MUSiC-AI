"""vsfinal.py new.mp4 outdir : one phone-size page: face, bad guy, title in EP1 realistic, V12 and V13 side by side with Thai labels (only our own films)"""
import sys,subprocess,json,os
S='/tmp/claude-0/s/924393148190/scratchpad/';new,out=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]);os.makedirs(out,exist_ok=True)
F=[('EP1 realistic','ตัวละครดี<br>แต่มืดและนิ่ง',S+'film/EP1_realistic.mp4',(4.,10.,1.)),('V12','สีสดขึ้น แต่หน้า<br>ไม่ใช่คนเดิม',S+'ep60/e1/out/EP1_V12_opening_sample.mp4',(12.5,1.,7.2)),('V13 ใหม่','ตัวละครแบบ realistic<br>แสงและฉากแบบ V12',new,(5.0,1.5,7.3))]
h='';y0=230
for i,(n,s,f,T) in enumerate(F):
    x=18+i*352;h+=f'<div style="position:absolute;left:{x}px;top:22px;width:340px;text-align:center;font:800 50px/1.2 Kanit;color:{"#ffa42e" if i==2 else "#fff"}">{n}</div><div style="position:absolute;left:{x}px;top:96px;width:340px;text-align:center;font:400 32px/1.4 Mitr;color:#d9d4f2">{s}</div>'
    for j,t in enumerate(T):
        p=f'{out}/v{i}{j}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=680:-2:flags=lanczos','-q:v','2',p],check=True);h+=f'<img src="file://{p}" style="position:absolute;left:{x}px;top:{y0+j*566}px;width:340px;height:554px;object-fit:cover;object-position:50% {[34,30,22][j]}%;border-radius:18px;{"outline:5px solid #ffa42e" if i==2 else ""}">'
json.dump([dict(id='V13_เทียบ3เวอร์ชัน',w=1080,h=1940,html=f'<div style="position:absolute;inset:0;background:#12101f"></div>{h}')],open(out+'/i.json','w'))
subprocess.run(['node',S+'ep60/tx/tx.js',out+'/i.json',out],check=True)
