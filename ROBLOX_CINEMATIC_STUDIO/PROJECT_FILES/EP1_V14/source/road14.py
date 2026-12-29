"""road14.py : C1 C2, four thousand rides through the neon rain"""
from night14 import *
def scooter():
    o=Obj('scooter');R=mat('red',0xa00f1a,.18,coat=1.,blotch=.10);bk=mat('blk2',0x16161b,.5);cr=mat('chr',0xd8dade,.12,metal=1);cm=mat('crm',0xf0e6d2,.35,coat=.4);se=mat('seat',0x3a2218,.45,coat=.3,bump=.2);hl=mat('lamp',0xfff3cf,.2,emit=7)
    o.add(rb((.98,.20,1.12),(0,-.86,1.02),.09,(4,1,5),rot=(-10,0,0),taper=(.86,1)),R);o.add(rb((.20,.16,1.02),(0,-.99,1.02),.05,(1,1,4),rot=(-10,0,0)),cm);o.box((.16,.05,.10),(0,-1.09,1.28),cr,.02)
    o.add(rb((.50,.92,.42),(0,-1.18,.56),.17,(3,4,2)),R);o.add(rb((.86,1.7,.16),(0,-.10,.50),.05,(3,4,1)),R);o.add(rb((.74,1.1,.04),(0,-.25,.60),.015,(2,3,1)),bk)
    o.add(rb((.92,1.45,.72),(0,.78,.82),.24,(4,5,3)),R);o.add(rb((.70,1.25,.18),(0,.52,1.21),.08,(3,4,1)),se);[o.box((.04,.70,.08),(q*.47,.80,.85),cr,.015) for q in(-1,1)]
    o.tube([(0,-.92,1.5),(0,-.80,1.86)],.07,bk);o.add(rb((.44,.36,.38),(0,-.90,1.86),.13,(3,3,3)),R);o.add(loft([(0,-1.06,1.86),(0,-1.12,1.86)],[.15,.13],[.15,.13],(0,0,1),20),hl);o.add(loft([(0,-1.04,1.86),(0,-1.09,1.86)],[.185,.175],[.185,.175],(0,0,1),20),cr)
    for q in(-1,1):o.tube([(q*.12,-.84,1.88),(q*.40,-.76,1.92),(q*.72,-.62,1.92)],.045,cr,9);o.tube([(q*.50,-.70,1.92),(q*.78,-.60,1.92)],.075,bk);o.tube([(q*.42,-.74,1.95),(q*.66,-.72,2.12)],.018,cr);o.add(rb((.24,.05,.17),(q*.72,-.72,2.17),.05,(2,1,2)),bk)
    o.done();W_=[]
    for y in(-1.18,1.02):
        w=Obj('scooter');a=np.linspace(0,2*math.pi,29);w.add(loft([(0,.29*math.cos(x),.29*math.sin(x)) for x in a],np.full(29,.115),np.full(29,.095),(1,0,0),10),bk);w.box((.16,.40,.07),(0,0,0),cr,.02);w.box((.16,.07,.40),(0,0,0),cr,.02);w.add(loft([(-.1,0,0),(.1,0,0)],[.10,.10],[.10,.10],(0,0,1),16),cr);w.done();W_.append((w,y))
    b=Obj('scooter');ob=mat('dbox',0xd9611a,.5,coat=.2,bump=.1);b.add(rb((1.16,.92,1.05),(0,1.30,2.02),.07,(4,4,4)),ob);b.box((1.18,.94,.07),(0,1.30,2.30),mat('refl',0xf4f5f4,.45),.01);b.box((.5,.7,.14),(0,1.25,1.42),bk,.03);b.done();return [o,b],W_
