"""V15 = V7 cast, cloth, sets and story. New here: elbows, knees, wrists and ankles cut into the same boxes, hands and feet solved on real contact points, true 30 fps."""
import sys,os,time,math
D='/tmp/claude-0/s/924393148190/scratchpad/';sys.path.insert(0,D+'v9')
import film9,film7,perf,blocky,rig,bpy,real,film
from mathutils import Matrix,Vector as V
from film9 import *
sys.path.insert(0,D+'v17')
PI=math.pi
import face16
# ---------------------------------------------------------------- joints
def _span(o):
    z=[(o.matrix_basis@v.co).z for v in o.data.vertices] if o.type=='MESH' else [o.matrix_basis@V(p.co[:3]) for s in o.data.splines for p in s.bezier_points] if o.type=='CURVE' else [o.location.z]
    z=[q if isinstance(q,float) else q.z for q in z];return min(z),max(z)
GAP=.085
def cut(a,zj,m,w,d,p=None):
    """cut limb a at height zj: everything below hangs on a new joint; a round pin of the same cloth fills the bend"""
    bpy.context.view_layer.update();L=empty(a,(0,0,zj));L.rotation_mode='YZX'
    for o in list(a.children):
        if o is L:continue
        lo,hi=_span(o) if o.type in('MESH','CURVE') else (o.location.z,)*2
        if o.type=='EMPTY' and o.children:
            q=o.location.z;lo=hi=q
        if hi<=zj+.03 or (lo+hi)/2<zj and hi-lo<.45:o.parent=L;o.location.z-=zj
        elif lo<zj-.03 and hi-lo>=.45 and o.type=='MESH' and len(o.data.vertices)==8:
            c=o.copy();c.data=o.data.copy();bpy.context.collection.objects.link(c);c.parent=L;c.location.z-=zj;q=zj-o.location.z
            for v in o.data.vertices:v.co.z=max(v.co.z,q+GAP)
            for v in c.data.vertices:v.co.z=min(v.co.z,q-GAP)
    n=28;vs=[];fs=[];r=d/2*.985;k=.02
    R=[(-w/2,r-k),(-w/2+k,r),(w/2-k,r),(w/2,r-k)]
    for x,q in R:vs+=[(x,q*math.cos(2*PI*i/n),q*math.sin(2*PI*i/n)) for i in range(n)]
    for s in range(3):fs+=[(s*n+i,s*n+(i+1)%n,(s+1)*n+(i+1)%n,(s+1)*n+i) for i in range(n)]
    fs+=[tuple(range(n)),tuple(range(3*n+n-1,3*n-1,-1))];me=bpy.data.meshes.new('pin');me.from_pydata(vs,[],fs);me.polygons.foreach_set('use_smooth',[len(f)==4 for f in fs]);me.materials.append(m);o=bpy.data.objects.new('pin',me);bpy.context.collection.objects.link(o);o.parent=a;o.location=(0,0,zj)
    me.update();import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return L
UA,FA,TH,SHN=.44,.50,.42,.34
_per=blocky.person;_kil=blocky.mkkiller
def person15(o):
    J=_per(o);k=o['k'];M=bpy.data.materials;sh=M['shirt'+k];pn=M['pants'+k];sk=M['skin'+k]
    for s in'LR':
        a=J['arm'+s]
        for c in list(a.children):  # the white band sat exactly on the elbow: move it up the sleeve
            if c.type=='MESH' and c.data.materials[0].name.startswith('refl'):c.location.z+=.06
        e=J['el'+s]=cut(a,-UA,sh,.485,.52);w=J['wr'+s]=cut(e,-.185,M.get('glove'+k) or sk,.34,.37)
        l=J['leg'+s];kn=J['kn'+s]=cut(l,-TH,pn,.495,.53);A=J['an'+s]=cut(kn,-SHN,pn,.44,.42)
        for c in list(kn.children):
            if c.type!='MESH' or not c.data.materials or c is A:continue
            if c.data.materials[0].name.startswith('cuff'):c.parent=A;c.location.z+=SHN
            elif c.data.materials[0].name==pn.name and len(c.data.vertices)==8:
                b=min(v.co.z for v in c.data.vertices)
                for v in c.data.vertices:
                    if v.co.z<b+.05:v.co.z+=.10;v.co.y*=.84;v.co.x*=.94
    if o.get('style')=='bun':blocky.ball(.2,(0,.2,1.33),M['hair'+k],J['head'],(1,1,.62))
    return J
