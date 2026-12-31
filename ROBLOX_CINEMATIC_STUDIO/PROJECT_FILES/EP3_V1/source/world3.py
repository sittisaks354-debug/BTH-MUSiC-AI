"""EP.3 sets and people: the heroes' yard with the hammers that read numbers, the dining hall, Gork, Serena, Livia, the pot."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep02')
from shots3 import *
from shots import grip,boxhands
from sets9 import _rm
import math
GD=lambda:_rm('cgold',0xffc648,.25,metal=.85,emit=.06)
LAY=lambda l,v=False:setattr(l,'visible_glossy',v) or l
WS=lambda:pbr('hws','medieval_blocks_03',2.6,0xe6d8bf,val=1.12,world=1,mix=.35)
WP=lambda:pbr('hwp','white_plaster_02',2.6,0xf0e2c6,nor=1.0,world=1)
def ptx(n,w,h,f,emit=0,rough=.7):
    return ptex('e3_'+n,w,h,f,emit,rough)
# ---------------------------------------------------------------- the pot of clear soup
def pot(lid=1,s=1):
    """copper tureen with a lid of its own: returns (pot, lid, soup surface)"""
    G=empty();cu=_rm('cop',0xc8693a,.28,metal=.75);cd=_rm('cop2',0x8a4426,.35,metal=.7);br=_rm('brs',0xe8b64a,.25,metal=.85)
    prism(20,.36,.52,-.36,-.16,cu,0,0,G,.03);prism(20,.52,.55,-.16,.26,cu,0,0,G,.02);prism(20,.57,.57,.24,.33,br,0,0,G,.02);prism(20,.40,.40,-.40,-.35,cd,0,0,G,.01)
    [tb(.10,.10,.40,br,q*.64,.12,0,.03,G) for q in(-1,1)];[tb(.12,.08,.09,br,q*.58,.12,w*.16,.02,G) for q in(-1,1) for w in(-1,1)]
    tb(.30,.24,.04,_rm('pcr',0xf4ead0,.5),0,.04,.545,.05,G);tb(.13,.13,.05,br,0,.04,.56,.01,G,rz=PI/4)
    S=empty(G);so=_rm('soup',0xdc8a1e,.06);so.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;prism(20,.49,.49,.10,.17,so,0,0,S,.0)
    R=random.Random(5);[multi([((R.uniform(-.30,.30),R.uniform(-.30,.30),.18+R.uniform(0,.03)),(q,q,q*.8)) for _ in range(n)],_rm('ing%x'%c,c,.5),S,.02) for c,n,q in((0xfdfbf2,9,.12),(0xf07a2a,8,.09),(0x6fb04a,10,.08),(0xe8d8b0,5,.10))]
    L=empty();prism(20,.55,.44,0,.10,cu,0,0,L,.02);prism(20,.44,.16,.10,.19,cu,0,0,L,.02);prism(20,.56,.56,-.02,.02,br,0,0,L,.01);tball(.085,0,.27,0,br,L);prism(10,.05,.05,.18,.24,br,0,0,L,.01)
    G.scale=(s,)*3;return G,L,S
def lidon(P,L,y=.34,rx=0,rz=0,dx=0,dz=0):L.parent=P;L.scale=(1,1,1);pos(L,dx,y,dz);rot(L,rx,0,rz)
class Blob:
    """the soup when it has left the pot: one big wobbling drop with everything still in it"""
    def __init__(s):
        G=s.G=empty();m=_rm('soupb',0xdc8a1e,.05,emit=.06);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Weight'].default_value=1;b.inputs['Subsurface Weight'].default_value=.15;b.inputs['Subsurface Radius'].default_value=(.5,.3,.1)
        s.B=[tball(.44,0,0,0,m,G),tball(.26,.34,.16,.05,m,G),tball(.22,-.33,.22,.08,m,G),tball(.18,.10,.42,0,m,G)];R=random.Random(8);s.I=[]
        for c,n,q in((0xfdfbf2,8,.15),(0xf07a2a,8,.11),(0x6fb04a,9,.10)):
            for _ in range(n):o=tb(q,q,q*.8,_rm('ing%x'%c,c,.5),0,0,0,.02,G);s.I.append((o,R.uniform(0,2*PI),R.uniform(-1,1),R.uniform(.45,1.0),R.uniform(-3,3)))
        s.D=[tball(R.uniform(.04,.085),0,0,0,m,G) for _ in range(16)];s.d=[(R.uniform(0,2*PI),R.uniform(-1,1),R.uniform(.7,1.35)) for _ in s.D]
    def tick(s,t,x,y,z,k=1,sp=1):
        pos(s.G,x,y,z);s.G.scale=(k,)*3
        for i,o in enumerate(s.B):o.scale=(1+.12*sin(t*9+i),1+.12*sin(t*9+i+2),1-.12*sin(t*9+i))
        for o,a,h,r,w in s.I:c=math.sqrt(1-h*h*.8);o.location=(r*sp*.62*c*math.cos(a+t*1.4),r*sp*.62*c*math.sin(a+t*1.4),h*r*sp*.62+.08);o.rotation_euler=(t*w,t*w*.7,a)
        for o,(a,h,r) in zip(s.D,s.d):c=math.sqrt(1-h*h*.8);o.location=(r*sp*c*math.cos(a-t),r*sp*c*math.sin(a-t),h*r*sp*.8+.1)
# ---------------------------------------------------------------- people
FO.update(gk=dict(k='GK',hair=0x4a2412,style='messy',shirt=0x4a4038,trim=0x2e2824,pants=0x3a3230,shoe=0x2c221c,skin=0xd08a5c,eye=0x6a3a18),
 se=dict(k='SE',hair=0xb79ae6,style='side',shirt=0x4a3f9c,trim=0x8fd8f4,pants=0x3a3470,shoe=0x2c2850,skin=0xf6c8a8,eye=0x8a5ad8),
 lv=dict(k='LV',hair=0xf6f0dc,style='side',shirt=0xf4f4ee,trim=0x58ac88,pants=0xe4ece6,shoe=0x4a8a70,skin=0xf5c39c,eye=0x3a9a6a))
SC.update(gk=(1.40,1.40,1.24),se=(1.0,1.0,1.03),lv=(.96,.96,.97))
def longhair(J,c,k,n=6,ln=1.75,w=.17):
    m=mat('hair'+k,c,.55,.04);B=[]
    for i in range(n):x=-.43+.86*i/(n-1);L_=ln*(.92+.10*math.cos(i*2.1));B+=[((x,.49+.035*(i%2),.98-L_*.5),(w,.10,L_)),((x*.96,.53+.03*(i%2),.98-L_-.10),(w*.72,.08,.22))]
    for q in(-1,1):B+=[((q*(.575+.03*(i%2)),-.30+.20*i,.80-ln*(.40-.015*i)),(.15,.17,ln*(.80+.05*(i%2)))) for i in range(4)]+[((q*.60,-.24+.2*i,.80-ln*.86),(.11,.11,.24)) for i in range(4)]
    H=empty(J['head']);multi(B,m,H,.03);J['_hair'].append(H) if isinstance(J.get('_hair'),list) else None;return H
def gork(lv='640',shield=1):
    J=folk('gk',lv);T,H=J['torso'],J['head'];ir=_rm('gir',0x565c6a,.34,metal=.75);ir2=_rm('gir2',0x3a3e4a,.4,metal=.7);br=_rm('gbr',0xd08a3c,.3,metal=.8);fu=pbr('gfu','polar_fleece',.5,0x7a5638,nor=2.4);lt=_rm('glt',0x5a3320,.6);hr=mat('hairGK',0x4a2412,.55,.04)
    bx(1.12,.66,.64,ir,T,0,.70,0,.05);bx(1.00,.12,.68,ir2,T,0,.38,0,.02);[bx(.10,.62,.05,br,T,s*.40,.70,.32,.015) for s in(-1,1)];bx(.40,.40,.07,br,T,0,.72,.33,.03,rz=PI/4);bx(.22,.22,.10,ir2,T,0,.72,.35,.02,rz=PI/4);bx(1.30,.22,.80,fu,T,0,1.00,-.06,.09)
    bx(1.14,.18,.62,lt,T,0,.10,0,.02);bx(.30,.26,.10,br,T,0,.10,.31,.03);[bx(.34,.42,.08,ir2,T,s*.33,-.14,.34,.03,rx=-.12) for s in(-1,1)]
    for s,q in(('L',1),('R',-1)):
        a=J['arm'+s];bx(.80,.34,.80,ir,a,q*.10,.17,0,.10,rz=-q*.12);bx(.84,.07,.84,br,a,q*.10,.02,0,.02,rz=-q*.12);[bx(.12,.16,.12,br,a,q*.12+o*.22,.40,0,.03) for o in(-1,1)];e=J['el'+s];bx(.56,.20,.59,ir2,e,0,-.08,0,.04);bx(.57,.05,.60,br,e,0,-.19,0,.01);k=J['kn'+s];bx(.56,.32,.12,ir,k,0,-.08,.27,.04);bx(.58,.05,.14,br,k,0,.10,.27,.01)
    R=random.Random(4);multi([((x*.115,-.51-.03*((x+i)%2),-.03-.10*i-.02*abs(x)),(.125,.13,.17)) for i in range(4) for x in range(-4+i,5-i)]+[((q*(.44+.03*i),-.49,.04+.10*i),(.14,.12,.13)) for q in(-1,1) for i in range(3)],hr,H,.03);multi([((q*.15,-.53,.335-.0*q),(.26,.09,.075)) for q in(-1,1)]+[((q*.29,-.52,.295),(.09,.08,.10)) for q in(-1,1)],hr,H,.03);[bx(.10,.22,.10,br,H,q*.17,-.40,.50,.02) for q in(-1,1)]
    if shield:
        G=empty(T);pos(G,0,.42,-.62);bx(1.55,1.85,.12,ir,G,0,0,0,.10);bx(1.62,.12,.14,br,G,0,.78,0,.02);bx(1.62,.12,.14,br,G,0,-.78,0,.02);bx(.12,1.80,.14,br,G,0,0,-.01,.02);bx(.55,.55,.16,br,G,0,0,-.05,.05,rz=PI/4);J['shd']=G
    J['tag'].up=1.36;J['tag'].k=1;return J
def flower(p,x,y,z,s=1,c=0xa8e8ff):
    G=empty(p);pos(G,x,y,z);m=_rm('gfl%x'%c,c,.08,emit=1.1);[bx(.16*s,.26*s,.05*s,m,G,.15*s*math.sin(a),.15*s*math.cos(a),0,.03*s,rz=-a) for a in[i*2*PI/6 for i in range(6)]];bx(.13*s,.13*s,.09*s,_rm('gflc',0xffe9a0,.2,emit=2),G,0,0,.02*s,.03*s);return G
def serena(lv='700',staff=1):
    J=folk('se',lv);T,H=J['torso'],J['head'];longhair(J,0xb79ae6,'SE',6,2.05);g=GD();lb=_rm('slb',0x9fe0f8,.35);dk=cloth('shirtSE',0x4a3f9c)
    flower(H,.40,.92,.42,1.35);flower(H,.56,.66,.30,.8,0xd8b0ff);bx(1.10,.10,.60,g,T,0,.36,0,.02);bx(.70,.34,.05,lb,T,0,.72,.285,.04);[bx(.05,.40,.06,g,T,s*.36,.72,.29,.01) for s in(-1,1)];bx(.18,.18,.08,_rm('sgm',0xb070ff,.08,emit=2),T,0,.98,.31,.03,rz=PI/4)
    SK=[]
    for i in range(12):
        a=2*PI*i/12;G=empty(T);pos(G,.50*math.sin(a),.14,.27*math.cos(a));G.rotation_mode='XYZ';w=.30 if i%6 not in(1,2,4,5) else .24;bx(w,1.02,.05,dk if i%2 else mat('ssk',0x5f54b8,.8),G,0,-.50,0,.015);bx(w,.08,.06,lb,G,0,-.98,0,.01);G.rotation_euler=(.13*math.cos(a)*-1,.0,0);SK.append((G,a))
    J['skirt']=SK
    for s,q in(('L',1),('R',-1)):a=J['arm'+s];bx(.62,.16,.62,lb,a,q*.04,.14,0,.06);e=J['el'+s];bx(.66,.26,.70,dk,e,0,-.20,0,.05);bx(.68,.06,.72,g,e,0,-.33,0,.01)
    if staff:
        G=J['staff']=empty();prism(8,.045,.045,-1.3,1.35,_rm('stf',0xe8e4f4,.3,metal=.3),0,0,G,.01);[prism(8,.07,.07,y,y+.07,g,0,0,G,.01) for y in(-1.25,-.2,1.1,1.28)];flower(G,0,1.62,0,1.5);J['orb']=_rm('sorb',0xd8a0ff,.05,emit=4);tball(.11,0,1.62,.10,J['orb'],G)
    return J
def skirtk(J,t,sw=0):
    for i,(G,a) in enumerate(J['skirt']):k=.10+.05*sin(t*3+i)+sw;G.rotation_euler=(-k*math.cos(a),k*math.sin(a),0) if 0 else (-k*math.cos(a),-k*math.sin(a),0)
def livia(lv='480'):
    J=folk('lv',lv);T,H=J['torso'],J['head'];longhair(J,0xf6f0dc,'LV',6,1.55,.16);g=GD();gr=_rm('lgr',0x58ac88,.6);wh=cloth('shirtLV',0xf4f4ee);m=mat('hairLV',0xf6f0dc,.55,.04)
    [multi([((q*(.50+.02*(i%2)),-.50+.012*i,.30-.19*i),(.18-.012*i,.16,.21)) for i in range(5)],m,H,.05) for q in(-1,1)];[bx(.20,.08,.20,gr,H,q*.51,-.70,.46,.03) for q in(-1,1)]
    bx(1.09,.12,.60,gr,T,0,.34,0,.02);bx(.18,.60,.05,gr,T,0,.70,.285,.02);bx(.46,.17,.055,gr,T,0,.76,.287,.02);bx(.90,.14,.62,wh,T,0,1.04,0,.05);bx(.13,.13,.08,_rm('lgm',0x7affc0,.08,emit=1.6),T,0,1.0,.32,.03,rz=PI/4);J['skirt']=[]
    for i in range(12):
        a=2*PI*i/12;G=empty(T);pos(G,.50*math.sin(a),.14,.27*math.cos(a));G.rotation_mode='XYZ';w=.30 if i%6 not in(1,2,4,5) else .24;bx(w,.98,.05,wh,G,0,-.48,0,.015);bx(w,.10,.06,gr,G,0,-.92,0,.01);J['skirt'].append((G,a))
    B=empty(T);pos(B,.62,-.02,.10);bx(.16,.34,.44,_rm('lbk',0x6a4428,.6),B,0,0,0,.03);bx(.17,.10,.46,g,B,0,.05,0,.02);bx(.10,1.35,.05,_rm('lbk',0,0),T,.02,.62,.31,.01,rz=.72)
    for s in'LR':e=J['el'+s];bx(.58,.16,.60,wh,e,0,-.20,0,.04);bx(.60,.05,.62,gr,e,0,-.28,0,.01)
    return J
def alden3():J=alden();J['tag'].up=1.40;return J
# ---------------------------------------------------------------- a hammer that reads the number over your head
class Hammer:
    PY=6.1;LN=4.15
    def __init__(s,z,face=1):
        """face +1: the eye looks toward +z (toward someone coming in from the gate)"""
        ws,g=WS(),GD();s.z=z;s.face=face
        for q in(-1,1):tb(1.15,6.8,1.3,ws,q*2.75,3.4,z,.06);tb(1.35,.5,1.5,ws,q*2.75,.25,z,.05);tb(1.25,.12,1.4,g,q*2.75,.58,z,.02);tb(1.25,.12,1.4,g,q*2.75,5.2,z,.02);tb(1.4,.35,1.55,ws,q*2.75,6.9,z,.05)
        tb(7.2,1.25,1.2,ws,0,7.55,z,.07);tb(7.35,.14,1.32,g,0,6.95,z,.02);tb(7.35,.14,1.32,g,0,8.15,z,.02);prism(4,.9,.05,8.2,9.0,g,0,z,None,.03,PI/4)
        E_=s.E=empty();pos(E_,0,7.55,z+face*.66);prism(24,.66,.66,-.10,.10,g,0,0,E_,.03).rotation_euler=(PI/2,0,0)
        s.w=_rm('hew%d'%round(z),0xf4f8ff,.25,emit=.5);prism(24,.54,.54,-.11,.13,s.w,0,0,E_,.02).rotation_euler=(PI/2,0,0);I=s.I=empty(E_);s.im=_rm('hei%d'%round(z),0x38b8ff,.15,emit=3.0);q=face;tball(.27,0,0,q*.12,s.im,I,(1,1,.45));tball(.13,0,0,q*.20,_rm('hep',0x061020,.2),I,(1,1,.5));tball(.05,.09,.10,q*.25,_rm('heh',0xffffff,.2,emit=3),I)
        s.lid=[empty(E_),empty(E_)];[tb(1.10,.60,.12,g,0,sg*.30,q*.17,.04,s.lid[i]) for i,sg in enumerate((1,-1))]
        P=s.P=empty();pos(P,0,s.PY,z);st=_rm('hst',0x7a4c2a,.55);prism(10,.13,.13,-s.LN+.5,.2,st,0,0,P,.02);[prism(10,.16,.16,-y,-y+.10,g,0,0,P,.01) for y in(.8,1.8,2.8)]
        H=s.H=empty(P);pos(H,0,-s.LN,0);tb(1.75,1.30,1.95,pbr('hhd','medieval_blocks_03',1.6,0xb8bccc,val=1.15),0,0,0,.10,H);[tb(1.86,1.42,.22,g,0,0,q*.72,.05,H) for q in(-1,1)];tb(1.80,.16,1.98,g,0,.0,0,.02,H);tball(.18,0,0,.99,_rm('hgm',0x38b8ff,.1,emit=2),H);tball(.18,0,0,-.99,_rm('hgm',0,0),H)
        s.bm=_rm('hbm',0x7fd8ff,.4,emit=1.3,alpha=.30);s.bo=msh([(0,0,0),(-.5,-1,.0),(.5,-1,.0)],[(0,1,2)],s.bm);hide(s.bo)
    def set(s,ang,look=(0,-.5),open_=1,beam=None,k=1):
        """ang 0 = hanging straight down, positive = head toward +z. beam: stage point the light falls on"""
        rot(s.P,-ang,0,0);pos(s.I,look[0]*.20,look[1]*.20,0)
        for q,L in zip((1,-1),s.lid):pos(L,0,q*(.02+.52*open_),0);L.scale=(1,1,max(.15,1-.8*open_))
        hide(s.bo,beam is None)
        if beam is not None:
            a=V((0,-(s.z+s.face*.95),7.5));b=V((beam[0],-beam[2],beam[1]));w=.55*k;v=s.bo.data.vertices;v[0].co=a;v[1].co=b+V((-w,0,0));v[2].co=b+V((w,0,0))
# ---------------------------------------------------------------- the yard
GZ=1.0;DZ=-9.0;HZ=-14.0      # first hammer, second hammer, hall door
def hay(x,z,s=1,seed=2,p=None):
    G=empty(p);pos(G,x,0,z);R=random.Random(seed);A=[[],[],[]]
    for i in range(230):
        a=R.uniform(0,2*PI);h=R.uniform(0,1);r=(1-h**1.6)**.5*R.uniform(.55,1)*2.0*s;q=R.uniform(.25,.62)*s;A[i%3].append(((r*math.cos(a),r*math.sin(a),h*1.75*s+.06),(q,q*.42,.16*s)) if i%2 else ((r*math.cos(a),r*math.sin(a),h*1.75*s+.06),(q*.42,q,.16*s)))
    [multi(b,_rm('hay%x'%c,c,.85),G,.02) for b,c in zip(A,(0xe8bc50,0xd8a43c,0xf4d47c))];prism(12,1.70*s,.6*s,0,1.45*s,_rm('hayc',0x8a6224,.95),0,0,G,.05);st=[];TH=[[],[],[]]
    for i in range(620):   # loose straws in three directions: it reads as hay, not as wax
        a=R.uniform(0,2*PI);h=R.uniform(0,1);r=(1-h**1.6)**.5*R.uniform(.90,1.06)*2.0*s;L=R.uniform(.35,.85)*s;w=.034*s;d=i%5;TH[i%3].append(((r*math.cos(a),r*math.sin(a),h*1.80*s+.10),(L,w,w) if d<2 else (w,L,w) if d<4 else (w,w,L*.6)))
    [multi(b,_rm('hays%x'%c,c,.8),G,.0) for b,c in zip(TH,(0xffe9a0,0xf0c860,0xb98a34))]
    for i in range(46):a=R.uniform(0,2*PI);h=R.uniform(.1,1);r=(1-h**1.6)**.5*2.0*s;st.append(((r*math.cos(a),r*math.sin(a),h*1.75*s+.15),(.035,.035,R.uniform(.25,.5)*s)))
    multi(st,_rm('hay%x'%0xf4d47c,0,0),G,.0);return G
def cypress(x,z,s=1,seed=1):
    R=random.Random(seed);prism(8,.14*s,.12*s,0,.6*s,pbr('trk','weathered_brown_planks',1.0,val=.9),x,z);m=[_rm('cy%d'%i,c,.8) for i,c in enumerate((0x3f7a4a,0x2f6440,0x5a9a58))]
    for i in range(3):
        B=[]
        for _ in range(60):h=R.random();a=R.uniform(0,2*PI);r=(.75*(1-h)**.7+.08)*s*R.uniform(.7,1);q=R.uniform(.22,.40)*s;B.append(((x+r*math.cos(a),-(z+r*math.sin(a)),(.5+h*4.2)*s),(q,q,q*1.15)))
        multi(B,m[i],None,.03)
def sbowl(x,y,z):
    G=bowl(x,y,z,None,0);prism(16,.225,.225,.155,.165,_rm('soup',0xdc8a1e,.06),0,0,G,.0);R=random.Random(5);[tb(.055,.03,.055,_rm('sv%d'%(i%3),(0x4a9a40,0xfaf4e2,0xe8703a)[i%3],.5),R.uniform(-.14,.14),.175,R.uniform(-.14,.14),.01,G) for i in range(13)];return G
def yard(night=0,front=0,h2=1):
    """returns the two hammers and the door"""
    wetness(0);env('gruntowa-meadow-after',.16 if night else 1.0,1.0,cam=.9 if not night else .20);ws,g,wp=WS(),GD(),WP()
    tb(60,.2,70,pbr('yfl','cobblestone_floor_04',2.8,world=1,val=1.25),0,-.1,-4,0);ln=pbr('yln','cobblestone_floor_04',2.0,0xf0dcb4,world=1,val=1.32,mix=.12);tb(4.3,.04,26,ln,0,.012,-1,.005);[tb(.16,.06,26,g,s*2.2,.02,-1,.01) for s in(-1,1)]
    l=bpy.data.lights.new('s','SUN');l.energy=.55 if night else 3.0;l.color=(.55,.68,1) if night else (1,.91,.76);l.angle=.03;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(.80,.34,.55)
    # side walls: arches, hedge, banners
    rf=pbr('yrf','corrugated_iron_02',1.1,0x2f55a8,nor=2.0);hd=[_rm('hg%d'%i,c,.85) for i,c in enumerate((0x4a8a48,0x3a7440))];R=random.Random(3)
    for s in(-1,1):
        tb(.9,4.4,34,ws,s*9.4,2.2,-1,.05);tb(1.2,.30,34,g if 0 else ws,s*9.4,4.5,-1,.04);tb(1.0,.10,34,g,s*9.4,4.72,-1,.02);[tb(.9,.75,.9,ws,s*9.4,5.0,-16+i*2.4,.05) for i in range(14)]
        for z in(-11.5,-6.5,-1.5,3.5,8.5):
            tb(.3,3.0,2.0,_rm('yar',0x8fa8d0,.8),s*8.95,1.5,z,.03);tb(.34,.22,2.3,g,s*8.9,3.05,z,.03);tb(.16,2.3,1.15,pbr('ybn%d'%(s>0),'rough_linen',.9,0x2f55b8,nor=1.6),s*8.72,3.0,z+2.5,.01);tb(.18,.12,1.3,g,s*8.70,4.16,z+2.5,.02);[tb(.05,.14+.14*i,.18,g,s*8.62,2.78+.07*i,z+2.28+.22*i,.005) for i in range(3)]
        for m in hd:multi([((s*R.uniform(7.7,8.5),-R.uniform(-15,14),R.uniform(.15,1.05)),(R.uniform(.35,.7),)*3) for _ in range(95)],m,None,.05)
        multi([((s*R.uniform(7.5,8.1),-R.uniform(-14,13),R.uniform(.5,1.35)),(.16,.16,.12)) for _ in range(46)],_rm('yfw%d'%(s>0),0xffffff if s<0 else 0xffe27a,.7),None,.02)
        [cypress(s*6.9,z,.95,i+3+(s>0)*5) for i,z in enumerate((-11.6,-4.2,11.0))]
        for z in((-12.2,-5.6) if night==2 else (-12.2,-5.6,6.2)):prism(8,.30,.24,0,.45,ws,s*3.6,z,None,.03);prism(8,.10,.09,.45,2.3,g,s*3.6,z,None,.01);tb(.42,.55,.42,lampm('ylp',0xffc060,5.5 if night else 1.2),s*3.6,2.62,z,.05);prism(4,.38,.04,2.9,3.2,g,s*3.6,z,None,.02,PI/4)
    # the hall
    F=HZ-.6
    for s in(-1,1):
        tb(6.6,8.2,1.2,wp,s*5.75,4.1,F,.05);tb(6.8,.9,1.5,ws,s*5.75,.45,F,.05);[tb(.62,8.6,1.7,ws,s*x,4.3,F,.05) for x in(2.75,5.9,8.9)];[tb(.74,.16,1.8,g,s*x,y,F,.02) for x in(2.75,5.9,8.9) for y in(1.0,7.2)]
        for x in(4.3,7.4):tb(1.25,3.0,.2,lampm('ywn',0xffd890,3.4 if night else .9),s*x,3.6,F+.62,.03);[tb(.09,3.1,.12,g,s*x+q,3.6,F+.74,.01) for q in(-.6,0,.6)];[tb(1.4,.09,.12,g,s*x,y,F+.74,.01) for y in(2.1,3.1,4.1,5.1)];tb(1.7,.24,.5,ws,s*x,1.95,F+.7,.03);tb(1.6,.3,.4,g,s*x,5.35,F+.7,.05)
    tb(6.4,2.9,1.2,wp,0,7.25,F,.05);tb(19,.5,1.9,ws,0,8.6,F,.05);tb(19.2,.14,2.0,g,0,8.9,F,.02)
    msh([(-9.8,8.9,F+1.2),(9.8,8.9,F+1.2),(0,12.6,F+1.0),(-9.8,8.9,F-6),(9.8,8.9,F-6),(0,12.6,F-6)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],rf,None,.03);[tb(10.6,.16,.18,g,s*4.9,10.76,F+1.3,.02,rz=-s*.361) for s in(-1,1)]
    prism(20,1.25,1.25,-.15,.15,g,0,0,None,.03).__setattr__('rotation_euler',(PI/2,0,0));o=bpy.context.scene.collection.objects[-1];pos(o,0,10.3,F+1.25);tb(.95,.95,.3,_rm('ycr',0x2f7ae8,.1,emit=.8),0,10.3,F+1.35,.06,rz=PI/4)
    for s in(-1,1):prism(10,1.7,1.6,0,12.2,ws,s*11.2,F-.6,None,.05);prism(10,1.95,1.95,11.9,12.4,g,s*11.2,F-.6,None,.03);prism(10,2.1,.05,12.4,16.6,rf,s*11.2,F-.6,None,.03)
    H1=Hammer(GZ);H2=Hammer(DZ,1) if h2 else None;D_=Door()
    if front:
        for s in(-1,1):tb(6.2,5.6,1.4,ws,s*6.0,2.8,15.4,.06);prism(8,1.0,.95,0,7.2,ws,s*3.2,15.6,None,.05,PI/8);prism(8,1.4,.05,7.2,9.6,rf,s*3.2,15.6,None,.03,PI/8);tb(6.4,.14,1.5,g,s*6.0,5.5,15.4,.02)
        tb(6.0,.9,1.2,ws,0,6.0,15.6,.05);tb(6.1,.14,1.3,g,0,5.5,15.6,.02)
    return H1,H2,D_
class Door:
    """white and gold, five metres high, and very polite"""
    def __init__(s,z=HZ):
        g=GD();w=_rm('dwh',0xf3f0ea,.35);bl=_rm('dbl',0x2f55b8,.45);s.z=z;s.L=[]
        for q in(-1,1):
            G=empty();pos(G,q*2.35,0,z);tb(2.32,5.5,.24,w,-q*1.17,2.75,0,.03,G);[tb(1.72,1.42,.12,bl,-q*1.17,y,.10,.05,G) for y in(1.05,2.75,4.45)];[tb(1.42,1.12,.12,w,-q*1.17,y,.14,.05,G) for y in(1.05,2.75,4.45)];[tb(2.34,.12,.30,g,-q*1.17,y,0,.02,G) for y in(.10,1.9,3.6,5.42)];tb(.12,5.4,.30,g,-q*2.28,2.75,0,.02,G);tball(.17,-q*1.95,2.5,.28,g,G);prism(12,.24,.24,2.46,2.54,g,0,0,G,.01).__setattr__('hide_render',True);s.L.append((G,q))
        tb(.3,5.9,.5,g,-2.5,2.9,z,.04);tb(.3,5.9,.5,g,2.5,2.9,z,.04);tb(5.3,.35,.6,g,0,5.75,z,.05)
        E_=s.E=empty();pos(E_,0,6.75,z+.42);prism(24,.74,.74,-.10,.10,g,0,0,E_,.03).rotation_euler=(PI/2,0,0);prism(24,.60,.60,-.11,.13,_rm('dew',0xf4f8ff,.25,emit=.5),0,0,E_,.02).rotation_euler=(PI/2,0,0);s.im=_rm('dei',0x38b8ff,.15,emit=3);I=s.I=empty(E_);tball(.30,0,0,.12,s.im,I,(1,1,.45));tball(.14,0,0,.20,_rm('hep',0x061020,.2),I,(1,1,.5));tball(.055,.10,.11,.26,_rm('heh',0xffffff,.2,emit=3),I);s.lid=[empty(E_),empty(E_)];[tb(1.22,.66,.12,g,0,sg*.33,.18,.04,s.lid[i]) for i,sg in enumerate((1,-1))]
        tb(11,8,.1,_rm('din2',0x9a6a3a,.8,emit=.35),0,4,z-9,.0);[tb(.3,8,9,_rm('din3',0xd8b080,.8),q*5.2,4,z-4.8,.0) for q in(-1,1)];tb(11,.2,9,_rm('din3',0,0),0,8,z-4.8,0);[tb(1.2,3.6,.1,lampm('din',0xffc070,2.0),q*3.2,3.6,z-8.9,.02) for q in(-1,1)];tb(3.2,.03,8.6,_rm('din4',0xa02c3c,.8),0,.02,z-4.7,0);tb(1.7,.16,4.6,_rm('din5',0x6a4428,.6),0,1.02,z-5.2,.03);[tb(.2,1.0,.2,_rm('din5',0,0),a*.6,.5,z-5.2+b*2,.02) for a in(-1,1) for b in(-1,1)];[tb(.12,1.7,.7,_rm('din4',0,0),q*1.35,1.0,z-5.2+b*1.3,.03) for q in(-1,1) for b in(-1,1)];tb(1.1,2.5,.14,_rm('din4',0,0),0,1.35,z-8.0,.04);[prism(8,.06,.06,1.1,1.6,_rm('wax',0xfbf3dc,.45,emit=.10),0,z-5.2+b) for b in(-1.4,0,1.4)]
        s.gl=LAY(rl((0,4.6,z-2.0),(0,1.2,z-5.5),0,(1,.78,.46),3.2,3.0))
    def set(s,op=0,look=(0,0),open_=1,glow=0):
        for G,q in s.L:rot(G,0,q*1.75*op,0)
        pos(s.I,look[0]*.22,look[1]*.22,0);s.gl.data.energy=520*glow
        for q,L in zip((1,-1),s.lid):pos(L,0,q*(.02+.57*open_),0);L.scale=(1,1,max(.15,1-.8*open_))
# ---------------------------------------------------------------- the hall
TY=1.02;T0,T1_=4.2,-4.4     # table top height, its near and far end
def plate(x,z,food=1,p=None,y=None):
    G=empty(p);pos(G,x,TY if y is None else y,z);w=_rm('plt',0xf6f2ea,.3);prism(18,.20,.31,0,.045,w,0,0,G,.01);prism(18,.315,.315,.035,.05,GD(),0,0,G,.004)
    if food==1:tb(.26,.13,.18,_rm('fd1',0xb8622c,.5),0,.11,0,.05,G);tb(.10,.08,.08,_rm('fd2',0x6fb04a,.6),.13,.09,.10,.02,G);tb(.10,.08,.08,_rm('ing%x'%0xf07a2a,0,0),-.13,.09,.09,.02,G)
    if food==2:prism(16,.20,.12,.04,.26,_rm('pud',0xf4c860,.25),0,0,G,.03);prism(16,.13,.10,.25,.30,_rm('pud2',0x8a4420,.2),0,0,G,.01)
    return G
def candle(x,z,h=.55,y=None,e=1,p=None,r=.075):
    """returns set(height, flame)"""
    G=empty(p);pos(G,x,TY if y is None else y,z);prism(14,.17,.13,0,.06,GD(),0,0,G,.01);C=empty(G);wx=_rm('wax',0xfbf3dc,.45,emit=.10);prism(14,r,r*.95,0,1,wx,0,0,C,.0);W=empty(G);prism(6,.012,.012,0,.06,_rm('wck',0x201810,.8),0,0,W,.0);F=empty(W);fl=_rm('flm',0xffa030,.4,emit=9);f2=_rm('flm2',0xfff0b0,.4,emit=14);prism(8,.028,.058,.05,.11,fl,0,0,F,.0);prism(8,.058,.004,.11,.29,fl,0,0,F,.0);prism(8,.02,.036,.06,.10,f2,0,0,F,.0);prism(8,.036,.004,.10,.20,f2,0,0,F,.0)
    def st(h_=h,k=1,t=0):
        C.scale=(1,1,max(.02,h_));pos(C,0,.06,0);pos(W,0,.06+h_,0);hide(F,k<.03);F.scale=(k*(1+.07*sin(t*17+x)),k*(1+.07*sin(t*13+z)),k*(1+.16*sin(t*11+x*3)));rot(F,.10*sin(t*5+z),0,.10*sin(t*6+x))
    st();st.G=G;return st
def chair(x,z,ry=0,p=None,big=0):
    G=empty(p);pos(G,x,0,z);rot(G,0,ry,0);w=pbr('chw','dark_wooden_planks',1.0,val=1.5);b=pbr('chc','rough_linen',.9,0xa83040,nor=1.6);g=GD();h=2.0+.5*big
    tb(.84,.12,.80,w,0,.56,0,.02,G);tb(.74,.10,.70,b,0,.64,.01,.04,G);[tb(.11,.56,.11,w,a*.36,.28,c*.34,.01,G) for a in(-1,1) for c in(-1,1)];[tb(.11,h-.5,.11,w,a*.37,.55+(h-.5)/2,-.37,.01,G) for a in(-1,1)];tb(.66,h-1.05,.08,b,0,.98+(h-1.05)/2,-.36,.03,G);tb(.86,.16,.14,w,0,h,-.37,.03,G);[tball(.075,a*.37,h+.13,-.37,g,G) for a in(-1,1)];return G
def nearwall(z=10.6):
    wp=pbr('hws2','medieval_blocks_03',3.6,0xf6e6c8,val=1.30,world=1,mix=.42);ws=WS();g=GD();wn=pbr('hwn','dark_wooden_planks',1.6,0x9a6238,val=1.35,world=1,mix=.35);lp=lampm('hsc',0xffb860,7.0)
    for q in(-1,1):tb(3.3,2.3,.16,wn,q*4.72,1.25,z-.30,.02);tb(3.4,.14,.22,g,q*4.72,2.44,z-.30,.02);[tb(.09,2.2,.22,g,q*4.72+x,1.25,z-.32,.01) for x in(-1.2,-.4,.4,1.2)];tb(.16,.62,.36,g,q*4.3,3.5,z-.40,.02);tb(.36,.50,.36,lp,q*4.3,4.0,z-.62,.05);prism(4,.34,.04,4.27,4.53,g,q*4.3,z-.62,None,.02,PI/4)
    [tb(5.0,9.4,.5,wp,q*4.9,4.7,z,.03) for q in(-1,1)];tb(5,4.0,.5,wp,0,7.6,z,.03);[tb(.7,6.0,.8,ws,q*2.6,3.0,z,.05) for q in(-1,1)];tb(6.1,.6,.98,ws,0,5.8,z,.05);tb(60,.2,30,pbr('nwf','stone_pavers',3.0,0xb9a37e,world=1,val=.9,mix=.1),0,-.12,z+15,0);tb(26,5,.6,ws,0,2.5,z+16,.05);tb(26,.2,.8,GD(),0,5.0,z+16,.02);[cypress(q*4.0,z+9,1.1,3+q) for q in(-1,1)]
    l=bpy.data.lights.new('s','SUN');l.energy=2.2;l.color=(1,.90,.72);l.angle=.03;o=link(bpy.data.objects.new('s',l));o.rotation_euler=(-.75,.2,0)
def hall(night=0,ch=((-1,1.9),(1,1.9),(-1,-1.0),(1,-1.0)),dish=1,top=1,seat=1):
    _rm('wax',0xfbf3dc,.45,emit=.10);_rm('flm',0xffa030,.4,emit=9);_rm('flm2',0xfff0b0,.4,emit=14)   # made here first: the chandeliers only look them up
    wetness(0);env('gruntowa-meadow-after',.22 if night else .40,1.0,cam=1.0);ws,g=WS(),GD();wp=pbr('hws2','medieval_blocks_03',3.6,0xf6e6c8,val=1.30,world=1,mix=.42);wd=WD();fl=pbr('hfl','monastery_stone_floor',3.2,0xd9c29a,world=1,val=.95,mix=.15);tb(15,.2,26,fl,0,-.1,2,0);cl=pbr('hcl','rough_linen',1.2,0xa02c3c,nor=1.6);tb(4.6,.03,22,cl,0,.015,3,.005);[tb(.14,.035,22,g,s*2.15,.018,3,.003) for s in(-1,1)]
    gl=lampm('hgl',0xcfe0ff if not night else 0x6a90d8,2.0 if not night else 1.0)
    for s in(-1,1):
        tb(.5,1.3,26,ws,s*7.1,.65,2,.05);tb(.3,8.4,26,wp,s*7.1,5.4,2,.02)
        for z in(-5.0,-.8,3.4,7.6,11.8):
            tb(.62,8.6,.62,ws,s*6.85,4.3,z+2.1,.04);tb(.72,.14,.72,g,s*6.85,1.4,z+2.1,.02);tb(.72,.14,.72,g,s*6.85,6.9,z+2.1,.02);tb(.12,4.2,1.9,gl,s*6.95,4.0,z,.02);prism(16,.95,.95,-.06,.06,gl,0,0,None,.01).__setattr__('rotation_euler',(0,PI/2,0));pos(bpy.context.scene.collection.objects[-1],s*6.95,6.1,z);[tb(.18,5.2,.08,g,s*6.86,4.4,z+q,.01) for q in(-.95,0,.95)];[tb(.18,.08,1.95,g,s*6.86,y,z,.01) for y in(1.95,3.0,4.05,5.1,6.1)];tb(.6,.2,2.4,ws,s*6.75,1.8,z,.03)
            bn=pbr('hbn','rough_linen',.9,0x2f55b8,nor=1.8);tb(.06,2.5,1.0,bn,s*6.42,4.6,z+2.1,.01);tb(.10,.10,1.2,g,s*6.42,5.88,z+2.1,.02);[tb(.05,.14+.14*i,.18,g,s*6.37,4.3+.07*i,z+1.88+.22*i,.005) for i in range(3)]
    for z in(-3,1.2,5.4,9.6):tb(14,.5,.5,wd,0,7.7,z,.04);[tb(.3,2.4,.3,wd,s*5.9,7.0,z,.03,rz=s*.9) for s in(-1,1)]
    tb(15,.3,26,pbr('drf','dark_wooden_planks',2,val=.75),0,9.4,2,.02)
    # far wall: the great hearth
    B=-8.6;tb(15,9.6,.5,wp,0,4.8,B-.3,.03);tb(15,1.2,.8,ws,0,.6,B,.05);[tb(.9,9.4,.9,ws,s*x,4.7,B,.05) for s in(-1,1) for x in(3.6,6.6)];[tb(1.0,.15,1.0,g,s*x,6.9,B,.02) for s in(-1,1) for x in(3.6,6.6)]
    tb(5.4,.55,1.3,ws,0,3.55,B+.1,.06);tb(5.6,.14,1.4,g,0,3.88,B+.1,.02);[tb(.9,3.4,1.2,ws,s*2.1,1.7,B+.1,.05) for s in(-1,1)];tb(3.4,3.2,.2,_rm('hrt',0x1a1210,.9),0,1.6,B-.02,0);em=_rm('emb',0xff7a20,.4,emit=7);R=random.Random(4);FL=[]
    for i in range(7):x=-1.0+i*.33;G=empty();pos(G,x,.25,B+.35);prism(6,.20,.26,0,.4,em,0,0,G,.0);prism(6,.26,.02,.4,1.0+.5*R.random(),em,0,0,G,.0);FL.append((G,R.uniform(0,6)))
    [prism(10,.16,.16,-1.1,1.1,pbr('trk','weathered_brown_planks',1.0,val=.9),0,0,None,.02).__setattr__('rotation_euler',(0,PI/2,0)) for _ in(0,)];pos(bpy.context.scene.collection.objects[-1],0,.22,B+.5)
    prism(24,1.35,1.35,-.12,.12,g,0,0,None,.03).__setattr__('rotation_euler',(PI/2,0,0));pos(bpy.context.scene.collection.objects[-1],0,5.75,B+.2);prism(24,1.15,1.15,-.14,.14,_rm('dbl',0x2f55b8,.45),0,0,None,.02).__setattr__('rotation_euler',(PI/2,0,0));pos(bpy.context.scene.collection.objects[-1],0,5.75,B+.25);tb(.85,.85,.3,g,0,5.75,B+.35,.05,rz=PI/4);tb(.55,.55,.34,_rm('ycr',0x2f7ae8,.1,emit=.8),0,5.75,B+.38,.05,rz=PI/4)
    # dressed like the town in EP.1: wood panels, lamps to blur, a string of flags
    wn=pbr('hwn','dark_wooden_planks',1.6,0x9a6238,val=1.35,world=1,mix=.35);lp=lampm('hsc',0xffb860,7.0)
    for q in(-1,1):
        tb(2.05,2.5,.16,wn,q*5.1,2.45,B+.02,.02);tb(2.1,.14,.22,g,q*5.1,3.74,B+.04,.02);[tb(.09,2.3,.22,g,q*5.1+x,2.45,B+.05,.01) for x in(-.68,0,.68)]
        for x in(3.6,6.6):tb(.16,.62,.40,g,q*x,2.80,B+.62,.02);tb(.36,.50,.36,lp,q*x,3.30,B+.78,.05);prism(4,.34,.04,3.57,3.83,g,q*x,B+.78,None,.02,PI/4)
        for z in(-5.0,-.8,3.4,7.6,11.8):tb(.10,1.15,1.9,wn,q*6.80,1.15,z,.02)
        for z in(-2.9,1.3,5.5):tb(.36,.46,.36,lp,q*6.36,3.35,z,.05);tb(.40,.08,.40,g,q*6.36,3.08,z,.02);prism(4,.32,.04,3.60,3.84,g,q*6.36,z,None,.02,PI/4)
    fc=[_rm('fl%d'%i,c,.8) for i,c in enumerate((0x2f62c8,0xf6efe0,0xe8b040))]
    for zz,y0 in((B+1.5,7.75),(-2.2,7.35),(4.2,7.35)):
        f_=lambda x:y0-.75*(1-(x/6.4)**2);ttube([(x*.8,f_(x*.8),zz) for x in range(-8,9)],1,wd,None,.018)
        for i in range(17):x=-6.0+i*.75;y=f_(x);msh([(x-.24,y,zz),(x+.24,y,zz),(x,y-.56,zz+.05),(x,y-.05,zz-.02)],[(0,2,1),(0,1,2)],fc[i%3],None,.0)
    # the table
    S={'fl':FL,'c':[],'p':[]};wt=pbr('ttp','wood_table_worn',1.8,val=1.2);L=T0-T1_;zc=(T0+T1_)/2
    if top:
        tb(2.1,.12,L,wt,0,TY-.06,zc,.03);tb(1.96,.14,L-.2,wd,0,TY-.18,zc,.02);[tb(.24,TY-.2,.24,wd,a*.78,(TY-.2)/2,z,.03) for a in(-1,1) for z in(T0-.4,zc,T1_+.4)];rn=pbr('trn','rough_linen',.8,0xf6f0e4,nor=1.2);tb(.86,.012,L+.02,rn,0,TY+.004,zc,.003);[tb(.05,.014,L+.02,g,s*.40,TY+.005,zc,.002) for s in(-1,1)]
    if seat:S['big']=chair(0,T1_-.75,0,None,1);S['ch']=[chair(s*1.72,z,-s*PI/2) for s,z in ch]
    if dish:S['c']=[candle(x,z,.42) for x,z in((.0,2.9),(0,.4),(0,-1.9))]
    for x,z in((-3.0,1.2),(3.0,1.2)):   # chandeliers
        G=empty();pos(G,x,5.9,z);prism(16,.95,.95,-.05,.05,g,0,0,G,.02);prism(16,.80,.80,-.052,.052,wd,0,0,G,.02);ttube([(0,.05,0),(0,2.4,0)],1,g,G,.03);[(prism(8,.055,.05,.05,.30,_rm('wax',0,0),.82*math.cos(a),.82*math.sin(a),G,.0),prism(8,.05,.01,.32,.50,_rm('flm',0,0),.82*math.cos(a),.82*math.sin(a),G,.0)) for a in[i*PI/4 for i in range(8)]]
    if not night:
        for z in(-3,2,7):LAY(rl((-6.5,4.8,z),(0,1.2,z+.5),360,(.70,.83,1),2.2,3.4))
        for z in(0,6):LAY(rl((6.3,4.6,z),(0,1.4,z),150,(1,.86,.68),2.0,2.6))
    S['fire']=LAY(rl((0,1.7,B+1.4),(0,1.6,2),170 if not night else 210,(1,.52,.22),1.8));S['amb']=LAY(rl((0,7.2,1.5),(0,1,1.5),190 if not night else 70,(.96,.95,.96) if not night else (.5,.65,1),3.2))
    def tick(t):
        for G,p in FL:G.scale=(1.35+.14*sin(t*9+p),1.2+.12*sin(t*8+p),1.75+.35*sin(t*7+p*2)+.15*sin(t*17+p))
        S['fire'].data.energy=(170 if not night else 210)*(1+.10*sin(t*11)+.07*sin(t*17))
    S['tick']=tick;S['FL']=FL;return S
# ---------------------------------------------------------------- effects
class Ribbon:
    """the smell of soup, drawn as a golden stream along a path P(s)"""
    def __init__(s,P,n=64,r=.17):
        s.P=P;s.n=n;m=_rm('aro',0xffae2c,.5,emit=1.5,alpha=.15);m2=_rm('aro2',0xfff0b8,.4,emit=5);R=random.Random(7);s.B=[tball(r*R.uniform(.7,1.25),0,0,0,m) for _ in range(n)];s.S=[tb(.06,.06,.06,m2,0,0,0,.01) for _ in range(n//2)];s.r=[(R.uniform(0,6),R.uniform(-1,1),R.uniform(-1,1)) for _ in range(n)]
    def tick(s,t,a,b,fl=.10):
        """stream reaches from a to b (0..1 on the path)"""
        for i,o in enumerate(s.B):
            q=(i/s.n+t*fl)%1;v=a<q<b;hide(o,not v)
            if v:x,y,z=s.P(q);p=s.r[i];w=.16;k=min(1,(b-q)/.08,(q-a)/.05);pos(o,x+w*sin(q*19-t*4),y+w*math.cos(q*15-t*3),z+w*.6*sin(q*13+t));o.scale=(k*1.5,k*1.5,k*.8)
        for i,o in enumerate(s.S):
            q=(i*2/s.n+t*fl*1.7)%1;v=a<q<b;hide(o,not v)
            if v:x,y,z=s.P(q);p=s.r[i];pos(o,x+.34*p[1]*sin(t*2+p[0]),y+.34*p[2],z+.3*math.cos(t*2+p[0]));rot(o,t*3+p[0],t*2,0)
class Ice:
    """a sheet that races along the lane from z0 toward -z, with crystals standing up at its edges"""
    def __init__(s,z0,ln,w=4.2,seed=3):
        m=_rm('ice',0xb8e8ff,.05,emit=.10);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;m2=_rm('ice2',0x7fd0ff,.08,emit=.35);s.z0,s.ln=z0,ln;s.G=empty();pos(s.G,0,0,z0);R=random.Random(seed);s.sh=tb(w,.05,ln,m,0,.035,-ln/2,.01,s.G);s.sh.name='icesheet';s.C=[]
        for i in range(44):
            q=(i+.5)/44;sd=R.choice((-1,1));x=sd*R.uniform(w*.40,w*.56);h=R.uniform(.35,1.0);G=empty();pos(G,x,0,z0-q*ln);prism(5,R.uniform(.10,.20),.01,0,h,m2 if i%2 else m,0,0,G,.0);rot(G,R.uniform(-.4,.4),R.uniform(0,3),-sd*R.uniform(.1,.6));s.C.append((G,q))
        W=_rm('ice3',0xffffff,.5,emit=.8);s.V=[tb(R.uniform(.5,1.4),.012,.03,W,R.uniform(-1.6,1.6),.064,-R.uniform(.3,ln-.3),.0,s.G,R.uniform(0,3)) for _ in range(26)]
    def set(s,k,y=1):
        s.G.scale=(1,max(.001,k),1);hide(s.sh,k<=0);[hide(o,k<=0) for o in s.V]
        for G,q in s.C:a=clamp((k-q)/.06);b=a*(1+.25*sin(a*PI))*y;G.scale=(b,b,max(.001,b));[hide(c,b<=.01) for c in G.children]
__all__=[k for k in globals() if not k.startswith('__')]
