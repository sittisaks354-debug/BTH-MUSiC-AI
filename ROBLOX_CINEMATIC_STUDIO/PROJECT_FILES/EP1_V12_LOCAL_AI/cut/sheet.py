import sys,os
from PIL import Image
L=[f for f in sys.argv[2:] if os.path.exists(f'o/{f}.png')]
h=int(os.environ.get('H','1024'));w=h*9//16;s=Image.new('RGB',(w*max(len(L),1),h))
for i,f in enumerate(L):s.paste(Image.open(f'o/{f}.png').resize((w,h),Image.LANCZOS),(w*i,0))
s.save(sys.argv[1],quality=88);print(L)
