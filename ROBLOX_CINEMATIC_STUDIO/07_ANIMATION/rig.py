from lib import *
import mathutils
# --- three.js-style coordinates (x right, y up, z to camera) ---
def pos(o,x,y,z):o.location=(x,-z,y);return o
def rot(o,rx=0,ry=0,rz=0,m='YZX'):o.rotation_mode=m;o.rotation_euler=(rx,-rz,ry);return o
def tb(w,h,d,m,x=0,y=0,z=0,r=.04,p=None,rx=0,ry=0,rz=0,taper=(1,1)):
    o=box((w,d,h),(x,-z,y),m,p,r,taper=taper,seg=3);rot(o,rx,ry,rz);return o
def tball(r,x,y,z,m,p=None,sc=(1,1,1)):return ball(r,(x,-z,y),m,p,(sc[0],sc[2],sc[1]))
def ttube(pts,rad,m,p=None,bev=.05):return tube([(x,-z,y) for x,y,z in pts],rad,m,p,bev)
def tarea(p,to,e,col,size=2,sy=None):return area((p[0],-p[2],p[1]),(to[0],-to[2],to[1]),e,col,size,sy)
CAM=None;FOC=EYE=None
def look(p,l,fov=42,roll=0,up=(0,1,0),focus=None,f=2.8):
    global CAM
    if CAM is None:
        d=bpy.data.cameras.new('c');d.sensor_fit='VERTICAL';d.sensor_height=36;d.clip_end=600;CAM=link(bpy.data.objects.new('c',d));bpy.context.scene.camera=CAM
    c=lambda a:V((a[0],-a[2],a[1]));P,L,U=c(p),c(l),c(up);globals().update(FOC=c(focus) if focus else L,EYE=P);F=(L-P).normalized();X=F.cross(U).normalized();Y=X.cross(F)
    M=mathutils.Matrix((X,Y,-F)).transposed()@mathutils.Matrix.Rotation(roll,3,'Z');CAM.matrix_world=mathutils.Matrix.Translation(P)@M.to_4x4()
    d=CAM.data;d.lens=18/math.tan(math.radians(fov)/2);d.dof.use_dof=f is not None
    if f:d.dof.focus_distance=((c(focus) if focus else L)-P).length;d.dof.aperture_fstop=f
def lampcol(o,c):o.data.color=c
def sky(top,bot,s=1):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;b=t.nodes['Background'];b.inputs[1].default_value=s
    g=t.nodes.new('ShaderNodeTexCoord');x=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeValToRGB');t.links.new(g.outputs['Generated'],x.inputs[0]);t.links.new(x.outputs[2],r.inputs[0]);t.links.new(r.outputs[0],b.inputs[0]);e=r.color_ramp.elements;e[0].position=0;e[0].color=hexc(bot);e[1].position=.55;e[1].color=hexc(top);return b
def painted(n,w,h,f,emit=0,rough=.7):
    """PIL-painted material"""
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(w,h));f(im,ImageDraw.Draw(im),lambda s,b=1:ImageFont.truetype(FONT,s));p=f'/tmp/claude-0/s/924393148190/scratchpad/v5/tex_{n}.png';im.save(p)
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);t.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if emit:t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit
    return m
FONT='/usr/share/fonts/opentype/tlwg/Loma-Bold.otf'
def card(w,h,m,x=0,y=0,z=0,p=None,rx=0,ry=0,rz=0):
    d=bpy.data.meshes.new('q');d.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);u=d.uv_layers.new()
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))):l.uv=c
    d.materials.append(m);o=link(bpy.data.objects.new('q',d),p);pos(o,x,y,z);rot(o,rx,ry,rz);return o
def hide(o,h=True):
    o.hide_render=h
    for c in o.children:hide(c,h)
def rainmat():
    m=bpy.data.materials.get('rain')
    if m:return m
    m=mat('rain',0xe4ecff,.3,emit=.9,alpha=.4);t=m.node_tree;N=t.nodes.new;c=N('ShaderNodeCameraData');q=N('ShaderNodeMapRange');q.inputs[1].default_value=3;q.inputs[2].default_value=6;q.inputs[3].default_value=0;q.inputs[4].default_value=.42;t.links.new(c.outputs['View Distance'],q.inputs[0]);t.links.new(q.outputs[0],t.nodes['Principled BSDF'].inputs['Alpha']);return m
