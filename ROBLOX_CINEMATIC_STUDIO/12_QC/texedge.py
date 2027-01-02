"""texedge.py [name part] : painted cards whose picture does not reach the edge (the rest stays pure black in the film)"""
import glob,cv2,os,sys
k=sys.argv[1] if len(sys.argv)>1 else '';n=0
for f in sorted(glob.glob('/tmp/claude-0/s/924393148190/scratchpad/ep0*/tex_*%s*.png'%k)):
    if os.path.basename(f).count('.')>1 or 'tex_sf_' in f:continue
    a=cv2.imread(f);h,w=a.shape[:2];z=(a.max(2)==0);n+=1;c=z.mean(0);r=z.mean(1)
    def run(v):
        i=0
        while i<len(v) and v[i]>.98:i+=1
        return i
    e=(run(c),run(c[::-1]),run(r),run(r[::-1]))
    if max(e)>3:print('BLACK EDGE',os.path.basename(f),(w,h),'left right top bottom',e)
print('TEXEDGE',n,'cards')