def killer15():
    J=_kil();M=bpy.data.materials
    for s in'LR':a=J['arm'+s];e=J['el'+s]=cut(a,-UA,M['coat'],.53,.57);w=J['wr'+s]=cut(e,-.27,M['glove'],.36,.40);h=J['arm'+s+'H'];h.parent=w;h.location=(0,-.02,-.23)
    return J
blocky.person=person15;blocky.mkkiller=killer15
# ---------------------------------------------------------------- pose: rig.pose plus joints
EXTRA=('elL','elR','wrL','wrR','knL','knR','anL','anR')
_pose=rig.pose
def pose(J,**k):
    J['_ik']=[]
    _pose(J,**{a:b for a,b in k.items() if a not in EXTRA})
    if 'body' in J:J['body'].scale=(1,1,1)
    for n in EXTRA:
        if n in J:
            v=k.get(n);
            if v is None:v=(-.28,0,0) if n[:2]=='el' else (0,0,0)
            if not isinstance(v,tuple):v=(v,0,0)
            rot(J[n],*v)
def use(J,x,y,z,ry=0):pos(J['root'],x,y,z);rot(J['root'],0,ry,0);pose(J)
W=lambda x,y,z:V((x,-z,y))       # stage (x, up, toward camera) -> blender
def hand(J,s,p,pole=(0,-1,.35),wr=None,k=1):
    """put the palm of side s on world point p (stage coords or a function); solved after the springs so contact is exact"""
    J['_ik'].append(('a',s,p,pole,wr,k))
def foot(J,s,p,yaw=0,pitch=0,k=1):J['_ik'].append(('l',s,p,yaw,pitch,k))
def _two(par,node,low,a,b,T,pole,sgn):
    """two-bone solve in parent space; sgn -1 bends like an elbow, +1 like a knee"""
    S=node.location;v=T-S;d=min(max(v.length,abs(a-b)+.02),a+b-.004);D_=v.normalized();P=pole-D_*pole.dot(D_)
    if P.length<1e-4:P=V((0,1,0))-D_*D_.y
    P.normalize();al=math.acos(max(-1,min(1,(a*a+d*d-b*b)/(2*a*d))));U=(D_*math.cos(al)+P*math.sin(al)).normalized();E_=S+U*a;Wd=((S+D_*d)-E_).normalized();ph=math.acos(max(-1,min(1,U.dot(Wd))))
    F=(Wd-U*U.dot(Wd))
    if F.length<1e-5:F=-P
    F.normalize();Z=-U;Y=F*sgn;X=Y.cross(Z).normalized();M=Matrix((X,Y,Z)).transposed()
    node.rotation_mode='QUATERNION';node.rotation_quaternion=M.to_quaternion();low.rotation_mode='XYZ';low.rotation_euler=(sgn*ph,0,0)
def solve(J):
    if not J.get('_ik'):return
    bpy.context.view_layer.update()
    for q in J['_ik']:
        kind,s,p=q[:3];p=p() if callable(p) else p;T=p if isinstance(p,V) else W(*p)
        if kind=='a':
            _,_,_,pole,wr,k=q;par=J['arm'+s].parent;inv=par.matrix_world.inverted();pl=V((pole[0]*(1 if s=='L' else -1),-pole[2],pole[1]));H=J['arm'+s+'H']
            if k<1:h=H.matrix_world.translation;T=h.lerp(T,k)
            _two(par,J['arm'+s],J['el'+s],UA,FA,inv@T,pl,-1);bpy.context.view_layer.update()
            if wr is not None:   # wrist: world direction the knuckles point to
                e=J['el'+s];dv=wr() if callable(wr) else wr;dv=(e.matrix_world.to_3x3().inverted()@(dv if isinstance(dv,V) else W(*dv))).normalized();g=J['wr'+s];g.rotation_mode='QUATERNION';qn=V((0,0,-1)).rotation_difference(dv);an=min(qn.angle,.9);g.rotation_quaternion=Matrix.Rotation(an,3,qn.axis).to_quaternion() if qn.angle>1e-3 else (1,0,0,0)
        else:
            _,_,_,yaw,pitch,k=q;par=J['leg'+s].parent;inv=par.matrix_world.inverted();A=T+V((0,0,.23));_two(par,J['leg'+s],J['kn'+s],TH,SHN,inv@A,inv.to_3x3()@V((math.sin(yaw),-math.cos(yaw),.1)),1);bpy.context.view_layer.update();g=J['an'+s];g.rotation_mode='QUATERNION';g.rotation_quaternion=(J['kn'+s].matrix_world.to_3x3().normalized().inverted()@(Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(pitch,3,'X'))).to_quaternion()
    bpy.context.view_layer.update()
