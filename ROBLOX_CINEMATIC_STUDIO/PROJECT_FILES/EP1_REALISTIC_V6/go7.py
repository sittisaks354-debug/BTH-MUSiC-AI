import sys;i=int(sys.argv[1]);import film7,os
from edl6 import *
os.makedirs(film7.X+'fr7',exist_ok=True)
for s in('dragon','kan1','kan2'):film7.run(s,range(i,round(DUR[s]*12)+1,4),432,8,1,film7.X+'fr7/%s_%03d.exr')