NE=[0xff3f8f,0x35e0ff,0xffb13a,0xa95bff,0xff5a4a,0x4affb0]
def street(S,vis=1):
    """a loop of houses, lamps and wet asphalt that runs past the rider"""
    r=random.Random(12);as_=mat('asph',0x2a2838,.16,coat=.5,blotch=.45,c2=0x191722,bump=.35,bscale=9);g=Obj('ground');g.box((40,120,.1),(0,30,-.05),as_,.001,k=1);g.done();L=[];P_=12.
    for s in range(6):
        o=Obj('st');
        for q in(-1,1):
            o.box((2.4,12,.18),(q*4.4,0,.09),mat('kerb',0x6a6478,.4,coat=.2),.03)
            for k in range(3):
                y=-4+k*4;h=r.uniform(4.6,8.5);c=r.choice((0x4a3a66,0x5c3f58,0x38406e,0x6a4a5a));o.box((3,3.9,h),(q*(5.7+r.uniform(0,.5)),y,h/2),mat('h%x'%c,c,.6,blotch=.2),.04)
                for a in range(2):
                    for z in range(int((h-2.4)/1.2)):
                        if r.random()<.75:o.box((.05,.85,.62),(q*4.16,y-.95+a*1.9,2.75+z*1.2),mat('wi%x'%0xffcf86 if r.random()<.7 else 'wi%x'%0x9fe8ff,0xffcf86,.5,emit=2.2),.01,k=1)
                n=r.choice(NE);o.box((.08,3.2,.55),(q*4.12,y,1.95),mat('ne%x'%n,n,.4,emit=5),.05)
                n=r.choice(NE);o.box((.75,.10,1.7),(q*3.75,y+1.2,3.5+r.uniform(0,1)),mat('ne%x'%n,n,.4,emit=5),.05)
            o.tube([(q*3.3,-2,0),(q*3.3,-2,4.6),(q*2.6,-2,4.9)],.06,mat('pole',0x2a2634,.4),12);o.box((.5,.26,.12),(q*2.5,-2,4.88),mat('lampw',0xffe2b0,.4,emit=9),.03)
        for k in range(4):o.box((.16,1.5,.012),(-1.9,-4.5+k*3,.004),mat('lane',0xd8d4c8,.4),.002,k=1)
        o.done();L.append((o,s))
    n='dusk';m=bpy.data.materials.new(n);m.use_nodes=True;T=m.node_tree;N=T.nodes.new;K=T.links;e=N('ShaderNodeEmission');K.new(e.outputs[0],T.nodes['Material Output'].inputs[0]);tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');K.new(tc.outputs['UV'],sp.inputs[0]);cr=N('ShaderNodeValToRGB');K.new(sp.outputs[1],cr.inputs[0]);E=cr.color_ramp.elements;E[0].position=.30;E[0].color=hx(0xff9a86);E[1].position=.80;E[1].color=hx(0x2c2a66);x=E.new(.45);x.color=hx(0xb45aa6);K.new(cr.outputs[0],e.inputs[0]);e.inputs[1].default_value=.62;bpy.ops.mesh.primitive_plane_add(size=1,location=(0,72,14),rotation=(math.pi/2,0,0));p=bpy.context.object;p.name='skyp';p.scale=(90,60,1);p.data.materials.append(m)
    S.area((-2.6,-6.2,4.6),(0,0,2.2),270,(1,.93,.92),2.4);S.area((4.4,.6,4.0),(0,.2,2.2),620,(1,.36,.70),1.6);S.area((-4.2,1.6,3.6),(0,.2,2.2),520,(.30,.80,1.),1.6)
    def run(d):
        for o,s in L:o.pos((0,((s*P_-d+18)%(6*P_))-18,0))
    return run
