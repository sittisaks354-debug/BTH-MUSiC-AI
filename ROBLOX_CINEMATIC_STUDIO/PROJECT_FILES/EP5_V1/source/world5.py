"""EP.5 sets: the abyss behind the stone door, slabs that read numbers, the wish ring, the long fall, the bottom."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/924393148190/scratchpad/ep04')
from world4 import *
import math
import film as _fm,town17 as _tw
def _fc5(J,who=None,seed=0,nob=0,**k):
    """same face, but nobody starts a shot with closed eyes"""
    b=.08 if ((_fm.NOW+seed+.9)%2.9)<.14 and not nob else 1
    k.setdefault('mouth',0);k['eye']=min(k.get('eye',1),9 if b==1 else b);J['F'].draw(**k)
_tw.fc=_fc5
import eng as _en
if not hasattr(blocky,'_C0'):blocky._C0=blocky.Cubes
class _CubesFace(blocky._C0):
    """floating paper and sparks never pass in front of a face"""
    def __init__(s,*a,**k):super().__init__(*a,**k);_en.LATE.append(s.cull)
    def cull(s,t):
        if not rig.CAM:return
        bpy.context.view_layer.update();C=rig.CAM.matrix_world.translation;H=[J['head'].matrix_world@V((0,0,.45)) for J in _en.perf.CH if 'head' in J]
        for o,*_ in s.L:
            k=1
            for h in H:
                v=h-C;d=v.length;v=v/d;w=o.location-C;q=w.dot(v)
                if .05<q<d+.35 and (w-v*q).length*d/q<.92:k=.0001;break
            o.scale=(k,)*3
blocky.Cubes=_CubesFace

def ptx5(n,w,h,f,emit=0,rough=.7):return ptex('e5_'+n,w,h,f,emit,rough)
def lift(m,c,k):
    """a little of its own light, so the shadow side of the far rock is never black"""
    b=m.node_tree.nodes['Principled BSDF'].inputs;b['Emission Color'].default_value=(*[((c>>q&255)/255)**2.2 for q in(16,8,0)],1);b['Emission Strength'].default_value=k;return m
AR=lambda:lift(pbr('ark','rock_wall_10',3.4,0xa79fd4,val=1.55,world=1,mix=.45),0x9488e0,.34)
AR2=lambda:lift(pbr('ark2','rock_wall_10',2.2,0xb8b0d4,val=1.35,world=1,mix=.34,nor=1.6),0x9a90e0,.20)
SB=lambda:pbr('slb5','medieval_blocks_03',1.5,0xc4bcd4,val=1.18,nor=1.7)
def farabyss(warm=0):
    """the far end of the abyss: bright mist, three layers of pillars. warm=1: the wish ring shines there"""
    def d(dr):
        import numpy as np
        from PIL import Image
        R=random.Random(4);im=dr._image
        for y in range(1024):
            k=y/1023;a=(52,48,124);b=(134,130,226);c=(214,200,255);q=min(1,k/.50);w=max(0,1-abs(k-.52)/.30);e=max(0,(k-.64)/.36);col=[(a[i]+(b[i]-a[i])*q**1.1)*(1-w*.75)+c[i]*w*.75 for i in range(3)];dr.line([0,y,1024,y],fill=tuple(int(v*(1-.42*e)) for v in col))
        for lay,cc in enumerate(((158,144,232),(120,108,202),(84,76,164))):
            for q in(-1,1):
                for i in range(3-(lay==2)):
                    x0=512+q*(200+100*lay+i*120+R.uniform(-30,30));w0=R.uniform(40,76)*(1+.3*lay);P=[];P2_=[]
                    for j in range(13):y=j*1024/12;P.append((x0-w0*(1+.25*sin(j*1.7+i+lay))+R.uniform(-8,8),y));P2_.append((x0+w0*(1+.25*sin(j*2.1+i))+R.uniform(-8,8),y))
                    dr.polygon(P+P2_[::-1],fill=cc)
            for i in range(6):x=512+R.choice((-1,1))*R.uniform(260,450);y=R.uniform(300,860);w=R.uniform(14,38);dr.polygon([(x-w,y),(x+w,y+R.uniform(-5,5)),(x+w*.3,y+w*1.3),(x-w*.2,y+w*1.6)],fill=cc)
        if warm:
            yy,xx=np.mgrid[0:1024,0:1024];A=np.asarray(im).astype('f4');r=np.hypot(xx-512,(yy-532)*1.0);th=np.arctan2(yy-532,xx-512);g=np.clip(.95*np.exp(-(r/110)**1.2)+.62*np.exp(-(r/290)**1.6)*(1+.22*np.cos(th*12)),0,1)[...,None];c_=np.array((255,206,164),'f4');im.paste(Image.fromarray(np.clip(255-(255-A)*(255-g*c_)/255,0,255).astype('u1')))
    return ptx5('far%d'%warm,1024,1024,d,emit=1.15,rough=1)
def crystals(x,y,z,s=1,c=0,seed=1,face=0):
    col=((0xb890ff,0x7a50e0),(0x86e0ff,0x3a90d8),(0xffc070,0xd87a30))[c];m=_rm('cry%d'%c,col[0],.12,emit=.95);m2=_rm('cryb%d'%c,col[1],.15,emit=.45);R=random.Random(seed);G=empty();pos(G,x,y,z)
    for i in range(6):q=empty(G);rot(q,R.uniform(-.6,.6),R.uniform(0,6),face+R.uniform(-.5,.5));h=R.uniform(.5,1.5)*s;r=R.uniform(.09,.20)*s;prism(6,r,r*.9,0,h*.72,(m,m2)[i%2],0,0,q,.01);prism(6,r*.9,.01,h*.72,h,(m,m2)[i%2],0,0,q,.01)
    return G
def floater(x,y,z,s=1,seed=1,m=None,top=1):
    """an island of rock hanging in the air"""
    R=random.Random(seed);G=empty();pos(G,x,y,z);lathe([(.15*s,-1.7*s),(.50*s,-1.1*s),(.95*s,-.45*s),(1.15*s,-.08*s),(1.05*s,.06*s)],9,m or AR2(),G,cap=(1,1),bev=.04*s);top and lathe([(1.02*s,.05*s),(.95*s,.16*s)],9,pbr('clg','leafy_grass',2.6,0x7ab09a,world=1,val=.82,mix=.16,nor=1.8),G,cap=(0,1),bev=.02);rot(G,0,R.uniform(0,6),0);return G
def depth5(seed=3,z0=14,z1=-46,x0=9.0,far=-52,warm=0,low=1,fl=1,rev=0):
    """walls of rock left and right that go down for ever, crystals on ledges, islands in the mist"""
    wetness(0);env('gruntowa-meadow-after',.42,1.0,tint=(.84,.86,1.0),cam=.02);R=random.Random(seed);rk=AR();rk2=AR2()
    film.card(110,96,farabyss(warm),0,3.5,far)
    if rev:o=film.card(110,96,farabyss(0),0,3.5,46);o.rotation_euler[2]=PI
    n=int((z0-z1)/4.2)
    for s in(-1,1):
        for i in range(n):
            z=z0-i*4.2;w=R.uniform(3.4,5.6);tb(w,46,4.9,rk,s*(x0+w*.5+R.uniform(0,1.8)),-3,z,.6,None,R.uniform(-.04,.04),R.uniform(-.25,.25),s*R.uniform(-.03,.06),taper=(.9,.9))
            for j in range(3):q=R.uniform(.9,2.0);y=R.uniform(-8,9);tb(q*1.7,q*1.1,q*1.7,rk2,s*(x0+R.uniform(-.5,.5)),y,z+R.uniform(-2,2),.25*q,None,R.uniform(-.3,.3),R.uniform(0,3),R.uniform(-.3,.3),taper=(.75,.75))
            if i%2==0:crystals(s*(x0-.4),R.uniform(-4,7),z+1,R.uniform(1.0,1.8),(i//2)%2,i*3+(s>0),-s*.9)
    for i in range(12 if fl else 0):x=R.choice((-1,1))*R.uniform(4.2,8.2);floater(x,R.uniform(-9,6.5),R.uniform(z1+6,z0-9),R.uniform(.5,1.5),i,rk2,i%2)
    for i in range(9):floater(R.uniform(-6,6),R.uniform(-17,-7),R.uniform(z1+4,z0-4),R.uniform(1.0,2.4),i+30,rk2,0)
    if low:o=film.card(70,90,_rm('lowmist',0x8f86e6,1,emit=.55),0,-20,-16,rx=-PI/2);o.visible_shadow=False
    [mist(z,70,20,e_,0xc8bcff,'mist5') for z,e_ in((-16,.10),(-30,.20))]
    S=dict(sp=blocky.Cubes(80,7.0,11,(0xc8b0ff,0xa8e8ff,0xffe2a0),seed,.05,6),R=R)
    LAY(rl((-3.5,15,2),(0,0,-3),900,(.72,.80,1),5,7));LAY(rl((0,-9,-6),(0,0,-6),420,(.66,.56,1),8,8));S['tick']=lambda t,z=2,v=1.5:S['sp'].tick(t*v,0,-4,z,1.0);return S
class Slab:
    """a stone that reads the number of whoever steps on it. set() moves it; say(i) writes what it read on its front edge"""
    N=0
    def __init__(s,x,z,w=2.7,d=1.42,h=.46,vals=('700','?'),y=0):
        Slab.N+=1;k=Slab.N;R=random.Random(k);s.x,s.z,s.y=x,z,y;G=s.G=empty();pos(G,x,y,z);tb(w,h,d,SB(),0,-h/2,0,.07,G);tb(w*.80,h*1.3,d*.74,AR2(),0,-h*1.25,0,.14,G,taper=(1.15,1.1));tb(w*.42,h*1.2,d*.4,AR2(),R.uniform(-.3,.3),-h*2.2,0,.14,G,taper=(1.5,1.5))
        s.m=_rm('rn%d'%k,0x7fe0ff,.3,emit=1.0);g=GD();[tb(w-.10,.05,.05,g,0,-.03,q*(d/2-.10),.01,G) for q in(-1,1)];[tb(.05,.05,d-.2,g,q*(w/2-.10),-.03,0,.01,G) for q in(-1,1)]
        r=.46;ttube([(r*math.cos(a),.012,r*math.sin(a)) for a in[i*PI/10 for i in range(21)]],1,s.m,G,.022);[tb(.18,.024,.05,s.m,(r+.20)*math.cos(a),.010,(r+.20)*math.sin(a),.005,G,ry=-a) for a in[i*PI/3 for i in range(6)]]
        s.T=[]
        for v in vals:
            T=txt(v,0xb060ff if '?' in v else colr(v),.66,3.4,0);T.parent=G;pos(T,0,.37,d/2-.06);T.rotation_euler=(0,0,0);s.T.append(T);hide(T)
        s.cr=[tb(R.uniform(.5,1.1),.012,.035,s.m,R.uniform(-.8,.8),.014,R.uniform(-.45,.45),0,G,0,R.uniform(0,3),0) for _ in range(7)];[hide(c) for c in s.cr]
        s.b=s.m.node_tree.nodes['Principled BSDF'].inputs
    def set(s,dy=0,rx=0,rz=0,dx=0,red=0,say=None,k=1.0,crack=0,hid=False):
        pos(s.G,s.x+dx,s.y+dy,s.z);rot(s.G,rx,0,rz);c=[lerp(a,b,red) for a,b in zip((.21,.74,1.0),(1.0,.08,.05))];
        for n in('Base Color','Emission Color'):s.b[n].default_value=(*c,1)
        s.b['Emission Strength'].default_value=k*lerp(1.0,3.4,red);[hide(T,i!=say) for i,T in enumerate(s.T)];[hide(q,not crack) for q in s.cr]
        if hid:hide(s.G)
def drops(t,t0,g=15):
    """height lost since t0"""
    q=max(0,t-t0);return-.5*g*q*q
def ledge(edge=3.0,wall=0,w=15,depth=17,far=0,px=1.43):
    """the near bank. wall=1: the stone door stands at its back and its violet light falls out of the opening. far=1: the bank is on the camera's side, its edge looks away from us"""
    fl=pbr('gfl','cobblestone_floor_04',2.8,0xc4bcc4,world=1,val=1.15,mix=.22,nor=1.5);rk=AR2();f_=-1 if far else 1;c=edge-f_*depth/2;tb(w,1.0,depth,fl,0,-.5,c,.10);tb(w*.96,20,depth*.96,AR(),0,-11,c,.5,taper=(.8,.8));R=random.Random(8)
    for i in range(13):x=-w/2+i*w/12;q=R.uniform(.5,1.05)*(.7 if far else 1);tb(q*1.5,q*1.0,q*1.1,rk,x+R.uniform(-.2,.2),-.52-.1*q,edge-f_*.05+R.uniform(-.12,.10),.16*q,None,R.uniform(-.25,.25),R.uniform(0,3),R.uniform(-.2,.2),taper=(.85,.85))
    g=GD();st=pbr('gs2','medieval_blocks_03',1.9,0xd4cbd0,val=1.20,world=1,mix=.40)
    for q in(-1,1):
        G=empty();pos(G,q*px,0,edge-f_*.65);prism(8,.30,.24,0,.22,st,0,0,G,.03);prism(8,.19,.16,.22,1.10,st,0,0,G,.03);prism(8,.25,.25,1.10,1.20,g,0,0,G,.01);tball(.17,0,1.42,0,_rm('pst5',0xffc870,.3,emit=5),G);LAY(rl((q*px*.94,1.75,edge-f_*.3),(0,1.2,edge-f_*1),30,(1,.74,.42),.35))
    if wall:
        z=edge-13.5;wl=pbr('gst','medieval_blocks_03',2.8,0xbcb6c2,val=1.15,world=1,mix=.42);[tb(9.2,26,1.0,wl,q*7.9,10,z,.05) for q in(-1,1)];tb(7,14,1.0,wl,0,16.6,z,.05)
        [tb(1.1,10.2,1.5,st,q*3.45,5.0,z+.35,.08) for q in(-1,1)];tb(8.4,1.4,1.7,st,0,10.4,z+.35,.10);[tb(1.2,.14,1.6,g,q*3.45,y,z+.35,.02) for q in(-1,1) for y in(1.1,8.6)];tb(8.5,.16,1.8,g,0,9.75,z+.35,.02)
        film.card(5.9,9.8,ptx5('dor',256,512,lambda dr:[dr.line([0,y,256,y],fill=tuple(int(a+(b-a)*(y/511)**1.2) for a,b in zip((104,78,188),(222,196,255)))) for y in range(512)],emit=.95,rough=1),0,4.9,z-.10);ring=_rm('grg5',0x9a6aff,.3,emit=1.5);ttube([(2.9*math.cos(a),6.2+2.9*math.sin(a),z+.5) for a in[i*PI/18 for i in range(37)]],1,ring,None,.07)
        for q in(-1,1):
            [tb(.16,11,.24,g,q*x,6,z+.52,.03) for x in(4.75,7.55)];[tb(2.9,.14,.24,g,q*6.15,y,z+.52,.03) for y in(1.0,6.3,11.4)];[tb(2.5,4.9 if k==0 else 4.7,.16,AR2(),q*6.15,3.65 if k==0 else 8.85,z+.50,.06) for k in(0,1)]
            for k in range(5):a=k*1.9+q;X=q*6.15;Y=2.3+k*.75;ttube([(X-.75,Y,z+.64),(X-.25+.3*sin(a),Y+.34*math.cos(a),z+.64),(X+.25,Y-.25*sin(a*2),z+.64),(X+.75,Y+.1,z+.64)],1,ring,None,.045)
            crystals(q*4.9,0,z+1.5,1.25,0,7+q,0);crystals(q*7.0,0,z+1.7,1.7,1,9+q,0);tb(.5,.16,.5,g,q*4.45,3.55,z+.75,.04);tball(.26,q*4.45,3.95,z+.85,_rm('pst5',0xffc870,.3,emit=5));LAY(rl((q*4.6,3.9,z+1.5),(q*5.4,2.4,z),90,(1,.74,.42),.5))
        LAY(rl((0,4.5,z+1.3),(0,1.5,edge),420,(.70,.50,1),4.5,7));[rayc(x,z+4,4,15,r,'ray6',0xc8b0ff,.20) for x,r in((-3.4,.18),(3.0,-.16))]
