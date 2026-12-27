"""Performance layer: spring follow-through, breathing, face easing, stride matching, camera life, moving cloth, light cones."""
import math,random,bpy
import rig,blocky
from rig import *
CH=[];TICK=[];FPS=30;REPLAY=0
_n=lambda s,t:(math.sin(t*1.13+s)+.6*math.sin(t*2.31+s*2.7)+.3*math.sin(t*4.7+s*1.9))/1.9
SPR={'torso':(13,.62),'head':(10.5,.5),'armL':(11,.5),'armR':(11,.5)}
DEF=dict(eye=1,brow=0,browY=0,mouth=0,smile=.4,lx=0,ly=0,wet=0,grit=0)
TAU=dict(eye=.028,mouth=.03,brow=.085,browY=.07,smile=.1,lx=.045,ly=.06)
def reg(J,live=1):
    J['_live']=live;J['_ph']=len(CH)*1.7;CH.append(J);J['_hair']=[o for o in J['head'].children if o.name.startswith('hair')]
    if 'F' in J:
        F=J['F'];F.want=dict(DEF);F._real=F.draw
        def draw(**k):F.want={**DEF,**k}
        F.draw=draw
    return J
def person(o):return reg(blocky.person(o))
def mkkiller():return reg(blocky.mkkiller(),.7)
def squash(J,k):J['body'].scale=(1+k*.45,1+k*.45,1-k)
def pose(J,**k):
    rig.pose(J,**k)
    if 'body' in J:J['body'].scale=(1,1,1)
def use(J,x,y,z,ry=0):pos(J['root'],x,y,z);rot(J['root'],0,ry,0);pose(J)
def bump(a,b,x):
    q=(x-a)/(b-a);return math.sin(math.pi*q)**2 if 0<q<1 else 0
def stride(J,d,D,a=.42,arms=0,step=None):
    """feet planted: leg phase comes from distance travelled, soles stay on the floor"""
    L=.98;ph=abs(d)/(L*math.sin(a))*(1 if d>=0 else -1) if not step else d/step*math.pi
    e=min(.3,D*.25);k=max(0,min(1,abs(d)/e))*max(0,min(1,(D-abs(d))/e));k=k*k*(3-2*k);s=math.sin(ph)*a*k
    J['legL'].rotation_euler[0]=s;J['legR'].rotation_euler[0]=-s
    J['body'].location.z=L*math.cos(s)+.12*abs(math.sin(s))-L;J['body'].rotation_euler[1]=.035*k*math.sin(ph)
    J['torso'].rotation_euler[2]+=.07*k*math.sin(ph);J['torso'].rotation_euler[0]+=.05*k;J['head'].rotation_euler[2]-=.06*k*math.sin(ph)
    if arms:J['armL'].rotation_euler[0]-=s*arms;J['armR'].rotation_euler[0]+=s*arms
def perform(f,t,dur,setnow):
    """replay the last 0.8 s of targets through damped springs so any frame can be rendered alone"""
    global REPLAY
    n=min(24,int(t*FPS+1e-4));st=None;fa=None;dt=1/FPS
    for i in range(n,-1,-1):
        REPLAY=i>0;q=max(0,t-i*dt);setnow(q);f(q,q/dur);cur=[{j:tuple(J[j].rotation_euler) for j in SPR if j in J} for J in CH]
        if st is None:st=[{j:[list(v),[0,0,0]] for j,v in c.items()} for c in cur];hs=[[sum(c.get(j,(0,0,0))[a] for j in('torso','head')) for a in range(3)] for c in cur];hv=[[0]*3 for _ in cur];fa=[dict(J['F'].want) if 'F' in J else None for J in CH]
        else:
            for c,s,h,v in zip(cur,st,hs,hv):
                for j,tg in c.items():
                    w,z=SPR[j];x,u=s[j]
                    for a in range(3):
                        if abs(tg[a]-x[a])>2.5:x[a]=tg[a];u[a]=0
                        for _ in range(4):u[a]+=(w*w*(tg[a]-x[a])-2*z*w*u[a])*dt/4;x[a]+=u[a]*dt/4
                for a in range(3):
                    tg=sum(s[j][0][a] for j in('torso','head') if j in s)
                    for _ in range(4):v[a]+=(49*(tg-h[a])-2*.28*7*v[a])*dt/4;h[a]+=v[a]*dt/4
            for J,d in zip(CH,fa):
                if d is not None:
                    for k,x in J['F'].want.items():d[k]=x if k not in TAU else d[k]+(x-d[k])*(1-math.exp(-dt/TAU[k]))
    for J,s,h,d in zip(CH,st,hs,fa):
        l=J['_live'];p=J['_ph'];br=math.sin(t*2.05+p);ad=dict(torso=(.012*br+.008*_n(p,t),.010*_n(p+3,t*.8),0),head=(-.012*br+.022*_n(p+5,t*.9),.018*_n(p+7,t*.7),.03*_n(p+9,t*.6)),armL=(.02*_n(p+1,t),.022*(1+br),0),armR=(.02*_n(p+2,t),-.022*(1+br),0))
        for j,(x,_) in s.items():J[j].rotation_euler=[x[a]+ad[j][a]*l for a in range(3)]
        if 'torso' in J:J['torso'].scale=(1+.006*br,1+.014*br,1+.007*br)
        tot=[sum(s[j][0][a] for j in('torso','head') if j in s) for a in range(3)]
        for o in J['_hair']:o.rotation_euler=[max(-.07,min(.07,(h[a]-tot[a])*.4))+(.006*math.sin(t*3+p+a)) for a in range(3)]
        if d is not None:
            i=int((t+p)/1.15);r=lambda q:math.modf(abs(math.sin(q*91.7)*4375.5))[0]-.5
            d=dict(d);d['lx']+=r(i+p)*.22;d['ly']+=r(i*3+p)*.14;J['F']._real(**d)
    for q in TICK:q(t)
