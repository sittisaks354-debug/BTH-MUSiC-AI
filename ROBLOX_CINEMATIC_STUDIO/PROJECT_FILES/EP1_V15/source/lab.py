"""re-renders only the parcel label of finished frames (the name must stay secret until the roof)"""
import sys,os
import shots as SM
from shots import *
import eng,cv2 as cvx,numpy as npx
from dev import dev as develop
from bpy_extras.object_utils import world_to_camera_view as w2c
import edl as EDX
EX=dict(kan1=1.1,kan2=1.0,jump=1.15,door=1.25)
sid=sys.argv[1];a,b,st=map(int,sys.argv[2:5]);BB='/tmp/claude-0/s/924393148190/scratchpad/v15/'
os.makedirs(BB+'fr_lab',exist_ok=True)
def dr(im,d,f):
    d.rectangle([0,0,640,420],fill='#f8f5ec');d.rectangle([16,16,624,404],outline='#d8341f',width=16);t='ด่วน';x=d.textbbox((0,0),t,font=f(210));d.text(((640-x[2]-x[0])/2,(420-x[3]-x[1])/2),t,font=f(210),fill='#d8341f')
film7.SID=sid;film.SH={};LATE.clear();s=film7.setup(720,2,1);wetness(0);c=s.cycles;c.use_light_tree=False;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=6;c.use_auto_tile=False;s.render.use_persistent_data=True
s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA'
G=[];pc=film.parcel
def np_():
    film.LBL=film.painted('labelq%s'%sid,640,420,dr);r=pc();G.append(r[0]);return r
SM.parcel=np_;dur=DURS[sid];film.NOW=0;f=SHOTS[sid]();s.render.use_border=True;s.render.use_crop_to_border=False
def setn(q):film7.NOWT=q;film.NOW=q
for k in range(a,min(b,EDX.N30(sid)),st):
    o=BB+'fr_lab/%s_%03d.webp'%(sid,k)
    if os.path.exists(o):continue
    t=min(k/30,dur);perform(f,t,dur,setn);film7.NOWT=t;ripple(t);bpy.context.view_layer.update()
    P=[w2c(s,s.camera,G[0].matrix_world@V((x,-.36,z))) for x in(-.28,.28) for z in(.07,.45)];X=[p.x for p in P];Y=[p.y for p in P];x0,x1,y0,y1=max(0,min(X)-.012),min(1,max(X)+.012),max(0,min(Y)-.007),min(1,max(Y)+.007)
    im=cvx.imread(BB+'fr/%s_%03d.webp'%(sid,k))
    if x1-x0>.01 and y1-y0>.01:
        r=s.render;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,y0,y1;p=BB+'tmpx/lab%d.exr'%os.getpid();r.filepath=p;bpy.ops.render.render(write_still=True)
        n=develop(p,EX[sid])*255;h,w=im.shape[:2];m=npx.zeros((h,w),'f4');i0,i1,j0,j1=int(x0*w)+3,int(x1*w)-3,int((1-y1)*h)+3,int((1-y0)*h)-3
        if x0==0:i0=0
        if x1==1:i1=w
        m[j0:j1,i0:i1]=1;m=cvx.blur(m,(5,5))[...,None];im=(im*(1-m)+n*m+.5).clip(0,255).astype('u1')
    cvx.imwrite(o,im,[cvx.IMWRITE_WEBP_QUALITY,95])
print('OK lab',sid,a,b,flush=True)
