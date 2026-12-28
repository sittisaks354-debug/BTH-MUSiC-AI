import sys,film9,film7;from edl9 import *
o=film7.setup
def su(*a):
    s=o(*a);s.render.use_persistent_data=True;return s
_L=film9.look
def _lk(*a,**k):
    r=_L(*a,**k);import rig;rig.CAM.data.clip_start=1.6;return r
film9.look=_lk
film7.setup=su;s,r,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);film7.RATE=r
film7.run(s,range(a,b+1),468,5,1,film9.Y+('fr30' if r==30 else 'fr')+'/%s_%03d.exr')
