import sys,glob;from up6 import *
i=int(sys.argv[1])
for p in sorted(x for x in glob.glob(B+'v8/fr30/*.exr') if 'tmp_' not in os.path.basename(x))[i::4]:one30(p)
