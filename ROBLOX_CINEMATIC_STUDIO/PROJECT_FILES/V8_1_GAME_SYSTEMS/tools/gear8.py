"""V8.1 gear in Blender, drawn from the same data the game uses. python3 gear8.py weapons|equip|outfits|styles|forms part n"""
import json,copy;from sets8 import *;from st8 import scene,studio,cam;import cv2,dna8,film8;import post8 as P8;from post8 import surf,txt
DB=json.load(open(os.environ.get('DB81','../g81/db.json')))
KM=dict(metal=dict(metal=1,rough=.28),gold=dict(metal=1,rough=.22),gem=dict(rough=.08,coat=1,emit=.35),stone=dict(rough=.85),ice=dict(rough=.1,coat=1))
def gm(k,h):
    n=f'g{k}{h:06x}'
    if k=='glow':return glow(n,h,3.)
    if k in('wood','leather','cloth'):return mat(n,h,k)
    return mat(n,h,**KM[k])
def model(parts,par=None):
    g=grp()
    if par:g.parent=par
    for sh,sz,p,r,k,c in parts:
        r=tuple(r) if len(r)==3 else (0,0,0);m=gm(k,c);x,y,z=sz
        if sh=='box':o=boxm((x,y,z),m,min(.02,min(sz)*.3))
        elif sh=='wedge':o=boxm((x,y,z),m,min(.01,min(sz)*.25),(.06,.5))
        elif sh=='cyl':o=tubem([(0,0,-z/2),(0,0,z/2)],[x/2]*2,m,18)
        else:bpy.ops.mesh.primitive_uv_sphere_add(radius=.5,segments=20,ring_count=12);o=bpy.context.object;o.scale=(x,y,z);o.data.materials.append(m);[setattr(f,'use_smooth',True) for f in o.data.polygons]
        o.parent=g;o.location=p;o.rotation_euler=r
    return g
def dress(who,outfit,form=None):
    """same rule as Systems/Loadout.luau"""
    d=copy.deepcopy(dna8.DNA[who]);o=DB['Outfits'][outfit];lk=o.get('look')
    for k,v in (lk or {}).items():
        assert k in('top','legs','shoes','hands','acc','cape'),k;d[k]=(list(v) if v else []) if k=='acc' else dict(v or {})
    if form:
        f=DB['Forms'][form];d['face']=dict(d['face'],iris=(d['face']['iris'][0],f['eyes']))
        if d.get('hair'):d['hair']=dict(d['hair'],tip=f['hairTip'])
    dna8.DNA[who]=d;c=Char(who);dna8.DNA[who]=ORIG[who];return c
ORIG=copy.deepcopy(dna8.DNA)
def grab(c,wid):
    """fix the weapon in the hand(s). returns updater"""
    w=DB['Weapons'][wid];st=DB['Styles'][w['style']];A=[]
    def one(sd,off=M.Identity(4)):g=model(w['model']);A.append((g,sd,off))
    from mathutils import Euler
    G=DB['Grips']
    for q in G.get(st.get('grip') or st['hold'],G['R']):one(q['hand'],T(*q['pos'])@Euler(q['rot'],'XYZ').to_matrix().to_4x4())
    def up():
        for g,sd,o in A:g.matrix_basis=c.JM['wr'+sd]@o
    return up
def topose(c,p,x=0,y=0,yaw=0):
    """pose from Animations.luau -> V8 body, feet kept on the floor"""
    a=yaw+p.get('yaw',0);mv=p.get('mv',0);f=V((sin(yaw),-cos(yaw),0));q=dict(root=(x+f.x*mv,y+f.y*mv,p.get('up',0)),yaw=a,armR=tuple(p['aR']),armL=tuple(p['aL']),wrR=tuple(p['wR']),wrL=tuple(p['wL']),spine=tuple(p['sp']),head=tuple(p['hd']),hip=tuple(p['hip']),curlR=1.,curlL=.9)
    g=feet(c,x+f.x*mv*.6,y+f.y*mv*.6,a,.05,p.get('st',.3)*.62)
    for k in('footL','footR'):P,yy,pt=g[k];g[k]=(P+V((0,0,p.get('up',0))),yy,pt+(.5 if p.get('up',0)>.05 else 0))
    q.update(g);return q
