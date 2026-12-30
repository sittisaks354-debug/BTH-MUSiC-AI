import cv2,numpy as np,glob
from dev import dev
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw,ImageFont
F=lambda s:ImageFont.truetype('/tmp/claude-0/s/924393148190/scratchpad/ai/fonts/KanitX.ttf',s)
L=[('slip1',1.05,'ร่างดำยืนตรงหน้า แต่มิล่ามองไม่เห็น'),('slip2',1.0,'ใบส่งของรู้ชื่อจริงของเขา'),('bowls',1.3,'โกดังคนแบกของ: ชามเกินมาใบ'),('tear',1.25,'"ฉันร้องไห้ทำไม"'),('desk',1.05,'โถงกิลด์: เจ๊ปั๊มประทับตรา'),('hush',1.08,'พูดเลขที่ไม่มีอยู่ ทั้งโถงเงียบ'),
 ('nine',1.0,'อมยิ้ม: "พรุ่งนี้ก็ยี่สิบแล้วค่ะ"'),('gap',1.05,'เด็ก ๆ กระโดดข้ามขั้นที่หายไป'),('hero',.95,'ผู้กล้าอัลเดน เลเวล 999'),('cupback',.92,'"นาย... ชื่ออะไร"'),('found',.92,'ทิ้งท้าย: "เจอตัวแล้ว"')]
def one(a):
    n,e,c=a;i=dev(sorted(glob.glob(f'/dev/shm/e2/hd/{n}_*.exr'))[-1],e);i=np.clip(i+(i-cv2.GaussianBlur(i,(0,0),1.1))*.45,0,1);m=float(i.mean());i=(cv2.resize(i,(720,1280),interpolation=cv2.INTER_AREA)*255).astype('u1')
    im=Image.new('RGB',(720,1352),(16,14,24));im.paste(Image.fromarray(i[:,:,::-1]),(0,0));d=ImageDraw.Draw(im);k=L.index(a)+1;s=36;t=f'{k}. {c}'
    while d.textlength(t,font=F(s))>690:s-=1
    d.text((360-d.textlength(t,font=F(s))/2,1290),t,font=F(s),fill=(255,226,150));print(n,round(m,2));return np.array(im)[:,:,::-1]
with P(4) as p:I=list(p.map(one,L))
def sh(o,J):
    J=J+[np.full_like(J[0],16)]*(-len(J)%3);g=np.full((1352,14,3),16,'u1');cv2.imwrite(o,np.vstack([np.hstack([J[i],g,J[i+1],g,J[i+2]]) for i in range(0,len(J),3)]),[1,90])
sh('/dev/shm/e2/EP2_preview_1.jpg',I[:6]);sh('/dev/shm/e2/EP2_preview_2.jpg',I[6:])
