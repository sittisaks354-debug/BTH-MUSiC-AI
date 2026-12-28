"""รวมโค้ด Luau จริงและภาพตัวละครเป็นไฟล์ของหน้าเว็บ  python3 pack_web.py sprites_dir luau_web_dir out_dir"""
import sys,os,json,glob,re,cv2,numpy as np,shutil
from PIL import Image
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');SP,LW,O=sys.argv[1:4];os.makedirs(O,exist_ok=True)
src={os.path.relpath(p,G):open(p).read() for p in sorted(glob.glob(G+'/src/shared/**/*.luau',recursive=True)) if not p.endswith('Build.luau')}
json.dump(dict(src=src,play=open(G+'/web/play.lua').read()),open(O+'/game.json','w'),ensure_ascii=False,indent=0)
os.makedirs(O+'/lib',exist_ok=True);[shutil.copy(f,O+'/lib') for f in glob.glob(LW+'/src/lib/*.js')];shutil.copy(LW+'/LICENSE',O+'/luau-web-LICENSE.txt')
s=open(LW+'/src/index.js').read();open(O+'/luau-web.js','w').write(s)
A={}
for who in sorted({os.path.basename(p).split('_')[0] for p in glob.glob(SP+'/CH*.png')}):
    fs=sorted(glob.glob(f'{SP}/{who}_*.png'),key=lambda p:(p.split('_')[1],int(re.findall(r'(\d+)\.png',p)[0])));ims=[Image.open(f).convert('RGBA') for f in fs]
    x0=y0=9999;x1=y1=0
    for im in ims:
        a=np.array(im)[...,3];
        if a.max()<8:continue
        ys,xs=np.where(a>8);x0,y0,x1,y1=min(x0,xs.min()),min(y0,ys.min()),max(x1,xs.max()),max(y1,ys.max())
    w,h=int(x1-x0+3),int(y1-y0+3);n=len(ims);cols=max(1,min(n,4000//w));rows=-(-n//cols);S=Image.new('RGBA',(cols*w,rows*h));m={}
    for i,(f,im) in enumerate(zip(fs,ims)):
        S.paste(im.crop((int(x0)-1,int(y0)-1,int(x0)-1+w,int(y0)-1+h)),(i%cols*w,i//cols*h));k=os.path.basename(f)[len(who)+1:-4].rsplit('_',1)[0];m.setdefault(k,[]).append(i)
    S.save(f'{O}/{who}.webp',quality=86,method=4);A[who]=dict(w=w,h=h,cols=cols,ox=166-int(x0)+1,oy=301-int(y0)+1,sets=m,cell=ims[0].width)
json.dump(A,open(O+'/sprites.json','w'))
for k in('town','hall'):
    if os.path.exists(f'{SP}/bg_{k}.jpg'):shutil.copy(f'{SP}/bg_{k}.jpg',O)
for f in('index.html','play.js'):
    if os.path.exists(f'{G}/web/{f}'):shutil.copy(f'{G}/web/{f}',O)
print({k:os.path.getsize(f'{O}/{k}')//1024 for k in os.listdir(O) if os.path.isfile(f'{O}/{k}')})