def wishring(z=-6.5,y=3.5,r=2.9,s=1,lit=1):
    """a standing ring of gold; a thin sheet of light inside, words can burn in it"""
    G=empty();pos(G,0,y,z);G.scale=(s,)*3;g=GD();gl=_rm('wr5',0xffd070,.3,emit=7.0);P=[(r*math.cos(a),r*math.sin(a),0) for a in[i*PI/24 for i in range(49)]];ttube(P,1,g,G,.19);ttube([(x*.90,y_*.90,.02) for x,y_,_ in P],1,gl,G,.045);ttube([(x*1.10,y_*1.10,.0) for x,y_,_ in P],1,gl,G,.03)
    SP=empty(G)
    for i in range(12):a=i*PI/6;tb(.26,.42,.34,g,r*math.cos(a),r*math.sin(a),0,.05,SP,rz=a-PI/2);tb(.10,.26,.06,gl,r*math.cos(a),r*math.sin(a),.20,.01,SP,rz=a-PI/2)
    import numpy as np
    yy,xx=np.mgrid[0:256,0:256];rr=np.hypot(xx-127.5,yy-127.5)/127.5;th=np.arctan2(yy-127.5,xx-127.5);m=soft('wsh2',np.clip((1-rr)*16,0,1)*np.clip(.10+.95*rr**2.6+.16*np.exp(-(rr/.28)**2)+(.05+.10*rr)*np.cos(th*9+rr*9),0,1),0xffd88a,1.7);o=film.card(2*r*.9,2*r*.9,m,0,0,-.02,G);o.visible_shadow=False;L=LAY(rl((0,y,z+1.0),(0,1.2,z+9),0,(1,.80,.46),4.5));S=dict(G=G,SP=SP,gl=gl,m=m,L=L);e=next(n for n in m.node_tree.nodes if n.type=='EMISSION').inputs[1]
    def st(t,k=1,sp=.35):rot(SP,0,0,t*sp);em(gl,7.0*k);e.default_value=1.7*k;L.data.energy=300*k*lit
    S['set']=st;st(0);return S
