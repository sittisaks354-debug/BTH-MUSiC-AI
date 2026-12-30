"""real render: every film frame at 30 fps, 720x1280, developed at once and kept as a small picture"""
import sys,os,cv2,time
import eng;from shots import *
from dev import dev
from edl import NEW as edl_NEW
B=D+'v17/fr/';os.makedirs(B,exist_ok=True)
EX=dict(mom1=1.05,mom2=1.05,sad=1.2,kan1=1.1,kan2=1.0,jump=1.15,who=1.0,wake=1.1,dragon=1.1,fall=1.1,push=1.2,ringc=1.1,eye=1.0,**dict.fromkeys(edl_NEW,1.0));EX.update(lism=1.05,lisn1=1.25,lisn2=1.25,shame=1.12,shield=1.08,dark=1.08)
import edl
import shots as SM,shots17
def dr(im,d,f):
    d.rectangle([0,0,640,420],fill='#f8f5ec');d.rectangle([16,16,624,404],outline='#d8341f',width=16);t='ด่วน';x=d.textbbox((0,0),t,font=f(210));d.text(((640-x[2]-x[0])/2,(420-x[3]-x[1])/2),t,font=f(210),fill='#d8341f')
_pc=film.parcel
def _urgent():film.LBL=film.painted('labelq',640,420,dr);return _pc()
if sys.argv[1:2] and sys.argv[1] in('kan1','kan2','jump','door','tower'):SM.parcel=_urgent
ORD=0
def go(i,part,of,spp,th):
    film7.SID=i;film.SH={};LATE.clear();n=edl.N30(i);fr=[k for k in range(n) if (k*of//n)==part and not os.path.exists(B+'%s_%03d.webp'%(i,k))]
    if not fr:return
    t0=time.time();tmp='tmp_%d'%os.getpid();o=D+'v17/tmpx';os.makedirs(o,exist_ok=True)
    eng.SINK=lambda sid,k,p:(cv2.imwrite(B+'t%d.webp'%os.getpid(),(dev(p,EX.get(i,1.25))*255+.5).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,95]),os.replace(B+'t%d.webp'%os.getpid(),B+'%s_%03d.webp'%(i,k)))
    render(i,fr,o+'/'+tmp+'_%s.exr',900,spp,th,0);print('OK',i,part,len(fr),round((time.time()-t0)/len(fr),1),flush=True)
if __name__=='__main__':
    i,part,of,spp,th=sys.argv[1],*map(int,sys.argv[2:6])
    try:go(i,part,of,spp,th)
    except Exception:import traceback;print('ERR',i,part,traceback.format_exc()[-900:],flush=True)
