import sys;i=int(sys.argv[1]);sys.argv=['x','0','1']
import up9,glob,os
L=[('fr30',p) for s in('jump','kan1','beg') for p in sorted(glob.glob(f'fr30/{s}_*.exr'))]+[('fr',f'fr/void2_0{k}.exr') for k in(31,32,33,34)]
L=[(a,p) for a,p in L if not os.path.exists(p.replace('fr','sr',1).replace('.exr','.jpg'))]
for a,p in L[i::4]:(up9.one30 if a=='fr30' else up9.one)(p)