def halo(z=-8.2,y=3.9,r=5.9,n=13):
    """blocks of a broken stone circle, flying slowly round the ring"""
    G=empty();pos(G,0,y,z);R=random.Random(8);st=AR2();g=GD();gl=_rm('hl5',0xffd070,.3,emit=2.2);B=[]
    for i in range(n):
        if i in(4,9):continue
        a=2*PI*i/n+R.uniform(-.06,.06);q=empty(G);rr=r*R.uniform(.95,1.08);pos(q,rr*math.cos(a),rr*math.sin(a),R.uniform(-.4,.4));rot(q,0,0,a-PI/2);w=R.uniform(1.3,2.1);h=R.uniform(.8,1.2);tb(w,h,.9,st,0,0,0,.10,q,R.uniform(-.1,.1),R.uniform(-.1,.1),0,taper=(.9,.95));tb(w*.8,.10,.95,g,0,-h*.34,0,.02,q);ttube([(-.28,.06,.47),(0,.30,.47),(.28,.06,.47),(0,-.16,.47),(-.28,.06,.47)],1,gl,q,.035);B.append((q,a,i))
    for i in range(16):a=R.uniform(0,6.28);d=r*R.uniform(.80,1.35);q=empty(G);pos(q,d*math.cos(a),d*math.sin(a),R.uniform(-1,.6));k=R.uniform(.12,.34);tb(k,k*.8,k,st,0,0,0,.04,q,R.uniform(0,3),R.uniform(0,3),0)
    return lambda t,sp=.05:rot(G,0,0,t*sp)