def ride(S):
    run=street(S);n=nathi(True);n.o.name='nathi';N=Actor(n,(0,.18,0),0);B,Wh=scooter();hl=S.point((0,-1.6,1.8),60,(1,.88,.62),.12)
    def pose(t,v=8.5,lean=0,steer=0,bump=0,**k):
        d=v*t;run(d);Z=.012*math.sin(t*31)+.02*nz(t,2,3)+bump;M_=E4((0,lean,0),(.0,0,Z));[b.at(M_) for b in B]
        for w,y in Wh:w.at(E4((0,lean,0),(0,0,0))@E4((0,0,steer if y<0 else 0),(0,y,.40))@E4((-math.degrees(d/.40),0,0)))
        w=lambda x,y,z:(M_@np.array([x,y,z,1]))[:3]
        N.foot=lambda sd,t_:(w(.27 if sd=='L' else -.27,-.42,.88),0,6);hl.location=w(0,-1.5,1.8)
        return N.go(t,at=(M_@np.array([0,.30,.40,1]))[:3],yaw=0,sit=-.02,hands=(w(.64,-.66,1.95),w(-.64,-.66,1.95)),grab=1,sw=(30,-30),wr=((14,0,0),(14,0,0)),**k)
    return pose
def C1(S):
    """down the wet street, leaning through the bend, spray from the wheels"""
    P=ride(S);S.live=1
    def f(t):
        l=7*math.sin(t*1.9+.3);j=pulse(t,1.55,5);P(t,8.5,l,-.5*l,.05*j,hips=(-4,0,0),spine=(6,-.3*l,2),chest=(4+5*j,-.3*l,2*nz(t,2)),head=(-4+5*j,-.45*l,-3+7*math.sin(t*1.3)),face=dict(mouth=(1.,0,.55),brow=(4,4),browy=.1,look=(.5*math.sin(t*1.3),-.05),blink=bl(t,.85,2.2),wide=0))
        u=t/3.;S.cam((-1.25+1.1*u,-8.6+.6*u,1.10+.35*u),(.0,0,2.62),54,2.4*math.sin(t*1.9));vp=S.px((0,60,2.2));S.zoom=(vp[0],vp[1],.10);S.soft=3;S.mark=dict(wheel=(0,-1.2,.05),lamp=(0,-1.15,1.86))
    return f
def C2(S):
    """close under the helmet: the word he never says"""
    P=ride(S);S.live=1;wm=dropm();R=random.Random(5);dr=[]
    for i in range(9):o=Obj('bag');q=R.uniform(.010,.016);o.add(bead(q,(0,0,0),2.2),wm);o.done();dr.append((o,R.choice((-.43,-.39,-.05,.05,.40,.43))+R.uniform(-.015,.015),R.uniform(0,1),R.uniform(.22,.5)))
    def f(t):
        l=3*math.sin(t*1.5);g=ss(1.95,2.25,t);P(t,7.,l,0,0,hips=(-4,0,0),spine=(6,0,0),chest=(4-3*g,0,2*nz(t,2)),head=(3+4*ss(.6,1.4,t)-9*g,-.6*l,-7+9*ss(.1,1.0,t)+3*nz(t,3,.7)),face=dict(mouth=(.85-.1*g,.0,-.25-.25*g),brow=(9-17*g,9-17*g),browy=.25-.5*g,look=(key(t,(0,-.5),(.5,-.5),(.62,.3),(1.4,.3),(1.55,0),(4,0)),key(t,(0,0),(.9,0),(1.1,-.7),(1.9,-.7),(2.05,.1),(4,.1))),blink=bl(t,.55,1.98,2.95),squint=.08*g,wide=.15*g))
        H=N_(S);[o.at(H@E4((0,0,0),(x,-.462,.72-((p+t*v)%1)*.68))) for o,x,p,v in dr];u=t/3.6;S.cam((-.55+.35*u,-5.3+.75*u,2.80),(.0,0,2.98),66,-1.2*math.sin(t*1.5));vp=S.px((0,60,2.4));S.zoom=(vp[0],vp[1],.08);S.soft=9
    def N_(S):return P.__closure__ and [c.cell_contents for c in P.__closure__ if isinstance(c.cell_contents,Actor)][0].G['head']
    return f
CUT=dict(C1=90,C2=108)
