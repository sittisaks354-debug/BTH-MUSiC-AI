"""3D base of the stair-city cast: Ren (same face as Nathi, blue patched tunic), Mila, Bo"""
import sys
from sheet3d import *
import blocky,stair,film7;_o=stair._o
q={k:v for k,v in OUT['nt'].items()};print('nt keys',{k:(hex(v) if isinstance(v,int) and v>999 else v) for k,v in q.items()})
OUT['ren']=dict(k='RN',shirt=0x3f7ac0,trim=0xe9dcbc,pants=0x6e5136,hair=q.get('hair',0x15141a),skin=q.get('skin',0xf0ad7c),shoe=0x6a4528)
if 'style' in q:OUT['ren']['style']=q['style']
OUT['mila']=dict(k='ML',shirt=0x3f9468,trim=0xf2e6c8,pants=0x7a5a3c,hair=0xa8391c,style='bun',skin=0xf4bb92,eye=0x2f9a4a,shoe=0x6a4528)
OUT['bo']=dict(k='BO',shirt=0xe9dfc6,trim=0x7a4f2c,pants=0x5a4632,hair=0xe6e6ea,style='side',skin=0xe8ac80,buttons=4,shoe=0x5a3c26)
for k in('ren','mila','bo'):CAST[k]=k;film7.FN['sh_'+k]=mk(k);film7.DUR['sh_'+k]=1
def su(*a):
    s=_o(*a);s.render.resolution_y=round(a[0]*1024/576);s.render.image_settings.quality=96;s.render.threads_mode='FIXED';s.render.threads=1;return s
film7.setup=su;film7.RATE=24;out=B_+'ep60/v13/b3d/sh'
for k in sys.argv[1:]:
    try:film7.run('sh_'+k,[6],576,12,2,out+'/%s_%03d.jpg',0)
    except Exception:import traceback;print('ERR',k,traceback.format_exc()[-1500:],flush=True)
