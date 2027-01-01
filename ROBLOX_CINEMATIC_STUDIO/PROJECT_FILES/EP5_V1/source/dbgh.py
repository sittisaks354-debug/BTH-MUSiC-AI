import sys;from s5d import *;from s5d import V,W;import eng,perf
import s5d
orig=s5d.handset;keep={}
def hs():
    r=orig();keep['r']=r;return r
s5d.handset=hs;f=s5d.squeeze() if not hasattr(eng,'SHOTS') else eng.SHOTS['squeeze']
f=f[0] if isinstance(f,tuple) else f
try:g=f()
except TypeError:g=f
import bpy
def dummy(q):film.NOW=q
try:eng.render('squeeze',[15],'/dev/shm/e5/st/dbg_%s_%03d.exr',40,1,1,0)
except Exception as e:print('ERR',e)
S,n,P,a,F=keep['r'];v=lambda J,k:tuple(round(x,2) for x in (J[k].matrix_world.translation.x,J[k].matrix_world.translation.z,-J[k].matrix_world.translation.y))
for J,nm in((a,'alden'),(n,'ren')):print('HH',nm,'root',v(J,'root'),'torso',v(J,'torso'),'head',v(J,'head'),'armR',v(J,'armR'),'armRH',v(J,'armRH'),'armL',v(J,'armL'),'armLH',v(J,'armLH'),'scale',J['root'].scale[2])
