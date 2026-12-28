import subprocess
src=open('../v9/cap9.py').read();a,b=src.split('[Events]')[0],None
src=src.replace('from edl9 import *','from edl8 import *').replace('vf/{k}.wav','../v9/vf/{k}.wav').split("MV=dict")[0];exec(src)
C[15]=[f'นายไม่ผิดหรอก...',f'นายแค่{RD}ถูกเลือก']
for sid,k,t0 in(('city',2,.12),('phone',4,.35),('cave',18,.75),('mila',19,.15),('aldencu',15,.3)):
    g=segs(k,len(C[k]))
    for i,x in enumerate(C[k]):s+=f'Dialogue: 0,{tm(ST[sid]+t0+g[i])},{tm(ST[sid]+t0+g[i+1]-(.02 if i<len(C[k])-1 else 0))},a,,0,0,{dict(aldencu=150,cave=150).get(sid,0)},,{{\\fad(50,60)\\fscx90\\fscy90\\t(0,110,\\fscx100\\fscy100)}}{x}\n'
open('cap8.ass','w').write(s)