def stand(J,x,z,yaw,wide=.27,y=0,lead=0):
    """both soles on fixed floor spots; hips may move above them"""
    for s,q in(('R',-1),('L',1)):foot(J,s,(x+q*wide*math.cos(yaw)+lead*q*math.sin(yaw),y,z-q*wide*math.sin(yaw)+lead*q*math.cos(yaw)),yaw)
def walk(J,x0,z0,yaw,d,L=.62,y=0,arms=.55,lift=.17,head=1):
    """walk d metres from (x0,z0) facing yaw. every foot stays where it landed until it is lifted"""
    dx,dz=math.sin(yaw),math.cos(yaw);ph=d/(2*L);bob=.035*math.cos(4*PI*ph)
    pos(J['root'],x0+dx*d,y-.075+bob,z0+dz*d);rot(J['root'],0,yaw,0)
    for s,q,o in(('R',-1,0),('L',1,.5)):
        f=ph+o;k=math.floor(f);r=f-k;pk=lambda k:(k+.31-o)*2*L
        if r<.62:c=pk(k);h=0;pt=-.0+.5*max(0,(r-.48)/.14)**1.5
        else:e=(r-.62)/.38;w=e*e*(3-2*e);c=pk(k)+2*L*w;h=lift*math.sin(PI*e)**.9;pt=.5*(1-e)**2-.28*max(0,e-.6)/.4*(1-max(0,e-.9)/.1)
        foot(J,s,(x0+dx*c+q*.24*dz,y+h,z0+dz*c-q*.24*dx),yaw,pt)
    sw=math.sin(2*PI*ph+.3);J['torso'].rotation_euler[2]+=.13*sw;J['head'].rotation_euler[2]-=.13*sw*head;J['torso'].rotation_euler[1]+=.035*math.sin(2*PI*ph);J['torso'].rotation_euler[0]+=.07
    if arms:
        for s,q in(('L',1),('R',-1)):J['arm'+s].rotation_euler[0]+=q*sw*arms;J['el'+s].rotation_euler[0]=-.45-.3*q*-sw
    return x0+dx*d,z0+dz*d