def shot(s,path,w,h,os_,z,tilt=.06,x=0,y=0):
    s.render.resolution_x,s.render.resolution_y=w,h;o=s.camera;o.data.type='ORTHO';o.data.sensor_fit='VERTICAL';o.data.ortho_scale=os_;to=V((x,0,z));L=to+V((0,-20*cos(tilt),20*sin(tilt)));o.location=L;o.rotation_euler=(to-L).to_track_quat('-Z','Y').to_euler();s.render.filepath=path;bpy.ops.render.render(write_still=True)
def base(floor=1):
    s=scene(300,400,10,2);studio();cam((0,-20,2),(0,0,1.6),50,4)
    if floor:f=boxm((60,60,.1),mat('flr',0xc9cedb),0);f.location=(0,0,-.05)
    return s
def face_(n):e=face8.expr(n);e['noblink']=1;return e
def main(kind,i,n):
    os.makedirs('g81',exist_ok=True)
    if kind=='weapons':
        for k,(id,w) in enumerate(sorted(DB['Weapons'].items())):
            if k%n!=i or os.path.exists(f'g81/{id}.jpg'):continue
            s=base(0);g=model(w['model']);bpy.context.view_layer.update();P=np.array([o.matrix_world@v.co for o in g.children for v in o.data.vertices]) if 0 else None
            pts=[]
            for o in g.children:mw=g.matrix_basis@T(*o.location)@o.rotation_euler.to_matrix().to_4x4()@M.Diagonal((*o.scale,1));pts+=[mw@v.co for v in o.data.vertices]
            P=np.array(pts);lo,hi=P.min(0),P.max(0);c=(lo+hi)/2;L=max(hi[2]-lo[2],(hi[0]-lo[0]),(hi[1]-lo[1]));r=M.Rotation(.42,4,'Y')@M.Rotation(-.5,4,'Z');g.matrix_basis=r@T(*-c);shot(s,f'g81/{id}.jpg',320,320,L*1.18+.1,0,.0);print(id,flush=True)
    if kind=='outfits':
        for k,(id,o) in enumerate(sorted(DB['Outfits'].items())):
            if k%n!=i or os.path.exists(f'g81/{id}.jpg'):continue
            s=base();c=dress(o['who'],id,'FM_REN' if id=='OF_FORM_REN' else None);im=[]
            for j,yw in enumerate((.35,PI+.35)):p=idle(c,1);p.update(yaw=yw,face=face_('neutral'));c.pose(p);c.pose(p);c.apply(1.);shot(s,f'g81/_{id}{j}.jpg',240,400,4.6,1.95);im.append(cv2.imread(f'g81/_{id}{j}.jpg'))
            cv2.imwrite(f'g81/{id}.jpg',np.hstack(im),[1,94]);[os.remove(f'g81/_{id}{j}.jpg') for j in(0,1)];print(id,flush=True)
    if kind=='equip':
        who=dict(EQ_HAT_01='CH04',EQ_HAT_02='CH04',EQ_MASK_01='CH02',EQ_MASK_02='CH12',EQ_GLASS_01='BG02',EQ_EAR_01='CH09',EQ_NECK_01='CH09',EQ_HAND_01='BG01',EQ_ARM_01='CH07',EQ_WAIST_01='CH04',EQ_BACK_01='CH04',EQ_CLOAK_01='CH04',EQ_FEET_01='CH01',EQ_TRINK_01='BG02',EQ_COMM_01='CH04',EQ_TECH_01='CH04',EQ_MAGIC_01='BG03',EQ_GUARD_01='BG04')
        for k,(id,e) in enumerate(sorted(DB['Equipment'].items())):
            if k%n!=i or os.path.exists(f'g81/{id}.jpg'):continue
            s=base();c=Char(who[id]);im=[];J=e['joint'];js=['head','neck','chest','hips'] ;sd=[J] if J in js else [J+'R',J+'L'] if J in('wr','ft','sh') else [J+'L']
            for j in sd:g=model(e['model'],c.J[j])
            bk=e['slot'] in('back','cloak');u=dict(DB['Uses'][e['use']]);
            for j,(yw,pz) in enumerate(((PI-.5 if bk else .45,None),(PI-.9 if bk else -.35,u))):
                p=idle(c,1);p.update(yaw=yw,face=face_('happy' if j else 'neutral'))
                if pz:p.update(armR=tuple(pz['aR']),spine=tuple(pz['sp']),head=tuple(pz['hd']),curlR=.5)
                c.pose(p);c.pose(p);c.apply(1.);H=c.JM[sd[-1] if J!='sh' else 'shR'].translation;z={'head':2.45,'neck':2.2,'ft':1.0,'hips':1.6}.get(J,1.8) if j==0 else 1.75;shot(s,f'g81/_{id}{j}.jpg',240,320,2.3 if j==0 else 4.0,z,x=0);im.append(cv2.imread(f'g81/_{id}{j}.jpg'))
            cv2.imwrite(f'g81/{id}.jpg',np.hstack(im),[1,94]);[os.remove(f'g81/_{id}{j}.jpg') for j in(0,1)];print(id,flush=True)
    if kind=='styles':
        own={}
        for id,w in sorted(DB['Weapons'].items()):
            if w['style'] not in own or w.get('owner'):own[w['style']]=(id,w.get('owner') or 'CH02')
        for k,(st,(wid,who)) in enumerate(sorted(own.items())):
            if k%n!=i or os.path.exists(f'g81/ST_{st}.jpg'):continue
            s=base();c=Char(who);up=grab(c,wid);S_=DB['Styles'][st];im=[];C_=DB['Clips'][st];q=lambda m,a:int(24*a)
            m=S_['light'][0];hv=S_['heavy'];sp=S_['special'];fr=[('Idle',0),('Attack',q(m,m['startup']*.75)),('Attack',q(m,m['startup']+m['active']*.9)),('Heavy',q(hv,hv['startup']*.75)),('Heavy',q(hv,hv['startup']+hv['active'])),('Block',6),('Parry',2),('Dodge',int(len(C_['Dodge'])*.55)),('Special',q(sp,sp['startup']+sp['active']))]
            for j,(cl,f) in enumerate(fr):
                p=dict(C_[cl][min(f,len(C_[cl])-1)])
                if cl=='Dodge':p['mv']=0
                t=topose(c,p,yaw=.75);t['face']=face_('angry' if cl not in('Idle','Dodge') else 'determined');c.pose(t);c.pose(t);c.apply(1.);up();shot(s,f'g81/_{st}.jpg',250,300,5.0,1.95,.10,x=.25);im.append(cv2.imread(f'g81/_{st}.jpg'))
            cv2.imwrite(f'g81/ST_{st}.jpg',np.hstack(im),[1,94]);os.remove(f'g81/_{st}.jpg');print(st,flush=True)
    if kind=='forms':
        for k,(id,f) in enumerate(sorted(DB['Forms'].items())):
            if k%n!=i or os.path.exists(f'g81/{id}.jpg'):continue
            im=[]
            for j in(0,1):
                s=base();c=dress(f['who'],f['outfit'],id) if j else Char(f['who']);p=dict(DB['Clips']['staff']['Heavy'][22]) if 0 else None;t=idle(c,1);t.update(yaw=.25,face=face_('angry' if j else 'neutral'))
                if j and f.get('mask'):model(f['mask'],c.J['head'])
                if j:
                    t.update(armR=(-.35,.75,.2,.5),armL=(-.35,.75,.2,.5),spine=(-.10,0,0),head=(.02,0,0),curlL=1.,curlR=1.,**feet(c,0,0,.25,.16));bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=rgb(mixc(0x30303c,f['aura'],.12));bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.35;point((-1.4,.9,1.3),260,rgb(f['aura'])[:3],.5);point((1.4,.9,2.4),260,rgb(f['aura'])[:3],.5);point((0,-1.2,.2),40,rgb(f['aura'])[:3],.3)
                    rr=random.Random(5)
                    for q in range(26):a=rr.uniform(0,2*PI);R_=rr.uniform(.9,1.5);o=boxm((.03,.03,rr.uniform(.10,.4)),glow('au'+id,f['aura'],4.),.008);o.location=(cos(a)*R_,sin(a)*R_*.6+.2,rr.uniform(.1,3.6))
                c.pose(t);c.pose(t);c.apply(1.);shot(s,f'g81/_{id}{j}.jpg',300,440,4.7,2.0);im.append(cv2.imread(f'g81/_{id}{j}.jpg'))
            cv2.imwrite(f'g81/{id}.jpg',np.hstack(im),[1,94]);[os.remove(f'g81/_{id}{j}.jpg') for j in(0,1)];print(id,flush=True)
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
