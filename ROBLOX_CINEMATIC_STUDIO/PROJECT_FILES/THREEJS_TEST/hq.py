import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/v9');import film9,film7
_o=film7.setup
def su(*a):
    s=_o(*a);c=s.cycles;c.adaptive_threshold=.03;c.max_bounces=6;c.diffuse_bounces=3;c.denoising_prefilter='ACCURATE';c.denoising_quality='HIGH';s.render.image_settings.quality=97;return s
film7.setup=su
w,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
for a in sys.argv[4:]:
    i,q=a.split(':');film7.run(i,[round(film9.DUR[i]*12*float(q))],w,spp,1,'/tmp/claude-0/s/924393148190/scratchpad/v12/'+out+'/%s_%03d.jpg',0)
