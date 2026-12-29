"""V13 rooftop of the moon hotel: bright violet storm night, giant moon, neon crescent, courier and hooded figure in one frame."""
import sys
from stair import *
import stair as ST,film7,sets9
import numpy as np
_rm=ST._rm;_o=ST._o
def cloudsky():
    from PIL import Image
    def dr(im,d,f):
        W,H=im.size;R=np.random.default_rng(5);n=np.zeros((H,W),'f4');a=1
        for o in(3,6,12,24,48,96):
            g=R.random((o*H//W+2,o+2)).astype('f4');n+=a*np.asarray(Image.fromarray((g*255).astype('u1')).resize((W,H),Image.BICUBIC),'f4')/255;a*=.55
        n=(n-n.min())/(n.max()-n.min());y=np.linspace(0,1,H)[:,None];k=lambda *c:np.array(c,'f4')
        T,M,B=k(30,34,96),k(96,60,170),k(236,120,176);q=y[...,None];s=np.where(q<.55,T+(M-T)*(q/.55),M+(B-M)*((q-.55)/.45))
        c=np.clip((n-.46)/.26,0,1)[...,None];e=np.clip((np.roll(n,9,0)-n)*9+.35,0,1)[...,None];cl=k(58,46,120)*(1-e)+k(214,168,236)*e;im.paste(Image.fromarray((s*(1-c*.78)+cl*c*.78).clip(0,255).astype('u1')),(0,0))
    m=painted('sky13',1536,1024,dr,emit=1.05);o=card(270,170,m,0,34,-92);o.visible_diffuse=False;return o
def moonB(x,y,z,r):
    """large pale gold moon with soft seas and a wide halo"""
    m=bpy.data.materials.new('moonB');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N,L=t.nodes.new,t.links;o=N('ShaderNodeOutputMaterial');E=N('ShaderNodeEmission');L.new(E.outputs[0],o.inputs[0]);c=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.5/r*1.6;n.inputs['Detail'].default_value=6;L.new(c.outputs['Object'],n.inputs[0]);q=N('ShaderNodeValToRGB');L.new(n.outputs[0],q.inputs[0]);e=q.color_ramp.elements;e[0].position=.38;e[0].color=(.66,.58,.62,1);e[1].position=.60;e[1].color=(1,.94,.80,1);L.new(q.outputs[0],E.inputs[0]);E.inputs[1].default_value=1.35
    blocky_=film7.rig.tball if hasattr(film7.rig,'tball') else tball;blocky_(r,x,y,z,m)
    h=bpy.data.materials.new('haloB');h.use_nodes=True;t=h.node_tree;t.nodes.clear();N,L=t.nodes.new,t.links;o=N('ShaderNodeOutputMaterial');A=N('ShaderNodeAddShader');T_=N('ShaderNodeBsdfTransparent');E=N('ShaderNodeEmission');E.inputs[0].default_value=(1,.72,.86,1);c=N('ShaderNodeTexCoord');g=N('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/(r*2.6),)*3;L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],g.inputs[0]);p=N('ShaderNodeMath');p.operation='POWER';L.new(g.outputs[0],p.inputs[0]);p.inputs[1].default_value=2.0;k=N('ShaderNodeMath');k.operation='MULTIPLY';L.new(p.outputs[0],k.inputs[0]);k.inputs[1].default_value=.42;L.new(k.outputs[0],E.inputs[1]);L.new(E.outputs[0],A.inputs[0]);L.new(T_.outputs[0],A.inputs[1]);L.new(A.outputs[0],o.inputs[0]);tb(r*6,r*6,.01,h,x,y,z+r+.5,0)
def crescent(x,y,z,s=1.3):
    pk=_rm('npk',0xff5a9a,.4,emit=5);cy=_rm('ncy',0x4ae0ff,.4,emit=4);ir=pbr('rir','green_metal_rust',1.2,wet=.4)
    ttube([(x+cos(a)*s,y+sin(a)*s,z) for a in[-2.2+i*.314 for i in range(15)]],1,pk,None,.055);ttube([(x-.42*s+cos(a)*s*.86,y+.05+sin(a)*s*.86,z) for a in[-1.55+i*.24 for i in range(14)]],1,pk,None,.055)
    for i,(a,b) in enumerate(((-.5,.35),(-.15,-.35),(.35,.05))):tb(.16,.16,.05,cy,x-.3+a*s,y+b*s,z,.01,rz=PI/4)
    [ttube([(x+q,0,z-.15),(x+q,y-s,z-.12)],1,ir,None,.05) for q in(-.5,.5)];return rl((x,y,z+.6),(x-.6,1,z+4),240,(1,.30,.58),1.6)
def roofB(mp_=(5.5,19,-62,11.5),seed=5):
    sets9.neon=lambda:();S=RF._roof0((60,-60,-60,.1),seed)
    for o in list(bpy.data.objects):
        ms=[m.name.split('.')[0] for m in getattr(o.data,'materials',[]) if m] if o.type=='MESH' else []
        if any(m in('nsky','moon','halo') for m in ms):bpy.data.objects.remove(o,do_unlink=True)
    cloudsky();moonB(*mp_);crescent(-6.9,6.3,-5.6);env('rooftop_59f',.30,3.6,(.72,.72,1.25),cam=.05)
    # wide neutral daylight-level fill from the lens side keeps skin its own colour, moon gives the bright edge
    rl((-2.5,6.0,9.5),(0,1.8,-1),900,(1,.965,.95),5.0);rl((6,9,-9),(0,1.4,-.5),2600,(1,.90,.92),2.4);rl((-7,5,-5),(0,1.8,-.5),620,(.62,.55,1),2.4);return S
RF._roof0=RF.roof;RF.roof=roofB
def figure(scale=1.18):
    K9=film9.killer9();hide(K9['smile']);K9['root'].scale=(scale,)*3;return K9
def hook():
    """he backs away with the glowing box, the tall figure glides out of the rain in front of the moon"""
    S=roofB();n,P,op=cast();gl=glow(P,16);K9=figure(1.25);Rb=blocky.Ribbons(9,4.6,7,[0xb060ff,0xffc24a,0x8a3aff,0xffe39a]);C=blocky.Cubes(44,2.6,5,(0xffd27a,0xc08aff,0x8fe0ff),6,.05,2);op(1);ev=rl((1.4,4.4,-.2),(1.2,2.4,-1.6),30,(.66,.35,1),.6)
    def f(t,u):
        S['tick'](t);x=-1.05-.35*ss(.2,1.5,t);z=1.0+.25*ss(.2,1.5,t);use(n,x,0,z,.62);h=ss(.3,.9,t);pose(n,**HL,torso=(-.10*h,0,-.03*h),head=(.10-.26*h,.34,.02*sin(t*24)*h));stride(n,-.43*ss(.2,1.5,t),.43,.3);fc(n,eye=1.15+.2*h,brow=-1,browY=1,smile=-.7,mouth=.35*h,lx=.7,ly=-.2,nob=1);gl(t,1,x,z,.62)
        g=-2.6+.95*ss(0,2.2,t);pos(K9['root'],1.35,.05*sin(t*2.2)+.05,g);rot(K9['root'],0,-.52,.012*sin(t*2));rot(K9['armR'],-1.15*ss(.5,1.3,t),-.25,.10);rot(K9['armL'],.05,0,.10);rot(K9['head'],.22,-.06,0);Rb.tick(t*.9+.35,1.0,0,g+1.0,.62);C.tick(t,-.2,0,-.2,.9)
        look((-.55+u*.25,.95+u*.05,7.2-u*.8),(.18,2.62,-1.6),50,.045-u*.02,focus=(x,2.5,z+.3),f=5)
    return f
def turnB():
    """close two-shot: he reads the label, feels somebody behind him, turns his head"""
    S=roofB((-7.5,21,-62,10.5));n,P,op=cast();op(0);K9=figure(1.12);rl((1.8,3.2,4.4),(.5,2.5,0),110,(1,.97,.94),1.6)
    def f(t,u):
        S['tick'](t);h=ss(1.05,1.45,t);x,z=.55,.75;use(n,x,0,z,-.12);pose(n,**HL,torso=(.05-.07*h,-.10*h,0),head=(.34-.34*h,-.05-.52*h,.02*sin(t*3)+.03*h));fc(n,'นที',eye=lerp(.95,1.4,h),brow=-.8-.2*h,browY=.2+.8*h,smile=-.45,lx=-.95*h,ly=.9*(1-h),nob=1)
        g=-3.6+1.5*ss(.2,2.2,t);pos(K9['root'],-1.25,.05*sin(t*2.4)+.04,g);rot(K9['root'],0,.40,.012*sin(t*2));rot(K9['armR'],-.10,0,-.06);rot(K9['armL'],-.10,0,.06);rot(K9['head'],.18,.05,0)
        look((-.15+u*.12,2.35,5.4-u*.55),(-.10,2.35,-.3),42,-.03+u*.02,focus=(x,2.6,z+.4),f=3.2)
    return f
DUR=dict(hook=2.6,turnB=2.4,eyes=1.8,kcu2=2.7,opn=2.3);film7.DUR.update(DUR)
film7.FN['hook']=hook;film7.FN['turnB']=turnB;film9.FLT9.update(hook=[.05],turnB=[2.05]);sets9.FLT9.update(hook=[.05],turnB=[2.05])
if __name__=='__main__':
    w,spp,out,th=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);film7.RATE=24
    def su(*a):
        s=_o(*a);s.render.use_persistent_data=True;s.render.image_settings.quality=95;s.render.resolution_y=round(w*832/480);return s
    film7.setup=su;out=B_+'ep60/v13/b3d/'+out;os.makedirs(out,exist_ok=True)
    for a in sys.argv[5:]:
        i,q=a.split(':');N=round(film7.DUR[i]*24)
        fr=[round(float(x)*24) for x in q.split(',')] if '/' not in q else list(range(int(q.split('/')[0]),N,int(q.split('/')[1])))
        try:film7.run(i,fr,w,spp,th,out+'/%s_%03d.jpg',0)
        except Exception:import traceback;print('ERR',i,traceback.format_exc()[-1500:],flush=True)
