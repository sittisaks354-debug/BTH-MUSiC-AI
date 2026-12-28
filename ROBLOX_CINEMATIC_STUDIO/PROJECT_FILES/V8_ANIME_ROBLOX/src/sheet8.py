"""reference sheet: python3 sheet8.py CH01 ... -> ref/<group>/<id>.jpg ; everything is drawn from the DNA lock"""
from sets8 import *;from st8 import scene,studio,cam;import cv2,dna8;import post8 as P8;from post8 import surf,txt,skia
import film8
from bio8 import BIO,F as BF
SIG=dict(CH01=lambda c,p:p.update(armR=(1.2,.05,.9,2.0),curlR=.95,face=face8.expr('happy',.8)),CH02=lambda c,p:p.update(ikL=(c.JM['head']@V((.12,-.62,-.02)),(.8,.2,-1),1.),face=face8.expr('determined')),CH07=lambda c,p:p.update(armL=(.72,.02,1.05,1.95),armR=(.60,.02,1.05,2.05),head=(-.14,.2,.04),face=face8.expr('suspicious')),CH08=lambda c,p:p.update(armR=(1.15,.25,.2,.45),curlR=.05,wrR=(-.2,0,-1.),head=(.03,0,.17),face=face8.expr('happy',.45,open=0)),CH05=lambda c,p:p.update(head=(.12,0,0),face=face8.expr('angry',.5)),CH09=lambda c,p:p.update(armL=(.15,.75,.6,1.65),armR=(1.35,.1,.3,.5),curlR=.3,face=face8.expr('happy')),CH10=lambda c,p:p.update(armL=(.75,.02,.95,1.9),armR=(.75,.02,.95,1.9),head=(.2,.2,.08),face=face8.expr('fear',.35)),CH11=lambda c,p:p.update(armR=(.95,.12,1.0,2.0),curlR=1.,armL=(.1,.5,.3,.6),face=face8.expr('laughing')),CH12=lambda c,p:p.update(armR=(1.1,.12,.5,1.9),wrR=(0,0,.8),head=(-.12,-.3,.08),face=face8.expr('suspicious',.6,smirk=.8)),CH04=lambda c,p:p.update(armR=(-.15,.12,.4,.75),armL=(2.4,.4,.1,.7),curlL=.1,face=face8.expr('happy')),CH03=lambda c,p:p.update(armL=(.75,.02,.95,1.6),armR=(.75,.02,.95,1.6),face=face8.expr('happy',.7)))
GEN=[lambda c,p:p.update(armR=(1.2,.05,.95,2.05),face=face8.expr('neutral')),lambda c,p:p.update(armL=(.8,.02,1.,1.9),armR=(.8,.02,1.,1.9),face=face8.expr('happy',.8)),lambda c,p:p.update(armR=(1.5,.15,.6,1.9),face=face8.expr('confused',.6))]
def one(id):
    d=DNA[id];s=scene(300,540,10);studio();c=Char(id);o=cam((0,-20,1.9),(0,0,1.62),50,3.9);o.data.sensor_fit='VERTICAL';o.data.ortho_scale=3.95;f=boxm((60,60,.1),mat('flr',0xc9cedb),0);f.location=(0,0,-.05);t_='_s'+id+'.jpg'
    tall=id in('CH11','CH05','CH12','BG05','BG09')
    def shoot(p,w=300,h=540,os_=3.95,z=1.72,lo=(0,-20,2.3)):
        if tall:os_,z=(4.75,2.08) if os_>2 else (2.35,z)
        c.pose(p);c.pose(p);c.apply(1.);s.render.resolution_x,s.render.resolution_y=w,h;hx=c.JM['head'].translation if os_<3 else V((0,0,z));to=V((hx.x,hx.y,hx.z+.40)) if os_<3 else V((p.get('root',(0,0,0))[0],p.get('root',(0,0,0))[1],z));L=to+V((0,-20,.7));o.location=L;o.rotation_euler=(to-L).to_track_quat('-Z','Y').to_euler();o.data.ortho_scale=os_;s.render.filepath=os.path.abspath(t_);bpy.ops.render.render(write_still=True);return cv2.imread(t_)
    ne=face8.expr('neutral');ne['noblink']=1
    V4=np.hstack([shoot(dict(yaw=y,face=ne)) for y in(0,.65,PI/2,PI)])
    E=[]
    for n in('neutral','happy','sad','angry','fear','shock','confused','suspicious','crying','laughing','determined','embarrassed'):
        hd=dict(neutral=(0,0,0),happy=(-.05,0,.08),sad=(.18,0,-.05),angry=(.10,0,0),fear=(-.05,0,-.06),shock=(-.10,0,0),confused=(0,.05,.17),suspicious=(.05,-.12,-.05),crying=(.12,0,.05),laughing=(-.16,0,.08),determined=(.03,0,0),embarrassed=(.12,.14,.08))[n];e=face8.expr(n);e['noblink']=1;E.append(shoot(dict(yaw=.18,head=hd,face=e),200,200,1.95))
    E=np.vstack([np.hstack(E[:6]),np.hstack(E[6:])])
    sg=idle(c,1);SIG.get(id,GEN[sum(map(ord,id))%3])(c,sg);sg['yaw']=.25;G=d['gait'];D=G['stride']*c.S
    w1=locomote(c,D*.88*.02,.95,(0,0,0));w1['face']=ne;r1=locomote(c,D*1.68*.30,1.05,(0,0,0),1.);r1['face']=face8.expr('determined',noblink=1)
    g=film8.guard(c,0,.55,1,.6);g['armL']=(.9,.3,.5,1.3);g['face']=face8.expr('angry',.7,noblink=1)
    tk=idle(c,2);tk.update(yaw=-.3,armL=(.55,.25,.2,1.5),wrL=(0,0,-1.1),curlL=.15,head=(-.03,.1,.08),face=face8.expr('happy',.7,open=.4,noblink=1))
    PS=np.hstack([shoot(p,240,432,3.95) for p in(sg,w1,r1,g,tk)])
    W_=1740;H_=1310;im=np.zeros((H_,W_,3),'f4');k=face8.C(0);h=d['key'] if 'key' in d else 0x888888;im[:]=np.array([.13,.10,.09]);im[110:650,20:1220]=V4/255.;im[700:1100,20:1220]=E/255.
    PX=cv2.resize(PS,(1200,432));
    im=np.vstack([im[:1130],np.zeros((452,W_,3),'f4')+np.array([.13,.10,.09],'f4')]).astype('f4');im[1140:1572,20:1220]=PX/255.
    def fn(c_):
        txt(c_,f"{id}  {d['name']}",24,84,72,0xffffff,1);x=1250;y=140;R_=lambda a,b:None
        def ln(t,sz=30,co=0xe8e4f4,dy=44):
            nonlocal y;txt(c_,t,x,y,sz,co,1);y+=dy
        def wrap(t,n=30):
            out=[];cu=''
            for w in t.split(' '):
                if len(cu)+len(w)>n and cu:out.append(cu);cu=w
                else:cu=(cu+' '+w).strip()
            return out+[cu]
        for a,b in list(zip(BF,BIO[id]))+[('sig',d['sig']),('voice',d['voice'])]:
            if 1:
                ln({'role':'บทบาท','persona':'นิสัย','personality':'นิสัย','arc':'เส้นเรื่อง','motive':'แรงจูงใจ','ability':'พลัง','abilities':'พลัง','relations':'ความสัมพันธ์','sig':'ท่าประจำตัว','voice':'เสียง','outfit2':'ชุดสำรอง'}[a],24,0xffb45a,34);[ln(q,27,0xf2eefc,36) for q in wrap(b.replace('→','· สู่'))];y+=10
        ln('จังหวะการเคลื่อนไหว',24,0xffb45a,34);ln(f"ก้าว {G['stride']} · แกว่งแขน {G['swing']}",27,0xf2eefc,36);ln(f"ส่ายสะโพก {G['sway']} · เด้ง {G['bob']}",27,0xf2eefc,48)
        ln('ชุดสี',24,0xffb45a,20);cs=[]
        def dig(v):
            if isinstance(v,dict):[dig(q) for q in v.values()]
            elif isinstance(v,(list,tuple)):[dig(q) for q in v]
            elif isinstance(v,int) and v>0xffff and v not in cs:cs.append(v)
        dig(d)
        for i,q in enumerate(cs[:15]):c_.drawRoundRect(skia.Rect.MakeXYWH(x+(i%5)*92,y+(i//5)*92,80,80),10,10,skia.Paint(AntiAlias=True,Color=P8.col(q)))
        y+=(min(15,len(cs))+4)//5*92+34;ln(f'DNA LOCK {dna8.lock(id)}',26,0x8affd0)
        for t,X,Y in(('หน้า',24,690),('3/4',324,690),('ข้าง',624,690),('หลัง',924,690)):txt(c_,t,X,Y-6,26,0xbdb6d6,1)
        for i,t in enumerate(('ปกติ','ดีใจ','เศร้า','โกรธ','กลัว','ตกใจ','สับสน','สงสัย','ร้องไห้','หัวเราะ','มุ่งมั่น','เขิน')):txt(c_,t,30+200*(i%6),890+200*(i//6),24,0xffffff,1,7)
        for i,t in enumerate(('ท่าประจำตัว','เดิน','วิ่ง','ตั้งท่า','พูด')):txt(c_,t,32+240*i,1560,26,0xffffff,1,7)
    q=surf(fn,W_,im.shape[0]);im=im*(1-q[...,3:])+q[...,:3];gp={'main':'Main_Characters','support':'Supporting_Characters','background':'Background_Characters'}.get(str(d['group']).lower(),str(d['group']));os.makedirs('ref/'+gp,exist_ok=True);cv2.imwrite(f'ref/{gp}/{id}.jpg',np.clip(im*255,0,255),[1,92]);os.remove(t_);print('SHEET',id,flush=True)
if __name__=='__main__':[one(i) for i in sys.argv[1:]]
