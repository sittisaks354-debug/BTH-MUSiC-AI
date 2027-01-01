import rig
from rig import *
def multi(boxes,m,p=None,bev=0):
    vs=[];fs=[]
    for (x,y,z),(a,b,c) in boxes:
        k=len(vs);a,b,c=a/2,b/2,c/2;vs+=[(x-a,y-b,z-c),(x+a,y-b,z-c),(x+a,y+b,z-c),(x-a,y+b,z-c),(x-a,y-b,z+c),(x+a,y-b,z+c),(x+a,y+b,z+c),(x-a,y+b,z+c)];fs+=[tuple(k+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    d=bpy.data.meshes.new('m');d.from_pydata(vs,[],fs);d.materials.append(m);o=link(bpy.data.objects.new('m',d),p)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
def blades(L,m,p):
    vs=[];fs=[];S=8
    for pts,w in L:
        P=[V(q) for q in pts];n=len(P)-1;Q=[]
        for i in range(S+1):
            u=i/S*n;k=min(n-1,int(u));u-=k;a,bb,c,d=P[max(0,k-1)],P[k],P[k+1],P[min(n,k+2)];Q.append(.5*((2*bb)+(c-a)*u+(2*a-5*bb+4*c-d)*u*u+(3*bb-a-3*c+d)*u**3))
        k0=len(vs)
        for i,q in enumerate(Q):
            d=(Q[min(S,i+1)]-Q[max(0,i-1)]).normalized();out=(q-V((0,0,.45)));out=(out-d*out.dot(d)).normalized();s=d.cross(out).normalized();x=i/S;r=1.22*w*(.55+.6*x if x<.45 else .82*(1-((x-.45)/.55)**1.7)+.004)
            vs+=[q-s*r,q-s*r*.45+out*r*.5,q+out*r*.72,q+s*r*.45+out*r*.5,q+s*r,q-out*r*.3]
        for i in range(S):
            for a in range(6):e=(a+1)%6;fs.append((k0+i*6+a,k0+i*6+e,k0+i*6+6+e,k0+i*6+6+a))
    d=bpy.data.meshes.new('hair');d.from_pydata([tuple(v) for v in vs],[],fs);d.polygons.foreach_set('use_smooth',[True]*len(fs));d.materials.append(m);return link(bpy.data.objects.new('hair',d),p)
def _tile():
    p='/tmp/claude-0/s/924393148190/scratchpad/v5/stone.png'
    import os
    if os.path.exists(p):return p
    from PIL import Image,ImageDraw,ImageFilter,ImageChops
    W=2048;C=4;R=8;w=W//C;h=W//R;rr=random.Random(3);tint=Image.new('L',(W,W),0);mask=Image.new('L',(W,W),0);dt=ImageDraw.Draw(tint);dm=ImageDraw.Draw(mask)
    for y in range(R):
        for x in range(C):
            v=rr.randint(60,255);dx=(w//2 if y%2 else 0)+0;x0=x*w+dx;j=[rr.randint(-7,7) for _ in range(4)]
            for o in(0,-W):q=[x0+o+15+j[0],y*h+14+j[1],x0+o+w-15+j[2],(y+1)*h-14+j[3]];dt.rectangle([x0+o,y*h,x0+o+w,(y+1)*h],fill=v);dm.rounded_rectangle(q,46,fill=255)
    m1=mask.filter(ImageFilter.GaussianBlur(3));hi=mask.filter(ImageFilter.GaussianBlur(15));Image.merge('RGB',(tint,m1,hi)).save(p);return p
def brick(n,c1,c2,mort,sc=1,floor=False,rough=.75,bw=.9,bh=.45,wetness=0):
    m=bpy.data.materials.get(n)
    if m:return m
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;L=t.links;b=t.nodes['Principled BSDF'];N=t.nodes.new;co=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');cb=N('ShaderNodeCombineXYZ');L.new(co.outputs['Position'],sp.inputs[0])
    def M(op,a,v=None):
        q=N('ShaderNodeMath');q.operation=op;L.new(a,q.inputs[0])
        if v is not None:
            if hasattr(v,'default_value'):L.new(v,q.inputs[1])
            else:q.inputs[1].default_value=v
        return q.outputs[0]
    if floor:u,v=sp.outputs[0],sp.outputs[1]
    else:u,v=M('ADD',sp.outputs[0],sp.outputs[1]),sp.outputs[2]
    L.new(M('DIVIDE',u,bw*4),cb.inputs[0]);L.new(M('DIVIDE',v,bh*8),cb.inputs[1])
    im=N('ShaderNodeTexImage');im.image=bpy.data.images.load(_tile(),check_existing=True);im.image.colorspace_settings.name='Non-Color';L.new(cb.outputs[0],im.inputs[0]);s=N('ShaderNodeSeparateColor');L.new(im.outputs[0],s.inputs[0])
    def mix(fac,a,c):
        q=N('ShaderNodeMix');q.data_type='RGBA';L.new(fac,q.inputs[0])
        for k,z in((6,a),(7,c)):
            if hasattr(z,'links'):L.new(z,q.inputs[k])
            else:q.inputs[k].default_value=z
        return q.outputs[2]
    no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=4;L.new(co.outputs['Position'],no.inputs['Vector'])
    base=mix(s.outputs[0],hexc(c2),hexc(c1));dk=hexc(c2);base=mix(M('MULTIPLY',no.outputs[0],.55),base,(dk[0]*.62,dk[1]*.6,dk[2]*.72,1));L.new(mix(s.outputs[1],hexc(mort),base),b.inputs['Base Color'])
    h=M('ADD',M('MULTIPLY',s.outputs[2],1),M('MULTIPLY',no.outputs[0],.22));u2=N('ShaderNodeBump');u2.inputs['Strength'].default_value=1;u2.inputs['Distance'].default_value=.07;L.new(h,u2.inputs['Height']);L.new(u2.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=rough
    if wetness:
        x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=.45;x.inputs['Detail'].default_value=3;L.new(co.outputs['Position'],x.inputs['Vector']);q=N('ShaderNodeMapRange');q.inputs[1].default_value=.46;q.inputs[2].default_value=.6;q.inputs[3].default_value=.1;q.inputs[4].default_value=.55;L.new(x.outputs[0],q.inputs[0]);L.new(q.outputs[0],b.inputs['Roughness'])
    return m
def cloth(n,h,dirt=.5,sc=3):
    """woven fabric: blotchy tone, folds"""
    m=bpy.data.materials.get(n)
    if m:return m
    m=mat(n,h,.82);t=m.node_tree;L=t.links;b=t.nodes['Principled BSDF'];N=t.nodes.new;co=N('ShaderNodeTexCoord');a=N('ShaderNodeTexNoise');a.inputs['Scale'].default_value=sc;a.inputs['Detail'].default_value=5;a.inputs['Distortion'].default_value=.8;L.new(co.outputs['Object'],a.inputs['Vector']);r=N('ShaderNodeValToRGB');c=hexc(h);e=r.color_ramp.elements;e[0].position=.3;e[1].position=.68;k=1-dirt*.75;e[0].color=(c[0]*k,c[1]*k*.92,c[2]*k,1);e[1].color=(min(1,c[0]*1.12),min(1,c[1]*1.12),min(1,c[2]*1.12),1);L.new(a.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=90;L.new(co.outputs['Object'],w.inputs['Vector']);q=N('ShaderNodeMath');q.operation='MULTIPLY_ADD';L.new(w.outputs[0],q.inputs[0]);q.inputs[1].default_value=.12;L.new(a.outputs[0],q.inputs[2]);u=N('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.09;L.new(q.outputs[0],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal']);return m
class Face:
    def __init__(s,H,hc,ec=0x7a4418,glow=0):
        y=-.462;s.y=y;W=mat('eyeW',0xffffff,.6);ir=mat('iris%x'%ec,ec,.6);i2=mat('irisB%x'%ec,min(0xffffff,ec+0x3a2a18),.6);pu=mat('pupil',0x0c0608,.6);hl=mat('hl',0xffffff,.4,emit=1.3);k=mat('lash',0x140e14,.6);br=mat('brow%x'%hc,hc,.7);mo=mat('mouth',0x4a1018,.6);tn=mat('tongue',0xe0606a,.6);te=mat('teeth',0xffffff,.5);bl=mat('blush',0xff7a5c,.8,alpha=.3);_=0;tr=mat('tear',0x9fdcff,.1,.6,emit=.6,alpha=.85);sw=mat('irisG',0x35c8ff,.4,emit=5)
        s.e=[];s.sh=[];s.b=[];s.tears=[];s.bl=[];B=lambda sz,l,m,p,r=.008,rt=0:box(sz,l,m,p,r,rot=(0,rt,0),seg=1)
        for q in(-1,1):
            E=empty(H,(q*.225,y,.47));B((.215,.012,.27),(0,0,0),W,E,.03);I=empty(E,(-q*.012,-.008,-.012));B((.142,.012,.225),(0,0,0),sw if glow and q<0 else ir,I,.03);B((.104,.012,.085),(0,-.004,-.055),sw if glow and q<0 else i2,I,.02);B((.07,.012,.115),(0,-.007,.01),pu,I,.02);B((.05,.012,.058),(.035,-.011,.058),hl,I,.012);B((.025,.012,.028),(-.035,-.011,-.06),hl,I,.006)
            B((.262,.03,.05),(0,-.012,.137),k,E,.012,q*.06);B((.05,.024,.075),(q*.12,-.01,.105),k,E,.01,q*.3);B((.15,.016,.014),(0,-.004,-.137),k,E,.004);s.e.append((E,I))
            c=empty(H,(q*.225,y,.44));B((.12,.02,.034),(-.05,-.01,0),k,c,.008,.3);B((.12,.02,.034),(.05,-.01,0),k,c,.008,-.3);s.sh.append(c)
            b=empty(H,(q*.225,y-.006,.72));B((.23,.026,.045),(0,0,0),br,b,.01);s.b.append(b);s.tears.append(B((.075,.02,.05),(q*.25,y-.012,.345),tr,H,.018));s.bl.append(B((.15,.008,.06),(q*.345,y-.001,.275),bl,H,.02))
        s.m=tube([(-.1,y-.008,.2),(-.04,y-.014,.19),(.04,y-.014,.19),(.1,y-.008,.2)],[.8,1,1,.8],k,H,.013)
        s.o=empty(H,(0,y-.004,.18));B((.2,.016,.15),(0,0,0),mo,s.o,.035);B((.165,.016,.036),(0,-.006,.05),te,s.o,.008);B((.11,.016,.045),(0,-.006,-.045),tn,s.o,.015)
        s.g=empty(H,(0,y-.004,.19));B((.25,.016,.12),(0,0,0),k,s.g,.02);[B((.05,.016,.044),(-.087+i*.058,-.007,z),te,s.g,.004) for i in range(4) for z in(-.024,.024)]
    def draw(s,eye=1,brow=0,browY=0,mouth=0,smile=.4,lx=0,ly=0,wet=0,grit=0):
        c=eye<=.25
        for (E,I),sh,b,q in zip(s.e,s.sh,s.b,(-1,1)):
            hide(E,c);hide(sh,not c);E.scale=(1,1,max(.35,min(1.16,eye)));k=.74 if eye>1.15 else 1;I.scale=(k,1,k);I.location.x=-q*.012+lx*.034;I.location.z=-.012-ly*.03
            b.location.z=.725+browY*.05-max(0,brow)*.03;b.rotation_euler=(0,q*(brow*-.36),0);sh.scale=(1,1,-1 if smile>.3 else 1)
        for t in s.tears:hide(t,not wet)
        for t in s.bl:hide(t,True)
        op=mouth>.12;hide(s.o,not op or grit);hide(s.g,not grit);hide(s.m,op or grit)
        if op:s.o.scale=(1.1-.25*mouth,1,.3+.85*mouth)
        for p,(x,e) in zip(s.m.data.splines[0].bezier_points,((-.1,1),(-.04,0),(.04,0),(.1,1))):p.co.z=.19+(e*.035*smile if e else -.012*smile)
def stitch(a,b,n,p,m=None,w=.012,y=0):
    a,b=V(a),V(b);d=b-a;v=abs(d.z)>abs(d.x);L=d.length/n*.55;return multi([(tuple(a+d*((i+.5)/n)),((w,.01,L) if v else (L,.01,w))) for i in range(n)],m or mat('st_',0xf7d7a0,.8),p)
def patch(p,x,y,z,s,c,rt=0):
    g=empty(p,(x,y,z),(0,rt,0));box((s,.014,s),(0,0,0),mat('pt%x'%c,c,.9,bump=.5,bs=60),g,.004,seg=1);k=s/2;[stitch(a,b,4,g) for a,b in(((-k,-.01,k),(k,-.01,k)),((-k,-.01,-k),(k,-.01,-k)),((-k,-.01,-k),(-k,-.01,k)),((k,-.01,-k),(k,-.01,k)))]
def hairdo(H,o):
    st=o.get('style','messy');hc=o.get('hair',0x1b1722);hr=mat('hair'+o['k'],hc,.42,.12);r=random.Random(7);L=[];hel=o.get('helmet')
    if hel:box((1.04,.4,.5),(0,.27,.55),hr,H,.1);z=.62
    else:box((1.03,.95,.3),(0,.02,.84),hr,H,.13);box((1.03,.5,.6),(0,.25,.62),hr,H,.13)
    def rim(a,e=.55):c,s=math.cos(a),math.sin(a);k=e/max(abs(c),abs(s)*1.06);k=min(k,e*1.2);return c*k,s*k
    def strand(a,ln,w,up,out,sw=0,cr=(0,.06)):
        x,y=rim(a);L.append(([(cr[0]+x*.12,cr[1]+y*.12,1.02+up*.5),(cr[0]*.5+x*.62,cr[1]*.5+y*.62,1.06+up),(x*1.0+sw*.3,y*1.0,.93+up*.35),(x*(1.04+out*.5)+sw*.7,y*(1.04+out*.5),(.93+ln)/2),(x*(1.03+out)+sw,y*(1.03+out),ln)],w))
    if st=='messy' or hel:
        for i in range(150):
            a=r.uniform(0,2*PI);s=math.sin(a);fr=s<-.62;ln=r.uniform(.6,.76) if fr else (r.uniform(.3,.48) if s<.45 else r.uniform(.2,.36))
            if fr and abs(math.cos(a))>.5:ln-=.1
            if hel and fr:continue
            strand(a,ln,r.uniform(.034,.056),0 if hel else r.uniform(.0,.09),r.uniform(.0,.1),r.uniform(-.07,.07))
        if not hel:
            for i in range(60):
                a=r.uniform(0,2*PI);q=r.uniform(.02,.4);x,y=rim(a,q);dx,dy=math.cos(a),math.sin(a);h=r.uniform(.12,.27);e=r.uniform(.1,.24);L.append(([(x*.7,y*.7,.98),(x+dx*.02,y+dy*.02,1.05+h*.45),(x+dx*e*.5,y+dy*e*.5,1.05+h*.95),(x+dx*e,y+dy*e,1.03+h*.95)],r.uniform(.036,.056)))
    if st=='side':
        for i in range(130):
            a=r.uniform(0,2*PI);s=math.sin(a);fr=s<-.62;ln=r.uniform(.72,.84) if fr else (r.uniform(.5,.62) if s<.45 else r.uniform(.34,.46));strand(a,ln,r.uniform(.036,.055),r.uniform(.03,.13),r.uniform(0,.06),-.16 if fr else r.uniform(-.03,.03),(.26,.05))
        for i in range(34):x=.42-i*.026;L.append(([(.4-i*.01,-.3+r.uniform(-.1,.2),1.04),(x,-.42,1.17+r.uniform(-.02,.05)),(x-.12,-.55,1.06),(x-.26,-.55,.9)],.05))
    if st=='bun':
        box((.4,.38,.34),(0,.2,1.22),hr,H,.13);box((.46,.44,.08),(0,.2,1.07),mat('tie',0xe05a6a,.6),H,.03)
        for i in range(120):
            a=r.uniform(0,2*PI);x,y=rim(a,.545);z=.74+.1*abs(math.cos(a)) if math.sin(a)<-.5 else r.uniform(.3,.45);z=z-.3*(math.sin(a)<-.5 and abs(math.cos(a))>.66);L.append(([(x*1.02,y*1.02,z),(x*1.04,y*1.04,.9),(x*.75,y*.75+.05,1.07),(x*.2,y*.2+.2,1.12)][::-1],r.uniform(.04,.06)))
        for i in range(26):a=r.uniform(0,2*PI);b2=r.uniform(-.1,.1);L.append(([(.1*math.cos(a),.2+.1*math.sin(a),1.42),(.23*math.cos(a),.2+.22*math.sin(a),1.34),(.24*math.cos(a+b2*3),.2+.23*math.sin(a+b2*3),1.18),(.18*math.cos(a+b2*5),.2+.18*math.sin(a+b2*5),1.08)],.05))
    blades(L,hr,H)
def person(o):
    k=o['k'];G=empty();skin=mat('skin'+k,o.get('skin',0xf0ad7c),.6);jk=cloth('shirt'+k,o['shirt']);dk=cloth('shirtD'+k,o.get('trim',0x8a3208));pn=cloth('pants'+k,o['pants'],.65);sh=mat('shoe'+k,o.get('shoe',0xf0f0ee),.5);sd=mat('sole',0x3a3c4a,.8);J={'root':G};jac=o.get('jacket');wh=mat('refl',0xf4f6ee,.35,emit=.15);gr=mat('pack',0x58607a,.8,bump=.3,bs=60);mt=mat('metal',0xc8ccd4,.25,metal=1);r=.035;f=-.275
    B=J['body']=empty(G)
    for s,n in((-1,'legR'),(1,'legL')):
        l=J[n]=empty(B,(s*.262,0,.98));box((.51,.53,.8),(0,0,-.38),pn,l,r);box((.535,.555,.1),(0,0,-.7),mat('cuff'+k,o['pants']+0x101010,.8),l,.02);box((.53,.62,.2),(0,-.03,-.86),sh,l,.03);box((.55,.66,.07),(0,-.035,-.955),sd,l,.015);multi([((0,-.345,-.8),(.3,.01,.022)),((0,-.345,-.86),(.3,.01,.022))],mat('lace',0xb8c0d0,.7),l);stitch((s*.2,-.27,-.05),(s*.2,-.27,-.62),7,l,mat('st2',0x8fa8e0,.8))
    T=J['torso']=empty(B,(0,0,.98));box((1.05,.54,1.05),(0,0,.52),jk,T,r);box((1.07,.565,.1),(0,0,.05),dk,T,.02)
    if jac:
        box((1.065,.555,.075),(0,0,.34),wh,T,.01);box((.035,.02,.9),(0,f-.004,.56),mt,T,.004);box((.06,.03,.09),(0,f-.015,.88),mt,T,.01);stitch((-.055,f-.004,.12),(-.055,f-.004,.98),11,T);stitch((.055,f-.004,.12),(.055,f-.004,.98),11,T)
        for s in(-1,1):box((.12,.03,.94),(s*.33,f-.01,.58),gr,T,.012);box((.3,.03,.2),(s*.25,f-.008,.19),dk,T,.012);stitch((s*.25-.12,f-.026,.26),(s*.25+.12,f-.026,.26),6,T);box((.42,.14,.14),(s*.22,-.2,1.05),dk,T,.03,rot=(0,s*.3,0));box((.15,.04,.09),(s*.33,f-.02,.72),mt,T,.01)
        box((.86,.34,.82),(0,.44,.57),gr,T,.05);box((.6,.12,.36),(0,.65,.4),mat('pack2',0x444c64,.8),T,.03);box((.88,.36,.14),(0,.44,.94),mat('pack2',0,0),T,.03);multi([((0,.715,.5),(.4,.01,.03))],wh,T);box((.12,.02,.12),(-.23,f-.02,.8),mat('badge',0xffcf40,.4,emit=.4),T,.02,rot=(0,PI/4,0))
    else:
        box((.62,.48,.1),(0,-.02,1.06),dk,T,.03)
        if o.get('buttons'):box((.09,.02,.94),(0,f-.003,.56),mat('plk'+k,0xe4e8f0,.8),T,.006);multi([((0,f-.018,.88-i*.2),(.045,.012,.045)) for i in range(4)],mat('btn',0x3a4a6a,.4),T)
        if o.get('belt'):box((1.075,.57,.11),(0,0,.13),mat('blt',0x4a2f1e,.6),T,.015);box((.17,.04,.15),(0,f-.02,.13),mat('gold',0xe8b040,.3,metal=1),T,.02);patch(T,-.28,f-.008,.42,.24,0x9a8a6a,.1);patch(T,.27,f-.008,.75,.2,0x5a6a8a,-.12)
        if k=='R':
            sc=mat('scarf',0x55607a,.85,bump=.4,bs=40);box((1.0,.66,.17),(0,-.02,1.03),sc,T,.05,rot=(.05,.04,0));box((.8,.62,.13),(0,-.04,1.14),sc,T,.04,rot=(-.04,-.05,0));multi([((x,.36+.03*(i%2),.35-.05*(i%3)),(.2,.03,1.35)) for i,x in enumerate((-.42,-.21,0,.21,.42))],mat('cape',0x464e68,.9,bump=.3,bs=30),T)
        if k=='C':stitch((-.4,f-.004,.9),(.4,f-.004,.9),10,T,mat('st3',0xb0b0a4,.8));box((.34,.02,.2),(0,f-.006,.6),mat('cprint',0xd84a3a,.8),T,.01)
    if 'apron' in o:box((.8,.03,.86),(0,f-.012,.42),mat('apron',o['apron'],.85,bump=.3,bs=60),T,.012);box((.34,.02,.22),(0,f-.032,.3),mat('apron2',0xf7d9cf,.85),T,.01);stitch((-.36,f-.03,.8),(.36,f-.03,.8),9,T);stitch((-.14,f-.045,.38),(.14,f-.045,.38),5,T)
    for s,n in((-1,'armR'),(1,'armL')):
        a=J[n]=empty(T,(s*.785,0,.9));box((.5,.52,.74),(0,0,-.24),jk,a,r)
        if jac:box((.515,.535,.065),(0,0,-.36),wh,a,.01)
        box((.525,.545,.12),(0,0,-.57),dk,a,.02);stitch((-.2,-.264,.06),(.2,-.264,.06),6,a);J[n+'P']=[box((.47,.49,.3),(0,0,-.77),skin,a,.045)];J[n+'H']=empty(a,(0,-.02,-.94))
    if jac:
        gv=cloth('glove'+k,0x2b2a36);le=cloth('leather',0x6a3d22,.6)
        for n in('armR','armL'):a=J[n];q=-1 if n=='armR' else 1;box((.5,.52,.2),(0,0,-.72),gv,a,.03);box((.52,.54,.05),(0,0,-.69),le,a,.01);box((.12,.03,.1),(0,-.275,-.69),mt,a,.01);patch(a,q*.05,-.268,-.12,.2,0xd8c8a0,.12) if q>0 else None;J[n+'P'].append(box((.38,.02,.012),(0,-.248,-.87),mat('fing',0xa0603c,.8),a,.002))
        for n in('legR','legL'):l=J[n];q=-1 if n=='legR' else 1;box((.4,.05,.3),(0,-.27,-.36),gv,l,.04);stitch((-.15,-.3,-.24),(.15,-.3,-.24),5,l);stitch((-.15,-.3,-.48),(.15,-.3,-.48),5,l);box((.06,.36,.32),(q*.265,0,-.3),pn,l,.02);box((.07,.38,.08),(q*.27,0,-.17),gv,l,.015)
        box((1.09,.58,.12),(0,0,.0),le,T,.02);box((.2,.05,.15),(0,-.3,0),mat('gold',0xe8b040,.3,metal=1),T,.02);box((.26,.16,.26),(-.42,-.3,-.09),le,T,.03);box((.28,.18,.1),(-.42,-.3,.02),gv,T,.02);box((.04,.03,.05),(-.42,-.4,-.03),mt,T,.008)
        hd=dk;box((1.02,.74,.2),(0,.05,1.03),hd,T,.07);box((.88,.6,.16),(0,.12,1.15),hd,T,.06)
        for s in(-1,1):tube([(s*.16,-.33,1.0),(s*.17,-.35,.84),(s*.15,-.34,.7)],1,wh,T,.017)
    H=J['head']=empty(T,(0,-.02,1.07));H.scale=(.83,.83,.83);box((1.0,.92,.92),(0,0,.46),skin,H,.055,seg=3);J['F']=Face(H,o.get('hair',0x1b1722),o.get('eye',0x7a4418),k=='R' and o.get('glow',0));hairdo(H,o)
    if o.get('helmet'):
        w=mat('helm',0xf6f6f0,.3,.5);og=mat('helmS',0xf0640f,.4,.4);box((1.16,1.08,.34),(0,.04,.94),w,H,.12);box((.9,.84,.12),(0,.04,1.14),w,H,.05);box((1.2,1.12,.08),(0,.04,.79),og,H,.03);box((.9,.26,.06),(0,-.62,.8),og,H,.025);box((.24,1.1,.3),(0,.04,1.0),og,H,.05)
        for q in(-1,1):box((.03,.09,.55),(q*.515,-.05,.45),mat('strap',0x22242c,.7),H,.006)
    return J
def mkkiller():
    K=cloth('coat',0x2a2946,.5);K2=cloth('coat2',0x3d3766,.55);bl=mat('kbelt',0x3a2a3a,.6);vo=mat('void',0x000000,1);gl=mat('glove',0x2c2a3c,.6);sv=mat('silver',0xdfe6f2,.2,metal=1,emit=.25);rd=mat('eyeR',0xff2a18,.4,emit=5);G=empty();J={'root':G};r=.04
    box((1.12,.72,1.0),(0,0,.6),K,G,r,taper=(.95,.86));box((1.08,.62,1.1),(0,0,1.55),K,G,r);rr=random.Random(4)
    multi([((-.52+i*.115,-.37+.03*(i%2),.5-.05*rr.random()),(.1,.03,.95+.12*rr.random())) for i in range(10)],K2,G);multi([((-.54+i*.12,.38+.03*(i%2),1.2),(.11,.03,2.2+.2*rr.random())) for i in range(10)],K2,G)
    box((1.12,.68,.13),(0,0,1.08),bl,G,.02);box((.2,.05,.18),(0,-.35,1.08),sv,G,.02);box((.12,.7,1.3),(.1,0,1.6),bl,G,.02,rot=(0,.6,0));stitch((-.3,-.315,1.2),(-.3,-.315,2.0),9,G,mat('stk',0x6a6a9a,.8))
    for s,n in((-1,'armR'),(1,'armL')):
        a=J[n]=empty(G,(s*.8,0,2.0));box((.54,.58,.86),(0,0,-.3),K,a,r);box((.62,.66,.22),(0,0,.08),K2,a,.05);box((.57,.61,.1),(0,0,-.66),bl,a,.02);box((.48,.5,.34),(0,0,-.86),gl,a,.05);J[n+'H']=empty(a)
        if s<0:
            g=J['ring']=empty(a,(0,0,-.88))
            for z,rt in((-.06,.05),(.05,-.05)):
                for q in(-1,1):box((.58,.06,.07),(0,q*.28,z),sv,g,.02,rot=(0,rt,0));box((.06,.6,.07),(q*.27,0,z),sv,g,.02,rot=(rt,0,0))
            hd=empty(g,(.0,-.38,-.02),(PI/2-.3,0,0));hd.scale=(1.75,1.5,1.75);box((.2,.26,.15),(0,0,0),sv,hd,.035,taper=(.8,.9));box((.13,.14,.07),(0,-.17,-.02),sv,hd,.02);[box((.045,.05,.045),(q*.07,-.1,.07),rd,hd,.01) for q in(-1,1)];[box((.02,.03,.08),(q*.04,-.22,-.07),mat('fang',0xffffff,.4),hd,.004) for q in(-1,1)]
    H=J['head']=empty(G,(0,0,2.12));H.scale=(.9,.9,.9);box((.94,.8,.92),(0,.08,.48),vo,H,.02)
    for s in(-1,1):box((.16,1.06,1.1),(s*.56,.02,.5),K,H,.05,rot=(0,s*-.07,0));box((.15,.12,.95),(s*.5,-.52,.47),K2,H,.03,rot=(0,s*-.12,0));box((.5,.3,.14),(s*.25,-.42,1.02),K2,H,.04,rot=(0,s*.32,0));box((.62,1.0,.16),(s*.27,.06,1.07),K,H,.05,rot=(0,s*.3,0))
    box((1.16,.2,1.1),(0,.54,.5),K,H,.05);box((.4,.5,.4),(0,.5,1.05),K,H,.08,rot=(-.5,0,0));box((1.24,1.0,.2),(0,.0,-.02),K2,H,.05)
    J['eyes']=empty(H);[box((.17,.03,.05),(s*.2,-.35,.52),mat('kEye',0xa030ff,.4,emit=4),J['eyes'],.01,rot=(0,s*-.25,0)) for s in(-1,1)]
    J['smile']=empty(H);n=9;ms=mat('smile',0xd8b8ff,.5,emit=3)
    for i in range(n):
        x=-.32+.64*i/(n-1);q=abs(x)/.32;h=.105*(1-q**2.2)+.03;box((.06,.03,h),(x,-.35,.23+.13*q**1.8),ms,J['smile'],.004,rot=(0,-math.copysign(q*.5,x),0),taper=(1,1) if i%2 else (.55,1))
    hide(J['smile']);return J
OUT=dict(rig.OUT);OUT['ren']=dict(k='R',shirt=0x59627e,pants=0x3a3340,trim=0x3d4560,belt=1,shoe=0x5a3f2e);OUT['hero']=dict(OUT['ren'],glow=1);OUT['cus']=dict(OUT['cus'],skin=0xc98456)
class Ribbons:
    """glowing light trails that spiral round a point; grow with t"""
    C=[0x0a90ff,0x7a18ff,0xffa000,0xff1838,0x08e878,0x2038ff]
    def __init__(s,n=9,h=5,seed=2,cols=None):
        r=random.Random(seed);s.o=[];cols=cols or s.C
        for i in range(n):
            a0=r.uniform(0,2*PI);tw=r.uniform(1.0,1.9)*(1 if i%3 else -1);R0=r.uniform(1.0,1.7);z0=r.uniform(-.2,.8);P=[]
            for j in range(9):q=j/8;a=a0+tw*2*PI*q*.8;R=R0*(1+.9*q*q);P.append((R*math.cos(a),R*math.sin(a),z0+h*q**1.25))
            c=cols[i%len(cols)];o=tube(P,[.05,.5,.9,1,1,.9,.7,.4,.03],mat('rb%x'%c,c,.4,emit=1.7),None,r.uniform(.028,.06),res=2);s.o.append((o,r.uniform(0,.35),r.uniform(.7,1.2)))
        s.g=empty();[setattr(o,'parent',s.g) for o,_,_ in s.o]
    def tick(s,t,x=0,y=0,z=0,k=1):
        pos(s.g,x,y,z);s.g.rotation_euler=(0,0,t*.9);s.g.scale=(k,k,k)
        for o,d,sp in s.o:q=max(0,(t-d)*sp);o.data.bevel_factor_end=min(1,q*1.1+.02);o.data.bevel_factor_start=max(0,min(.96,q*.28-.25))
class Cubes:
    def __init__(s,n=70,R0=3,h=6,col=(0xffe08a,0x8fe8ff,0xd09aff),seed=1,size=.07,emit=4):
        r=random.Random(seed);s.L=[];s.h=h
        for i in range(n):c=col[i%len(col)];q=size*r.uniform(.5,1.6);o=multi([((0,0,0),(q*1.25,q*.12,q*.85))],mat('cb%x'%c,c,.5,emit=min(emit,1.1)));a=r.uniform(0,2*PI);o.location=(0,0,-90);s.L.append((o,r.uniform(.7,1)**.5*R0*r.uniform(.35,1),a,r.uniform(0,h),r.uniform(.5,1.6),r.uniform(-3,3)))
    def tick(s,t,x=0,y=0,z=0,sp=1):
        for o,R0,a,h0,v,w in s.L:o.location=(x+R0*math.cos(a+t*.35),-z+R0*math.sin(a+t*.35),y+(h0+t*v*sp)%s.h);o.rotation_euler=(t*w,t*w*.7,t*w*.4)
