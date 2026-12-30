"""V16 face: the same eyes, colours and proportions as V15, redrawn: thin tapered lashes, one curved brow, gradient iris, a mouth that is a curve instead of a box"""
import bpy,math
import blocky
from blocky import empty,mat,box,tube,hide
sin,cos,PI=math.sin,math.cos,math.pi
def _obj(me,m,p,bev=0):
    me.materials.append(m);o=bpy.data.objects.new('f16',me);bpy.context.scene.collection.objects.link(o);o.parent=p
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;b.limit_method='ANGLE'
    return o
def plate(P,m,p,y=0,d=.014,bev=.004):
    n=len(P);me=bpy.data.meshes.new('pl');me.from_pydata([(x,y-d,z) for x,z in P]+[(x,y+.004,z) for x,z in P],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[((i+1)%n,i,n+i,n+(i+1)%n) for i in range(n)]);me.validate()
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return _obj(me,m,p,bev)
def rr(w,h,r,cx=0,cz=0,k=6):
    r=min(r,w/2-1e-4,h/2-1e-4);return [(cx+sx*(w/2-r)+r*cos(a0+PI/2*i/k),cz+sz*(h/2-r)+r*sin(a0+PI/2*i/k)) for sx,sz,a0 in((1,1,0),(-1,1,PI/2),(-1,-1,PI),(1,-1,3*PI/2)) for i in range(k+1)]
def stroke(x0,x1,zf,wf,n=18):
    """tapered line: centre height zf(u), thickness wf(u)"""
    U=[i/(n-1) for i in range(n)];X=[x0+(x1-x0)*u for u in U];return [(x,zf(u)+wf(u)/2) for x,u in zip(X,U)]+[(x,zf(u)-wf(u)/2) for x,u in reversed(list(zip(X,U)))]
def grad(n,top,mid,low):
    m=bpy.data.materials.get(n)
    if m:return m
    m=mat(n,mid,.35);t=m.node_tree;b=t.nodes['Principled BSDF'];co=t.nodes.new('ShaderNodeTexCoord');s=t.nodes.new('ShaderNodeSeparateXYZ');r=t.nodes.new('ShaderNodeMapRange');c=t.nodes.new('ShaderNodeValToRGB');t.links.new(co.outputs['Object'],s.inputs[0]);t.links.new(s.outputs[2],r.inputs[0]);r.inputs[1].default_value=-.11;r.inputs[2].default_value=.11;t.links.new(r.outputs[0],c.inputs[0]);e=c.color_ramp.elements;e[0].position=.06;e[0].color=blocky.hexc(low);e[1].position=.86;e[1].color=blocky.hexc(top);q=e.new(.48);q.color=blocky.hexc(mid);t.links.new(c.outputs[0],b.inputs['Base Color']);return m
