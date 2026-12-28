"""ตัวละคร V8 จริงเป็นภาพโปร่งใสสำหรับตัวอย่างเล่นได้  python3 sprite8.py CH02 [จำนวนเฟรมทดสอบ]"""
from gear8 import *
CELL=360;SCALE=6.4;YAW=.88
FACE=dict(idle='determined',run='determined',block='angry',dodge='determined',hurt='hurt',stun='hurt',win='happy')
def main(who,lim=None):
    os.makedirs('spr',exist_ok=True);D=DB['Sprites'][who];s=scene(CELL,CELL,10,3);studio();cam((0,-20,2),(0,0,1.6),50,4);s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    c=Char(who);up=grab(c,D['weapon']);sets=dict(D['sets']);n=0
    g=DB['Clips'][DB['Weapons'][D['weapon']]['style']]['Idle'][0]
    names=list(face8.EXPR) if hasattr(face8,'EXPR') else []
    def fc(k):
        e=FACE.get(k,'angry')
        try:return face_(e)
        except Exception:return face_('angry')
    todo=[(k,i,p) for k,fs in sorted(sets.items()) for i,p in enumerate(fs)]
    st=c.d['gait']['stride']*c.S*1.5
    todo+=[('run',i,None) for i in range(10)]+[('win',i,None) for i in range(2)]
    for k,i,p in todo:
        f=f'spr/{who}_{k}_{i}.png'
        if os.path.exists(f) or (lim and n>=lim):continue
        n+=1
        if k=='run':
            q=0
            t=locomote(c,0,YAW,(0,0,0),run=.85);L=c.d['gait']['stride']*c.S*(.88+.80*.85);d=L*i/10;fd=V((sin(YAW),-cos(YAW),0));t=locomote(c,d,YAW,tuple(-fd*d),run=.85);t['armR']=(-.35,.35,.2,.9);t['curlR']=1.;t['wrR']=(.3,0,0)
        elif k=='win':t=idle(c,i*.8);t.update(yaw=YAW-.35,armR=(.25,.3,.2,.3),armL=(.9,.25,.8,1.9),curlR=1.);t.update(feet(c,0,0,YAW-.35,.05,.05))
        else:
            p=dict(p)
            if k=='dodge':p['mv']=0
            t=topose(c,p,yaw=YAW)
        t['face']=fc(k);c.pose(t);c.pose(t);c.apply(1.);up();shot(s,f,CELL,CELL,SCALE,2.15,.05,x=.25);print(k,i,flush=True)
main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else None)