class Rain:
    def __init__(s,n=500,sx=5,zr=(-5,4),H=8,m=None,seed=1):
        s.H=H;r=random.Random(seed);vs=[];fs=[]
        for i in range(n):
            x,y,z=r.uniform(-sx,sx),-r.uniform(*zr),r.uniform(0,H);l=r.uniform(.3,.7);w=.0034
            for k in(-1,0,1):
                q=len(vs);Z=z+k*H;vs+=[(x-w,y,Z),(x+w,y,Z),(x+w+.03,y,Z+l),(x-w+.03,y,Z+l)];fs.append((q,q+1,q+2,q+3))
        d=bpy.data.meshes.new('r');d.from_pydata(vs,[],fs);d.materials.append(m or rainmat());s.o=link(bpy.data.objects.new('r',d))
    def tick(s,t,v=15,x=0,y=0,z=0):s.o.location=(x,-z,y-((t*v)%s.H))
# --- characters ---
def person(o):
    k=o['k'];G=empty();skin=mat('skin'+k,o.get('skin',0xf3b98e),.42,.12,.22);jk=mat('shirt'+k,o['shirt'],.62,bump=.35,bs=55);dk=mat('shirtD'+k,o.get('trim',0x9c3a08),.65,bump=.3,bs=55);pn=mat('pants'+k,o['pants'],.75,bump=.5,bs=80);sh=mat('shoe'+k,o.get('shoe',0xf0f0ee),.4,.3);sd=mat('sole',0x8a8d98,.7);hr=mat('hair'+k,o.get('hair',0x1d1824),.5,.15);J={'root':G}
    jac=o.get('jacket');wh=mat('refl',0xf2f3ee,.3,.4);gr=mat('pack',0x646c7c,.7,bump=.4,bs=60);mt=mat('metal',0xc8ccd4,.25,metal=1)
    B=J['body']=empty(G)
    for s,n in((-1,'legR'),(1,'legL')):
        l=J[n]=empty(B,(s*.25,0,.98));box((.46,.48,.86),(0,0,-.42),pn,l,.1);box((.5,.52,.12),(0,0,-.8),pn,l,.05);box((.48,.62,.2),(0,-.05,-.91),sh,l,.09);box((.5,.65,.07),(0,-.05,-.99),sd,l,.03);box((.3,.06,.05),(0,-.35,-.84),mat('lace',0xd8dbe2,.6),l,.02)
    T=J['torso']=empty(B,(0,0,.98));box((1.02,.58,1.02),(0,0,.52),jk,T,.14,taper=(.94,.94));box((1.06,.62,.13),(0,0,.08),dk,T,.05)
    if jac:
        box((1.045,.602,.09),(0,0,.36),wh,T,.02);box((.045,.03,.86),(0,-.29,.55),mt,T,.01);box((.07,.05,.1),(0,-.31,.86),mt,T,.02)
        for s in(-1,1):box((.11,.04,.86),(s*.31,-.285,.6),gr,T,.02);box((.3,.05,.24),(s*.27,-.288,.21),dk,T,.03);box((.38,.16,.18),(s*.2,-.2,1.05),dk,T,.06,rot=(0,s*.35,0))
        box((.7,.2,.2),(0,.2,1.06),dk,T,.08);box((.84,.36,.86),(0,.46,.56),gr,T,.12);box((.56,.12,.36),(0,.67,.38),mat('pack2',0x4c5264,.7),T,.06);box((.3,.05,.05),(0,.66,.75),wh,T,.02)
    else:
        box((.6,.5,.14),(0,-.02,1.04),dk if 'trim' in o else jk,T,.06)
        for i in range(o.get('buttons',0)):ball(.03,(0,-.295,.85-i*.22),wh,T,(1,.5,1))
    if 'apron' in o:box((.78,.05,.82),(0,-.3,.38),mat('apron',o['apron'],.8,bump=.4,bs=60),T,.04);box((.3,.04,.2),(0,-.335,.3),mat('apron2',0xf7d9cf,.8),T,.02)
    for s,n in((-1,'armR'),(1,'armL')):
        a=J[n]=empty(T,(s*.7,0,.9));box((.4,.44,.78),(0,0,-.26),jk,a,.14)
        if jac:box((.415,.455,.07),(0,0,-.4),wh,a,.02)
        box((.43,.47,.12),(0,0,-.6),dk if (jac or 'trim' in o) else jk,a,.05)
        J[n+'P']=[box((.33,.36,.28),(0,0,-.76),skin,a,.11),box((.12,.14,.2),(-s*.17,-.1,-.76),skin,a,.05)];J[n+'H']=empty(a,(0,0,-.92))
    H=J['head']=empty(T,(0,0,1.08));box((1.04,.96,.94),(0,0,.5),skin,H,.24,seg=8)
    for s in(-1,1):box((.1,.24,.26),(s*.53,.04,.45),skin,H,.05)
    J['F']=Face(H,o.get('hair',0x1d1824));st=o.get('style','messy');r=random.Random(3)
    if not o.get('helmet'):box((1.1,.96,.42),(0,.06,.92),hr,H,.18)
    box((1.08,.42,.8),(0,.32,.66 if not o.get('helmet') else .52),hr,H,.17)
    if st=='messy' and not o.get('helmet'):
        for s in(-1,1):
            for i in range(4):y=-.3+i*.17;tube([(s*.47,y,.98),(s*.575,y-.02,.78),(s*.575,y-.05,.56-.03*i),(s*.53,y-.08,.36+.05*(i%2))],[1.1,1.05,.75,.04],hr,H,.115)
        for i in range(8):
            x=-.44+i*.126;d=r.uniform(-.1,.1);tube([(x*.8,-.05,1.08),(x*1.02,-.46,.98),(x+d,-.54,.81+r.uniform(-.05,.05)),(x+d*1.7+.03,-.545,.68+r.uniform(-.06,.05))],[1.1,1.15,.75,.04],hr,H,.115)
        for i in range(0 if o.get('helmet') else 20):
            a=r.uniform(0,2*PI);q=r.uniform(.05,.44);x,y=q*math.cos(a),q*math.sin(a)*.85+.06;h=r.uniform(.12,.26);tube([(x*.8,y*.8,1.0),(x*1.15,y*1.12,1.12+h*.4),(x*1.5+r.uniform(-.1,.1),y*1.4+r.uniform(-.05,.1),1.1+h)],[1.3,1.0,.06],hr,H,.14)
        for i in range(7):x=-.45+i*.15;tube([(x,.48,.95),(x*1.05,.57,.62),(x*1.1,.6,.34+r.uniform(-.05,.05))],[1.1,.9,.04],hr,H,.12)
    if st=='side':
        for i in range(7):x=.42-i*.13;tube([(.38-i*.03,-.1,1.12),(x+.02,-.45,1.02),(x-.1,-.53,.88-.012*i),(x-.2,-.52,.8)],[1.1,1.1,.8,.05],hr,H,.12)
        for s in(-1,1):box((.13,.5,.42),(s*.51,.08,.8),hr,H,.06)
    if st=='bun':
        ball(.3,(0,.3,1.26),hr,H,(1,1,.85));tube([(-.2,.2,1.12),(0,.1,1.14),(.2,.2,1.12)],[1]*3,mat('tie',0xe05a6a,.5),H,.05)
        for s in(-1,1):
            for i in range(4):tube([(0,-.12,1.12),(s*(.14+i*.09),-.46,1.0),(s*(.3+i*.075),-.5+i*.03,.84),(s*(.46+i*.03),-.42+i*.08,.6)],[1,1,.9,.1],hr,H,.1)
    if o.get('helmet'):
        import bmesh
        w=mat('helm',0xf6f6f0,.18,.8);o2=ball(1,(0,.03,.8),w,H,(.68,.66,.52));b=bmesh.new();b.from_mesh(o2.data);bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<-.02],context='VERTS');b.to_mesh(o2.data);b.free()
        og=mat('helmS',0xf0640f,.3,.6);tube([(.68*math.cos(a),.03+.66*math.sin(a),.8) for a in[q*PI/6 for q in range(12)]],1,og,H,.05,cyc=True);tube([(-.4,-.5,.8),(0,-.72,.79),(.4,-.5,.8)],[.6,1.3,.6],og,H,.07)
        for q in(-1,1):tube([(q*.1,-.6,.93),(q*.12,-.2,1.27),(q*.12,.3,1.27),(q*.1,.62,.95)],1,og,H,.028);box((.05,.05,.5),(q*.545,-.1,.42),mat('strap',0x22242c,.6),H,.015)
    return J
