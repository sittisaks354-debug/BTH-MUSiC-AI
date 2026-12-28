import sys,numpy as np
from PIL import Image,ImageFilter
a=Image.open(sys.argv[1]).convert('RGB');x=np.asarray(a)/255.;W=a.width
l=x@[.3,.59,.11];b=Image.fromarray((x*np.clip((l-.62)/.3,0,1)[...,None]*255).astype('uint8'));g=sum(np.asarray(b.filter(ImageFilter.GaussianBlur(W*k)))/255.*m for k,m in((.015,.3),(.05,.32),(.12,.3)))
y=1-(1-x)*(1-np.clip(g*[1,.86,.6],0,1));L=(y@[.3,.59,.11])[...,None];y=L+(y-L)*1.14;Image.fromarray((np.clip(y,0,1)*255).astype('uint8')).save(sys.argv[2],quality=95)