KICK=[(17.35,.05),(52.72,.05),(68.6,.05),(77.35,.06),(98.3,.05),(106.3,.09),(112.6,.07),(123.2,.05),(131.05,.12),(137.4,.05),(165.1,.05)]
def shake(now):
    x=y=r=0
    for i,(k,a) in enumerate(KICK):
        d=now-k
        if 0<=d<.6:e=a*math.exp(-d*8);x+=e*math.sin(d*75+i);y+=e*math.cos(d*88+i);r+=e*.25*math.sin(d*66)
    return x,y,r
def look(p,l,fov=42,roll=0,up=(0,1,0),focus=None,f=2.8,now=0):
    d=math.dist(p,l);sx,sy,sr=shake(now);k=min(.02,.0026*d)
    p=(p[0]+k*_n(1,now*.8)+sx,p[1]+k*_n(2,now*.7)+sy,p[2]+k*_n(3,now*.6)+(sy if abs(up[1])<.5 else 0));l=(l[0]+k*.7*_n(4,now*.9)+sx*.5,l[1]+k*.7*_n(5,now*.8)+sy*.5,l[2])
    return rig.look(p,l,fov,roll+.0025*_n(6,now*.6)+sr,up,focus,f)
def beam(p,q,r0,r1,col,e=.5,n=32):
    """soft visible light shaft (additive, fades along its length and at the silhouette)"""
    nm='beam%.2f%.2f%.2f%.2f'%(*col,e);m=bpy.data.materials.get(nm)
    if not m:
        m=bpy.data.materials.new(nm);m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;o=N('ShaderNodeOutputMaterial');a=N('ShaderNodeAddShader');tr=N('ShaderNodeBsdfTransparent');E=N('ShaderNodeEmission');E.inputs[0].default_value=(*col,1);u=N('ShaderNodeUVMap');s=N('ShaderNodeSeparateXYZ');lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5
        def M(op,x,y):
            z=N('ShaderNodeMath');z.operation=op
            for i,v in enumerate((x,y)):
                if hasattr(v,'links'):t.links.new(v,z.inputs[i])
                else:z.inputs[i].default_value=v
            return z.outputs[0]
        t.links.new(u.outputs[0],s.inputs[0]);fa=M('POWER',M('SUBTRACT',1,lw.outputs[1]),2.2);t.links.new(M('MULTIPLY',M('MULTIPLY',M('POWER',s.outputs[1],1.4),fa),e),E.inputs[1]);t.links.new(tr.outputs[0],a.inputs[0]);t.links.new(E.outputs[0],a.inputs[1]);t.links.new(a.outputs[0],o.inputs[0])
    a=V((p[0],-p[2],p[1]));b=V((q[0],-q[2],q[1]));d=(b-a).normalized();s=d.orthogonal().normalized();w=d.cross(s);vs=[];uv=[]
    for c,r,y in((a,r0,1),(b,r1,0)):vs+=[tuple(c+(s*math.cos(2*PI*i/n)+w*math.sin(2*PI*i/n))*r) for i in range(n)]
    me=bpy.data.meshes.new('beam');me.from_pydata(vs,[],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]);me.polygons.foreach_set('use_smooth',[True]*n);u=me.uv_layers.new()
    for l in me.loops:u.data[l.index].uv=(0,1 if l.vertex_index<n else 0)
    me.materials.append(m);o=link(bpy.data.objects.new('beam',me));o.visible_shadow=False;return o
def banner(x,y,z,w,h,m,p=None,ry=0,ph=0,amp=.12,tail=0,side=0):
    """cloth that ripples in the wind; hangs from the top edge, or from a pole when side=1"""
    A,B=8,8;f=[(j*(A+1)+i,j*(A+1)+i+1,(j+1)*(A+1)+i+1,(j+1)*(A+1)+i) for j in range(B) for i in range(A)]
    def P(t):
        r=[]
        for j in range(B+1):
            for i in range(A+1):
                u,v=i/A,j/B;k=u if side else v;e=amp*k*math.sin(t*3.4+ph+k*4.2+(u*1.5 if not side else v))+amp*.4*k*math.sin(t*5.7+ph*2+k*7);yy=-v*h-(tail*h*(.5-abs(u-.5))*-1*(v==1));r+=[(u if side else u-.5)*w,e,yy]
        return r
    q=P(0);me=bpy.data.meshes.new('ban');me.from_pydata([tuple(q[i:i+3]) for i in range(0,len(q),3)],[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(m);o=link(bpy.data.objects.new('ban',me),p);o.modifiers.new('s','SOLIDIFY').thickness=.03;pos(o,x,y,z);rot(o,0,ry,0)
    def tk(t):me.vertices.foreach_set('co',P(t));me.update()
    TICK.append(tk);return o
