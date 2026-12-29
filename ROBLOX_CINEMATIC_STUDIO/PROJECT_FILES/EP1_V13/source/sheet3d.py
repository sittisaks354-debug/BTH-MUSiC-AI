"""front and three-quarter studio view of every character: base picture for the finished character sheets"""
import sys
from stair import *
import film7,stair;_o=stair._o;_rm=stair._rm
CAST=dict(aunt='aunt',cust='cust',gran='gran',girl='girl',mom='mom',kan='kan',nt='nt',kil=None)
def mk(k):
    def g():
        wetness(0);env('unfinished_office',.9,1.0,cam=0);bg=_rm('bgs',0xd4d6d8,.9);tb(30,.1,30,bg,0,-.05,0,0);tb(30,20,.1,bg,0,9,-7,0);J=film9.killer9() if k=='kil' else person(OUT[CAST[k]])
        if k=='kil':hide(J['smile'])
        rl((-3.5,5.5,6.5),(0,2,0),620,(1,1,1),3.5);rl((5,3,4),(0,2,0),210,(1,1,1),3);rl((0,6,-4),(0,2.6,0),260,(1,1,1),2)
        def f(t,u):
            if k=='kil':pos(J['root'],0,0,0);rot(J['root'],0,-.35,0);look((0,1.75,8.6),(0,1.72,0),31,0,f=None);return
            use(J,0,0,0,-.35);pose(J,armL=(0,0,.06),armR=(0,0,-.06));fc(J,smile=1.0 if k in('aunt','mom','girl','kan','gran') else (-.6 if k=='cust' else .3),brow=.7 if k=='cust' else -.1,eye=1,nob=1);look((0,1.85,8.2),(0,1.72,0),28,0,f=None)
        return f
    return g
for k in CAST:film7.FN['sh_'+k]=mk(k);film7.DUR['sh_'+k]=1
if __name__=='__main__':
    def su(*a):
        s=_o(*a);s.render.resolution_y=round(a[0]*1024/576);s.render.image_settings.quality=96;return s
    film7.setup=su;film7.RATE=24;out=B_+'ep60/v13/b3d/sh';os.makedirs(out,exist_ok=True)
    for k in sys.argv[1:] or CAST:
        try:film7.run('sh_'+k,[6],576,12,2,out+'/%s_%03d.jpg',0)
        except Exception:import traceback;print('ERR',k,traceback.format_exc()[-1200:],flush=True)