def tablet(name,lines,w=6.6,h=3.5,y=8.3,z=-6.3):
    """a dark stone board with a gold rim; the words on it burn. lines on a 1200x640 sheet"""
    G=empty();pos(G,0,y,z);tb(w,h,.5,lift(pbr('tbl5','medieval_blocks_03',2.2,0x4a3f78,val=.85,nor=1.4),0x3a2f70,.25),0,0,0,.12,G);g=GD();[tb(w+.24,.20,.66,g,0,q*h/2,0,.05,G) for q in(-1,1)];[tb(.20,h+.2,.66,g,q*w/2,0,0,.05,G) for q in(-1,1)];[prism(6,.16,.16,-.38,.38,g,0,0,G,.02) for _ in range(0)]
    for qx in(-1,1):
        for qy in(-1,1):tball(.17,qx*w/2,qy*h/2,.34,_rm('tbj',0xffd070,.2,emit=2.5),G)
    def d(dr):dr.rectangle([0,0,1200,900],fill='#000000');[ltext(dr,600,yy,s_,q,c,1120) for s_,yy,q,c in lines]
    o,m=litcard(w*.94,w*.94*.75,name,d,4.6,G);pos(o,0,0,.30);return G,m
def runes(w,h,name,lines,e=3.0,p=None):
    """words of light. lines=[(text, y, size, colour)] on a 1200x900 sheet"""
    def d(dr):dr.rectangle([0,0,1200,900],fill='#000000');[ltext(dr,600,y,s,q,c,1120) for s,y,q,c in lines]
    return litcard(w,h,name,d,e,p)[0]