class Face:
    def __init__(s,H,hc):
        y=-.482;s.y=y;ew=mat('eyeW',0xf6f6fa,.45,.15);ir=mat('iris',0x5a2c12,.5);ir2=mat('iris2',0x9a5a28,.5);pu=mat('pupil',0x070405,.5);hl=mat('hl',0xffffff,.4,emit=1.6);br=mat('brow%x'%hc,hc,.5);mo=mat('mouth',0x4a1018,.5);tn=mat('tongue',0xe0606a,.4,.3);te=mat('teeth',0xfaf6ee,.35,.3);li=mat('lid',0x1a1014,.5);bl=mat('blush',0xff7a5c,.7,alpha=.25);tr=mat('tear',0xbfe6ff,.05,.8,emit=.35,alpha=.75)
        s.e=[];s.sh=[];s.b=[];s.tears=[];s.bl=[]
        for q in(-1,1):
            x=q*.215;E=empty(H,(x,y,.5));ball(1,(0,0,0),ew,E,(.13,.035,.168));I=empty(E);ball(1,(0,-.022,0),ir,I,(.092,.02,.12));ball(1,(0,-.03,-.035),ir2,I,(.062,.016,.07));ball(1,(0,-.036,.005),pu,I,(.054,.014,.074));ball(1,(.032,-.05,.05),hl,I,(.027,.006,.034));ball(1,(-.03,-.048,-.05),hl,I,(.013,.005,.015))
            tube([(-.133,-.012,.075),(-.065,-.03,.153),(.065,-.03,.153),(.133,-.012,.075)],[.6,1,1,.6],li,E,.017);s.e.append((E,I))
            s.sh.append(tube([(x-.12,y-.012,.5),(x,y-.03,.455),(x+.12,y-.012,.5)],[.6,1,.6],li,H,.017))
            b=empty(H,(x,y-.02,.77));tube([(-.12,.0,0),(0,-.015,.012),(.12,.005,0)],[.75,1.1,.75],br,b,.027);s.b.append(b)
            s.tears.append(ball(1,(q*.23,y-.03,.35),tr,H,(.05,.014,.022)));s.bl.append(ball(1,(q*.35,y+.012,.325),bl,H,(.09,.012,.05)))
        s.m=tube([(-.13,y-.004,.25),(-.05,y-.016,.23),(.05,y-.016,.23),(.13,y-.004,.25)],[.5,1,1,.5],mo,H,.018)
        s.o=empty(H,(0,y,.215));ball(1,(0,0,0),mo,s.o,(.105,.026,.09));ball(1,(0,-.014,-.045),tn,s.o,(.066,.018,.032));box((.12,.012,.028),(0,-.022,.055),te,s.o,.008)
    def draw(s,eye=1,brow=0,browY=0,mouth=0,smile=.4,lx=0,ly=0,wet=0):
        c=eye<=.25
        for (E,I),sh,b,q in zip(s.e,s.sh,s.b,(-1,1)):
            hide(E,c);hide(sh,not c);E.scale=(1+.06*max(0,eye-1),1,max(.3,min(1.22,eye)));k=.72 if eye>1.15 else 1;I.scale=(k,1,k/max(.5,min(1.22,eye))*min(1,max(.6,eye)));I.location=(lx*.035,0,-ly*.045)
            b.location.z=.765+browY*.045;b.rotation_euler=(0,q*(brow*-.32),0)
            if c:
                p=sh.data.splines[0].bezier_points;p[1].co.z=.5+(.05 if smile>.3 else -.045)
        for t in s.tears:hide(t,not wet)
        for t in s.bl:hide(t,smile<.5)
        op=mouth>.12;hide(s.o,not op);hide(s.m,op)
        if op:s.o.scale=(1.05-.2*mouth,1,.28+.72*mouth)
        else:
            for p,(x,e) in zip(s.m.data.splines[0].bezier_points,((-.13,1),(-.05,0),(.05,0),(.13,1))):p.co.z=.235+(e*.035*smile if e else -.014*smile)
