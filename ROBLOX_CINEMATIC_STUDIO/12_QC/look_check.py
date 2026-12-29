"""look_check.py วิดีโอเรา [--ref คลิปอ้างอิง] [--best เวอร์ชันที่ผู้ใช้เลือก] [--out แผ่นเทียบ.jpg] [--sec 27]
เทียบภาพของเรากับคลิปอ้างอิงและเวอร์ชันที่ผู้ใช้เลือกแบบวางคู่กัน พร้อมค่าที่ quality_gate.py ไม่ได้วัด
คลิปอ้างอิงใช้ในเครื่องเท่านั้น ห้ามนำแผ่นเทียบขึ้น repo ค่าที่ผ่านไม่ได้แปลว่าสวย ต้องเปิดดูแผ่นเทียบทุกครั้ง"""
import argparse,subprocess,numpy as np,cv2
W,H=216,384
def frames(p,sec,fps=4):
    r=subprocess.run(['ffmpeg','-v','error','-t',str(sec),'-i',p,'-vf',f'fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def measure(F):
    f=F[::2].astype(np.float32)/255;y=(f*[.114,.587,.299]).sum(-1)
    lab=np.stack([cv2.cvtColor(x.astype(np.float32),cv2.COLOR_BGR2LAB) for x in f]);a,b=lab[...,1],lab[...,2]
    chroma=np.hypot(a,b);cast=np.hypot(a.mean((1,2)),b.mean((1,2)))
    hue=(np.degrees(np.arctan2(b,a))%360//30).astype(int);n=[]
    for h,c in zip(hue,chroma):
        m=c>12;k=np.bincount(h[m].ravel(),minlength=12)/h.size;n.append((k>.04).sum())
    d=np.abs(np.diff(F.astype(np.int16),axis=0)).mean((1,2,3))/255
    return dict(light=y.mean(),black=(y<.06).mean(),colour=chroma.mean(),cast=cast.mean(),hues=np.mean(n),motion=np.median(d),lively=(d>.02).mean())
def sheet(F,n):
    i=np.linspace(0,len(F)-1,n).round().astype(int);return np.hstack([F[k] for k in i])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('video');p.add_argument('--ref');p.add_argument('--best');p.add_argument('--out',default='look_check.jpg');p.add_argument('--sec',type=float,default=27);a=p.parse_args()
    rows=[('เรา',a.video)]+([('เลือก',a.best)] if a.best else [])+([('อ้างอิง',a.ref)] if a.ref else [])
    M={};im=[]
    for n,v in rows:F=frames(v,a.sec);M[n]=measure(F);im.append(sheet(F,12))
    cv2.imwrite(a.out,np.vstack(im),[1,90])
    K=[('light','สว่างเฉลี่ย (เป้า .36-.50)'),('black','มืดสนิท (ไม่เกิน .08)'),('colour','ความสดของสี (17-30)'),('cast','สีย้อมทั้งจอ (ไม่เกิน 13)'),('hues','จำนวนกลุ่มสีต่อเฟรม (4 ขึ้นไป)'),('motion','การเคลื่อนไหว (.050 ขึ้นไป)'),('lively','สัดส่วนเวลาที่ภาพขยับชัด (.90 ขึ้นไป)')]
    T=dict(light=(.36,.50),black=(0,.08),colour=(17,30),cast=(0,13),hues=(4,12),motion=(.05,1),lively=(.90,1))
    print('ค่า | '+' | '.join(n for n,_ in rows)+' | ผลของเรา')
    for k,t in K:print(t+' | '+' | '.join(f"{M[n][k]:.3f}" for n,_ in rows)+' | '+('ผ่าน' if T[k][0]<=M['เรา'][k]<=T[k][1] else 'ไม่ผ่าน'))
    print('เปิดดู',a.out)