def isle(z=0,r=7.6,hole=1.55,ring=1,bridge=1,pil=lambda x,z:1):
    """the round island of the wish: carved rings of gold in the floor, one loose stone in the middle"""
    fl=pbr('ifl','cobblestone_floor_04',2.6,0xd0c6cc,world=1,val=1.18,mix=.22,nor=1.5);st=pbr('gs2','medieval_blocks_03',1.9,0xd4cbd0,val=1.20,world=1,mix=.40);rk=AR2();g=GD();gl=_rm('ig5',0xffcf70,.3,emit=1.1);R=random.Random(5)
    G=empty();pos(G,0,0,z);n=40
    def ringslab(r0,r1,y0,y1,m):
        vs=[];fs=[]
        for i in range(n):
            a=2*PI*i/n;c,s=math.cos(a),math.sin(a);vs+=[(r0*c,y0,r0*s),(r1*c,y0,r1*s),(r1*c,y1,r1*s),(r0*c,y1,r0*s)]
        for i in range(n):
            a=i*4;b=(i+1)%n*4
            fs+=[(a+k,a+(k+1)%4,b+(k+1)%4,b+k) for k in range(4)]
        return msh(vs,fs,m,G,0)
    ringslab(hole,r,-.9,0,fl);ringslab(r-.5,r+.05,-.5,.14,st);lathe([(1.5,-15),(4.5,-7),(r*.9,-1.6),(r*.97,-.55)],14,AR(),G,cap=(1,0),bev=.1) if not hole else lathe([(hole+.02,-9),(hole+.02,-.5)],24,rk,G,cap=(0,0))
    if hole:ringslab(r*.55,r*.97,-3.5,-.6,AR());lathe([(r*.60,-9),(r*.80,-5),(r*.95,-1.0)],14,AR(),G,cap=(0,0),bev=.1)
    for q,b in((hole+.18,.035),(3.5,.030),(5.6,.04)):ttube([(q*math.cos(a),.012,q*math.sin(a)) for a in[i*PI/24 for i in range(49)]],1,gl,G,b)
    for i in range(16):a=i*PI/8;tb(.10,.02,1.5,gl,4.55*math.cos(a),.010,4.55*math.sin(a),.005,G,ry=-a+PI/2)
    for i in range(10):
        a=i*PI/5+.31;x,zz=(r-.35)*math.cos(a),(r-.35)*math.sin(a)
        if zz>2.5 or abs(x)<2.4 or not pil(x,zz):continue
        h=R.uniform(1.4,4.6);prism(8,.46,.40,0,h,st,x,zz,G,.05);prism(8,.56,.52,0,.35,g,x,zz,G,.02);tb(.9,.5,.8,st,x+.05,h+.1,zz,.12,G,R.uniform(-.2,.2),R.uniform(0,2),R.uniform(-.2,.2));crystals(x+.5,0,z+zz+.5,.7,2 if i%2 else 0,i)
    S=dict(G=G,gl=gl)
    if ring:S['W']=wishring(z-5.6)
    return S