def pose(J,**k):
    for n in('body','legL','legR','torso','armL','armR','head'):rot(J[n],*k.get(n,(0,0,0)))
    J['body'].location=(0,0,0)
def use(J,x,y,z,ry=0):pos(J['root'],x,y,z);rot(J['root'],0,ry,0);pose(J)
def walk(J,ph,a=.6):
    s=math.sin(ph)*a;J['legL'].rotation_euler[0]=s;J['legR'].rotation_euler[0]=-s;J['body'].location.z=abs(math.cos(ph))*.06
OUT={'nt':dict(k='N',shirt=0xf0640f,pants=0x2a3c74,jacket=1),'ride':dict(k='N',shirt=0xf0640f,pants=0x2a3c74,jacket=1,helmet=1),'ren':dict(k='R',shirt=0x8d919c,pants=0x4a4038,trim=0x5d616c),
'kan':dict(k='K',shirt=0xf4f4f6,pants=0x3d4b66,hair=0x7a4524,style='side',trim=0xdfe6f0,buttons=4),'cus':dict(k='C',shirt=0xeeeee6,pants=0x5a6a58,hair=0x2a2220,style='side',skin=0xd99a6c,shoe=0x4a3a30,trim=0xc9c9be),'mom':dict(k='M',trim=0xe0bf58,shirt=0xf3d877,pants=0x6a5a80,style='bun',apron=0xe8877a,skin=0xf0b48c)}
def mkkiller():
    G,J=killer();J['root']=G;gv=bpy.data.materials['glove'].node_tree.nodes['Principled BSDF'].inputs;gv['Base Color'].default_value=hexc(0x363a4a);gv['Roughness'].default_value=.6
    J['armR'].children[-1].scale=(1.45,1.45,1.45)
    sv=bpy.data.materials['silver'].node_tree.nodes['Principled BSDF'].inputs;sv['Emission Color'].default_value=hexc(0xcfe0ff);sv['Emission Strength'].default_value=.22
    c=bpy.data.materials['coat'].node_tree.nodes['Principled BSDF'].inputs;c['Base Color'].default_value=hexc(0x1b1f2e);c['Roughness'].default_value=.38
    m=mat('smile',0xb8c4dc,.5,emit=.9);J['smile']=tube([(-.17,-.37,.36),(-.06,-.41,.29),(.08,-.41,.29),(.19,-.36,.4)],[.3,1,1,.2],m,J['head'],.014);hide(J['smile']);return J
def bolt(x,z,y0,y1,seed,w=.09):
    r=random.Random(seed);m=mat('bolt',0xcfe0ff,.3,emit=45);E=empty();n=11
    def arm(px,py,pz,L,n,w,dep):
        P=[(px,py,pz)]
        for i in range(n):px+=r.uniform(-1,1)*L*.75;py-=L*r.uniform(.6,1.2);P.append((px,py,pz))
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];vs=[];q=w*(1-i/(n+1));q2=w*(1-(i+1)/(n+1));d=bpy.data.meshes.new('b');d.from_pydata([(a[0]-q,-a[2],a[1]),(a[0]+q,-a[2],a[1]),(b[0]+q2,-b[2],b[1]),(b[0]-q2,-b[2],b[1])],[],[(0,1,2,3)]);d.materials.append(m);link(bpy.data.objects.new('b',d),E)
            if dep and r.random()<.42:arm(b[0],b[1],pz,L*.6,5,w*.45,0)
    arm(x,y0,z,(y0-y1)/n,n,w,1);return E
