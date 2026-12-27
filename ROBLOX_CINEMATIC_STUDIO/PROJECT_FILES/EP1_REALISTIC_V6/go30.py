import sys;i=int(sys.argv[1]);import film7,os
film7.RATE=30
J=dict(jump=(0,36),kil2=(12,56),open=(2,28),dragon=(0,103))
for s,(a,b) in J.items():film7.run(s,range(a+i,b+1,4),432,8,1,film7.X+'fr30/%s_%03d.exr')