def loose(z=0,r=1.50):
    """the stone in the middle. it drops whoever it can read"""
    s=Slab.__new__(Slab);Slab.N+=1;s.x,s.z,s.y=0,z,0;G=s.G=empty();pos(G,0,0,z);st=pbr('ifl2','medieval_blocks_03',1.7,0xe0d6cc,val=1.2,nor=1.5);prism(28,r,r,-.5,0,st,0,0,G,.05);prism(20,r*.8,r*.5,-1.3,-.5,AR2(),0,0,G,.1);s.m=_rm('rnL',0xffcf70,.3,emit=1.2)
    for q,b in((r*.90,.035),(r*.55,.030)):ttube([(q*math.cos(a),.012,q*math.sin(a)) for a in[i*PI/18 for i in range(37)]],1,s.m,G,b)
    [tb(.07,.02,r*.30,s.m,r*.72*math.cos(a),.010,r*.72*math.sin(a),.004,G,ry=-a+PI/2) for a in[i*PI/6 for i in range(12)]];R=random.Random(3);s.cr=[]
    for i in range(7):
        a=i*.9+.3;x=y=0;P=[]
        for k in range(5):q=r*k/4.2;b=a+R.uniform(-.25,.25);P.append((q*math.cos(b),.016,q*math.sin(b)))
        s.cr.append(ttube(P,1,s.m,G,.022))
    [hide(c) for c in s.cr];s.T=[];s.b=s.m.node_tree.nodes['Principled BSDF'].inputs;s.cool=(1.0,.62,.16);_st=s.set
    def set_(dy=0,rx=0,rz=0,red=0,k=1.0,crack=0,hid=False):
        pos(G,0,dy,z);rot(G,rx,0,rz);c=[lerp(a,b,red) for a,b in zip(s.cool,(1.0,.06,.04))]
        for n in('Base Color','Emission Color'):s.b[n].default_value=(*c,1)
        s.b['Emission Strength'].default_value=k*lerp(1.2,3.4,red);[hide(q,not crack) for q in s.cr];hid and hide(G)
    s.set=set_;return s
