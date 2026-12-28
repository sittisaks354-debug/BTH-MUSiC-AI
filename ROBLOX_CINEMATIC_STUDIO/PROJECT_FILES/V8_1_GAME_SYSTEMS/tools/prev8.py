import cv2,glob,numpy as np,json,os
from PIL import Image,ImageDraw,ImageFont
DB=json.load(open('../g81/db.json'));O='/home/user/BTH-MUSiC-AI/ROBLOX_CINEMATIC_STUDIO/PROJECT_FILES/V8_1_GAME_SYSTEMS/previews/';os.makedirs(O,exist_ok=True)
F=lambda s:ImageFont.truetype('../ai/fonts/KanitX.ttf',s)
def sheet(items,out,cols,w,fs=24):
    im=[(n,Image.open(p).convert('RGB')) for n,p in items if os.path.exists(p)];h=max(int(i.height*w/i.width) for _,i in im);H=h+fs+16;r=-(-len(im)//cols);S=Image.new('RGB',(cols*(w+10)+10,r*(H+8)+10),(24,16,40));d=ImageDraw.Draw(S)
    for k,(n,i) in enumerate(im):x=10+k%cols*(w+10);y=10+k//cols*(H+8);S.paste(i.resize((w,int(i.height*w/i.width)),3),(x,y+fs+12));d.text((x+4,y),n,font=F(fs),fill='#fff4e8')
    S.save(O+out,quality=86);print(out,len(im),S.size)
sheet([(DB['Equipment'][k]['name'],f'g81/{k}.jpg') for k in sorted(DB['Equipment'])],'equipment.jpg',4,420)
sheet([(DB['Weapons'][k]['name'],f"g81/{k}.jpg") for k in sorted(DB['Weapons'])],'weapons.jpg',6,300,20)
o=sorted(DB['Outfits'])
for j in(0,1):sheet([(DB['Characters'][DB['Outfits'][k]['who']]['name']+' '+DB['Outfits'][k]['name'],f'g81/{k}.jpg') for k in o[j*18:(j+1)*18]],f'outfits_{j+1}.jpg',6,320,20)
st=sorted(glob.glob('g81/ST_*.jpg'));L=DB['Styles'].get('List',DB['Styles'])
for j in range(3):sheet([(L[os.path.basename(p)[3:-4]]['name'],p) for p in st[j*9:(j+1)*9]],f'weapon_styles_{j+1}.jpg',1,1500,28)
sheet([(DB['Forms'][k]['name'],f'g81/{k}.jpg') for k in sorted(DB['Forms'])],'forms.jpg',4,420)