# ---------------------------------------------------------------- performance: V7 springs, plus lagging forearms, blinks and contact solving
perf.SPR.update(elL=(8.5,.42),elR=(8.5,.42),wrL=(8,.4),wrR=(8,.4))
_n=perf._n
def perform(f,t,dur,setnow):
    n=min(24,int(t*30+1e-4));st=None;dt=1/30;CH=perf.CH
    for i in range(n,-1,-1):
        perf.REPLAY=i>0;q=max(0,t-i*dt);setnow(q)
        for J in CH:J['_ik']=[]
        f(q,q/dur);cur=[{j:tuple(J[j].rotation_euler) for j in perf.SPR if j in J} for J in CH]
        if st is None:st=[{j:[list(v),[0,0,0]] for j,v in c.items()} for c in cur];hs=[[sum(c.get(j,(0,0,0))[a] for j in('torso','head')) for a in range(3)] for c in cur];hv=[[0]*3 for _ in cur];fa=[dict(J['F'].want) if 'F' in J else None for J in CH]
        else:
            for c,s,h,v in zip(cur,st,hs,hv):
                for j,tg in c.items():
                    w,z=perf.SPR[j];x,u=s[j]
                    for a in range(3):
                        if abs(tg[a]-x[a])>2.5:x[a]=tg[a];u[a]=0
                        for _ in range(4):u[a]+=(w*w*(tg[a]-x[a])-2*z*w*u[a])*dt/4;x[a]+=u[a]*dt/4
                for a in range(3):
                    tg=sum(s[j][0][a] for j in('torso','head') if j in s)
                    for _ in range(4):v[a]+=(49*(tg-h[a])-2*.28*7*v[a])*dt/4;h[a]+=v[a]*dt/4
            for J,d in zip(CH,fa):
                if d is not None:
                    for k,x in J['F'].want.items():d[k]=x if k not in perf.TAU else d[k]+(x-d[k])*(1-math.exp(-dt/perf.TAU[k]))
    for J,s,h,d in zip(CH,st,hs,fa):
        l=J['_live'];p=J['_ph'];br=math.sin(t*2.05+p);ad=dict(torso=(.014*br+.012*_n(p,t),.014*_n(p+3,t*.8),0),head=(-.014*br+.03*_n(p+5,t*.9),.024*_n(p+7,t*.7),.04*_n(p+9,t*.6)),armL=(.03*_n(p+1,t),.022*(1+br),0),armR=(.03*_n(p+2,t),-.022*(1+br),0),elL=(.05*_n(p+4,t),0,0),elR=(.05*_n(p+6,t),0,0),wrL=(.05*_n(p+8,t*.9),0,0),wrR=(.05*_n(p+8,t*.9),0,0))
        for j,(x,_) in s.items():
            if J[j].rotation_mode=='QUATERNION':J[j].rotation_mode='YZX'
            J[j].rotation_euler=[x[a]+ad[j][a]*l for a in range(3)]
        if 'torso' in J:J['torso'].scale=(1+.006*br,1+.014*br,1+.007*br)
        tot=[sum(s[j][0][a] for j in('torso','head') if j in s) for a in range(3)]
        for o in J['_hair']:o.rotation_euler=[max(-.07,min(.07,(h[a]-tot[a])*.4))+(.006*math.sin(t*3+p+a)) for a in range(3)]
        if d is not None:
            i=int((t+p)/1.15);r=lambda q:math.modf(abs(math.sin(q*91.7)*4375.5))[0]-.5;d=dict(d);d['lx']+=r(i+p)*.22;d['ly']+=r(i*3+p)*.14;J['F']._real(**d)
        solve(J)
    for q in perf.TICK:q(t)
    for q in LATE:q(t)
LATE=[]     # things that ride on hands: placed after contact solving
perf.perform=perform
for M_ in(rig,film,film7,film9,perf,blocky,real,sys.modules[__name__]):
    for n_,f_ in(('pose',pose),('use',use)):
        if hasattr(M_,n_) or M_ is sys.modules[__name__]:setattr(M_,n_,f_)
# ---------------------------------------------------------------- render
SHOTS={};DURS={}
def shot(d):
    def dec(f):SHOTS[f.__name__.rstrip('_')]=f;DURS[f.__name__.rstrip('_')]=d;return f
    return dec
SINK=None
CUTF=set()
def render(sid,frames,out,w=720,spp=4,th=4,skip=1):
    film7.SID=sid;film.SH={};LATE.clear();s=film7.setup(w,spp,th);wetness(0);c=s.cycles;c.use_light_tree=False;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=6;c.use_auto_tile=False;s.render.use_persistent_data=True
    s.render.image_settings.media_type='IMAGE';s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA'
    dur=DURS[sid];film.NOW=0;f=SHOTS[sid]();T=[]
    for k in frames:
        p=out%(sid,k) if SINK is None else out%sid
        if skip and os.path.exists(p):continue
        t=min(k/30,dur);t0=time.time()
        def setn(q):film7.NOWT=q;film.NOW=q
        if k==frames[0] or k in CUTF:perform(f,t,dur,setn);bpy.context.view_layer.update()   # warm up: the first picture of a process (and after a cut) must not lean on a camera that is not there yet
        perform(f,t,dur,setn);film7.NOWT=t;ripple(t);tmp=p.replace(sid,'tmp%d_'%os.getpid()+sid);s.render.filepath=tmp;bpy.ops.render.render(write_still=True);os.replace(tmp,p);SINK and SINK(sid,k,p);T.append(time.time()-t0)
    print('DONE',sid,len(T),'per frame',round(sum(T)/max(1,len(T)),1),flush=True)
from sets9 import _rm
__all__=[k for k in globals() if not k.startswith('__')]