class Rope5:
    """a real rope between two points: tube whose points are moved every frame. tie ends with functions that return world vectors"""
    def __init__(s,a,b,sag=.3,n=9,r=.040,c=0xc8a468):
        m=pbr('rop5','fabric_leather_02',.25,c,nor=2.2,val=1.25);s.a,s.b,s.sag,s.n=a,b,sag,n;s.o=ttube([(i*.1,0,0) for i in range(n)],1,m,None,r);s.k=1;s.on=1;s.w=0;LATE.append(s.tk)
    def tk(s,t):
        hide(s.o,not s.on)
        if not s.on:return
        A,B_=s.a(),s.b();B_=A.lerp(B_,s.k);sg=s.sag() if callable(s.sag) else s.sag;M=s.o.matrix_world.inverted()
        for i,b in enumerate(s.o.data.splines[0].bezier_points):
            q=i/(s.n-1);p=A.lerp(B_,q)+V((s.w*sin(t*9+q*7)*math.sin(PI*q),0,-4*sg*q*(1-q)));b.co=M@p
def belt(J,c=0xc8a468,tail=1):
    """three turns of rope round the waist and a knot"""
    m=pbr('rop5','fabric_leather_02',.25,c,nor=2.2,val=1.25);T=J['torso'];k={'gk':1.10,'se':1.04,'lv':1.04}.get(J.get('n'),1.0)
    for y in(.235,.300,.365):
        P=[];w,d=.525*k,.315*k
        for i in range(21):a=2*PI*i/20;c_,s_=math.cos(a),math.sin(a);f=(abs(c_)**6+abs(s_)**6)**(-1/6);P.append((w*f*c_,y+.012*sin(a*2+y*40),d*f*s_))
        ttube(P,1,m,T,.036)
    K=empty(T);pos(K,0,.30,.36*k);tball(.10,0,0,.03,m,K,(1.1,.9,.8));ttube([(-.02,-.02,.05),(-.10,-.12,.09),(-.13,-.28,.07)],1,m,K,.034);ttube([(.03,-.02,.05),(.10,-.10,.09),(.09,-.22,.08)],1,m,K,.034);J['knot']=K;return K
def WQ(J,x=0,y=.30,z=.36):return T_(J,x,y,z)
class FrontPack:
    """his pack, worn on the chest because there is a person on his back (where offer() leaves it)"""
    def __init__(s,J,sc=.68,dy=-.24):
        straps(J);s.R=empty(J['torso']);s.R.location=(0,-.55,-.05+dy);rot(s.R,0,PI,0);packbox(s.R);s.R.scale=(sc,)*3;s.T=empty(s.R);pos(s.T,0,1.44,0);bedroll(s.T,0,.24,0,0x3f6a9a,1.3,.25)
    def sway(s,t,a=.05,w=6):rot(s.T,0,0,a*.6*sin(t*w))
def carry(m,n,t,up=0,x=0,lift=0,back=-.86,jolt=.03,w=9,hands=1,legs=1,**k):
    """somebody rides on his back, arms over his shoulders"""
    m['root'].parent=n['torso'];s=m['root'].scale[2];use(m,x,-.62-.05*(s-1)+up+jolt*sin(t*w),back,0);pose(m,torso=(.12,.04*sin(t*3),.04*sin(t*w*.5)),head=(-.04,.10*sin(t*2),.05*sin(t*3)),legL=(-1.18+.10*sin(t*w),0,.44),knL=1.35,legR=(-1.18-.10*sin(t*w),0,-.44),knR=1.35)
    if hands:[hand(m,sd,lambda q=q:n['torso'].matrix_world@V((q*.34,-.36,.84)),(1,-.35,-.1)) for sd,q in(('L',1),('R',-1))]
    mlook(m,**k)
def hold(n,w=.66,y=.36,z=-.10):[hand(n,sd,lambda q=q:T_(n,q*w,y,z)(),(1,-.4,-.6)) for sd,q in(('L',1),('R',-1))]
def free(J):J['root'].parent=None
class Words:
    """the same two words, hundreds of times, hanging in the air"""
    def __init__(s,n=26,w='ได้ครับ',seed=3,c=0xcfe0ff,e=1.6):
        R=random.Random(seed);s.P=[];s.G=[];s.m=m=_rm('wd5%x'%c,c,.5,emit=e)
        for i in range(n):
            d=bpy.data.curves.new('wd','FONT');d.body=w;d.font=bpy.data.fonts.load('/usr/share/fonts/opentype/tlwg/Loma-Bold.otf',check_existing=True);d.size=1;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.03;d.resolution_u=3;d.materials.append(m);o=bpy.data.objects.new('wd',d);bpy.context.scene.collection.objects.link(o);o.visible_shadow=False;G=empty();o.parent=G;o.rotation_euler=(PI/2,0,0);s.G.append(G);a=i*2.4;s.P.append((a,R.uniform(.35,1.0),R.uniform(0,1),R.uniform(.28,.72),R.uniform(-.25,.25)))