def add(h,a):return sum(max(0,min(255,(h>>s&255)+a))<<s for s in(16,8,0))
class Face16:
    N=17
    def __init__(s,H,hc,ec=0x7a4418,glow=0):
        y=-.462;s.y=y;W=mat('eyeW',0xffffff,.5);ir=grad('iris16%x'%ec,add(ec,-46),ec,add(ec,74));rim=mat('irisR%x'%ec,add(ec,-70),.5);pu=mat('pupil',0x0c0608,.4);hl=mat('hl',0xffffff,.4,emit=1.6);k=mat('lash',0x140e14,.6);br=mat('brow16%x'%hc,add(hc,10),.75);mo=mat('mouth',0x4a1018,.6);tn=mat('tongue',0xe0606a,.6);te=mat('teeth',0xffffff,.5);bl=mat('blush',0xff7a5c,.8,alpha=.3);tr=mat('tear',0x9fdcff,.1,.6,emit=.6,alpha=.85);sw=mat('irisG',0x35c8ff,.4,emit=5)
        s.e=[];s.sh=[];s.b=[];s.tears=[];s.bl=[]
        for q in(-1,1):
            E=empty(H,(q*.225,y,.47));plate(rr(.212,.236,.052),W,E,0,.008);I=empty(E,(-q*.012,-.008,-.008));g=glow and q<0
            plate(rr(.166,.222,.068),sw if g else rim,I,0,.007,.002);plate(rr(.146,.202,.060),sw if g else ir,I,-.003,.008,.002);plate(rr(.078,.118,.036,0,.010),pu,I,-.007,.007,.002);plate(rr(.056,.064,.026,.034,.056),hl,I,-.012,.006,.002);plate(rr(.028,.030,.013,-.038,-.062),hl,I,-.012,.006,.001)
            top=lambda u:.112+.018*(1-(2*u-1)**2)-.010*u
            plate(stroke(-q*.108,q*.128,top,lambda u:.014+.026*u**1.4*(1 if u<.93 else (1-u)/.07*.8+.2)),k,E,-.004,.016,.003)
            plate([(q*.098,.112),(q*.128,.104),(q*.146,.066),(q*.120,.082)],k,E,-.004,.014,.002)
            plate(stroke(q*.020,q*.098,lambda u:-.118+.006*u,lambda u:.004+.007*u),k,E,-.004,.008,.001);s.e.append((E,I))
            c=empty(H,(q*.225,y,.455));plate(stroke(-q*.115,q*.125,lambda u:-.020-.030*(1-(2*u-1)**2)+.012*u,lambda u:.012+.022*sin(PI*min(1,u*.86+.07))),k,c,-.004,.014,.003);[plate([(q*(a-.012),-.032+b),(q*(a+.014),-.030+b),(q*(a+.030),-.066+b)],k,c,-.004,.010,.001) for a,b in((.062,-.006),(.098,.006))];s.sh.append(c)
            b=empty(H,(q*.225,y-.006,.72));plate(stroke(-q*.112,q*.122,lambda u:.016*sin(PI*u**.8)-.010*u,lambda u:.046*(1-.62*u**1.5)),br,b,0,.018,.006);s.b.append(b)
            t=empty(H,(q*.262,y-.010,.352));plate([(.030*cos(a)*(1 if sin(a)<.2 else .92),.030*sin(a)*(1.0 if sin(a)<0 else 1.0+.7*sin(a)**3)-.004) for a in[2*PI*i/18 for i in range(18)]],tr,t,0,.012,.004);s.tears.append(t);s.bl.append(box((.15,.008,.06),(q*.345,y-.001,.275),bl,H,.02,seg=1))
        s.m=tube([(-.1,y-.008,.2),(-.04,y-.014,.19),(.04,y-.014,.19),(.1,y-.008,.2)],[.45,1,1,.45],k,H,.0125)
        s.o=empty(H,(0,y-.004,.185));s.pl=[]
        for m,yy in((k,-.002),(mo,-.006),(te,-.009),(tn,-.009)):
            N=s.N;me=bpy.data.meshes.new('mo16');me.from_pydata([(0,yy,0)]*(2*N),[],[(i,i+1,N+i+1,N+i) for i in range(N-1)]);s.pl.append((_obj(me,m,s.o),me,yy))
        s.g=empty(H,(0,y-.004,.19));box((.25,.016,.12),(0,0,0),k,s.g,.02,seg=1);[box((.05,.016,.044),(-.087+i*.058,-.007,z),te,s.g,.004,seg=1) for i in range(4) for z in(-.024,.024)]
    def lips(s,w,h,sm):
        """columns from a lower to an upper curve; sm>0 opens downwards like a laugh, sm<0 upwards like a cry"""
        N=s.N;f=max(-1,min(1,sm));up=.52-.40*max(0,f)+.22*max(0,-f);lo=1-up;c=.028*f
        zt=lambda x:h*up*(1-abs(x)**2.6)+c*x*x;zb=lambda x:-h*lo*(1-abs(x)**2.6)+c*x*x
        th=min(.036,h*.30);tg=min(.055,h*.42)
        for i,(o,me,yy) in enumerate(s.pl):
            for j in range(N):
                a=PI*j/(N-1);x=-cos(a)
                if i==0:e=.013;X=x*(w/2+e);b_,t_=zb(x)-e*max(.0,sin(a))**.5,zt(x)+e*max(.0,sin(a))**.5
                elif i==1:X=x*w/2;b_,t_=zb(x),zt(x)
                elif i==2:x*=.86;X=x*w/2;t_=zt(x)-.004;b_=max(zb(x)+.004,min(t_,zt(0)-.004-th-.004*x*x+c*.4*x*x))
                else:x*=.62;X=x*w/2;b_=zb(x)+.004;t_=max(b_,min(zt(x),zb(0)+tg*(1-x*x*1.6)))
                me.vertices[j].co=(X,yy,b_);me.vertices[N+j].co=(X,yy,t_)
            me.update()
    def draw(s,eye=1,brow=0,browY=0,mouth=0,smile=.4,lx=0,ly=0,wet=0,grit=0):
        c=eye<=.25
        for (E,I),sh,b,q in zip(s.e,s.sh,s.b,(-1,1)):
            hide(E,c);hide(sh,not c);E.scale=(1,1,max(.35,min(1.18,eye)));k=.80 if eye>1.15 else 1;I.scale=(k,1,k);I.location.x=-q*.012+lx*.030;I.location.z=-.008-ly*.026
            b.location.z=.690+browY*.055-max(0,brow)*.03-.030*max(0,1-eye)*(not c)-.02*c;b.rotation_euler=(0,q*(brow*-.36),0);sh.scale=(1,1,-1 if smile>.3 else 1)
        for t in s.tears:hide(t,not wet)
        for t in s.bl:hide(t,True)
        op=mouth>.12;hide(s.o,not op or grit);hide(s.g,not grit);hide(s.m,op or grit)
        if op:s.lips(.205*(1.12-.30*mouth+.10*max(0,smile)),.165*(.28+.90*mouth),smile)
        for p,(x,e) in zip(s.m.data.splines[0].bezier_points,((-.1,1),(-.04,0),(.04,0),(.1,1))):p.co.z=.19+(e*.035*smile if e else -.012*smile)
blocky.Face=Face16