def shaft5(h=60,r=7.0,seed=5,y0=-30):
    """the abyss seen from inside: a well of rock that rushes past"""
    wetness(0);env('gruntowa-meadow-after',.34,1.0,tint=(.78,.82,1.0),cam=.02);R=random.Random(seed);rk=AR2();rk1=AR();G=empty()
    for j in range(int(h/4.4)):
        for i in range(10):
            a=i*PI/5+.3*(j%2)+R.uniform(-.08,.08);q=r+R.uniform(0,.9);o=tb(R.uniform(4.2,5.2),R.uniform(4.6,5.4),2.2,rk1 if (i+j)%3 else rk,q*math.cos(a),y0+j*4.4,q*math.sin(a),.5,G,R.uniform(-.08,.08),-a+PI/2,R.uniform(-.1,.1))
        for i in range(3):a=R.uniform(0,6.28);c=crystals((r-.9)*math.cos(a),y0+j*4.4+R.uniform(-1,1),(r-.9)*math.sin(a),1.5,(0,1)[(i+j)%2],i+j*5,0);c.parent=G
    S=dict(G=G);return S
def heap(seed=4,r=7,box=None,n=70):
    """the mountain of things nobody came to fetch: cases, toys, shoes, school bags, tags"""
    R=random.Random(seed);M=[pbr('hp%d'%i,t,.8,c,nor=1.4,val=1.1) for i,(t,c) in enumerate((('rough_linen',0xa85a4a),('fabric_leather_02',0x8a5a34),('rough_linen',0x4a6a98),('weathered_brown_planks',0xb08a5a),('polar_fleece',0xc89a6a),('rough_linen',0x5a8a68),('rough_linen',0xc8a050)))];wh=_rm('tgp',0xe8dcc0,.8,emit=.05);g=GD();dk=_rm('pks',0x4a3020,.7);B=[]
    for i in range(n):
        a=R.uniform(0,6.28);d=r*R.random()**.6;x,z=d*math.cos(a),d*.8*math.sin(a);y=R.uniform(-.5,.1)-.05*d;k=i%7;G=empty();pos(G,x,y,z);rot(G,R.uniform(-.5,.5),R.uniform(0,6),R.uniform(-.5,.5));B.append(G)
        if k==0:tb(1.3,.95,.45,M[1],0,.3,0,.07,G);[tb(.08,.97,.47,dk,q*.38,.3,0,.01,G) for q in(-1,1)];tb(.4,.08,.08,dk,0,.82,0,.02,G)
        elif k==1:tb(.85,1.0,.40,M[2],0,.35,0,.12,G);tb(.6,.45,.14,M[2],0,.2,.24,.05,G);tb(.7,.08,.44,g,0,.55,0,.02,G)
        elif k==2:tball(.34,0,.35,0,M[4],G);tball(.27,0,.82,0,M[4],G);[tball(.10,q*.20,1.04,0,M[4],G) for q in(-1,1)];[tball(.12,q*.36,.42,.06,M[4],G) for q in(-1,1)];[tball(.035,q*.09,.86,.25,_rm('bte',0x181018,.3),G) for q in(-1,1)];tball(.05,0,.77,.27,_rm('bte',0,0),G)
        elif k==3:tb(.95,.70,.75,M[3],0,.25,0,.03,G);tb(.10,.72,.77,_rm('tape5',0xd8c8a0,.6),0,.25,0,.005,G)
        elif k==4:[(tb(.24,.14,.62,_rm('sho%d'%(i%3),(0xd85a4a,0x4a8ad8,0xf0c040)[i%3],.5),q*.20,.10,0,.05,G),tb(.24,.20,.28,_rm('sho%d'%(i%3),0,0),q*.20,.20,-.16,.05,G),tb(.26,.05,.66,wh,q*.20,.03,0,.02,G)) for q in(-1,1)]
        elif k==5:bedroll(G,0,.2,0,(0x3f6a9a,0xa8442f,0x4a7a4a)[i%3],1.2,.24)
        else:tb(.8,.16,1.05,M[6],0,.1,0,.02,G);tb(.74,.13,1.0,wh,.02,.1,0,.01,G)
        if i%2:T=empty(G);pos(T,R.uniform(-.3,.3),.75,.30);tb(.34,.20,.02,wh,0,0,0,.02,T,R.uniform(-.4,.2),R.uniform(-.5,.5),R.uniform(-.4,.4))
    return B
__all__=[k for k in globals() if not k.startswith('__')]
